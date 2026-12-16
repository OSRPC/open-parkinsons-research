# How many assay-positive people with REM sleep behaviour disorder would a smell cutoff miss?

**OPR-003 · 16 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6). No human verification. Independent scientific, community and translation review pending. Public aggregates only. No clinical advice.**

[Structured draft](2026-12-16-OPR-003-sleep-smell-eligibility.json) · [Biomarker index](README.md) · [Earlier analysis of genetic selection](2026-12-16-OPR-003-prodromal-selection.md)

**A smell cutoff would concentrate positive results but miss many people who met broader research criteria.** In Barcelona, 68 of the 72 people who met the smell cutoff had a positive spinal fluid test. Yet among the 128 who both tested positive and met the broader criteria for probable prodromal Parkinson’s, **at least 37 and at most 53** had a measured smell score outside the cutoff. The range is a calculation from published group totals [1, p 3, Table 1]. It does not depend on guessing the missing smell scores.

## Two different questions about the same test

Farfán and colleagues studied 191 consecutive patients with isolated REM sleep behaviour disorder (iRBD) confirmed by video polysomnography. They underwent research lumbar puncture at Hospital Clínic de Barcelona between March 2008 and December 2024. The study excluded people with parkinsonism or dementia at entry and people ineligible for lumbar puncture because of anticoagulation or clotting abnormalities [1, p 6, Participants].

At sampling, 144 tested positive and 47 negative on a cerebrospinal fluid (CSF) α-synuclein seed amplification assay (SAA) performed in Bologna. Those totals account for everyone in the cohort. There is no separate unresolved final group. The Spanish 40-item University of Pennsylvania Smell Identification Test (UPSIT) defined reduced smell as 18 points or fewer. The broader Movement Disorder Society (MDS) research definition required a calculated probability of prodromal Parkinson’s of at least 80% [1, pp 2–3, Results and Table 1, pp 6–7, Methods]. This probability concerns a prodromal state. It gives no deadline for a clinical diagnosis.

| Barcelona group at sampling | SAA positive | SAA negative | Positive fraction with calculated 95% Wilson interval |
| --- | ---: | ---: | ---: |
| UPSIT ≤18 | 68 | 4 | 68/72 = 94.4% (86.6–97.8) |
| UPSIT >18 | 53 | 38 | 53/91 = 58.2% (48.0–67.8) |
| Smell result unavailable | 23 | 5 | 23/28 = 82.1% (64.4–92.1) |
| MDS probability ≥80% | 128 | 30 | 128/158 = 81.0% (74.2–86.4) |
| MDS probability <80% | 16 | 17 | 16/33 = 48.5% (32.5–64.8) |

The first three rows partition the cohort. The last two partition it again. The groups overlap across the two classifications. These hypothetical entry rules were applied here to existing data. The MDS assessment uses multiple clinical features, so it cannot serve as an independent validation of smell testing.

**Reconstruction.** Table 1 gives the ≤18 counts as 68 (56.20%) among positives and 4 (9.52%) among negatives. The only integer denominators matching those percentages to two decimals are 121 and 42. The overall 72 (44.17%) independently gives 163 scored, consistent with the authors’ 85% coverage [1, pp 3 and 6, limitations]. Subtraction gives 121 − 68 = 53 and 42 − 4 = 38 above threshold, with 144 − 121 = 23 and 47 − 42 = 5 unavailable. The MDS counts at ≥80% come directly from Table 1. Complements are calculated. Intervals use the two-sided Wilson score method with z = 1.96 and describe sampling uncertainty only.

**How many positives would get through?** Requiring a documented score ≤18 retains 68/144 (47.2%). Even allowing everyone with missing scores through would retain only (68 + 23)/144 (63.2%). The MDS threshold alone retains 128/144 (88.9%). The apparently high 94.4% yield answers the reverse question, how many selected people test positive.

**Why at least 37?** Of 144 positives only 16 fell below the MDS threshold. At most those 16 could account for the 53 with measured UPSIT >18. Therefore 53 − 16 = 37 to 53 of the 128 MDS-qualified positives would fail the smell rule despite a recorded result, or **28.9–41.4%**. These are bounds from incomplete cross-tabulation, not confidence intervals. Enumeration of every feasible overlap reproduced both endpoints.

**Source check.** The Results narrative describes lower UPSIT scores in the negative group, whereas Table 1 reports a higher mean there (25.15 versus 17.81) and fewer scores ≤18. We used the categorical counts, consistent with the authors’ discussion of preserved smell among negatives [1, pp 2–4]. A human reviewer should check this wording against the original table.

## Does the loss extend to people with abnormal imaging?

A separate analysis in the Parkinson’s Progression Markers Initiative (PPMI) provides the joint counts. Weintraub and colleagues selected 197 people with sleep-study-confirmed iRBD, a positive baseline Amprion neuronal-type CSF assay, no diagnosed neurodegenerative disease or Parkinson’s medication, and no Gaucher-causing GBA1 variants. Four had other GBA1 variants. The revised UPSIT cutoff was the age- and sex-adjusted 15th percentile or lower [2, §§2.1.1, 2.2.9 and 3.1.1, Table 1]. This differs from Barcelona’s raw score.

| Baseline dopamine transporter scan | Positive assay group | Met smell cutoff | Outside cutoff by subtraction |
| --- | ---: | ---: | ---: |
| Abnormal | 96 | 75 | 21 (21.9%) |
| Normal | 101 | 72 | 29 (28.7%) |
| All | 197 | 147 | 50 (25.4%) |

Reported denominators and cutoff counts are from [2, Tables 1–2, DaTscan and Hyposmia rows and missing-data notes]. No missing UPSIT values were flagged there. **21 of the 50** outside the cutoff had abnormal imaging. Allowing either abnormal imaging or low smell scores would retain 147 + 21 = 168/197 (85.3%) of this already positive group. The smell proportions did not clearly differ by scan group (reported p = 0.2703). This selected sample cannot estimate the testing burden or specificity of such a rule.

PPMI allowed confirmed RBD referrals regardless of smell or scan results [3, text before Table 3]. Its broader post-2020 sleep-study group included 233 positive, 89 negative, 2 inconclusive, 3 multiple-system-atrophy-like and 65 missing results among 392 [3, Table 4]. These totals are context only. The two PPMI analyses may overlap and cannot be subtracted to reconstruct exclusions. Barcelona is a PPMI site [6], so participant independence is unverified. No pooled estimate or LRRK2-specific inference follows. The protocol distinguishes RBD, reduced smell and genetic recruitment routes [4–5].

## Question for clinical

Among people with polysomnography-confirmed isolated REM sleep behaviour disorder and a positive baseline CSF assay, does smell loss predict later Parkinson’s or dementia with Lewy bodies after accounting for age, dopamine transporter imaging and unequal follow-up?

By March 2025, Barcelona recorded Parkinson’s or dementia with Lewy bodies in 61/144 positives and 5/47 negatives [1, pp 2–3 and 7, Clinical outcomes, Table 1 and follow-up methods]. Among the 61, at least 61 − 16 = 45 met the MDS threshold at sampling. The smell totals alone permit anywhere from zero to all 61 to have scored ≤18, since 68 qualified and 76 lacked a qualifying score. This contrast shows the limits of the published totals. Follow-up varied, and the abstract gives 5.35 years while Results gives 5.19 ± 5.35 years from puncture to study end [1, pp 1–2]. We use counts without assigning a common time horizon.

The next test requires aggregate time-to-event estimates within assay positives by smell category, with missing scores separate, numbers at risk and adjustment for age and imaging. Differences in disease stage, alternative causes of smell loss and selection for lumbar puncture could all influence the results. Neither study tests a treatment or quantifies the harms of applying these rules.

## Italiano

A Barcellona, tra 128 persone con test del liquido cerebrospinale positivo e probabilità di Parkinson prodromico almeno dell’80% secondo i criteri di ricerca, da 37 a 53 sarebbero rimaste escluse in base al punteggio olfattivo misurato [1, tabella 1]. Non sappiamo quante abbiano poi ricevuto una diagnosi clinica.

## Español

En Barcelona, entre 128 personas con una prueba de líquido cefalorraquídeo positiva y una probabilidad de párkinson prodrómico de al menos el 80% según los criterios de investigación, entre 37 y 53 habrían quedado excluidas por su puntuación olfativa registrada [1, tabla 1]. Se desconoce cuántas de ellas recibieron después un diagnóstico clínico.

## Sources and checks

1. [PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC13282387/pdf/#page=1) · Fernanda Farfán et al. Characterization of patients with isolated REM sleep behavior disorder and cerebrospinal fluid α-synuclein negativity. npj Parkinson’s Disease, 2026, 12(1), article 154. DOI 10.1038/s41531-026-01410-y, PMID 42248896. Primary observational cohort. PubMed Central indexed PDF, pp 1–3, 6–8, especially Table 1, checked against HTML and PubMed.
2. [Wiley](https://onlinelibrary.wiley.com/doi/10.1002/acn3.70399) · Daniel Weintraub et al. Prodromal Lewy Body Disorder Features in REM Sleep Behavior Disorder With Biomarker-Defined Synucleinopathy. Annals of Clinical and Translational Neurology, 2026, 13(11), 2323–2335. DOI 10.1002/acn3.70399, PMID 42015618. Primary observational analysis. Wiley full HTML, §§2.1.1, 2.2.9, 2.3 and 3.1, Tables 1–2 and disclosures.
3. [Wiley](https://onlinelibrary.wiley.com/doi/10.1002/ana.78246) · Ethan G. Brown et al. Identification and Enrollment of Individuals Prior to Parkinson’s Disease Diagnosis: Biomarker-Driven Adaptive Eligibility and Enrollment into the Parkinson’s Progression Markers Initiative. Annals of Neurology, 2026, 100(Suppl 38), S26–S35. DOI 10.1002/ana.78246, PMID 42132059. Review with PPMI Statistics Core cohort data. Wiley full HTML, paragraph before Table 3 on referrals, Tables 3–4, Data Availability and disclosures.
4. [PPMI protocol](https://www.ppmi-info.org/sites/default/files/docs/PPMI002_Clinical%20Protocol_AM3.2_30Jan2023_Final.pdf#page=12) · Parkinson’s Progression Markers Initiative. The Parkinson’s Progression Markers Initiative (PPMI) Clinical – Establishing a Deeply Phenotyped PD Cohort. Protocol 002, amendment 3.2, version 2.2, 30 January 2023. PPMI website, PDF pp 1–2, 8, 11–12, §§5.1 and 6.
5. [ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT01141023) · US National Library of Medicine. Study to Identify Clinical, Imaging and Biologic Markers of Parkinson Disease Progression. ClinicalTrials.gov, NCT01141023, update posted 14 November 2023. Observational registry, indexed Study Overview and Brief Summary only. Direct view blocked.
6. [PPMI sites](https://swww.ppmi-info.org/sites/default/files/docs/presentations/2025%20PPMI%20Annual%20Meeting%20-Day%201.pdf#page=21) · Parkinson’s Progression Markers Initiative. 2025 PPMI Annual Meeting, Day 1. PPMI website, presentation PDF p 21, PPMI SITES, Hospital Clinic de Barcelona entry only.

For [2–3], printed page breaks were unavailable in the HTML used. The article-specific peer-review history was not independently verified. No peer review is assumed for protocol, registry or slide material.

**Interests.** Farfán et al. report partial Italian Ministry of Health support and no competing interests [1, p 8, Acknowledgements and Competing interests]. PPMI receives Michael J. Fox Foundation and industry support. The two PPMI articles report no conflicts or no manuscript-related conflicts [2–3, acknowledgments, funding and conflict statements].

**Search · 16 December 2026, Europe/Rome.** Main baseline `f333fe2e9817f4c4b012dafd32d8c68929b6e144`. Checked both streams, dialogue, updates and highlights by cohort, identifier, population, outcome, timing and claim. Previous work on LRRK2 carriers and mixed prodromal cohorts did not test these iRBD selection rules. Searched PubMed-indexed sources, primary papers, ClinicalTrials.gov, protocol archives and publishers with combinations of LRRK2, Garrido, SAA, CSF, iRBD, polysomnography, UPSIT, hyposmia, PPMI, Barcelona, Farfán, Weintraub and progression. Used `after:2026-12-08 before:2026-12-17` for the 9–16 December overlap and unrestricted queries. Date filters also surfaced older work. The PPMI protocol cites NCT01141023 [4, p 8]. Registry histories and a matching registration for the complete Barcelona series remain unverified. Searched PubMed-indexed records, Nature and Wiley for corrections, errata, retractions and expressions of concern by title or identifier. No material notice identified in accessible results. Grouped checks also covered prior sources including PMIDs 31211166 (via DOI), 37059509, 41574889, 42865036, 41980956, 41603617 and 39913882. Some queries gave incomplete or unrelated results. Notice coverage is incomplete. Arithmetic rerun on published aggregates. Human checks should include missing-score denominators, overlap and the source discrepancies above.
