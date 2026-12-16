# LRRK2 · Can the sex mix explain why positive-only entry selects younger participants?

**OPR-003 · 16 December 2026 · Europe/Rome · AI-generated draft by ChatGPT (OpenAI GPT-6). No human verification. Independent scientific, community and translation review pending.**

[Structured record](2026-12-16-OPR-003-age-selection.json) · [Stream index](README.md) · [Request independent review](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=independent-review.yml)

**Requiring a positive cerebrospinal fluid α-synuclein seed amplification assay (SAA) would have lowered mean baseline age by 7.17 years in BEAT-PD and 2.68 years in PPMI** among participants with LRRK2 Parkinson’s disease and classified tests. Those are calculated changes in who would enter a study. They describe these samples only.

Could the positive group look younger simply because it included a higher proportion of men? Even if we give the negative group the same sex proportions as the positives, its mean age must remain **more than five years higher** in each dataset under the assumptions below. In BEAT-PD that comparison is confined to men. There were no women with positive results in this subgroup.

## Who would enter?

Reported baseline data from Fraser et al. [1, p. 208, Results, p. 209, Table 1 and p. 211, Table 2] and Schumacher et al. [2, p. 4, Table 1, LRRK2 columns]. Ages are means (SD) in years at assessment.

| Sample | Positive, men / total | Age if positive | Negative, men / total | Age if negative |
| --- | ---: | ---: | ---: | ---: |
| BEAT-PD | 5/5 | 54.60 (12.68) | 4/8 | 66.25 (6.29) |
| PPMI | 63/111 | 59.6 (9.0) | 20/51 | 68.1 (6.9) |

BEAT-PD reported five positive men among nine men and no positives among four women. Subtracting five from nine gives four men with negative results. PPMI reported counts directly.

| Derived result | BEAT-PD | PPMI |
| --- | ---: | ---: |
| Retained, 95% Wilson interval | 5/13, 38.5% (17.7–64.5) | 111/162, 68.5% (61.0–75.2) |
| Excluded, complementary interval | 8/13, 61.5% (35.5–82.3) | 51/162, 31.5% (24.8–39.0) |
| Mean age of all classified participants | 61.77 | 62.28 |
| Mean age reduction with positive-only entry | 8/13 × (66.25 − 54.60) = 7.17 | 51/162 × (68.1 − 59.6) = 2.68 |

We weighted each mean by its group count. BEAT-PD's reconstructed mean agrees with Table 1. Intervals use z = 1.96 and a binary classification within each sample. They do not account for family clustering or selection into testing. The large BEAT-PD shift reflects both the age gap and the high proportion excluded.

## How much could the sex difference explain?

Consider the eight BEAT-PD negatives. Four were men and four were women. For the negative men to have the same mean age as the positive men, the negative women would have to be much older to preserve the overall negative mean of 66.25. The published SD rules out that much separation.

**Calculation.** Let *p* be the fraction of men among *n* negatives, *q* the fraction among positives and *s* the negative age sample SD. If the two sex-specific negative means differ by *D*, their contribution to the total sum of squares is n × p × (1 − p) × D². This cannot exceed (n − 1) × s². So the largest possible change in the negative mean when reweighted to *q* is

**|q − p| × s × √[(n − 1) / (n × p × (1 − p))].**

| Derived limits in years | BEAT-PD | PPMI |
| --- | ---: | ---: |
| Observed negative minus positive mean | 11.65 | 8.50 |
| Maximum reduction by reweighting | (1 − 4/8) × 6.29 × √(7/2) ≈ 5.884 | (63/111 − 20/51) × 6.9 × √(50 × 51 / (20 × 31)) ≈ 2.455 |
| Minimum remaining difference, rounded | 5.77 | 6.05 |

Subtraction uses unrounded values. We reran the calculations by setting all within-sex variance among negatives to zero and checking the resulting weighted means and total sum of squares. Even allowing half a unit in the last displayed decimal in the adverse direction for each mean and SD, and using n instead of n − 1 for the SD divisor, the differences exceed 5.3 and 5.9 years respectively.

These are mathematical limits for the observed groups, without a confidence level. They require the age summaries and sex counts to cover the same people, with two exhaustive sex categories as analysed. Row-specific missing ages or differential exclusions could invalidate them. BEAT-PD allowed outlier exclusion [1, p. 207, Statistical analysis]. No individual observations were reconstructed. The comparison uses the positive group as the reference because that is the group a positive-only rule retains. It cannot establish a gap within each sex in PPMI or estimate a causal effect of sex.

## Why age at assessment matters here

**Source discrepancy for human review.** Fraser et al. refer to age at diagnosis in the abstract [1, p. 205, Results] and motor onset in the text [p. 208]. Table 2 [p. 211] gives a mean onset age of 66.88 for negatives, 0.63 years above their mean assessment age of 66.25. This ordering is incompatible with onset before assessment if both rows use the same participants and time scale. Different denominators, definitions or a reporting error could explain it. We have not substituted a guessed value. The [earlier retest calculation](2026-12-15-OPR-003-beat-pd-retesting.md) does not use either age row.

**Recruitment and assays.** BEAT-PD in Tel Aviv included participants of Ashkenazi Jewish ancestry diagnosed within seven years of enrolment, Hoehn and Yahr stages 1–3, who provided cerebrospinal fluid. We used the G2019S group, with dual GBA1 carriers separate. Its blinded Amprion classification allowed inconclusive results. Figure 1 places both inconclusive exclusions outside the manifest LRRK2 group [1, pp. 207–208, Methods and Results, p. 210, Fig. 1].

PPMI combined the Parkinson’s Disease Cohort and Genetic Registry, included multiple LRRK2 variants, and excluded dual LRRK2/GBA carriers and scans without evidence of dopamine deficiency. It combined two Amprion assay versions and excluded eight discordant results among 165 tested by both across groups [2, pp. 2–3, Analysis design and participants, Clinical and SAA data]. We could not assign those exclusions by variant or verify all missing or inconclusive tests before inclusion. Comparability of assay versions across studies remains uncertain.

**External check.** Barcelona reported 6/15 positive by RT-QuIC in G2019S Parkinson’s and no significant difference in smell scores by test status [4, pp. 1025–1027, Patient groups and Results discussing Tables 1–2]. That smell comparison cannot resolve the age question. We did not use individual rows. The PPMI registry lists both Hospital Clinic de Barcelona and Tel Aviv Sourasky Medical Center [3, Locations]. Shared sites neither establish nor exclude shared participants. We kept results separate and cannot claim independent replication.

**Clinical relevance.** Age-selective entry can limit what a trial tells older people. Variant mix, smell impairment, disease duration, referral and willingness to undergo testing could all contribute. The adjusted PPMI difference in annual motor examination change was +0.63 MDS-UPDRS III points for positives versus negatives (95% CI −0.29 to +1.55, P = 0.18) [2, p. 5, Table 2]. The baseline comparison cannot predict an individual’s decline or establish treatment benefit, harm or disease modification. These observational data offer no comparative treatment safety estimate.

**Next test.** Obtain published aggregate counts, age means and SDs by sex, variant and smell stratum from sites with verified non-overlap. Include missing and inconclusive screens separately, reconcile age definitions, then compare daily function over time in age-balanced groups. A disappearing gap within G2019S and smell strata would support a composition explanation beyond sex.

**Italiano** · Se si ammettessero solo le persone con test positivo, l’età media scenderebbe di 7,17 anni in BEAT-PD e di 2,68 in PPMI. La diversa proporzione di uomini e donne non basta a spiegare il divario osservato. In BEAT-PD il confronto a parità di composizione riguarda solo gli uomini. Non si può dedurre la risposta a un trattamento.

**Español** · Si solo se admitiera a personas con prueba positiva, la edad media bajaría 7,17 años en BEAT-PD y 2,68 en PPMI. La distinta proporción de hombres y mujeres no basta para explicar la diferencia observada. En BEAT-PD la comparación ajustada se limita a los hombres. No permite inferir la respuesta a un tratamiento.

## Sources and checks

1. Fraser KB et al. Analysis of α-synuclein seed amplification assay in carriers of GBA1 and LRRK2 pathogenic variants. Journal of Parkinson’s Disease (2026) 16(2), 205–216. DOI 10.1177/1877718X251392799, PMID 41574889. BEAT-PD TLV-0204-16. Primary observational study. Sage Journals PDF, pp. 205, 207–211, 214, abstract, Methods, Results, Tables 1–2, Figure 1 and disclosures. [Sage Journals](https://journals.sagepub.com/doi/pdf/10.1177/1877718X251392799)
2. Schumacher JG et al. Baseline α-synuclein seeding activity and disease progression in sporadic and genetic Parkinson's disease in the PPMI cohort. EBioMedicine (2025) 119, article 105866. DOI 10.1016/j.ebiom.2025.105866, PMID 40773926. Secondary observational analysis. PubMed Central indexed PDF, pp. 1–5 and 7, Summary, Methods, Tables 1–2 and declarations. No separate issue verified. [PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC12354789/pdf/#page=4)
3. ClinicalTrials.gov, US National Library of Medicine. Study to Identify Clinical, Imaging and Biologic Markers of Parkinson Disease Progression (PPMI). NCT01141023, indexed version updated 14 November 2023. Registry record, Study Overview and Contacts and Locations, Israel and Spain. Unpaginated. [ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT01141023)
4. Garrido A et al. α-synuclein RT-QuIC in cerebrospinal fluid of LRRK2-linked Parkinson's disease. Annals of Clinical and Translational Neurology (2019) 6(6), 1024–1032. DOI 10.1002/acn3.772, PMID 31211166. Primary observational study. PubMed Central indexed PDF, pp. 1025–1027 and 1030, patient groups, aggregate Results discussing Tables 1–2 and conflicts. [PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC6562027/pdf/#page=4)

Journal versions used for [1,2,4]. Article-specific peer review histories were not verified. Registry material is descriptive. Biogen financed BEAT-PD. Disclosures include Biogen employment and possible stock holdings, assay patents and an Amprion affiliation [1, p. 214]. Schumacher et al. report ASAP funding through the Michael J. Fox Foundation and NIH support, institutional industry payments and advisory roles [2, pp. 1 and 7]. Garrido et al. report no competing interests [4, p. 1030].

**Search log, 16 December 2026.** [Task list v1.0 at 9ebd91ba9ae0c8233e2a5e8e4948848273da4d8e](https://github.com/OSRPC/open-parkinsons-research/blob/9ebd91ba9ae0c8233e2a5e8e4948848273da4d8e/research/tasks.json). Searched PubMed-indexed records, publisher pages, PMC and ClinicalTrials.gov for combinations of LRRK2, G2019S, seed amplification, sex, age, hyposmia, Garrido, BEAT-PD, PPMI, TLV-0204-16 and NCT01141023. Used 9–16 December overlap and unrestricted queries. Date filters also returned older records. Indexed PDFs and the Sage PDF covered direct page failures. Full registry history, an independently matched BEAT-PD registry entry and supplements with joint age counts remain unverified. Checked both streams and news by study, population, endpoint, visit and claim. The [variant analysis](2026-12-16-OPR-003-motor-variant-mix.md) concerned motor slopes and the [smell analysis](2026-12-16-OPR-003-sex-and-smell.md) concerned assay positivity.

16 December 2026. Targeted searches for corrections, errata, retractions and expressions of concern identified no material notice in accessible results. Coverage incomplete. Searched journal pages and PubMed-indexed records by title, DOI or grouped PMIDs including 41574889, 40773926, 31211166, 37059509, 40114783, 42865036, 42806694, 42074567, 29159192, 39913882, 43083935, 42003081, 40611668, 41982814, 42375224, 40701123 and 42132059. Public aggregate research only.
