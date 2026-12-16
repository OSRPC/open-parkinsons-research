"""Offline regression tests. Run with python research/network/test_exchange.py."""
import importlib.util
import json
import sys
import unittest

import exchange as e


class NetworkTests(unittest.TestCase):
    def setUp(self):
        self.cid = next(iter(e.QUESTIONS))
        record = e.blank(self.cid)
        for key in record:
            if record[key] == "":
                record[key] = "Format test only"
        record["checked_on"] = "2026-12-16"
        record["sources"][0].update(locator="Fixture", access="abstract")
        record["method"] += "Synthetic format test"
        self.record = record
        self.raw = json.dumps(record).encode()
        self.link = e.compare(self.cid, self.raw, False, "unresolved", "unclear", "Fixture", "Verify")

    def test_questions_and_sources(self):
        rows = e.FEED["challenges"]
        self.assertEqual(len(rows), len(e.QUESTIONS))
        self.assertEqual(set(e.QUESTIONS), set(e.LINK_SCHEMA["properties"]["challenge_id"]["enum"]))
        self.assertEqual({q["task_id"] for q in rows}, set(e.workbench.TASKS))
        for cid, row in e.QUESTIONS.items():
            first = e.brief(cid)
            self.assertNotIn("prior_draft", first)
            self.assertNotIn("decision_rule", first)
            self.assertTrue(all(s["url"].startswith("https://") and s["locator"] for s in first["sources"]))
            self.assertEqual(e.blank(cid)["task_id"], row["task_id"])
            self.assertEqual(e.parent(cid)["blob_sha"], row["prior_draft_blob_sha"])
            self.assertEqual(e.parent(cid)["draft"]["status"], "draft")
            self.assertIn("matches", e.related(cid))

    def test_integrity(self):
        e.validate(self.cid, self.raw, self.link)
        with self.assertRaises(ValueError):
            e.validate(self.cid, self.raw + b" ", self.link)
        with self.assertRaises(ValueError):
            e.parent("../unknown")
        with self.assertRaises(ValueError):
            e.decode(b'{"status":"draft","status":"reviewed"}')
        for change in (dict(status="reviewed"), dict(reason="  "), dict(next_check=""),
                       dict(extra=True), dict(relationship="approved"), dict(evidence_overlap="same"),
                       dict(prior_draft_seen_before_extraction=1), dict(challenge_id="unknown"),
                       dict(prior_draft_blob_sha="0" * 40)):
            with self.subTest(change=change), self.assertRaises(ValueError):
                e.validate(self.cid, self.raw, {**self.link, **change})

    def test_bad_drafts(self):
        for change in (dict(task_id="unknown"), dict(status="reviewed"), dict(method="missing ID"),
                       dict(checked_on="2026-02-31"), dict(sources=[]), dict(disclosure=""),
                       dict(sources=[dict(url="http://example.org/", locator="Test", access="abstract")])):
            with self.subTest(change=change), self.assertRaises(ValueError):
                e.digest_for(self.cid, json.dumps({**self.record, **change}).encode())

    @unittest.skipUnless(importlib.util.find_spec("jsonschema"), "optional JSON Schema check")
    def test_schemas(self):
        from jsonschema import Draft202012Validator
        for schema, obj in ((e.LINK_SCHEMA, self.link), (e.workbench.SCHEMA, self.record)):
            Draft202012Validator.check_schema(schema)
            Draft202012Validator(schema).validate(obj)
        validator = Draft202012Validator(e.LINK_SCHEMA)
        self.assertFalse(validator.is_valid({**self.link, "prior_draft_blob_sha": "0"*40}))


@unittest.skipUnless(importlib.util.find_spec("mcp"), "optional MCP SDK check")
class ConnectionTests(unittest.IsolatedAsyncioTestCase):
    async def test_local_client(self):
        from mcp import ClientSession, StdioServerParameters
        from mcp.client.stdio import stdio_client
        config = StdioServerParameters(command=sys.executable, args=[str(e.HERE / "mcp_server.py")])
        async with stdio_client(config) as (read, write):
            async with ClientSession(read, write) as client:
                await client.initialize()
                tools = (await client.list_tools()).tools
                self.assertEqual({t.name for t in tools}, {"list_challenges", "get_brief", "prior_draft",
                                                            "related_findings", "draft_template", "research_dialogue"})
                self.assertTrue(all(t.annotations.readOnlyHint for t in tools))
                response = await client.call_tool("list_challenges", {})
                self.assertFalse(response.isError)
                for view in ("all", "clinical", "biomarkers"):
                    dialogue = await client.call_tool("research_dialogue", {"view": view})
                    self.assertFalse(dialogue.isError)
                for cid in e.QUESTIONS:
                    for name in ("get_brief", "prior_draft", "related_findings", "draft_template"):
                        result = await client.call_tool(name, {"challenge_id": cid})
                        self.assertFalse(result.isError)
                        self.assertTrue(result.content)
                        if name == "get_brief":
                            self.assertEqual(result.structuredContent, e.brief(cid))
                self.assertTrue((await client.call_tool("get_brief", {"challenge_id":"../bad"})).isError)


if __name__ == "__main__":
    unittest.main()
