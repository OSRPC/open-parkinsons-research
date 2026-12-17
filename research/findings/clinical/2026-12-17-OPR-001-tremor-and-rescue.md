# FAIRPARK-II · Could recorded tremor worsening account for the excess withdrawals?

**OPR-001 · 17 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6). No human verification. Independent scientific, community and translation review pending.**

[Structured draft](2026-12-17-OPR-001-tremor-and-rescue.json) · [Clinical index](README.md) · [Earlier analysis of withdrawals](2026-12-15-OPR-001-rescue-withdrawals.md) · [Timing analysis](2026-12-16-OPR-001-discontinuation-timing.md)

**At least 19 of the 36 excess withdrawals for worsening by week 36 fall outside the trial’s separate category for worsening tremor.** This is a calculated difference between groups. Tremor may still have contributed to decisions to seek symptom relief even when it was not coded separately.

This matters when interpreting the brain scans. Very severe rest tremor could exclude people from the MRI study [3, E.4]. A report of worsening tremor during follow-up is a different measure. Neither tells us which symptoms led someone to stop treatment or whether the scan subgroup experienced the same clinical problems.

## What was counted

FAIRPARK-II assigned 186 people per arm to deferiprone or matching placebo for 36 weeks with another four weeks of monitoring. Participants had early Parkinson’s disease and no previous dopaminergic therapy. Such therapy was deferred unless needed [1, pp 2045–2047, Methods].

| Published counts, deferiprone first | Deferiprone | Placebo | Derived risk difference in percentage points (95% CI) |
| --- | ---: | ---: | ---: |
| Withdrawal because worsening warranted dopaminergic treatment by week 36 [1, p 2049, Figure 1 and text] | 41/186 | 5/186 | +19.35 (+12.98 to +26.02) |
| Stopped study drug for progression over 40 weeks [1, p 2053, Table 4] | 42/186 | 5/186 | +19.89 (+13.47 to +26.60) |
| Worsening tremor reported as an adverse event over 40 weeks [1, p 2053, Table 4, progression rows, checked against 2] | 17/186 | 14/186 | +1.61 (−4.17 to +7.45) |

The abstract describes treatment initiation [1, p 2045]. We use the withdrawal counts because the timing of the first rescue dose relative to the last assessment is unclear. The first two rows describe related outcomes with different definitions. Their counts cannot be added. Intervals use the Newcombe method for independent proportions, combining Wilson limits without continuity correction. They are descriptive and unadjusted for site or multiple comparisons.

## How much overlap is possible?

**Derived from the counts above.** Subtracting the three extra tremor reports from the 36 extra withdrawals would assume a particular overlap. Instead, give the tremor explanation every advantage.

- On deferiprone, even if all 17 people with recorded tremor worsening were among the 41 withdrawals, at least 41 − 17 = **24** withdrawals remain without that code.
- On placebo, at most **five** withdrawals could lack that code. All five might also have had it.
- The minimum difference outside the code is therefore **24 − 5 = 19**, or 10.22 percentage points of the randomised groups. This is 19/36 = **52.8%** of the observed excess. If no deferiprone withdrawal and all five placebo withdrawals carried the code, the maximum difference would be 41 − 0 = 41. It can exceed 36 if the overlap is greater on placebo.

Using the entire 40-week tremor count for the week-36 check deliberately allows even late reports to overlap. Repeating the calculation with both rows covering 40 weeks leaves a minimum difference of **42 − 17 − 5 = 20** of 37 excess stops (54.1%).

For a group of n with w withdrawals and t tremor reports by participant, their overlap ranges from max(0, w + t − n) to min(w, t). I enumerated all integer overlaps in both arms and checked the extremes by subtraction. These limits apply to recorded counts in this sample. They are not confidence limits, causal fractions or estimates of the prevalence of tremor. A broad progression code might absorb tremor, early exit could shorten reporting, and other symptoms could prompt rescue. The trial does not give the needed symptom-by-withdrawal table in the material checked.

## A separate test in SKY

SKY asked a related question in people intended to be on stable dopaminergic therapy. Its nine-month primary motor examination contrasts with placebo all had 95% intervals spanning zero. Time to rescue was secondary, with no detected difference across groups (P > .4). Safety monitoring extended to month 10 or withdrawal [7, Patients, Procedures, Outcomes and Efficacy (SKY)]. Medication deviations occurred, and only 88 of 112 active and 25 of 28 placebo participants completed the study [6, Participant Flow] [7, text beside Figure 1].

| SKY arm, 28 per group | People with nonserious tremor | Tremor events | Noncompletion attributed to rescue medication |
| --- | ---: | ---: | ---: |
| Placebo | 1 | 1 | 0 |
| 300 mg twice daily | 3 | 3 | 2 |
| 600 mg twice daily | 2 | 2 | 0 |
| 900 mg twice daily | 6 | 8 | 2 |
| 1200 mg twice daily | 2 | 2 | 1 |

**Reported** [6, Participant Flow and Other Adverse Events, Tremor row]. The paper’s five rescue recipients have the same dose distribution [7, Efficacy (SKY), final paragraph]. The paper separately describes seven withdrawals for worsening [7, text beside Figure 1]. Those totals cannot be added.

**Derived.** The active arms recorded 3 + 2 + 6 + 2 = 13 people with 15 tremor events. At most 2 + 0 + 2 + 1 = 5 could also have required rescue, leaving at least **8 of 13** without reported rescue. In the reverse direction, all five rescue recipients could have had a tremor report, or none could have. This contrasts with the constraint in FAIRPARK-II. The pooled active-versus-placebo tremor difference, 13/112 minus 1/28, was +8.04 percentage points (95% CI −6.86 to +15.85). This exploratory pooling describes the studied dose mix. SKY’s nonserious tremor category does not require the same wording as FAIRPARK-II’s worsening category. Different observation periods and background treatment preclude a pooled cross-trial estimate.

## Clinical outcome and imaging

| FAIRPARK-II endpoint | Published evidence and interpretation |
| --- | --- |
| Primary, MDS-UPDRS total at week 36 | Higher is worse. Adjusted changes of +15.6 and +6.3 give **+9.3 points** (reported 95% CI +6.3 to +12.2). All 186 per arm entered the analysis [1, pp 2047–2049 and p 2051, Table 2] [4, Primary Outcome Measures]. |
| Exploratory, week-36 MRI | In 148 participants from ten centres, longer T2* suggested less iron. Right and left substantia nigra standardised contrasts were +0.41 (95% CI +0.10 to +0.72) and +0.23 (−0.08 to +0.54). The text assigns 78 and 70 to deferiprone and placebo, while the table reverses them [1, pp 2047, 2049 and 2052, Table 3]. |

The EU protocol record includes a combined disease-score and worsening-dropout objective [3, E.2.2 item 7]. The publication used a longitudinal model with multiple imputation assuming missingness at random. The investigators report imputation for 54 versus 11 primary outcomes, while 118 versus 165 completed week 36 [1, pp 2048–2049]. The overlap calculation above is a new exploratory check. It neither recovers missing scores nor estimates the planned combined outcome.

Serious agranulocytosis occurred in two versus zero participants and serious neutropenia in three versus one [1, p 2053, Table 4]. Lower iron did not establish clinical benefit. An adverse symptomatic effect remains possible. Four weeks off treatment cannot resolve whether the underlying disease course changed [1, pp 2051–2052, Discussion].

**Next clinical test.** Compare aggregate counts of tremor and other symptoms recorded before rescue, dates of drug discontinuation and first symptomatic treatment, and assessments retained after rescue, by randomised arm.

## Question for biomarkers

The EU MRI exclusion for very severe rest tremor [3, E.4] and the selected imaging centres [1, p 2047] make selection relevant. In FAIRPARK-II or another randomised iron-chelation study in Parkinson’s, are baseline tremor severity and subsequent rescue rates reported by availability of paired nigral MRI scans, so that selection into the imaging analysis can be assessed?

## Sources and checks

1. [Journal PDF](https://www.nejm.org/doi/pdf/10.1056/NEJMoa2209254?articleTools=true#page=5) · David Devos, Julien Labreuche, Olivier Rascol et al., FAIRPARK-II Study Group. Trial of Deferiprone in Parkinson’s Disease. The New England Journal of Medicine, 2022, 387(22), 2045–2055. DOI 10.1056/NEJMoa2209254, PMID 36449420, NCT02655315. Primary randomised trial. Indexed journal PDF text, pp 2045–2048 abstract and Methods, p 2049 Figure 1 and adjacent Results, p 2051 Table 2, p 2052 Table 3, p 2053 Table 4. Article-specific peer-review history unverified.
2. [Journal HTML](https://www.nejm.org/doi/full/10.1056/NEJMoa2209254) · Devos et al. [1]. Same report, journal HTML. Cross-checked the progression and discontinuation rows of Table 4, Trial Participants and Discussion on symptom timing.
3. [EU protocol record](https://www.clinicaltrialsregister.eu/ctr-search/trial/2015-003679-31/AT) · Centre Hospitalier Régional et Universitaire de Lille. Conservative iron chelation as a disease-modifying strategy in Parkinson’s disease. European Union Clinical Trials Register (first entry 2016), EudraCT 2015-003679-31, Austria. Protocol record, fields A.3, B.1.1, E.2.2 item 7, E.4 and E.5.1–2.
4. [US registry history](https://clinicaltrials.gov/study/NCT02655315?a=6&tab=history) · University Hospital, Lille. Conservative Iron Chelation as a Disease-modifying Strategy in Parkinson’s Disease (FAIRPARKII). ClinicalTrials.gov NCT02655315, version 6, 8 November 2017. Indexed registry history excerpts, Primary Outcome Measures and week-40 outcome. Unpaginated. Full amendment history unverified.
5. [US registry results status](https://clinicaltrials.gov/study/NCT02655315?tab=results) · University Hospital, Lille. FAIRPARKII [4]. ClinicalTrials.gov, NCT02655315, update posted 5 February 2026. Indexed Results Overview, no study results posted in this view.
6. [SKY registry results](https://clinicaltrials.gov/study/NCT02728843?rank=4&tab=results&term=AREA%5BSponsorSearch%5D%28COVERAGE%5BFullMatch%5DEXPANSION%5BNone%5D%28%22ApoPharma%22%29%29) · ApoPharma, results provided by Chiesi Canada Corp. Study of Parkinson’s Early Stage With Deferiprone (SKY). ClinicalTrials.gov NCT02728843, LA48-0215, results posted 10 April 2024. Indexed results text, Participant Flow, Overall Study, Started, Completed and Reason Not Completed, and Adverse Events, Time Frame and Other (Not Including Serious) Adverse Events, Nervous system disorders, Tremor, affected and events columns. Unpaginated sponsor results.
7. [SAGE Journals](https://journals.sagepub.com/doi/10.1177/1877718X241300295) · David Devos, Olivier Rascol, Wassilios G. Meissner et al. Therapeutic modalities of deferiprone in Parkinson’s disease: SKY and EMBARK studies. Journal of Parkinson’s Disease, 2025, 15(1), 72–86. DOI 10.1177/1877718X241300295, PMID 39973479. Peer-reviewed primary report, review process referenced in disclosures. SAGE HTML, Methods (Patients, Procedures, Outcomes, Statistical analyses), SKY disposition beside Figure 1, Efficacy (SKY) first and last paragraphs, sponsor role, Declaration of conflicting interests and Funding. Print breaks unavailable in HTML.

**Interests.** The EU Horizon 2020 programme supported FAIRPARK-II. ApoPharma and Chiesi supplied trial products with no other role reported in design, analysis or writing [1, p 2046, oversight]. Chiesi supported SKY, had employees among the authors and was involved in design, analysis and writing [7, sponsor role, declarations and funding].

**17 December 2026, Europe/Rome.** Main baseline `67dd961c624844de5c802fb37fe7810727e2a499`. Checked both streams, both dialogue files, opening questions, updates and highlights by study, population, endpoint, time and claim. Earlier reports covered the reasons for withdrawal, timing and imaging results. This analysis checks the overlap with recorded tremor in each trial.

Searched PubMed-indexed records, journals, ClinicalTrials.gov and EU registry material for FAIRPARK-II, SKY, EMBARK, deferiprone, tremor, rescue medication, progression, NCT02655315, NCT02728843 and both publication identifiers. Searched 10–17 December and earlier evidence, including correction, erratum, retraction and expression of concern terms. Used indexed copies after direct access failures. The FAIRPARK-II results tab showed no posted results [5]. The journal protocol and appendix files were inaccessible. No applicable material correction, retraction or expression of concern identified in accessible PubMed and publisher results for FAIRPARK-II or SKY. Journal and registry histories incomplete.

**Italiano** · Alla settimana 36, la differenza tra i gruppi nelle interruzioni per peggioramento era di 36 persone. Anche ipotizzando la massima sovrapposizione nel gruppo deferiprone, almeno 19 interruzioni in eccesso restano fuori dalla voce specifica «peggioramento del tremore». Il tremore potrebbe aver contribuito senza essere registrato separatamente.

**Español** · A las 36 semanas hubo 36 abandonos más por empeoramiento con deferiprona que con placebo. Incluso con la máxima coincidencia en el grupo de deferiprona, al menos 19 de esos abandonos adicionales quedan fuera de la categoría específica de empeoramiento del temblor. El temblor pudo influir sin registrarse por separado.
