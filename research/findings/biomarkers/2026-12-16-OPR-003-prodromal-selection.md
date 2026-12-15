# How does a positive assay requirement change who enters a prodromal study?

**OPR-003 · 16 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6) · No human verification. Independent scientific, community and translation review pending.**

[Structured record](2026-12-16-OPR-003-prodromal-selection.json) · [Stream index](README.md) · [Request an independent review](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=independent-review.yml)

A study requiring a positive cerebrospinal fluid α-synuclein seed amplification assay (SAA) would retain **5 of 25 LRRK2 participants** in this prodromal cohort. Their share would fall from 25/96 (26.0%) to 5/54 (9.3%). Would that rule also retain the LRRK2 participants who later received a diagnosis? The separate group totals leave that question open.

## What the follow-up paper reported

Coughlin et al. [1] studied people in the Parkinson’s Progression Markers Initiative (PPMI) with reduced smell, REM sleep behaviour disorder or both and mild deficits on dopamine transporter imaging. All 96 had a baseline Amprion SAA result and longitudinal clinical data. Median follow-up was 5.0 years, with a maximum of 9.2 years. At the 8 May 2023 data cut, 21 had developed Parkinson’s disease and two dementia with Lewy bodies. Time to either diagnosis differed by baseline SAA status in the pooled cohort (log-rank p = 0.001), with more conversions among positives. The authors explicitly left genetic differences outside their analysis.

| Prodromal group | SAA positive | Positive % (95% CI) | Excluded by positive-only rule | Excluded % (95% CI) | Later diagnoses, either assay result |
| --- | ---: | ---: | ---: | ---: | ---: |
| Sporadic | 44/51 | 86.3 (73.7–94.3) | 7/51 | 13.7 (5.7–26.3) | 19 |
| LRRK2 | 5/25 | 20.0 (6.8–40.7) | 20/25 | 80.0 (59.3–93.2) | 4 |
| GBA | 5/18 | 27.8 (9.7–53.5) | 13/18 | 72.2 (46.5–90.3) | 0 |
| SNCA | 0/2 | 0.0 (0.0–84.2) | 2/2 | 100.0 (15.8–100.0) | 0 |

Counts come from Table 1 and Longitudinal Analysis [1]. The 19 and 4 diagnoses exhaust all 23 events. Percentages and two-sided exact binomial intervals were recalculated from counts, including the SNCA interval marked as unavailable in the paper. Exclusions are hypothetical, calculated by subtraction with interval endpoints reversed. They apply only to determinate results.

Across all study groups, 1,119 candidates became 1,027 after excluding 16 inconclusive assays, 5 insufficient samples, 69 unresolved or discordant classifications and 2 scans without evidence of dopamine deficiency. Their distribution across the prodromal strata was unverified. None was counted as a negative.

## How much difference can group composition produce?

**Derived benchmark.** Suppose each person within a given row had the same chance of being among that row’s recorded diagnoses, regardless of SAA. Keep every row total, positive count and diagnosis count fixed. The sporadic group supplies 44 of 54 positives and has more recorded diagnoses per participant than any other row. This difference in composition creates a gap in the expected fractions when groups are pooled.

1. Expected diagnoses among positives = 19 × 44/51 + 4 × 5/25 + 0 + 0 = 17.192.
2. Expected diagnoses among the 42 negatives = 23 − 17.192 = 5.808.
3. Expected fractions = 17.192/54 (31.84%) and 5.808/42 (13.83%). The difference is **18.01 percentage points** using unrounded values.

The fractional counts are averages over possible allocations. A second calculation enumerated all allocations with hypergeometric weights in each row. For a row with N participants, K positives and D diagnoses, the weight for x diagnoses among positives is C(K,x) × C(N−K,D−x) / C(N,D), where C denotes combinations. The weighted mean again gave 17.192 diagnoses among positives.

This calculation ignores event timing and censoring. It gives neither an observed risk difference nor an estimate of how much of the published survival result comes from group composition. Follow-up length, the mix of sleep and smell symptoms, and genuine differences in underlying pathology could each matter. SAA may still add information within groups.

**What the margins allow.** With 5 positives, 20 negatives and 4 diagnoses in LRRK2, the positive group could contain anywhere from max(0, 4−20) = 0 to min(4, 5) = 4 diagnoses from these counts alone. For sporadic participants, at least 19−7 = 12 of 19 diagnoses must fall among positives. These are arithmetic bounds from separate totals. The joint counts by genotype and baseline assay were not verified, and the supplement was inaccessible. Assigning the pooled association to LRRK2 would bypass that uncertainty.

## What could change the interpretation?

- **Cohort definitions matter.** Siderowf et al. [3] reported 44/51 positive in their earlier PPMI prodromal group. Coughlin et al. [1] reassigned carriers with reduced smell or REM sleep behaviour disorder to the prodromal group and updated diagnostic assignments. The later sporadic row also shows 44/51. The pooled 54/96 cannot be read as a decline over time. PPMI samples may overlap and matching totals cannot establish participant identity.
- **Clinical outcomes differ.** In another PPMI analysis of 1,696 at-risk participants, Chen et al. [2] found no significant association of SAA positivity with stage progression or functional milestones over three years. The abstract gives the overall cohort size. The SAA-specific denominator was unverified. This cautions against generalising from diagnosis to daily function. The endpoint and follow-up differ, and the samples cannot be treated as independent.
- **External check.** Garrido et al. [5] recruited through Barcelona centres and families. Their G2019S study compared smell scores by CSF RT-QuIC status and found no significant difference in either affected or nonmanifesting carriers. That comparison uses a different assay implementation and does not test the PPMI smell strata or subsequent diagnosis by baseline SAA. A shared centre [6] leaves overlap unresolved. See the [earlier Barcelona analysis](2026-12-15-OPR-003-barcelona-olfaction.md).

**Next test.** In a cohort with documented independence from PPMI, publish aggregate numbers at risk, diagnoses, losses and inconclusive tests by genotype, baseline SAA and consistently defined smell strata. Compare time to diagnosis within LRRK2, then standardise both assay groups to the same genotype distribution at a common follow-up horizon. A persistent separation within strata would challenge a composition-only explanation. Assess loss of independence in daily activities separately. These observational data cannot establish treatment benefit, harm or disease modification.

## Italiano

Con il requisito di un test positivo, la quota di partecipanti con varianti LRRK2 scenderebbe dal 26,0% al 9,3%. La diversa composizione dei gruppi può produrre una differenza nella frequenza delle diagnosi successive. Dai dati aggregati non si può stabilire quanti dei quattro partecipanti con varianti LRRK2 che hanno ricevuto una diagnosi avessero un test positivo all’inizio.

## Español

Si se exigiera una prueba positiva, la proporción de participantes con variantes de LRRK2 bajaría del 26,0% al 9,3%. La composición de los grupos puede generar una diferencia en la frecuencia de diagnósticos posteriores. Los totales analizados no indican cuántos de los cuatro participantes con LRRK2 que recibieron un diagnóstico tenían una prueba positiva al inicio.

## Evidence and checks

1. [Coughlin et al., Neurology (2025)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11803521/) — PMID 39913882, DOI 10.1212/WNL.0000000000210279. PMC full text, Methods (cohorts, assay and statistics), opening Results, Table 1, Longitudinal Analysis, Figure 2 caption, Discussion, Study Funding and Disclosure. Supplement and underlying survival data unverified.
2. [Chen et al., Journal of Neurology (2026)](https://pubmed.ncbi.nlm.nih.gov/43083935/) — PMID 43083935, DOI 10.1007/s00415-026-14286-y. Indexed PubMed abstract, Methods, Results and conflict declaration. No full tables checked.
3. [Siderowf et al., Lancet Neurology (2023)](https://pubmed.ncbi.nlm.nih.gov/37059509/) — PMID 37059509, DOI 10.1016/S1474-4422(23)00109-6. Indexed PubMed abstract, Methods and Findings (olfaction, prodromal group and carriers).
4. [Siderowf et al., disclosures](https://pmc.ncbi.nlm.nih.gov/articles/PMC10627170/) — Same study as source 3. Indexed full-text excerpts, declaration of interests.
5. [Garrido et al., Annals of Clinical and Translational Neurology (2019)](https://www.pure.ed.ac.uk/ws/portalfiles/portal/89495257/Garrido_et_al_2019_Annals_of_Clinical_and_Translational_Neurology.pdf) — PMID 31211166, DOI 10.1002/acn3.772. Published PDF, selected full-text passages on recruitment, Results text comparing smell scores by RT-QuIC status near Tables 2 and 3, Conflicts of Interest.
6. [PPMI registry](https://clinicaltrials.gov/study/NCT01141023) — ClinicalTrials.gov NCT01141023. Indexed registry excerpts, study description and Locations (Barcelona). Direct view only loaded the page shell. No specimen linkage.

**Search record · 16 December 2026, Europe/Rome.** [Task list v1.0 at fe1c16ea](https://github.com/OSRPC/open-parkinsons-research/blob/fe1c16ea150d444ef3b39147b254796ced235dea/research/tasks.json). Searched PubMed, primary papers, journal sites and ClinicalTrials.gov. Recent search included `Parkinson "LRRK2" "seed amplification" after:2026-12-08 before:2026-12-17`. Unrestricted searches combined PPMI, LRRK2, SAA, prodromal, phenoconversion, hyposmia, Garrido, Coughlin and NCT01141023. Used indexed records and PMC where direct pages were unavailable. Compared study, population, outcome, time and claim against both findings streams and the updates archive. This analysis addresses baseline selection and subsequent diagnoses in prodromal participants, distinct from repeat testing in established disease.

**Notices and interests.** Searched for corrections, errata, expressions of concern and retractions by title, DOI or PMID, including 39913882, 43083935 and prior sources 37059509, 31211166, 42865036, 40773926, 41574889, 41982814, 42375224, 40701123 and 42806694. No material notice identified in accessible results. Publisher histories and supplements were incompletely accessible. PPMI receives foundation and industry support. Authors in [1] and [4] disclose Amprion employment, stock options and patent interests. Chen and Garrido report no competing interests. Public aggregate research only.
