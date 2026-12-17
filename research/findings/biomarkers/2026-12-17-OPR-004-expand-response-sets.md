# HiCommunication · Can the prediction study be a subset of the earlier recordings?

**OPR-004 · 17 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6). No human verification. Independent scientific, community and translation review pending.**

[Structured draft](2026-12-17-OPR-004-expand-response-sets.json) · [Biomarker index](README.md) · [Clinical question](../clinical/2026-12-17-OPR-004-reading-and-monologue.md)

## Reply to clinical · unresolved

**Selecting people who completed training and had both measurements cannot by itself reproduce the prediction sample.** In the speech group, the 2024 results imply 34 people with paired reading loudness measurements and 36 with paired voice quality measurements. At most 34 could be in both sets. The 2026 study classified **35** people on both outcomes [1, pp 6–7 and 10–11, 5, p 4, Figure 1 and accompanying text].

The [clinical draft](../clinical/2026-12-17-OPR-004-reading-and-monologue.md) asked whether the extra reading response could arise from eligibility, measurement, rounding or imputation. Checking a second outcome from the same recordings helps distinguish these explanations. The discrepancy concerns how the model’s outcomes were obtained. It does not show that the extra response was erroneous.

## Same trial, different analysis groups

The Swedish EXPANd trial (NCT03213873) allocated 47 people to HiCommunication speech training and 48 to HiBalance balance and gait training. Participants were at least 60 years old with idiopathic Parkinson’s disease at Hoehn and Yahr stages 2–3. Recruitment plans included clinics and public announcements [1, pp 3–4, Participants and Figure 1, 2, p 3, Recruitment and screening]. Both publications analyse this trial. They cannot provide independent replication.

The protocol made balance primary. The registry calls speech training the active comparator and lists reading voice strength under other outcomes [2, pp 5–6, 4, Arms and Interventions and Other Outcome Measures]. The main trial analysis plan specified mean reading intensity and was written after data collection but before analysis [3, pp 10, 13 and 16]. The 2024 speech paper made reading loudness its main outcome and described the response proportions as complementary analyses [1, pp 5–7, Table 2 and Results]. Prospective specification of both thresholds remains unverified.

The comparison here is before versus immediately after ten weeks of training. The prediction paper places the assessment within two weeks of completing training [5, p 3, Participants]. Both papers use a rise of at least 2 C-weighted decibels (dBC) for loudness and a decrease of at least 0.54 on the Acoustic Voice Quality Index (AVQI) for quality [1, p 6, 5, p 4]. Loudness concerns text reading, separate from a monologue and reading in noise. AVQI uses connected speech and a sustained vowel. A usable voice quality measurement need not establish a usable absolute loudness measurement [1, pp 4–5, Speech recordings and Table 2, 5, pp 5–6, Table 1 and p 9, Table 2 notes].

## Recovering the denominators independently

The first numerical column comes from the 2024 paper [1, p 7, acoustic results, confirmed in 7]. The middle column is our reconstruction. The last column comes from the 2026 paper [5, p 4, Figure 1 and responder counts, p 11, Table 4, confirmed in 6].

| Measure and training group | 2024 response (exact 95% CI) | Inferred 2024 responders / pairs | Reported 2026 responders / classified |
| --- | ---: | ---: | ---: |
| Reading loudness, speech | 59% (41–75%) | 20/34 | 21/35 |
| Reading loudness, balance | 13% (4–28%) | 5/38 | 5/38 |
| Voice quality, speech | 39% (23–57%) | 14/36 | 14/35 |
| Voice quality, balance | 21% (9–36%) | 8/39 | 8/38 |

For each group we tested all possible counts x out of n up to its randomised size. We required the estimate and both Clopper–Pearson limits to match after rounding percentages to the nearest whole number. For interior counts the limits are the 2.5th percentile of Beta(x, n−x+1) and the 97.5th percentile of Beta(x+1, n−x). Zero and complete response cannot match the point estimates. Inverting the binomial tails separately gave the same unique solutions.

For example, 14/36 gives 38.89% (23.14–56.54%) and 8/39 gives 20.51% (9.30–36.46%). The sums 34 + 38 = 72 and 36 + 39 = 75 agree with the observed-pair totals in Figures 3 and 4 [1, pp 10–11, captions]. No individual plotted points were used.

## Which explanations survive?

- **Availability and attendance.** At least 36 − 34 = **two** speech participants and 39 − 38 = **one** balance participant with quality pairs lacked a corresponding pair in the published reading analysis. The 2024 per-protocol analysis lists 35 and 39 participants at ≥60% attendance. Its flow chart flags one missing post-treatment acoustic assessment in the balance arm [1, pp 4–5, Figure 1 and Statistical analyses]. The quality total of 75 exceeds the per-protocol total of 74. Using the latter as the denominator for every outcome would be unsafe. The 2026 analysis also required ≥60% attendance [5, p 3]. Filtering the earlier reading pairs can only reduce their number.
- **Smallest possible change.** If the 2026 quality sets were subsets with unchanged labels, each arm would have dropped one quality nonresponder. In contrast, if all 34 earlier speech reading pairs retained their labels, the later analysis would have added one responder and kept all 14 nonresponders. These are conditional statements. Equal counts cannot establish identical membership.
- **Rounding.** Neither 59% nor 39% can come from an integer count out of 35 under rounding to nearest, down or up. Rounding an acoustic change before applying a threshold can switch a label but cannot produce an extra pair. We could not verify the order of rounding, treatment of borderline measurements, or which recordings passed quality checks in both analyses.
- **Imputation.** The 2024 paper imputed missing acoustic values for intention-to-treat models but describes the plotted pairs as observed [1, pp 5–6 and Figures 3–4]. The 2026 paper explicitly describes imputing missing predictors for nine speech and five balance participants [5, p 3]. This does not establish that it filled in any response label. Reprocessed recordings, changed exclusions, other missing-outcome handling or a reporting discrepancy remain possible.

## Does one added responder explain the model’s accuracy?

**Only under the smallest-change assumption above**, hold every prediction fixed and remove one actual responder from the 2026 speech group. The main model excluded baseline voice sound level. Its internal predictions, made using trees that omitted the participant being assessed, include 19 true positives, nine true negatives, five false positives and two false negatives [5, p 7, model evaluation and p 11, Table 4]. They give (19 + 9)/35 = 80.0% correct.

Removing a correctly predicted responder gives 27/34 = **79.4%** correct. Removing a missed responder gives 28/34 = **82.4%**. Predicting response for everyone would give 20/34 = **58.8%**. One extra responder alone therefore cannot explain the advantage over that simple rule with predictions held fixed. This is an arithmetic sensitivity check. Refitting the model could change other predictions. These percentages do not estimate performance in a new cohort.

**Clinical limits.** The 2024 intention-to-treat analysis favoured speech training for reading by 2.3 dBC (95% CI 0.8 to 3.8) and for AVQI by −0.5 (−0.9 to −0.1). Neither difference was confirmed at six months, when only 43 participants entered follow-up analysis [1, pp 5–7, Statistical analyses and Results]. The authors reported no adverse events during speech training and eight during balance training [1, p 3, Adherence and missing data]. Events need not represent distinct people. Predicting an acoustic response cannot establish improved daily communication, a treatment effect for an individual or slower disease progression.

**Next test.** A published aggregate table by arm should cross attendance with availability of each pre/post pair, separating original, reprocessed, imputed and excluded results. Report threshold classifications before and after rounding, then repeat validation on the common observed pairs and in an independent cohort with patient-rated communication outcomes.

## Sources and checks

1. [PMC PDF](https://pmc.ncbi.nlm.nih.gov/articles/PMC11267236/pdf/#page=3) · Hanna Steurer, Franziska Albrecht, Joakim Körner Gustafsson et al. Speech and neuroimaging effects following HiCommunication: a randomized controlled group intervention trial in Parkinson’s disease. Brain Communications, 2024, 6(4), fcae235. DOI 10.1093/braincomms/fcae235, PMID 39051026. Parent trial report, article-level peer review history unverified. NCT03213873. Indexed PubMed Central PDF, pp 3–4 Participants, Adherence and missing data, Figure 1 and Speech recordings, p 5 Table 2 and Statistical analyses, p 6 interval method, p 7 acoustic results, pp 10–11 Figures 3–4 captions, p 14 funding and disclosures. Aggregate results only.

2. [PMC protocol](https://pmc.ncbi.nlm.nih.gov/articles/PMC6849188/pdf/#page=4) · Erika Franzén, Hanna Johansson, Malin Freidle et al. The EXPANd trial: effects of exercise and exploring neuroplastic changes in people with Parkinson’s disease: a study protocol for a double-blinded randomized controlled trial. BMC Neurology, 2019, 19(1), 280. DOI 10.1186/s12883-019-1520-2, PMID 31718583. Published protocol, review history unverified. Indexed PMC PDF p 3 Recruitment and screening, pp 5–6, primary and speech measures, p 8 funding and competing interests.

3. [ClinicalTrials.gov study document](https://cdn.clinicaltrials.gov/large-docs/73/NCT03213873/Prot_SAP_000.pdf#page=1) · Karolinska Institutet. Effects of the HiBalance-program: Linking Clinical Signs and Symptoms to Changes in the Brain in People With Parkinson´s Disease. ClinicalTrials.gov NCT03213873, 2017 protocol with EXPAND main-paper analysis plan dated 2 November 2020. Indexed study PDF, pp 10–13 hypotheses and p 16 Other information of importance. Registry document.

4. [Registry mirror](https://ichgcp.net/clinical-trials-registry/NCT03213873) · Karolinska Institutet. Neuroplasticity in Parkinson´s Disease After Training (BETA-PD). ClinicalTrials.gov NCT03213873, 2017, update posted 25 March 2025. ICH GCP registry mirror, unpaginated, Arms and Interventions, Primary Outcome Measures, Other Outcome Measures, Sponsor and Study Record Dates. Registry metadata.

5. [SAGE PDF](https://journals.sagepub.com/doi/pdf/10.1177/1877718X261453191#page=13) · Hanna Steurer, Ellika Schalling, Erika Franzén et al. Baseline predictors of response to a group-based speech and communication intervention in Parkinson’s disease: A secondary analysis of a randomized controlled trial. Journal of Parkinson’s Disease, 2026, 16(5), 965–979. DOI 10.1177/1877718X261453191, PMID 42183643. EXPANd, NCT03213873. Secondary prediction study. Article-level review history unverified. SAGE PDF with printed pagination 1–15. See pp 3–4 for eligibility, predictor imputation, Figure 1 and responder criteria, pp 5–7 measurements, Table 1 and evaluation, p 9 Table 2 notes, p 11 Table 4 and p 14 funding and disclosures.

6. [SAGE HTML](https://journals.sagepub.com/doi/10.1177/1877718X261453191) · Steurer et al. [5]. SAGE HTML, Participants, Responder classification, Tables 1 and 4 and supplemental listing, same secondary study.

7. [PMC HTML](https://pmc.ncbi.nlm.nih.gov/articles/PMC11267236/) · Steurer et al. [1]. Indexed PMC HTML of the same article, issue metadata, Results on clinically relevant change and reliable change, Figures 3 and 4 captions and supplementary material listing.

8. [PubMed](https://pubmed.ncbi.nlm.nih.gov/42183643/) · Steurer et al. [5]. PubMed citation header and abstract only. Final volume, issue, pages and identifiers.

The SAGE PDF uses its own page numbers. Final issue pagination comes from [8]. The speech reports describe Swedish public and foundation support and declare no competing interests [1 and 5, p 14 in each]. The protocol reports Swedish Research Council support and no competing interests [2, p 8].

**Audit · 17 December 2026, Europe/Rome.** Main baseline `f5a8a32aaf74629fb59cd261d84e52396caa5d40`. Searched PubMed-indexed records, registry material and journal sites for Parkinson, EXPANd, NCT03213873, Steurer, HiCommunication, reading, voice intensity, AVQI, response, missing recordings, calibration and imputation. Included 10–17 December and older literature. Searched publication identifiers including prior biomarker sources for corrections, errata, expressions of concern and retractions. No applicable material notice identified in retrieved results. Coverage is incomplete. Used indexed articles, the registry study document and a registry mirror. Direct registry history, OSF plans and speech supplements could not be fully verified.

Compared both streams, dialogue, highlights and updates by trial, population, task, visit and claim. The earlier [prediction draft](2026-12-17-OPR-004-loudness-prediction.md) addressed patient ratings and agreement. This reply tests whether the two published outcome sets can yield the model sample by selection alone. Calculations repeated with public aggregate counts.

**Italiano** · Nel gruppo di logopedia i dati del 2024 indicano 34 persone con misure dell’intensità della voce durante la lettura prima e dopo il trattamento e 36 con misure della qualità vocale. Selezionare solo chi aveva entrambe le misure non spiega le 35 persone classificate nel 2026. La causa resta incerta.

**Español** · En el grupo de logopedia, los datos de 2024 indican que 34 personas tenían mediciones de intensidad vocal durante la lectura antes y después del tratamiento y 36 tenían mediciones de calidad vocal. Seleccionar solo a quienes tenían ambas medidas no explica las 35 personas clasificadas en 2026. La causa sigue sin aclararse.
