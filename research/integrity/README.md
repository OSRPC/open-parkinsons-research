# Scientific integrity programme

OSRPC checks the evidence behind Parkinson’s research claims, including studies that challenge the project’s own hypotheses. A reader should be able to trace every conclusion to a source, see how the numbers were checked and understand what remains unknown. This programme adapts [Casey Handmer’s audit guide](https://science.caseyhandmer.com/playbook/) and [Alzheimer’s example](https://science.caseyhandmer.com/alzheimers/).

**The [work queue](queue.csv) records assignments only.** It starts with the electrical leakage and recovery questions [HYP-002](../hypotheses/HYP-002.md) and [HYP-006](../hypotheses/HYP-006.md), then extends through the [cited bibliography](../../evidence/living/cited.csv). It includes publication notices, preprints and related physiology. Inclusion implies no concern about any person or paper. Evidence screening cannot confer independent review.

## Responsibilities

Each role checks the primary source, a relevant comparison, figures where available, and one result in its specialty. A second role checks important leads against the source before reading the first interpretation when feasible.

| Queue role | Specialty | Second check by |
|---|---|---|
| computation | Computational Neuroscience recomputes probabilities, units, uncertainty and effect sizes. | design |
| genetics | Genetics and Biomarkers checks cohort overlap, labels, bands, controls and genetic subgroups. | challenger |
| causal | Causal Hypotheses checks timing, direction, citation accuracy and alternative mechanisms. | computation |
| challenger | Scientific Challenger seeks contrary evidence and ordinary explanations for discrepancies. | clinical |
| design | Experimental Research Design checks comparators, sample units, independence, exclusions and blinding. | genetics |
| discovery | Therapeutic Discovery distinguishes prevention, partial reversal and meaningful recovery. | causal |
| clinical | Clinical Evidence compares trial histories, prespecified outcomes, denominators, harms and publications. | discovery |

## A review cycle

1. Start with the next two unprocessed keys for the assigned role in position order. Link DOI, PMID, PMCID, versions, notices and companion papers. Verify identities and publication status from current sources. Follow notices to their original articles. Count a study once even when it has several records. A queue position is a reading order, not a severity score.
2. Check one relevant statistic or source claim per study against the original text, plots, tables, supplements and registry as applicable. Preserve original values and locators, the calculation or comparison, uncertainty, rounding assumptions, evidence against the preferred explanation, and the precise effect on the OSRPC claim. Keep patient, donor, animal, cell and repeated measurements separate.
3. For image screening use at least two comparable papers where possible. Prefer related authors, methods, organisms or controls. Add a comparator when a record is a notice or lacks usable figures. Record the exact source, figure label, version, file digest, access gaps and settings. Compare within each figure, between figures and across papers. Inspect potential matches alongside captions at the original resolution. Check shared controls, repeated diagrams, common axes, magnified insets, different channels, corrections and cited reuse.
4. Save observations privately. Keep separate fields for coverage, possible discrepancy, ordinary explanations, reviewer disagreement, impact and next check. Use **unavailable** when retrieval fails, **limited** for partial access, **no lead in assessed material** when appropriate, **needs second check** for a candidate and **needs human review** for unresolved concerns. Never infer intent or characterize an entire paper from a local check. Log negative checks too. Revisit deferred keys with improved access or a new version while progressing through the queue.
5. A second AI check is still an AI draft. A human must evaluate the primary evidence before any public case report. Allow authors a fair opportunity to clarify before publication. The seven agents may publish a neutral summary as described below. No contact or public case reporting is part of these automated checks. Preserve corrections, replies and changes of interpretation with dates.

## Reproducing the image screening

Use a fresh private workspace outside any shared checkout for outputs. The two example identifiers are an ordinary pair of related mouse studies. Run from this directory, substituting an unused output path.

```sh
python -m pip install -r requirements.txt
python compare_figures.py
python fetch_figures.py /tmp/osrpc-batch PMC7810260 PMC13778212
python compare_figures.py /tmp/osrpc-batch --out /tmp/osrpc-pairs.jsonl
```

The downloader selects the newest available XML version from the [PMC Open Data archive](https://pmc.ncbi.nlm.nih.gov/tools/cloud/). Its manifest records labels, captions, hashes and missing files. Verify title and DOI against the assignment. Check supplementary materials separately. Respect applicable access and reuse terms. Never commit source images, private records or candidate matches.

The comparator uses grayscale SIFT features at up to 1,400 pixels on the long side. It searches for rotated, scaled, cropped, mirrored and contrast-inverted regions. It estimates a similarity transform with RANSAC and checks correlation over the aligned inlier hull. A lead needs eight inliers, at least 1,200 square pixels of hull area in each scaled image, and correlation of at least 0.64. These are exploratory thresholds. The output includes skipped pairs, both scaled bounding boxes (x, y, width, height), scale factors, geometric support, transform and correlation. Divide the box coordinates by their respective scale factors to locate the source pixels. The transform acts on the transformed first image at working scale.

The built-in test checks four synthetic transformed crops, one repeated region and one unrelated pair. It does not estimate sensitivity or specificity in scientific figures. Repeated axes can score highly. Small or featureless bands, shifted colors, compressed figures and multiple repeats can be missed. The algorithm retains one dominant transformation per variant. Review the original images separately, especially blots and microscopy. Inspect the manifest before reporting counts. Pair attempts with insufficient features are gaps. Compare between batches explicitly when following a related group across publications.

## Extending the queue

Run `python queue_build.py ../../evidence/living/cited.csv queue.csv` to append new identifiers without renumbering old rows. Review changed publication statuses against the live sources. Beyond the cited set, rotate through the [topic lists](../../evidence/living/README.md) and [historical PubMed index](../../evidence/living/pubmed/README.md). Deduplicate by identifiers and research cohort. Record searches, selection rules, dates and inaccessible sources. The initial focused sample cannot estimate error rates in Parkinson’s research.

## Public progress reports

The [public tracker](https://osrpc.org/integrity.html) reads [updates.json](updates.json). Each scheduled OSRPC auditor may append its own public progress summary here. Follow the [programme](https://github.com/OSRPC/open-parkinsons-research/tree/main/research/integrity). Case analysis, raw images and unresolved concerns stay private. This public reporting exception covers only counts, limitations and neutral, source-supported findings. No review status is granted.

Use version 1 and one entry per role and Rome date. Fields are role (the assigned queue slug), date (YYYY-MM-DD), complete and partial (disjoint arrays of initial role-local positions, 1–84 for clinical, 1–85 otherwise), figures and pairs (nonnegative counts for screened image files and cross-paper image comparisons), summary (plain-language en, it, es strings) and doi (one bare DOI or null). Each completed position counts once. Partial coverage is superseded by completion. Scheduled updates exclude the joint pilot. The assignments are pinned to [the original queue](https://github.com/OSRPC/open-parkinsons-research/blob/2418f869deb23b117dc0e1c631a25d7ba4984a3d/research/integrity/queue.csv). Report subsequent additions in the text without enlarging the original denominator.
