#!/usr/bin/env python3
"""Retrieve public bibliographic and trial metadata for an editorial screening queue.

No clinical advice, full articles, abstracts, contact details or patient-level data.
Python 3.10+ standard library only. See wiki/Bibliography.md for scope and limits.
"""
import argparse
import datetime as dt
import json
import pathlib
import time
import urllib.error
import urllib.parse
import urllib.request

EPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
CTG = "https://clinicaltrials.gov/api/v2/studies"
DEFAULT_QUERY = 'TITLE_ABS:parkinson* OR MESH:"Parkinson Disease"'

def get_json(url, params):
    request = urllib.request.Request(
        url + "?" + urllib.parse.urlencode(params),
        headers={"Accept": "application/json", "User-Agent": "OpenParkinsonsResearch/0.1 (public metadata research)"})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            if error.code not in {429, 500, 502, 503, 504} or attempt == 3:
                raise
            delay = error.headers.get("Retry-After", "")
            time.sleep(max(2 ** attempt, min(int(delay), 120)) if delay.isdigit() else 2 ** attempt)
        except (urllib.error.URLError, TimeoutError):
            if attempt == 3:
                raise
            time.sleep(2 ** attempt)

def literature_row(raw):
    source, identifier = raw.get("source"), raw.get("id")
    if not source or not identifier:
        raise ValueError("Missing Europe PMC source or record identifier")
    return {
        "source": "Europe PMC", "record_source": source, "record_id": identifier,
        "pmid": raw.get("pmid"), "doi": raw.get("doi"), "title": raw.get("title"),
        "authors": raw.get("authorString"), "journal": raw.get("journalTitle"),
        "year": raw.get("pubYear"), "publication_type": raw.get("pubType"),
        "url": "https://europepmc.org/article/" + urllib.parse.quote(source, safe="") + "/" + urllib.parse.quote(identifier, safe=""),
        "review_status": "unscreened"
    }

def trial_row(raw):
    protocol = raw.get("protocolSection", {})
    ident = protocol.get("identificationModule", {})
    status = protocol.get("statusModule", {})
    design = protocol.get("designModule", {})
    nct = ident.get("nctId")
    if not nct:
        raise ValueError("Missing NCT identifier")
    return {
        "source": "ClinicalTrials.gov", "nct_id": nct, "title": ident.get("briefTitle"),
        "conditions": protocol.get("conditionsModule", {}).get("conditions", []),
        "status": status.get("overallStatus"),
        "last_update_posted": status.get("lastUpdatePostDateStruct", {}).get("date"),
        "study_type": design.get("studyType"), "phases": design.get("phases", []),
        "enrollment": design.get("enrollmentInfo", {}).get("count"),
        "registry_results_posted": raw.get("hasResults"),
        "url": "https://clinicaltrials.gov/study/" + nct, "review_status": "unscreened"
    }

def collect(source, query, output, max_pages, page_size, fetch=get_json, pause=time.sleep):
    """Stream distinct source records; manifest distinguishes limited from exhausted searches."""
    if source == "literature":
        url, cursor, cursor_key, next_key = EPMC, "*", "cursorMark", "nextCursorMark"
        params = {"query": query, "format": "json", "resultType": "lite", "pageSize": page_size}
        records = lambda payload: payload["resultList"]["result"]
        total_key, convert = "hitCount", literature_row
        key = lambda row: (row["record_source"], row["record_id"])
    else:
        url, cursor, cursor_key, next_key = CTG, None, "pageToken", "nextPageToken"
        params = {"query.cond": query, "format": "json", "pageSize": page_size, "countTotal": "true"}
        records = lambda payload: payload["studies"]
        total_key, convert = "totalCount", trial_row
        key = lambda row: row["nct_id"]
    started = dt.datetime.now(dt.timezone.utc).isoformat()
    seen, seen_cursors = set(), set()
    pages = raw_count = 0
    reported_total = None
    termination = "page_limit"
    while max_pages is None or pages < max_pages:
        request_params = dict(params)
        if cursor:
            if cursor in seen_cursors:
                raise RuntimeError("Pagination cursor repeated unexpectedly")
            seen_cursors.add(cursor)
            request_params[cursor_key] = cursor
        payload = fetch(url, request_params)
        if pages == 0:
            reported_total = payload.get(total_key)
        batch = records(payload)
        pages += 1
        raw_count += len(batch)
        for record in batch:
            row = convert(record)
            identifier = key(row)
            if identifier not in seen:
                output.write(json.dumps(row, ensure_ascii=False) + "\n")
                seen.add(identifier)
        next_cursor = payload.get(next_key)
        if not next_cursor or (source == "literature" and next_cursor == cursor and not batch):
            termination = "pagination_exhausted"
            break
        if next_cursor == cursor:
            raise RuntimeError("Pagination cursor failed to advance")
        cursor = next_cursor
        if max_pages is None or pages < max_pages:
            pause(1)
    return {
        "source": source, "endpoint": url, "request_params": params,
        "started_utc": started, "finished_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "provider_reported_total": reported_total, "pages": pages,
        "raw_records": raw_count, "distinct_source_records": len(seen),
        "termination": termination,
        "count_matches_reported_total": len(seen) == reported_total if reported_total is not None else None,
        "scope": "Discovery only; no eligibility screening, cross-database matching or scientific review."
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", choices=["literature", "trials"], required=True)
    parser.add_argument("--query", help="Override the source-specific search expression")
    parser.add_argument("--output", type=pathlib.Path, required=True, help="New directory for an immutable run")
    parser.add_argument("--page-size", type=int, default=100)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--max-pages", type=int, default=2)
    mode.add_argument("--all", action="store_true", help="Follow pagination until exhausted; may be large")
    args = parser.parse_args()
    if not 1 <= args.page_size <= 1000 or args.max_pages < 1:
        parser.error("Use a page size 1–1000 and a positive page limit")
    query = args.query or (DEFAULT_QUERY if args.source == "literature" else "Parkinson Disease")
    args.output.mkdir(parents=True, exist_ok=False)
    partial = args.output / "records.jsonl.partial"
    try:
        with partial.open("w", encoding="utf-8") as handle:
            manifest = collect(args.source, query, handle, None if args.all else args.max_pages, args.page_size)
        partial.rename(args.output / "records.jsonl")
        (args.output / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(json.dumps(manifest, indent=2))
    except Exception as error:
        (args.output / "FAILED.txt").write_text(str(error) + "\n", encoding="utf-8")
        raise

if __name__ == "__main__":
    main()
