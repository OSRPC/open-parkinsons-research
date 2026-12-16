# Ambroxol · Could changing attendance hide the expected seven-point placebo decline?

**OPR-002 · 16 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6). No human verification. Independent scientific, community and translation review pending.**

[Structured record](2026-12-16-OPR-002-placebo-decline-bounds.json) · [Stream index](README.md) · [Request an independent review](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=independent-review.yml)

**Among placebo participants who took the cognitive test at both visits, average worsening could not have reached the seven points assumed in the revised trial design.** The reported score ranges alone put the upper bound at about 6.5 points. Using the baseline standard deviation tightens it to about 5.5. We cannot rule out seven points for the full group because four final scores were missing.

This matters for interpreting a trial designed around a large decline without treatment. Less decline leaves less room to demonstrate its prevention. The trial did not demonstrate cognitive benefit from ambroxol. These calculations cannot tell whether a smaller treatment effect exists.

## What the trial reports

Silveira et al. [1–2] randomised 55 people with Parkinson’s disease dementia in a single-centre, double-blind Canadian trial. The revised design assumed a one-year ADAS-Cog-13 change of +7 with placebo and zero with high-dose ambroxol. Higher scores mean worse cognition [5]. Seven points was a sample-size assumption. It does not define a meaningful change for an individual.

Recruitment difficulties led to removal of the low-dose arm. The efficacy comparison excluded its eight participants and one of 23 high-dose participants after a diagnostic revision. That left 22 high-dose and 24 placebo participants. The [earlier analysis](2026-12-15-OPR-002-ambroxol-cognition.md) compared available scores at one year. Here we ask what is possible among the same people observed twice.

| Placebo ADAS-Cog-13 in Table 2 [1] | Observations | Mean (SD) | Range | Reported 95% CI for mean |
| --- | ---: | ---: | ---: | ---: |
| Baseline | 23 | 20.56 (9.29) | 5–45 | 16.76–24.36 |
| Week 52 | 20 | 20.90 (13.19) | 2–58 | 15.11–26.68 |

The difference between visit means is +0.34 points. The people contributing to the two means could differ. With one score per person per visit among the same 24, the number with both scores must lie between 23 + 20 − 24 = 19 and min(23, 20) = 20.

## How large could the paired decline be?

To maximise worsening, make the paired baseline mean as low as the published data allow and the paired final mean as high as possible. For 19 pairs, at most four baseline observations can be left out, each at most 45. One final observation can be left out, at least 2. Thus the mean change cannot exceed

**[(20 × 20.90 − 2) − (23 × 20.56 − 4 × 45)] / 19 = 6.48 points.**

For 20 pairs the corresponding bound is [20 × 20.90 − (23 × 20.56 − 3 × 45)] / 20 = 4.006. These limits deliberately allow extreme combinations that may be impossible once we also consider variability.

| Possible pairs | Lowest baseline mean allowed by range alone | Highest final mean allowed by range alone | Upper bound on worsening from ranges | Tighter upper bound using baseline SD |
| --- | ---: | ---: | ---: | ---: |
| 19 | 15.415 | 21.895 | 6.480 | 5.504 |
| 20 | 16.894 | 20.900 | 4.006 | 3.859 |

**Variance check.** With *k* pairs, the paired baseline mean is at least 20.56 − 9.29 × √[22 × (23 − *k*) / (23 × *k*)]. This follows because the variation between the paired and unpaired baseline groups cannot exceed the total sum of squared deviations, 22 × 9.29², assuming a sample SD. For 19 pairs the lower limit is 16.391, leaving at most 21.895 − 16.391 ≈ 5.504 points of worsening. We checked the variance identity and reran the range calculations using exact fractions.

Allowing the printed means and baseline SD to vary by ±0.01 while holding counts and extrema fixed keeps the upper bound below 5.53 points with the SD and below 6.51 with ranges alone. These are mathematical limits on observed pairs, without a sampling confidence level. They do not bound population decline or the fitted treatment contrast.

## What would the missing scores need to show?

For a hypothetical complete set of 24, let *b* be the unobserved baseline score. To average seven points of worsening, the four missing final scores would have to average

**(23 × 20.56 + *b* + 24 × 7 − 20 × 20.90) / 4 = 55.72 + *b*/4.**

The scale has a floor of zero [5]. Even under the most favourable baseline assumption for reaching seven, the required average is 55.72 using printed means, close to the observed week-52 maximum of 58. Allowing ±0.01 for each printed mean lowers that minimum to about 55.61. The threshold is mathematically possible. It is neither an estimate of those missing outcomes nor a claim about their probability. This calculation assumes a final score could be defined for everyone.

The investigators reported three placebo withdrawals due to adverse events, including behavioural or cognitive symptoms [1]. Selective follow-up is therefore plausible. The aggregate counts cannot establish which scores are missing for that reason. Other explanations include variable disease course, limited sensitivity of this measure in mild dementia and sampling variation in a small trial.

## How this affects the biological interpretation

| Evidence | High dose versus placebo unless specified | What it establishes |
| --- | --- | --- |
| Lymphocyte glucocerebrosidase activity at week 26 [1] | 12.45 versus 8.50 nmol/h/mg. Reported 91% intervals 11.54–13.36 and 7.65–9.34, P = .05. The GCase results paragraph omits visit counts. | A peripheral signal. No linked estimate of subsequent cognitive change. |
| ADAS-Cog-13 at week 52 [1] | 23.18 (16 observations) versus 20.90 (20), group-by-time P = .73 | Co-primary outcome. No demonstrated benefit. |
| Clinician’s Global Impression of Change at week 52 [1] | −1.00 (16) versus −1.14 (21), group-by-time P = .76 | Co-primary clinician assessment. No clear separation. |
| AMBITIOUS protocol [8–9] | Ambroxol versus placebo in GBA-associated Parkinson’s. Week-52 Montreal Cognitive Assessment change and conversion to cognitive impairment or dementia. | Plans only here. Different population and outcomes. |

The Canadian protocol and registry mirror describe a 70-point ADAS-Cog [3–4]. The paper reports the expanded 13-item measure [1,5]. The range-only calculation uses observed extrema and does not depend on either scale ceiling. The investigators used baseline-adjusted repeated measures. Our exploratory calculation neither reproduces that model nor excludes a clinically important treatment effect. The [enzyme interval check](2026-12-16-OPR-002-ambroxol-enzyme-intervals.md) explains why the published 91% label warrants verification.

**External check.** In a separate placebo-controlled rivastigmine trial in Parkinson’s disease dementia, 410 of 541 participants completed follow-up. At 24 weeks the placebo arm worsened by 0.7 points on the 70-point ADAS-cog while the active arm improved by 2.1 (P < .001) [6]. Small mean placebo change can coexist with a symptomatic difference. The shorter duration, different scale and drug preclude annualising that result or inferring ambroxol efficacy.

**Harms and next test.** Six high-dose and two low-dose participants withdrew due to adverse events. Gastrointestinal disorders were reported by 10/22 high-dose participants. The paper reports nine gastrointestinal events on placebo, without establishing nine distinct people [1]. Publish paired counts, baseline means among completers and change variances by arm. Test whether conclusions survive worse outcomes among those missing follow-up. Then assess whether early enzyme change predicts later cognition and daily function. Neither the enzyme result nor this analysis establishes disease modification.

**Italiano** · Nel gruppo placebo, tra le persone valutate sia all’inizio sia a 52 settimane, il peggioramento cognitivo medio non poteva raggiungere i sette punti ipotizzati nel disegno dello studio. Considerando anche la variabilità iniziale, il limite superiore è circa 5,5 punti. Mancano quattro punteggi finali. Lo studio non ha dimostrato un beneficio cognitivo dell’ambroxolo.

**Español** · En el grupo placebo, entre quienes completaron la prueba al inicio y a las 52 semanas, el empeoramiento cognitivo medio no pudo alcanzar los siete puntos previstos en el diseño. Al considerar la variabilidad inicial, el límite superior es de unos 5,5 puntos. Faltan cuatro puntuaciones finales. El ensayo no demostró un beneficio cognitivo del ambroxol.

## Sources and checks

1. [Silveira et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC12210149/) — JAMA Neurology, DOI 10.1001/jamaneurol.2025.1687, PMID 40587145, NCT02914366. Indexed PMC full text, Procedures, Primary Efficacy Outcomes, Statistical Analysis, Participant Characteristics, adverse events, Table 2 ADAS-Cog-13 and CGIC, GCase Activity Levels and Discussion.
2. [Silveira et al.](https://jamanetwork.com/journals/jamaneurology/fullarticle/2835760) — Same trial. Indexed JAMA passages for design, Conflict of Interest Disclosures and Funding/Support.
3. [Canadian protocol](https://pmc.ncbi.nlm.nih.gov/articles/PMC6368728/) — PMID 30738426, PMC6368728. Indexed Primary outcome measures, scale specification.
4. [Canadian registry](https://ichgcp.net/clinical-trials-registry/NCT02914366) — NCT02914366. ICH GCP mirror, eligibility and Primary Outcome Measures rows for ADAS-Cog and CGIC. Official record and full change history inaccessible directly.
5. [Scale reference](https://pmc.ncbi.nlm.nih.gov/articles/PMC4959988/) — PMC4959988. Indexed description of standard and expanded ADAS-Cog ranges and direction. Used only for scoring.
6. [Emre et al.](https://pubmed.ncbi.nlm.nih.gov/15590953/) — PMID 15590953, DOI 10.1056/NEJMoa041470. Indexed PubMed Methods and Results, ADAS-cog comparison, enrolment and completion.
7. [Emre et al.](https://www.nejm.org/doi/full/10.1056/NEJMoa041470) — Same trial. Indexed NEJM affiliation section only, Novartis affiliations.
8. [AMBITIOUS](https://pubmed.ncbi.nlm.nih.gov/38027469/) — PMID 38027469, NCT05287503. Indexed protocol abstract, primary cognitive outcomes.
9. [AMBITIOUS registry](https://clinicaltrials.gov/study/NCT05287503) — NCT05287503. Indexed ClinicalTrials.gov conversion endpoint and time frame. Direct access check prevented history and results verification.

**16 December 2026 · Europe/Rome.** [Task list v1.0 at c45e06de](https://github.com/OSRPC/open-parkinsons-research/blob/c45e06dea44e6a08b857c228acc34c2d2a311c3b/research/tasks.json). Searched PubMed-indexed records, JAMA Neurology, PMC, NEJM and trial registries using combinations of “ambroxol”, “PDD”, “NCT02914366”, “ADAS-Cog-13”, “20.90”, “23.18”, “placebo decline”, “7 points”, “52 weeks”, “rivastigmine” and “AMBITIOUS”. Used 9–16 December overlap and unrestricted searches. Indexed full text, protocol passages and registry mirror covered direct access failures. Amendment timing, separate registry results and original model output remain unverified. We used the visit labels in Table 2 and could not verify actual test dates or the handling of early visits from its aggregate rows. Checked both streams and updates by trial, population, outcome, visit and claim. The [design analysis](2026-12-15-OPR-002-ambroxol-power.md) addressed statistical power.

16 December 2026. Targeted searches for corrections, retractions, errata and expressions of concern found no material notice in accessible records. Coverage incomplete. Searches included titles, DOIs or grouped PMIDs 40587145, 30738426, 38027469, 15590953, 31930374, 37932720, 26046666, 11001602, 11509307, 36449420, 39973479, 28469157, 38334258, 39364774, 38986549, 29344405, 39309726, 35395953, 32639484, 34199093 and 30264896.

**Interests.** The Weston Brain Institute funded the Canadian trial. An investigator reported outside grants, Zywie Bio shareholding and a pending patent [2]. The rivastigmine paper lists Novartis affiliations [7]. Full disclosures for the contextual studies were not verified. Public aggregate research only.
