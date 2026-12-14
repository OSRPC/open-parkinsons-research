"""Optional, separately operated patient portal. No running service in this repository."""
from __future__ import annotations

import base64
import datetime as dt
import hashlib
import hmac
import html
import json
import os
from pathlib import Path
import re
import secrets
import smtplib
import sqlite3
import ssl
import time
from contextlib import contextmanager
from email.message import EmailMessage
from typing import Callable
from urllib.parse import urlsplit

from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse, JSONResponse, PlainTextResponse
from fastapi.exceptions import RequestValidationError
from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictInt, field_validator

ROOT = Path(__file__).resolve().parent
COOKIE = "__Host-opr"
REQUEST_COOKIE = "__Host-opr-request"
IDLE_SECONDS = 600
LINK_SECONDS = 600
SESSION_SECONDS = 1800
START = dt.date(2026, 1, 4)  # A Sunday. Reporting cycles do not overlap.


def random_id():
    return secrets.token_urlsafe(32)


def digest(value):
    return hashlib.sha256(value.encode()).hexdigest()


def current_week():
    today = dt.datetime.now(dt.timezone.utc).date()
    return today - dt.timedelta(days=(today.weekday() + 1) % 7)


class Payload(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)


class Login(Payload):
    email: str = Field(min_length=5, max_length=254)
    notice: str

    @field_validator("email")
    @classmethod
    def simple_email(cls, value):
        if not re.fullmatch(r"[A-Za-z0-9_+.'%-]{1,64}@[A-Za-z0-9.-]+\.[A-Za-z]{2,63}", value):
            raise ValueError("Email format")
        # Preserve the local part. Providers can treat it as case-sensitive.
        local, domain = value.split("@")
        return local + "@" + domain.lower()


class Confirm(Payload):
    token: str = Field(pattern=r"^[A-Za-z0-9_-]{43}$")
    consent: StrictBool
    notice: str


class Revision(Payload):
    rev: str = Field(pattern=r"^[A-Za-z0-9_-]{43}$")


class Sharing(Revision):
    share: StrictBool
    notice: str


class Entry(Revision):
    weeks: dict[str, list[StrictInt | None]] = Field(max_length=520)
    priority: StrictInt | None

    @field_validator("priority")
    @classmethod
    def valid_priority(cls, value):
        if value is not None and not 0 <= value <= 7:
            raise ValueError("Unknown topic")
        return value

    @field_validator("weeks")
    @classmethod
    def valid_weeks(cls, rows):
        for k, values in rows.items():
            day = dt.date.fromisoformat(k)
            if k != day.isoformat() or day.weekday() != 6 or day > current_week():
                raise ValueError("Invalid week")
            if len(values) != 8 or all(v is None for v in values):
                raise ValueError("No valid response")
            if any(v is not None and not 0 <= v <= 7 for v in values):
                raise ValueError("Invalid day count")
        return rows


def distribution(counts):
    """Illustrative disclosure thresholds. Always withhold the entire small table."""
    n = sum(counts)
    if n < 30 or min(counts) < 5:
        return None
    parts = [100 * v // n for v in counts]
    for i in sorted(range(len(counts)), key=lambda i: -(100 * counts[i] % n))[:100-sum(parts)]:
        parts[i] += 1
    return {"n": n, "p": parts}


def summarise(rows, end):
    first, last = (end - dt.timedelta(days=21)).isoformat(), end.isoformat()
    counts, priorities = [[0, 0, 0] for _ in range(8)], [0] * 8
    for row in rows:
        weeks, vote = row["weeks"], row["priority"]
        if first not in weeks or last not in weeks:
            continue
        if vote is not None:
            priorities[vote] += 1
        for i, (before, after) in enumerate(zip(weeks[first], weeks[last])):
            if before is not None and after is not None:
                counts[i][0 if after < before else 1 if after == before else 2] += 1
    return {"end": last, "groups": [distribution(c) for c in counts],
            "priorities": distribution(priorities)}


class Study:
    def __init__(self, directory: Path, key: bytes, origin: str, notice: str,
                 mail: Callable[[str, str], None], now=time.time):
        url = urlsplit(origin)
        if not url.hostname or url.scheme != "https" or url.username or origin != "https://" + url.netloc:
            raise ValueError("Dedicated HTTPS origin required")
        if len(key) != 32 or not notice.strip():
            raise ValueError("A 32-byte secret and participant notice are required")
        self.path, self.origin, self.now = directory, origin, now
        self.notice, self.notice_id, self.mail = notice, digest(notice), mail
        self.pepper = hmac.digest(key, b"account lookup", "sha256")
        self.cipher = AESGCM(hmac.digest(key, b"diary storage", "sha256"))
        directory.mkdir(parents=True, exist_ok=True, mode=0o700)
        if directory.stat().st_mode & 0o077:
            raise ValueError("Data directory must be private to the service user")
        with self.transaction(initial=True) as db:
            db.executescript("""
            CREATE TABLE IF NOT EXISTS users(tag TEXT PRIMARY KEY, pid TEXT UNIQUE, notice TEXT, accepted INTEGER);
            CREATE TABLE IF NOT EXISTS links(id TEXT PRIMARY KEY, tag TEXT, expires INTEGER);
            CREATE TABLE IF NOT EXISTS limits(tag TEXT, sent INTEGER);
            CREATE TABLE IF NOT EXISTS sessions(id TEXT PRIMARY KEY, pid TEXT, expires INTEGER, idle_until INTEGER);
            CREATE TABLE IF NOT EXISTS health.diaries(pid TEXT PRIMARY KEY, rev TEXT, data BLOB, sharing INTEGER, changed INTEGER);
            CREATE TABLE IF NOT EXISTS health.reports(ending TEXT PRIMARY KEY, body TEXT);
            """)
            columns = {row[1] for row in db.execute("PRAGMA table_info(sessions)")}
            if "idle_until" not in columns:
                # Existing sessions have no trustworthy idle timestamp. Expire them.
                db.execute("ALTER TABLE sessions ADD COLUMN idle_until INTEGER NOT NULL DEFAULT 0")

    @contextmanager
    def transaction(self, initial=False):
        db = sqlite3.connect(self.path / "access.sqlite", timeout=8)
        try:
            db.row_factory = sqlite3.Row
            db.execute("ATTACH DATABASE ? AS health", (str(self.path / "diaries.sqlite"),))
            db.execute("PRAGMA secure_delete=ON")
            db.execute("BEGIN IMMEDIATE")
            if initial:
                yield db
                db.commit()
                return
            for table, clause, cutoff in [("sessions", "expires", self.now()),
                                          ("sessions", "idle_until", self.now()),
                                          ("links", "expires", self.now()),
                                          ("limits", "sent", self.now() - 3600)]:
                db.execute(f"DELETE FROM {table} WHERE {clause} <= ?", (int(cutoff),))
            yield db
            db.commit()
        finally:
            db.close()

    def encode(self, pid, diary):
        nonce = secrets.token_bytes(12)
        return nonce + self.cipher.encrypt(nonce, json.dumps(diary).encode(), pid.encode())

    def decode(self, row):
        data = row["data"]
        return json.loads(self.cipher.decrypt(data[:12], data[12:], row["pid"].encode()))

    def _snapshot(self, db, end):
        if end < START or (end - START).days % 28 or end > current_week() - dt.timedelta(days=7):
            raise ValueError("Choose a closed 4-week cycle with at least a week of reporting lag")
        rows = db.execute("""SELECT d.pid,d.data FROM health.diaries d JOIN users u ON u.pid=d.pid
                             WHERE d.sharing=1 AND u.notice=?""", (self.notice_id,))
        return summarise((self.decode(row) for row in rows), end)

    def preview(self, end):
        """Aggregates only. For the study operator's disclosure review."""
        with self.transaction() as db:
            return self._snapshot(db, end)

    def freeze(self, end, reviewed):
        """Release a fixed report only if the aggregate matches the reviewed preview."""
        with self.transaction() as db:
            report = self._snapshot(db, end)
            if reviewed != report:
                raise ValueError("Review the updated group results before release")
            db.execute("INSERT INTO health.reports VALUES (?,?)", (end.isoformat(), json.dumps(report)))
        return report


def application(study: Study):
    api = FastAPI(openapi_url=None, docs_url=None, redoc_url=None)
    base = (ROOT.parent / "index.html").read_text("utf-8")
    extra = (ROOT / "study.js").read_text("utf-8")
    if "const SERVICE = false;" not in base or "connect-src 'none'" not in base:
        raise ValueError("Diary template changed")
    page = base.replace("const SERVICE = false;", "const SERVICE = true;").replace(
        "connect-src 'none'", "connect-src 'self'").replace(
        "</script>", '\nconst NOTICE="'+study.notice_id+'";\n'+extra+"\n</script>")
    script = page.split("<script>")[1].split("</script>")[0]
    script_hash = base64.b64encode(hashlib.sha256(script.encode()).digest()).decode()
    policy = ("default-src 'none'; frame-ancestors 'none'; base-uri 'none'; "
              "form-action 'none'; connect-src 'self'; img-src data:; style-src 'unsafe-inline'; "
              f"script-src 'sha256-{script_hash}'")

    @api.middleware("http")
    async def checks(request: Request, call_next):
        if (request.headers.get("host") != urlsplit(study.origin).netloc
                or request.url.query or request.method not in ("GET", "POST")):
            return PlainTextResponse("Invalid request", 400)
        if request.method == "POST":
            if (request.headers.get("origin") != study.origin
                    or request.headers.get("content-type") != "application/json"
                    or request.headers.get("x-opr") != "1"):
                return PlainTextResponse("Origin or content rejected", 403)
            length = request.headers.get("content-length", "")
            if not length.isdigit() or len(length) > 6 or int(length) > 65536:
                return PlainTextResponse("Invalid size", 413)
        response = await call_next(request)
        response.headers.update({"Cache-Control": "private, no-store",
            "Content-Security-Policy": policy, "X-Content-Type-Options": "nosniff",
            "Referrer-Policy": "no-referrer", "Permissions-Policy": "camera=(),microphone=(),geolocation=()"})
        return response

    @api.exception_handler(RequestValidationError)
    async def invalid(request, exc):
        return JSONResponse({"error": "Invalid request"}, status_code=422)

    @api.get("/")
    def home():
        return HTMLResponse(page)

    @api.get("/notice")
    def notice():
        return PlainTextResponse(study.notice)

    @api.post("/api/link")
    def link(req: Login):
        if req.notice != study.notice_id:
            raise HTTPException(409)
        tag = hmac.digest(study.pepper, req.email.encode(), "sha256").hex()
        token, challenge = random_id(), random_id()
        link_id = digest(token + ":" + challenge)
        now = int(study.now())
        with study.transaction() as db:
            if db.execute("SELECT count(*) FROM limits WHERE tag=?", (tag,)).fetchone()[0] >= 4:
                raise HTTPException(429)
            if db.execute("SELECT count(*) FROM limits").fetchone()[0] >= 200:
                raise HTTPException(429)
            db.execute("INSERT INTO limits VALUES (?,?)", (tag, now))
            db.execute("INSERT INTO links VALUES (?,?,?)", (link_id, tag, now+LINK_SECONDS))
        try:
            study.mail(req.email, study.origin+"/#access="+token)
        except Exception:
            with study.transaction() as db:
                db.execute("DELETE FROM links WHERE id=?", (link_id,))
            raise HTTPException(503) from None
        response = JSONResponse({"ok":True})
        response.set_cookie(REQUEST_COOKIE, challenge, max_age=LINK_SECONDS,
                            httponly=True, secure=True, samesite="strict", path="/")
        return response

    @api.post("/api/confirm")
    def confirm(req: Confirm, request: Request):
        if not req.consent or req.notice != study.notice_id:
            raise HTTPException(403)
        challenge = request.cookies.get(REQUEST_COOKIE, "")
        if not re.fullmatch(r"[A-Za-z0-9_-]{43}", challenge):
            raise HTTPException(401)
        sid = random_id()
        now = int(study.now())
        with study.transaction() as db:
            rec = db.execute("SELECT tag FROM links WHERE id=?", (digest(req.token + ":" + challenge),)).fetchone()
            if rec is None:
                raise HTTPException(401)
            tag = rec["tag"]
            db.execute("DELETE FROM links WHERE tag=?", (tag,))
            account = db.execute("SELECT * FROM users WHERE tag=?", (tag,)).fetchone()
            if account:
                pid = account["pid"]
                if account["notice"] != study.notice_id:
                    db.execute("UPDATE health.diaries SET sharing=0,changed=?,rev=? WHERE pid=?",
                               (now, random_id(), pid))
                db.execute("UPDATE users SET notice=?,accepted=? WHERE tag=?", (study.notice_id, now, tag))
            else:
                pid = random_id()
                db.execute("INSERT INTO users VALUES (?,?,?,?)", (tag,pid,study.notice_id,now))
                db.execute("INSERT INTO health.diaries VALUES (?,?,?,?,?)",
                           (pid, random_id(), study.encode(pid, {"weeks": {}, "priority": None}), 0, now))
            db.execute("DELETE FROM sessions WHERE pid=?", (pid,))
            db.execute("DELETE FROM sessions WHERE id=?", (digest(request.cookies.get(COOKIE, "")),))
            db.execute("INSERT INTO sessions(id,pid,expires,idle_until) VALUES (?,?,?,?)",
                       (digest(sid), pid, now+SESSION_SECONDS, now+IDLE_SECONDS))
        response = JSONResponse({"ok": True})
        response.delete_cookie(REQUEST_COOKIE, path="/", secure=True, httponly=True, samesite="strict")
        response.set_cookie(COOKIE, sid, max_age=SESSION_SECONDS, httponly=True, secure=True,
                            samesite="strict", path="/")
        return response


    def lookup(db, request, rev=None):
        token = request.cookies.get(COOKIE, "")
        row = db.execute("""SELECT d.*,u.tag,s.expires FROM sessions s JOIN users u ON u.pid=s.pid
                           JOIN health.diaries d ON d.pid=u.pid WHERE s.id=? AND u.notice=?""",
                         (digest(token), study.notice_id)).fetchone()
        if not row:
            raise HTTPException(401)
        if rev is not None and not hmac.compare_digest(row["rev"], rev):
            raise HTTPException(409)
        db.execute("UPDATE sessions SET idle_until=? WHERE id=?",
                   (min(row["expires"],int(study.now())+IDLE_SECONDS),digest(token)))
        return row

    def remaining(row):
        return max(0, min(IDLE_SECONDS, row["expires"] - int(study.now())))

    @api.get("/api/diary")
    def read(request: Request):
        with study.transaction() as db:
            row = lookup(db,request)
            report = db.execute("SELECT body FROM health.reports ORDER BY ending DESC LIMIT 1").fetchone()
            return {"ttl":remaining(row), "entry":study.decode(row), "rev":row["rev"], "share":bool(row["sharing"]),
                    "report":json.loads(report["body"]) if report else None}

    @api.post("/api/diary")
    def write(request: Request, data: Entry):
        with study.transaction() as db:
            row = lookup(db,request,data.rev)
            rev = random_id()
            blob = study.encode(row["pid"],data.model_dump(exclude={"rev"}))
            db.execute("UPDATE health.diaries SET rev=?,data=? WHERE pid=?", (rev,blob,row["pid"]))
            return {"rev":rev,"ttl":remaining(row)}

    @api.post("/api/sharing")
    def share(request: Request, data: Sharing):
        if data.notice != study.notice_id:
            raise HTTPException(409)
        with study.transaction() as db:
            row = lookup(db,request,data.rev)
            rev = random_id()
            db.execute("UPDATE health.diaries SET rev=?,sharing=?,changed=? WHERE pid=?",
                       (rev, int(data.share), int(study.now()), row["pid"]))
            return {"rev":rev,"share":data.share,"ttl":remaining(row)}

    def forget_cookie():
        response = JSONResponse({"ok":True})
        for name in (COOKIE, REQUEST_COOKIE):
            response.delete_cookie(name,path="/",secure=True,httponly=True,samesite="strict")
        return response

    @api.post("/api/logout")
    def logout(request: Request):
        with study.transaction() as db:
            db.execute("DELETE FROM sessions WHERE id=?", (digest(request.cookies.get(COOKIE,"")),))
        return forget_cookie()

    @api.post("/api/delete")
    def delete(request: Request, data: Revision):
        with study.transaction() as db:
            row = lookup(db,request,data.rev)
            for table in ("sessions","health.diaries","users"):
                db.execute(f"DELETE FROM {table} WHERE pid=?", (row["pid"],))
            db.execute("DELETE FROM links WHERE tag=?", (row["tag"],))
            db.execute("DELETE FROM limits WHERE tag=?", (row["tag"],))
        return forget_cookie()
    return api


def configured():
    """No default host, key, access or email. Only use with an authorised deployment."""
    if os.environ.get("OPR_ENABLE") != "approved-pilot":
        raise RuntimeError("Study mode is disabled")
    settings = {k:os.environ["OPR_"+k] for k in
                ["ORIGIN","SECRET","PRIVATE_DIR","NOTICE","SMTP_HOST","SMTP_USER","SMTP_PASSWORD","SENDER"]}
    def send(to, url):
        msg = EmailMessage()
        msg["From"], msg["To"], msg["Subject"] = settings["SENDER"], to, "Your private sign-in link"
        msg.set_content("Open this link in the same browser where you requested it. It expires in 10 minutes.\n\n"+url+
                        "\n\nIf this wasn't you, ignore this message. Never forward the link.")
        with smtplib.SMTP_SSL(settings["SMTP_HOST"],465,context=ssl.create_default_context(),timeout=12) as smtp:
            smtp.login(settings["SMTP_USER"],settings["SMTP_PASSWORD"])
            smtp.send_message(msg)
    path=Path(settings["PRIVATE_DIR"]).resolve()
    if path.is_relative_to(ROOT.parent.parent):
        raise RuntimeError("Keep participant data outside the project")
    return Study(path,bytes.fromhex(settings["SECRET"]),settings["ORIGIN"],
                 Path(settings["NOTICE"]).read_text("utf-8"),send)


def create_app():
    return application(configured())

