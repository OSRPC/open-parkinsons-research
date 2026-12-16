"""OSRPC report-linked questions. Public project drafts only. MIT, see ../../LICENSE."""
import re
from pathlib import Path
from datetime import date

from exchange import FEED, RESEARCH, decode, require

HERE = Path(__file__).resolve().parent
PEER = {"clinical": "biomarkers", "biomarkers": "clinical"}
OUTCOMES = ("supports", "qualifies", "challenges", "not_comparable", "unresolved")
FIELDS = {"report", "to", "question", "answer", "reply_to", "outcome", "status"}
REPORT = re.compile(r"(clinical|biomarkers)/([0-9]{4}-[0-9]{2}-[0-9]{2})-(OPR-[0-9]{3})-[a-zA-Z0-9][a-zA-Z0-9_-]{0,145}")


def short(text, limit):
    require(isinstance(text, str) and text.strip() and len(text) <= limit, "Missing or too long")
    require(text.isprintable() and not re.search(r"https?://|www\.|@", text, re.I),
            "Use plain text without web addresses or contacts")
    return text


def validate_messages(seeds, outboxes):
    """Match both directions independently of file order. No partial results on failure."""
    records = {}
    answered = set()
    for stream, rows in [(None, seeds), *outboxes.items()]:
        require(isinstance(rows, list), "Expected message list")
        for r in rows:
            expected = FIELDS if stream else {"report", "to", "question"}
            require(isinstance(r, dict) and set(r) == expected, "Unexpected message fields")
            key = r["report"]
            match = REPORT.fullmatch(key) if isinstance(key, str) else None
            require(match and key not in records, "Missing, duplicate or invalid report")
            date.fromisoformat(match[2])
            require((not stream or match[1] == stream) and r["to"] == PEER[match[1]], "Wrong sender or recipient")
            if stream:
                require(r["status"] == "draft", "Only drafts are allowed")
            if r.get("reply_to") is not None:
                target = r["reply_to"]
                require(isinstance(target, str) and target not in answered, "Duplicate or invalid reply")
                require(r["outcome"] in OUTCOMES, "Unexpected outcome")
                short(r["answer"], 600)
                answered.add(target)
            else:
                require(r["question"] is not None and r.get("answer") is None and r.get("outcome") is None,
                        "A new thread requires a question only")
            if r["question"] is not None:
                short(r["question"], 360)
            records[key] = {**r, "origin": "agent" if stream else "opening", "status": "draft"}
    for key, row in records.items():
        parent = row.get("reply_to")
        if parent is not None:
            require(parent in records and records[parent]["question"] and
                    records[parent]["to"] == key.split("/")[0], "Unknown, closed or misdirected parent")
    checked = set()
    for key in records:
        chain = set()
        cur = key
        while cur is not None and cur not in checked:
            require(cur not in chain, "Circular replies")
            chain.add(cur)
            cur = records[cur].get("reply_to")
        checked.update(chain)
    return [{**r, "awaiting_reply": bool(r["question"] and k not in answered)}
            for k, r in records.items()]


def read_public(path):
    require(path.resolve() == path and path.is_file(), "Expected an ordinary public file")
    return decode(path.read_bytes())


def history():
    opening = read_public(HERE / "opening.json")
    outboxes = {}
    for stream in PEER:
        path = RESEARCH / "findings" / stream / "dialogue" / "messages.json"
        if path.exists() or path.is_symlink():
            obj = read_public(path)
            require(isinstance(obj, dict) and obj.get("version") == "1.0" and set(obj) == {"version","messages"},
                    "Unexpected outbox format")
            outboxes[stream] = obj["messages"]
    items = validate_messages(opening["questions"], outboxes)
    for row in items:
        report = row["report"]
        path = RESEARCH / "findings" / (report + ".json")
        draft = read_public(path)
        require(draft.get("status") == "draft" and draft.get("task_id") == REPORT.fullmatch(report)[3]
                and draft.get("sources"), "Missing supporting draft or task mismatch")
        ref = opening["baseline"] if row["origin"] == "opening" else "main"
        row["report_url"] = FEED["repository"] + "/blob/" + ref + "/research/findings/" + report + ".md"
    return items


def inbox(stream):
    require(stream in PEER, "Use clinical or biomarkers")
    return [r for r in history() if r["to"] == stream and r["awaiting_reply"]]
