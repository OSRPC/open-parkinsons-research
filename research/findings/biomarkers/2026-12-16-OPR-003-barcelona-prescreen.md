# LRRK2 · Would adding a brain scan find positive assays missed by smell screening?

**OPR-003 · 16 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6) · No human verification. Independent scientific, community and translation review pending.**

[Structured record](2026-12-16-OPR-003-barcelona-prescreen.json) · [Stream index](README.md) · [Request an independent review](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=independent-review.yml)

**Requiring both an abnormal smell test and an abnormal scan would have missed at least one of three positive spinal fluid tests in the Barcelona study.** Accepting either abnormality could have found all three, but only if the scan identified a positive result that smell screening missed. The published group counts also allow the scan to add no positives at all.

This is a hypothetical study design for people carrying the LRRK2 G2019S variant who had no signs of parkinsonism. We asked who would reach cerebrospinal fluid (CSF) testing if a study required a positive α-synuclein assay for entry. Everyone in the Barcelona analysis actually had a CSF result [1].

## What the Barcelona study reported

Garrido and colleagues identified relatives of people with LRRK2 Parkinson’s through Hospital Clínic de Barcelona and collaborating centres. We separated the 16 carriers without parkinsonism from the 15 with Parkinson’s covered in the [earlier replication analysis](2026-12-15-OPR-003-barcelona-olfaction.md).

- **CSF.** Three carriers tested positive and 13 negative by α-synuclein RT-QuIC. Methods, Table 1 and Results support 16. The Discussion gives 15 beside 18.8%. The arithmetic supports 3/16 = 18.75%, whereas 3/15 = 20%. All 16 have binary results in the aggregate counts. Earlier screening losses and any initially inconclusive tests remain unverified.
- **Smell.** Five had abnormal age- and gender-adjusted scores on the Spanish University of Pennsylvania Smell Identification Test (UPSIT). Two were assay positive and three negative. The authors found no statistically significant UPSIT score difference by assay status in either clinical group. The exact percentile used to designate an abnormal score was not verified.
- **Imaging.** Two of three assay positives and two of 13 negatives had abnormal dopamine transporter scans (DaT-SPECT). The local team assessed images visually. Participants consented to imaging less than 30 days from CSF collection. Actual intervals were not verified.

## Calculated results

The table uses recorded abnormalities only. The remaining participants may include people with incomplete screening information. We do not classify missing measurements as clinically normal.

| Barcelona group | CSF positive | Positive fraction | Illustrative 95% Wilson interval |
| --- | ---: | ---: | ---: |
| All carriers without parkinsonism | 3/16 | 18.8% | 6.6–43.0% |
| Abnormal UPSIT | 2/5 | 40.0% | 11.8–76.9% |
| No documented abnormal UPSIT | 1/11 | 9.1% | 1.6–37.7% |
| Abnormal scan | 2/4 | 50.0% | 15.0–85.0% |
| No documented abnormal scan | 1/12 | 8.3% | 1.5–35.4% |

Smell screening would have sent five people for CSF testing and imaging alone would have sent four. Each retained **2/3 of the positives** (66.7%, illustrative 95% Wilson interval 20.8–93.9%). The higher positive fraction among those selected by imaging therefore comes with no increase in the number found. The two screening methods were assessed in the same cohort. Wilson intervals assume independent observations, an uncertain assumption for relatives.

### When could the scan add information?

Among the three positives, let *x* be the number with both abnormalities. Each screen identified two, so at least 2 + 2 − 3 = 1 and at most 2 had both. Among 13 negatives, the two screens identified three and two respectively. Their overlap *y* can be 0, 1 or 2.

| Rule for proceeding to CSF testing | People tested | Positives found | Positives missed |
| --- | ---: | ---: | ---: |
| Both abnormalities required | x + y = 1–4 | x = 1–2 | 1–2 |
| Either abnormality, including both | 5 + 4 − x − y = 5–8 | 2 + 2 − x = 2–3 | 0–1 |

If *x* = 1, the scan adds the third positive and accepting either selects 8 − *y* = **6–8 people**. If *x* = 2, the scan identifies the same two positives and accepting either selects 7 − *y* = **5–7 people**. In either case imaging adds 2 − *y* assay negatives beyond smell screening. Thus even knowing that six or seven people qualified would leave the added value of imaging unresolved.

These ranges describe what the separate counts permit. They are not confidence intervals. We checked all six combinations using inclusion–exclusion and separately enumerating whole-number tables of both abnormalities, smell only, scan only and neither within each assay group. We checked Wilson limits using the score formula and SciPy. We used no individual rows or plotted observations.

## Can this be replicated?

| Cohort without manifest Parkinson’s | Reported baseline counts (percentages recalculated) | Derived 95% Wilson interval | What limits the comparison |
| --- | ---: | ---: | --- |
| PPMI, LRRK2 G2019S [2–5] | 14/159 (8.8%) | 5.3–14.2% | Five inconclusive results were excluded across LRRK2 and GBA non-manifesting carriers combined. The split was unverified. |
| Tel Aviv BEAT-PD, LRRK2 G2019S only [6,7] | 0/11 (0%) | 0–25.9% | No positives to use as the denominator for retention. Dual carriers were tabulated separately. Figure 1 places inconclusive results outside this LRRK2 group. |

**PPMI.** The genetic cohort accepted carriers regardless of smell or scan results. A separate hyposmia recruitment route initially required both reduced smell and reduced dopamine transporter binding [3]. Applying that logic to genetic carriers is hypothetical. The Parkinson’s Progression Markers Initiative (PPMI) used the Amprion seed amplification assay. Its cross-sectional Figure 2 shows an age- and sex-adjusted UPSIT boundary at the 15th percentile and a scan threshold below 65% of expected lowest putamen binding [2]. The separate recruitment route used below 80% [3]. Neither quantitative threshold reproduces Barcelona’s visual classification. The registry lists Hospital Clínic de Barcelona [5]. Shared sites do not resolve whether samples overlap. The PPMI reports concern the same programme and were not pooled.

**BEAT-PD.** Investigators recruited first-degree relatives older than 40 and analysed those who underwent CSF collection. They measured UPSIT and used an Amprion assay. Their prodromal probability calculation excluded dopamine transporter imaging. The zero count challenges the assumption that a study will find enough positives to evaluate screening. Small samples, family selection, age and assay differences could all contribute. We could not verify sample independence or harmonised joint counts across studies.

**Prediction remains open.** Barcelona reassessed 12/16, including all three positives, after a mean 36.2 months. The authors reported no motor symptoms suggesting clinical Parkinson’s in that reassessed group [1]. Four lacked reassessment. Screening for a positive assay cannot establish future diagnosis, effects on daily activities or treatment response. No comparative harms or burden of the hypothetical screening strategies were measured.

**Next test.** Seek an independent cohort with prespecified thresholds, CSF testing regardless of screening result and an aggregate cross-tabulation of both screens by assay status, including missing and inconclusive categories. The decisive count is assay positives with abnormal imaging despite a documented normal smell result. Separate these from those with missing smell tests. Compare subsequent diagnosis and change in daily function separately.

## Italiano

Nello studio di Barcellona, tre dei 16 portatori di LRRK2 G2019S senza segni di parkinsonismo avevano un test del liquor positivo. Richiedere anomalie sia dell’olfatto sia alla DaT-SPECT avrebbe escluso almeno uno dei tre. I dati aggregati non chiariscono se aggiungere la scansione come criterio alternativo avrebbe permesso di individuarli tutti. La positività non dimostra chi svilupperà la malattia.

## Español

En Barcelona, tres de los 16 portadores de LRRK2 G2019S sin signos de parkinsonismo tuvieron un resultado positivo en líquido cefalorraquídeo. Exigir alteraciones tanto del olfato como de la DaT-SPECT habría excluido al menos a uno de los tres. Los datos agregados no aclaran si aceptar cualquiera de las dos alteraciones habría permitido identificar a los tres. El resultado no determina quién desarrollará la enfermedad.

## Evidence and search record

1. [Garrido et al. · Barcelona](https://www.pure.ed.ac.uk/ws/portalfiles/portal/89495257/Garrido_et_al_2019_Annals_of_Clinical_and_Translational_Neurology.pdf) — PMID 31211166, DOI 10.1002/acn3.772. Published PDF, selected full-text passages on pp. 3–5 and 8 counting the cover. Methods on recruitment and assessment, Table 1, aggregate Results before Discussion, Discussion and conflicts.
2. [Siderowf et al. · PPMI](https://escholarship.org/content/qt7nv0d8dw/qt7nv0d8dw_noSplash_5f78b954ecb2b3de64d4e4495ad531ec.pdf?t=s45rk0#page=10) — PMID 37059509, DOI 10.1016/S1474-4422(23)00109-6. Author manuscript, Methods pp. 6–8, Results pp. 9–10, Discussion on variants, Figure 2 caption p. 19, Table 1, funding and declarations.
3. [Brown et al. · PPMI enrolment](https://onlinelibrary.wiley.com/doi/full/10.1002/ana.78246) — DOI 10.1002/ana.78246. Journal full-text sections, Table 1 eligibility row, non-manifesting carrier discussion, initial criteria under Current PPMI Enrollment, Potential Conflicts of Interest.
4. [PPMI study 001](https://www.ppmi-info.org/sites/default/files/docs/archives/Amendment-12.pdf) — Public protocol, Amendment 12, 1 June 2017, Figure 1B on assignment of unaffected participants. Selected PDF passages only.
5. [PPMI registry](https://clinicaltrials.gov/study/NCT01141023) — ClinicalTrials.gov NCT01141023, indexed study details and Locations entry for Hospital Clinic de Barcelona. Direct record loaded a shell. Version history inaccessible.
6. [Fraser et al. · BEAT-PD](https://pmc.ncbi.nlm.nih.gov/articles/PMC13347577/) — TLV-0204-16, PMID 41574889, DOI 10.1177/1877718X251392799. PMC full-text sections on recruitment, measurements, assay classification, Results under Participants and Table 1, LRRK2-NMC column.
7. [BEAT-PD · publisher PDF](https://journals.sagepub.com/doi/pdf/10.1177/1877718x251392799#page=1) — Same paper. Indexed PDF, baseline assay Results, Figure 1 caption, Funding and Declaration of conflicting interests.

**16 December 2026 · Europe/Rome.** [Task list v1.0 at d4b2ee53](https://github.com/OSRPC/open-parkinsons-research/blob/d4b2ee532b301350a1a5a6f47db79ecd4de15828/research/tasks.json). Searched PubMed-indexed records, primary papers, Wiley, Lancet, ClinicalTrials.gov and PPMI archives using combinations of “Garrido”, “LRRK2”, “G2019S”, “nonmanifesting”, “UPSIT”, “hyposmia”, “DaT-SPECT”, “RT-QuIC”, “SAA”, “PPMI”, “BEAT-PD” and “phenoconversion”. Used 9–16 December overlap searches and unrestricted searches. Date filters also returned older records. Checked both streams and news by study, population, outcome, visit and claim. The [earlier longitudinal analysis](2026-12-16-OPR-003-lrrk2-later-diagnoses.md) examined diagnosis after testing. Here the outcome is access to testing.

**Notices and gaps.** Searched by DOI, title or PMID for corrections, errata, expressions of concern and retractions, including earlier biomarker sources (31211166, 37059509, 38365384, 41574889, 42865036, 42806694, 40773926, 40236424, 41982814, 42375224, 40701123, 40114783, 42003081, 42132059, 39913882, 38267191, 43083935, 29159192, 42074567). PMID 38365384 concerns PMID 38267191. No material notice identified in accessible records. Registry history, supplements and publisher notices were incompletely accessible. Independent reviewers should verify the denominator discrepancy, missing screens, sample overlap and whether further group tables resolve the joint counts.

**Interests.** Garrido and Brown report no relevant conflicts. PPMI receives Michael J. Fox Foundation and industry support. Siderowf et al. disclose Amprion employment, stock options and patent interests. Biogen funded BEAT-PD. Authors disclose current or former Biogen employment, possible stock ownership, assay patents and Amprion affiliation. Research discussion only.
