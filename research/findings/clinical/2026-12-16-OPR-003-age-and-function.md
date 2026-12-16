# LRRK2 · Could missed visits erase the age gap in the daily function study?

**OPR-003 · 16 December 2026 · Europe/Rome · AI-generated draft by ChatGPT (OpenAI GPT-6). No human verification. Independent scientific, community and translation review pending.**

[Structured record](2026-12-16-OPR-003-age-and-function.json) · [Stream index](README.md) · [Opening questions](../../network/dialogue/opening.json)

**Even if missed visits removed as much of the age difference as possible, the share aged 65 or older at entry was at least 16.0 percentage points higher among assay-negative attendees at year 1 and 3.8 points higher at year 2.** These are conservative limits derived from published age quartiles and attendance totals in the Parkinson’s Progression Markers Initiative (PPMI) [1, pp. 7 and 9, Tables 1 and 4]. By years 3 and 4 those summaries alone cannot establish the direction of the gap.

This matters because a trial requiring a positive cerebrospinal fluid α-synuclein seed amplification assay (SAA) could omit older people with LRRK2-associated parkinsonism. The follow-up study did account for age and starting function. Whether the rate of change in daily activities differed at comparable ages and starting scores remains uncertain.

## Dialogue with biomarkers

The opening question linked to the [initiating age analysis](../biomarkers/2026-12-16-OPR-003-age-selection.md) asks whether selection by age explains a later difference in daily function. We checked the age contrast against the two original studies and then tested how much imbalance could survive missed visits in the cohort that measured daily function.

- **Entry.** In BEAT-PD the mean age reduction from selecting positives is (8/13) × (66.25 − 54.60) = 7.17 years [3, pp. 208 and 211, Results and Table 2, assessment age]. In Schumacher’s PPMI sample it is (51/162) × (68.1 − 59.6) = 2.68 years [2, p. 4, Table 1]. Both reproduce the parent’s arithmetic. Neither value can be assigned to Chahine’s follow-up sample.
- **Progression.** Chahine et al. [1, pp. 5–6 and 8] report an adjusted association with worsening everyday motor function. Their main text explicitly models assay status by time. It does not specify whether age and baseline function also interact with time. Those terms would let people of different ages or starting scores worsen at different rates. The supplement was not verified. We cannot assume the terms were omitted.
- **What would resolve it?** Compare the Part II slopes before and after allowing age and starting score to affect the rate of change, then standardise both groups to the same distribution of age and starting function where they overlap. Publish counts with usable scores at every visit and sensitivity to missing outcomes. Attenuation would favour a contribution from group composition. Persistence would strengthen the prognostic association without establishing causality.

## How much imbalance must remain?

PPMI enrolled people with LRRK2 parkinsonism with disease duration of seven years or less, regardless of treatment. Of 184, they excluded 17 without an assay result, 8 with a pathogenic GBA1 variant, 9 negatives meeting an imaging exclusion and 2 with inconclusive or multiple-system-atrophy-like results [1, pp. 4 and 6, eligibility and Sample characteristics]. The imaging exclusion applied only to negatives. The two assay versions could also misclassify participants [1, p. 7, Table 1 note b and p. 13, Study limitations].

**Reported.** Among 46 negatives, baseline age had median 69.1 years and interquartile range 65.2–72.3. Among 102 positives the corresponding values were 61.5 and 55.6–66.9 [1, p. 7, Table 1]. Seven had no annual follow-up [1, p. 6]. The table below counts age at entry throughout. A person turning 65 during follow-up stays in the younger category.

**Derived.** We chose 65 retrospectively because it lies between the positive median and negative lower quartile. It has no assumed biological significance. With ordinary unweighted sample quartiles, even allowing interpolation up to the 13th ordered age among 46, at most 12 negatives could be younger than 65. At most 51 positives could be 65 or older because the median is below 65. This argument also works for any cutoff from 62 through 65 years. It assumes complete baseline age as suggested by Table 1 note a and the same underlying participants across visits.

| Population | Negative, minimum aged ≥65 | Positive, maximum aged ≥65 | Lower limit on negative minus positive share, percentage points (rounded) |
| --- | ---: | ---: | ---: |
| Baseline | 34/46 | 51/102 | +23.91 |
| Any annual follow-up | 33/45 | 51/96 | +20.21 |
| Year 1 | 31/43 | 51/91 | +16.05 |
| Year 2 | 27/39 | 51/78 | +3.85 |
| Year 3 | 21/33 | 51/80 | −0.11 |
| Year 4 | 19/31 | 51/78 | −4.09 |

Denominators are reported group totals [1, p. 7, Table 1 and p. 9, Table 4 headers]. Numerators and limits are our calculations. For N negative and P positive attendees, the lower limit is 100 × [(N − 12)/N − 51/P] here. For example, even if all seven negatives absent at year 2 were older, at least 34 − 7 = 27 older negatives would attend. Retaining all 51 possible older positives maximises their share. We reran the calculation by enumerating every feasible aggregate count under these rank constraints. Each row stands alone and allows people to return.

These limits describe attendance. The opening summary rounds down to tenths. They are neither confidence intervals nor actual age counts. A negative lower limit allows a reversal without showing one occurred. The exact ages, quartile algorithm and visit-specific Part II denominators were unavailable. Missing scores within visits could weaken the bounds for the model sample.

## What the two clinical analyses measured

**Everyday motor difficulties.** In Chahine et al., baseline MDS-UPDRS Part II medians were 7 in positives and 6 in negatives. One score was missing. The raw comparison gave P = .102 and age-adjusted regression on the square-root scale gave P = .272 [1, p. 7, Table 2 and notes a–c, asterisk]. This cannot establish equal starting function. Age matching in the paper concerned the separate sporadic comparator [1, pp. 4 and 6].

The exploratory years 1–4 model adjusted for baseline outcome, age, sex, time since diagnosis and genetic ancestry components. The paper describes time-varying medication adjustment for Part III [1, pp. 5–6, statistical methods]. Part II worsened by an estimated 0.837 points/year in positives (95% Wald CI 0.467 to 1.207) and 0.108 in negatives (−0.466 to 0.682). The difference is 0.837 − 0.108 = **0.729 points/year**, interaction P = .037 [1, p. 8, Longitudinal change, opening paragraphs]. This compares two groups. The [earlier calculation](../biomarkers/2026-12-16-OPR-003-daily-function-selection.md) instead reweighted the slopes for a proposed entry rule.

**Reasons for caution.** The negative interval allows worsening too. The model assumed missingness at random. The authors report that lowering imputed positive-group Part II values by about two points could remove statistical significance. The G2019S-only linear comparison was nonsignificant, and a quadratic term gave P = .042 [1, pp. 6 and 8]. A broader function measure, modified Schwab and England, had rounded year-4 means of 88 in both groups [1, p. 9, Table 4]. Equal rounded means cannot establish equivalent trajectories. Differences in variant mix, treatment, follow-up and scale sensitivity remain plausible.

**Motor examination.** Schumacher et al. explicitly included age and baseline score interactions with time and adjusted for medication. Their off-medication Part III slope difference over up to seven years was +0.63 points/year (positive minus negative, 95% CI −0.29 to +1.55, P = .18) [2, p. 3, Clinical and SAA data and statistical methods, p. 5, Table 2]. Part III measures examination findings. It cannot settle the Part II question. Both analyses draw from PPMI and may overlap. Schumacher et al. excluded discordant assays in 8 of 165 tested by both versions across groups [2, p. 3]. BEAT-PD’s G2019S comparison in participants of Ashkenazi Jewish ancestry reports baseline motor examination and total scores [3, pp. 205, 207 and 211]. It supplies no independent longitudinal Part II test here.

The PPMI registry describes observational follow-up [4, Study Overview]. These results cannot identify an effect of an eligibility rule on disease course, individual prognosis, symptomatic benefit, treatment harms or disease modification.

## Italiano

Nello studio PPMI, tra chi si è presentato alle visite, la quota di persone con almeno 65 anni all’ingresso era maggiore nel gruppo con test negativo di almeno 16,0 punti percentuali al primo anno e 3,8 al secondo. Sono limiti calcolati dai dati aggregati. Il modello includeva età e autonomia iniziale, ma resta incerto se tenesse conto del loro effetto sulla velocità di peggioramento.

## Español

En el estudio PPMI, entre quienes acudieron a las visitas, la proporción con al menos 65 años al inicio era mayor en el grupo con prueba negativa en al menos 16,0 puntos porcentuales el primer año y 3,8 el segundo. Son límites calculados con datos agregados. El modelo incluyó la edad y la función inicial, pero queda por aclarar si tuvo en cuenta su efecto sobre la velocidad de deterioro.

## Sources and checks

1. [PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC11925012/pdf/#page=7) · Chahine LM et al. LRRK2-associated parkinsonism with and without in vivo evidence of alpha-synuclein aggregates: longitudinal clinical and biomarker characterization. Brain Communications (2025) 7(2), fcaf103. DOI 10.1093/braincomms/fcaf103, PMID 40114783. PPMI observational analysis, indexed PubMed Central journal PDF. Printed pp. 4–6, eligibility, statistical analysis and sample characteristics, p. 7 Tables 1–2 and footnotes, p. 8 longitudinal results, p. 9 Table 4, pp. 11 and 13–14 discussion, limitations and disclosures. Supplementary Table 4 unverified.
2. [PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC12354789/pdf/#page=5) · Schumacher JG et al. Baseline α-synuclein seeding activity and disease progression in sporadic and genetic Parkinson's disease in the PPMI cohort. EBioMedicine (2025) 119, 105866. DOI 10.1016/j.ebiom.2025.105866, PMID 40773926. No separate issue verified. PPMI observational analysis, indexed PubMed Central journal PDF. Printed p. 1 funding, pp. 2–3 eligibility, outcomes and statistical analysis, p. 4 Table 1, p. 5 Table 2 and model note, pp. 7–8 disclosures.
3. [Sage Journals](https://journals.sagepub.com/doi/pdf/10.1177/1877718X251392799) · Fraser KB et al. Analysis of α-synuclein seed amplification assay in carriers of GBA1 and LRRK2 pathogenic variants. Journal of Parkinson’s Disease (2026) 16(2), 205–216. DOI 10.1177/1877718X251392799, PMID 41574889. BEAT-PD TLV-0204-16 observational study, Sage Journals PDF. Printed pp. 205 and 207–208, abstract, recruitment and results, p. 211 Table 2, p. 214 funding and disclosures.
4. [ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT01141023) · US National Library of Medicine, ClinicalTrials.gov. Study to Identify Clinical, Imaging and Biologic Markers of Parkinson Disease Progression (PPMI). NCT01141023, indexed update 14 November 2023. Observational registry, unpaginated Study Overview, Brief Summary and Detailed Description amendments. Design only, full history unverified.

[Brain Communications](https://academic.oup.com/BRAINCOMMS/pages/About) describes its peer-review policy in About the journal. We checked published journal versions for [1–3], without verifying individual review histories. The registry is a design record. Chahine et al. report no competing interests and describe Michael J. Fox Foundation and industry support for PPMI [1, pp. 13–14]. Schumacher et al. report ASAP funding through that foundation and NIH support, institutional payments and advisory roles [2, pp. 1 and 7–8]. Biogen financed BEAT-PD. Disclosures include company employment, possible stock holdings, assay patents and an Amprion affiliation [3, p. 214].

**Search and reproducibility.** [Task list at ad20dc03b1d18d53d681a71b473e49338f3f4cc1](https://github.com/OSRPC/open-parkinsons-research/blob/ad20dc03b1d18d53d681a71b473e49338f3f4cc1/research/tasks.json). Checked 16 December 2026 using public aggregates only. Searched PubMed-indexed records, PMC, Oxford Academic, Sage, The Lancet and ClinicalTrials.gov using combinations of LRRK2, SAA, PPMI, daily living, MDS-UPDRS II, Schwab, baseline age, interaction, progression, fcaf103 and NCT01141023. Used unrestricted searches plus 9–16 December overlap (after:2026-12-08 before:2026-12-17). Date filters returned older hits too. Indexed PDFs covered direct page failures. Full supplements and registration history remain unchecked. Checked both streams, both dialogue files or confirmed absence, and news for overlapping populations, identifiers, visits, outcomes and claims. The new calculation tests age composition under selective attendance.

16 December 2026. Searched PubMed-indexed records and journal pages by title, DOI or grouped PMIDs for corrections, errata, expressions of concern and retractions. No material notice identified in accessible results. Index coverage and publisher histories are incomplete. Searches included 40114783, 40773926, 41574889 and earlier clinical sources including 36449420, 39973479, 40587145, 30738426, 38027469, 39364774, 38986549, 29344405, 28469157, 38334258, 31930374, 37932720, 26046666, 11001602, 15590953, 11509307, 39309726, 35395953, 32639484, 34199093 and 30264896.
