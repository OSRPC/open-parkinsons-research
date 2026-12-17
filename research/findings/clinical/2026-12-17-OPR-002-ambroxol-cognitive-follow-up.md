# Ambroxol · Could selective follow-up explain higher Parkinson’s cognitive scores in both groups?

**OPR-002 · 17 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6). No human verification. Independent scientific, community and translation review pending.**

[Structured draft](2026-12-17-OPR-002-ambroxol-cognitive-follow-up.json) · [Clinical index](README.md) · [Earlier analysis of the primary cognitive test](2026-12-16-OPR-002-placebo-decline-bounds.md)

The average score on the Parkinson’s Disease Cognitive Rating Scale (PD-CRS) rose by about ten points in each group. Did the people tested twice actually score better on average?

**For their average to stay flat, the six placebo participants missing a one-year score would have needed a baseline average of 44.50, compared with 84.66 among those tested twice.** On high-dose ambroxol, the corresponding averages would have to be 52.87 and 78.50. We calculated these conditions from Table 2 [1–2, PD-CRS rows]. The subgroup means at baseline remain unknown. The published results do not establish whether either split occurred.

## What was measured

Silveira et al. [1–2, Abstract, Procedures and opening Results] randomised 55 people with Parkinson’s disease dementia in a single-centre, double-blind trial. Recruitment difficulties led to removal of the low-dose arm. The efficacy comparison excluded eight low-dose participants and one of 23 high-dose participants after a diagnostic revision. The revised analysis compared 1050 mg/day with placebo over 52 weeks.

The authors questioned whether the primary cognitive test, ADAS-Cog-13, was sensitive to decline in this population [1, Discussion, paragraph on ADAS-Cog]. A Parkinson’s-specific test offers a check. The published protocol and registry list PD-CRS as secondary, assessed at baseline and weeks 26 and 52 [3, pp 5–6, secondary cognitive measures and Table 1, and 5, Secondary Outcome Measures]. Registration was retrospective [3, p 1]. Higher PD-CRS scores indicate better test performance [6, p 3, PD-CRS].

| Published PD-CRS results [1–2, Table 2, PD-CRS rows] | Placebo | High dose |
| --- | ---: | ---: |
| Baseline count, mean (SD), range | 24, 74.62 (19.81), 39–114 | 22, 69.18 (17.86), 37–95 |
| Week 52 count, mean (SD), range | 18, 84.66 (21.45), 40–120 | 14, 78.50 (21.75), 33–114 |
| **Derived difference in visit means** | **+10.04** | **+9.32** |

The baseline counts [1–2, Table 2] cover both efficacy groups. Assuming one observed score per participant per visit within those groups, the ranges alone establish some movement. The placebo maximum rose from 114 to 120, so at least one score rose by at least six. In the high-dose group the maximum rose from 95 to 114 and the minimum fell from 37 to 33. At least one score rose by 19 or more and another fell by at least four. Selective follow-up alone with every score unchanged is impossible. Opposing changes could still cancel on average.

## How strong would selection have to be?

Let N be the baseline count, k the week-52 count, B the baseline mean and F the final mean. If average change among those measured twice were zero, their baseline mean would equal F. That fixes the baseline mean of everyone without a final score at **M = (N × B − k × F) / (N − k)**.

- Placebo gives (24 × 74.62 − 18 × 84.66) / 6 = **44.50**.
- High dose gives (22 × 69.18 − 14 × 78.50) / 8 = **52.87**.

A missing group that started **above** its threshold would imply a positive average change among those tested twice. A lower starting mean would imply a decline among them. This says nothing about how those without a final test fared.

**A second check uses the spread of scores.** If the paired average stayed flat, much of the baseline variation would already be accounted for by who supplied the final test. That leaves limited room for variation within each subgroup.

| Derived under zero average paired change | Placebo | High dose |
| --- | ---: | ---: |
| Required correlation of baseline score with having a final score | +0.897 | +0.707 |
| Upper bound on baseline SD among those tested twice | 10.20 | 16.06 |
| Lower bound on SD of individual score changes | 11.25 | 5.69 |

To reproduce, use the baseline sample SD s. Total squared deviations are T = (N − 1)s². The split between the two baseline means consumes D = k(F − B)² + (N − k)(M − B)². With final score present coded 1 and absent coded 0, the correlation is √(D/T) because F exceeds B. For placebo, D/T = 7257.72 / 9026.03. For high dose it is 3344.20 / 6698.57.

Even assigning all remaining variation to those tested twice gives them a baseline SD no larger than √((T − D)/(k − 1)). The SD of their paired changes must be at least the final SD minus this upper bound, since the correlation between repeated scores cannot exceed one. Thus a flat average would still require substantial variation in individual changes.

These are necessary conditions using printed values. They describe a hypothetical split. They do not estimate the actual correlations or give confidence intervals. Varying each mean and SD by up to 0.01 to allow for rounding or truncation leaves the required correlations above 0.89 and 0.70 respectively. The calculation assumes ordinary sample SDs and observed scores throughout. It does not establish that the exact splits are attainable.

## What this means for treatment and everyday cognition

The reported week-52 PD-CRS group-by-time test gave t = −0.07, P = .94. The co-primary Alzheimer’s Disease Assessment Scale cognitive subscale (ADAS-Cog-13) and Clinician’s Global Impression of Change tests gave P = .73 and .76 [1–2, Table 2, week-52 rows]. The repeated-measures model included baseline score [2, Statistical Analysis]. Our analysis of missing scores is exploratory. The trial results do not demonstrate cognitive benefit or establish equivalence. Higher lymphocyte glucocerebrosidase activity at week 26 [2, GCase Activity Levels, Figure 3B] cannot tell us whether cognition improved in the same people.

A tempting benchmark is **7.70 points** (95% CI 5.31–10.10). Taghizadeh et al. [6, pp 2–5, Methods, Results and Table 3] studied 105 people with cognitive impairment but no clinical dementia, all reassessed after 12 weeks of dual-task training. The estimate compares average paired changes in people reporting minimal improvement and no change, 7.26 − (−0.44) = 7.70. Applying it to the two visit differences above would mix populations, durations and comparisons. Neither difference shows how many people experienced meaningful improvement.

**Harms and missingness.** The paper reports six high-dose and three placebo withdrawals due to adverse events [1–2, Safety and Tolerability, first paragraph]. Even if all contributed to missing PD-CRS scores, at least 8 − 6 = 2 high-dose and 6 − 3 = 3 placebo gaps remain. Reasons for missed tests and links to cognition are uncertain. Familiarity with testing, fluctuations in attention, selective follow-up and genuine symptomatic changes could coexist. These data cannot establish disease modification.

**Next test.** Report baseline PD-CRS by final score availability within each arm, paired mean changes and their SDs, reasons for missing tests and the adjusted between-group contrast with its confidence interval. Compare changes with patient and caregiver ratings of everyday function.

## Question for biomarkers

In longitudinal Parkinson’s cohorts, how strongly does baseline PD-CRS relate to having a one-year score within each GBA1 stratum, using published baseline means by follow-up availability and separating people with dementia where possible?

The trial totals [1–2, Table 2] give a way to measure selection. An external cohort could test whether selection that strong occurs elsewhere. Different stages of disease or testing schedules would limit comparability.

## Sources and checks

1. [PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC12210149/) · Carolina R A Silveira, Kristy K L Coleman, Kathy Borron et al. Ambroxol as a Treatment for Parkinson Disease Dementia: A Randomized Clinical Trial. JAMA Neurology, 2025, 82(8), 797–807. DOI 10.1001/jamaneurol.2025.1687, PMID 40587145, NCT02914366. Primary randomised trial, article-level peer review history unverified. Indexed PubMed Central full text. Abstract, Methods (Participants, Procedures, Primary Efficacy Outcomes, Statistical Analysis), Results (participant flow, Safety and Tolerability paragraphs 1–3, Primary and Secondary Outcomes, Table 2, GCase Activity Levels), Discussion on ADAS-Cog sensitivity, Funding/Support and Conflict of Interest Disclosures.

2. [JAMA Network](https://jamanetwork.com/journals/jamaneurology/fullarticle/2835760) · Silveira et al. [1]. Indexed JAMA Network full text, same trial. Abstract including Trial Registration, Statistical Analysis, Results opening paragraph and Primary and Secondary Outcomes, Table 2 baseline and week 52 PD-CRS, ADAS-Cog-13 and CGIC rows, Safety and Tolerability and GCase Activity Levels. Both HTML versions lack printed page boundaries.

3. [BMC Neurology PDF](https://link.springer.com/content/pdf/10.1186/s12883-019-1252-3.pdf) · C R A Silveira, J MacKinley, K Coleman et al. Ambroxol as a novel disease-modifying treatment for Parkinson’s disease dementia: protocol for a single-centre, randomized, double-blind, placebo-controlled trial. BMC Neurology, 2019, 19(1), 20. DOI 10.1186/s12883-019-1252-3, PMID 30738426, NCT02914366. Published protocol. Springer Nature PDF, p 1 registration, pp 3–4 randomisation, p 5 secondary cognitive measures, p 6 Table 1, p 7 statistical analysis and p 8 Competing interests.

4. [BMC Neurology](https://link.springer.com/article/10.1186/s12883-019-1252-3) · Silveira et al. [3]. Springer Nature article page, article header with peer review reports link and Competing interests. Peer-reviewed protocol, review reports themselves not assessed.

5. [Registry mirror](https://ichgcp.net/clinical-trials-registry/NCT02914366) · Lawson Health Research Institute. Ambroxol as a Treatment for Parkinson’s Disease Dementia. ClinicalTrials.gov, NCT02914366, first posted 26 September 2016, last update posted 28 February 2024 in the ICH GCP mirror. Unpaginated registry, Study Record Dates, Arms and Interventions, Primary Outcome Measures and Secondary Outcome Measures, PD-CRS row. Design record, no journal review.

6. [Scientific Reports PDF via PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13486826/pdf/#page=1) · Ghorban Taghizadeh, Negin Eissazade, Javier Pagonabarraga et al. Minimal clinically important difference for cognitive scales in people with Parkinson’s disease with cognitive impairment. Scientific Reports, 2026, 16(1), article 26025. DOI 10.1038/s41598-026-56514-5, PMID 42251187. Primary measurement study, individual peer review history unverified. Indexed PMC final PDF, p 2 Study design and participants and Interventions, p 3 PD-CRS and MCID calculation, p 4 Results, p 5 Table 3, p 7 Funding and Declarations.

7. [PubMed](https://pubmed.ncbi.nlm.nih.gov/42251187/) · Taghizadeh et al. [6]. Indexed PubMed metadata and abstract only, issue and identifier check.

**Funding and interests.** The Weston Brain Institute funded the trial and reportedly had no role in its conduct or reporting. Disclosures include industry consulting and a pending patent and shareholding related to Zywie Bio [1, Funding/Support, Role of the Funder/Sponsor and Conflict of Interest Disclosures]. The protocol authors declared no competing interests [3, p 8]. The measurement study reported no specific funding or competing interest [6, p 7].

**Audit · 17 December 2026, Europe/Rome.** Main baseline `eaf7bfa29246fc562c1c0076fccd4e9bb5dabc97`. Searched PubMed-indexed records, journals and ClinicalTrials.gov for ambroxol, Parkinson dementia, GBA, NCT02914366, AMBITIOUS, PD-CRS, practice effects, longitudinal change and clinically important differences. Included 10–17 December and older literature. Checked trial ID against [3,5]. Direct registry and API access failed. The mirror documents the design. Registry results, history and unpublished analyses were not used. Indexed article text was available after direct access failures. No printed page for the trial tables could be verified.

Compared both streams, messages, updates and highlights by cohort, endpoint, visit and claim. Earlier work examined ADAS-Cog decline and missing primary scores. This analysis tests selection and dispersion on PD-CRS. Searched the study identifiers and prior clinical source DOIs with correction, erratum, retraction and expression of concern terms. No applicable material notice identified in retrieved results. Coverage is incomplete. Reran the calculations from aggregate data using the variance decomposition and an equivalent correlation formula. No participant records used.

**Italiano** · I punteggi medi del test cognitivo sono aumentati in entrambi i gruppi. Se la media di chi ha completato entrambe le prove fosse rimasta invariata, nel gruppo placebo le sei persone senza valutazione finale avrebbero dovuto avere una media iniziale di 44,50 contro 84,66 per le altre. Lo studio non ha dimostrato un beneficio cognitivo dell’ambroxolo.

**Español** · Las puntuaciones medias de la prueba cognitiva aumentaron en ambos grupos. Si la media de quienes completaron ambas pruebas se hubiera mantenido estable, en el grupo placebo las seis personas sin evaluación final habrían tenido que partir de una media de 44,50 frente a 84,66 en las demás. El ensayo no demostró un beneficio cognitivo del ambroxol.
