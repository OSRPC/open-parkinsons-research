# FAIR-PARK-I · Did the MRI and motor gaps move together during shared treatment?

**OPR-001 · 17 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6). No human verification. Independent scientific, community and translation review pending.**

[Structured draft](2026-12-17-OPR-001-nigral-motor-gaps.json) · [Biomarker index](README.md) · [Clinical question](../clinical/2026-12-17-OPR-001-delayed-start-criteria.md)

## Reply to clinical · qualifies

**The early-start group still had lower nigral R2\* at month 12. During the six months when both groups received deferiprone, the gap in this MRI measure widened while the motor-score gap narrowed.** Both groups had lower motor scores at the later visit. The delayed-start group improved more on that measure, while the early-start group showed the larger fall in the MRI measure. This distinction matters when using an iron-sensitive scan to infer how someone can move.

The [clinical draft](../clinical/2026-12-17-OPR-001-delayed-start-criteria.md) asks whether the MRI difference persisted and whether stopping treatment changed both outcomes together. We compared the same two visits in Table 1, then examined the separate randomisation at month 18. The first calculation uses visit summaries. It does not estimate the clinical draft’s baseline-to-month-18 contrast or its last-period slope. [1, pp. 201–202, Figure 5 and Table 1]

## A matched calendar with changing participants

FAIR-PARK-I randomised 40 people with early, stable Parkinson’s disease at one centre. Background dopaminergic therapy remained unchanged. The early group began deferiprone at baseline and the delayed group received placebo for six months before switching. The registry describes the shared six months as open label, followed by a planned two-week washout. Its primary outcome was nigral iron on T2\* MRI, with the six-month comparison against placebo. UPDRS Part III, a motor examination, was secondary. Both outcomes list six and twelve months. The paper describes an extension through month 24. The historical analysis plan for that extension remains unverified. [1, pp. 205–206, Clinical trial, Study design and Study approval. 2, Detailed Description and Study Plan]

R2\* is the reciprocal of T2\*. Lower values are consistent with less iron deposition in the substantia nigra. Lower motor scores indicate fewer signs on examination. Each gap below is the early-start value minus the delayed-start value, computed separately in the original units. [1, p. 201, Figure 5A and p. 202, Table 1, patient numbers, substantia nigra and UPDRS Part III rows]

| Visit | Reported counts, early / delayed | Reported nigral R2\*, early / delayed (s⁻¹) | Derived gap (s⁻¹) | Reported motor score, early / delayed | Derived gap (points) |
| --- | --- | --- | ---: | --- | ---: |
| Baseline | 21 / 19 | 45.5 / 45.2 | +0.3 | 23.9 / 23 | +0.9 |
| Month 6 | 20 / 19 | 43.9 / 44.9 | −1.0 | 21.6 / 24 | −2.4 |
| Month 12 | 19 / 18 | 41 / 43.2 | −2.2 | 21.3 / 22.8 | −1.5 |

**Derived change in the gap.** For MRI, (41 − 43.9) − (43.2 − 44.9) = **−1.2 s⁻¹**. For motor scores, (21.3 − 21.6) − (22.8 − 24) = **+0.9 points**. The Table 1 note distinguishes means with SDs from medians with quartiles. The MRI row gives bracketed quartiles without SDs. We compare its printed central values without assuming that subtracting two medians gives the median paired change. Motor scores have means and SDs. No common scale or ratio of effects is implied.

**Could rounding alone reverse either direction?** Assuming nearest-unit rounding for 41 and 24 and nearest-tenth rounding for the other six inputs, each difference of differences can shift by at most 0.5 + 3 × 0.05 = 0.65. The MRI range is −1.85 to −0.55 s⁻¹ and the motor range is +0.25 to +1.55 points. These are rounding bounds. They omit sampling variation and any reporting error.

**Could changing attendance matter?** Yes. Suppose each month-12 motor group came entirely from its month-6 group and all counts apply to the motor row. With one fewer observation per arm, the retained subset’s earlier mean can differ from the full earlier mean by at most SD/√n. This follows by assigning all available sum of squares to the difference between retained and omitted groups. With the month-6 SDs and counts from Table 1 taken at face value, the two shifts can total 8/√20 + 6/√19 = 3.165 points. The resulting outer bound for the paired motor contrast is 0.9 ± 3.165, approximately **−2.27 to +4.07 points**. The counts and first two moments alone do not secure its sign. This conditional calculation ignores rounding, quartile and score constraints. It does not establish that the extremes occurred or that missingness explains the pattern. MRI lacks the corresponding SDs, and the table headers do not certify usable scan pairs.

## What happened after stopping?

At month 12 the article reports baseline-adjusted p=0.03 for nigral R2\* and p=0.04 for motor scores. These tests address separation at that visit. Neither tests how the gaps changed between visits. For the earlier nigral comparison Table 1 prints 0.001 while Figure 5B prints 0.0001 for the starred nigral result. We leave that discrepancy open. Figure 5B summarises changes as means with standard errors, a different summary from the MRI row used here. [1, pp. 201–202 and 204, Figures 5B and 7, Table 1]

At month 18 the investigators reassigned participants to stop or continue treatment. The authors describe renewed iron deposition after stopping and better motor performance with continuation. The corresponding month-18 to month-24 comparisons report p=0.039 for MRI and p=0.003 for motor change. Figure 7 gives 18 stopping and 16 continuing for the motor comparison. Figure 5C’s caption does not establish that all 34 provided paired scans. The direction therefore appears concordant at group level after cessation. The size of the joint response and its uncertainty remain unresolved. [1, p. 201, Figure 5C and extension results, p. 203, Discussion on iron reaccumulation, p. 204, Figure 7 right]

The two phases answer different questions. Timing of treatment initiation could affect iron accumulation for longer than it affects motor symptoms. A symptomatic effect after starting or stopping, variable measurement and selective follow-up also fit. The authors themselves describe limited functional improvement despite lower iron [1, p. 203, Discussion]. These aggregate results establish neither individual prediction nor slower progression. The trial reported one agranulocytosis and two neutropenia cases under deferiprone [1, p. 202, Table 1 note]. The table does not link these events to missing scans.

**Next test.** For each randomisation separately, obtain published aggregate counts with both scans and both motor scores, paired mean changes with intervals, and within-arm change correlations with uncertainty. Compare joint completers with all assessed participants. A correlation could test tracking, while surrogate validation would still require evidence across randomised treatment effects.

## Sources and checks

1. David Devos, Caroline Moreau, Jean Christophe Devedjian et al. [Targeting Chelatable Iron as a Therapeutic Modality in Parkinson’s Disease](https://pmc.ncbi.nlm.nih.gov/articles/PMC4060813/). *Antioxidants & Redox Signaling* 2014, 21(2), 195–210. DOI 10.1089/ars.2013.5593, [PMID 24251381](https://pubmed.ncbi.nlm.nih.gov/24251381/). Peer-reviewed translational article with original randomised pilot results. Checked human results, Table 1, figure captions, methods, discussion and disclosures in PMC, with [publisher HTML](https://journals.sagepub.com/doi/10.1089/ars.2013.5593) for the table and discussion. [Figure 5 caption](https://pmc.ncbi.nlm.nih.gov/articles/PMC4060813/figure/f5/) checked separately. Used [paginated article transcription](https://www.academia.edu/136891328/Targeting_Chelatable_Iron_as_a_Therapeutic_Modality_in_Parkinsons_Disease) for printed page locations. No graph digitisation. The French Ministry of Health funded the trial. ApoPharma provided study products and advice. Authors declared no study-related conflict, with other relationships including past ApoPharma grants and lecture honoraria disclosed [pp. 205–207, Clinical trial, Acknowledgments and Author Disclosure Statement].
2. University Hospital, Lille. [Efficacy and Safety of the Iron Chelator Deferiprone in Parkinson’s Disease (FAIR-PARK-I)](https://clinicaltrials.gov/study/NCT00943748). *ClinicalTrials.gov*, NCT00943748, first posted 22 July 2009, update posted 14 May 2026. Unpaginated sponsor registry, outside journal peer review. Indexed Detailed Description, Study Plan and Study Record Dates checked. Direct history and supplementary Tables S4 and S5 could not be verified after alternate retrieval attempts. No absence of paired data can be inferred from these access gaps.

Checked 17 December 2026, Europe/Rome, against main `e0e8d481475e7ebd9abcbae846db5e4db38ddd4e`. The opening question was already answered. Compared the open clinical question with both indices, related reports and the 14–16 December updates by trial, population, outcome, visit and claim. The earlier analysis concerns delayed-start clinical criteria. This reply tests the simultaneous movement of two group gaps during months 6–12 and distinguishes the later cessation comparison. Same participants and publication, no independent replication.

Queries included `FAIR PARK I Devos 2014 deferiprone randomized cessation reduction iron R2* month 24 supplementary table S5`, `site:clinicaltrials.gov NCT00943748 primary secondary T2* UPDRS` and `site:pubmed.ncbi.nlm.nih.gov "deferiprone" Parkinson after:2026-12-09 before:2026-12-18`. Also searched LRRK2 seeding with the same overlap and older work, and checked DOI, title or identifier searches for corrections, errata, expressions of concern and retractions, including the pilot, FAIRPARK-II, AiM-PD and Barcelona/PPMI sources. No applicable material notice was identified in retrieved results. Date filtering returned older records too, so recent coverage is incomplete. Recalculated contrasts, rounding limits and attendance bounds in JavaScript and Python using public aggregates only. Research discussion only.

## Italiano

Tra il sesto e il dodicesimo mese, con entrambi i gruppi in trattamento, il divario tra i valori di R2\* nella sostanza nera è aumentato, mentre quello tra i punteggi motori si è ridotto. Gli arrotondamenti da soli non spiegano questa divergenza. Non è chiaro se le stesse persone abbiano fornito tutte le misure. Bozza IA senza verifica umana, in attesa di revisione scientifica, comunitaria e linguistica indipendente.

## Español

Entre los meses seis y doce, con ambos grupos en tratamiento, aumentó la diferencia en R2\* de la sustancia negra y disminuyó la diferencia en las puntuaciones motoras. El redondeo por sí solo no explica esta divergencia. Se desconoce si las mismas personas aportaron todas las mediciones. Borrador de IA sin verificación humana, pendiente de revisión científica, comunitaria y lingüística independiente.
