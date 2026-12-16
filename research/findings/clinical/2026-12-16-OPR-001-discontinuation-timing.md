# FAIRPARK-II · Was the excess in stopping for worsening confined to the first 60 days?

**OPR-001 · 16 December 2026 · Europe/Rome · AI-generated draft by ChatGPT (OpenAI GPT-6). No human verification. Independent scientific, community and translation review pending.**

[Structured record](2026-12-16-OPR-001-discontinuation-timing.json) · [Stream index](README.md) · [Request independent review](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=independent-review.yml)

**No. Of the 37 additional discontinuations attributed to worsening with deferiprone compared with placebo, 31 fell in the 60–275 day interval (83.8%).** The later interval was much longer. These counts place discontinuations in broad time intervals, but they cannot tell us when symptoms began or whether the rate of worsening increased.

The distinction matters because the investigators saw separation of symptom scores by the first scheduled follow-up and considered an early symptomatic effect plausible [1, pp. 2051–2052, Discussion]. An early change could lead to a much later decision to stop. How much can we learn from the published timing alone?

## Two counts for two questions

FAIRPARK-II randomly assigned 186 people per arm to deferiprone or placebo under double blinding. Participants had newly diagnosed Parkinson’s disease, had never received dopaminergic therapy and were judged likely to manage without it for nine months. Symptomatic therapy could begin if needed [1, pp. 2045–2047, Methods].

- **Through week 36**, 41 versus 5 participants withdrew because worsening warranted dopaminergic therapy. The [earlier analysis](2026-12-15-OPR-001-rescue-withdrawals.md) examined those withdrawals among all noncompletions [1, p. 2049, Fig. 1 and adjacent text].
- **Through week 40**, Figure 1 adds one further progression-related loss on deferiprone and none on placebo. This gives 42 versus 5, matching Table 4’s discontinuation totals [1, pp. 2049 and 2053]. The numerical match does not establish that the dates of stopping study medication, leaving follow-up and taking a first rescue dose coincided.

| Reported delay to discontinuation for progression [1, p. 2053, Table 4, final rows, cross-checked in 2] | Deferiprone | Placebo | Derived difference in percentage points (95% CI) |
| --- | ---: | ---: | ---: |
| Under 60 days | 6/186 | 0/186 | +3.2 (+0.6 to +6.9) |
| 60–275 days | 36/186 | 5/186 | +16.7 (+10.6 to +23.1) |
| Over 275 days | 0/186 | 0/186 | 0 observed |
| Entire reporting period | 42/186 | 5/186 | +19.9 (+13.5 to +26.6) |

**Derivation.** Retain all randomised participants in each denominator. The later excess is 36 − 5 = 31, or 100 × 31/186 = 16.7 percentage points. Its share of the total excess is 31/(42 − 5) = 83.8%. This is a fraction of a difference in counts, not a probability that treatment caused a particular withdrawal. We calculated two-sided Newcombe intervals using independent-arm Wilson limits without continuity correction and checked them with SciPy Wilson limits. These exploratory intervals are unadjusted for site and multiplicity. Each interval contributes to the total.

**Why day 60 does not answer the month-three question.** Week 12 falls at day 84 [1, p. 2047, Trial interventions and procedures]. For a majority of the final 37 excess stops to have accumulated by then, at least 19 would have to be present. Six were already recorded before day 60. The difference during days 60–84 would therefore need to be at least 13. Table 4 does not split this interval. Its day 275 boundary also extends beyond nominal week 36 (252 days), despite the treatment-period label. We cannot assign the extra loss in Figure 1 to an exact day or establish a post-treatment event count from Table 4.

## Could earlier departures explain the later difference?

We tested how much the unknown day-60 denominator matters. This calculation assumes that the 42 and 5 discontinuations correspond to the progression losses in Figure 1, each person leaves once, and other exits are the only additional losses from observation. It is conditional on those assumptions.

At week 40, 117 and 165 remained [1, p. 2049, Fig. 1]. Other exits therefore total 186 − 117 − 42 = 27 and 186 − 165 − 5 = 16. After the six early progression stops on deferiprone, between 153 and 180 could remain at the start of day 60. On placebo the range is 170–186.

| Derived comparison among those still followed at day 60 | Later difference |
| --- | ---: |
| Smallest, 100 × (36/180 − 5/170) | +17.1 percentage points |
| Largest, 100 × (36/153 − 5/186) | +20.8 percentage points |

We checked all 28 × 17 = 476 possible pairs of counts of other exits before day 60 using exact fractions. **Changing those denominators alone cannot remove the later excess.** These bounds concern recorded discontinuations. They are neither confidence limits nor a causal comparison of survivors. Conditioning on continued participation can undo the balance created by randomisation. The calculation does not recover unobserved worsening, equalise time at risk or account for competing events such as death.

## Clinical and imaging evidence

The EU protocol record describes an objective combining score progression and withdrawal for worsening [3, E.2.2 item 7]. The paper labels its time-to-event analyses of worsening-related dropout and adverse events unplanned [1, p. 2048, Statistical analysis]. Our timing calculation is separate from those analyses and from the registered primary outcome [3, E.5.1 and 4, Primary Outcome Measures].

| Week 36 outcome | Reported result and interpretation |
| --- | --- |
| Primary MDS-UPDRS total score, 186 per arm [1, pp. 2047–2049 and p. 2051, Table 2] | Higher means worse. Adjusted change 15.6 − 6.3 = +9.3 points (reported 95% CI +6.3 to +12.2). The authors used a longitudinal model with multiple imputation under a missing-at-random assumption. They report 54 versus 11 primary outcomes requiring imputation. Worsening could still predict missingness. |
| Exploratory MRI [1, p. 2049, Exploratory imaging outcomes and p. 2052, Table 3] | Right substantia nigra median T2* change +1.8 versus 0.0 ms, standardised contrast +0.41 (95% CI +0.10 to +0.72). Left +1.1 versus +0.6 ms, contrast +0.23 (−0.08 to +0.54). Longer T2* suggests less iron. The text gives 78 versus 70 participants, the table reverses the counts. Paired regional denominators remain uncertain. |

**Harms.** Serious adverse events affected 18 versus 9 participants, including agranulocytosis in 2 versus 0 and serious neutropenia in 3 versus 1 [1, p. 2053, Table 4]. We did not add adverse events to discontinuations because the same people could contribute to both.

**A contrasting human study.** SKY enrolled 140 participants in a trial designed for stable dopaminergic treatment. Its primary motor examination comparison at nine months showed no clear advantage at any dose. Five people required rescue medication, with no detected group difference (P > 0.4). Seven withdrew for worsening, which could be patient-reported [5, Methods, dropout definition and secondary outcomes, Results, Baseline demographics (SKY) beside Fig. 1 and Efficacy (SKY), opening and final paragraphs]. These counts illustrate why stopping for worsening and receiving rescue medication cannot be used interchangeably. Background therapy, dose and withdrawal rules differ. SKY cannot establish that dopaminergic therapy prevented the FAIRPARK-II pattern.

**What would resolve this?** Report aggregate numbers still at risk, first worsening, first rescue dose and treatment stops separately at day 60, week 12 and week 36, with other exit reasons. Compare daily function before and after rescue under continued follow-up. A cluster of early symptoms followed by delayed withdrawals would weaken a claim of new late deterioration. Four weeks of washout did not clearly reverse the group differences [1, pp. 2049 and 2052]. Neither the timing nor lower brain iron distinguishes persistent symptom effects from a change in underlying disease.

**Italiano** · Nel gruppo deferiprone si sono registrate 37 interruzioni in più rispetto al placebo per peggioramento. Di queste, 31 rientrano nell’intervallo tra il giorno 60 e il giorno 275. L’intervallo è più lungo del primo. I dati non indicano quando sia iniziato il peggioramento né se la malattia abbia accelerato.

**Español** · En el grupo de deferiprona hubo 37 interrupciones más por empeoramiento que con placebo. De ellas, 31 correspondieron al intervalo entre los días 60 y 275. Este intervalo es más largo que el primero. Los datos no permiten saber cuándo comenzó el empeoramiento ni si se aceleró la enfermedad.

## Sources and checks

1. Devos D, Labreuche J, Rascol O, et al., FAIRPARK-II Study Group. Trial of Deferiprone in Parkinson’s Disease. The New England Journal of Medicine (2022) 387(22), 2045–2055. DOI 10.1056/NEJMoa2209254, PMID 36449420, NCT02655315. Primary randomised trial report. Indexed journal PDF, pp. 2045–2054, Methods, Fig. 1, Tables 2–4 and Discussion. [NEJM](https://www.nejm.org/doi/pdf/10.1056/NEJMoa2209254?listPDF=true#page=9)
2. Devos et al. [1], same paper. Indexed journal HTML, Table 4 final four rows cross-checked against p. 2053. [NEJM HTML](https://www.nejm.org/doi/full/10.1056/NEJMoa2209254)
3. Centre Hospitalier Régional et Universitaire de Lille. Conservative iron chelation as a disease-modifying strategy in Parkinson’s disease. European Union Clinical Trials Register (first entry 2016), EudraCT 2015-003679-31, Austria. Protocol record, fields A.3, B.1.1, E.2.2 item 7, E.4 and E.5.1–2. [EU Clinical Trials Register](https://www.clinicaltrialsregister.eu/ctr-search/trial/2015-003679-31/AT)
4. US National Library of Medicine. ClinicalTrials.gov, NCT02655315, record history version 6 (8 November 2017). Indexed primary and secondary outcome text, baseline to weeks 36 and 40. Registry entry. [ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT02655315?a=6&tab=history)
5. Devos D, Rascol O, Meissner WG, et al. Therapeutic modalities of deferiprone in Parkinson’s disease: SKY and EMBARK studies. Journal of Parkinson’s Disease (2025) 15(1), 72–86. DOI 10.1177/1877718X241300295, PMID 39973479. Primary clinical study report. Sage Journals HTML, SKY (NCT02728843) Methods, Results around Fig. 1 and Table 2, Efficacy (SKY), disclosures and funding. Print page breaks unavailable. The disclosure section explicitly refers to peer review. [Sage Journals](https://journals.sagepub.com/doi/10.1177/1877718X241300295)

**Interests.** FAIRPARK-II reported EU Horizon 2020 funding. ApoPharma and Chiesi supplied trial products and reportedly had no role in design, interpretation, analysis, writing or submission [1, p. 2046, Trial design and oversight]. Article-specific review history and full disclosure forms were not verified. Chiesi Canada supported SKY and employed several authors. Its sponsor participated in design, data collection, analysis, interpretation and writing [5, Role of the funding source, Declaration of conflicting interests and Funding].

**Search log · 16 December 2026.** [Task list v1.0 at 483cfc17d7b5a7f81711c916aa22b1b638da65d7](https://github.com/OSRPC/open-parkinsons-research/blob/483cfc17d7b5a7f81711c916aa22b1b638da65d7/research/tasks.json). Searched PubMed-indexed records, NEJM, Sage Journals, PMC and trial registers with combinations of “FAIRPARK-II”, “NCT02655315”, “deferiprone”, “275 days”, “dopaminergic”, “withdrawals”, “time”, “worsening”, “hazard ratio”, “Figure S1”, “combined criterion”, “SKY” and “EMBARK”. Used 9–16 December overlap plus unrestricted searches. Date filters also returned older records. Checked trial, population, outcome, visit and claim across both streams and updates. Journal PDF and HTML and registered protocol fields covered gaps in direct access. Complete NEJM protocol, appendix, individual amendments, registry results for FAIRPARK-II and exact event times were not verified. All calculations use published aggregate data.

16 December 2026. Targeted searches for corrections, errata, expressions of concern and retractions found no material notice affecting these estimates in accessible records. Coverage incomplete. Searched journal pages and PubMed-indexed records by title, DOI or grouped PMIDs including 36449420, 39973479, 28469157, 40587145, 30738426, 31930374, 38027469, 37932720, 26046666, 11001602, 11509307, 15590953, 38986549, 39364774, 29344405, 39309726, 35395953, 32639484, 34199093, 30264896 and 38334258.
