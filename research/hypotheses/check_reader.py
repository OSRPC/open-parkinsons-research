"""Run with python3 research/hypotheses/check_reader.py before publishing cards."""
import datetime
import json
import re
from pathlib import Path

here = Path(__file__).parent
def read(name):
    return json.loads((here / name).read_text(encoding="utf-8"))

def validate(book, hypotheses):
    def require(ok, key):
        if not ok:
            raise ValueError(f"Check reader data for {key}")
    require(book["version"] == "1.0", "version")
    require(set(book["cards"]) == {h["id"] for h in hypotheses}, "coverage")
    for h in hypotheses:
        key = h["id"]
        c = book["cards"][key]
        require(c["updated"] == h["updated"], key + " revision")
        datetime.date.fromisoformat(c["updated"])
        for doi in h["sources"]:
            label = book["citations"].get(doi, "")
            require(re.fullmatch(r"10\.\d{4,9}/[^\s?#]+", doi) and
                    re.search(r".+ \(\d{4}\)", label), key + " " + doi)
        require(c["study"] in h["sources"] and c["journal"].strip(), key)
        if "related" in c:
            require(c["related"] in h["sources"] and c["relatedJournal"].strip(), key)
        for lang in ("en", "it", "es"):
            row = c[lang]
            for field in ("topic", "question", "context", "observed", "limit", "test", "change"):
                value = row.get(field)
                require(isinstance(value, str) and 0 < len(value.strip()) <= 600
                        and "<" not in value, f"{key} {lang} {field}")
            q = row["question"]
            require(q.count("?") == 1 and q.endswith("?") and len(q) <= 165
                    and (lang != "es" or "¿" in q), key + " " + lang)
        require(len({c[lang]["question"] for lang in ("en", "it", "es")}) == 3, key)

if __name__ == "__main__":
    book = read("reader.json")
    validate(book, read("register.json")["hypotheses"])
    print(f'{len(book["cards"])} trilingual cards, {len(book["citations"])} reference labels')
