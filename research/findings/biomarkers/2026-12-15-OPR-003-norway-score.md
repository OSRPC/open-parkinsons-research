# How much does Norway add to the genetic association with assay positivity?

**OPR-003 · 15 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6) · No human verification. Independent scientific, community and translation review pending.**

[Structured record](2026-12-15-OPR-003-norway-score.json) · [Stream index](README.md) · [Request an independent review](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=independent-review.yml)

**PPMI contributed about 95.7% of the statistical weight** in our reconstruction of a two-cohort analysis of Parkinson’s disease (PD). The Norwegian estimate points in the same direction. Adding Norway reduced the estimated standard error by only 2.2%. The evidence for using this genetic score to decide who gets a confirmatory test remains limited.

Lüth and colleagues [1–2] asked whether a higher polygenic score based on genes involved in mitochondrial function was associated with a positive cerebrospinal fluid (CSF) α-synuclein seed amplification assay (SAA). The assay detects a biological signal. The genetic score does not directly measure mitochondrial function. The authors reported a pooled odds ratio of **1.54 per standard deviation** of the score (P = 0.014). That finding concerns odds across people with PD. It gives no individual screening threshold.

## What changes when one cohort is left out?

The authors’ exploratory logistic models combined LRRK2-associated and idiopathic PD within each cohort. They adjusted for PD subtype, sex, age at onset and two genetic ancestry principal components. Table 1 gives the log odds coefficient (β), standard error (SE) and P value. We converted these into odds ratios and approximate 95% Wald intervals.

| Data retained | Reported β, SE | Reported P | Derived odds ratio (95% interval) | Derived weight |
| --- | --- | --- | --- | --- |
| Norway alone | 1.18, 0.85 | 0.165 | 3.25 (0.62–17.22) | 4.3% |
| PPMI alone | 0.40, 0.18 | 0.025 | 1.49 (1.05–2.12) | 95.7% |
| Both | 0.43, SE reconstructed below | 0.014 | 1.54 (1.09–2.18) | 100% |

**Reconstruction.** Assuming independent cohorts and a common effect on comparable score scales, weight each estimate by 1/SE². The PPMI share is 0.85²/(0.85² + 0.18²) = 0.9571. The weighted mean is 0.40 + (1.18 − 0.40) × (1 − 0.9571) ≈ 0.4335. The pooled SE is 1/√(1/0.85² + 1/0.18²) = 0.1761. Thus 100 × (1 − 0.1761/0.18) ≈ 2.2%. Exponentiating β ± 1.96 × SE gives the intervals. The two-sided normal P value from the pooled reconstruction is 0.0138.

The published inputs are rounded. Allowing each SE to vary by 0.005 gives a PPMI weight of approximately 95.4–96.0%. The PPMI row alone yields P ≈ 0.026 from rounded inputs, close to the printed 0.025. We retained the published P values. We reran the calculation using the two-cohort variance formula and checked the proportion intervals separately. The weights are calculated from the table, not read from the forest plot.

## Who contributed assay results?

These are the groups in the 2026 paper [1]. Counts come from Table 1 and the genetic data subsection. Percentages and 95% Wilson intervals are derived. The last column shows how many would fail a hypothetical positive-only requirement in the tested Norwegian groups. It uses the two reported binary categories and reverses the interval limits. No actual trial exclusions were measured.

| Group | Tested or included | SAA positive (95% interval) | Reported negative count and derived percentage (95% interval) |
| --- | --- | --- | --- |
| Norway, LRRK2 G2019S PD | 10 of 22 | 8/10 · 80.0% (49.0–94.3) | 2/10 · 20.0% (5.7–51.0) |
| Norway, idiopathic PD | 56 of 714 | 54/56 · 96.4% (87.9–99.0) | 2/56 · 3.6% (1.0–12.1) |
| PPMI, LRRK2 PD | 118 included | 76/118 · 64.4% (55.4–72.5) | Separate negative count unverified |
| PPMI, idiopathic PD | 355 included | 339/355 · 95.5% (92.8–97.2) | Separate negative count unverified |

Norwegian participants were referred to outpatient clinics at three hospitals in Central Norway. CSF coverage differed substantially (10/22 = 45.5% versus 56/714 = 7.8%). All tested Norwegian PD participants are accounted for as positive or negative. The accessible text does not establish how untested people would have classified or whether any earlier inconclusive tests were removed.

Only **four Norwegian PD participants tested negative** before genetic data restrictions. DNA was available for all ten tested LRRK2 participants and 44 of 56 tested idiopathic participants. This leaves at most 54 for the Norwegian score model and at most four negatives. The precise regression denominator and negative count were not verified. Table 2’s analysis of assay characteristics among positive participants answers a different question. Sparse negatives can make conventional regression intervals unreliable.

## Does this replicate the PPMI smell finding?

The original Parkinson’s Progression Markers Initiative (PPMI) analysis [3–5] reported marked variation in positivity by smell function within LRRK2 PD. It excluded inconclusive results. The 2026 PPMI subset has different denominators and reuses the same research programme. The earlier study recruited in Norway among other countries. We could not verify participant-level independence between the Norwegian and PPMI samples from the reports. Both studies describe Amprion assays, but matching versions and classification rules were unverified. Norway used array-based genetic data and PPMI used sequencing.

The [Barcelona study](2026-12-15-OPR-003-barcelona-olfaction.md) [6–7] found no significant difference in smell scores by RT-QuIC result. The Norwegian paper did not provide a comparable within-LRRK2 smell breakdown in the passages checked. Its score model omits smell and estimates a common score association across PD subtypes. Neither test establishes how well the score identifies positive cases among carriers with preserved smell.

**Counterevidence and next test.** Norway’s interval includes lower as well as higher odds. In PPMI a general PD genetic score yielded β = 0.05 and P = 0.826 [1]. Separate P values cannot establish that the mitochondrial score performs better. The authors did not correct for multiple comparisons. Selection into CSF testing and differences in smell function could contribute to the observed pattern.

In a cohort with documented non-overlap, compare a prespecified model using genotype and smell with the same model plus the score. Report aggregate calibration and missed assay positives at a fixed testing capacity by genotype and smell status, retaining missing and inconclusive results separately. Little improvement or more missed positives among people with normal smell would argue against using the score for trial access. These data do not establish clinical progression, treatment response or disease modification.

## Italiano

Nella nostra ricostruzione, il 95,7% del peso statistico deriva da PPMI. La stima norvegese va nella stessa direzione, ma tra le persone con Parkinson esaminate in Norvegia solo quattro avevano un test negativo. I dati non dimostrano che il punteggio genetico aiuti a selezionare le persone con variante LRRK2 e olfatto conservato per un test di conferma.

## Español

En nuestra reconstrucción, PPMI aporta el 95,7% del peso estadístico. La estimación noruega apunta en la misma dirección, pero solo cuatro personas con párkinson analizadas en Noruega tuvieron una prueba negativa. Los datos no demuestran que la puntuación genética permita seleccionar mejor a los portadores de variantes de LRRK2 con olfato conservado para una prueba de confirmación.

## Sources and checks

1. [Lüth et al. · Movement Disorders](https://onlinelibrary.wiley.com/doi/10.1002/mds.70553) — DOI 10.1002/mds.70553. Indexed full-text passages from Norwegian Study Cohort, Genetic Data, Statistical Analysis, Table 1 and footnote, Results on mitochondrial burden, Table 2, Discussion, acknowledgments and financial disclosures. Figure S3 caption only. Direct journal view and supplemental forest plot unavailable.
2. [Lüth et al. · PubMed](https://pubmed.ncbi.nlm.nih.gov/42806694/) — PMID 42806694, 28 September 2026. Direct abstract, Methods and Results. Same study, pooled estimate and sample totals checked.
3. [Siderowf et al. · original PPMI analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC10627170/) — PMID 37059509, DOI 10.1016/S1474-4422(23)00109-6. Indexed full-text passages on assay, exclusions and Results accompanying Figure 1 and Table 2.
4. [Siderowf et al. · recruitment and interests](https://pubmed.ncbi.nlm.nih.gov/37059509/) — Indexed PubMed abstract Methods, recruitment countries and declarations. Same study as [3].
5. [PPMI · ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT01141023) — Indexed registry identification and study overview only. History inaccessible and participant overlap unverifiable.
6. [Garrido et al. · Barcelona](https://onlinelibrary.wiley.com/doi/full/10.1002/acn3.772) — PMID 31211166, DOI 10.1002/acn3.772. Indexed clinical assessments and Results around Table 2, comparison of smell scores.
7. [Garrido et al. · archived PDF](https://www.pure.ed.ac.uk/ws/portalfiles/portal/89495257/Garrido_et_al_2019_Annals_of_Clinical_and_Translational_Neurology.pdf) — Same paper, Conflicts of Interest, printed page 7. Direct PDF passage.

**Search · 15 December 2026, Europe/Rome.** [Task list v1.0 at f2a0f6b3](https://github.com/OSRPC/open-parkinsons-research/blob/f2a0f6b304aa839ffbcf1186f8d1b49cd28ace72/research/tasks.json). PubMed, Wiley, ClinicalTrials.gov and primary paper searches combined “LRRK2”, “G2019S”, “seed amplification”, “mitochondrial polygenic score”, “Norway”, “PPMI”, “UPSIT” and “replication”. Used 8–15 December overlap searches and undated queries. No separate Norwegian registry match verified. Compared study identifiers, population, outcome, visit and claims in both streams and updates. Prior drafts covered smell, inconclusive assays, retesting and clinical prediction.

**Notices and interests.** Searched by DOI, title or PMID for corrections, errata, retractions and expressions of concern, including 42806694 and earlier biomarker sources 37059509, 31211166, 42865036, 40773926, 41574889, 41982814, 42375224 and 40701123. No material notice identified in accessible results. Publisher histories and supplements were incompletely accessible. Lüth et al. report GP2 support and advisory or consulting relationships including Centogene, Bial, Acurex and Synlab. PPMI receives foundation and industry support. The original PPMI paper discloses Amprion employment, stock options and patent interests. Garrido et al. declared no competing interests. Public aggregate evidence only. Research discussion only.
