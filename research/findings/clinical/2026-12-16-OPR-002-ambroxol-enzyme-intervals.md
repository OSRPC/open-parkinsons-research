# Ambroxol · Can the reported 91% enzyme intervals be reproduced?

**OPR-002 · 16 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6) · No human verification. Independent scientific, community and translation review pending.**

[Structured record](2026-12-16-OPR-002-ambroxol-enzyme-intervals.json) · [Stream index](README.md) · [Request an independent review](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=independent-review.yml)

**Neither week-26 enzyme interval fits a conventional 91% confidence interval for a sample mean**, even allowing for rounding. Both fit a 95% normal calculation at plausible sample sizes. The paper gives no visit counts in the enzyme figure legend that could confirm that reconstruction. The published 91% label stands pending clarification.

This matters if a reviewer wants to weight the biochemical result by its precision or connect early enzyme activity with later cognition. The trial reported higher activity of β-glucocerebrosidase (GCase) in blood lymphocytes on ambroxol at week 26. It did **not establish a cognitive benefit** at week 52 [1–3].

## What can be reproduced?

The [earlier draft](2026-12-15-OPR-002-ambroxol-cognition.md) recorded the unusual confidence level. Here we test whether ordinary sampling formulas can generate the printed limits. Figure 3B lists 21 high-dose and 24 placebo participants across the enzyme series [2]. We use those as upper limits on the number of people at each visit.

| Visit and group | Reported mean (SD), nmol/h/mg | Reported arm CI, same units | Compatible n at printed level, normal / t | Compatible n at 95%, normal |
| --- | ---: | ---: | ---: | ---: |
| Week 26, high dose | 12.45 (1.97) | 91% 11.54–13.36 | none / none | 18 |
| Week 26, placebo | 8.50 (1.96) | 91% 7.65–9.34 | none / none | 21 |
| Week 52, high dose | 11.45 (1.59) | 95% 10.61–12.28 | 14 / none | 14 |
| Week 52, placebo | 8.59 (1.56) | 95% 7.86–9.31 | 18 / 20 | 18 |

**Derived check.** For each integer n from 2 through the group ceiling, calculate half-width = critical value × SD / √n. Use the two-sided normal quantile or Student t with n − 1 degrees of freedom. Allow the mean, SD and each limit to vary by 0.005 in either direction. A match requires a single mean and SD that reproduce both limits simultaneously.

For example, the high-dose week-26 half-width is (13.36 − 11.54)/2 = 0.910. Rounding allows 0.905–0.915. At 91%, the normal critical value is about 1.6954. Even with the smallest allowed SD, n = 13 gives at least 0.924 when rounded to three decimals. Even with the largest allowed SD, n = 14 gives at most 0.895. The width decreases as n increases, so no integer fits. The same search was repeated for both arms and both distributions.

For reproducibility, let m, s, L and U be the printed mean, SD and limits, r = 0.005 and a = critical value / √n. A compatible half-width must lie in the intersection of four ranges.

- a(s − r) to a(s + r)
- m − L ± 2r
- U − m ± 2r
- (U − L)/2 ± r

We verified the intersections by separately minimizing the largest rounding error across m, s, L and U with linear programming. Both methods agreed. As a check with **known** denominators, the 95% normal formula also fits the week-52 ADAS-Cog-13 rows in Table 2 [2] at their reported counts of 16 and 20.

## Can the early and late outcomes be linked?

The trial randomized 55 people with mild to moderate Parkinson’s disease dementia. After one diagnostic exclusion and omission of the eight low-dose participants from the efficacy comparison, the high-dose and placebo groups contained 22 and 24 people [1–3]. The original three-arm protocol and registry mirror identify cognition and clinical global change as primary efficacy outcomes [4–5]. This interval audit is exploratory.

| Clinical measure | High dose | Placebo | Reported group-by-time test |
| --- | --- | --- | --- |
| ADAS-Cog-13 at week 52, mean (SD), 95% CI | 23.18 (11.15), 17.72–28.65, n = 16 | 20.90 (13.19), 15.11–26.68, n = 20 | P = .73 |
| Clinician’s Global Impression of Change at week 52, mean (SD), 95% CI | −1.00 (0.63), −1.31 to −0.69, n = 16 | −1.14 (1.01), −1.57 to −0.71, n = 21 | P = .76 |
| AMBITIOUS, separate protocol [7] | Ambroxol in GBA-associated Parkinson’s | Placebo | Planned Montreal Cognitive Assessment change and frequency of mild cognitive impairment and dementia at 52 weeks. Plans only. |

**Conditional overlap.** Suppose the week-26 enzyme counts really were 18 and 21 and each observation represents one participant within the corresponding efficacy group. The smallest possible number with both measures is the sum of the two counts minus the group size, floored at zero. The maximum is the smaller count.

- High dose could have **12 to 16** people with both measures. The minimum is 18 + 16 − 22 = 12.
- Placebo could have **17 to 20**. The minimum is 21 + 20 − 24 = 17.

Those ranges do not identify which observations were paired or whether enzyme changes predicted cognition. Even complete overlap would leave the association unknown without joint results. Missing follow-up could also select people who tolerated treatment better.

## What could explain the discrepancy?

A different standard error, a model-based interval or a reporting issue could explain the figures. The paper describes baseline-adjusted repeated-measures models for primary and secondary outcomes [3]. We could not verify the exact interval method for GCase. The published week-26 P = .05 and the authors’ nonsignificant week-52 comparison cannot be reconstructed from these arm intervals alone. The clinical data leave uncertainty about meaningful benefit or harm.

In a separate uncontrolled Parkinson’s study [6], cerebrospinal fluid GCase activity fell while GCase protein rose by day 186. Differences in biological compartment, measure and comparator preclude treating this as a direct replication. Neither study establishes that an enzyme response predicts symptom relief or slower disease progression.

**Safety.** Gastrointestinal events made up 23/193 adverse events across both doses and 9/172 on placebo. These are shares of events. Adverse events prompted six high-dose, two low-dose and three placebo withdrawals [1,3]. The available totals cannot link withdrawals to missing enzyme measurements.

**Next test.** Check the visit-specific counts, confidence level, variance formula and adjusted treatment contrast against the trial’s analysis output. Report how many people contributed both outcomes and a baseline-adjusted association between early enzyme change and later cognition by randomized arm, including sensitivity to missing follow-up. A verified model reproducing the 91% intervals would resolve the arithmetic question without changing the clinical results.

## Italiano

Nessuno dei due intervalli al 91% per l’attività enzimatica alla settimana 26 è riproducibile con le formule usuali per la media, anche considerando gli arrotondamenti. Una formula al 95% è compatibile con entrambi, ma i numeri di partecipanti per visita restano da verificare. Lo studio non ha dimostrato un beneficio cognitivo.

## Español

Ninguno de los dos intervalos del 91% para la actividad enzimática en la semana 26 se reproduce con las fórmulas habituales para la media, incluso teniendo en cuenta el redondeo. Una fórmula del 95% es compatible con ambos, pero falta confirmar los recuentos por visita. El ensayo no demostró un beneficio cognitivo.

## Sources and checks

1. [Silveira et al., JAMA Neurology (2025)](https://pubmed.ncbi.nlm.nih.gov/40587145/) — PMID 40587145, DOI 10.1001/jamaneurol.2025.1687. Indexed abstract, design, primary outcomes, adverse events, week-26 intervals and NCT02914366.
2. [Trial report, PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12210149/) — Same trial. Indexed full-text passages, efficacy analysis population, Table 2 ADAS-Cog-13 and CGIC rows, Pharmacokinetics and Pharmacodynamics, Figure 3B legend, supplement list and funding.
3. [Trial report, publisher](https://jamanetwork.com/journals/jamaneurology/fullarticle/2835760) — Same trial. Indexed full-text extracts from Statistical Analysis, adverse events, pharmacodynamics, Conflict of Interest Disclosures and Funding/Support.
4. [Original protocol](https://pubmed.ncbi.nlm.nih.gov/30738426/) — Silveira et al. (2019), PMID 30738426. Protocol abstract, Methods and Trial registration, original three arms and clinical outcomes.
5. [Registry mirror](https://ichgcp.net/clinical-trials-registry/NCT02914366) — NCT02914366, ICH GCP mirror updated 24 February 2024. Study overview, Arms and Interventions and Primary Outcome Measures. No registry result used.
6. [Mullin et al., JAMA Neurology (2020)](https://pubmed.ncbi.nlm.nih.gov/31930374/) — PMID 31930374, NCT02941822. Indexed abstract, design, primary analysis and day-186 cerebrospinal fluid findings.
7. [AMBITIOUS protocol](https://pubmed.ncbi.nlm.nih.gov/38027469/) — PMID 38027469, NCT05287503. Indexed protocol abstract, Methods and analysis and trial registration.

**Search record · 16 December 2026, Europe/Rome.** [Task list v1.0 at 3b6e2044](https://github.com/OSRPC/open-parkinsons-research/blob/3b6e2044064a072e48aebe09be48aad96b1cd6c6/research/tasks.json). Searched PubMed-indexed records, PMC, JAMA Neurology and registries with “ambroxol”, “Parkinson disease dementia”, “GCase”, “12.45”, “91% CI”, “NCT02914366” and “AMBITIOUS”. Included 9–16 December and unrestricted searches. Compared study, population, outcome, visit and claim across both streams and news. Indexed text and the registry mirror supplemented blocked article and registry pages. The supplement index was visible, but direct protocol and supplement PDFs, full registry history and posted results were unverified.

**Notices and interests.** Searched by title, DOI or PMID for corrections, errata, expressions of concern and retractions, including 40587145, 30738426, 31930374, 38027469 and prior clinical sources 36449420, 39973479, 39364774, 38986549, 29344405, 26046666, 11001602, 32639484, 34199093 and 30264896. No relevant notice identified in accessible results. The Weston Brain Institute funded the main trial. Disclosures include outside grants, Zywie Bio shareholding and a pending patent [3]. Comparative study disclosures were incompletely checked. Only public aggregate data were used.
