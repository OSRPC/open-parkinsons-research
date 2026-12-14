"""Synthetic fixtures only. No network, real inbox or credentials."""
import base64
import datetime as dt
import hashlib
import json
from pathlib import Path
import secrets
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

import httpx

from app import (COOKIE, START, Study, application, configured, current_week,
                 digest, distribution, random_id, summarise)

ORIGIN = "https://test.example"
MAIL = "test@example.invalid"
WEEK = current_week().isoformat()
END = START + dt.timedelta(days=28*((current_week()-dt.timedelta(days=7)-START).days//28))
FIRST = (END - dt.timedelta(days=21)).isoformat()


def paired(i):
    return {"weeks": {FIRST: [2, None]+[2]*6, END.isoformat(): [1+i%3]*8},
            "priority": i % 8}


class Portal(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out, self.clock = [], 2000000000
        self.study = Study(Path(tmp.name), secrets.token_bytes(32), ORIGIN, "Test notice",
                           lambda to, url: self.out.append((to, url.split("#access=")[1])),
                           lambda: self.clock)
        self.notice = self.study.notice_id
        self.app = application(self.study)
        self.c = self.client()

    def client(self):
        c = httpx.AsyncClient(transport=httpx.ASGITransport(app=self.app), base_url=ORIGIN,
                              headers={"origin": ORIGIN, "x-opr": "1"})
        self.addAsyncCleanup(c.aclose)
        return c

    async def link(self, c, mail=MAIL):
        r = await c.post("/api/link", json={"email": mail, "notice": self.notice})
        self.assertEqual(r.status_code, 200)
        return {"token": self.out[-1][1], "notice": self.notice, "consent": True}

    async def enter(self, c, mail=MAIL):
        body = await self.link(c, mail)
        r = await c.post("/api/confirm", json=body)
        self.assertEqual(r.status_code, 200)
        cookie = r.headers["set-cookie"].lower()
        for term in ["secure", "httponly", "samesite=strict"]:
            self.assertIn(term, cookie)
        return (await c.get("/api/diary")).json()

    async def test_site(self):
        r = await self.c.get("/")
        self.assertEqual(r.headers["cache-control"], "private, no-store")
        js = r.text.split("<script>")[1].split("</script>")[0]
        h = base64.b64encode(hashlib.sha256(js.encode()).digest()).decode()
        self.assertIn("sha256-"+h, r.headers["content-security-policy"])
        for required in ("const SERVICE = true;", "function loginView()", "function studyForm(", self.notice):
            self.assertIn(required, js)
        self.assertNotIn("connect-src 'none'", r.text)
        self.assertEqual((await self.c.get("/notice")).text, "Test notice")
        self.assertEqual((await self.c.get("/api/diary")).status_code, 401)
        with patch.dict("os.environ", {}, clear=True), self.assertRaises(RuntimeError):
            configured()

    async def test_login_limits_consent_revocation_and_expiry(self):
        c = self.c
        b = await self.link(c)
        self.assertEqual((await c.post("/api/confirm", json=dict(b, consent=False))).status_code, 403)
        self.assertEqual((await c.post("/api/confirm", json=dict(b, notice="stale"))).status_code, 403)
        self.clock += 601
        self.assertEqual((await c.post("/api/confirm", json=b)).status_code, 401)
        b = await self.link(c)
        self.assertEqual((await c.post("/api/confirm", json=b)).status_code, 200)
        self.assertEqual((await c.post("/api/confirm", json=b)).status_code, 401)
        self.clock += 1801
        self.assertEqual((await c.get("/api/diary")).status_code, 401)
        await self.enter(c)
        await self.enter(self.client())
        self.assertEqual((await c.get("/api/diary")).status_code, 401)
        r = await c.post("/api/link", json={"email":MAIL, "notice":self.notice})
        self.assertEqual(r.status_code, 429)
        self.assertEqual(len(self.out), 4)

    async def test_minimal_input_and_origin(self):
        b = {"email":MAIL, "notice":self.notice}
        for extra in [{"country":"XX"}, {"name":"Test"}, {"email":"bad\n@example.invalid"}]:
            r = await self.c.post("/api/link", json=b|extra)
            self.assertEqual(r.status_code, 422)
            self.assertNotIn("example.invalid", r.text)
        for key, value in [("origin","https://other.invalid"), ("x-opr","0")]:
            r = await self.c.post("/api/link", json=b, headers={key:value})
            self.assertEqual(r.status_code, 403)
        self.assertEqual(len(self.out), 0)
        self.assertEqual((await self.c.get("/api/diary?pid=x")).status_code, 400)

    async def test_private_diary_stale_write_and_deletion(self):
        c, other = self.c, self.client()
        me = await self.enter(c)
        self.assertFalse(me["share"])
        self.assertIsNone(me["report"])
        row = {"weeks":{WEEK:[0, None, 2, 3, 4, 5, 6, 7]}, "priority": 0}
        payload = row|{"rev":me["rev"]}
        for invalid in [{"pid":"test"}, {"priority":True}, {"priority":8}, {"weeks":{"bad":[2]*8}},
                        {"weeks":{WEEK:[None]*8}}, {"weeks":{WEEK:[8]*8}},
                        {"weeks":{WEEK:[0]*7}}, {"weeks":{WEEK:[False]*8}},
                        {"weeks":{(current_week()+dt.timedelta(days=7)).isoformat():[1]*8}}]:
            self.assertEqual((await c.post("/api/diary", json=payload|invalid)).status_code, 422)
        r = await c.post("/api/diary", json=payload)
        self.assertEqual(r.status_code, 200)
        self.assertEqual((await c.post("/api/diary", json=payload)).status_code, 409)
        self.assertEqual((await c.get("/api/diary")).json()["entry"], row)
        peer = await self.enter(other, "second@example.invalid")
        self.assertEqual(peer["entry"]["weeks"], {})
        self.assertEqual((await other.post("/api/delete", json={"rev":r.json()["rev"]})).status_code, 409)
        with self.study.transaction() as db:
            data = db.execute("SELECT pid,data FROM health.diaries").fetchall()
            self.assertTrue(all(b"weeks" not in d["data"] for d in data))
            self.assertNotIn(MAIL, "\n".join(db.iterdump()))
        share = {"notice":self.notice, "share":True, "rev":r.json()["rev"]}
        r = await c.post("/api/sharing",json=share)
        self.assertTrue(r.json()["share"])
        share.update(share=False, rev=r.json()["rev"])
        r = await c.post("/api/sharing",json=share)
        self.assertFalse(r.json()["share"])
        outstanding = await self.link(c)
        self.assertEqual((await c.post("/api/delete", json={"rev":r.json()["rev"]})).status_code, 200)
        self.assertEqual((await c.get("/api/diary")).status_code, 401)
        self.assertEqual((await c.post("/api/confirm", json=outstanding)).status_code, 401)
        self.assertEqual((await other.get("/api/diary")).json(), peer)
        other_sid = other.cookies[COOKIE]
        self.assertEqual((await other.post("/api/logout", json={})).status_code, 200)
        with self.study.transaction() as db:
            self.assertIsNone(db.execute("SELECT 1 FROM sessions WHERE id=?", (digest(other_sid),)).fetchone())
            for table in ("users","health.diaries"):
                self.assertEqual(db.execute("SELECT count(*) FROM "+table).fetchone()[0], 1)

    async def test_fixed_group_results(self):
        await self.enter(self.c)
        with self.study.transaction() as db:
            for i in range(60):
                pid = random_id()
                db.execute("INSERT INTO users VALUES (?,?,?,0)", (random_id(),pid,self.notice if i<55 else "old"))
                db.execute("INSERT INTO health.diaries VALUES (?,?,?,?,0)",
                           (pid,random_id(),self.study.encode(pid,paired(i)),int(i>=7)))
        with self.assertRaises(ValueError):
            self.study.preview(END+dt.timedelta(days=1))
        reviewed = self.study.preview(END)
        with self.assertRaises(ValueError):
            self.study.freeze(END, dict(reviewed, groups=[]))
        self.assertIsNone((await self.c.get("/api/diary")).json()["report"])
        result = self.study.freeze(END, reviewed)
        self.assertEqual(result["groups"][0], {"n":48,"p":[34,33,33]})
        self.assertIsNone(result["groups"][1])
        self.assertEqual(result["priorities"]["n"], 48)
        self.assertEqual(sum(result["priorities"]["p"]),100)
        with self.assertRaises(sqlite3.IntegrityError):
            self.study.freeze(END, reviewed)
        returned = (await self.c.get("/api/diary")).json()["report"]
        self.assertEqual(returned, result)
        self.assertNotIn("pid", json.dumps(returned))

    async def test_only_requesting_browser_can_confirm(self):
        guest = self.client()
        request = await self.link(self.c)
        self.assertEqual((await guest.post("/api/confirm",json=request)).status_code,401)
        await self.link(guest, "guest@example.invalid")
        self.assertEqual((await guest.post("/api/confirm",json=request)).status_code,401)
        renewed = await self.link(self.c)
        self.assertEqual((await self.c.post("/api/confirm",json=request)).status_code,401)
        self.assertEqual((await self.c.post("/api/confirm",json=renewed)).status_code,200)
        self.assertEqual((await guest.get("/api/diary")).status_code,401)
        self.assertEqual((await self.c.post("/api/confirm",json=renewed)).status_code,401)

    async def test_idle_and_absolute_session_limits(self):
        first = await self.enter(self.c)
        self.assertEqual(first["ttl"],600)
        self.clock += 600
        self.assertEqual((await self.c.get("/api/diary")).status_code,401)
        await self.enter(self.c)
        for step in (500,500,500,299):
            self.clock += step
            response=await self.c.get("/api/diary")
            self.assertEqual(response.status_code,200)
        self.assertEqual(response.json()["ttl"],1)
        self.clock += 1
        self.assertEqual((await self.c.get("/api/diary")).status_code,401)

    async def test_notice_change_requires_renewed_consent_and_resets_sharing(self):
        me = await self.enter(self.c)
        r = await self.c.post("/api/sharing",json={"share":True,"notice":self.notice,"rev":me["rev"]})
        self.assertTrue(r.json()["share"])
        self.study.notice="Revised test notice"
        self.study.notice_id=digest(self.study.notice)
        self.assertEqual((await self.c.get("/api/diary")).status_code,401)
        stale = await self.c.post("/api/link",json={"email":MAIL,"notice":self.notice})
        self.assertEqual(stale.status_code,409)
        self.notice=self.study.notice_id
        revised = await self.enter(self.c)
        self.assertFalse(revised["share"])
        self.assertNotEqual(revised["rev"],r.json()["rev"])

    async def test_failed_delivery_invalidates_link(self):
        def failed_mail(to,url):
            self.out.append((to,url.split("#access=")[1]))
            raise RuntimeError("Artificial delivery failure")
        self.study.mail=failed_mail
        failed=await self.c.post("/api/link",json={"email":MAIL,"notice":self.notice})
        self.assertEqual(failed.status_code,503)
        self.assertNotIn(MAIL,failed.text)
        with self.study.transaction() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM links").fetchone()[0],0)
            self.assertEqual(db.execute("SELECT count(*) FROM users").fetchone()[0],0)

    async def test_opt_in_release_withdrawal_and_erasure_through_api(self):
        # Full route coverage without any real email or external server.
        active=[]
        for i in range(32):
            c=self.client()
            state=await self.enter(c,f"participant-{i}@example.invalid")
            result=await c.post("/api/diary",json=paired(i)|{"rev":state["rev"]})
            self.assertEqual(result.status_code,200)
            revision=result.json()["rev"]
            if i<31:
                result=await c.post("/api/sharing",json={"notice":self.notice,"share":True,"rev":revision})
                self.assertTrue(result.json()["share"])
                revision=result.json()["rev"]
            active.append((c,revision))
        initial=self.study.preview(END)
        self.assertEqual(initial["groups"][0]["n"],31)
        withdrew,rev=active[30]
        result=await withdrew.post("/api/sharing",json={"notice":self.notice,"share":False,"rev":rev})
        self.assertFalse(result.json()["share"])
        with self.assertRaises(ValueError):
            self.study.freeze(END,initial)
        current=self.study.preview(END)
        self.assertEqual(current["groups"][0],{"n":30,"p":[34,33,33]})
        self.assertIsNone(current["groups"][1])
        self.assertIsNone(current["priorities"])
        report=self.study.freeze(END,current)
        viewer=active[-1][0]
        page=(await viewer.get("/api/diary")).json()
        self.assertFalse(page["share"])
        self.assertEqual(page["report"],report)
        self.assertEqual(page["entry"],paired(31))
        leaving,rev=active[0]
        self.assertEqual((await leaving.post("/api/delete",json={"rev":rev})).status_code,200)
        self.assertEqual((await leaving.get("/api/diary")).status_code,401)
        self.assertIsNone(self.study.preview(END)["groups"][0])
        self.assertEqual((await viewer.get("/api/diary")).json()["report"],report)


    def test_small_groups_and_missing_pairs(self):
        self.assertIsNone(distribution([10,9,10]))
        self.assertIsNone(distribution([40,4,35]))
        self.assertIsNone(distribution([200,0,120]))
        self.assertEqual(distribution([5,20,5])["n"],30)
        rows=[paired(i) for i in range(30)]
        rows[-1]["weeks"].pop(FIRST)
        r=summarise(rows, END)
        self.assertEqual(r["groups"], [None]*8)
        self.assertIsNone(r["priorities"])


if __name__ == "__main__":
    unittest.main()

