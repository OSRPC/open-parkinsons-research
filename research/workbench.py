"""Offline workspace for published aggregate evidence. MIT, see LICENSE."""
import argparse
import json
from datetime import date
from decimal import Decimal
from pathlib import Path
from urllib.parse import urlsplit

HERE = Path(__file__).resolve().parent


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


QUEUE = read(HERE / "tasks.json")
TASKS = {t["id"]: t for t in QUEUE["tasks"]}
SCHEMA = read(HERE / "result.schema.json")


def draft(task):
    result = dict.fromkeys(SCHEMA["required"], "")
    result.update(version=QUEUE["version"], task_id=task["id"], status="draft",
                  sources=[dict(url=task["sources"][0], locator="", access="")])
    return result


def require(test, message):
    if not test:
        raise ValueError(message)


def filled(value):
    return isinstance(value, str) and value.strip()


def check(result):
    require(isinstance(result, dict) and set(result) == set(SCHEMA["required"]),
            "Use exactly the fields in result.schema.json")
    for key in result:
        if key != "sources":
            require(filled(result[key]), f"Missing or invalid {key}")
    require(result["task_id"] in TASKS, "Unknown task")
    require(result["version"] == QUEUE["version"], "Wrong version")
    require(result["status"] == "draft", "Only drafts can be submitted")
    day = result["checked_on"]
    require(date.fromisoformat(day).isoformat() == day, "Use YYYY-MM-DD")
    sources = result["sources"]
    require(isinstance(sources, list) and sources, "Add at least one source")
    spec = SCHEMA["properties"]["sources"]["items"]
    for s in sources:
        require(isinstance(s, dict) and set(s) == set(spec["required"])
                and all(filled(v) for v in s.values()), "Incomplete source")
        url = urlsplit(s["url"])
        require(url.scheme == "https" and url.hostname and not url.username
                and not any(c.isspace() for c in s["url"]), "Use public HTTPS links")
        require(s["access"] in spec["properties"]["access"]["enum"], "Unknown source type")


def reproduce():
    # PMID 36449420, abstract, Results. Published rounded changes.
    treated, control, published = map(Decimal, ("15.6", "6.3", "9.3"))
    delta = treated - control
    require(delta == published, "Check the extracted means and reported difference")
    print(f"OPR-001 | week 36 MDS-UPDRS | {treated} - {control} = {delta:+} points")
    print("Greater worsening on deferiprone. Arithmetic check only, no CI estimation.")
    print("Source https://pubmed.ncbi.nlm.nih.gov/36449420/")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("list")
    commands.add_parser("reproduce")
    for name in ("show", "draft"):
        commands.add_parser(name).add_argument("task", choices=TASKS)
    commands.add_parser("check").add_argument("file", type=Path)
    args = parser.parse_args()
    if args.action == "list":
        for task in TASKS.values():
            print(task["id"], task["status"], task["question"])
    elif args.action in ("show", "draft"):
        task = TASKS[args.task]
        print(json.dumps(draft(task) if args.action == "draft" else task,
                         indent=2, ensure_ascii=False))
    elif args.action == "reproduce":
        reproduce()
    else:
        try:
            check(read(args.file))
        except (ValueError, OSError) as exc:
            parser.error(str(exc))
        print("Draft structure OK. Privacy, sources and scientific interpretation need human review.")


if __name__ == "__main__":
    main()
