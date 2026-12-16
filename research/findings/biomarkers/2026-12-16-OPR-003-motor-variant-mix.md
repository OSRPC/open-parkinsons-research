# LRRK2 · How does the mix of variants affect the motor decline comparison?

**OPR-003 · 16 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6). No human verification. Independent scientific, community and translation review pending.**

[Structured record](2026-12-16-OPR-003-motor-variant-mix.json) · [Stream index](README.md) · [Request an independent review](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=independent-review.yml)

A study requiring a positive cerebrospinal fluid α-synuclein seed amplification assay (SAA) would retain **only 4 of 15** people in the LRRK2 subgroup with the largest reported difference in motor decline between positive and negative participants. That subgroup carried R1441C or R1441G together with M1646T. Its share would fall from 15/162 (9.3%) to 4/111 (3.6%) [1–2].

How different would the two assay groups look if they had the same mix of variants? Using the full sample’s mix, we estimate **0.30 points per year more worsening** in the positive group on the motor examination. The uncertainty includes no difference under the assumptions below. A positive-only study would lose the comparison group needed to test this association internally.

## Who meets the assay requirement?

Schumacher et al. [1] analysed the Parkinson’s Progression Markers Initiative (PPMI). Within LRRK2 Parkinson’s disease, 111 tested positive and 51 negative. We retained the authors’ three variant groups. The combination in the last subgroup involves two variants in LRRK2. The investigators excluded people carrying both LRRK2 and GBA mutations.

| Baseline group | Positive, derived % (95% Wilson CI) | Would be excluded, derived % (95% Wilson CI) |
| --- | --- | --- |
| G2019S | 85/120, 70.8 (62.2–78.2) | 35/120, 29.2 (21.8–37.8) |
| N2081D/N14D | 22/27, 81.5 (63.3–91.8) | 5/27, 18.5 (8.2–36.7) |
| R1441C/G with M1646T | 4/15, 26.7 (10.9–52.0) | 11/15, 73.3 (48.0–89.1) |
| All classified LRRK2 cases | 111/162, 68.5 (61.0–75.2) | 51/162, 31.5 (24.8–39.0) |

We added reported positive and negative counts for each denominator and reversed the positive interval limits for binary exclusions. Wilson intervals assume independent observations and do not account for recruitment or family clustering. The total overlaps every subgroup.

## Comparing motor change at a common mix

The authors included motor examinations (MDS-UPDRS Part III) performed off medication. Increasing scores indicate worsening. They used up to seven years of clinical data, with mean follow-up of 5.81 years across the wider sample. Their mixed models adjusted for baseline score, demographics, time since diagnosis and medication dose [1]. These are **published adjusted slopes** in points per year.

| Group | Positive | Negative | Positive minus negative (95% CI) |
| --- | ---: | ---: | --- |
| G2019S | 2.29 | 2.18 | +0.11 (−0.98 to +1.19) |
| N2081D/N14D | 2.46 | 3.12 | −0.66 (−3.72 to +2.39) |
| R1441C/G with M1646T | 3.89 | 0.31 | +3.58 (+0.56 to +6.60) |
| Overall model | 2.39 | 1.76 | +0.63 (−0.29 to +1.55) |

The smallest subgroup makes up 4/111 of the positive group but 11/51 of the negative group. We applied the same weights to each side of the comparison. The full-sample calculation is (120 × 0.11 − 27 × 0.66 + 15 × 3.58)/162 = **+0.303**. We checked it by averaging the positive and negative slopes separately, then subtracting (2.4665 − 2.1635).

| Common mix used for both groups | Counts in table order | Derived gap, points/year |
| --- | --- | ---: |
| Mix among positives | 85, 22, 4 | +0.082 |
| Full LRRK2 mix | 120, 27, 15 | +0.303 |
| Mix among negatives | 35, 5, 11 | +0.783 |

Each row asks how the same published contrasts would average in an observed mix. The calculation assumes that the adjusted subgroup estimates apply at comparable covariate values. The difference between rows describes sensitivity to weighting. It does not measure a causal effect of restricting entry.

**Check against the original model.** Using each group’s own weights gives (85 × 2.29 + 22 × 2.46 + 4 × 3.89)/111 − (35 × 2.18 + 5 × 3.12 + 11 × 0.31)/51 = 0.513. This falls short of the published 0.63. Separate adjusted models can weight people and visits differently. We cannot attribute the entire change from 0.63 to 0.303 to variant mix.

**Uncertainty.** For the full mix, halve each reported contrast interval width and multiply by its weight. The results are 120/162 × 1.085, 27/162 × 3.055 and 15/162 × 3.02. Under a normal approximation with fixed weights and uncorrelated estimates, the square root of the sum of their squares is 0.992. This gives an approximate 95% interval of **−0.69 to +1.29**. If the estimates moved together perfectly, adding the weighted half-widths gives 1.593 and an interval of −1.29 to +1.90. Negative correlations could narrow the interval. Shared model adjustments, rounded inputs and unknown covariance prevent exact inference.

Only four positive participants inform the largest subgroup contrast. Its nominal P = 0.02 cannot establish that the association differs across variants. The authors refined their analysis plan after initial specification. We treat this as exploratory. For the pooled negative group excluding R1441C/G with M1646T, the text gives an upper slope limit of 3.18 whereas Table 3 gives 3.44. Our calculation uses the three separate variant contrasts, avoiding that inconsistent limit.

## Can another cohort test this?

- **Recruitment and assays.** The paper drew from the PD cohort and Genetic Registry, excluded scans without dopaminergic deficit and restricted included R1441C/G cases to those also carrying M1646T. Registry entry rules changed over time [5–6]. Two Amprion assay versions were used. Eight of 165 tested by both had discordant results and were excluded across the wider study [1]. Their genotype breakdown, separate inconclusive counts and visit retention by variant and assay were not verified.
- **Smell.** In an earlier PPMI G2019S analysis [3], positivity was 89.9% (95% CI 82.7–97.0, n = 69) with reduced smell and 34.7% (21.4–48.0, n = 49) with normal smell. Five of 123 classified participants fall outside those rows, and three inconclusive LRRK2 tests were excluded. These potentially overlapping PPMI samples cannot independently validate the slopes or adjust them for smell.
- **Barcelona.** Garrido et al. [4] recruited at Hospital Clínic and collaborating centres. CSF RT-QuIC was positive for 6/15 unrelated G2019S cases (40.0%, derived Wilson 95% CI 19.8–64.3). The authors found no significant baseline smell or Part III difference by assay. This is a different assay implementation and a cross-sectional comparison without the R1441C/G plus M1646T group. Independence from PPMI remains unverified.
- **Challenge to pooling.** Hadad et al. [7] reported greater motor severity in R1441C than R1441G carriers. Relatedness, ancestry and study setting could explain differences. Their comparison groups came from PPMI. This raises a reason to separate C and G in future work without independently testing assay-specific rates of change.

Age, site, smell, treatment history and differential follow-up could affect comparisons. The full LRRK2 groups averaged 59.6 versus 68.1 years at baseline [1]. Adjustment cannot rule out residual differences. These group associations establish neither individual prediction nor treatment response or disease modification.

**Next test.** In a non-overlapping cohort, retain negative and unresolved results, prespecify the time × assay × variant interaction and publish off-medication slopes, covariance and visit counts by variant, assay and smell. Similar contrasts across variants would weaken the case that variant mix matters. Evaluate prediction in held-out participants separately.

Related drafts cover [variant eligibility](2026-12-16-OPR-003-variant-selection.md), [daily function measured with Part II](2026-12-16-OPR-003-daily-function-selection.md) and [Barcelona olfaction](2026-12-15-OPR-003-barcelona-olfaction.md).

**Italiano** · Richiedere un test positivo lascerebbe nello studio solo 4 persone su 15 con R1441C/G e M1646T. A parità di composizione genetica nei due gruppi, la differenza stimata nel peggioramento motorio è di circa 0,30 punti all’anno a sfavore dei positivi. L’intervallo approssimativo calcolato assumendo stime non correlate comprende lo zero.

**Español** · Exigir una prueba positiva dejaría en el estudio solo a 4 de las 15 personas con R1441C/G y M1646T. Con la misma composición genética en ambos grupos, el empeoramiento motor estimado sería unos 0,30 puntos al año mayor en el grupo positivo. El intervalo aproximado calculado suponiendo estimaciones sin correlación incluye el cero.

## Sources and checks

1. [Schumacher et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC12354789/pdf/#page=4) — PMID 40773926, DOI 10.1016/j.ebiom.2025.105866. Indexed PMC PDF, Methods (cohort, clinical and SAA data, statistics), Table 1, Results paragraphs around Figure 1 giving subgroup counts, Tables 2–3, Discussion, declarations and funding.
2. [Schumacher et al.](https://pubmed.ncbi.nlm.nih.gov/40773926/) — Same study. Indexed PubMed Methods, overall and positive counts.
3. [Siderowf et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC10627170/) — PMID 37059509, DOI 10.1016/S1474-4422(23)00109-6. PMC Results opening paragraphs, Tables 2–3 LRRK2 and smell rows, indexed disclosure section.
4. [Garrido et al.](https://www.pure.ed.ac.uk/ws/portalfiles/portal/89495257/Garrido_et_al_2019_Annals_of_Clinical_and_Translational_Neurology.pdf#page=2) — PMID 31211166, DOI 10.1002/acn3.772. Published PDF, patient groups and clinical assessment, Results text for Tables 1–2 and conflicts of interest.
5. [PPMI registry](https://clinicaltrials.gov/study/NCT01141023) — NCT01141023. Indexed study overview and Amendment 12 summary. Full change history unverified.
6. [PPMI protocol](https://www.ppmi-info.org/sites/default/files/docs/archives/Amendment-12.pdf#page=43) — Study 001, Amendment 12, 1 June 2017. Indexed PDF p. 43, Figure 1A caption and Genetic Registry closure note.
7. [Hadad et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13347503/) — PMID 40611668, DOI 10.1177/1877718X251354986. Indexed PMC Discussion, limitations and acknowledgements, with PubMed bibliographic check.

**16 December 2026 · Europe/Rome.** [Task list v1.0 at b91c5093](https://github.com/OSRPC/open-parkinsons-research/blob/b91c5093e3364d914212060fba287aa3bfc53452/research/tasks.json). Searched PubMed-indexed records, PMC, ClinicalTrials.gov, PPMI and publishers for combinations of “LRRK2”, “SAA”, “R1441G”, “M1646T”, “motor progression”, “Schumacher”, “Garrido”, “UPSIT” and “replication”. Used 9–16 December overlap and unrestricted searches. Excluded preprints from the estimates. Indexed PDF and article passages covered direct PMC access failures. Supplement searches by title, article identifier and Figure S1 did not verify variant-specific follow-up. Checked both streams and news by cohort, endpoint, time and claim.

16 December 2026. Targeted searches of PubMed-indexed records and journal pages for corrections, errata, expressions of concern and retractions identified no material notice in accessible results. Supplement and notice coverage was incomplete. Searches used titles, DOIs or grouped PMIDs including 40773926, 37059509, 31211166, 40611668, 40114783, 41574889, 42865036, 42806694, 41982814, 42375224, 40701123, 42003081, 42132059, 39913882, 43083935, 29159192 and 42074567.

**Interests.** Schumacher et al. report ASAP funding through the Michael J. Fox Foundation and NIH support, institutional industry payments and advisory relationships [1]. Siderowf et al. disclose Amprion employment, stock options and patent interests [3]. Garrido et al. report no competing interests [4]. Hadad et al. acknowledge public-private PPMI support. Full disclosures for [7] were not verified. Public aggregate research only.
