"""Build the initial queue from cited.csv. Preserve existing assignments on refresh."""

import csv
from pathlib import Path
import sys

SEEDS = {
    "computation": ["43045742", "33229413", "22902720", "21689107"],
    "genetics": ["35441806", "43181067", "34099060", "40114783"],
    "causal": ["20550572", "24082145", "25732816"],
    "challenger": ["41837580", "40082616", "35324301"],
    "design": ["31276792", "16299504", "41604476", "41996516"],
    "discovery": ["33682798", "33760024"],
    "clinical": ["38902546", "42865036"],
}


def build(source, queue):
    def read(path):
        with path.open(encoding="utf-8-sig", newline="") as stream:
            return list(csv.DictReader(stream))

    rows = read(queue) if queue.exists() else []
    ids = {x["key"] for x in rows}
    by_role = {role: sum(x["role"] == role for x in rows) for role in SEEDS}
    records = read(source)

    def add(row, role):
        key = "PMID" + row["pmid"] if row["pmid"] else row["doi"].lower()
        if not key:
            raise ValueError("Missing identifier")
        if key in ids:
            return
        ids.add(key)
        by_role[role] += 1
        rows.append(
            dict(
                role=role,
                position=by_role[role],
                key=key,
                pmc=row["pmc"],
                doi=row["doi"],
                year=row["year"],
                triage=row["action"],
            )
        )

    indexed = {r["pmid"]: r for r in records}
    for role, pmids in SEEDS.items():
        for pmid in pmids:
            if pmid in indexed:
                add(indexed[pmid], role)

    def priority(r):
        first = any(
            token in r["context"]
            for token in ("HYP-002", "HYP-006", "bioelectrical-restoration", "OPR-005")
        )
        return not first, not bool(r["notices"]), r["year"], r["pmid"], r["doi"]

    for row in sorted(records, key=priority):
        add(row, min(by_role, key=by_role.get))
    with queue.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(sorted(rows, key=lambda x: (x["role"], int(x["position"]))))
    print(by_role)


if __name__ == "__main__":
    build(Path(sys.argv[1]), Path(sys.argv[2]))
