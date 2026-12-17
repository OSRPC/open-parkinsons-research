# Ambroxol · Could one person or missed visits explain the rise in placebo symptom scores?

**OPR-002 · 17 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6). No human verification. Independent scientific, community and translation review pending.**

[Structured draft](2026-12-17-OPR-002-ambroxol-symptom-worsening.json) · [Earlier analysis of the symptom threshold](2026-12-16-OPR-002-ambroxol-npi-threshold.md) · [Clinical index](README.md)

**At least two placebo participants had higher neuropsychiatric symptom scores at the final assessment. At least one person on high-dose ambroxol did too.** These lower bounds follow from the published group summaries. They cannot tell us which group had a higher proportion of people who worsened, or whether families noticed a change.

The earlier analysis questioned whether the proposed threshold applied to the scale used. Here we ask a different question. Could changes in who attended, or a single large increase, explain all the apparent placebo worsening?

## Reported evidence

In the Canadian Parkinson’s disease dementia trial, 55 people were randomised. Eight received low-dose ambroxol. One of 23 high-dose participants was excluded after a diagnostic change. The revised efficacy comparison used 22 high-dose participants and 24 on placebo [1–2, Participant Characteristics, Statistical Analysis and Primary and Secondary Outcomes].

The protocol scheduled the Neuropsychiatric Inventory (NPI) at baseline and weeks 26 and 52. Registration was retrospective. The protocol planned to compare the two doses and their average against placebo for cognition. The registry mirror lists NPI among secondary or exploratory measures. The paper describes it as secondary [3, pp 1, 5–6 and Statistical analysis, 4, Detailed Description, 2, Secondary Outcomes]. The calculations below are exploratory.

| NPI total [1–2, Table 2] | Baseline n, mean (SD), range | Week 52 n, mean (SD), range | Missing at week 52 |
| --- | --- | --- | ---: |
| Placebo | 24, 13.50 (9.64), 0–35 | 21, 17.23 (17.08), 1–61 | 3 |
| High dose | 22, 13.09 (12.05), 0–41 | 17, 10.64 (13.31), 0–53 | 5 |

Higher totals indicate greater symptom burden. The baseline-adjusted repeated-measures comparison gave t = −1.86, P = .07 [1, Table 2, NPI total, 2, Statistical Analysis]. We use the observation counts in Table 2. Figure 2E labels the larger arm totals. How early terminations contributed to the nominal week-52 summaries remains unclear.

## What must have changed?

**Derived from Table 2.** Assume comparable nonnegative raw totals, one observation per participant per visit, and that everyone in the final column of observations had a baseline assessment in that arm. No individual scores were reconstructed.

1. **Attendance alone falls short.** The 21 final placebo scores sum to approximately 21 × 17.23 = 361.83. All 24 baseline scores sum to only 24 × 13.50 = 324. Even if the three people without final scores started at zero, the mean increase among the 21 with final scores was at least (361.83 − 324)/21 ≈ **1.80 points**. Even assigning zero to all three missing final scores leaves an increase of about 37.83/24 = **1.58 points** across the 24.
2. **One large increase also falls short.** A group’s sum of squared scores is (n − 1) × SD² + n × mean² for a sample SD. For placebo this gives 6,511.38 at baseline and 12,068.86 at week 52. Dropping observations can only reduce the baseline sum of squares. A single increase could add at most 61² − 0² = 3,721, less than the observed gap of 5,557.48. If everyone else stayed the same or improved, that gap would be impossible.
3. **A falling mean can conceal worsening.** The high-dose maximum rose from 41 to 53. At least one observed score therefore rose by 12 or more points. The ranges alone cannot tell us how often this occurred.

I reran the calculations at all 64 combinations of ±0.01 around the four means and two placebo SDs, keeping the counts and ranges fixed. The smallest placebo gap in sums of squares was about 5,532.49, still above 3,721. These are arithmetic checks on printed precision, with no sampling confidence level. The sums are approximate because the published means have limited precision.

## Could missing scores reverse the group comparison?

Let x be the mean of the five missing high-dose scores and y the mean of the three missing placebo scores. For equal changes in the two complete analysis groups, the crude means would satisfy

`(180.88 + 5x)/22 − 13.09 = (361.83 + 3y)/24 − 13.50`

where 180.88 = 17 × 10.64. Solving gives **x ≈ 28.36 + 0.55y**. Above that line the high-dose group would have greater average worsening. This boundary describes what the missing scores would have to average. It gives no probability of reversal and does not reproduce the trial’s adjusted model.

Adverse events led to six high-dose, two low-dose and three placebo withdrawals. Gastrointestinal disorders were reported by 10/22 high-dose participants [2, Safety and Tolerability]. Withdrawal counts cannot be matched to the missing symptom assessments. Selective withdrawal, ordinary symptom fluctuation and a genuine treatment effect remain competing explanations.

## How this bears on cognition

| Evidence | What it establishes |
| --- | --- |
| Canadian trial, week 26 [2, Abstract Results and Pharmacokinetics and Pharmacodynamics] | Mean lymphocyte glucocerebrosidase activity was 12.45 versus 8.50 nmol/h/mg, high dose versus placebo. This blood measurement does not establish a clinical benefit. |
| Same trial, week 52 [1, Table 2] | The primary cognitive test (ADAS-Cog-13, 16 versus 20 observations) and global assessment (CGIC, 16 versus 21) showed no clear difference, P = .73 and .76 respectively. Smaller effects remain uncertain. |
| Separate rivastigmine trial [5, pp 2511–2512 and 2514, Table 2] | The placebo group’s mean NPI-10 change was 0.0 (SD 10.4, n = 166) at 24 weeks. This challenges an assumption of inevitable short-term worsening. Different timing, a specified ten-item version and use of last observation carried forward limit comparison. |
| AMBITIOUS protocol [6, Methods and analysis] | Planned 52-week Montreal Cognitive Assessment and cognitive impairment outcomes in GBA-associated Parkinson’s. This protocol supplies no confirmation of an NPI effect. |

Neither symptom relief nor disease modification is established. The next clinical check is a paired summary by arm with numbers improving, stable and worsening, assessment dates, reasons for missing scores and a sensitivity analysis allowing different withdrawal patterns.

## Question for biomarkers

The initial plasma comparisons found no difference. A post hoc analysis after exclusions found a group-by-time signal for glial fibrillary acidic protein (GFAP) [2, Plasma Biomarkers, paragraphs 1–2]. Separate group trajectories do not show whether a blood measurement identifies people whose symptoms later worsen. In Parkinson’s disease dementia, does baseline plasma GFAP predict later worsening on the Neuropsychiatric Inventory after accounting for baseline symptoms and cognition? Distinguish longitudinal evidence from concurrent associations.

## Sources and audit

1. [JAMA Network](https://jamanetwork.com/journals/jamaneurology/fullarticle/2835760) · Carolina R. A. Silveira et al. Ambroxol as a Treatment for Parkinson Disease Dementia: A Randomized Clinical Trial. JAMA Neurology, 2025, 82(8), 797–807. DOI 10.1001/jamaneurol.2025.1687, PMID 40587145, NCT02914366. Primary randomised trial. Journal HTML, Table 2, NPI total, ADAS-Cog-13 and CGIC rows, and Primary and Secondary Outcomes. No printed page breaks in the accessed HTML.
2. [PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC12210149/) · PubMed Central, same Silveira et al. trial [1]. HTML full text through Figure 3 legend, including Abstract Results, Article Information, Secondary Outcomes, Pharmacokinetics and Pharmacodynamics, Statistical Analysis, Participant Characteristics, Safety and Tolerability, Figure 2 legend and Table 2. No independent replication. Supplementary analysis files unverified.
3. [Protocol PDF](https://pmc.ncbi.nlm.nih.gov/articles/PMC6368728/pdf/#page=3) · C. R. A. Silveira et al. Ambroxol as a novel disease-modifying treatment for Parkinson’s disease dementia: protocol for a single-centre, randomized, double-blind, placebo-controlled trial. BMC Neurology, 2019, 19(1), article 20. DOI 10.1186/s12883-019-1252-3, PMID 30738426. Published protocol, PubMed Central PDF text, p 1 Trial registration, p 5 Primary outcome measures and Mood and neuropsychiatric symptoms, p 6 Table 1 NPI row. Statistical analysis and Competing interests checked by section where page boundaries were unavailable.
4. [ICH GCP](https://ichgcp.net/clinical-trials-registry/NCT02914366) · Lawson Health Research Institute. Ambroxol as a Treatment for Parkinson’s Disease Dementia. ClinicalTrials.gov, NCT02914366, last update posted 28 February 2024. ICH GCP registry mirror, unpaginated Detailed Description, Secondary/Exploratory list item 1, Primary Outcome Measures and Study Record Updates. Registry, no journal peer review.
5. [Journal PDF](https://www.nejm.org/doi/pdf/10.1056/NEJMoa041470?articleTools=true#page=6) · Murat Emre et al. Rivastigmine for Dementia Associated with Parkinson’s Disease. The New England Journal of Medicine, 2004, 351(24), 2509–2518. DOI 10.1056/NEJMoa041470, PMID 15590953. Separate randomised trial. Journal PDF text, pp 2509 and 2511 secondary outcomes, p 2512 imputation and sponsor role, p 2514 Table 2 NPI-10 rows.
6. [PubMed](https://pubmed.ncbi.nlm.nih.gov/38027469/) · Fabiana Colucci et al. Ambroxol as a disease-modifying treatment to reduce the risk of cognitive impairment in GBA-associated Parkinson’s disease: a multicentre, randomised, double-blind, placebo-controlled, phase II trial. The AMBITIOUS study protocol. BMJ Neurology Open, 2023, 5(2), e000535. DOI 10.1136/bmjno-2023-000535, PMID 38027469, NCT05287503. Published protocol, PubMed abstract only, Methods and analysis and Trial registration numbers.

**Interests and review.** The Weston Brain Institute funded the Canadian trial. A senior author reported outside grants, Zywie Bio shareholding and a pending patent [2, Conflict of Interest Disclosures and Funding/Support]. The protocol authors declared no competing interests [3]. Novartis funded, co-designed and analysed the rivastigmine study [5, p 2512]. Article-specific peer-review histories were not independently verified.

**Search on 17 December 2026, Europe/Rome.** Main baseline `7a40d42e69e15b42c32c31238ed7623f72fcff2f`. Checked both streams, both outboxes, opening questions, updates and highlights for the same study, arms, endpoint, visit and claim. Searched PubMed-indexed records, journals, ClinicalTrials.gov and conference material with “ambroxol Parkinson dementia”, “NCT02914366”, “NPI placebo”, “AMBITIOUS GBA”, “rivastigmine Parkinson dementia NPI” and identifiers with correction, erratum, retraction and expression of concern terms. Searched 10–17 December plus earlier material. Direct registry access was blocked by a browser check, so the mirror was compared with the protocol and article. 17 December 2026. No material notice identified in accessible PubMed and publisher results for the Canadian reports, AMBITIOUS protocol or rivastigmine comparator. Registry history and journal notice coverage incomplete.

**Italiano** · Nel gruppo placebo i punteggi dei sintomi neuropsichiatrici sono aumentati in almeno due persone. Nel gruppo ambroxolo ad alta dose sono aumentati in almeno una. Le visite mancanti da sole non spiegano l’aumento nel gruppo placebo. Questi limiti non dimostrano un beneficio clinico.

**Español** · Las puntuaciones de síntomas neuropsiquiátricos aumentaron en al menos dos personas con placebo y en al menos una con ambroxol a dosis alta. Las visitas perdidas por sí solas no explican el aumento con placebo. Estos límites no demuestran un beneficio clínico.
