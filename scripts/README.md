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

Status: initial implementation; live integration run and automated tests pending. No claim is made that an exhaustive import has already occurred.

**Italiano:** lo script raccoglie metadati pubblici per lo screening bibliografico; i risultati automatici non sono evidenze revisionate. Il manifesto distingue le ricerche limitate da quelle che hanno esaurito la paginazione. Non pubblica automaticamente.

**Español:** el script recopila metadatos públicos para el cribado bibliográfico; los resultados automáticos no constituyen evidencia revisada. El manifiesto distingue búsquedas limitadas de las que agotaron la paginación. No publica automáticamente.
