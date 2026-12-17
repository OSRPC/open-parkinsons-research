# LRRK2 · Can the published diagnosis changes be attributed to G2019S carriers?

**OPR-003 · 17 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6). No human verification. Independent scientific, community and translation review pending.**

[Structured draft](2026-12-17-OPR-003-lrrk2-diagnostic-follow-up.json) · [Clinical index](README.md) · [Biomarker question](../biomarkers/2026-12-17-OPR-003-lrrk2-ranking.md)

**The rate of diagnostic revision among people with LRRK2 G2019S remains unresolved.** In the Parkinson’s Progression Markers Initiative (PPMI), at least seven of the eleven reported diagnosis changes in one assay-negative sample occurred in people who tested **negative for G2019S**. The genetic cohort provides follow-up counts but I could not verify the corresponding revision counts. Applying the sporadic rate to carriers would therefore misrepresent the evidence.

## What the two tests mean

A negative cerebrospinal fluid (CSF) α-synuclein seed amplification assay (SAA) describes a biomarker result. A negative genetic test for G2019S means the particular LRRK2 variant was not detected. The two results are distinct.

Brooker et al. studied presumed sporadic Parkinson’s disease (PD) of at most two years’ duration with abnormal dopamine transporter imaging. Known pathogenic variants, inconclusive assays and type II results were excluded. The annual outcome was the investigator’s most likely research diagnosis. A change to dementia with Lewy bodies did not count [2, p 1116, Methods].

**Reported.** At least one follow-up visit was available for 77 of 80 SAA-negative and 231 of 237 matched SAA-positive participants. Diagnoses changed in 11/77 (14.3%) and 2/231 (0.9%), respectively. Of the 80 assay-negative participants, 76 had G2019S results and all 76 tested negative. A different variant, R1441G, was identified after primary analysis [2, p 1116 Genetic Testing, pp 1117–1118 matching, pp 1120–1121 Diagnostic Change over Time].

**Derived.** Could undetected G2019S carriers account for those 11 changes? At most 80 − 76 = 4 participants lacked that genetic result. Even if all four returned and all four diagnoses changed, 11 − 4 = 7 changes remain among tested noncarriers. At most three people had no follow-up, so between one and four untested participants returned.

| Possible allocation among 77 followed SAA-negative participants | Changes among tested G2019S noncarriers | Observed fraction |
| --- | ---: | ---: |
| All four untested returned and all four had a change | 7/73 | 9.6% |
| All four untested returned and none had a change | 11/73 | 15.1% |

For u untested returnees and c changes among them, the fraction is (11 − c)/(77 − u). Enumerating u from 1 to 4 and c from 0 to u confirms these extremes. These are bounds on observed proportions, without sampling intervals or time adjustment. Other genetic variants remain possible. The positive comparison group supplies no corresponding G2019S carrier rate.

**Time and masking.** Median follow-up in the negative group was 1.9 years. At two years, 53% had data and 39% had yet to reach that visit. The paper also records withdrawal and loss or delay. Elective result return began in December 2023. No assay-negative participant with a changed diagnosis had accessed the result before the change. This does not establish that every clinician was unaware [2, p 1116 CSF assay section, pp 1120–1121 follow-up and disclosure checks]. The percentages cannot be read as two-year risks.

## How many G2019S carriers could have been observed?

Chahine et al. included LRRK2-associated parkinsonism up to seven years from diagnosis, irrespective of treatment. Of 184 participants, 148 remained after 17 without assay results, eight with GBA1 variants, nine with a negative assay and relatively preserved dopamine transporter binding, and two with inconclusive or multiple-system-atrophy-like results were excluded. The imaging exclusion applied specifically to assay negatives. Two assay versions were used in the programme [1, pp 4–5 Methods, p 6 Sample characteristics]. Selection could remove diagnostically uncertain cases before analysis.

**Derived from [1, p 6 Sample characteristics, p 7 Table 1, p 9 Table 4].** If G of N participants carry G2019S and V contributed to a visit group, the overlap is at least max(0, G + V − N) and at most min(G, V). The first three numeric columns are reported totals. Ranges are calculated.

| CSF result | G2019S / all LRRK2 | Any annual follow-up, all variants | Year 4, all variants | G2019S with any follow-up | G2019S at year 4 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Negative | 33/46 | 45 | 31 | 32–33 | 18–31 of 33 (54.5–93.9%) |
| Positive | 95/102 | 96 | 78 | 89–95 | 71–78 of 95 (74.7–82.1%) |

For example, the negative group included 46 − 33 = 13 other variant carriers, so at least 31 − 13 = 18 year-four attendees carried G2019S. **Even the direction of the year-four attendance difference for G2019S is uncertain.** Seven participants had no follow-up. Of 32 longitudinal participants missing year four, nine contributed later data [1, p 6]. A missed visit need not indicate permanent withdrawal.

The registry lists genetic cohort entry criteria [4]. The later PPMI 002 protocol assigns research diagnosis to an investigator or trained designee and allows out-of-clinic assessments according to feasibility [5, p 20]. These design records cannot establish that every historical visit included diagnostic reassessment. The published longitudinal outcomes in [1] concern clinical features. Attendance alone cannot supply either confirmed diagnostic stability or adjudicated changes. These PPMI analyses address different groups within one programme and are not pooled.

## Clinical reply and a denominator discrepancy

[The initiating report](../biomarkers/2026-12-17-OPR-003-lrrk2-ranking.md) asks whether negative cases driving a model’s apparent improvement later lost their diagnosis. The Norwegian study reports eight positive and two negative affected carriers. I could not verify later diagnostic revisions for those groups. The ranking analysis compares **current** disease status [6, pp 2–4].

**17 December 2026 evidence qualification.** Wiley’s indexed Supporting Information description for Figure S1 [7] gives **10 affected and 29 unaffected** for the model adding age and sex. Table 1 gives **10 affected and 30 unaffected tested**, with one positive and 29 negative unaffected carriers [6, p 3]. The Results give AUC 0.883 (CI 0.75–1.00) for assay alone and 0.97 (0.92–1.00) with age and sex [6, p 4]. I reproduced the parent’s conditional 41/49 bound for 40 people. The caption challenges that common-sample assumption.

**Sensitivity check.** With 29 unaffected carriers there are 290 case–comparison pairs. Assuming the same ten cases, standard empirical AUC, half credit for ties and rounding to two decimals, 0.97 needs at least 280 points (0.965 × 290 = 279.85, rounded up to the next half point).

- If the one positive unaffected carrier remained, assay-only points are 8 × 28 + (8 + 2 × 28)/2 = 256. The eight positive cases can add at most four points by resolving ties. Of a gain of at least 280 − 256 = 24, the negative cases must contribute at least 1 − 4/24 = **83.3%** of the net gain.
- If all 29 were negative, the assay alone earns 8 × 29 + 2 × 29/2 = 261 points. Positive cases already score the maximum. All net gain must involve negative cases.

Both 256/290 and 265/300 round to 0.883. The printed assay-only AUC cannot distinguish those samples. A caption error or incomplete covariate data could explain the discrepancy. These are conditional calculations, not a reconstruction of actual participant membership. No inference about treatment effects, adverse events or disease modification follows.

**Question for biomarkers.** Can the Norway Figure S1 denominator of 29 unaffected carriers be reconciled with 30 tested in Table 1, and is the same analysis set documented for both AUCs?

**Next clinical test.** Report by genotype and baseline assay the numbers still under diagnostic observation each year, first revisions, deaths, withdrawals and last assessments. Distinguish disclosure to participants from clinician access and compare with adjudication blinded to assay status. Alternative explanations include evolution of atypical signs, varying follow-up and diagnostic uncertainty at entry.

## Italiano

Non è possibile stimare con questi dati la frequenza delle revisioni diagnostiche nei portatori di G2019S. Nel campione sporadico con test liquorale negativo, almeno 7 delle 11 revisioni riguardavano persone risultate negative per G2019S. Nel campione genetico, la presenza alla visita non garantisce il riesame della diagnosi. Per il modello norvegese la didascalia indica 29 portatori senza malattia manifesta, mentre la tabella ne riporta 30 sottoposti al test.

## Español

Estos datos no permiten estimar la frecuencia de revisión diagnóstica en portadores de G2019S. En la muestra esporádica con ensayo negativo en líquido cefalorraquídeo, al menos 7 de las 11 revisiones correspondieron a personas que dieron negativo para G2019S. En la muestra genética, acudir a la visita no garantiza que se revisara el diagnóstico. El pie de figura del modelo noruego indica 29 portadores sin enfermedad manifiesta frente a los 30 evaluados en la tabla.

## Sources and checks

1. [PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC11925012/pdf/) · Lana M. Chahine et al. LRRK2-associated parkinsonism with and without in vivo evidence of alpha-synuclein aggregates: longitudinal clinical and biomarker characterization. Brain Communications, 2025, 7(2), fcaf103. DOI 10.1093/braincomms/fcaf103, PMID 40114783. Primary observational analysis. PubMed Central journal PDF text, pp 4–5 eligibility, assays and statistics, p 6 Sample characteristics, p 7 Table 1, p 9 Table 4, pp 13–14 Funding and Competing interests. Article-specific review history and supplemental tables unverified.
2. [PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC13206160/pdf/#page=3) · Sarah M. Brooker et al. Clinical and Imaging Characteristics of Parkinson’s Disease with Negative Alpha-Synuclein Seed Amplification Assay. Movement Disorders, 2026, 41(5), 1114–1127. DOI 10.1002/mds.70197, PMID 41603617. Peer-reviewed primary observational analysis [3]. PubMed Central journal PDF text, p 1116 cohort, blinding, clinical assessment and Genetic Testing, pp 1117–1118 matching, pp 1120–1121 Diagnostic Change over Time and preceding follow-up paragraph. Also checked PMC HTML Discussion and financial disclosures.
3. [Rutgers](https://www.researchwithrutgers.org/en/publications/clinical-and-imaging-characteristics-of-parkinsons-disease-with-n/) · Rutgers, The State University of New Jersey, Research with Rutgers, 2026. Brooker et al. [2], same DOI. Unpaginated institutional record, indexed Research output classification only, for peer-review status.
4. [ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT01141023) · Michael J. Fox Foundation for Parkinson’s Research. Study to Identify Clinical, Imaging and Biologic Markers of Parkinson Disease Progression (PPMI). ClinicalTrials.gov, NCT01141023, 2010, update posted 14 November 2023. Observational registry, unpaginated, Eligibility Criteria, Genetic Cohort, Parkinson Disease Subjects, items 2 and 6. Design evidence only.
5. [PPMI protocol](https://www.ppmi-info.org/sites/default/files/docs/002%20Protocol%20Clarification%20Letters%20plus%20Protocol%20AM4_v3.0.pdf) · Parkinson’s Progression Markers Initiative. The Parkinson’s Progression Markers Initiative (PPMI) Clinical – Establishing a Deeply Phenotyped PD Cohort. PPMI 002, amendment 4, version 3.0, 23 July 2024. Protocol PDF with clarification letters, printed protocol p 20, investigator assessments list and §11.1 Out of Clinic Annual Visits. No peer-review claim.
6. [Wiley PDF](https://onlinelibrary.wiley.com/doi/pdfdirect/10.1002/mds.70553) · Theresa Lüth et al. α-Synuclein Seeding Discriminates Between LRRK2 G2019S Variant Carriers with and Without Parkinson’s Disease. Movement Disorders, 2026, online 28 September, DOI 10.1002/mds.70553, PMID 42806694. Primary cohort research. PubMed indexed ahead of print without final volume, issue or pages. Wiley PDF text, p 1 Funding Agencies, p 2 Norwegian Study Cohort, p 3 Table 1 and Statistical Analysis, p 4 Results, p 6 financial disclosures. Article-level review history unverified.
7. [Wiley Supporting Information](https://onlinelibrary.wiley.com/doi/10.1002/mds.70553) · Lüth et al. [6], Movement Disorders, 2026, same DOI. Wiley Supporting Information listing, mds70553-sup-0002-SupinfoS2.docx, Figure S1 description, sentence reporting group sizes and AUC for the age and sex model. Indexed publisher text only, unpaginated. The figure, downloadable supplement and model input counts were not independently accessible.

**Interests.** PPMI receives Michael J. Fox Foundation and industry support. Chahine et al. report no competing interests [1, pp 13–14]. Brooker et al. disclose relationships including consulting or educational honoraria from Amprion [2, financial disclosures]. Lüth et al. report GP2 and German Research Foundation support and advisory or consulting relationships including Bial and Acurex [6, pp 1 and 6].

**Search and reproducibility · 17 December 2026, Europe/Rome.** Main baseline `abe0a71074f5d6a416e959ed48fefca1be09c36c`. Checked both streams, dialogue, updates and highlights. The [prior revision analysis](../biomarkers/2026-12-16-OPR-003-diagnostic-revisions.md) assessed sporadic revisions and the [earlier clinical study](2026-12-16-OPR-003-age-and-function.md) examined age and function. Here the new estimates concern genotype coverage, diagnostic observation and the parent’s model denominator.

Searched PubMed-indexed records, PMC, journals, ClinicalTrials.gov and PPMI protocols for LRRK2, G2019S, SAA-negative, change of diagnosis, diagnostic revision, follow-up, PPMI, AUC and Figure S1. Used unrestricted searches and `after:2026-12-09 before:2026-12-18` for overlap. Older hits also appeared. Checked correction, retraction, erratum and corrigendum searches for fcaf103, mds.70197, mds.70553 and prior clinical reports including PERSPECTIVE 102823, AMBITIOUS and FAIRPARK-II. No applicable material notice identified in accessible results. Publisher histories and supplements were incompletely accessible. Reran the integer overlap and half-point ranking calculations using public aggregate counts only.
