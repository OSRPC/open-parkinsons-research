"""Fetch the latest available PMC Open Data figure files for a small review batch."""

import argparse
import hashlib
import json
import re
import time
import urllib.request
from pathlib import Path
from xml.etree import ElementTree as ET

BASE = "https://pmc-oa-opendata.s3.amazonaws.com/"
LIMIT = 24000000


def get(key):
    time.sleep(0.5)
    with urllib.request.urlopen(BASE + key, timeout=18) as response:
        data = response.read(LIMIT + 1)
    if len(data) > LIMIT:
        raise ValueError("size limit")
    return data


def fetch(pmc, folder, log):
    def record(**fields):
        print(json.dumps(dict(paper=pmc, **fields)), file=log, flush=True)

    listing = ET.fromstring(get("?list-type=2&prefix=" + pmc + "."))
    if listing.findtext("{*}IsTruncated") == "true":
        raise ValueError("incomplete listing")
    keys = [node.text for node in listing.findall(".//{*}Key")]
    versions = [
        int(k.split("/")[0].split(".")[1])
        for k in keys
        if re.fullmatch(pmc + r"\.\d+/[^/]+\.xml", k)
    ]
    if not versions:
        raise ValueError("no open XML")
    version = pmc + "." + str(max(versions))
    xml = version + "/" + version + ".xml"
    root = ET.fromstring(get(xml))
    doi = root.findtext(".//article-meta/article-id[@pub-id-type='doi']")
    title = root.find(".//article-meta/title-group/article-title")
    figures = root.findall(".//fig")
    record(
        status="source",
        source=BASE + xml,
        doi=doi,
        figures=len(figures),
        title="".join(title.itertext()) if title is not None else "",
    )
    saved = 0
    for i, fig in enumerate(figures, 1):
        label = fig.findtext("label") or fig.get("id") or str(i)
        cap = fig.find("caption")
        meta = dict(
            label=label,
            doi=doi,
            caption="".join(cap.itertext()) if cap is not None else "",
        )
        images = fig.findall(".//graphic")
        if not images:
            record(status="missing", reason="no graphic", **meta)
        for j, graphic in enumerate(images, 1):
            href = graphic.get("{http://www.w3.org/1999/xlink}href", "")
            key = version + "/" + href
            if key not in keys or not re.fullmatch(
                r"[a-zA-Z0-9._-]+\.(?:jpg|jpeg|png|tiff?|webp)", href, re.I
            ):
                record(
                    status="missing",
                    reason="no supported open raster",
                    href=href,
                    **meta,
                )
                continue
            path = folder / f"{version}_{i:03}_{j}.{href.split('.')[-1]}"
            try:
                raw = get(key)
                path.write_bytes(raw)
                record(
                    status="downloaded",
                    url=BASE + key,
                    file=path.name,
                    sha256=hashlib.sha256(raw).hexdigest(),
                    **meta,
                )
                saved += 1
            except Exception as exc:
                record(status="missing", url=BASE + key, reason=str(exc), **meta)
    print(pmc, doi, saved, "files for", len(figures), "figures", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("papers", nargs="+")
    args = parser.parse_args()
    args.folder.mkdir(parents=True, exist_ok=False)
    with (args.folder / "manifest.jsonl").open("w") as log:
        for paper in dict.fromkeys(args.papers):
            if not re.fullmatch(r"PMC[0-9]+", paper):
                parser.error("Expected PMC plus numeric ID")
            try:
                fetch(paper, args.folder, log)
            except Exception as error:
                print(
                    json.dumps(dict(paper=paper, status="blocked", reason=str(error))),
                    file=log,
                    flush=True,
                )
                print(paper, error, flush=True)
