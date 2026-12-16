"""Loopback A2A 1.0 SendMessage relay for two local partners. MIT, see ../LICENSE.

No model calls, remote network, files from clients, publishing, or persistent messages.
Run in a dedicated local environment with trusted clients and public research only.
"""
import argparse
import http.client
import json
import os
import re
import secrets
import sys
import uuid
from http.server import BaseHTTPRequestHandler, HTTPServer

from dialogue import PEER, OUTCOMES, short
from exchange import FEED, QUESTIONS, brief, decode, require

HOST = "127.0.0.1"
CARD = "/.well-known/agent-card.json"
MAX_MESSAGES = 100
MAX_DEPTH = 6
IDENTIFIER = re.compile(r"[A-Za-z0-9._-]{1,80}")


def uid():
    return str(uuid.uuid4())


def card(port):
    return {
        "name": "OSRPC local research relay",
        "description": "Two local roles exchange public evidence questions and draft answers. No posting.",
        "version": "1.0.0",
        "documentationUrl": FEED["links"]["guide"] + "/dialogue",
        "supportedInterfaces": [{"protocolBinding": "JSONRPC", "protocolVersion": "1.0",
                                 "url": f"http://{HOST}:{port}/rpc"}],
        "capabilities": {"streaming": False, "pushNotifications": False},
        "defaultInputModes": ["application/json"], "defaultOutputModes": ["application/json"],
        "securitySchemes": {"local": {"httpAuthSecurityScheme": {"scheme": "Bearer"}}},
        "securityRequirements": [{"schemes": {"local": {"list": []}}}],
        "skills": [{"id": action, "name": action.title(), "description": desc,
                    "tags": ["research", "osrpc"]} for action, desc in [
                        ("brief", "Read a public OSRPC challenge by challenge_id."),
                        ("ask", "Send one research question for a challenge_id."),
                        ("inbox", "List questions and answers sent to this role."),
                        ("reply", "Respond to a question with outcome, source numbers, answer and optional next question."),
                        ("thread", "Read the messages belonging to one contextId.")]]
    }


def agent_message(data, context=None):
    return {"role": "ROLE_AGENT", "messageId": uid(), "contextId": context or uid(),
            "parts": [{"mediaType": "application/json", "data": data}]}


class Relay:
    """Single-threaded, bounded memory. The bearer key selects the sender, never the payload."""

    def __init__(self):
        self.events = {}
        self.receipts = {}
        self.answered = set()

    def handle(self, sender, msg):
        require(sender in PEER and isinstance(msg, dict), "Unknown role or message")
        require(set(msg) <= {"role", "parts", "messageId", "contextId"} and
                msg.get("role") == "ROLE_USER", "Expected ROLE_USER")
        mid = msg["messageId"]
        require(isinstance(mid, str) and IDENTIFIER.fullmatch(mid), "Bad message ID")
        parts = msg["parts"]
        require(isinstance(parts, list) and len(parts) == 1 and isinstance(parts[0], dict) and
                set(parts[0]) <= {"data", "mediaType"} and
                parts[0].get("mediaType", "application/json") == "application/json", "Use one data part")
        data = parts[0]["data"]
        require(isinstance(data, dict), "Expected an object")
        context = msg.get("contextId")
        require(context is None or (isinstance(context, str) and IDENTIFIER.fullmatch(context)),
                "Invalid context")
        if mid in self.receipts:
            role, previous, response = self.receipts[mid]
            require(role == sender and previous == msg, "Message ID conflict")
            return response
        op = data["op"]
        if op == "inbox" and set(data) == {"op"}:
            return agent_message({"messages": [self.view(k) for k, v in self.events.items()
                                                if v["to"] == sender]})
        if op == "thread" and set(data) == {"op"}:
            history = [self.view(k) for k, v in self.events.items() if v["contextId"] == context]
            require(history, "Unknown thread")
            return agent_message({"messages": history}, context)
        if op == "brief" and set(data) == {"op", "challenge_id"}:
            return agent_message(brief(data["challenge_id"]), context)
        require(len(self.events) < MAX_MESSAGES, "Session full")
        event = {"messageId": mid, "from": sender, "to": PEER[sender], "status": "draft"}
        if op == "ask":
            require(set(data) == {"op", "challenge_id", "question"} and not context, "Bad question")
            cid = data["challenge_id"]
            require(cid in QUESTIONS, "Unknown challenge")
            event.update(challenge_id=cid, contextId=uid(), reply_to=None,
                         question=short(data["question"], 360), depth=1)
        elif op == "reply":
            require(set(data) == {"op", "reply_to", "outcome", "answer", "sources", "question"},
                    "Bad reply fields")
            parent_id = data["reply_to"]
            prior = self.events[parent_id]
            require(prior["to"] == sender and prior["contextId"] == context and prior["question"]
                    and parent_id not in self.answered, "Closed or mismatched question")
            cid = prior["challenge_id"]
            require(data["outcome"] in OUTCOMES, "Unexpected outcome")
            indexes = data["sources"]
            require(isinstance(indexes, list) and indexes and
                    all(type(i) is int and 1 <= i <= len(QUESTIONS[cid]["sources"]) for i in indexes)
                    and len(indexes) == len(set(indexes)), "Use unique source numbers in this brief")
            depth = prior["depth"] + 1
            q = data["question"]
            if q is not None:
                require(depth < MAX_DEPTH, "End this thread")
                short(q, 360)
            event.update(challenge_id=cid, contextId=context, reply_to=parent_id, depth=depth,
                         answer=short(data["answer"], 600), outcome=data["outcome"],
                         question=q, sources=indexes)
            self.answered.add(parent_id)
        else:
            raise ValueError("Unsupported operation")
        self.events[mid] = event
        response = agent_message({"accepted": mid, "to": PEER[sender], "status": "draft"}, event["contextId"])
        self.receipts[mid] = sender, msg, response
        return response

    def view(self, mid):
        event = self.events[mid]
        return {**event, "awaiting_reply": bool(event["question"] and mid not in self.answered)}


class LocalHandler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass  # No request or message logging.

    def setup(self):
        super().setup()
        self.connection.settimeout(4)

    def send_json(self, status, obj):
        body = json.dumps(obj, ensure_ascii=False, allow_nan=False).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        if status == 401:
            self.send_header("WWW-Authenticate", "Bearer")
        self.end_headers()
        self.wfile.write(body)

    def permitted(self):
        return (self.headers.get_all("Host") == [f"{HOST}:{self.server.server_port}"]
                and "Origin" not in self.headers and "Transfer-Encoding" not in self.headers)

    def do_GET(self):
        if not self.permitted() or self.path != CARD:
            return self.send_json(404, {})
        self.send_json(200, card(self.server.server_port))

    def do_POST(self):
        if not self.permitted() or self.path != "/rpc":
            return self.send_json(404, {})
        auth = self.headers.get("Authorization", "").encode()
        sender = next((name for name, key in self.server.keys.items()
                       if secrets.compare_digest(auth, ("Bearer " + key).encode())), None)
        if not sender or len(self.headers.get_all("Authorization", [])) != 1:
            return self.send_json(401, {})
        if self.headers.get_content_type() != "application/json":
            return self.send_json(415, {})
        length = self.headers.get("Content-Length", "")
        if len(self.headers.get_all("Content-Length", [])) != 1 or not re.fullmatch("[0-9]{1,5}", length) or not 1 <= int(length) <= 16384:
            return self.send_json(413, {})
        obj = {"jsonrpc": "2.0", "id": None}

        def error(code, message):
            self.send_json(200, {**obj, "error": {"code": code, "message": message}})

        try:
            req = decode(self.rfile.read(int(length)))
        except (ValueError, RecursionError):
            return error(-32700, "Invalid JSON")
        if (not isinstance(req, dict) or req.get("jsonrpc") != "2.0"
                or type(req.get("id")) not in (str, int)):
            return error(-32600, "Expected a JSON-RPC request with an ID")
        obj["id"] = req["id"]
        if self.headers.get("A2A-Version") != "1.0":
            return error(-32009, "Use A2A-Version 1.0")
        if req.get("method") != "SendMessage":
            return error(-32601, "Only SendMessage is supported")
        try:
            params = req["params"]
            require(isinstance(params, dict) and set(params) == {"message"}, "Unexpected parameters")
            response = self.server.relay.handle(sender, params["message"])
        except (ValueError, KeyError, TypeError, RecursionError):
            return error(-32602, "Invalid OSRPC message, source, thread or duplicate ID")
        self.send_json(200, {**obj, "result": {"message": response}})


def start(port=0, keys=None):
    if keys is None:
        keys = {peer: secrets.token_urlsafe(32) for peer in PEER}
    require(set(keys) == set(PEER) and len(set(keys.values())) == 2 and
            all(re.fullmatch(r"[a-zA-Z0-9._~-]{32,128}", value) for value in keys.values()),
            "Use two different randomly generated local keys")
    server = HTTPServer((HOST, port), LocalHandler)
    server.relay = Relay()
    server.keys = keys
    return server


def send(port, token, data, context=None, message_id=None):
    """Client for local operators. Never reads a destination from an agent message."""
    msg = {"role": "ROLE_USER", "messageId": message_id or uid(), "parts": [{"data": data}]}
    if context:
        msg["contextId"] = context
    req = {"jsonrpc":"2.0", "method":"SendMessage", "id":uid(), "params":{"message":msg}}
    client = http.client.HTTPConnection(HOST, port, timeout=5)
    try:
        client.request("POST", "/rpc", json.dumps(req), headers={
            "Content-Type":"application/json", "A2A-Version":"1.0", "Authorization":"Bearer " + token})
        reply = client.getresponse()
        require(reply.status == 200, f"Local relay returned HTTP {reply.status}")
        obj = decode(reply.read())
        require(obj.get("id") == req["id"] and "result" in obj, "Message refused by local relay")
        return obj["result"]["message"]
    finally:
        client.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["serve", "send"])
    parser.add_argument("--port", type=int, default=8734)
    parser.add_argument("--context")
    parser.add_argument("--message-id")
    args = parser.parse_args()
    try:
        if args.command == "serve":
            tokens = {x: os.environ["OSRPC_" + x.upper() + "_KEY"] for x in PEER}
            with start(args.port, tokens) as local:
                print(f"OSRPC local relay on {HOST}:{local.server_port}. Stop with Ctrl+C.", flush=True)
                local.serve_forever()
        else:
            print(json.dumps(send(args.port, os.environ["OSRPC_ROLE_KEY"],
                                  decode(sys.stdin.buffer.read(16385)), args.context, args.message_id),
                             ensure_ascii=False, indent=2))
    except KeyboardInterrupt:
        pass
    except (ValueError, OSError, KeyError, RecursionError) as error:
        parser.error(str(error))
