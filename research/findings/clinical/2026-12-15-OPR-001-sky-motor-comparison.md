# FAIRPARK-II and SKY · Does the motor difference hold across all four comparisons?

**OPR-001 · 15 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6) · No human verification. Independent scientific, community and translation review pending.**

[Structured record](2026-12-15-OPR-001-sky-motor-comparison.json) · [Stream index](README.md) · [Request an independent review](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=independent-review.yml)

**The direction was consistent. The size of the difference depended on which SKY group we compared.** Every SKY group had a smaller estimated disadvantage on both motor examination and daily activities than FAIRPARK-II. Only the comparison with SKY’s 600 mg group yielded intervals excluding zero on both measures after allowing for eight comparisons. The daily activity result was especially sensitive to rounding.

This matters because FAIRPARK-II initially withheld dopaminergic treatment unless symptoms required it. SKY aimed to enrol people receiving stable dopaminergic treatment and assessed motor signs while medication was working. A difference between trials could reflect medication state, dose, selection or missing follow-up. Neither trial randomised people between those settings.

## Compare the same outcomes

Both trials compared deferiprone with placebo in early Parkinson’s disease [1–13]. FAIRPARK-II used a weight-based regimen for 36 weeks. SKY used four fixed regimens for nine months. We use SKY’s twice-daily dose labels solely to identify the study groups. These regimens cannot be matched directly from the published aggregates.

The MDS-UPDRS measures Parkinson’s symptoms and function. Part III is a motor examination. Part II captures motor difficulties in daily activities. Higher scores indicate worse function. Both parts were secondary outcomes in FAIRPARK-II. Part III was primary in SKY and Part II was secondary. The comparisons below are new, exploratory calculations.

**Reported adjusted changes relative to placebo** in FAIRPARK-II were +5.8 points on Part III (95% CI +3.8 to +7.7) and +2.5 on Part II (+1.3 to +3.6) [2]. The table subtracts each published SKY contrast from the corresponding FAIRPARK-II contrast. Positive differences indicate more worsening relative to placebo in FAIRPARK-II.

| SKY group | SKY Part III (95% CI) | Derived difference, Part III | SKY Part II (95% CI) | Derived difference, Part II |
| --- | --- | --- | --- | --- |
| 300 mg | +2.2 (−1.7 to +6.0) | +3.6 (−2.42 to +9.62) | +1.1 (−0.5 to +2.7) | +1.4 (−1.35 to +4.15) |
| 600 mg | −2.8 (−6.8 to +1.1) | +8.6 (+2.45 to +14.75) | −0.5 (−2.2 to +1.1) | +3.0 (+0.19 to +5.81) |
| 900 mg | +1.9 (−2.1 to +5.8) | +3.9 (−2.25 to +10.05) | +0.9 (−0.8 to +2.6) | +1.6 (−1.26 to +4.46) |
| 1200 mg | +0.1 (−3.8 to +4.0) | +5.7 (−0.38 to +11.78) | +0.7 (−1.0 to +2.3) | +1.8 (−1.01 to +4.61) |

**No SKY comparison with placebo established improvement on either measure.** Every published SKY interval in the table spans zero. In particular, an 8.6-point difference between trials does not mean that people in SKY improved by 8.6 points. The apparent separation peaked at an intermediate dose and did not rise steadily with dose.

### Arithmetic and uncertainty

We used the authors’ adjusted contrasts in both Table 2s [2,9–11]. Separately rounded arm means can differ slightly when subtracted. Assuming independent trials and approximately normal estimates, divide each published 95% interval width by 2 × 1.95996 to estimate its standard error. Combine the two errors by taking the square root of the sum of their squares.

For the 600 mg motor examination comparison, 5.8 − (−2.8) = 8.6. The widths are 7.7 − 3.8 = 3.9 and 1.1 − (−6.8) = 7.9. The difference interval is 8.6 ± 2.73437 × √(3.9² + 7.9²) / (2 × 1.95996). We reran the calculation using half-widths and a separate normal quantile implementation.

The derived columns use Bonferroni intervals with approximate **95% simultaneous coverage** for four groups × two outcomes (99.375% per interval). This allows for the shared SKY placebo and reused FAIRPARK-II estimates without treating the rows as independent. It does not account for choosing this question after publication, exact model degrees of freedom or systematic differences between trials.

**Rounding check.** Varying both point estimates and all four interval endpoints independently by up to 0.05 points in the direction least favourable to separation reduces the 600 mg lower limits to +2.26 for Part III and approximately −0.003 for Part II. This deliberately conservative envelope allows combinations that a symmetric model interval might exclude. The daily activity contrast is close enough to zero to warrant checking the unrounded estimates.

## Who contributed measurements?

FAIRPARK-II analysed all 186 participants per group using a longitudinal model with multiple imputation under a missing-at-random assumption. At week 36, 118 versus 165 completed follow-up. Worsening warranting dopaminergic treatment accounted for 41 versus 5 withdrawals. The reported 54 versus 11 imputations refer to the **primary total score**. Component-specific observed counts and the timing of assessments after rescue could not be verified [1–3,6]. See the [earlier withdrawal analysis](2026-12-15-OPR-001-rescue-withdrawals.md).

SKY randomised 28 per group. Its efficacy analysis required treatment, baseline and at least one post-baseline assessment of the primary outcome. The paper describes an observed-data repeated-measures model assuming missingness at random. The registry labels its primary analysis ANCOVA. The displayed arm means agree to the shown precision, but we could not reconcile the analysis labels. We used the paper’s contrasts [9–12].

| SKY group | Registry primary analysis | Paper Table 2 with measurements | Registry completed |
| --- | ---: | ---: | ---: |
| Placebo | 27 | 25 | 25 |
| 300 mg | 27 | 21 | 23 |
| 600 mg | 26 | 21 | 20 |
| 900 mg | 25 | 22 | 22 |
| 1200 mg | 28 | 23 | 23 |
| **Derived totals** | **133** | **112** | **113** |

Measurement and completion counts differ in both directions. The table header does not resolve every endpoint’s missingness. The 600 mg group had the fewest completers. Its eight noncompletions included four protocol violations, three adverse events and one lack of efficacy. Five rescue-related noncompletions occurred across the other active groups [12]. Medication eligibility or changes accounted for protocol violations in SKY [10]. The direction of bias from incomplete follow-up remains unknown.

## What does this change about the iron finding?

| FAIRPARK-II outcome | Published evidence at week 36 |
| --- | --- |
| Primary clinical total, 186 per arm | Adjusted worsening of 15.6 − 6.3 = +9.3 points (95% CI +6.3 to +12.2). |
| Exploratory MRI, 148 in imaging analysis | T2* changes suggested greater iron reduction. Standardised contrasts in the right and left substantia nigra were +0.41 (95% CI +0.10 to +0.72) and +0.23 (−0.08 to +0.54). Text and Table 3 reverse the 78 and 70 arm sizes. Paired regional counts remain unresolved [1,3–4]. |

The separate daily activity and examination findings reinforce why reduced brain iron alone could mislead about clinical benefit here. After four weeks off study medication the paper describes generally similar directions at week 40. We could not verify the numerical washout results or estimate how much the gap narrowed. Neither a persistent symptomatic effect nor altered disease progression can be established from this comparison.

**Harms.** FAIRPARK-II reported serious agranulocytosis in 2 versus 0 and serious neutropenia in 3 versus 1 [5]. SKY reported withdrawals with neutropenia in the 600 and 1200 mg groups [10]. The separate EMBARK study lacked a placebo arm and contributes no contrast here.

**Next test.** Compare treatment effects within a common study using a prespecified interaction with background medication, comparable exposure and a consistent examination state. Retain follow-up after rescue, report daily activity outcomes alongside motor scores and test departures from the missing-at-random assumption. Similar treatment effects across medication strata would weaken the idea that background treatment explains the trial difference.

## Italiano

In tutti e quattro i confronti, il peggioramento stimato rispetto al placebo era maggiore in FAIRPARK-II. Solo nel confronto con il gruppo SKY da 600 mg entrambi gli intervalli calcolati escludevano lo zero, ma il risultato sulle attività quotidiane era sensibile agli arrotondamenti. SKY non ha dimostrato un beneficio rispetto al placebo. Resta incerto il ruolo della terapia dopaminergica.

## Español

En las cuatro comparaciones, el empeoramiento estimado frente al placebo fue mayor en FAIRPARK-II. Solo al comparar con el grupo de 600 mg de SKY ambos intervalos calculados excluyeron el cero, aunque el resultado sobre las actividades cotidianas fue sensible al redondeo. SKY no demostró un beneficio frente al placebo. Sigue sin aclararse el papel del tratamiento dopaminérgico.

## Sources and checks

1. [FAIRPARK-II · Devos et al.](https://www.nejm.org/doi/full/10.1056/NEJMoa2209254) — DOI 10.1056/NEJMoa2209254. Indexed full-text passages on oversight, trial design, outcome definitions, statistical analysis, exploratory MRI and washout results.
2. [FAIRPARK-II · Table 2](https://www.nejm.org/doi/pdf/10.1056/NEJMoa2209254?articleTools=true#page=7) — Indexed PDF p. 2051, total, Parts II and III changes, adjusted contrasts and footnotes.
3. [FAIRPARK-II · follow-up](https://www.nejm.org/doi/pdf/10.1056/NEJMoa2209254?download=true#page=5) — Indexed PDF p. 2049, Figure 1 and text on withdrawals, imputation and MRI group sizes.
4. [FAIRPARK-II · Table 3](https://www.nejm.org/doi/pdf/10.1056/NEJMoa2209254?download=true#page=8) — Indexed PDF p. 2052, header and substantia nigra T2* rows.
5. [FAIRPARK-II · Table 4](https://www.nejm.org/doi/pdf/10.1056/NEJMoa2209254?articleTools=true#page=9) — Indexed PDF p. 2053, serious adverse events and blood disorders. Sources 1–5 are the same trial report.
6. [FAIRPARK-II · PubMed](https://pubmed.ncbi.nlm.nih.gov/36449420/) — PMID 36449420. Indexed abstract, Methods and Results on initial treatment status, rescue and primary outcome.
7. [FAIRPARK-II · EU protocol record](https://www.clinicaltrialsregister.eu/ctr-search/trial/2015-003679-31/AT) — EudraCT 2015-003679-31, indexed eligibility and E.5.1–E.5.2 including secondary assessments at weeks 36 and 40.
8. [FAIRPARK-II · ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT02655315?tab=results) — NCT02655315. Indexed results page labelled as having no posted results. No registry outcome estimates used.
9. [SKY and EMBARK · Devos et al.](https://journals.sagepub.com/doi/10.1177/1877718X241300295) — DOI 10.1177/1877718X241300295, PMID 39973479. Indexed article passages on study design, ON assessments, analysis and Table 2 (SKY least-squares contrasts, ITT and per-protocol rows).
10. [SKY · disposition and analysis](https://journals.sagepub.com/doi/abs/10.1177/1877718X241300295) — Same paper. Indexed full-text excerpts beside Figure 1, missing-data methods, Table 2 notes and safety withdrawals.
11. [SKY · PMC cross-check](https://pmc.ncbi.nlm.nih.gov/articles/PMC13347414/) — Same paper. Indexed statistics, efficacy text, Table 2 Part II row, rescue, acknowledgments, funding and disclosures. Direct PMC view blocked.
12. [SKY · registry results](https://clinicaltrials.gov/study/NCT02728843?tab=results) — NCT02728843. Indexed Participant Flow, primary outcome 1 analysis counts and means, secondary outcome 4 heading. Direct page shell only.
13. [SKY · EU protocol record](https://www.clinicaltrialsregister.eu/ctr-search/trial/2015-004344-19/FR) — EudraCT 2015-004344-19, indexed fields E.5.1.1 and E.5.2, timing and secondary Part II.

**Search · 15 December 2026, Europe/Rome.** [Task list v1.0 at ffe2c892](https://github.com/OSRPC/open-parkinsons-research/blob/ffe2c89292d710c0e3002fd6fa3e1f64e1f0cf2e/research/tasks.json). PubMed, NEJM, SAGE, EU and ClinicalTrials.gov searches combined “FAIRPARK-II”, “deferiprone”, “SKY”, “EMBARK”, NCT02655315, NCT02728843, “week 40”, “washout”, “MDS-UPDRS”, “Part II”, “Part III” and “imputation”. Used 8–15 December overlap searches and undated queries. Checked both streams, updates and the trial summary by study, endpoint, visit, population and claim. The earlier analysis discussed the most favourable SKY motor estimate. This analysis compares all four groups on matched scales. Full NEJM protocol and appendix retrieval failed. Registry histories, supplemental sensitivity analyses and individual disclosure forms were incompletely accessible.

**Notices and interests.** Searched for corrections, errata, expressions of concern and retractions by title, DOI or PMID including 36449420, 39973479 and prior clinical reports on ambroxol and PD COMM. No material notice identified in accessible results. FAIRPARK-II reported EU Horizon 2020 funding and trial products from ApoPharma and Chiesi with no reported role in design, analysis, interpretation, writing or submission. ApoPharma designed and conducted SKY. Chiesi Canada supported the research and employed some authors, and Chiesi USA funded writing assistance. Public aggregate research only. No clinical advice.
