# Research metadata discovery

This optional script expands the discovery queue behind the [living bibliography](../wiki/Bibliography.md). It retrieves **public metadata**, not articles or clinical recommendations, from the official Europe PMC and ClinicalTrials.gov APIs. Every imported record is unscreened.

Python 3.10+; no third-party package or credentials required. Run from the repository root:

```sh
python scripts/discover_evidence.py --source literature --output discovery-literature-sample
python scripts/discover_evidence.py --source trials --output discovery-trials-sample
```

By default the script collects only two pages. For a full pagination pass within the specified query and database, use a new directory:

```sh
python scripts/discover_evidence.py --source literature --all --output discovery-literature-full
python scripts/discover_evidence.py --source trials --all --output discovery-trials-full
```

A complete pass may be large. The script throttles requests and retries transient failures. It does not publish to GitHub or schedule a recurring job. Each successful run has a JSONL file and a manifest recording query, UTC time, page count, provider count, distinct source-record count and termination. Inspect the manifest before using the data; a count mismatch requires investigation. An interrupted or failed run must not be labelled complete.

The script deduplicates exact source identifiers only. Cross-source PMID, DOI and registry matching, screening and editorial review remain separate tasks. Indexed sources and searches do not cover all world literature and registries; supplement with WHO ICTRP, national registries, regional databases and citation searches. Do not copy full text, abstracts, contact details or controlled participant data into the repository. Respect API terms and attribution.

Official documentation: [Europe PMC REST API](https://europepmc.org/RestfulWebService), [ClinicalTrials.gov API](https://clinicaltrials.gov/data-api/api).

[December 2026 live searches and limitations](../evidence/living/METHODS.md) · [Topic queries](../evidence/living/topics/searches.json). The focused searches and registry retrieval were run with the discovery utility. The broad PubMed identifier collection used separate ESearch windows.

## Search and verify the shared bibliography

Run from the repository root with Python 3.10+ and the standard library. The following commands read local files. They do not contact providers or publish results.

```sh
python scripts/reading_queue.py --check
python scripts/reading_queue.py --topic katp --uncited --limit 5
python scripts/reading_queue.py --topic seeding --offset 5 --limit 5
python scripts/reading_queue.py --find 43045742
python scripts/reading_queue.py --find NCT02655315
python scripts/citation_map.py > /tmp/osrpc-mentions.csv
```

Search returns JSON lines. A numeric search is an exact PMID lookup. Other terms match text across columns. A PMID with no local metadata gives a link for source retrieval. Use the CSV stem as the topic. Results collapse repeated PMID or URL hits. An uncited row has no mapped context and may have been discussed under another identifier. The check tests snapshot counts, IDs, selected warning flags, overlaps and citation coverage. Run it without Python optimisation. It cannot verify scientific claims.

The citation map command rebuilds paths from the current checkout. Compare its output with the dated snapshot to find recent citations. Run against the recorded source revision to reproduce that snapshot. To refresh a topic, pass its exact query from searches.json to discover_evidence.py with --query, --all and a fresh output directory. Review provider totals, eligibility, identifiers and notices before publishing an updated snapshot. Existing agent write permissions remain unchanged.

**Italiano:** lo script raccoglie metadati pubblici per lo screening bibliografico; i risultati automatici non sono evidenze revisionate. Il manifesto distingue le ricerche limitate da quelle che hanno esaurito la paginazione. Non pubblica automaticamente.

**Español:** el script recopila metadatos públicos para el cribado bibliográfico; los resultados automáticos no constituyen evidencia revisada. El manifiesto distingue búsquedas limitadas de las que agotaron la paginación. No publica automáticamente.

## Expanded resource and publication index · 20 December 2026

The local reading tool also searches the compressed JSON metadata in [evidence/living/expanded](../evidence/living/expanded/README.md). Its check verifies checksums, source IDs and counts, while reporting the one-record provider gap. The [English resource directory](../evidence/resources/README.md) and [GEO series CSV](../evidence/resources/geo-series.csv) are separate dataset-discovery resources. Public metadata does not grant controlled-data access. No recurring schedule was added.
