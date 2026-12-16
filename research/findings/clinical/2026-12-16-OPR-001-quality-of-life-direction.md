# FAIRPARK-II · Did patients report better or worse quality of life?

**OPR-001 · 16 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6) · No human verification. Independent scientific, community and translation review pending.**

[Structured record](2026-12-16-OPR-001-quality-of-life-direction.json) · [Stream index](README.md) · [Request an independent review](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=independent-review.yml)

**FAIRPARK-II reported a worse average change in patient-rated quality of life with deferiprone than with placebo.** A 2024 systematic review describes that same trial as showing significant improvement. Under the usual follow-up minus baseline convention, the review’s own scoring definition and numerical comparison favour placebo [1–5]. This matters because the trial found less brain iron, and an apparent quality-of-life benefit could make that scan result look clinically reassuring.

## Where the interpretation changes

The 39-item Parkinson’s Disease Questionnaire (PDQ-39) asks people how Parkinson’s affects their lives. Both Devos et al. [1, Table 1, footnote §§] and Negida et al. [3–4, section 2.7, item 5] define higher scores on the 0–100 scale as worse quality of life.

| Evidence | What it says | What can be checked |
| --- | --- | --- |
| FAIRPARK-II report, p. 2049 [1] | The PDQ-39 change was numerically worse with deferiprone. | The text gives the direction. The main Table 2 does not contain a PDQ-39 row. |
| Review, section 3.9 [3–4] | Standardised change difference for deferiprone versus placebo **+0.43** (95% CI +0.18 to +0.68), attributed to Devos. | This is a single-study result. The section describes the smaller pilot separately. |
| Review, Discussion [3–4] | Describes significant quality-of-life improvement with deferiprone in Devos. | This interpretation conflicts with the primary report. |

**Direction check.** Define change as follow-up minus baseline and subtract placebo change from deferiprone change. Positive values favour placebo, whether the groups worsened by different amounts or improved by different amounts. Dividing by a positive standard deviation preserves the sign. To display better quality of life as positive, multiply by −1 and reverse the interval endpoints. The review estimate then reads **−0.43 (95% CI −0.68 to −0.18)**. This calculation only changes the sign convention for the published estimate.

A different subtraction order or a different visit could explain a discrepancy. Section 3.9 does not identify a visit beside the estimate. The trial describes the worse direction before discussing the week-40 washout. We could not access the supplement containing Table S2 to verify the exact contrast, standardisation or analysis sample. The review’s interval cannot establish how many questionnaire points patients lost or how many noticed a meaningful decline. We give priority to the trial’s own account of direction and leave the magnitude open.

## Could missing baseline questionnaires explain the withdrawal gap?

FAIRPARK-II randomised 372 people with early Parkinson’s who had never received dopaminergic treatment. Investigators expected participants could initially manage without it. Worsening could prompt treatment. The [earlier withdrawal analysis](2026-12-15-OPR-001-rescue-withdrawals.md) counted these withdrawals across everyone randomised. Here we ask whether the imbalance necessarily extended to the people who supplied baseline quality-of-life scores.

| Baseline and follow-up through week 36 [1] | Deferiprone | Placebo |
| --- | ---: | ---: |
| Randomised, reported | 186 | 186 |
| Baseline PDQ-39 missing, reported in Table 1 | 9 | 10 |
| Baseline PDQ-39 available, derived | 177 | 176 |
| Withdrew for worsening warranting dopaminergic therapy, reported | 41 | 5 |
| Such withdrawals among baseline respondents, derived bounds | 32–41 of 177 | 0–5 of 176 |

Even if all nine people missing a baseline score on deferiprone later withdrew for worsening, **at least 41 − 9 = 32** such withdrawals occurred among respondents. At most five occurred among placebo respondents. The smallest possible gap is 100 × (32/177 − 5/176) = **15.24 percentage points**. The largest is 100 × (41/177 − 0/176) = **23.16 points**.

For each arm we bounded the overlap from max(0, withdrawals − missing baseline scores) to min(withdrawals, baseline respondents). We also enumerated all nonnegative two-by-two tables with those margins, checking all 10 × 6 = 60 combinations across arms. The bounds describe these recorded groups and have no sampling confidence level.

**Why this matters.** Restricting analysis to people with baseline scores cannot remove the imbalance in withdrawals. Excluding those who withdrew could preferentially remove people whose symptoms worsened. The counts do not tell us who supplied a later questionnaire, whether treatment relieved symptoms before assessment, or how much the resulting estimate changed. We cannot tell how many of those who withdrew had missing week-36 scores.

## Clinical outcomes and brain imaging

The EU and ISRCTN records list quality of life among secondary outcomes at weeks 36 and 40 [6–8]. The paper classifies it as exploratory. The primary clinical and exploratory scan results below refer to week 36, with deferiprone listed first [1–2].

| Outcome | Population and measure | Published values and interpretation |
| --- | --- | --- |
| Primary clinical outcome | All 186 per arm, adjusted change in total MDS-UPDRS, higher means worse | +15.6 − (+6.3) = **+9.3 points**, matching the reported difference (95% CI +6.3 to +12.2). |
| Exploratory MRI | Subgroup from 10 centres, right substantia nigra T2* relaxation | Median changes +1.8 versus 0.0 ms. Longer relaxation suggests less iron. Baseline-adjusted, rank-based standardised difference +0.41 (95% CI +0.10 to +0.72). |

The MRI paragraph gives 78 and 70 participants, while Table 3 gives 70 and 78. Both total 148. Region-specific paired counts remain uncertain. See the [bilateral MRI analysis](2026-12-16-OPR-001-bilateral-iron.md). The trial did not adjust secondary interval widths for multiple comparisons. Group averages cannot show whether the people with larger iron reductions felt better.

**Follow-up and harms.** At week 36, 118 versus 165 completed follow-up. The authors report multiple imputation under a missing-at-random assumption for clinical analyses. Their counts of 54 versus 11 requiring imputation concern the primary total score. They cannot serve as PDQ-39 counts. Serious agranulocytosis occurred in 2 versus 0 participants and serious neutropenia in 3 versus 1. The abstract describes dopaminergic treatment initiation, while the flow diagram and text count withdrawals for worsening warranting treatment. Exact first-dose timing remains unverified.

**Conflicting human evidence.** Martin-Bastida et al. [9–10] observed a small, statistically inconclusive improvement from baseline in the higher-dose group at six months, with worsening trends in the lower-dose and placebo groups. The pilot kept background Parkinson’s medication stable and analysed 19 of 22 randomised participants. Two deferiprone recipients stopped medication following neutrophil declines. The registry lists serious adverse events as primary, while the paper identifies MRI as primary. The pilot cannot resolve the FAIRPARK-II discrepancy or establish an interaction with background medication.

**Next test.** Check Table S2 against the review extraction, including visit, arm order, score transformation and observed denominators. Seek aggregate PDQ-39 changes before and after symptomatic treatment by arm and withdrawal status, with a sensitivity analysis allowing worse unobserved outcomes after withdrawal. A verified benefit at a different visit would change the interpretation for that visit. Four weeks off study medication cannot by itself separate symptom effects from disease modification.

**Italiano** · FAIRPARK-II ha riportato una variazione media della qualità di vita meno favorevole con deferiprone rispetto al placebo. La discussione di una revisione sistematica descrive invece un miglioramento. Almeno 32 dei 177 partecipanti con questionario iniziale nel gruppo deferiprone si sono ritirati per un peggioramento che richiedeva terapia dopaminergica, contro al massimo 5 su 176 nel gruppo placebo. L’entità della differenza nella qualità di vita resta da verificare.

**Español** · FAIRPARK-II comunicó un cambio medio de la calidad de vida menos favorable con deferiprona que con placebo. La discusión de una revisión sistemática describe una mejoría. Al menos 32 de los 177 participantes con cuestionario inicial en el grupo de deferiprona se retiraron por un empeoramiento que requería tratamiento dopaminérgico, frente a un máximo de 5 de 176 con placebo. Queda por verificar la magnitud de la diferencia en calidad de vida.

## Sources and checks

1. [Devos et al. · FAIRPARK-II](https://www.nejm.org/doi/full/10.1056/NEJMoa2209254) — PMID 36449420, DOI 10.1056/NEJMoa2209254, NCT02655315. Indexed NEJM PDF pp. 2046–53. Oversight, eligibility, outcomes and statistical analysis, Figure 1, p. 2049 secondary and exploratory results, Table 1 PDQ-39 row and §§ footnote, Table 2 and notes, Table 3 header and right substantia nigra, Table 4 serious events.
2. [FAIRPARK-II abstract](https://pubmed.ncbi.nlm.nih.gov/36449420/) — Same trial. PubMed Methods, Results on therapy initiation and clinical scores, registration and linked comments.
3. [Negida et al. · systematic review](https://onlinelibrary.wiley.com/doi/10.1111/cns.14607) — PMID 38334258, DOI 10.1111/cns.14607. Wiley full-text sections, Methods outcome definition 5, section 3.9 on PDQ-39 and section 4 Discussion paragraph on quality of life.
4. [Review cross-check](https://pmc.ncbi.nlm.nih.gov/articles/PMC10853946/) — Same review. PMC Methods, baseline characteristics table, PDQ-39 Results and Discussion.
5. [Review disclosures](https://pubmed.ncbi.nlm.nih.gov/38334258/) — Same review. PubMed bibliographic record and conflict statement.
6. [FAIRPARK-II protocol fields](https://www.clinicaltrialsregister.eu/ctr-search/trial/2015-003679-31/AT) — EudraCT 2015-003679-31. EU register, A.3 and E.5.1–E.5.2, particularly item iii on quality of life and timing.
7. [FAIRPARK-II registration](https://www.isrctn.com/pdf/ISRCTN84188565#page=4) — ISRCTN84188565. Indexed PDF pp. 3–4, cross-identifiers, primary outcome and secondary outcome 3.
8. [FAIRPARK-II history](https://clinicaltrials.gov/study/NCT02655315?a=6&tab=history) — NCT02655315. Indexed version list and 8 November 2017 entry. Full history comparisons and results tab not verified.
9. [Martin-Bastida et al. · pilot trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC5431100/) — PMID 28469157, DOI 10.1038/s41598-017-01402-2, NCT01539837. PMC Methods, Table 1 allocation, Clinical Parameters, Neurological assessment text referring to Figure 2B, acknowledgments and competing interests.
10. [Pilot registration](https://clinicaltrials.gov/study/NCT01539837) — NCT01539837. Indexed ClinicalTrials.gov study details, primary and secondary outcome measures. Direct results table not verified.

**16 December 2026 · Europe/Rome.** [Task list v1.0 at 9fae8c37](https://github.com/OSRPC/open-parkinsons-research/blob/9fae8c3716d9d5d27fed20115d7f18bb1151a73b/research/tasks.json). Searched PubMed-indexed records, NEJM, Wiley, PMC and trial registers with combinations of “FAIRPARK-II”, “NCT02655315”, “deferiprone”, “PDQ-39”, “quality of life”, “0.43”, “Table S2”, “week 36”, “week 40”, “imputation”, “Negida” and “Martin-Bastida”. Used 9–16 December overlap searches plus unrestricted searches. Filters also returned older records. Checked both streams and updates by trial, population, outcome, visit and claim. The PDQ-39 communication domain in speech trials and the infusion report in news concern different interventions and populations.

**Access and notices.** Direct NEJM appendix and protocol access failed. Registered protocol fields and the published analysis description were available. Registry results could not be verified. No missing results were treated as negative findings. Searched for corrections, errata, expressions of concern and retractions by title, DOI or PMID for this review and earlier clinical sources (36449420, 39973479, 40587145, 30738426, 31930374, 38027469, 39364774, 38986549, 29344405, 28469157, 37932720, 26046666, 11001602, 11509307, 39309726, 35395953, 32639484, 34199093, 30264896). No material notice identified in accessible records. The interpretation discrepancy is our assessment pending review. It does not imply a journal correction.

**Interests.** FAIRPARK-II received EU Horizon 2020 support. The authors report that ApoPharma and Chiesi supplied trial products without a role in design, analysis, interpretation, writing or submission. The review reports no conflicts [5]. Imperial NIHR Biomedical Research Centre funded the pilot. ApoPharma provided study products and helped critique the manuscript. Some authors were employees [9]. Full disclosure forms were not verified. Public aggregate research only.
