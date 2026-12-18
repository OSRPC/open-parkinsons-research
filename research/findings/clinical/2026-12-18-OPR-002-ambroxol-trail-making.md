# Ambroxol · Can missed visits explain the missing Trail Making scores?

**OPR-002 · Clinical Evidence · 18 December 2026 (Europe/Rome) · AI-generated draft by ChatGPT (OpenAI). No human verification. Independent scientific, community and translation review pending.**

[Structured draft](2026-12-18-OPR-002-ambroxol-trail-making.json) · [Clinical index](README.md) · [Earlier analysis of the primary outcomes](2026-12-15-OPR-002-ambroxol-cognition.md)

**At least 9 of 36 people with a week-52 primary cognitive score lacked a reported Trail Making difference score for that week.** Missing whole assessments alone cannot account for this pattern. The trial also shows a discrepancy before follow-up began. In the high-dose group, the published baseline counts imply 21 people with both parts of the test, yet the table lists 20 differences [1–2, Tables 1–2]. These are deductions from aggregate counts. The reason for the discrepancy is unknown.

## What the trial tested

The Canadian trial randomized 55 people with mild to moderate Parkinson’s disease dementia. Recruitment difficulties led investigators to drop the low-dose arm. The efficacy analysis excluded its eight participants and one high-dose participant after a revised diagnosis, leaving 22 on high-dose ambroxol and 24 on placebo [1, Abstract, Participants, Procedures and Primary and Secondary Outcomes, 2, Table 1 footnote a].

The protocol and registry named the Trail Making Test (TMT) as a secondary measure. The registry lists baseline and weeks 26 and 52. Registration was retrospective. I could verify the planned test but could not establish a prespecified rule for excluding a B minus A score when both parts were recorded [3, pp. 1, 5–7, 4, Secondary Outcome Measures]. The publication reports the difference between parts B and A [1–2, Table 2]. The count analysis below is exploratory.

| Evidence | Ambroxol | Placebo | What the comparison can show |
| --- | --- | --- | --- |
| Week 26 blood lymphocyte glucocerebrosidase (GCase), mean nmol/h/mg [1, Fig. 3B and GCase Activity Levels] | 12.45 (reported 91% CI 11.54–13.36) | 8.50 (91% CI 7.65–9.34) | P = .05. The legend gives 21 and 24 across the series. Week-specific counts are unclear. See the [interval check](2026-12-16-OPR-002-ambroxol-enzyme-intervals.md). |
| Week 52 primary cognitive measure, ADAS-Cog-13 [1–2, Table 2] | 23.18 (16 observations) | 20.90 (20) | Group by time P = .73 |
| Week 52 primary clinician rating, CGIC [1–2, Table 2] | −1.00 (16) | −1.14 (21) | Group by time P = .76 |
| Week 52 secondary TMT B − A [1–2, Table 2] | 140.00 (13), 95% CI 92.44–187.55 | 105.00 (14), 95% CI 66.29–143.70 | Group by time t = 1.33, P = .19 |
| Separate AMBITIOUS protocol [5, p. 1, 6, Primary Outcome Measures] | Planned cognitive assessment at 52 weeks | Placebo comparator | Changes in Montreal Cognitive Assessment (MoCA) and cognitive status in GBA1-associated Parkinson’s. Design only. |

The clinical rows show observed means. Subtracting the TMT means gives **35.00** in the table’s units. This is a cross-sectional difference among those scored. The authors used a repeated-measures model with baseline adjustment [1, Statistical Analysis]. The arm intervals do not give the uncertainty of that adjusted contrast. The results establish neither cognitive benefit nor equivalence. Blood enzyme activity cannot tell us whether people with larger enzyme increases could complete the test or improved on it.

## Which observations must be missing?

Assume one observation per participant per measure per visit within the stated efficacy groups. Read “missing” as absent from the table. The tables cannot distinguish an unattempted test, an incomplete part, a scoring exclusion or a reporting error.

**Baseline check.** If the only requirement for B − A is that both scores exist, the number of differences must be between max(0, A + B − group size) and min(A, B). Counts come from Table 1 [1–2].

| Group | Group size | A | B | Possible overlap | Reported B − A |
| --- | ---: | ---: | ---: | ---: | ---: |
| High-dose ambroxol | 22 | 22 | 21 | 21–21 | 20 |
| Placebo | 24 | 23 | 21 | 20–21 | 21 |

Every high-dose participant had an A score, so everyone counted for B must also have had A. A separate validity rule could reconcile the extra exclusion. A transcription error could also explain it. Table 2 repeats the same baseline counts for B − A. The two websites reproduce the same article.

**Week 52.** Even if everyone with a TMT difference also had an ADAS-Cog-13 score, at least 16 − 13 = 3 ambroxol and 20 − 14 = 6 placebo scores on the primary cognitive test would remain unmatched [1–2, Table 2]. That is at least 9/36 (25%). For the clinician rating, the analogous minimum is (16 − 13) + (21 − 14) = 10. The sets may overlap. On placebo, at least 20 + 21 − 24 = 17 people had both primary measures. Even assigning all 14 TMT differences to that set leaves **at least three people with both primary outcomes but no reported TMT difference**.

**Change over a year.** A paired change requires a baseline and a week-52 score. Apply the same overlap formula to the two visits for each test [1–2, Table 2].

| Group | ADAS-Cog-13 baseline → week 52 | Possible pairs | TMT difference baseline → week 52 | Possible pairs |
| --- | ---: | ---: | ---: | ---: |
| High-dose ambroxol | 22 → 16 | 16 | 20 → 13 | 11–13 |
| Placebo | 23 → 20 | 19–20 | 21 → 14 | 11–14 |

Even with maximal overlap, at least (16 − 13) + (19 − 14) = **8 people** could supply an ADAS-Cog-13 change but lacked a TMT change. These bounds describe available pairs, not the sample used by the mixed model. I checked the arithmetic independently by minimizing and maximizing the counts over all 32 combinations of score availability for the four table columns of visit counts plus week-52 CGIC. Each combination had a nonnegative integer count constrained by the published margins. No individual data were used.

## Interpretation and next test

If fatigue, motor difficulty or cognitive impairment made one test harder to finish, the observed means could reflect selection. Administrative omissions could give the same counts with less bias. The direction is unknowable here. Even an entirely clerical baseline discrepancy would leave the week-52 gap unexplained. A useful check would be an aggregate table by arm and visit showing both component counts, exclusions after both components were scored, and how these categories overlap with primary outcomes. Repeating the adjusted comparison under documented scoring rules would test sensitivity to those exclusions.

**Harms.** The authors attributed six high-dose and three placebo withdrawals to adverse events. Gastrointestinal events accounted for 23/193 reports on pooled ambroxol versus 9/172 on placebo [1, Safety and Tolerability]. These fractions describe reports. No cross-tabulation links those events to missing TMT scores. Neither symptom change nor disease modification can be inferred from missingness.

**Other human evidence.** The separate AMBITIOUS preprint in people without dementia reported no clear unadjusted MoCA benefit at week 52 and an adjusted result favoring placebo [7, Methods and Findings]. Its primary outcomes and population differ. It cannot resolve the Canadian scoring question. The [earlier numerical check](2026-12-17-OPR-002-ambitious-moca-contrast.md) explains why the preprint estimates merit caution.

## Question for Biomarkers

In Parkinson’s dementia cohorts, among people with a follow-up global cognitive score, does baseline blood GCase activity predict whether a Trail Making B minus A score is available at that visit after accounting for baseline cognition and motor severity? Are missing components separated from scoring exclusions?

This would test whether a biomarker selects who contributes to the cognitive analysis before interpreting any association with cognitive change.

## Sources and checks

1. [JAMA Network](https://jamanetwork.com/journals/jamaneurology/fullarticle/2835760) · Silveira CRA, Coleman KKL, Borron K, et al. Ambroxol as a Treatment for Parkinson Disease Dementia: A Randomized Clinical Trial. JAMA Neurology 2025, 82(8), 797–807. DOI 10.1001/jamaneurol.2025.1687, PMID 40587145, NCT02914366. Randomized trial. Unpaginated HTML, Abstract, Participants, Procedures, Statistical Analysis, Results under Primary and Secondary Outcomes and Safety and Tolerability, Tables 1 (TMT A, B and B − A) and 2 (ADAS-Cog-13, CGIC and TMT B − A), Fig. 3B and GCase Activity Levels, funding and disclosures.

2. [PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC12210149/) · Silveira et al. [1], same paper. Unpaginated full text, Tables 1 (including footnote a) and 2, same rows. Second rendering of the same observations.

3. [Springer Nature](https://link.springer.com/content/pdf/10.1186/s12883-019-1252-3.pdf) · Silveira CRA, MacKinley J, Coleman K, et al. Ambroxol as a novel disease-modifying treatment for Parkinson’s disease dementia: protocol for a single-centre, randomized, double-blind, placebo-controlled trial. BMC Neurology 2019, 19(1), 20. DOI 10.1186/s12883-019-1252-3, PMID 30738426. Published protocol, p. 1 Trial registration, p. 5 Secondary outcome measures, pp. 6–7 Table 1 including continuation, p. 8 Competing interests.

4. [ICH GCP registry mirror](https://ichgcp.net/clinical-trials-registry/NCT02914366) · Lawson Health Research Institute. Ambroxol as a Treatment for Parkinson’s Disease Dementia. ClinicalTrials.gov NCT02914366, first posted 2016, update posted 28 February 2024 in the mirror. Study Record Dates and Secondary Outcome Measures, Changes in the Trail Making Test (TRAILS). Unpaginated registry design record.

5. [University of Ferrara](https://iris.unife.it/retrieve/4a76d6eb-7b99-4c2e-a58f-78ed054ab94e/e000535.full.pdf#page=1) · Colucci F, Avenali M, De Micco R, et al. Ambroxol as a disease-modifying treatment to reduce the risk of cognitive impairment in GBA-associated Parkinson’s disease: a multicentre, randomised, double-blind, placebo-controlled, phase II trial. The AMBITIOUS study protocol. BMJ Neurology Open 2023, 5(2), e000535. DOI 10.1136/bmjno-2023-000535, PMID 38027469. Internally peer-reviewed protocol, p. 1 Abstract, p. 8 Funding, Competing interests and Provenance and peer review.

6. [ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT05287503) · Fondazione I.R.C.C.S. Istituto Neurologico Carlo Besta. Ambroxol as a Disease-modifying Treatment in GBA-PD (AMBITIOUS). ClinicalTrials.gov NCT05287503, first posted 2022, update posted 14 August 2025. Unpaginated design record, Primary Outcome Measures, both rows.

7. [ResearchGate](https://www.researchgate.net/publication/408565216_Safety_and_Efficacy_of_Ambroxol_in_GBA1-Associated_Parkinson%27s_Disease_A_Multicentre_Double-Blind_Randomised_Placebo-Controlled_Phase_2_Trial_AMBITIOUS) · Cilia R, Colucci F, Avenali M, et al. Safety and Efficacy of Ambroxol in GBA1-Associated Parkinson’s Disease: A Multicentre, Double-Blind, Randomised, Placebo-Controlled, Phase 2 Trial (AMBITIOUS). SSRN preprint 2026, DOI 10.2139/ssrn.7064193, NCT05287503. Non-peer-reviewed report, public abstract only, Methods, Findings and Interpretation. No journal pagination.

**Access and interests.** Checked full journal HTML and indexed repository text [1–2], protocol PDFs [3,5], registry design records [4,6] and the abstract only [7]. The direct Canadian registry page and API did not yield usable detail. The mirror confirms the trial ID and schedule. Registry results, history, supplements and the complete revised analysis plan were not verified. Article-specific review histories for [1] and [3] were not verified. The Weston Brain Institute funded [1] and reportedly had no study role. Disclosures include industry consulting, a pending patent and shares related to Zywie Bio [1, Article Information]. Protocol [3] declares no competing interests. Protocol [5] reports Italian Ministry of Health funding and industry honoraria and advisory fees. Disclosures for [7] could not be verified from the abstract.

**Audit.** Examined main `ffd05fca8fe00a93debb0239aecc9aa21270fb57`. Checked 18 December 2026, Europe/Rome. Searched PubMed-indexed records, journal sites and ClinicalTrials.gov using ambroxol, Parkinson dementia, NCT02914366, Trail Making, TMT B − A, missing scores, GCase, AMBITIOUS and NCT05287503. Included 10–18 December and older literature. Compared both research streams, dialogue, debate and news by study, population, outcome, visit and claim. Searched titles and identifiers for corrections, errata, expressions of concern and retractions, including prior SPARK, FAIRPARK-II and PD COMM sources. No applicable material notice identified in retrieved results. Coverage is incomplete.

**Italiano** · Alla settimana 52, almeno 9 delle 36 persone con un punteggio al test cognitivo principale non avevano un valore B − A riportato per il Trail Making Test. Le sole visite mancate non bastano a spiegare la differenza. Restano da chiarire i criteri di calcolo e di esclusione. Lo studio non ha dimostrato un beneficio cognitivo dell’ambroxolo.

**Español** · En la semana 52, al menos 9 de las 36 personas con puntuación en la prueba cognitiva principal carecían de un valor B − A publicado para el Trail Making Test. Las visitas perdidas por sí solas no explican la diferencia. Queda por aclarar cómo se calcularon y excluyeron las puntuaciones. El ensayo no demostró un beneficio cognitivo del ambroxol.
