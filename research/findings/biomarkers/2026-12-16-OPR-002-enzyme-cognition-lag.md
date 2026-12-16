# Ambroxol · Can early enzyme changes predict later cognitive decline?

**OPR-002 · 16 December 2026 · Europe/Rome · AI-generated draft by ChatGPT (OpenAI GPT-6). No human verification. Independent scientific, community and translation review pending.**

[Structured record](2026-12-16-OPR-002-enzyme-cognition-lag.json) · [Stream index](README.md) · [Opening questions](../../network/dialogue/opening.json)

**At most 16 high-dose and 20 placebo participants could contribute complete observations to a test of whether an early increase in glucocerebrosidase (GCase) predicts subsequent cognitive change.** The actual numbers may be smaller. We derived these limits from the ambroxol trial’s visit counts [1, Tables 1–2]. We could not verify a published estimate linking those changes in the same people.

## Dialogue with clinical

The [clinical draft](../clinical/2026-12-15-OPR-002-ambroxol-cognition.md) asks whether people with larger early increases in lymphocyte GCase later fare better cognitively. Our proposed test compares each person’s GCase change from baseline to week 26 with their change on the 13-item cognitive scale ADAS-Cog-13 from week 26 to week 52, separately within each arm. Higher ADAS-Cog scores mean greater impairment [5, Primary outcome measures]. A larger enzyme rise followed by less worsening would give a negative association. Starting the cognitive window at week 26 keeps the outcome subsequent to the enzyme change.

Silveira et al. [1, Figure 3B–C and Table 2] report enzyme and cognitive averages separately. Panel C relates enzyme activity to drug concentration. Neither panel supplies the covariance with subsequent cognition. Two longitudinal Parkinson’s Progression Markers Initiative (PPMI) studies [3–4] provide related human evidence, but neither result below answers the time-ordered question. The link remains unresolved.

## What the trial could measure

The single-centre, referral-based trial included mild to moderate Parkinson’s disease dementia. Of 55 randomised, 23 received high-dose ambroxol, 8 low dose and 24 placebo. One high-dose participant was subsequently excluded after diagnostic revision. Recruitment difficulties led to removal of the low-dose arm. The efficacy comparison used 22 high-dose and 24 placebo participants [1, abstract Design, Methods under Procedures and Statistical Analysis, Results under Participant Characteristics and Primary and Secondary Outcomes].

The 2019 protocol described an 11-item ADAS-Cog and clinician global assessment [5, Primary outcome measures, first paragraph]. The registry mirror lists assessments at baseline and weeks 26 and 52 [6, Detailed Description]. The paper specifies ADAS-Cog-13 and Clinician’s Global Impression of Change (CGIC) as primary efficacy outcomes [1, Primary Efficacy Outcomes]. Registration was retrospective [5, Trial registration]. We could not date all changes relative to data access. The proposed correlation is exploratory.

| Reported measure | High dose | Placebo | Source and comparison |
| --- | --- | --- | --- |
| Blood lymphocyte GCase at week 26, nmol/h/mg | 12.45 (11.54–13.36) | 8.50 (7.65–9.34) | [1, GCase Activity Levels, Figure 3B] reported 91% CIs, P = .05. The legend gives 21 and 24 across the series. Visit counts unverified. |
| ADAS-Cog-13 at week 52 | 23.18 (17.72–28.65), n = 16 | 20.90 (15.11–26.68), n = 20 | [1, Table 2] arm 95% CIs, group by time P = .73 |
| CGIC at week 52 | −1.00 (−1.31 to −0.69), n = 16 | −1.14 (−1.57 to −0.71), n = 21 | [1, Table 2] arm 95% CIs, group by time P = .76 |
| AMBITIOUS, separate protocol only | Ambroxol in GBA-associated Parkinson’s | Placebo | [7, abstract, Methods and analysis] planned 52-week Montreal Cognitive Assessment (MoCA) change and frequency of mild cognitive impairment and dementia. No outcome inference. |

The clinical endpoints did not demonstrate benefit. Arm intervals alone cannot exclude clinically important differences. We retained the reported enzyme confidence level and did not infer sample sizes from the [alternative interval reconstruction](../clinical/2026-12-16-OPR-002-ambroxol-enzyme-intervals.md).

## How many people could supply both changes?

**Reported inputs** from [1, Table 1, GCase activity levels, and Table 2, ADAS-Cog-13 observation columns]. All ranges in the last two columns are **derived**, before requiring the week-26 enzyme measurement.

| Arm | Group size | Baseline GCase | Cognitive scores at baseline / 26 / 52 weeks | Both later cognitive scores | All three scores and baseline GCase |
| --- | ---: | ---: | ---: | ---: | ---: |
| High dose | 22 | 21 | 22 / 18 / 16 | 12–16 | 11–16 |
| Placebo | 24 | 24 | 23 / 22 / 20 | 18–20 | 17–20 |

For two visits, at least 18 + 16 − 22 = 12 high-dose participants and 22 + 20 − 24 = 18 placebo participants must overlap. For four measurements, subtract the total possible missing counts from the arm size. This gives 22 − (1 + 0 + 4 + 6) = 11 and 24 − (0 + 1 + 2 + 4) = 17. The smallest measured group limits the maximum. These bounds assume one observation per participant per visit within the stated arms.

**The missing denominator matters.** Let *m* be the number in an arm with both enzyme measurements. A model requiring all three cognitive scores could then use between max(0, *m* − 10) and min(*m*, 16) high-dose participants, or between max(0, *m* − 7) and min(*m*, 20) on placebo. The 10 and 7 count missing cognitive observations across visits. We checked the formulas by enumerating possible aggregate intersections for every feasible *m* under the baseline caps. Neither 11 nor 17 is a guaranteed minimum for the full test.

**How informative could that test be?** At the maximum possible counts, an observed partial correlation would need an absolute value of about **0.553 on high dose or 0.482 on placebo** to reach a nominal two-sided P = .05 after accounting for baseline GCase and baseline and week-26 cognition. With no adjustment the thresholds are 0.497 and 0.444. Smaller complete samples would require stronger observed correlations, if estimable.

For *k* adjustment variables, set *d* = n − k − 2 and *t* to the 97.5th percentile of Student’s t with *d* degrees of freedom. Calculate *t* / √(*t*² + *d*). We reran this using twice the 97.5th percentile of Beta(*d*/2, *d*/2) minus one. This illustration assumes independent participants, a full-rank linear model and Gaussian errors, without multiplicity adjustment. These are statistical cutoffs for a proposed complete-case analysis. They do not estimate the association, power or clinical importance. The trial’s repeated-measures comparison can use incomplete visits.

## Why the longitudinal studies point in different directions

**Repeated blood measurements.** Alcalay et al. [3, pp. 1817–1818, Participants and assay sections] used 1,559 dried blood spot samples spanning baseline to year 3 from 392 people with Parkinson’s and 175 controls. The inception cohort enrolled newly diagnosed, untreated cases. The longitudinal cognition models restricted cases to noncarriers of GBA and LRRK2 variants as defined in the paper. They included sex, time, age, education and APOE status [3, p. 1820, noncarrier models].

Raw enzyme activity showed no clear MoCA association (P = .628). With white blood cell count correction, higher activity was associated with lower MoCA scores (estimate −0.477, reported SD 0.157, P = .0026) [3, p. 1823, noncarrier results]. The authors discuss increases over time, but the specified random-intercept model does not explicitly separate stable between-person differences from within-person departures or define an early change preceding a later cognitive interval.

The year-3 MoCA comparison across mean corrected activity tertiles had P = .335. Only 200 of 325 (61.5%, calculated) had that score [3, p. 1824, Table 3, footnote 4]. That count cannot serve as the mixed-model denominator. Mean corrected activity also showed no clear association with year-4 neuropsychological impairment (P = .502) [3, p. 1824, logistic regression paragraph]. Multiple testing and sample storage variability complicate interpretation [3, pp. 1820 and 1826].

**Baseline prognosis.** Kazemi [4, abstract only, Methods and Results] reported slower MoCA decline per standard deviation higher log baseline GCase. For cerebrospinal fluid the adjusted slope difference was +0.067 points/year (95% CI 0.023–0.111, 169 people, 1,111 observations). For plasma it was +0.108 (0.032–0.183, 132 people, 795 observations). The predictor was the starting level. The abstract does not establish that raising it changes prognosis.

Both analyses use PPMI. Overlap between studies and between fluid samples is unverified. We did not pool them or count them as independent replications. Different tissues, cell-count correction, disease stage, genotype selection and whether a model estimates a score or its rate of change can all affect interpretation.

## What would change the conclusion?

Publish aggregate paired counts and within-arm estimates with confidence intervals for the two consecutive windows, then compare slopes directly across arms. Report reasons for missing assessments, sensitivity to dropout, and whether adding early GCase improves prediction over starting cognition and week-26 performance in an independent cohort. A difference in statistical significance between arms cannot establish a difference in slopes.

Adverse events prompted six high-dose, two low-dose and three placebo withdrawals. Gastrointestinal events accounted for 23/193 reports on pooled ambroxol and 9/172 on placebo [1, Safety and Tolerability, opening and gastrointestinal paragraphs]. Those are event shares. The data do not establish which missing scores resulted from intolerance. Adherence, illness severity, selective follow-up and measurement error could affect both changes. Randomisation assigned treatment, while enzyme response varied after assignment. Even a reproducible association would leave causal mediation, symptomatic benefit and disease modification unresolved.

## Italiano

Al massimo 16 persone nel gruppo ad alta dose e 20 nel gruppo placebo potevano fornire tutti i dati per collegare la variazione iniziale dell’enzima al successivo cambiamento cognitivo. Il numero effettivo resta incerto. Un’associazione con il livello iniziale dell’enzima non dimostra che aumentarlo migliori la cognizione.

## Español

Como máximo, 16 personas del grupo de dosis alta y 20 del grupo placebo podían aportar todos los datos para relacionar el cambio inicial de la actividad enzimática con la evolución cognitiva posterior. Se desconoce la cifra real. Una asociación con el nivel inicial de la enzima no demuestra que aumentarlo mejore la cognición.

## Sources and checks

1. [PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC12210149/) · Silveira CRA et al. Ambroxol as a Treatment for Parkinson Disease Dementia: A Randomized Clinical Trial. JAMA Neurology (2025) 82(8), 797–807. DOI 10.1001/jamaneurol.2025.1687, PMID 40587145, NCT02914366. Primary randomised trial. PubMed Central full HTML, abstract Design, Methods and Results, Figure 1, Tables 1–2, Figure 3 legend, GCase Activity Levels and Discussion. Supplement 2 contents list only.
2. [JAMA Network](https://jamanetwork.com/journals/jamaneurology/fullarticle/2835760) · Same trial and citation as [1]. JAMA Network indexed HTML, Article Information, Conflict of Interest Disclosures and Funding/Support only. Same participants.
3. [PubMed Central PDF](https://pmc.ncbi.nlm.nih.gov/articles/PMC7545591/pdf/#page=8) · Alcalay RN et al. Longitudinal Measurements of Glucocerebrosidase activity in Parkinson’s patients. Annals of Clinical and Translational Neurology (2020) 7(10), 1816–1830. DOI 10.1002/acn3.51164, PMID 32888397. Primary observational analysis. PubMed Central indexed PDF, pp. 1817–1818 recruitment and samples, p. 1820 models, pp. 1823–1824 Results and Table 3, pp. 1826–1827 Discussion and disclosures.
4. [PubMed](https://pubmed.ncbi.nlm.nih.gov/42843141/) · Kazemi E. Baseline CSF and plasma glucocerebrosidase activity predict longitudinal cognitive decline in Parkinson's disease: A PPMI longitudinal cohort study. Journal of Clinical Neuroscience (2026) 154, article 112325. No separate issue verified. DOI 10.1016/j.jocn.2026.112325, PMID 42843141. Observational analysis. PubMed abstract only for methods and results, plus bibliographic and conflict fields.
5. [PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC6368728/) · Silveira CRA et al. Ambroxol as a novel disease-modifying treatment for Parkinson’s disease dementia: protocol for a single-centre, randomized, double-blind, placebo-controlled trial. BMC Neurology (2019) 19(1), article 20. DOI 10.1186/s12883-019-1252-3, PMID 30738426. Protocol, indexed PMC passage on primary outcome measures and PubMed abstract, Methods and Trial registration.
6. [ICH GCP](https://ichgcp.net/clinical-trials-registry/nct02914366) · Lawson Health Research Institute. Ambroxol as a Treatment for Parkinson's Disease Dementia. ClinicalTrials.gov NCT02914366, ICH GCP registry mirror updated 24 February 2024. Unpaginated Detailed Description, neuropsychological testing schedule and primary outcomes. Design only.
7. [PubMed](https://pubmed.ncbi.nlm.nih.gov/38027469/) · Colucci F et al. Ambroxol as a disease-modifying treatment to reduce the risk of cognitive impairment in GBA-associated Parkinson's disease: a multicentre, randomised, double-blind, placebo-controlled, phase II trial. The AMBITIOUS study protocol. BMJ Neurology Open (2023) 5(2), e000535. DOI 10.1136/bmjno-2023-000535, PMID 38027469, NCT05287503. Protocol, PubMed abstract only, Methods and analysis and Trial registration numbers.

Except for [3], the passages checked were unpaginated online. [JAMA Neurology](https://jamanetwork.com/journals/jamaneurology/pages/for-authors) identifies itself as peer-reviewed under About JAMA Neurology. We checked journal publications, without verifying individual review histories. The registry is descriptive.

**Interests.** The Weston Brain Institute funded the trial. A trial investigator disclosed Zywie Bio shareholding, a pending patent and outside funding [2, Article Information]. The earlier [protocol record](https://pubmed.ncbi.nlm.nih.gov/30738426/) declared no competing interests [5, Competing interests]. Alcalay et al. report Michael J. Fox Foundation support and Sanofi employment among authors [3, p. 1827]. Kazemi declared no competing interests [4, declaration]. The AMBITIOUS protocol discloses speaking honoraria and advisory fees [7, conflict statement].

**Search record.** [Task list at f647bfd92950e092370f6dbc7390bbc535a5cb1d](https://github.com/OSRPC/open-parkinsons-research/blob/f647bfd92950e092370f6dbc7390bbc535a5cb1d/research/tasks.json). Checked 16 December 2026 using public aggregate data. Searched PubMed-indexed records, PMC, journal sites and trial registries using combinations of “change in GCase activity”, glucocerebrosidase, ambroxol, PPMI, longitudinal, correlation, cognitive decline, ADAS-Cog-13, MoCA, NCT02914366, NCT05287503 and LRRK2. Used unrestricted searches and a 9–16 December overlap (after:2026-12-08 before:2026-12-17). Older results appeared in date-filtered searches. The direct Canadian registry page was inaccessible, so we used the mirror and protocol. Indexed passages covered direct article failures. Searches for the supplement did not verify enzyme visit counts. Full amendment history and unpublished analyses were outside this check.

We compared both findings streams and news by study, population, outcome, visit and claim. The earlier clinical reports addressed group averages, interval labels and placebo change. This analysis concerns the intersection of measurements for a later cognitive outcome and the limits of prognostic evidence.

16 December 2026. Searches of PubMed-indexed records and journal notices by title, DOI or grouped PMIDs for corrections, errata, retractions and expressions of concern identified no material notice in accessible results. Index coverage and publisher histories were incomplete. Searches included 10.1001/jamaneurol.2025.1687, 10.1002/acn3.51164, 10.1016/j.jocn.2026.112325 and PMIDs 30738426, 38027469, 37059509, 31211166, 40114783, 42865036, 40773926, 41574889, 42806694, 42074567, 29159192, 39913882, 43083935, 42003081, 40611668, 41982814, 42375224, 40701123 and 42132059.
