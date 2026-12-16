# Ambroxol · Do the week-52 global ratings favour one group at every threshold?

**OPR-002 · 16 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6) · No human verification. Independent scientific, community and translation review pending.**

[Structured draft](2026-12-16-OPR-002-ambroxol-global-ratings.json) · [Clinical index](README.md) · [Earlier analysis of the means](2026-12-15-OPR-002-ambroxol-cognition.md)

**No single group comes out ahead across all ways of splitting the observed clinician ratings.** In the ambroxol trial in Parkinson’s disease dementia, a smaller fraction of the high-dose group scored −2 or below than in the placebo group. Move the cut point to −1 and the comparison reverses. This holds for every distribution compatible with the published week-52 summaries under the assumptions below [1, Table 2, CGIC]. The result can change when missing scores are included.

This is an exploratory check on what the averages can tell us. It makes no claim about which signed score indicates improvement. Reversing the direction of the scale would preserve the crossing.

## What the trial measured

The Canadian protocol specified the seven-category Clinician’s Global Impression of Change (CGIC), covering cognition, behaviour and daily function. A blinded clinician compared each assessment with baseline [2, p. 5, Primary outcome measures; 3, CGIC row; 1, Primary Efficacy Outcomes]. The paper describes a repeated-measures model and a primary high-dose versus placebo contrast at week 52 [1, Statistical Analysis]. The threshold comparisons below are our own.

Of 55 randomized participants, the efficacy comparison omitted eight low-dose participants and one high-dose participant after a different diagnosis. That left 22 high-dose and 24 placebo participants [1, Participant Characteristics and Primary and Secondary Outcomes, opening paragraphs]. The CGIC figure legend gives 18 and 22, matching the week-26 counts. We use the explicitly dated week-52 row [1, Figure 2C legend and Table 2].

| Reported endpoint | High-dose ambroxol | Placebo | Source and inference |
| --- | --- | --- | --- |
| Week 26 blood lymphocyte glucocerebrosidase activity, nmol/h/mg | 12.45 (11.54–13.36) | 8.50 (7.65–9.34) | Reported 91% CIs, P = .05. Visit counts unclear [1, GCase Activity Levels, Figure 3B]. See [interval audit](2026-12-16-OPR-002-ambroxol-enzyme-intervals.md). |
| Week 52 ADAS-Cog-13 cognitive score | 23.18 (17.72–28.65), n = 16 | 20.90 (15.11–26.68), n = 20 | Arm 95% CIs, group by time P = .73 [1, Table 2]. |
| Week 52 CGIC | −1.00 (−1.31 to −0.69), n = 16 | −1.14 (−1.57 to −0.71), n = 21 | Arm 95% CIs, group by time P = .76 [1, Table 2]. |
| AMBITIOUS, separate protocol only | Ambroxol in GBA-associated Parkinson’s | Placebo | Planned week-52 Montreal Cognitive Assessment and cognitive impairment or dementia outcomes [5, abstract, Methods and analysis]. Different population and endpoints. |

The blood enzyme signal cannot establish symptomatic improvement or slower disease progression. Neither clinical comparison demonstrated benefit. The arm intervals do not exclude a meaningful treatment difference by themselves.

## Which distributions fit the paper?

**Reported inputs** [1 and 6, Table 2, week-52 CGIC]. The high-dose SD was 0.63 with range −2 to 0. The placebo SD was 1.01 with range −3 to 0.

**Derived counts.** Assume one integer rating per observation, the printed minimum and maximum both attained, ordinary sample SD and rounding to the nearest hundredth. For each group, enumerate nonnegative counts across the observed range summing to n. Let S be the sum of ratings and Q the sum of squared ratings. Keep counts only if S/n and √[(Q − S²/n)/(n − 1)] reproduce the printed mean and SD. The only possible (S, Q) pairs are (−16, 22) and (−24, 48), respectively.

| Compatible counts | −3 | −2 | −1 | 0 |
| --- | ---: | ---: | ---: | ---: |
| High dose | 0 | 3 | 10 | 3 |
| Placebo A | 1 | 9 | 3 | 8 |
| Placebo B | 2 | 6 | 6 | 7 |
| Placebo C | 3 | 3 | 9 | 6 |
| Placebo D | 4 | 0 | 12 | 5 |

The placebo rows are alternative solutions for the same 21 ratings. We cannot identify which occurred. Summing from the left gives the following fractions.

| Score | High dose | Placebo, possible range |
| --- | ---: | ---: |
| At or below −3 | 0/16 | 1/21 to 4/21 |
| At or below −2 | 3/16 | 4/21 to 10/21 |
| At or below −1 | 13/16 | 13/21 to 16/21 |

The closest comparisons still cross. At −2, 3 × 21 = 63 falls just below 4 × 16 = 64. At −1, 13 × 21 = 273 exceeds 16 × 16 = 256. Thus the mean difference of +0.14 points does not describe a uniform advantage across cut points. These are arithmetic bounds on the observed sample, not confidence intervals or evidence of population differences. Fractional scores, adjusted means or a different SD convention could invalidate the reconstruction.

## Could missing ratings change that conclusion?

Yes. There are 22 − 16 = 6 and 24 − 21 = 3 unobserved ratings [1, efficacy populations and Table 2]. Start with placebo B. For each scenario below, compare cumulative counts at −3, −2 and −1, in that order. The scenarios use only scores observed somewhere in the trial. They test what is possible without estimating what happened.

- Assign all missing high-dose ratings −3 and missing placebo ratings 0. The cumulative counts are (6, 9, 19) of 22 versus (2, 8, 14) of 24. The high-dose fraction is higher at every cut.
- Swap those assignments. The counts become (0, 3, 13) of 22 versus (5, 11, 17) of 24. The placebo fraction is higher at every cut.

Adverse events led to six high-dose and three placebo withdrawals. Gastrointestinal disorders affected 10/22 high-dose participants [1, Safety and Tolerability, first paragraph and gastrointestinal breakdown]. The matching totals do not identify which ratings were missing. Tolerability and changes in health could both influence attendance.

**Clinical comparison.** Emre et al. reported categories explicitly in a different Parkinson’s dementia trial. At 24 weeks, moderate or marked improvement was more frequent with rivastigmine than placebo, and moderate or marked worsening less frequent [4, pp. 2509 and 2517, Results and Discussion; p. 2515, Figure 2B]. Its 1–7 coding [4, p. 2511] cannot settle the signed labels for ambroxol. The drug and timing also differ.

**Next test.** Check the scoring key and published arm counts for each category, including missing and early assessments. Compare cumulative proportions with uncertainty at every threshold and assess attrition by reason. A single cut chosen after seeing these data could mislead. The aggregates do not link enzyme response to any rating.

## Italiano

A 52 settimane, il confronto tra ambroxolo ad alta dose e placebo cambia verso quando la soglia del giudizio clinico passa da −2 a −1. Questo vale per tutte le distribuzioni compatibili con i dati osservati, assumendo punteggi interi. Mancano sei valutazioni nel gruppo ad alta dose e tre nel gruppo placebo. Lo studio non ha dimostrato un beneficio cognitivo.

## Español

A las 52 semanas, la comparación entre ambroxol en dosis altas y placebo cambia de sentido al pasar del umbral de −2 al de −1 en la valoración clínica. Esto ocurre en todas las distribuciones compatibles con los datos observados si las puntuaciones son enteras. Faltan seis valoraciones en el grupo de dosis altas y tres en el de placebo. El ensayo no demostró un beneficio cognitivo.

## Sources and access

1. [PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC12210149/) — Silveira CRA et al. Ambroxol as a Treatment for Parkinson Disease Dementia: A Randomized Clinical Trial. JAMA Neurology 2025, 82(8), 797–807. DOI 10.1001/jamaneurol.2025.1687, PMID 40587145, NCT02914366. Randomised trial in a peer-reviewed journal. Indexed PMC full text, unpaginated. Primary Efficacy Outcomes, Statistical Analysis, Participant Characteristics, Safety and Tolerability, Primary and Secondary Outcomes, Figure 2C legend, Table 2 CGIC and ADAS-Cog-13, Figure 3B legend, GCase Activity Levels and Discussion.

2. [PubMed Central PDF](https://pmc.ncbi.nlm.nih.gov/articles/PMC6368728/pdf/#page=1) — Silveira CRA et al. Ambroxol as a novel disease-modifying treatment for Parkinson’s disease dementia: protocol for a single-centre, randomized, double-blind, placebo-controlled trial. BMC Neurology 2019, 19(1), article 20. DOI 10.1186/s12883-019-1252-3, PMID 30738426. Published protocol. Indexed PDF p. 5, Assessment procedures and Primary outcome measures, ADCS-CGIC paragraphs. Competing interests checked by section.

3. [ICH GCP](https://ichgcp.net/clinical-trials-registry/NCT02914366) — Lawson Health Research Institute. Ambroxol as a Treatment for Parkinson’s Disease Dementia. ClinicalTrials.gov NCT02914366, update posted 28 February 2024. ICH GCP registry mirror, Detailed Description and Primary Outcome Measures, CGIC row. Registry record, no journal pagination or peer review.

4. [NEJM PDF](https://www.nejm.org/doi/pdf/10.1056/nejmoa041470#page=1) — Emre M et al. Rivastigmine for Dementia Associated with Parkinson’s Disease. The New England Journal of Medicine 2004, 351(24), 2509–2518. DOI 10.1056/NEJMoa041470, PMID 15590953. Randomised trial. Indexed PDF p. 2509 Abstract, p. 2511 efficacy assessments, p. 2512 funding, p. 2515 Figure 2B and p. 2517 Discussion and disclosures.

5. [PubMed](https://pubmed.ncbi.nlm.nih.gov/38027469/) — Colucci F et al. Ambroxol as a disease-modifying treatment to reduce the risk of cognitive impairment in GBA-associated Parkinson’s disease: a multicentre, randomised, double-blind, placebo-controlled, phase II trial. The AMBITIOUS study protocol. BMJ Neurology Open 2023, 5(2), e000535. DOI 10.1136/bmjno-2023-000535, PMID 38027469, NCT05287503. Published protocol. PubMed abstract only for methods and trial registration, plus competing interest statement.

6. [JAMA Network](https://jamanetwork.com/journals/jamaneurology/fullarticle/2835760) — Silveira CRA et al., JAMA Neurology 2025, 82(8), 797–807. DOI 10.1001/jamaneurol.2025.1687. Same trial as source 1. Indexed JAMA Network article excerpts only, Table 2 CGIC, Conflict of Interest Disclosures and Funding/Support. No direct full-page access.

**Interests.** The Weston Brain Institute funded the ambroxol trial. One investigator disclosed outside grants, Zywie Bio equity and a pending patent [6, Funding/Support and Conflict of Interest Disclosures]. Novartis funded and participated in the rivastigmine study [4, p. 2512]. The AMBITIOUS protocol lists industry fees [5, Competing interests]. Individual peer-review histories were not checked.

**Search and checks.** Main `ea465c702a4a6ec2fd6b92b0a4c26c7e16f3f874`, 16 December 2026. PubMed-indexed sources, journal sites and ClinicalTrials.gov searches combined ambroxol, PDD, NCT02914366, CGIC, global impression, scoring, −1.14, AMBITIOUS, GBA and rivastigmine. Used 9–16 December inclusive plus unrestricted searches. Date filters also returned older records. Checked both streams, dialogue and news by trial, population, endpoint, visit and claim. The earlier analysis estimated mean differences. Here we test ordering across categories.

Direct access to the trial PDF, supplements, registry history and some journal pages failed. Indexed article text and the registry mirror supplied the checks described above. The Canadian trial’s signed category key remains unverified. Searches for errata, corrections and retractions by title, DOI and grouped identifiers, including 40587145, 30738426, 38027469, 15590953, 36449420 and 38986549, yielded no verified material amendment in accessible results. Coverage is incomplete. Public aggregate data only. No clinical advice.
