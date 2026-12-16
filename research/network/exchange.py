"""OSRPC partner tools. Local files only. MIT, see ../LICENSE."""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

HERE = Path(__file__).resolve().parent
RESEARCH = HERE.parent
sys.path.insert(0, str(RESEARCH))
import workbench  # noqa: E402


def require(ok, message):
    if not ok:
        raise ValueError(message)


def unique_pairs(items):
    result = {}
    for key, value in items:
        require(key not in result, "Duplicate JSON field")
        result[key] = value
    return result


def decode(raw):
    return json.loads(raw.decode("utf-8"), object_pairs_hook=unique_pairs)


FEED = decode((HERE / "challenges.json").read_bytes())
QUESTIONS = {row["challenge_id"]: row for row in FEED["challenges"]}
LINK_SCHEMA = decode((HERE / "link.schema.json").read_bytes())
RELATIONS = LINK_SCHEMA["properties"]["relationship"]["enum"]
OVERLAP = LINK_SCHEMA["properties"]["evidence_overlap"]["enum"]
BASE = FEED["baseline_commit"]


def question(cid):
    require(cid in QUESTIONS, "Unknown challenge ID")
    return QUESTIONS[cid]


def listing():
    return [{k: row[k] for k in ("challenge_id", "task_id", "topic", "question", "status")}
            for row in QUESTIONS.values()]


def brief(cid):
    """First reading. Omit the prior result, comparison rule and reviewer instructions."""
    row = question(cid)
    fields = ("challenge_id", "task_id", "topic", "question", "checks", "sources")
    return {**{k: row[k] for k in fields}, "baseline_commit": BASE,
            "scope": FEED["scope"], "citation": FEED["output"]["citation"],
            "instruction": "Save a local first extraction. Record uncertainty, gaps and contrary evidence. Return it to the human operator without posting."}


def blank(cid):
    row = question(cid)
    record = workbench.draft(workbench.TASKS[row["task_id"]])
    record["sources"][0]["url"] = row["sources"][0]["url"]
    record["method"] = f"{cid} @ {BASE}. "
    return record


def archive_files():
    """Only the project's two public draft folders, never user-supplied paths."""
    for stream in ("clinical", "biomarkers"):
        directory = RESEARCH / "findings" / stream
        if directory.resolve() != directory:
            continue
        for path in sorted(directory.glob("????-??-??-OPR-*.json")):
            if path.is_file() and not path.is_symlink():
                yield path


def parent(cid):
    row = question(cid)
    suffix = "/" + BASE + "/research/"
    target = row["prior_draft"].split(suffix)[-1]
    for path in archive_files():
        if path.relative_to(RESEARCH).as_posix() != target:
            continue
        data = path.read_bytes()
        # Git uses its blob identifier for version matching. It is not a signature.
        head = b"blob " + str(len(data)).encode() + bytes([0])
        blob = hashlib.sha1(head + data, usedforsecurity=False).hexdigest()
        require(blob == row["prior_draft_blob_sha"], "Parent changed. Use the pinned public version for comparison.")
        result = decode(data)
        require(result["task_id"] == row["task_id"], "Parent task mismatch")
        return {"draft": result, "source": row["text_for_review"],
                "blob_sha": blob, "decision_rule": row["decision_rule"], "handoff": row["handoff"]}
    raise ValueError("Pinned parent missing. Use a full checkout of the research archive.")


def references(result):
    """Shared citations are leads only. Keep full URLs except for page fragments."""
    return {s["url"].split("#")[0] for s in result["sources"]}


def related(cid):
    row = question(cid)
    original = parent(cid)["draft"]
    refs = references(original)
    matches = []
    for path in archive_files():
        relative = path.relative_to(RESEARCH).as_posix()
        if row["prior_draft"].endswith("/research/" + relative):
            continue
        result = decode(path.read_bytes())
        shared = sorted(refs & references(result))
        if not shared and result["task_id"] != row["task_id"]:
            continue
        matches.append({"record": path.stem, "task_id": result["task_id"],
                        "checked_on": result["checked_on"], "status": result["status"],
                        "common_source_urls": shared, "open_check": result["challenge"],
                        "url": FEED["repository"] + "/blob/main/research/" + relative})
    return {"basis": "Same question or exact shared source URL ignoring page fragments in the local archive. Check cohort overlap and study identity separately.",
            "matches": sorted(matches, key=lambda x: (len(x["common_source_urls"]), x["checked_on"]), reverse=True)}


def digest_for(cid, raw):
    record = decode(raw)
    require(isinstance(record, dict), "Expected a draft object")
    workbench.check(record)
    require(record["task_id"] == question(cid)["task_id"], "Wrong task for this challenge")
    method = record["method"]
    require(cid in method and BASE in method, "Include challenge ID and baseline commit in method")
    require(method.replace(cid, "").replace(BASE, "").strip(" @.,-"), "Describe the extraction method")
    for item in record["sources"]:
        require(item["url"].startswith("https://") and urlsplit(item["url"]).username is None,
                "Use public HTTPS links without credentials")
    return hashlib.sha256(raw).hexdigest()


def validate(cid, raw, link):
    digest = digest_for(cid, raw)
    require(isinstance(link, dict) and set(link) == set(LINK_SCHEMA["required"]), "Unexpected comparison fields")
    require(link["status"] == "draft", "Drafts only")
    require(link["challenge_id"] == cid, "Wrong challenge")
    require(link["prior_draft_blob_sha"] == question(cid)["prior_draft_blob_sha"], "Wrong parent version")
    require(link["draft_sha256"] == digest, "Draft bytes changed. Check again and regenerate the comparison.")
    require(type(link["prior_draft_seen_before_extraction"]) in (bool, type(None)), "Use true, false or null")
    require(link["relationship"] in RELATIONS and link["evidence_overlap"] in OVERLAP, "Unknown classification")
    require(all(workbench.filled(link[k]) for k in ("reason", "next_check")), "Explain the relationship and next check")


def compare(cid, raw, seen, relation, overlap, reason, next_check):
    result = dict(status="draft", challenge_id=cid, prior_draft_blob_sha=question(cid)["prior_draft_blob_sha"],
                  draft_sha256=digest_for(cid, raw), prior_draft_seen_before_extraction=seen,
                  relationship=relation, evidence_overlap=overlap, reason=reason, next_check=next_check)
    validate(cid, raw, result)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="action", required=True)
    subs.add_parser("list")
    commands = {"brief": brief, "draft": blank, "parent": parent, "related": related}
    for action in (*commands, "compare", "check"):
        sub = subs.add_parser(action)
        sub.add_argument("id", choices=QUESTIONS)
        if action in ("compare", "check"):
            sub.add_argument("draft", type=Path)
        if action == "compare":
            sub.add_argument("--seen", choices=["yes", "no", "unknown"], required=True)
            sub.add_argument("--relation", choices=RELATIONS, required=True)
            sub.add_argument("--overlap", choices=OVERLAP, required=True)
            sub.add_argument("--reason", required=True)
            sub.add_argument("--next-check", required=True)
        if action == "check":
            sub.add_argument("link", type=Path)
    args = parser.parse_args()
    try:
        if args.action == "list":
            result = listing()
        elif args.action in commands:
            result = commands[args.action](args.id)
        elif args.action == "compare":
            seen = {"yes": True, "no": False, "unknown": None}[args.seen]
            result = compare(args.id, args.draft.read_bytes(), seen, args.relation,
                             args.overlap, args.reason, args.next_check)
        else:
            validate(args.id, args.draft.read_bytes(), decode(args.link.read_bytes()))
            result = {"status": "draft", "structure_and_version_match": True,
                      "pending": "Human verification of sources, privacy, interpretation and independent review"}
    except (ValueError, KeyError, TypeError, OSError, RecursionError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
