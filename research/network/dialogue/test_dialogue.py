"""Public message integrity and loopback interoperability tests. No external traffic."""
import json
import http.client
import importlib.util
import sys
import threading
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import dialogue
import relay
from dialogue.demo import demo

ALPHA = "clinical/2026-12-16-OPR-004-sample"
BETA = "biomarkers/2026-12-16-OPR-003-sample"
SEED = {"report": ALPHA, "to": "biomarkers", "question": "Are the endpoints comparable?"}
ANSWER = dict(report=BETA, to="clinical", answer="Different outcomes. Check limits.", reply_to=ALPHA,
              outcome="qualifies", question=None, status="draft")
QUERY = dict(op="ask", challenge_id="OPR-004-CALLS", question="Check the methods?")
REPLY = dict(op="reply", reply_to="first", outcome="unresolved", answer="Insufficient data.",
             sources=[1], question=None)


def request(mid, data, ctx=None):
    msg = dict(messageId=mid, role="ROLE_USER", parts=[{"data":data}])
    if ctx:
        msg["contextId"] = ctx
    return msg


class Archive(unittest.TestCase):
    def test_queue(self):
        self.assertTrue(dialogue.history())
        for stream in dialogue.PEER:
            self.assertTrue(all(x["to"]==stream and x["awaiting_reply"] for x in dialogue.inbox(stream)))
        rows = dialogue.validate_messages([SEED], {"biomarkers":[ANSWER]})
        self.assertEqual([x["awaiting_reply"] for x in rows], [False,False])
        result = dialogue.validate_messages([SEED], {"biomarkers":[dict(ANSWER, question="How robust?")]})
        self.assertTrue(result[-1]["awaiting_reply"])

    def test_orphan_duplicates_self_and_cycle(self):
        for changed in [dict(reply_to=BETA),dict(status="reviewed"),dict(to="biomarkers"),
                        dict(report=ALPHA),dict(report="../invalid"),dict(outcome="approved"),
                        dict(answer=""),dict(answer="x"*601),dict(question="a@b.org"),
                        dict(reply_to="missing"),dict(answer="https://example.org")]:
            with self.subTest(changed=changed), self.assertRaises(ValueError):
                dialogue.validate_messages([SEED], {"biomarkers":[{**ANSWER,**changed}]})
        with self.assertRaises(ValueError):
            dialogue.validate_messages([SEED], {"biomarkers":[ANSWER,dict(ANSWER,report=BETA+"2")]})
        with self.assertRaises(ValueError):
            dialogue.validate_messages([], {"biomarkers":[dict(ANSWER, question="A?")],
                "clinical":[dict(ANSWER, report=ALPHA, reply_to=BETA, to="biomarkers", question="B?")]})

    @unittest.skipUnless(importlib.util.find_spec("jsonschema"), "optional schema validation")
    def test_schema(self):
        from jsonschema import Draft202012Validator
        schema = json.loads((HERE / "outbox.schema.json").read_text())
        Draft202012Validator.check_schema(schema)
        check = Draft202012Validator(schema)
        check.validate({"version":"1.0", "messages":[ANSWER]})
        check.validate({"version":"1.0", "messages":[dict(SEED,reply_to=None,answer=None,outcome=None,status="draft")]})
        for delta in [{"answer":None},{"status":"reviewed"},{"reply_to":None},{"question":""}]:
            self.assertFalse(check.is_valid({"version":"1.0","messages":[{**ANSWER, **delta}]}))


class LocalProtocol(unittest.TestCase):
    def test_retry_and_wrong_recipient(self):
        hub = relay.Relay()
        first = request("first",QUERY)
        accepted = hub.handle("clinical",first)
        self.assertEqual(hub.handle("clinical",first), accepted)
        self.assertEqual(len(hub.events),1)
        ctx=accepted["contextId"]
        for name, trial in [("clinical",request("first",dict(QUERY,question="Different"))),
                            ("clinical",request("2",REPLY,ctx)),
                            ("biomarkers",request("2",REPLY,"wrong")),
                            ("biomarkers",request("2",dict(REPLY,sources=[999]),ctx)),
                            ("biomarkers",request("2",dict(REPLY,sources=[True]),ctx)),
                            ("biomarkers",request("2",dict(REPLY,op="approve"),ctx)),
                            ("biomarkers",request("2",dict(REPLY,status="reviewed"),ctx)),
                            ("biomarkers",request("2",dict(REPLY,answer="mail@example.org"),ctx))]:
            with self.assertRaises(ValueError):
                hub.handle(name,trial)
        hub.handle("biomarkers", request("2",REPLY,ctx))
        self.assertEqual(len(hub.events),2)
        with self.assertRaises(ValueError):
            hub.handle("biomarkers",request("3",REPLY,ctx))
        self.assertFalse(hub.view("first")["awaiting_reply"])

    def test_turn_limit(self):
        hub=relay.Relay()
        ctx=hub.handle("clinical",request("1",QUERY))["contextId"]
        for n in range(2, relay.MAX_DEPTH + 1):
            step = dict(REPLY,reply_to=str(n-1),question="Next?")
            role = "clinical" if n%2 else "biomarkers"
            if n==relay.MAX_DEPTH:
                with self.assertRaises(ValueError):
                    hub.handle(role,request(str(n),step,ctx))
                step["question"]=None
            hub.handle(role,request(str(n),step,ctx))
        self.assertFalse(hub.view(str(n))["awaiting_reply"])

    def test_http_and_discovery(self):
        with relay.start() as server:
            self.assertEqual(server.server_address[0],"127.0.0.1")
            listener = threading.Thread(target=server.serve_forever, daemon=True)
            listener.start()
            try:
                def fetch(method, path, headers=None, body=None):
                    client = http.client.HTTPConnection(relay.HOST, server.server_port, timeout=4)
                    try:
                        client.request(method,path,body,headers or {})
                        res=client.getresponse()
                        return res.status,res.read()
                    finally:
                        client.close()
                code, body=fetch("GET",relay.CARD)
                self.assertEqual(code,200)
                self.assertFalse(any(k.encode() in body for k in server.keys.values()))
                self.assertEqual(json.loads(body)["supportedInterfaces"][0]["protocolVersion"],"1.0")
                self.assertEqual(fetch("POST","/rpc")[0],401)
                self.assertEqual(fetch("GET",relay.CARD,{"Origin":"https://example.org"})[0],404)
                headers={"Authorization":"Bearer "+server.keys["clinical"],"Content-Type":"application/json"}
                rpc={"jsonrpc":"2.0","method":"SendMessage","id":1,"params":{"message":request("first",QUERY)}}
                self.assertEqual(json.loads(fetch("POST","/rpc",headers,json.dumps(rpc))[1])["error"]["code"],-32009)
                headers["A2A-Version"]="1.0"
                self.assertEqual(json.loads(fetch("POST","/rpc",headers,json.dumps(rpc))[1])["result"]["message"]["role"], "ROLE_AGENT")
                self.assertEqual(json.loads(fetch("POST","/rpc",headers,"{")[1])["error"]["code"],-32700)
                self.assertEqual(fetch("POST","/rpc",headers,"x"*17000)[0],413)
            finally:
                server.shutdown()
                listener.join()

    def test_process_exchange(self):
        rows = demo()
        self.assertEqual([x["from"] for x in rows], ["clinical","biomarkers","clinical"])
        self.assertEqual(len({x["contextId"] for x in rows}),1)
        self.assertIn("78.9%",rows[0]["question"])
        self.assertIn("86.1%",rows[1]["answer"])
        self.assertEqual(rows[1]["reply_to"],rows[0]["messageId"])
        self.assertEqual(rows[2]["reply_to"],rows[1]["messageId"])
        self.assertEqual(rows[2]["outcome"],"unresolved")


if __name__ == "__main__":
    unittest.main()
