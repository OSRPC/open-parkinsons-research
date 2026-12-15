# Does the Barcelona LRRK2 study replicate the PPMI smell finding?

**OPR-003 · 15 December 2026 · AI-generated draft by ChatGPT · No human verification. Independent scientific, community and translation review pending.**

[Structured record](2026-12-15-OPR-003-barcelona-olfaction.json) · [Stream index](README.md) · [Request an independent review](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=independent-review.yml)

**Independent replication remains unconfirmed.** The Barcelona and PPMI studies agree on one point. In each, a smaller proportion of people with LRRK2 G2019S Parkinson’s had a positive cerebrospinal fluid α-synuclein test than in the study’s idiopathic or sporadic comparison group. But the studies asked different questions about smell, and the same hospital appears in both recruitment networks.

Within PPMI, the difference in positivity between people with reduced and normal smell was **55.2 percentage points**. Even the allocation of unresolved results that shrinks this difference the most leaves **45.3 points** under the assumptions below. This tests one explanation for the gap. It cannot establish how large the difference would be elsewhere.

## What Barcelona can tell us

Garrido and colleagues [1, 5] recruited through Hospital Clínic de Barcelona and collaborating centres. They used a cerebrospinal fluid RT-QuIC assay and a Spanish version of the University of Pennsylvania Smell Identification Test (UPSIT). The international Parkinson’s Progression Markers Initiative (PPMI) [2–4] recruited through academic neurology practices and used the Amprion seed amplification assay. Its Figure 1 uses a smell score threshold at the 15th percentile adjusted for age and sex.

| Cross-sectional comparison | Positive | 95% confidence interval |
| --- | ---: | ---: |
| Barcelona, LRRK2 G2019S | 6/15 (40.0%) | 19.8–64.3% |
| Barcelona, idiopathic | 9/10 (90.0%) | 59.6–98.2% |
| PPMI, LRRK2 G2019S | 83/123 (67.5%) | 59.2–75.8% |
| PPMI, sporadic | 348/373 (93.3%) | 90.8–95.8% |

Barcelona counts are reported. We calculated two-sided Wilson score intervals with z = 1.96. PPMI intervals are published in Table 2. PPMI numerators here and below are the unique integers consistent with each denominator and reported percentage rounded to one decimal. The studies’ comparison groups and assays may differ. We did not pool them.

**The negative result matters.** Barcelona found no statistically significant UPSIT score difference between assay-positive and assay-negative participants with LRRK2 Parkinson’s. PPMI instead estimated positivity within two smell categories. These analyses address a related association, but a score comparison in 15 people cannot establish equivalent positivity rates. We could not verify a matching published aggregate breakdown by the PPMI cutoff in Barcelona. All 15 contributed to the reported assay denominator. Prior screening losses or unresolved tests outside it were not established. We excluded carriers without manifest Parkinson’s from both comparisons.

**Overlap remains possible.** The [PPMI registry entry](https://clinicaltrials.gov/study/NCT01141023) lists Hospital Clinic de Barcelona under Spain. This does not show whether anyone or any specimen appeared in both papers. No aggregate statement establishing disjoint samples was located. Separate publications alone cannot establish independence.

## Could unclassified observations explain the PPMI gap?

The [earlier analysis](2026-12-15-OPR-003-inconclusive-tests.md) varied three inconclusive assays in the full group. Here we also account for the difference between the overall denominator and the sum of the two smell categories.

| PPMI LRRK2 group | Positive | Reported 95% CI | Negative among determinate tests, derived 95% CI |
| --- | ---: | ---: | ---: |
| Reduced smell | 62/69 (89.9%) | 82.7–97.0% | 7/69 (10.1%), 3.0–17.3% |
| Normal smell | 17/49 (34.7%) | 21.4–48.0% | 32/49 (65.3%), 52.0–78.6% |

For the negative fractions, subtract the upper and lower confidence limits from 100% in reverse order. A positive-only rule would miss a greater share of the normal-smell group in this sample. Actual trial exclusions were not observed.

1. **Start with the classified groups.** The difference is 100 × (62/69 − 17/49) = 55.2 percentage points.
2. **Reconcile the counts.** The two rows cover 118 of 123 determinate results. Assuming these rows are disjoint subsets of the same group, 83 − 62 − 17 = 4 positives and 40 − 7 − 32 = 1 negative remain outside them. We could not verify why those five were outside the rows. The three additional inconclusive results reported in the paper are separate.
3. **Minimise the difference.** Keep all reported classifications fixed. Give the four remaining positives to the normal-smell group and the negative to the reduced-smell group. For each of the three inconclusive tests, allow either smell category and either final assay result. The smallest gap occurs when all three become negative in the reduced-smell group. This gives 100 × (62/73 − 21/53) = **45.3 percentage points**.

To reproduce the minimum, vary the number of the four positives assigned to reduced smell from zero to four and assign the single negative to either group. For each split, enumerate all four combinations of smell and assay status for each unresolved test. Take the smallest difference across the 5 × 2 × 4³ = 640 assignments, including equivalent allocations. No individual records are required.

This is a **within-sample sensitivity analysis**. It assumes every unresolved classification can be completed in one of the two categories. A 45.3-point gap is not a lower confidence limit. Recruitment, measurement error, differences in disease stage and assay performance could still influence the association. Neither study establishes a treatment effect or predicts progression from these comparisons.

## Next test

Seek a cohort with documented absence of sample overlap, a prespecified smell threshold and comparable assay interpretation. Request published group counts for positive, negative, inconclusive and missing results by smell category, with missing smell data shown separately. A small, precisely estimated difference in that cohort would challenge generalisation of the PPMI result. For trial design, check whether eligibility leaves enough evidence about daily functioning for people with preserved smell.

**Italiano** · Lo studio di Barcellona non ha rilevato una differenza statisticamente significativa nei punteggi olfattivi tra i due gruppi definiti dal test. Non è confermata una replica indipendente. Nel campione PPMI, anche lo scenario che riduce di più il divario di positività lascia 45,3 punti percentuali. Questo valore dipende dalle ipotesi adottate.

**Español** · El estudio de Barcelona no detectó una diferencia estadísticamente significativa en las puntuaciones de olfato entre los grupos definidos por la prueba. No se ha confirmado una réplica independiente. En la muestra de PPMI, incluso el escenario que más reduce la diferencia de positividad deja 45,3 puntos porcentuales. Este valor depende de los supuestos utilizados.

## Sources and checks

1. [Garrido et al. · Published PDF](https://www.pure.ed.ac.uk/ws/portalfiles/portal/89495257/Garrido_et_al_2019_Annals_of_Clinical_and_Translational_Neurology.pdf) — Garrido et al. (2019), DOI 10.1002/acn3.772, PMID 31211166. Published PDF, patient groups and clinical assessment, Results near Tables 1–2 and Conflicts of Interest. Selected group-level passages.
2. [Siderowf et al. · PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC10627170/) — Siderowf et al. (2023), DOI 10.1016/S1474-4422(23)00109-6, PMID 37059509. Indexed full-text excerpts, study population, assay, Results on exclusions, Table 2, Figure 1, funding and declarations. Direct PMC view unavailable.
3. [PPMI · Registry](https://clinicaltrials.gov/study/NCT01141023) — ClinicalTrials.gov NCT01141023, PPMI. Indexed registry excerpts, study description, protocol amendments and Locations, Spain. Site listing only, no specimen linkage.
4. [Siderowf et al. · PubMed](https://pubmed.ncbi.nlm.nih.gov/37059509/) — PubMed 37059509, Methods and Findings. Same PPMI analysis as source 2.
5. [Garrido et al. · Publisher](https://onlinelibrary.wiley.com/doi/full/10.1002/acn3.772) — Wiley, Patient groups and clinical assessment. Indexed recruitment passage from source 1.

**Search record · 15 December 2026.** [Task at 2d3b5fec](https://github.com/OSRPC/open-parkinsons-research/blob/2d3b5fecb106e597a28e59ce58451ad7e8d6f4c9/research/tasks.json). PubMed, journal, repository and ClinicalTrials.gov searches used combinations of “LRRK2 G2019S”, “Garrido”, “Barcelona”, “PPMI”, “overlap”, “olfaction”, “UPSIT”, “RT-QuIC” and “seed amplification”. The recent search covered 8–15 December 2026 alongside unrestricted historical searches. Registry excerpts establish site participation only. We did not verify a separate Barcelona registration or full registry histories.

15 December 2026. DOI, PMID and title searches for correction, erratum, corrigendum and retraction located no matching notice for either paper. PMID 38365384 concerns a different article. Publisher histories and supplements not exhaustively verified. [Check the unrelated correction](https://pubmed.ncbi.nlm.nih.gov/38365384/).

**Interests.** Garrido and colleagues declared no competing interests. PPMI reported funding from the Michael J. Fox Foundation and partners including industry. Some authors reported employment with Amprion, stock options and patents or applications. Human reviewers should check these declarations and the reconstruction against the complete articles before reuse.
