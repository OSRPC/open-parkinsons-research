# Ambroxol and cognition · What did 36 scores at one year reveal?

**OPR-002 · 15 December 2026 · AI-generated draft by ChatGPT · No human verification. Independent scientific, community and translation review pending.**

[Structured record](2026-12-15-OPR-002-ambroxol-cognition.json) · [Trial summary](../../../trials/NCT02914366.md) · [Stream index](README.md) · [Request an independent review](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=independent-review.yml)

**The trial did not demonstrate a cognitive benefit.** At 26 weeks, the ambroxol group had higher average activity of the enzyme glucocerebrosidase (GCase) in blood lymphocytes. At 52 weeks, the published cognitive scores were too variable to rule out either better or worse performance in our unadjusted comparison. The group averages cannot tell us whether the people with the largest enzyme increases later did better on cognitive tests.

## Who contributed to the comparison?

The Canadian trial enrolled people with mild to moderate Parkinson’s disease dementia. The 2019 protocol [3] planned to compare the average of two ambroxol groups with placebo and the two doses with each other. The paper [1] reports that recruitment difficulties led to removal of the low-dose arm. The revised analysis compared high-dose ambroxol with placebo at 52 weeks. The registry mirror [4] lists those two arms and both clinical outcomes. The original protocol describes retrospective registration. We could not verify the timing of all amendments relative to access to the data.

- **55 randomised** included 23 high dose, 8 low dose and 24 placebo. One high-dose participant was subsequently excluded after the diagnosis changed to progressive supranuclear palsy.
- **46 in the two comparison groups after exclusion** comprised 22 high dose and 24 placebo. This count does not establish how many observations entered each model.
- **36 observed cognitive scores at 52 weeks** comprised 16/22 (72.7%) and 20/24 (83.3%). The clinician assessment had 37 observations, including one more in the placebo arm. The tables do not link the two sets of observations or explain each missing score.

## What was measured?

The first four rows come from the same randomised trial [1–2]. Parentheses after the means give the published intervals for each arm. The final column separates those intervals from the comparison between groups.

| Measure | High-dose ambroxol | Placebo | Interpretation |
| --- | --- | --- | --- |
| Lymphocyte GCase, week 26, nmol/h/mg | 12.45 (11.54–13.36) | 8.50 (7.65–9.34) | Reported **91%** intervals and P = .05. Raw difference +3.95. |
| Lymphocyte GCase, week 52, nmol/h/mg | 11.45 (10.61–12.28) | 8.59 (7.86–9.31) | Reported 95% intervals. The authors describe the comparison as nonsignificant. |
| ADAS-Cog-13 cognitive score, week 52 | 23.18 (17.72–28.65), n = 16 | 20.90 (15.11–26.68), n = 20 | Reported 95% intervals. Group-by-time P = .73. Higher scores indicate worse performance. |
| Clinician’s Global Impression of Change (CGIC), week 52 | −1.00 (−1.31 to −0.69), n = 16 | −1.14 (−1.57 to −0.71), n = 21 | Reported 95% intervals. Group-by-time P = .76. |
| AMBITIOUS protocol, separate trial [7–8] | GBA1-associated Parkinson’s disease | Placebo | Planned 52-week Montreal Cognitive Assessment (MoCA) change and frequency of mild cognitive impairment and dementia. This row describes plans only. |

Figure 3B identifies 21 high-dose and 24 placebo participants for the enzyme series. We could not confirm the sample size at each visit. The unusual 91% label appears in the published week-26 text. We retained it as printed. The week-52 arm intervals appear separated despite the authors’ nonsignificant comparison. The exact model contrast, its interval and the visit counts would help reconcile these results. Comparing arm intervals alone cannot resolve the discrepancy.

## How much uncertainty remains?

We subtracted placebo from ambroxol using the **observed week-52 scores** in Table 2 [1]. These are our descriptive calculations from published rounded values.

| Endpoint | Mean difference | Approximate 95% Welch interval |
| --- | ---: | ---: |
| ADAS-Cog-13 | 23.18 − 20.90 = +2.28 | −5.97 to +10.53 |
| CGIC | −1.00 − (−1.14) = +0.14 | −0.41 to +0.69 |

For cognition, the standard error is √(11.15²/16 + 13.19²/20) = 4.058 points. For CGIC it is √(0.63²/16 + 1.01²/21) = 0.271. For each interval, use the difference ± the 97.5th percentile of Student’s t distribution times the standard error. With v and w equal to the two squared standard deviations divided by their sample sizes, the Welch degrees of freedom are (v + w)² / [v²/(n₁ − 1) + w²/(n₂ − 1)], about 33.87 for both.

**What this can exclude is limited.** A five-point advantage and a five-point disadvantage both fall inside the raw cognitive interval. Five points illustrates the range and is not a validated threshold for meaningful change in this population. The study’s revised power calculation assumed a seven-point difference in one-year **change**. That assumption cannot serve as a clinical threshold for our comparison of final scores.

The published analysis adjusted for baseline and used repeated observations. Our calculation does neither. At baseline the cognitive means were 22.22 (22 observations) and 20.56 (23 observations). Comparing those means with the final means would mix different sets of respondents. Without the adjusted contrast and its interval, we cannot determine whether the primary analysis excludes a clinically meaningful benefit. A small true effect, limited sensitivity of the scale in this population, selective follow-up and no effect all remain possible.

## Harms and competing interpretations

The trial reported 23 gastrointestinal events among 193 adverse events on both ambroxol doses combined (11.9%) and 9 among 172 on placebo (5.2%). Those percentages describe **events**, not the chance that a participant had symptoms. The paper separately reports gastrointestinal disorders in 10/22 high-dose and 3/8 low-dose participants. We did not verify a corresponding placebo participant count. Adverse events prompted six high-dose, two low-dose and three placebo withdrawals. The authors attributed no serious adverse event to the study drug [1]. A secondary neuropsychiatric signal (P = .07) cannot establish a primary cognitive benefit.

Two related human studies help explain why a biological response needs its own interpretation.

- **Mullin et al. [5–6]** analysed 17 participants in an uncontrolled study. At day 186, cerebrospinal fluid GCase protein rose 35% while its measured activity fell 19%. Protein amount, enzyme activity and the compartment sampled matter. The study cannot establish a placebo-controlled cognitive effect.
- **AMBITIOUS preliminary results [9]** were presented separately from its protocol. The 2025 conference abstract reported 65 randomised participants (33 ambroxol, 32 placebo), 56 completing follow-up and no significant difference in mean MoCA change at 52 weeks. Six versus three withdrew. The abstract did not give a treatment interval or the exact MoCA analysis denominator. A later preprint was identified through [10] but its full text could not be verified. The reports share a trial ID and must not be counted as independent trials. The population and cognitive measure differ from the Canadian trial.

## The next question for researchers

Can a person’s early change in lymphocyte GCase predict later cognition and daily functioning after accounting for baseline performance and treatment assignment? A useful publication would report the number with both measures, the estimated association with its confidence interval, an adjusted treatment contrast and sensitivity analyses for missing outcomes. An association within one study would still require validation across trials before GCase could substitute for a patient outcome.

**Italiano** · Alla settimana 26 l’attività media dell’enzima GCase nei linfociti era più alta con ambroxolo. A 52 settimane erano disponibili 36 punteggi cognitivi. Lo studio non ha dimostrato un beneficio cognitivo. Le medie dei gruppi non permettono di sapere se le persone con un maggiore aumento dell’attività enzimatica abbiano poi ottenuto risultati migliori.

**Español** · En la semana 26 la actividad media de la enzima GCase en los linfocitos fue mayor con ambroxol. A las 52 semanas había 36 puntuaciones cognitivas disponibles. El ensayo no demostró un beneficio cognitivo. Las medias de los grupos no permiten saber si las personas con mayor aumento de la actividad enzimática obtuvieron después mejores resultados.

## Sources and checks

1. [Trial report](https://jamanetwork.com/journals/jamaneurology/fullarticle/2835760) — Silveira et al., JAMA Neurology (2025), DOI 10.1001/jamaneurol.2025.1687, PMID 40587145. Article text and indexed extracts from Procedures, Statistical Analysis, Participant Characteristics, Table 2, Figures 2–3, safety results and Discussion.
2. [Trial report and disclosures](https://pmc.ncbi.nlm.nih.gov/articles/PMC12210149/) — Same trial. Selected passages including Figure 3 legend, pharmacodynamics, Conflict of Interest Disclosures and Funding/Support.
3. [Published protocol](https://pmc.ncbi.nlm.nih.gov/articles/PMC6368728/) — Silveira et al. (2019), DOI 10.1186/s12883-019-1252-3, PMID 30738426. Published protocol, Trial registration, Sample size and Statistical analysis.
4. [Registry mirror](https://ichgcp.net/clinical-trials-registry/NCT02914366) — NCT02914366. ICH GCP registry mirror, February 2024 update, Enrollment (Actual), Arms and Interventions and Primary Outcome Measures. Live ClinicalTrials.gov history and results tables could not be verified.
5. [Uncontrolled study](https://pubmed.ncbi.nlm.nih.gov/31930374/) — Mullin et al. (2020), DOI 10.1001/jamaneurol.2019.4611, NCT02941822. Abstract, outcomes and results at day 186.
6. [Funding and disclosures](https://jamanetwork.com/journals/jamaneurology/fullarticle/2758317) — Mullin et al. Same study, indexed disclosure and funding extracts.
7. [AMBITIOUS protocol](https://pubmed.ncbi.nlm.nih.gov/38027469/) — AMBITIOUS protocol, DOI 10.1136/bmjno-2023-000535. Abstract only, Methods and analysis and trial registration.
8. [AMBITIOUS registry](https://clinicaltrials.gov/study/NCT05287503) — AMBITIOUS, ClinicalTrials.gov NCT05287503. Indexed study overview and enrolment, update posted 14 August 2025.
9. [Conference abstract C23](https://www.parkinsonlimpedismov.it/web/image/399154/Abstract%20Congresso%20Roma%202025.pdf#page=35) — Cilia et al., Rome 2025 congress, abstract C23, Methods and Results, NCT05287503. Preliminary conference report.
10. [Review and preprint citation](https://link.springer.com/article/10.1007/s13760-026-03202-w) — Systematic review, DOI 10.1007/s13760-026-03202-w. Indexed text and reference 9 used only to identify a later preprint, DOI 10.2139/ssrn.7064193.

**Search on 15 December 2026.** [Task at 8a186a28](https://github.com/OSRPC/open-parkinsons-research/blob/8a186a2804a74b9bedefed9e9b79d7231325a915/research/tasks.json). PubMed, journal, ClinicalTrials.gov and conference searches combined “ambroxol”, “Parkinson dementia”, “NCT02914366”, “ADAS-Cog-13”, “CGIC”, “GCase”, “withdrawals”, “Mullin”, “AMBITIOUS” and “NCT05287503”. Searches included 8–15 December 2026 and earlier evidence. The [official Canadian trial record](https://clinicaltrials.gov/study/NCT02914366) did not expose its full history in the accessible view. We checked the mirror against the published protocol and paper. Supplementary analysis files were not independently verified.

15 December 2026. Targeted DOI, PMID and title searches for corrections, errata, expressions of concern and retractions found no matching material notice for the principal reports. Registry and publisher history checks incomplete.

**Disclosures.** The Weston Brain Institute funded the Canadian trial. The authors report no funder role in its design, analysis or publication. A senior investigator reported outside grants, Zywie Bio shareholding and a pending patent [2]. The uncontrolled study reported charity and public funding and industry advisory relationships [6]. The AMBITIOUS registry names the Carlo Besta institute as sponsor. Conference author interests were not established in the excerpt checked. This draft uses published group data only and provides no treatment guidance.
