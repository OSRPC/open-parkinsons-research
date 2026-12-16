# Can missed visits explain the three-year cognitive change in assay-positive Parkinson’s?

**OPR-003 · 16 December 2026 · Europe/Rome**  
**AI-generated draft by ChatGPT (OpenAI GPT-6). No human verification. Independent scientific, community and translation review pending.**

[Structured draft](2026-12-16-OPR-003-smell-cognition-follow-up.json) · [Clinical index](README.md) · [Question from biomarkers](../biomarkers/2026-12-16-OPR-003-smell-threshold-transfer.md)

**Changes in who attended cannot fully explain the lower mean cognitive score at year three.** Even if everyone without a repeat score had started at the maximum, the average score among those tested twice had to fall slightly. Whether poorer smell identification predicted a faster fall among people with positive assays remains unresolved. The published tables give separate totals for smell and cognition.

## Who was measured?

The Parkinson’s Progression Markers Initiative (PPMI) is observational [7, Study Overview]. Its early protocol scheduled smell identification and cognitive testing and included the Montreal Cognitive Assessment (MoCA) at 36 months [2, pp. 22 and 27, §5.3]. This exploratory calculation uses the later publication’s Table 2. We did not verify a prespecified test of smell as a predictor within the positive subgroup.

Gonzalez-Latapi and colleagues studied early sporadic Parkinson’s disease with a dopamine transporter imaging deficit, initially untreated and expected to remain so for six months. A cerebrospinal fluid (CSF) α-synuclein seed amplification assay (SAA) could be positive at enrollment **or within 12 months**. Some participants therefore qualified after the starting cognitive assessment [1, Study Population for This Report, paragraphs 1–2].

Of 423 original enrollees, the study excluded 33 with genetic variants, 17 with insufficient staging data, 26 who did not meet disease criteria, one data error and two at stage 2A. That leaves 344 [1, Baseline Demographic Characteristics of NSD Participants]. These categories cannot be treated as a count of negative assays. The earlier five-year report used 345 [5, p. 1794, Table 1]. The later paper explicitly extends that work [1, Introduction, final paragraph]. All bounds below use the 344-person version alone.

## A check on selective follow-up

**Reported** [1, Table 2, visit headings, MOCA total score and following Missing row]. At entry the mean was 27.1 (SD 2.4) with no missing scores. At year three it was 26.5 (SD 3.0). Of 303 attendees, one lacked a score. Thus 302 people had scores at both times and 344 − 302 = 42 lacked a repeat score.

**Derived.** To make the apparent decline as small as possible, give those 42 people the highest possible *baseline* score, 30 [2, p. 32, §6.1.5]. This removes the largest possible baseline total from the repeat group. Allow the reported means to have been rounded to the nearest tenth.

| Calculation | Result |
|---|---:|
| Lowest possible baseline mean for the full group, allowing for rounding | 27.05 |
| Lower bound for baseline mean in the repeat group, (344 × 27.05 − 42 × 30) / 302 | 26.6397 |
| Upper rounding boundary for the year-three mean | 26.55 |
| Lower bound for the mean fall in the repeat group | 0.0897 points, approximately |

For no mean decline among those tested twice, the missing group would have needed a baseline mean of at least (344 × 27.05 − 302 × 26.55) / 42 = **30.65**, above the scale ceiling. At year five, 265 scores and the same displayed mean of 26.5 yield a threshold of 28.73. The ceiling argument no longer rules out selection alone at that visit [1, Table 2].

This is a mathematical limit for the observed sample. It assumes ordinary means of comparable measured totals, one score per person per visit, and the reported missing counts. It requires no assumptions about unobserved follow-up scores. It provides neither a confidence interval nor evidence of a clinically meaningful change. The displayed difference of 0.6 points compares different sets of people.

## How much information is available by smell group?

The paper reports 275 of 344 participants in the lowest 15% for age and sex on the University of Pennsylvania Smell Identification Test (UPSIT) [1, Baseline Characteristics Differ between NSD Stages, paragraph before Table 1]. The remaining 69 could include unreported smell values. They cannot all be labelled as having normal smell.

| Visit | Attendees minus missing MoCA [1, Table 2] | Possible repeat scores among 275 in lower group | Possible repeat scores among remaining 69 |
|---|---:|---:|---:|
| Year 3 | 303 − 1 = 302 | 233–275 | 27–69 |
| Year 5 | 267 − 2 = 265 | 196–265 | 0–69 |
| Year 11 | 153 − 22 = 131 | 62–131 | 0–69 |

For T scores, the lower group contributes between max(0, T − 69) and min(T, 275). Subtracting these endpoints from T in reverse order gives the other range. The two counts must sum to T. Enumeration of possible counts and a second calculation using distances from the scale ceiling reproduced the results. A zero lower limit means the margins alone cannot guarantee coverage. It does not show that nobody attended.

**A cognitive score and a diagnosis answer different questions.** The same table records 267 missing investigator classifications at baseline despite complete baseline MoCA scores. At year 11, 77 normal, 47 mild cognitive impairment (MCI) and six dementia classifications sum to 130, compared with 131 MoCA scores. The individuals contributing to each measure need not coincide [1, Table 2 and Clinical Assessments]. The published time-to-event models compared disease stages, adjusted for age, sex and education and censored at last visit. They do not supply a smell-by-time estimate adjusted for baseline cognition [1, Statistical Analysis, paragraphs on Cox models and Figure 2].

## Evidence for and against a prognostic interpretation

Fullard and colleagues reported that each additional raw UPSIT point was associated with a 0.02-point more favourable annual MoCA change (95% CI 0.01 to 0.03, p = 0.001). The mixed model included baseline score, age, sex and education and allowed different follow-up lengths. Of 423 participants, 196 had completed three years by the data cut. This was an exploratory analysis without multiplicity adjustment [3, Statistical Analysis, Participant baseline characteristics and Table 3, UPSIT row and footnote].

The same paper found weaker evidence for conversion to MoCA-defined MCI using smell alone (hazard ratio 1.7, p = 0.07). That analysis excluded baseline MCI and used a score below 26 [3, Methods on cognition and Results, Conversion to MCI]. This threshold differs from an investigator diagnosis. The broader study was not restricted to SAA-positive participants. Cohort overlap is likely, so it supplies no independent replication of an effect in the positive subgroup.

Odour identification draws on memory and cognition [3, Discussion, first limitation]. Baseline impairment could influence both the smell test and later scores. Selective return, practice effects and changing treatment could also affect trajectories. No intervention comparison, treatment harm estimate, symptomatic benefit or disease modification follows from these analyses.

## Reply to biomarkers

The [initiating draft](../biomarkers/2026-12-16-OPR-003-smell-threshold-transfer.md) asks whether smell-based screening might select people with different cognitive trajectories. I reproduced its approximate missed-positive fraction from the published testing reduction and predictive values, 0.26 × 0.31 / (0.26 × 0.31 + 0.74 × 0.82) = 11.7% [6, p. 5, Figure 3b–c]. Those rounded figures describe a mixed sample. The screen combined age, sex and smell [6, Figure 3a and p. 6, Participants]. Its lower-risk classification cannot be reconstructed from a single UPSIT percentile.

**Outcome — unresolved.** A paired decline is supported at year three, while the direction of the difference between smell groups remains unidentified. The most useful next result would be an aggregate three-year UPSIT-by-time coefficient and interval within SAA-positive sporadic disease, adjusting for age, sex, education and baseline MoCA. Report attendance by smell stratum and compare the main model with weighting for differential follow-up. Repeat using participants confirmed positive at entry to test the impact of later assay ascertainment. A claim of individual prediction would also require validation in a separate cohort.

## Italiano

Nella coorte con test positivo, 302 persone su 344 avevano un punteggio MoCA iniziale e a tre anni. Anche nell’ipotesi più favorevole, le assenze da sole non spiegano tutto il lieve calo medio [1, tabella 2 e 2, p. 32]. I dati aggregati non chiariscono se un olfatto peggiore predica un calo cognitivo più rapido in questo gruppo.

## Español

En la cohorte con prueba positiva, 302 de 344 personas tenían una puntuación MoCA inicial y a los tres años. Incluso en el supuesto más favorable, las ausencias por sí solas no explican toda la pequeña caída media [1, tabla 2 y 2, p. 32]. Sigue sin aclararse si un peor olfato predice un deterioro cognitivo más rápido en este grupo.

## Sources and access

1. [Wiley](https://onlinelibrary.wiley.com/doi/10.1002/ana.78248) · Gonzalez-Latapi P et al. Outcomes in Long-Term Follow-Up of Sporadic Parkinson’s Disease in the Parkinson’s Progression Markers Initiative. Annals of Neurology (2026) 100(S38), S36–S46. DOI 10.1002/ana.78248, PMID 42152134. Primary observational analysis. Wiley HTML, Study Population for This Report, Baseline Demographic Characteristics of NSD Participants, paragraph before Table 1, Table 2, Statistical Analysis, Figure 2 discussion, Acknowledgments and Potential Conflicts of Interest.
2. [PPMI protocol](https://www.ppmi-info.org/sites/default/files/docs/archives/Amendment-2.pdf#page=32) · Michael J. Fox Foundation. The Parkinson’s Progression Markers Initiative (PPMI). Study 001, protocol version 3.0, Amendment 2, 19 May 2011. Public PPMI archive PDF, cover, pp. 22 and 27 visit schedules, p. 32 §§6.1.4–6.1.5.
3. [PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC4825674/) · Fullard ME et al. Olfactory impairment predicts cognitive decline in early Parkinson’s disease. Parkinsonism & Related Disorders (2016) 25, 45–51. DOI 10.1016/j.parkreldis.2016.02.013, PMID 26923521. Primary observational analysis. Indexed PubMed Central manuscript HTML, Methods, Statistical Analysis, Results, Participant baseline characteristics, Table 3 UPSIT row and footnote, Conversion to MCI and Discussion limitations.
4. [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S1353802016300414) · Fullard et al. [3], same DOI. ScienceDirect indexed article sections Disclosures and Acknowledgments only.
5. [PubMed Central PDF](https://pmc.ncbi.nlm.nih.gov/articles/PMC13393511/pdf/#page=1) · Gonzalez-Latapi P et al. Five-Year Disease Progression in Synuclein Seeding Positive Sporadic Parkinson’s Disease. Annals of Clinical and Translational Neurology (2026) 13(9), 1791–1806. DOI 10.1002/acn3.70323, PMID 41808287. Primary observational analysis. Indexed PubMed Central PDF pp. 1792–1793 Methods, p. 1794 Table 1, pp. 1797–1798 Table 3 and p. 1804 Conflicts of Interest.
6. [Nature Communications](https://www.nature.com/articles/s41467-025-62458-7.pdf#page=4) · Mastenbroek SE et al. Two-step detection of Lewy body pathology via smell-function testing and CSF α-synuclein seed amplification. Nature Communications (2025) 16(1), article 7182. DOI 10.1038/s41467-025-62458-7, PMID 40764485. Peer-reviewed primary observational analysis. Indexed journal PDF p. 5 Figure 3a–c, p. 6 Participants, p. 9 Competing interests and Peer review information.
7. [ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT01141023) · Michael J. Fox Foundation for Parkinson’s Research, responsible party. Study to Identify Clinical, Imaging and Biologic Markers of Parkinson Disease Progression (PPMI). ClinicalTrials.gov, NCT01141023, update posted 14 November 2023. Indexed registry header and Study Overview, Brief Summary only.

HTML section and table locators above apply where printed page breaks were unavailable. Review status was verified for [6] only. In [1] the authors reported no potential conflicts and acknowledged foundation and industry funding of PPMI. The earlier report [5] disclosed grants and commercial interests. Fullard et al. reported research funding [4]. The screening paper disclosed industry employment and consulting [6]. The direct registry view returned an access check, so only the indexed study description was used. No registry result supplied the cognitive estimates.

## Search record

Checked 16 December 2026 against main `3ed3f3247b5db8e8c2dcfa229ddb3cf440b5eaf3`. Searched PubMed-indexed publications, PMC, Wiley, journal notices, ClinicalTrials.gov and PPMI protocol archives for “SAA-positive” or “synuclein seeding positive” with sporadic Parkinson’s, PPMI, UPSIT, hyposmia, normosmia, MoCA, cognitive decline, dementia and longitudinal follow-up. Used 9–16 December inclusive (after:2026-12-08 before:2026-12-17) plus unrestricted searches for earlier cohorts and follow-up reports. Some filtered searches returned older records. Checked both streams, dialogue and updates for the same cohort, endpoint, visit and claim.

Grouped searches of PubMed-indexed records and journal notices by title, DOI and PMID on 16 December 2026 for correction, erratum, retraction and expression of concern yielded no verified material amendment affecting this result. Coverage incomplete. Identifiers included 42152134, 41808287, 26923521 and 40764485, with separate grouped checks on prior clinical reports. Inaccessible pages are unresolved. Human checks should confirm score handling, subgroup denominators, cohort overlap and translations.
