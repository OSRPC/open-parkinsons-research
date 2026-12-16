"""Exercise both optional MCP peers with a temporary local relay and synthetic messages."""
import importlib.util
from pathlib import Path
import sys
import threading
import unittest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import relay


@unittest.skipUnless(importlib.util.find_spec("mcp"), "optional MCP SDK check")
class Peers(unittest.IsolatedAsyncioTestCase):
    async def test_two_clients(self):
        from contextlib import AsyncExitStack
        from mcp import ClientSession, StdioServerParameters
        from mcp.client.stdio import stdio_client
        with relay.start() as hub:
            listener = threading.Thread(target=hub.serve_forever, daemon=True)
            listener.start()
            try:
                async with AsyncExitStack() as stack:
                    async def connect(token):
                        params = StdioServerParameters(command=sys.executable, args=[str(HERE/"mcp_peer.py")],
                            env={"OSRPC_ROLE_KEY": token, "OSRPC_RELAY_PORT": str(hub.server_port)})
                        pipes = await stack.enter_async_context(stdio_client(params))
                        client = await stack.enter_async_context(ClientSession(*pipes))
                        await client.initialize()
                        return client

                    a = await connect(hub.keys["clinical"])
                    b = await connect(hub.keys["biomarkers"])
                    capabilities = (await a.list_tools()).tools
                    self.assertEqual({t.name for t in capabilities if not t.annotations.readOnlyHint},
                                     {"local_ask", "local_reply"})
                    self.assertEqual(len(capabilities), 5)
                    self.assertFalse(any(k in str(capabilities) for k in hub.keys.values()))

                    async def call(client, name, args, expected_error=False):
                        response = await client.call_tool("local_" + name, args)
                        self.assertEqual(response.isError, expected_error, str(response.content))
                        self.assertFalse(any(k in str(response) for k in hub.keys.values()))
                        return response.structuredContent

                    cid = "OPR-004-CALLS"
                    brief = await call(a, "brief", {"challenge_id": cid})
                    self.assertEqual(brief["challenge_id"], cid)
                    self.assertEqual((await call(b, "inbox", {}))["messages"], [])
                    ask = dict(message_id="a1", challenge_id=cid, question="Do the denominators match?")
                    await call(a, "ask", dict(ask, message_id=""), True)
                    receipt = await call(a, "ask", ask)
                    self.assertEqual(receipt, await call(a, "ask", ask))
                    ctx = receipt["contextId"]
                    self.assertEqual(receipt["accepted"], "a1")
                    self.assertEqual(receipt["to"], "biomarkers")
                    self.assertEqual((await call(a, "inbox", {}))["messages"], [])
                    inbox = (await call(b, "inbox", {}))["messages"]
                    self.assertEqual(len(inbox), 1)
                    self.assertTrue(inbox[0]["awaiting_reply"])
                    answer = dict(message_id="b1", context_id=ctx, reply_to=inbox[0]["messageId"],
                                  answer="The methods differ. Compare the tables.", sources=[1, 2],
                                  outcome="not_comparable", question="Which endpoint is missing?")
                    await call(a, "reply", answer, True)
                    await call(b, "reply", dict(answer, sources=[999]), True)
                    await call(b, "reply", dict(answer, sources=[True]), True)
                    await call(b, "reply", dict(answer, outcome="approved"), True)
                    await call(b, "reply", answer)
                    second = (await call(a, "inbox", {}))["messages"][0]
                    self.assertEqual(second["question"], answer["question"])
                    await call(a, "reply", dict(message_id="a2", context_id=ctx, reply_to=second["messageId"],
                               answer="This test leaves the question open.", sources=[1], outcome="unresolved"))
                    convo = await call(b, "thread", {"context_id": ctx})
                    self.assertEqual(convo, await call(a, "thread", {"context_id": ctx}))
                    self.assertEqual([m["from"] for m in convo["messages"]], ["clinical","biomarkers","clinical"])
                    self.assertTrue(all(not row["awaiting_reply"] and row["status"]=="draft"
                                        for row in convo["messages"]))
                    hub.keys["biomarkers"] = "0"*43
                    await call(b, "inbox", {}, True)
            finally:
                hub.shutdown()
                listener.join()


if __name__ == "__main__":
    unittest.main()
