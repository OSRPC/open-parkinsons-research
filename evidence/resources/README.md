# Parkinson research databases and datasets

**20 December 2026 · English directory · AI-assisted; independent review pending**

[Search everything on OSRPC.org](https://osrpc.org/library.html) · [Resource CSV](catalogue.csv) · [Resource JSON](catalogue.json) · [929 GEO series · CSV](geo-series.csv) · [GEO JSON](geo-series.json) · [Collection log](geo-search.json) · [Link checks](link-checks.json)

The directory contains **158 resources** across literature, trial registries, Parkinson cohorts, population cohorts, genetics, cell and molecular data, pathways, therapeutics, imaging, digital biomarkers, models, methods, biospecimens and scientific integrity. A resource can be a database, cohort, repository, protocol service or individual dataset. General neuroscience and population references are included as supporting resources and are not represented as Parkinson-only studies. Resource counts are not counts of independent datasets or studies.

## Choose a starting point

| Research question | Resources to explore | First checks |
| --- | --- | --- |
| Progression, phenotypes and biomarkers | PPMI, AMP-PDRD, PDBP, BioFIND, Fox Insight | Recruitment, follow-up, missing visits and participant overlap. |
| Genetics and ancestry | GP2, GWAS Catalog, Broad Neurodegenerative Disease Knowledge Portal, dbGaP, EGA | Ancestry, genome build, phenotype, relatedness and access tier. |
| Dopamine-neuron vulnerability | GEO, FOUNDIN-PD, ASAP CRN Cloud, Human Cell Atlas, CELLxGENE | Tissue, donor, cell type, disease stage, assay and postmortem effects. |
| Electrical activity and brain circuits | OpenNeuro, ModelDB, Open Source Brain, Allen resources | Medication state, task, signal processing and model assumptions. |
| Gait, speech, handwriting and wearables | PhysioNet, UCI, mPower, BEAT-PD | Participant-level splits, repeated measurements, label timing and real-world validity. |
| Candidate mechanisms and therapeutic targets | Reactome, UniProt, PDB, ChEMBL, Open Targets, PubChem | Original assay, species, dose, target engagement and independent evidence. |
| Clinical efficacy and negative results | Publications, trial registries, Cochrane, regulatory reviews | Prespecified outcomes, protocol changes, harms and unreported results. |
| Publication reliability | Journal notices, PubMed, Crossmark, Retraction Watch, PubPeer | Verify the primary notice; comments and discrepancies are not findings of misconduct. |

## Access labels

- **Public reference:** search or read public documentation or aggregate information; this does not promise unrestricted bulk download.
- **Public download:** the identified dataset offers public files; verify its version-specific licence and citation requirements before use.
- **Mixed access:** public and restricted records or services coexist, or access differs by component.
- **Application required:** data or materials require a provider application, agreement, credential or approved workspace. An account is not approval for every dataset. Compute, material or access charges may apply.

OSRPC indexes metadata, links and original short descriptions. It has not imported raw signals, expression matrices, participant records, genetic files, private data or copyrighted articles, and has not applied for controlled access on anyone's behalf. Providers retain the original data. Readability, downloadability and permission to redistribute are separate questions.

**Current GP2 access:** the official [Release 13 announcement](https://gp2.org/the-components-of-gp2s-13th-data-release/) retires the earlier Tier 1 route and describes current Verily Workbench access and locality restrictions. Follow current provider instructions rather than older tutorials. PPMI's [official access instructions](https://www.ppmi-info.org/access-data-specimens/download-data) require an application, a Data Use Agreement and compliance with its publication policy.

## GEO dataset discovery

The new index contains **929 distinct GEO series accessions** returned by the official NCBI DataSets query. It includes public series metadata: accession, title, organism, assay type, sample-record count, public date, PubMed identifiers, BioProject and source URL. The exact query, translated query, provider count, retrieval timestamps and count checks are in [geo-search.json](geo-search.json). Pagination returned all 929 identifiers in the captured query; this is not a claim that GEO contains no other relevant studies.

Search: `("Parkinson disease"[All Fields] OR parkinson*[Title]) AND gse[Entry Type]`.

The discovery search has not been screened for eligibility or quality. Incidental matches and nonhuman studies remain visible. A title-based relevance flag helps prioritise screening; absence of the word Parkinson in a title does not establish irrelevance. Series, superseries, mirrored accessions and reused donors may overlap. Sample-record counts do not equal participant counts. Original metadata titles are preserved rather than independently translated.

Useful starting accessions include [GSE7621](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE7621) and [GSE8397](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE8397) for brain expression profiling, [GSE157783](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE157783) for midbrain single-cell work, and [GSE184950](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE184950) for substantia nigra single-nucleus research. Check the original records and publications before selecting a dataset. Public series metadata does not guarantee that all linked raw data are openly downloadable.

Reproduce the metadata retrieval with NCBI ESearch (`db=gds`, the query above, `retmax=10000`, `retmode=json`) followed by ESummary (`db=gds`, the returned identifiers in batches of 180, `retmode=json`). Retain only the documented series fields; exclude sample-level descriptions, investigator contact information and study summaries. Record new counts and dates for a refresh instead of claiming a frozen or universal catalogue.

## Verification and maintenance

The directory uses provider landing pages and access documentation. [Automated checks](link-checks.json) record HTTP status, redirects, page titles and retrieval time. A successful response proves reachability only. Browser challenges, temporary errors and inaccessible pages are labelled explicitly. A blocked automated check is not proof the resource has closed. Descriptions and access categories are AI-assisted directory guidance, not an independent legal or scientific review of every provider's terms.

The catalogue and metadata imports are a dated snapshot. No new recurring job was created. To add a resource, preserve its stable resource ID and include its official URL, purpose, access route, reuse limitations, source URL and checked date. Before analysis, verify the current provider instructions and the primary study. A provider listing is not an affiliation, endorsement or OSRPC access authorisation.

[Expanded bibliography](../living/README.md) · [Evidence policy](../../docs/EVIDENCE_POLICY.md) · [Research questions](../../research/tasks.json)


## Imaging and neuron research expansion · 20 December 2026

[Imaging hub](https://osrpc.org/imaging.html) · [Methods and licensed figures](../imaging/README.md) · [Clinic discussion guide](../imaging/CLINIC-DISCUSSION-GUIDE.md). The catalogue now has 158 resources, including 18 additional OpenNeuro descriptions; no raw or controlled patient records were imported.

The original link-check file covers the initial directory. For the 42 imaging expansion entries, consult each catalogue row’s `link_check` and `source_url`; dataset metadata retrieval and provider-page checks do not establish that raw data downloads work.
