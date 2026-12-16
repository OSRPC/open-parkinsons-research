"""Inspect local OSRPC dialogue from research/network or the repository root."""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import dialogue

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("view", choices=["all", *dialogue.PEER], nargs="?", default="all")
args = parser.parse_args()
rows = dialogue.history() if args.view == "all" else dialogue.inbox(args.view)
print(json.dumps(rows, ensure_ascii=False, indent=2))
