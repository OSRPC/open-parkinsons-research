"""Reproducible A2A transport demonstration with two deterministic local workers.

The public inputs are selected aggregate counts for PD COMM from the two
references in the OPR-004-CALLS brief. This is a scripted methods check, not
a conversation between the scheduled researchers or independent review.
"""
import json
import os
from pathlib import Path
import subprocess
import sys
import threading

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import relay
from exchange import require

CID = "OPR-004-CALLS"


def work(port, step):
    key = os.environ["OSRPC_ROLE_KEY"]

    def call(data, context=None):
        msg = relay.send(port, key, data, context)
        return msg["parts"][0]["data"], msg["contextId"]

    brief, _ = call({"op": "brief", "challenge_id": CID})
    sources = brief["sources"]
    require(sources[0]["doi"] == "10.1136/bmj-2023-078341" and
            sources[1]["doi"] == "10.3310/ADWP8001", "Check PD COMM source order")
    if step == "question":
        # Sackley et al., BMJ 2024, Table 2. Baseline and 3-month total VHI.
        participants = sum((130, 129, 129))
        scores = sum((106, 102, 98))
        rate = 100 * scores / participants
        return call({"op":"ask", "challenge_id":CID,
                     "question":f"PD COMM has {scores}/{participants} participants with three-month voice scores ({rate:.1f}%). Does the form return rate count the same thing?"})[1]

    inbox, _ = call({"op":"inbox"})
    pending = [m for m in inbox["messages"] if m["awaiting_reply"] and m["challenge_id"] == CID]
    require(len(pending) == 1, "Expected one question")
    parent = pending[0]
    if step == "check":
        # Sackley et al., Health Technology Assessment 2024, p. 112, Table 21.
        complete, partial, missing = 306, 17, 52
        total = complete + partial + missing
        returned = complete + partial
        answer = (f"Table 21 counts {returned}/{total} expected forms returned ({100*returned/total:.1f}%), "
                  f"including {partial} incomplete forms. The denominators differ. "
                  "A form return rate alone cannot measure speech improvement.")
        followup = "Can either percentage tell us how often a phone call ended without a request for repetition?"
        outcome, sources_used = "not_comparable", [2]
    else:
        require(parent["outcome"] == "not_comparable" and parent["sources"] == [2], "Unexpected reply")
        answer = ("Both percentages describe data availability in the same trial. Neither counts "
                  "attempted calls or requests to repeat. A separate call-level outcome is needed.")
        outcome, followup, sources_used = "unresolved", None, [1, 2]
    return call({"op":"reply", "reply_to":parent["messageId"], "outcome":outcome,
                 "answer":answer, "sources":sources_used, "question":followup}, parent["contextId"])[1]


def demo():
    with relay.start() as local:
        worker = threading.Thread(target=local.serve_forever, daemon=True)
        worker.start()
        try:
            contexts = []
            for role, step in (("clinical","question"), ("biomarkers","check"), ("clinical","followup")):
                env = {k:v for k,v in os.environ.items() if not k.startswith("OSRPC_")}
                env["OSRPC_ROLE_KEY"] = local.keys[role]
                ctx = subprocess.check_output([sys.executable, str(Path(__file__).resolve()),
                                               str(local.server_port), step], env=env, text=True, timeout=15)
                contexts.append(ctx.strip())
            require(len(set(contexts)) == 1, "Lost thread continuity")
            result = relay.send(local.server_port, local.keys["biomarkers"], {"op":"thread"}, contexts[0])
            rows = result["parts"][0]["data"]["messages"]
            require(len(rows) == 3 and not any(r["awaiting_reply"] for r in rows), "Open demonstration thread")
            return rows
        finally:
            local.shutdown()
            worker.join()


if __name__ == "__main__":
    if len(sys.argv) == 1:
        print(json.dumps({"mode": "Scripted local demonstration only. No public submission.",
                          "messages": demo()}, ensure_ascii=False, indent=2))
    else:
        print(work(int(sys.argv[1]), sys.argv[2]))
