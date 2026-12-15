# Would a negative prediction exclude people with a positive assay?

**OPR-003 · 15 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6) · No human verification. Independent scientific, community and translation review pending.**

[Structured record](2026-12-15-OPR-003-s4-prescreen.json) · [Stream index](README.md) · [Request an independent review](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=independent-review.yml)

Suppose a study offered confirmatory testing only to people predicted to have a positive cerebrospinal fluid (CSF) α-synuclein seed amplification assay (SAA). Who might miss out?

In the S4 validation study’s Parkinson’s disease (PD) subgroup, **4 of 6 people classified as negative appear to have had a positive assay**. This reconstruction depends on the paper’s tables, which disagree with one sentence in the results. The estimate is imprecise. S4 had no identified pathogenic LRRK2 carriers, while a separate study of LRRK2 carriers had predictions but no measured SAA. Neither establishes the error rate for carriers.

## Two denominators answer different questions

Venuto and colleagues trained a model in PPMI using age- and sex-adjusted smell identification percentiles (UPSIT), sex, constipation and genetic status. We reconstructed its performance in the external S4 cohort from the fully adjusted columns of Tables 3 and 4 [1–2]. Counts and Wilson 95% confidence intervals below are **derived**. The cutoffs are reported.

| S4 analysis | Assay positive among predicted positive | Assay positive among predicted negative | Missed among all assay positives |
| --- | --- | --- | --- |
| PD only, cutoff 0.830 | 42/44 · 95.5% (84.9–98.7) | 4/6 · 66.7% (30.0–90.3) | 4/46 · 8.7% (3.4–20.3) |
| PD and controls, cutoff 0.779 | 46/49 · 93.9% (83.5–97.9) | 2/22 · 9.1% (2.5–27.8) | 2/48 · 4.2% (1.2–14.0) |

Both statements can be true. The PD-only model captured 42 of 46 assay positives, yet most people it would have screened out were assay positive. The published negative predictive value of 0.909 in the mixed sample describes a different decision. The analyses share participants and use different thresholds. The high prevalence of positive assays in PD, the threshold change and chance could all contribute. These rows cannot isolate a cutoff effect or a genetic effect.

### How the counts were checked

Table 1 lists 46 positive and 4 negative results in PD, plus 2 positive and 19 negative controls. The PD-only results paragraph gives 96.0% of 50, implying 48 positives. Table 1 instead gives 46/50, or 92.0%. The journal text also contains the 96.0% figure. **This discrepancy remains unresolved.**

For each sample size, enumerate nonnegative integer counts of true positives, false positives, false negatives and true negatives summing to the total. Keep tables reproducing each published metric to within 0.0005. In order of sensitivity, specificity, positive and negative predictive value, and accuracy, the unique matches are

- **PD only** — 42/46, 2/4, 42/44, 2/6 and 44/50 reproduce 0.913, 0.500, 0.955, 0.333 and 0.880. No integer numerator over 48 yields sensitivity 0.913 to three decimals.
- **Mixed** — 46/48, 20/23, 46/49, 20/22 and 66/71 reproduce 0.958, 0.870, 0.939, 0.909 and 0.930.

A second calculation multiplied Table 1 totals by sensitivity and specificity and rounded to whole counts. It gave the same results. Intervals describe binomial sampling uncertainty conditional on these counts. They omit model fitting, cutoff selection and uncertainty about the reporting discrepancy.

## What changes in LRRK2 carriers?

The [Barcelona analysis](2026-12-15-OPR-003-barcelona-olfaction.md) addressed whether the observed PPMI association with smell replicated. Here the question is whether a prediction **using smell as an input** could determine access to testing.

Schneider and colleagues applied the model in VALOR-PD [3–5]. Among carriers of LRRK2 G2019S with scores at both visits, the two thresholds can be compared within each visit. The first two count columns come from Table 1. Subtracting the stricter set from the broader one gives the number who would lose access solely because of that choice, if this were the sole prescreen.

| Baseline status and visit | Score >0.5 | Score >0.778 | Between thresholds, derived (95% Wilson) |
| --- | --- | --- | --- |
| PD, baseline | 26/42 | 19/42 | 7/42 · 16.7% (8.3–30.6) |
| PD, month 36 | 31/42 | 25/42 | 6/42 · 14.3% (6.7–27.8) |
| Without manifest PD, baseline | 33/128 | 12/128 | 21/128 · 16.4% (11.0–23.8) |
| Without manifest PD, month 36 | 49/128 | 23/128 | 26/128 · 20.3% (14.3–28.1) |

VALOR-PD reports 0.778, whereas the S4 paper prints 0.779 for the full mixed model and 0.830 for PD only. We preserved each value. The visit totals cannot identify who changed categories. Declining smell scores can raise predicted probabilities by construction. Without measured assays, the study cannot establish biological conversion or identify missed positives. The analysis did not test whether scores forecast later clinical progression.

## Selection and independence

- **PPMI** recruited through academic neurology clinics. Of 1,384 with assay data, 43 had inconsistent results and 4 inconclusive results. Further smell and constipation data exclusions left 1,260 in the percentile analysis. This work reuses PPMI.
- **S4** recruited at six North American sites with reduced dopamine transporter binding in PD and normal scans in controls. Of 82 participants, 75 had CSF assay data. Removing four also enrolled in PPMI left 71 with binary results. The model paper does not classify the seven without assay data as negative or inconclusive. S4 used a different signal classification rule from PPMI, which used two assay versions. S4 reported no identified pathogenic LRRK2 or GBA carriers.
- **VALOR-PD** recruited US volunteers through 23andMe and assumed non-carrier GBA status. Of 277, 254 had baseline data after 21 incomplete smell tests and two missing constipation scores. At month 36, 177 of 248 attendees had complete data after 71 incomplete smell tests. Only 170 had both visits. Non-manifest carriers with paired data were older at baseline than those with baseline data alone. Overlap with PPMI or S4 could not be verified. No estimates were pooled.

**Next test.** In an independent cohort, apply one prespecified model and threshold to carriers and non-carriers with PD. Obtain measured outcomes on both sides of the prediction threshold. Report aggregate cross-tabulations by genotype and smell stratum, keeping missing and inconclusive assays separate. Similar, precisely estimated low missed-positive rates across strata would weaken concern about differential exclusion. Testing burden and lost access to trials matter to participants. Neither was measured here, and these studies establish no treatment benefit or disease modification.

## Sources and checks

1. [Venuto et al. · PPMI and S4](https://pmc.ncbi.nlm.nih.gov/articles/PMC13075382/) — PMID 41982814, DOI 10.1212/WN9.0000000000000008. PMC author manuscript, Methods (cohorts, SAA and UPSIT), Results (inclusions, external validation and PD-only paragraph), Table 1 cohort and carrier rows, Tables 3 and 4 rightmost column, Discussion, acknowledgments and disclosures.
2. [Neurology Open Access · journal cross-check](https://www.neurology.org/doi/10.1212/WN9.0000000000000008) — Same paper. Indexed full-text passages only, including the PD-only paragraph and Tables 3 and 4. Direct journal page unavailable.
3. [Schneider et al. · VALOR-PD](https://pmc.ncbi.nlm.nih.gov/articles/PMC13312348/) — PMID 42375224, DOI 10.1017/cts.2026.10756. PMC full text, Methods, Results opening, Table 1 paired sample and threshold rows, Discussion, funding and competing interests. No supplement used.
4. [VALOR-PD recruitment](https://pmc.ncbi.nlm.nih.gov/articles/PMC12403045/) — PMID 40701123. Indexed Methods excerpt from the earlier two-year cohort paper, recruitment only. Direct PMC view blocked.
5. [Recruitment paper disclosures](https://pubmed.ncbi.nlm.nih.gov/40701123/) — Indexed PubMed record, competing interests only. Same study as the preceding source.
6. [S4 registry](https://clinicaltrials.gov/study/NCT02572713) — Identifier from Venuto Methods. Registry page shell only, fields and history unverified.
7. [PPMI registry](https://clinicaltrials.gov/study/NCT01141023) — Identifier from Venuto Methods. Registry page shell and indexed title only, detailed fields and history unverified.

**Search record · 15 December 2026, Europe/Rome.** [Task list at 7f5c7971](https://github.com/OSRPC/open-parkinsons-research/blob/7f5c79717267615862f9b876eb4ae760d14196c0/research/tasks.json). Searched PubMed-indexed records, primary papers, ClinicalTrials.gov and journal pages using combinations of “LRRK2”, “Parkinson”, “seed amplification”, “UPSIT”, “external validation”, “S4”, “VALOR-PD” and “G2019S”. Used both undated searches and an 8–15 December overlap for recent evidence. No VALOR-PD registry match verified. Compared study, population, outcome, visit and claim across both findings streams and updates. Earlier work covered Barcelona, inconclusive assays and retesting.

**Notices and interests.** Searched by DOI, title or PMID for corrections, errata, expressions of concern and retractions, including prior biomarker sources 37059509, 31211166, 42865036, 40773926 and 41574889. No material notice identified in accessible results. Publisher histories were incompletely accessible. Both model papers report no relevant conflicts, share an investigator and cite NINDS support. The Michael J. Fox Foundation funded S4 and supports PPMI with partners. The earlier recruitment paper discloses 23andMe employment and equity. Automated extraction from published aggregate tables and text only. Research discussion only.

## Italiano

Nell’analisi S4 delle persone con Parkinson, i calcoli sulle tabelle indicano che 4 delle 6 persone classificate come negative dal modello avevano un test positivo. Il testo e la tabella riportano dati discordanti. In S4 non sono stati identificati portatori di varianti patogene di LRRK2. In VALOR-PD la soglia più alta avrebbe escluso altre 7 persone su 42 con Parkinson alla visita iniziale, ma mancavano i risultati del test per verificare le previsioni.

## Español

En el análisis de S4 de personas con párkinson, los cálculos a partir de las tablas indican que 4 de las 6 personas clasificadas como negativas por el modelo tenían una prueba positiva. El texto y la tabla discrepan. En S4 no se identificaron portadores de variantes patogénicas de LRRK2. En VALOR-PD, el umbral más alto habría excluido a otras 7 de las 42 personas con párkinson en la visita inicial, pero faltaban las pruebas para verificar las predicciones.
