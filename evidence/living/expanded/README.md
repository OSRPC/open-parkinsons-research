# Expanded Parkinson publication metadata

**20 December 2026 · 137,265 source records · AI-assisted discovery; unscreened**

[Search on OSRPC.org](https://osrpc.org/library.html) · [Manifest, queries, counts and checksums](manifest.json) · [Existing reading lists](../README.md) · [Research databases and datasets](../../resources/README.md)

The expanded index contains **137,265 distinct source/identifier records**: 136,378 records retrieved from the dated Europe PMC search and 887 additional records preserved from OSRPC's earlier metadata tables. It contains metadata for **135,540 distinct PubMed identifiers**, including **106,846 identifiers not present in the earlier citation-metadata collection**. These are citation records, not independent studies, eligible evidence or completed scientific assessments. Multiple versions, preprints, notices, cohorts and related records remain separate until their relationships are verified.

The earlier **191,017 PubMed identifiers** are preserved in [pubmed](../pubmed/README.md). That query and the Europe PMC query differ in date, indexing and interpretation. Do not add these counts. An identifier-only record is different from searchable citation metadata.

## Collection and gaps

The source was the official [Europe PMC search API](https://www.ebi.ac.uk/europepmc/webservices/rest/search) with `resultType=lite`, JSON format, page size 1,000, cursor pagination and the base query:

```
TITLE_ABS:parkinson* OR MESH:"Parkinson Disease"
```

The run partitioned publication years into before 1970, the 1970s, 1980s, 1990s, 2000s, 2010s, each year 2020–2026, future-dated records and records without a year. Exact expressions, timestamps, page counts, raw counts, distinct counts, termination states and provider totals are retained for every partition in the manifest. Each query exhausted pagination. The unpartitioned count and sum of initial partition counts were 136,379.

**Known count gap:** the 2026 query initially reported 7,144 records but returned 7,143 distinct records after pagination. The total new retrieval is consequently 136,378. The cause was not established; changing or inconsistent provider results are possible. This is recorded as `complete_snapshot: false`, not silently treated as a complete retrieval. All other partition counts matched their initial provider totals. Counts matching does not prove a transactionally frozen or exhaustive literature database.

The search has no imposed language or year exclusion, but English terms, provider indexing and query interpretation introduce coverage bias. Provider titles and author strings are retained rather than independently translated or corrected. Results can include incidental matches, nonhuman studies, preprints, conference material, protocols, patents and publication notices. Full-text relevance and risk of bias have not been assessed.

## File format and matching

Each `part-*.json.gz` is a gzip-compressed JSON array of at most 2,000 records. The manifest lists its publication period, record count, compressed size and SHA-256 checksum. The period `Earlier snapshot additions` contains older metadata not matched to the new import by PMID or DOI. New records are deduplicated by exact provider source and identifier. The source pair is not a unique study or cohort identifier. DOI and PMID aliases can change and remain subject to source checking.

Fields: `record_source`, `record_id`, `pmid`, `doi`, `title`, `authors`, `journal`, `year`, `publication_type`, `url`, `notice`. Empty fields mean the provider did not supply a value. No abstracts, full articles, investigator contact details, sequences, participant-level data or controlled data were imported.

Existing notice flags are carried from the earlier OSRPC notice tables and supplemented by current provider publication-type labels. This is **not a fresh comprehensive integrity audit**. A blank flag does not establish that a paper is unaffected. Verify the journal, PubMed record, notice type, date and scope before using any finding. Preserve negative results and conflicting explanations.

## Search and verify locally

From the repository root, using Python 3.10+:

```sh
python scripts/reading_queue.py --check
python scripts/reading_queue.py --find mitochondria --limit 10
python scripts/reading_queue.py --find 43045742
```

The checker validates file checksums, source identifiers, record counts and earlier collections. It reports the provider count gap explicitly and does not confer scientific review. On the website, select a publication period before searching. Loading all periods downloads the full index; it can be slow on a mobile connection.

To repeat a partition search, use `scripts/discover_evidence.py --source literature --all --page-size 1000 --query '<exact request_params.query from manifest>' --output <new directory>`. Preserve every run manifest and compare counts, identifiers and failures. The provider may have changed since this snapshot. No new recurring job was created.

[Evidence policy](../../../docs/EVIDENCE_POLICY.md) · [Contribute a correction](https://github.com/OSRPC/open-parkinsons-research/issues/new/choose)
