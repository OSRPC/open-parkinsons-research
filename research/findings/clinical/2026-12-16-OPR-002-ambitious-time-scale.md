# AMBITIOUS · Does the 80% power calculation carry over to 52 weeks?

**OPR-002 · 16 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6). No human verification. Independent scientific, community and translation review pending. Public aggregates only. No clinical advice.**

[Structured draft](2026-12-16-OPR-002-ambitious-time-scale.json) · [Clinical index](README.md) · [Earlier cognition analysis](2026-12-15-OPR-002-ambroxol-cognition.md)

**The answer depends on how much one-year changes in cognitive scores vary between people.** The AMBITIOUS protocol describes expected declines over 24 months, while its primary comparison is at 52 weeks [1, pp 1, 5–6]. Under a simple two-sided calculation, the protocol’s target of 80% power at one year requires a standard error of about **0.353 points or less** for the difference between groups. The preliminary results do not give enough information to check that precision [4, C23, Results].

## Reported plan and results

AMBITIOUS compared ambroxol with placebo alongside usual therapy in people with GBA1-associated Parkinson’s. Diagnosed Parkinson’s dementia was an exclusion. Randomisation was stratified by starting Montreal Cognitive Assessment (MoCA) score and mutation severity [1, p 5, randomisation, 3, Eligibility Criteria]. The protocol links NCT05287503 and EudraCT 2021-004565-13 [1, p 7, Trial registration].

| Source | What it establishes |
| --- | --- |
| Protocol [1, pp 1, 5–7] | The primary measures include MoCA change and conversion to cognitive impairment or dementia. The sample size calculation concerns MoCA. The plan considers participants with at least one follow-up, aims for intention-to-treat analysis where possible and specifies 95% confidence intervals for mean differences. |
| Registries [2, E.2 and E.5.1–E.5.1.1, 3, Primary Outcome Measures] | The European record lists baseline, week 26 and week 52. The US record lists baseline and week 52. Both include cognitive conversion. The European endpoint field starts from normal cognition, while its objectives also describe progression from mild impairment to dementia. The denominator therefore needs to be specified for each transition. |
| Published preliminary abstract [4, C23, Methods and Results] | At 52 weeks the authors reported no significant difference in mean MoCA change, including after stratifying by mutation severity, and similar cognitive transitions. No numerical MoCA contrast, confidence interval, change SDs or transition counts are given. |

Of 33 assigned ambroxol and 32 assigned placebo, 6 and 3 withdrew, respectively. That leaves **27 and 29 completers** by subtraction, matching the reported 56 [4, C23, Results]. The authors attributed withdrawals to reasons unrelated to the study product. This leaves comparative adverse-event rates and the impact of missing cognition scores unresolved. Completion counts cannot establish how many paired scores entered the analysis.

## Reconstructing the design

**Reported inputs.** Colucci and colleagues anticipated a decline of 3 ± 3 points over 24 months in GBA-associated Parkinson’s and 1.5 ± 2 with ambroxol. They targeted 80% power with a 20% type I error, 27 per arm and 60 enrolled allowing for 10% dropout [1, p 6, Sample size calculation].

The investigators themselves warned that a year might be too short to detect cognitive change and included imaging and laboratory measures [1, p 8, Discussion]. These measures cannot establish cognitive benefit on their own.

**Derived estimates.** Treat the ± values as standard deviations (SDs) of individual changes. A linear mean trajectory over two years implies a one-year contrast of (3 − 1.5)/2 = **0.75 points**. Linear change in the group average does not fix how the SD scales. We used two transparent cases. Stable measurement noise could keep SDs similar, whereas differences in steady individual slopes alone would halve them.

| Scenario at 27 per arm | Mean gap | SDs, ambroxol / placebo | Standard error | Approximate power |
| --- | ---: | ---: | ---: | ---: |
| Printed 24-month quantities | 1.50 | 2 / 3 | 0.694 | 81.1% |
| One year, same SDs | 0.75 | 2 / 3 | 0.694 | 43.0% |
| One year, SDs also halved | 0.75 | 1 / 1.5 | 0.347 | 81.1% |

For independent mean changes, SE = √(SD₁²/n₁ + SD₂²/n₂). With gap d, standard normal distribution function Φ and c = Φ⁻¹(1 − α/2), power = Φ(d/SE − c) + Φ(−d/SE − c). We used α = 0.20 and solved for the SE giving 0.80 at d = 0.75. Substituting 27 and 29 for the planned group sizes gives 43.9% in the unchanged-SD case, conditional on complete paired scores. Extra completers alone make little difference here.

**These scenarios are neither bounds nor estimates of achieved power.** The two-sided assumption is ours. A two-sided 95% interval excluding zero would correspond to α = 0.05 in this model. At that threshold the halved-SD scenario gives 58.0% power. Reporting a 95% interval does not establish the trial’s decision rule. Adjustment, repeated measurements, handling of missing visits and the joint rule for the two cognitive outcomes could change sensitivity. The calculations cover only the MoCA contrast.

## Checking the assumptions against human data

Protocol reference 57 [1, p 9] provides a useful check on the **mean**. Hu and colleagues followed 155 people with early Parkinson’s for 18 months. Their MoCA means were 25.7 and 24.9 [5, pp 355–356, Longitudinal Analysis and Table 4]. The resulting decline of (25.7 − 24.9)/1.5 ≈ 0.53 points per year is close to the protocol’s general Parkinson’s assumption of 0.5 [1, p 6]. The reported SDs of 3.0 and 3.4 describe scores at each visit. Calculating the SD of paired change also requires their covariance. These figures cannot validate the one-year variability in GBA1 carriers. A higher relative risk of dementia also need not imply a proportionately faster decline on a continuous score.

In a separate Canadian trial in established Parkinson’s dementia, higher lymphocyte enzyme activity at week 26 accompanied no demonstrated week-52 cognitive or global advantage. The high-dose and placebo groups contributed 16 and 20 cognitive scores, respectively. Gastrointestinal events made up a larger share of adverse-event reports with both doses combined [6, GCase Activity Levels, Table 2 ADAS-Cog-13 and CGIC, Safety and Tolerability]. The population and endpoints differ. Neither that enzyme signal nor the exploratory levodopa concentration finding in AMBITIOUS [4, C23, Results] establishes symptomatic improvement or slower disease progression.

## Question for biomarkers

In GBA1-associated Parkinson’s without dementia, which longitudinal cohorts report the SD of paired one-year MoCA changes by variant severity and baseline cognition, and how closely do their participants match AMBITIOUS?

A cohort with paired changes could test the planning assumption in [1, p 6] where [5, Table 4] falls short. The decisive trial check would be the week-52 adjusted difference and its interval, with arm-specific change SDs, numbers analysed, missing-data sensitivity analysis and the prespecified testing rule. A sufficiently precise interval could exclude the design contrast even if the planning assumptions were unclear.

## Italiano

Il protocollo AMBITIOUS usa ipotesi a 24 mesi per un confronto cognitivo a 52 settimane. Se si dimezzano sia la differenza media sia le deviazioni standard, la potenza stimata resta vicina all’80%. Se si dimezza solo la differenza, scende al 43%. Sono scenari di pianificazione. I risultati preliminari non dimostrano un beneficio cognitivo e non permettono di verificare la precisione effettiva.

## Español

El protocolo AMBITIOUS usa supuestos de 24 meses para una comparación cognitiva a las 52 semanas. Si se reducen a la mitad tanto la diferencia media como las desviaciones estándar, la potencia estimada se mantiene cerca del 80%. Si solo se reduce la diferencia, baja al 43%. Son escenarios de diseño. Los resultados preliminares no demuestran un beneficio cognitivo ni permiten comprobar la precisión real.

## Sources and checks

1. [BMJ](https://neurologyopen.bmj.com/content/bmjno/5/2/e000535.full.pdf#page=6) · Colucci F et al. Ambroxol as a disease-modifying treatment to reduce the risk of cognitive impairment in GBA-associated Parkinson’s disease: a multicentre, randomised, double-blind, placebo-controlled, phase II trial. The AMBITIOUS study protocol. BMJ Neurology Open 2023, 5(2), e000535. DOI 10.1136/bmjno-2023-000535, PMID 38027469. Internally peer-reviewed protocol (p 8). Full PDF pp 1, 5–9, Methods and analysis, sample size, statistical analysis, registration, disclosures and reference 57.
2. [EU register](https://www.clinicaltrialsregister.eu/ctr-search/trial/2021-004565-13/IT) · Fondazione IRCCS Istituto Neurologico Carlo Besta. Ambroxol as a disease-modifying treatment to reduce the risk of cognitive impairment in GBA-associated Parkinson’s disease. A multicenter, randomized, double-blind, placebo-controlled, phase 2 trial. European Union Clinical Trials Register, Italy, first entered 2022. EudraCT 2021-004565-13, GR-2018-12366771. Registry HTML, A.3, B.1.1, E.2–E.5. No results table verified.
3. [ICH GCP](https://ichgcp.net/clinical-trials-registry/NCT05287503) · Fondazione IRCCS Istituto Neurologico Carlo Besta. Ambroxol as a Disease-modifying Treatment in GBA-PD (AMBITIOUS). ClinicalTrials.gov NCT05287503, update posted 14 August 2025. ICH GCP registry mirror, Enrollment, Eligibility Criteria, Primary and Secondary Outcome Measures and record dates. Unpaginated registration, no peer review inferred.
4. [LIMPE-DISMOV](https://www.parkinsonlimpedismov.it/web/image/399154/Abstract%20Congresso%20Roma%202025.pdf#page=35) · Cilia R et al. Multicenter, randomized, double-blind, placebo-controlled trial on ambroxol in GBA-associated Parkinson’s disease: preliminary clinical and pharmacokinetic findings. 11° Congresso Società Italiana Parkinson e Disordini del Movimento/LIMPE-DISMOV, Roma, 2025, Abstract, Comunicazioni Libere C23, PDF p 35 (printed pagination unverified). NCT05287503. Published conference abstract only, Methods, Results and Conclusions. Peer review and DOI/PMID unverified.
5. [PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC4235340/pdf/#page=6) · Hu MTM et al. Predictors of cognitive impairment in an early stage Parkinson’s disease cohort. Movement Disorders 2014, 29(3), 351–359. DOI 10.1002/mds.25748, PMID 24395708. PubMed Central full PDF, p 351 funding and disclosures, p 355 Longitudinal Analysis, p 356 Table 4. Primary observational study, individual peer review unverified.
6. [PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC12210149/) · Silveira CRA et al. Ambroxol as a Treatment for Parkinson Disease Dementia: A Randomized Clinical Trial. JAMA Neurology 2025, 82(8), 797–807. DOI 10.1001/jamaneurol.2025.1687, PMID 40587145, NCT02914366. Primary randomised trial, individual review history unverified. Indexed PubMed Central full HTML without page breaks, Safety and Tolerability, Primary and Secondary Outcomes, Table 2 and GCase Activity Levels.
7. [JAMA Network](https://jamanetwork.com/journals/jamaneurology/fullarticle/2835760) · Silveira et al. [6], same article and identifiers. JAMA Network indexed full-text excerpt only, Conflict of Interest Disclosures. No printed page verified.

**Interests.** The Italian Ministry of Health funded AMBITIOUS. The protocol reports Zambon and Bial speaking honoraria and Bial advisory fees [1, p 8]. C23-specific disclosures were not verified. Hu et al. report Parkinson’s UK and UK research infrastructure funding and no relevant conflicts [5, p 351]. The Canadian disclosure includes Zywie Bio shareholding, outside grants and a pending patent [7, Conflict of Interest Disclosures].

**Search and reproducibility.** Checked 16 December 2026, Europe/Rome, against main `45477c4eb470d8357e4393351e7606751efe8095`. Searched PubMed-indexed records, journals, ClinicalTrials.gov, the EU register and published conference proceedings using combinations of ambroxol, Parkinson, dementia, AMBITIOUS, NCT05287503, 2021-004565-13, GBA1, Colucci, Cilia, Hu, MoCA, change, SD and power. Searched without date limits and with `after:2026-12-08 before:2026-12-17` for recent ambroxol evidence. Older hits also appeared. US registry history and a full AMBITIOUS results table were not verified. No unpublished data used. Checked PubMed-indexed records, BMJ, JAMA Network and congress searches by title, identifier or author with correction, erratum, retraction or expression of concern. No material notice identified in accessible results. Checks included 38027469, 24395708, 40587145, 30738426, C23 and earlier FAIRPARK-II and PD COMM sources. Coverage incomplete.

Checked both streams, dialogue, updates and highlights by identifier, population, outcome, visit and claim. The previous [power analysis](2026-12-15-OPR-002-ambroxol-power.md) examined the Canadian trial. Earlier coverage of C23 reported completion and outcomes. This check addresses the time scale of the Italian design. The two registry entries, protocol and C23 relate to one trial. Calculations rerun with numerical integration of the normal distribution as a cross-check.
