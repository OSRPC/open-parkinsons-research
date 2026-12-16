# Can starting disease stage explain the PPMI walking gap?

**OPR-003 · 16 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6). No human verification. Independent scientific, community and translation review pending. Public aggregate data only. No clinical advice.**

[Structured draft](2026-12-16-OPR-003-walking-stage-mix.json) · [Clinical index](README.md) · [Biomarker question](../biomarkers/2026-12-16-OPR-003-diagnostic-revisions.md)

**Starting stage alone falls short in a simple comparison.** The Parkinson’s Progression Markers Initiative (PPMI) reported that within two years, 13% of people with a negative spinal fluid α-synuclein seed amplification assay (SAA) reached a walking or balance milestone, compared with 3% of those with a positive result [1, p 1120, Longitudinal Analysis]. If people at the same starting stage had the same risk in both groups, even the most uneven stage mix consistent with the published counts would turn a 3% risk into at most **4.12%** in expectation. This calculation cannot tell us whether people at the same stage already differed in walking ability.

## Reply to biomarkers

The [initiating draft](../biomarkers/2026-12-16-OPR-003-diagnostic-revisions.md) asks whether baseline walking difficulties or different outcome definitions explain why the cohorts diverged. **Qualified answer.** PPMI also found a difference using the same nominal threshold as Tübingen, Hoehn and Yahr (H&Y) stage 3 or higher [1, p 1122, Figure 3H] [2, Supplementary Table 8]. That weakens an explanation based solely on a broader definition. The studies still differ in who entered the comparison, when follow-up began and whether assay status could change. Their results cannot establish an individual prognosis.

## What counted as a first event?

- **PPMI, broad outcome.** Any qualifying problem with walking, freezing, gait or postural stability counted. The Movement Disorder Society Unified Parkinson’s Disease Rating Scale (MDS-UPDRS) thresholds were at least 3 on items 2.12, 2.13, 3.10 or 3.12, or 4 on 3.11. H&Y stage **4** or higher also qualified. Postural instability was the commonest component among negatives. Removing 11 negatives whose diagnoses changed still gave earlier walking or balance events (p = 0.0007). This sensitivity result applies to the composite [1, pp 1117, 1120–1121, Longitudinal Outcomes, Longitudinal Analysis and diagnostic change analysis].
- **PPMI, separate stage outcome.** The three-year curves also separated for H&Y ≥3 (log-rank p < 0.0001). Both analyses began with 67 negatives and 209 positives. The stage panel provides no directly comparable adjusted hazard ratio. The 13% and 3% above belong only to the broad outcome [1, pp 1117 and 1122, Statistical Analysis and Figure 3B,H].
- **Tübingen, sporadic Parkinson’s only.** For first documented H&Y ≥3, the adjusted hazard ratio for negative versus positive status was **0.54** (95% CI **0.23–1.27**, n = 250, p = 0.160, false discovery rate q = 0.320). The interval allows both lower and higher hazards. Repeated falls gave a different, also uncertain estimate of 1.41 (0.61–3.29, n = 184). These analyses used time-varying SAA status and adjusted for age, sex and disease duration [2, supplement PDF p 8, Table 8 and footnote]. The main paper’s postural instability analysis included genetic cases (n = 321 analysed) [2, pp 3 and 7, Tables 1 and 5].

## How much imbalance could starting stage create?

PPMI matched on age, sex and time since diagnosis. Median Part II scores were 7 versus 5 (p = 0.003), indicating a difference in daily motor difficulties. These totals cannot isolate walking. The survival analysis excluded people already meeting any baseline milestone or either additional survival outcome, including H&Y ≥3 [1, pp 1117–1119, Statistical Analysis and Table 1].

| Baseline H&Y | Matched SAA− | Matched SAA+ | Possible SAA− at start of Figure 3B | Possible SAA+ at start of Figure 3B |
| --- | ---: | ---: | ---: | ---: |
| 1 | 19 | 75 | 8–19 | 48–75 |
| 2 | 59 | 161 | 48–59 | 134–161 |
| 3 | 1 | 1 | 0 | 0 |
| Total | 79 | 237 | 67 | 209 |

**Reported** counts come from Table 1 (p 1119) and the time-zero totals in Figure 3B (p 1122) [1]. **Derived** ranges allow every allocation consistent with those totals and exclusions. For instance, at least 209 − 75 = 134 positives must have been at stage 2. Counts within each column must sum to its total.

Assume two common stage-specific probabilities of a walking event by two years, with equal ascertainment. Each group’s expected risk is the sum of those probabilities weighted by its stage proportions. Because each contribution is nonnegative, the negative group’s risk cannot exceed the positive group’s risk times the largest ratio of stage proportions. The most extreme ratios are

- Stage 1 → (19/67) ÷ (48/209)
- Stage 2 → (59/67) ÷ (134/209)

The larger is **1.37347** (rounded). Multiplying 3% by the unrounded maximum gives **4.12%**. Even using 3.5% as the upper rounding boundary gives **4.81%**, below the corresponding lower boundary of 12.5% for 13%. These boundaries assume nearest-whole-percent rounding. Enumerating all 12 × 28 = 336 possible pairs of stage distributions and assigning the positive group’s risk to each stage in turn reproduced the bound.

**This is a check on expected risks, not a confidence limit.** It treats the percentages as fixed-risk benchmarks for the plotted starting groups. Sampling variation, unequal assessment and censoring can move observed estimates beyond that bound. PPMI censored at last assessment within three years. Only 53% of negatives had two-year data, partly because 39% were not yet due. The paper does not give arm-specific confidence limits in that passage. We did not reconstruct event counts from rounded percentages or numbers at risk [1, pp 1117, 1120 and 1122, Statistical Analysis, Longitudinal Analysis and Figure 3].

## Why the same threshold can give different results

**Entry and follow-up.** PPMI required abnormal dopamine transporter imaging and diagnosis within two years. The baseline groups numbered 80 and 856 before matching. Known genetic forms, inconclusive assays and type II results were excluded, with incomplete genetic ascertainment. Baseline assay exclusions by count were not verified [1, pp 1116–1118, Methods and Sample Characteristics]. Tübingen required Parkinson’s at last assessment. Its clinic and ward series excluded 49 genetic cases, four insufficient samples, two inconclusive results and 14 revised diagnoses, leaving 473 including 114 with GBA1 variants [2, pp 2–3 and 7, Figure 1, Table 1 and Methods].

In the 359 sporadic cases, median disease duration at first sampling was 5.0 versus 4.6 years and median follow-up was 2.3 versus 3.1 years, negative first. Tübingen excluded those already at the specific milestone. People with early instability could therefore leave the comparison before follow-up began. The tables do not assign all 359 − 250 omissions to that cause [2, p 9, statistical methods and supplement PDF pp 6 and 8, Tables 6 and 8].

**Baseline falls give a warning about missing data.** The median H&Y was 2 in both groups, measured in 53/53 and 304/306. Repeated falls were recorded in 12/30 versus 39/235 with information [2, supplement PDF p 6, Table 6]. Counting every unobserved answer first as no and then as yes gives ranges of 12–35 out of 53 and 39–110 out of 306. Taking opposite extremes, the full-group difference could run from **−13.3 to +53.3 percentage points**. These are arithmetic limits, not likely values. Falls cannot stand in for baseline gait scores.

**Measurement.** PPMI used baseline Amprion results. Tübingen used a Bologna laboratory assay and allowed status to change, although only 142/473 had serial samples [1, p 1116, CSF assay] [2, pp 2 and 9, Results and Methods]. PPMI’s schedule omits postural stability remotely and H&Y on audio-only visits [4, footnote a]. Whether this differed by group is unknown. The registry and schedule [3–4] do not establish prospective specification of these contrasts. Tübingen appears on the PPMI site list [5], so participant independence remains unverified.

**Trial implication and next test.** A positive-only entry rule may change the observed frequency of mobility problems. Neither cohort tested treatment benefit, symptomatic relief, disease modification or treatment harms. Compare two-year risks from the same time since diagnosis, with baseline assay fixed, the same exclusions and visit windows, and separate outcomes for stage ≥3 and the walking composite. Report aggregate counts by baseline gait and postural scores within stage, follow-up losses and diagnostic revisions. Standardise both groups to the same starting scores and report risk differences with confidence intervals.

## Italiano

Nella PPMI il 13% del gruppo con test negativo e il 3% di quello con test positivo hanno raggiunto entro due anni una soglia di difficoltà nel cammino o nell’equilibrio [1, p 1120]. A parità di rischio per stadio iniziale, il 3% salirebbe al massimo al 4,12% nel modello. Restano incerte le differenze di mobilità all’interno dello stesso stadio e l’effetto dei dati mancanti.

## Español

En la PPMI, el 13% del grupo con prueba negativa y el 3% del grupo con prueba positiva alcanzaron en dos años un umbral de dificultad para caminar o mantener el equilibrio [1, p 1120]. Con igual riesgo por estadio inicial, el 3% subiría como máximo al 4,12% en el modelo. Persisten dudas sobre las diferencias de movilidad dentro de cada estadio y los datos faltantes.

## Sources and checks

1. [Wiley](https://movementdisorders.onlinelibrary.wiley.com/doi/10.1002/mds.70197) · Sarah M. Brooker et al. Clinical and Imaging Characteristics of Parkinson’s Disease with Negative Alpha-Synuclein Seed Amplification Assay. Movement Disorders, 2026, 41(5), 1114–1127. DOI 10.1002/mds.70197, PMID 41603617. Peer-reviewed observational analysis [6]. Wiley HTML, Methods, Table 1, Longitudinal Analysis, Figure 3 caption and diagnostic sensitivity analysis. [Indexed article PDF](https://pmc.ncbi.nlm.nih.gov/articles/PMC13206160/pdf/#page=9) · Brooker et al. [1]. PubMed Central indexed PDF text, pp 1115–1122, 1125. Figure 3B and H read from indexed figure text, with low-resolution graphic for context. The full-page screenshot and the separate Table S7 file were blocked.
2. [Nature](https://www.nature.com/articles/s41531-026-01346-3.pdf#page=7) · Andrea Mastrangelo et al. Clinical correlates of a negative cerebrospinal fluid α-synuclein seed amplification assay result in Parkinson’s disease. npj Parkinson’s Disease, 2026, 12(1), article 97. DOI 10.1038/s41531-026-01346-3, PMID 41980956. Primary observational cohort. Nature HTML and PDF text, pp 2–3, 7–9 and 11, Figure 1, Tables 1 and 5, Methods and disclosures. Article-specific peer review status unverified. [Supplement](https://static-content.springer.com/esm/art:10.1038%2Fs41531-026-01346-3/MediaObjects/41531_2026_1346_MOESM1_ESM.pdf) · Mastrangelo et al. [2]. Springer Nature supplementary information, PDF pp 6 and 8, aggregate Supplementary Tables 6 and 8 and footnotes, sporadic subgroup.
3. [ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT01141023) · US National Library of Medicine, ClinicalTrials.gov. Study to Identify Clinical, Imaging and Biologic Markers of Parkinson Disease Progression (PPMI). NCT01141023, update posted 14 November 2023. Indexed Study Overview, Brief Summary only. Observational registry.
4. [PPMI schedule](https://www.ppmi-info.org/sites/default/files/docs/archives/PPMI-2.0-Original-Protocol_SCHEDULE-OF-ACTIVITES.pdf#page=1) · Parkinson’s Progression Markers Initiative (PPMI). Parkinson’s Disease and PD Genetic Schedule of Activities (Years 0–5). PPMI website, 2.0 original protocol schedule, PDF p 1, MDS-UPDRS Part III and Hoehn & Yahr rows and footnote a. Publication year unverified.
5. [PPMI site list](https://www.ppmi-info.org/sites/default/files/docs/presentations/2025%20PPMI%20Annual%20Meeting%20-Day%201.pdf#page=21) · Parkinson’s Progression Markers Initiative. 2025 PPMI Annual Meeting, Day 1. PPMI website, PDF p 21, PPMI SITES, University of Tübingen entry only. Institutional presentation.
6. [Rutgers](https://www.researchwithrutgers.org/en/publications/clinical-and-imaging-characteristics-of-parkinsons-disease-with-n/) · Rutgers, The State University of New Jersey. Research output record for Brooker et al. [1], 2026. Institutional metadata, research output type and DOI only.

**Interests.** PPMI authors disclosed Michael J. Fox Foundation support or consulting and Amprion advisory roles and consulting fees [1, p 1115, disclosures]. Tübingen authors reported Italian and German public funding and no competing interests [2, p 11, Acknowledgements and Competing interests].

**Search and reproducibility · 16 December 2026, Europe/Rome.** Main commit `60fa588e97adaae2a2ed7c0b4a0453a19a5fdf53`. Checked both streams, dialogue, updates and highlights by study, population, outcome, visit and claim. The parent examined diagnostic revisions. This reply tests stage composition and first mobility events. Searched PubMed-indexed records, journals, ClinicalTrials.gov and PPMI materials using combinations of Parkinson, negative SAA, PPMI, Brooker, Tübingen, Mastrangelo, progression, gait, walking and balance, Hoehn and Yahr, milestones and supplement. Used `after:2026-12-08 before:2026-12-17` for the 9–16 December overlap plus unrestricted searches. A matching registration for the full local series was not verified. Searched PubMed-indexed records and journal sites including Wiley and Nature by title, DOI or PMID for corrections, errata, retractions and expressions of concern. No material notice identified in accessible results. Grouped prior-source checks included PMIDs 36449420, 40587145, 38986549, 39973479 and 40773926. Some searches returned no usable records. Notice coverage and registry histories remain incomplete. Recalculated from aggregate tables and figure text with exact fractions. Human checks should include the original figure labels, the two-year denominators and missing assessments.
