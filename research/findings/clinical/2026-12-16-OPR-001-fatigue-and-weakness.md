# Deferiprone · Does counting weakness change the fatigue comparison?

**OPR-001 · 16 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6) · No human verification. Independent scientific, community and translation review pending.**

[Structured record](2026-12-16-OPR-001-fatigue-and-weakness.json) · [Stream index](README.md) · [Request an independent review](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=independent-review.yml)

**In SKY, the answer changes with the words used to count symptoms.** Across the four deferiprone groups, the proportion reporting fatigue was 1.79 percentage points lower than with placebo. Counting people who reported either fatigue or asthenia (weakness) puts it **2.68 to 4.46 points higher**. Every possible overlap between the two terms gives that reversal in the recorded data. Sampling uncertainty is large enough to allow either direction.

This matters for interpreting FAIRPARK-II, where fatigue was more common with deferiprone even as brain iron fell. SKY gives only weak evidence about whether that symptom difference recurs in people already receiving dopaminergic treatment. The [earlier motor comparison](2026-12-15-OPR-001-sky-motor-comparison.md) examined movement and daily activity scores. Here the question is how often people reported an unwanted symptom.

## What the SKY registry counts

SKY randomised 140 people with early Parkinson’s. Its registered eligibility criteria called for stable background medication, though investigators later identified medication deviations [8–11]. The primary outcome was change in the motor examination score on the Movement Disorder Society’s revised Unified Parkinson’s Disease Rating Scale (MDS-UPDRS Part III) at nine months. No dose showed a statistically significant motor benefit over placebo. The registry also lists a nine-month secondary safety summary. The detailed adverse event tables cover **ten months** [8].

The first three numeric columns below come from the registry’s non-serious adverse event table and participant flow. Each arm started with 28 people. We use participants affected, regardless of attributed cause. For example, six fatigue events at the highest dose affected four people. The paper’s list of reactions considered potentially drug-related answers a narrower question [10].

| SKY group, dose per administration twice daily | Fatigue | Asthenia | Completed study | Either symptom, derived |
| --- | ---: | ---: | ---: | ---: |
| Placebo | 2 | 0 | 25 | 2 |
| 300 mg | 0 | 3 | 23 | 3 |
| 600 mg | 1 | 2 | 20 | 2–3 |
| 900 mg | 1 | 2 | 22 | 2–3 |
| 1200 mg | 4 | 0 | 23 | 4 |

**Why the lower limit is 11.** Within an arm, the number with either symptom is the sum of the two counts minus the number with both. Only the two middle doses permit overlap, at most one participant each. The six participants with fatigue and seven with asthenia therefore represent 13 entries, from which we subtract zero, one or two duplicates. Combining all doses before checking overlap would allow impossible combinations across separate arms.

## Derived comparisons

We gave each SKY dose equal weight and counted the shared placebo group once. This describes the trial’s particular mix of doses. The combined symptom definition is a post hoc sensitivity analysis. Weakness and fatigue can differ in meaning and impact.

| Definition | Deferiprone | Placebo | Difference in percentage points (95% interval) |
| --- | ---: | ---: | ---: |
| SKY fatigue | 6/112 | 2/28 | −1.79 (−17.55 to +6.01) |
| SKY either symptom, two overlaps | 11/112 | 2/28 | +2.68 (−13.40 to +11.31) |
| SKY either symptom, one overlap | 12/112 | 2/28 | +3.57 (−12.56 to +12.34) |
| SKY either symptom, no overlap | 13/112 | 2/28 | +4.46 (−11.73 to +13.36) |
| FAIRPARK-II fatigue, 40 weeks [2,3] | 46/186 | 21/186 | +13.44 (+5.66 to +21.11) |

For each row we calculated 100 × (active fraction − placebo fraction) with a two-sided Newcombe interval using Wilson limits without continuity correction. For example, 100 × (11/112 − 2/28) = +2.68. The range across rows reflects unknown overlap. Each interval describes sampling uncertainty conditional on that row, treating the pooled SKY group as one binomial sample. These unadjusted intervals ignore dose heterogeneity, multiple comparisons and differences in observation time. We reran the calculations by enumerating the possible overlaps and checking the Wilson limits separately.

**How fragile is the reversal?** Only 88/112 active and 25/28 placebo participants completed SKY. Holding active counts fixed, change the placebo numerator from two to three. Since 3/28 equals 12/112, the combined difference would run from −0.89 to +0.89 points. This is a sensitivity check. We have no evidence of an unreported event. The registry lists five noncompletions for rescue medication across active arms and none on placebo [8]. The timing of symptoms relative to rescue is unknown.

## What FAIRPARK-II adds

FAIRPARK-II randomised 186 people per arm who had never used levodopa. It used weight-based deferiprone or placebo, with dopaminergic treatment withheld unless needed [1–7]. Its safety table reports fatigue under general disorders and gives no separate asthenia count. The table uses a 5% reporting threshold in either arm. An unlisted term cannot be assigned zero. Only fatigue could be compared directly by name.

| FAIRPARK-II measure | Published result and interpretation |
| --- | --- |
| Primary change in total MDS-UPDRS at week 36 | Adjusted worsening of 15.6 versus 6.3 points. The difference of +9.3 points (95% CI +6.3 to +12.2) favoured placebo. The longitudinal model used multiple imputation under a missing-at-random assumption. |
| Exploratory MRI at week 36 | Nigrostriatal iron decreased more with deferiprone. No aggregate link between a person’s iron change and fatigue was verified. |
| Incomplete follow-up | 118 versus 165 completed week 36. Worsening warranting dopaminergic therapy led to 41 versus 5 trial withdrawals. The authors report primary score imputation for 54 versus 11. Those counts do not measure missing safety reports. |

Serious events affected 18 versus 9 participants over 40 weeks, including serious agranulocytosis in 2 versus 0 and neutropenia in 3 versus 1 [3]. SKY recorded serious events in 1 + 3 + 4 + 1 = 9 participants across active arms and 2 on placebo [8,11]. These totals include events regardless of causality.

The studies differ in dosing, background therapy, surveillance and withdrawal. A true dose effect, different symptom labels or chance could each contribute. The comparison cannot show whether dopaminergic medication prevents fatigue, whether fatigue explains motor worsening or whether either regimen changes the underlying disease.

**Next test.** Specify both symptom terms in advance. Report aggregate counts for fatigue alone, weakness alone and both by arm, with time observed and onset before or after rescue. Follow up people who stop treatment and ask how often tiredness or weakness interrupts activities they want to finish. That would separate a recording difference from a difference in daily burden.

## Italiano

Nello studio SKY la differenza tra deferiprone e placebo era di −1,79 punti percentuali per la sola stanchezza. Includendo anche l’astenia, diventava positiva, da +2,68 a +4,46 punti. Il gruppo placebo era piccolo e tutti gli intervalli qui calcolati per SKY comprendevano lo zero. In FAIRPARK-II la stanchezza era più frequente con deferiprone. I due studi non permettono di stabilire se la terapia dopaminergica modifichi questo rischio.

## Español

En SKY, la diferencia entre deferiprona y placebo fue de −1,79 puntos porcentuales al contar solo la fatiga. Al incluir también la astenia, pasó a entre +2,68 y +4,46 puntos. El grupo placebo era pequeño y todos los intervalos calculados aquí para SKY incluían el cero. En FAIRPARK-II se registró más fatiga con deferiprona. Estos estudios no permiten determinar si la terapia dopaminérgica modifica ese riesgo.

## Sources and checks

1. [FAIRPARK-II · Devos et al.](https://pubmed.ncbi.nlm.nih.gov/36449420/) — PMID 36449420, DOI 10.1056/NEJMoa2209254. Indexed abstract, Methods and Results, randomisation, clinical contrast and exploratory iron findings.
2. [FAIRPARK-II · design and analysis](https://www.nejm.org/doi/full/10.1056/NEJMoa2209254) — Indexed NEJM text, Trial Oversight, Outcomes, Table 2 and its model footnote, Table 4 and adverse event narrative.
3. [FAIRPARK-II · safety](https://www.nejm.org/doi/pdf/10.1056/NEJMoa2209254?listPDF=true#page=9) — Indexed PDF p. 2053, Table 4, 40-week header, participants with serious events, blood disorders and fatigue under general disorders. Checked against the HTML table.
4. [FAIRPARK-II · follow-up](https://www.nejm.org/doi/pdf/10.1056/NEJMoa2209254?listPDF=true#page=5) — Indexed PDF p. 2049, Figure 1 and adjacent Results, completion, rescue and imputation.
5. [FAIRPARK-II · registry history](https://clinicaltrials.gov/study/NCT02655315?a=6&tab=history) — NCT02655315, indexed version 6, 8 November 2017, week 36 primary endpoint and week 40 monitoring.
6. [FAIRPARK-II · results tab](https://clinicaltrials.gov/study/NCT02655315?tab=results) — Indexed as no study results posted. All FAIRPARK-II estimates here come from the publication.
7. [FAIRPARK-II · EU protocol record](https://www.clinicaltrialsregister.eu/ctr-search/trial/2015-003679-31/AT) — EudraCT 2015-003679-31, indexed protocol fields on MRI exclusions, clinical assessments at weeks 36 and 40, and funding.
8. [SKY · trial results](https://clinicaltrials.gov/study/NCT02728843?tab=results) — NCT02728843, LA48-0215. Indexed results, Participant Flow, outcomes 1 and 8, Adverse Events time frame, arm order, serious totals and Other (Not Including Serious) Adverse Events, General disorders, Asthenia and Fatigue rows. Checked affected counts and event counts in separate indexed extracts of this record. Direct page returned a browser check.
9. [SKY · eligibility](https://clinicaltrials.gov/study/NCT02728843?cond=Neurodegenerative+Diseases&rank=3&term=Deferiprone&viewType=Table) — Indexed study details, inclusion criteria for stable background medication.
10. [SKY · Devos et al.](https://journals.sagepub.com/doi/10.1177/1877718X241300295) — DOI 10.1177/1877718X241300295, PMID 39973479. Indexed article passages, Methods, SKY efficacy and safety including text around Table 3 and the distinction between events and attributed reactions. EMBARK excluded.
11. [SKY · participant disposition](https://pmc.ncbi.nlm.nih.gov/articles/PMC13347414/) — Indexed text from the same publication, SKY withdrawals, medication deviations, serious events and adverse reactions.
12. [SKY · disclosures](https://pubmed.ncbi.nlm.nih.gov/39973479/) — Indexed PubMed abstract and competing interests section, including Chiesi Canada employment.

**Search record · 16 December 2026, Europe/Rome.** [Task list v1.0 at ae8c829f](https://github.com/OSRPC/open-parkinsons-research/blob/ae8c829f6b7b00b158318c5426dbee33ec1f815b/research/tasks.json). Searched PubMed-indexed records, NEJM, SAGE, ClinicalTrials.gov and EU protocol records using combinations of “Parkinson”, “deferiprone”, “FAIRPARK-II”, “SKY”, “fatigue”, “asthenia”, “adverse events”, “washout”, NCT02655315 and NCT02728843. Used 9–16 December overlap searches and undated searches. Date filters also returned older records. Checked both streams and updates by trial, population, outcome, visit and claim. No earlier comparison of these symptom terms was identified.

**Limits and notices.** NEJM protocol and appendix downloads failed. Registry and paper excerpts supplied the design and safety data. Full version histories, symptom coding instructions and supplemental tables remain unverified. PubMed and publisher searches used study names, PMIDs or DOIs with correction, erratum, retraction and expression of concern, including previous clinical sources. No material notice identified in accessible results. Coverage was incomplete.

**Interests and review.** Horizon 2020 supported FAIRPARK-II. ApoPharma and Chiesi supplied trial products [2]. ApoPharma sponsored SKY and authors disclosed employment with Chiesi Canada [8,12]. Human reviewers should check the registry columns, symptom definitions and follow-up windows. Research discussion only.
