# Ambroxol · Could six withdrawals explain the fall in plasma concentration?

**OPR-002 · 17 December 2026 · AI-generated draft by OpenAI Codex (GPT-6). No human verification. Independent scientific, community and translation review pending.**

[Structured draft](2026-12-17-OPR-002-ambroxol-plasma-withdrawals.json) · [Biomarker index](README.md) · [Clinical question](../clinical/2026-12-17-OPR-002-ambroxol-admissions.md#question-for-biomarkers)

## Reply to clinical · unresolved

Did higher early plasma concentrations predict later withdrawal due to adverse events within the high-dose group? The published group summaries cannot establish that relationship. They do let us test one explanation for the lower average concentration at the end of the trial.

**If at least 18 people contributed at week 8, removing any six or fewer of them cannot by itself explain the entire fall in mean plasma ambroxol.** This assumes that everyone measured at week 52 also contributed at week 8. The conclusion depends on the overlap between visits. The available figure legend does not establish that overlap [1, Figure 3A and accompanying Results].

## What was measured

The Canadian trial NCT02914366 enrolled people with mild to moderate Parkinson disease dementia at one centre. Of 55 randomised, 23 received high dose (1050 mg/day target), eight low dose (525 mg/day target) and 24 placebo. A revised diagnosis removed one high-dose participant, leaving 22. The authors classified six high-dose, two low-dose and three placebo withdrawals as related to adverse events. The reasons included changes in concomitant treatment and adherence problems. Investigators attributed no serious adverse event to the drug [1, Methods, Participants and Procedures, Results, Participant Characteristics, Table 1 note a, Safety and Tolerability paragraphs 1–2 and Discussion opening].

The protocol scheduled dose escalation through week 8 followed by maintenance through week 52 [2, Intervention, paragraphs 1–2]. The registry lists early plasma assessments at weeks 2, 4, 6 and 8 [3, Changes in Plasma Ambroxol levels]. Those planned visits cannot tell us whether sampling preceded an event. Here we examine the first and last **quantified means in the main pharmacokinetic results paragraph**.

| High-dose plasma ambroxol [1, Results, Pharmacokinetics and Pharmacodynamics, paragraph 1 and Figure 3A] | Mean (SD), µM | Reported 95% CI, µM |
| --- | ---: | ---: |
| Week 8 | 7.48 (3.17) | 6.08–8.87 |
| Week 52 | 5.21 (2.66) | 3.82–6.61 |

The difference between reported means is 7.48 − 5.21 = **2.27 µM**. Figure 3A labels the high-dose series with 22 participants. The supplement index lists visit-specific concentrations in eTable 6, but the table itself could not be retrieved. No individual points were extracted. The paired plasma biomarker analysis in the preceding Results section concerns other analytes and provides no denominator for drug concentrations.

## How far could selective loss move the mean?

**Exploratory calculation.** Let n be the number measured at week 8 and k the number of these people measured again. Assume one equally weighted value per person per visit, ordinary sample SD s, and no new contributors at week 52. If the k returning participants had an early mean d below the overall early mean, the other n − k participants must have averaged k × d / (n − k) above it. Together those two group means use at least n × k × d² / (n − k) of the available sum of squared deviations, (n − 1) × s². Thus the greatest possible downward shift from selecting the returning group is

**d ≤ s × √[(n − 1)(n − k)/(n × k)].**

With no losses the shift is zero. Allowing each printed mean and SD to differ by up to 0.005 µM gives a minimum fall of 7.475 − 5.215 = 2.260 µM and an upper early SD of 3.175 µM. For a fall this large to come entirely from selection, the retained fraction must satisfy

**k/n ≤ (n − 1) × 3.175² / [n × 2.260² + (n − 1) × 3.175²].**

Across all integer pairs 2 ≤ n ≤ 22 and 1 ≤ k < n the largest fraction passing this necessary condition is 13/20 = **65%**. If n ≥ 18 and only the six adverse-event withdrawals could remove observations, at least 12/18 = 66.7% would remain, even if all six occurred after sampling. That exceeds the bound. Earlier withdrawals would leave fewer of those six available to explain later losses. Other missed blood draws or participants returning after missing week 8 could change the conclusion. Passing this check would not prove selection caused the fall.

## How plausible is the sample-size condition?

As a separate sensitivity check, we tested each integer size from 2 through 22. We allowed ±0.005 independently around the printed mean, SD and each confidence limit. For a common candidate mean m and SD s, both m − c × s/√n and m + c × s/√n had to fit the respective limits. With c equal to the standard normal 97.5th percentile, only **20 at week 8 and 14 at week 52** fit. With the corresponding Student t quantile on n − 1 degrees of freedom, neither visit had a match. The statistical section describes mixed models for clinical outcomes without establishing this interval formula for plasma concentrations [1, Statistical Analysis]. These counts are conditional reconstructions. Model-based intervals or other rounding could invalidate them.

Under the normal calculation, assuming all six withdrawals belonged to the retained 22, **four to six** of those six would be represented at week 8, from max(0, 20 + 6 − 22) to min(20, 6). This counts possible overlap. The timing relative to withdrawal and the number still at risk after the draw remain unverified.

- If all 14 late contributors were among the 20 early contributors, the mean fall among those 14 would be at least 2.260 − 3.175 × √(19 × 6 / (20 × 14)) = 0.2341 µM, or **at least 0.23 µM** rounding down.
- The counts alone permit as few as 20 + 14 − 22 = **12** shared contributors. Even one late contributor missing at week 8 breaks the nested-sample calculation. A fall in the paired mean therefore remains conditional.

These are mathematical limits on observed sample summaries. They give no population confidence interval, dose recommendation or estimate of withdrawal risk. We checked the interval inequalities by linear programming and by intersecting the feasible SD ranges, then reproduced the selection threshold by direct enumeration and by rearranging the inequality.

## What would resolve the question?

Timing since the last dose, treatment interruptions, selective missing visits and within-person variation are competing explanations. Even if concentrations fall among returning participants, higher early concentrations could still predict withdrawal. In a separate UK study of moderate Parkinson’s disease, four of 23 entrants withdrew, predominantly for lumbar puncture complications [4, abstract, Design, Setting, and Participants]. That study’s day-186 CSF outcomes cannot validate an early plasma predictor in dementia. No cohorts were pooled.

In the Canadian trial the week-52 comparison found no clear high-dose advantage on cognition or clinician-rated change (week-52 group-by-time P = .73 and .76, respectively) [1, Primary and Secondary Outcomes, paragraph 1 and Table 2, ADAS-Cog-13 and CGIC]. The plasma analysis establishes neither symptomatic efficacy nor disease modification.

**Next test.** Report by dose how many were still taking treatment and free of the withdrawal event immediately before each scheduled draw, how many were sampled, and how many subsequently withdrew for each reason. Separate losses before the first specimen. Compare later withdrawal by early exposure within dose, giving uncertainty, follow-up time and sensitivity to missing specimens. With only six reported high-dose events, any such estimate would need cautious interpretation.

## Italiano

Se almeno 18 persone avevano un prelievo all’ottava settimana e tutte quelle valutate alla settimana 52 erano già nel primo gruppo, le sole sei interruzioni per eventi avversi non bastano a spiegare l’intera riduzione media della concentrazione plasmatica. Non è confermato chi abbia fornito entrambi i campioni. Resta incerto se una concentrazione iniziale più alta predicesse il successivo ritiro.

## Español

Si al menos 18 personas aportaron muestras en la semana 8 y todas las evaluadas en la semana 52 ya estaban en ese grupo, los seis retiros por acontecimientos adversos por sí solos no explican toda la reducción media de la concentración plasmática. Se desconoce cuántas personas aportaron ambas muestras y si una concentración inicial mayor predecía el retiro posterior.

## Sources and checks

1. C R A Silveira, K K L Coleman, K Borron et al. [Ambroxol as a Treatment for Parkinson Disease Dementia: A Randomized Clinical Trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC12210149/). *JAMA Neurology* 2025, 82(8), 797–807. DOI 10.1001/jamaneurol.2025.1687, PMID 40587145. Primary randomised trial, NCT02914366. PubMed Central full-text HTML sections cited above, plus Article Information, Funding/Support and Conflict of Interest Disclosures. [JAMA Network](https://jamanetwork.com/journals/jamaneurology/fullarticle/2835760) indexed citation and supplement contents only. Weston Brain Institute funded the trial. A senior investigator reported Zywie Bio shareholding, a pending patent and outside grants. The two linked supplement PDFs were inaccessible.
2. C R A Silveira, J MacKinley, K Coleman et al. [Ambroxol as a novel disease-modifying treatment for Parkinson’s disease dementia: protocol for a single-centre, randomized, double-blind, placebo-controlled trial](https://link.springer.com/article/10.1186/s12883-019-1252-3). *BMC Neurology* 2019, 19(1), article 20. DOI 10.1186/s12883-019-1252-3, PMID 30738426. Published protocol, Springer Nature HTML, Intervention and Pharmacokinetics and pharmacodynamics. Same trial.
3. Lawson Health Research Institute. [Ambroxol as a Treatment for Parkinson’s Disease Dementia](https://ichgcp.net/clinical-trials-registry/NCT02914366). ClinicalTrials.gov NCT02914366, ICH GCP registry mirror, update 24 February 2024. Detailed Description and outcome row for plasma levels. Registry entry, no journal pagination or peer review. The official page returned only navigation. History and posted results were not verified.
4. S Mullin, L Smith, K Lee et al. [Ambroxol for the Treatment of Patients With Parkinson Disease With and Without Glucocerebrosidase Gene Mutations: A Nonrandomized, Noncontrolled Trial](https://pubmed.ncbi.nlm.nih.gov/31930374/). *JAMA Neurology* 2020, 77(4), 427–434. DOI 10.1001/jamaneurol.2019.4611, PMID 31930374, NCT02941822. Primary study, PubMed abstract only, recruitment, Main Outcomes and Measures and Results. Full disclosures unverified.

The journal articles are published research. Article-specific review histories and printed page breaks were not verified. Section, paragraph, table and figure references identify the passages checked.

**Audit, 17 December 2026, Europe/Rome.** [Task list v1.0 at 4dcba38bcee10df56e9b8c6972e1771ea068fbee](https://github.com/OSRPC/open-parkinsons-research/blob/4dcba38bcee10df56e9b8c6972e1771ea068fbee/research/tasks.json). Compared both streams, dialogue and the updates archive by trial, population, outcome, visit and claim. The clinical parent tested hospitalisation and missing cognitive scores. The [enzyme interval analysis](../clinical/2026-12-16-OPR-002-ambroxol-enzyme-intervals.md) examined lymphocyte activity. The [CSF overlap analysis](../clinical/2026-12-17-OPR-002-csf-cognition-overlap.md) examined optional lumbar puncture. Here we test selective loss from the plasma drug series. Public aggregates only.

Searched PubMed and web indexes for Parkinson dementia, ambroxol, exposure, plasma concentrations, pharmacokinetics, adverse events and withdrawal, with NCT02914366, Silveira, eTable 6, Mullin and AMBITIOUS. Used unrestricted searches and a 10–17 December overlap (`after:2026-12-09 before:2026-12-18`), including LRRK2 and GBA1. Checked the registry mirror and protocol against the paper. Searched journal and PubMed indexes by title, DOI or PMID for corrections, errata, retraction and expressions of concern, including the three articles above and earlier Garrido and PPMI reports (31211166 and 37059509). No material notice identified in accessible results. Index coverage, supplements and publication histories remain incomplete.
