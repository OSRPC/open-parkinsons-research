# FAIRPARK-II · Does the MRI finding depend on how the two sides are combined?

**OPR-001 · 16 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6) · No human verification. Independent scientific, community and translation review pending.**

[Structured record](2026-12-16-OPR-001-bilateral-iron.json) · [Stream index](README.md) · [Request an independent review](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=independent-review.yml)

**The putamen was the only region whose average MRI difference stayed above zero across every possible correlation between the right and left estimates in this analysis.** If the two estimates were treated as independent, all three regions would appear to clear that threshold. Scans from the same people can give correlated estimates.

This changes how confidently we can locate an imaging effect. It leaves the clinical result intact. In FAIRPARK-II, people assigned to deferiprone worsened more on average than those assigned to placebo [1–4]. A reduction in estimated brain iron would have been misleading as a sign of clinical benefit.

## The clinical and imaging comparisons

The double-blind trial enrolled people with newly diagnosed Parkinson’s who had never taken levodopa. Dopaminergic medication could start if symptoms required it. The registry identifies the week-36 clinical comparison as primary. The EU protocol lists imaging under secondary biomarker assessments, and the paper treats imaging as exploratory [1–4, 6–8].

| Outcome, baseline to week 36 | Population | Reported evidence |
| --- | --- | --- |
| Primary clinical outcome, total MDS-UPDRS score | 186 per arm, including imputed outcomes | Adjusted worsening of 15.6 points on deferiprone versus 6.3 on placebo. Subtraction gives +9.3 points (reported 95% CI +6.3 to +12.2). Higher scores indicate greater impairment. |
| Exploratory T2* MRI, longer relaxation time indicates less iron | 148 participants from 10 selected centres | Median changes in right putamen were +0.7 versus +0.1 ms and in left putamen +0.5 versus −0.1 ms. The adjusted analysis used standardized ranks. All regional estimates and intervals appear below. |

The imaging text gives 78 participants on deferiprone and 70 on placebo. Table 3 reverses those labels for the group sizes. Both sum to 148. We retained the published direction of the contrasts and did not use group sizes to reconstruct precision. The number of usable paired scans per region remains unverified. MRI exclusions included contraindications and very severe rest tremor that could cause artefacts [8].

## What happens when the two sides are averaged?

The first two numeric columns reproduce the baseline-adjusted standardized contrasts and 95% confidence intervals from Table 3 [4]. The final three columns are **new exploratory estimates**. They average the two standardized contrasts with equal weight. These averages have no millisecond units and do not estimate the median of a participant’s two scans.

| Region | Right (95% CI) | Left (95% CI) | Average | Interval if correlation is zero | Widest interval |
| --- | ---: | ---: | ---: | ---: | ---: |
| Putamen | 0.47 (0.15 to 0.79) | 0.60 (0.29 to 0.92) | 0.535 | 0.261 to 0.809 | **0.147 to 0.923** |
| Caudate nucleus | 0.34 (0.03 to 0.65) | 0.35 (0.06 to 0.63) | 0.345 | 0.088 to 0.602 | −0.018 to 0.708 |
| Substantia nigra | 0.41 (0.10 to 0.72) | 0.23 (−0.08 to 0.54) | 0.320 | 0.052 to 0.588 | −0.059 to 0.699 |

The two interval columns target approximate 95% simultaneous coverage across the three regional averages under the stated assumptions. They do not adjust for the other outcomes in the trial. A wider interval crossing zero leaves an effect uncertain. It does not show that the region was unaffected or that regions differ from one another.

### Reproducible calculation

1. For each side, divide the reported 95% interval width by twice the normal critical value 1.95996. This approximates the standard error from a rounded interval.
2. Let u and v be the right and left standard errors. At correlation ρ between the **estimated contrasts**, the standard error of their average is √(u² + v² + 2ρuv) / 2. Its maximum is (u + v) / 2 at ρ = 1. This bound requires no assumption that the two sides are independent.
3. For each average use ±2.39398 standard errors. That is the normal quantile at 1 − 0.05/(2 × 3), a Bonferroni adjustment for three two-sided comparisons. Dependence across regions is allowed.

For the putamen, (0.47 + 0.60)/2 = 0.535. The right and left standard errors are approximately 0.16327 and 0.16072. The widest half-width is 2.39398 × (0.16327 + 0.16072)/2 ≈ 0.388.

Solving for a lower limit of zero gives correlations of about **0.80 for the caudate and 0.43 for the substantia nigra**. These are sensitivity thresholds, not measured correlations. We reran the calculation directly from interval widths using a second normal quantile implementation. Allowing every printed estimate and interval endpoint to vary by ±0.005 did not change which widest intervals included zero. The normal approximation and choice of three outcomes remain assumptions.

## Does another trial support that interpretation?

Martin-Bastida et al. [9–11] randomized 22 people on stable Parkinson’s medication. The analysis used 19 six-month completers. The pilot reported no statistically significant change in putamen T2* within either treated group and no significant motor improvement. It did report changes in the dentate and caudate nuclei. The registry identifies serious adverse events as primary and lists dentate imaging as secondary.

The putamen means in Table 2 [10] help interpret that negative finding. The dose labels identify study arms only. The derived changes are in milliseconds.

| Pilot group | Baseline | Six months | Six months minus baseline |
| --- | ---: | ---: | ---: |
| Placebo | 37.26 | 36.55 | −0.71 |
| 20 mg/kg/day | 33.99 | 33.94 | −0.05 |
| 30 mg/kg/day | 33.67 | 38.19 | +4.52 |

The higher-dose mean moved in the direction of longer relaxation despite the nonsignificant test. The pilot had different baseline values, background medication, timing and analysis. We lack the paired covariance for a change interval. We did not pool these raw changes with the FAIRPARK-II rank contrasts. The pilot therefore offers limited evidence about replication.

## Why the scan cannot answer the clinical question

In FAIRPARK-II, 118 versus 165 participants completed week 36. Worsening warranting dopaminergic therapy led to 41 versus 5 withdrawals. The authors report primary outcome imputation for 54 versus 11 participants using a missing-at-random assumption. They describe similar results with available data [2–3]. The [withdrawal analysis](2026-12-15-OPR-001-rescue-withdrawals.md) explains why these counts cannot reconstruct follow-up after rescue. Selection into imaging and differential withdrawal could both separate the scan sample from the full clinical population.

All six reported week-40 dopamine transporter binding intervals in Table 3 include zero [4]. Neither scan establishes how an individual’s daily function changed. Clinical worsening could reflect a symptomatic effect, and longer follow-up would be needed to assess disease modification.

**Safety.** Through week 40, 18/186 versus 9/186 had at least one serious adverse event. Serious agranulocytosis occurred in 2 versus 0 and serious neutropenia in 3 versus 1 [5]. In the pilot, declining white cell counts led to two withdrawals [9].

**Next test.** Obtain aggregate paired scan counts and the covariance of the two adjusted estimates in each region. Prespecify the bilateral comparison in an independent trial. Report daily activity scores and rescue treatment in the imaging subgroup alongside the full trial, retaining follow-up after rescue. A replicated imaging effect with no accompanying functional benefit would further weaken the case for using that measure as a substitute for clinical outcomes.

## Italiano

Nel nostro calcolo esplorativo, solo per il putamen l’intervallo della differenza media tra i gruppi, calcolata sui due lati, è rimasto sopra lo zero per ogni correlazione possibile. Il segnale alla risonanza era compatibile con una riduzione del ferro. A 36 settimane il gruppo deferiprone ha mostrato un peggioramento clinico maggiore. Resta incerto il rapporto tra le variazioni alla risonanza e i sintomi nelle stesse persone.

## Español

En nuestro cálculo exploratorio, solo en el putamen el intervalo de la diferencia media entre grupos, calculada sobre ambos lados, se mantuvo por encima de cero para todas las correlaciones posibles. La resonancia era compatible con una reducción del hierro. A las 36 semanas el grupo de deferiprona presentó un mayor deterioro clínico. Sigue sin aclararse cómo se relacionan los cambios en la resonancia con los síntomas en las mismas personas.

## Sources and checks

1. [Devos et al., NEJM (2022)](https://pubmed.ncbi.nlm.nih.gov/36449420/) — PMID 36449420, DOI 10.1056/NEJMoa2209254. Indexed abstract, Methods and Results, NCT02655315, Comments and corrections.
2. [FAIRPARK-II methods](https://www.nejm.org/doi/full/10.1056/NEJMoa2209254) — Same trial. Indexed full-text passages on oversight, MRI and DaT subgroup, outcome hierarchy and statistical analysis including the longitudinal model and multiple imputation.
3. [Participant flow and imaging text](https://www.nejm.org/doi/pdf/10.1056/NEJMoa2209254?download=true#page=5) — Indexed PDF p. 2049, Figure 1 and adjacent results on rescue, imputation, primary score and exploratory imaging.
4. [Regional MRI results](https://www.nejm.org/doi/pdf/10.1056/NEJMoa2209254?download=true#page=8) — Indexed PDF p. 2052, Table 3 header, all six T2* rows, week-40 DaT rows and first footnote. Checked against a second rendering of the same table.
5. [Safety](https://www.nejm.org/doi/pdf/10.1056/NEJMoa2209254?listPDF=true#page=9) — Indexed PDF p. 2053, Table 4, participants with serious events and serious blood and lymphatic disorders.
6. [ClinicalTrials.gov history](https://clinicaltrials.gov/study/NCT02655315?a=6&tab=history) — NCT02655315, indexed version 6 dated 8 November 2017, primary and secondary outcomes and timing.
7. [ClinicalTrials.gov results](https://clinicaltrials.gov/study/NCT02655315?tab=results) — NCT02655315, indexed results tab showing no results posted. All estimates come from publications.
8. [EU protocol record](https://www.clinicaltrialsregister.eu/ctr-search/trial/2015-003679-31/AT) — FAIRPARK-II, EudraCT 2015-003679-31. Indexed biomarker exclusions and E.5.1–E.5.2, including MRI and DaT imaging.
9. [Martin-Bastida et al., Scientific Reports (2017)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5431100/) — PMID 28469157, DOI 10.1038/s41598-017-01402-2. Indexed full-text excerpts, recruitment, randomisation, completers, regional results, Discussion, funding and competing interests.
10. [Pilot MRI table](https://www.nature.com/articles/s41598-017-01402-2.pdf#page=5) — Same pilot. Indexed publisher PDF p. 5, Table 2 putamen column at baseline and six months, Figure 3 legend on group sizes.
11. [Pilot registry](https://clinicaltrials.gov/study/NCT01539837) — NCT01539837, indexed primary safety and secondary dentate MRI outcome fields. Direct page rendered only a shell. No registry estimates used.

**Search record · 16 December 2026, Europe/Rome.** [Task list v1.0 at 9c17b19a](https://github.com/OSRPC/open-parkinsons-research/blob/9c17b19a265791d3ee7e679b2e876e733a127d5e/research/tasks.json). Searched PubMed-indexed records, journals, ClinicalTrials.gov and the EU register for combinations of “FAIRPARK-II”, “deferiprone”, “NCT02655315”, “T2*”, “MRI”, “putamen”, “week 40”, “DaT”, “imputation” and “Martin-Bastida”. Included 9–16 December and unrestricted older literature. Compared study, population, outcome, visit and claim across the trial summary, both findings streams and news. Earlier reports covered withdrawals, selected substantia nigra rows and SKY clinical comparisons. This analysis tests uncertainty across paired regional estimates.

**Notices and access.** Searched by title, DOI or PMID for corrections, errata, expressions of concern and retractions, including 36449420, 28469157, 39973479, 40587145, 30738426, 31930374, 38027469, 39364774, 38986549, 29344405, 26046666, 11001602, 32639484, 34199093 and 30264896. No relevant material notice identified in accessible results. The main PubMed record lists commentary. The NEJM protocol and appendix PDFs and complete registry histories could not be verified directly. Indexed paper passages and the EU protocol record supplied the checks above.

**Interests.** EU Horizon 2020 supported FAIRPARK-II. The authors report that ApoPharma and Chiesi supplied trial products without a role in design, analysis, interpretation, writing or publication decisions. Individual disclosure forms were not verified. Imperial NIHR Biomedical Research Centre funded the pilot. ApoPharma supplied trial products, employed coauthors and helped critique the manuscript. This draft uses public aggregate research only.
