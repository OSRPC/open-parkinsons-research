# LRRK2 · Why a model can rank cases well and still leave people outside a trial

> **[Correction of scope · 17 December 2026](2026-12-17-OPR-003-lrrk2-auc-denominators.md)** · The Figure S1 description gives 29 unaffected carriers for the combined model, versus 30 tested in Table 1. The 41/49 bound below applies only to the hypothetical common set of 40. Membership of the two models remains unverified.

**OPR-003 · 17 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6). No human verification. Independent scientific, community and translation review pending.**

[Structured draft](2026-12-17-OPR-003-lrrk2-ranking.json) · [Biomarker index](README.md) · [Earlier Norwegian genetic score analysis](2026-12-15-OPR-003-norway-score.md)

**Two people with clinically diagnosed Parkinson’s disease (PD) tested negative in the Norwegian LRRK2 G2019S sample. Comparisons involving those two must account for at least 41/49 (about 84%) of the net improvement in ranking when age and sex are added**, assuming both analyses used the same 40 carriers and standard empirical areas under the curve. A study requiring a positive cerebrospinal fluid (CSF) α-synuclein seed amplification assay would still exclude both. The ranking model and the entry rule answer different questions.

## What the published 0.97 measures

Lüth and colleagues report an area under the receiver operating characteristic curve (AUC) of 0.97 (CI 0.92–1.00) for the assay **with age at examination and sex**, and 0.883 (CI 0.75–1.00) for the assay alone [1, p 3 Statistical Analysis, p 4 Results, first subsection, also compare the abstract in 2]. The AUC measures how often a carrier with PD ranks above one without manifest PD, giving half credit for a tie. It does not mean that 97% of cases tested positive.

Norwegian participants came through referrals to three hospitals in Central Norway. Only 10 of 22 affected and 30 of 54 unaffected carriers had samples analysed. All 40 tested carriers have binary results in Table 1 [1, pp 2–3]. Clinical status at assessment is the reference here. A positive test in a currently unaffected carrier need not be a biological error.

## Where the gain must come from

**Derived from [1, pp 3–4, Table 1 and Results].** The 10 cases and 30 unaffected carriers give 300 comparisons. These are repeated comparisons of 40 people, not 300 independent observations.

| Cases grouped by assay | Against 29 negative unaffected carriers | Against 1 positive unaffected carrier | Assay-only points | Maximum with extra predictors |
| --- | ---: | ---: | ---: | ---: |
| 8 positive | 232 wins | 8 ties | 236 | 240 |
| 2 negative | 58 ties | 2 losses | 29 | 60 |

The assay earns 236 + 29 = 265 points, giving 265/300 = 0.8833. The positive cases have room to gain only four more points. For a combined AUC rounding to 0.97, the score must reach at least 0.965 × 300 = 289.5 points, a net gain of at least 24.5. Even giving every positive case a perfect ranking leaves at least 289.5 − 240 = 49.5 points among comparisons involving negative cases, up from 29.

For a total gain G ≥ 24.5, the share from negative cases is at least 1 − 4/G ≥ 20.5/24.5 = 41/49. This is a lower bound on the share of the **gain**, not on the AUC itself. I reran the calculation by enumerating all half-point totals for each row compatible with rounding to 0.97. No individual scores were reconstructed.

The bound assumes equal pair weights, the same full tested sample in both models and conventional rounding. The main text does not separately confirm complete covariate counts for the fitted curve. I could not verify supplementary Figure S1. Different analysis sets, smoothing or averaging over resamples could invalidate the calculation. The published intervals are for the two AUCs separately. They do not test the difference. Genuine demographic information, referral patterns and fitting to a small sample could all contribute.

## Does the assay alone travel across cohorts?

For a binary result, the AUC equals half the sum of the positive fraction in cases and the negative fraction in nonmanifest carriers. I checked this identity against the pair counts for each sample. Percentages and 95% Wilson intervals below are derived from classified results using z = 1.96. These are descriptive intervals that do not adjust for family clustering.

| G2019S sample | Positive with PD | Positive without manifest PD | Binary AUC, derived | PD excluded by positive-only rule |
| --- | --- | --- | ---: | --- |
| Norway [1, p 3 Table 1] | 8/10 · 80.0% (49.0–94.3) | 1/30 · 3.3% (0.6–16.7) | 265/300 = 0.883 | 2/10 · 20.0% (5.7–51.0) |
| Barcelona [3, pp 3–4 Results, Table 1] | 6/15 · 40.0% (19.8–64.3) | 3/16 · 18.8% (6.6–43.0) | 145.5/240 = 0.606 | 9/15 · 60.0% (35.7–80.2) |
| PPMI [5, pp 411, 413, 415] | 83/123 · 67.5% (58.8–75.1) | 14/159 · 8.8% (5.3–14.2) | 15516/19557 = 0.793 | 40/123 · 32.5% (24.9–41.2) |

**Comparability.** Barcelona recruited cases through Hospital Clínic and collaborating centres and recruited relatives as nonmanifest carriers. The 31 carriers came from 21 families. For its RT-QuIC assay, discordant initial results prompted repeat testing. Methods, Results and Table 1 support 16 nonmanifest carriers despite 15 in the Discussion [3, pp 2–4, 7]. Norway and the multicentre Parkinson’s Progression Markers Initiative (PPMI) used Amprion assays [1, p 2 and 5, pp 409–410]. Identical assay versions, rules and pre-analysis losses cannot be assumed. The PPMI registry lists Trondheim and Hospital Clinic de Barcelona [7, Locations]. Site geography cannot establish participant or specimen independence. No pooling or formal between-study test was attempted.

**Missingness and smell.** In PPMI, 83 is the only integer consistent with 67.5% of 123 after rounding. Three additional LRRK2 PD results were inconclusive. Five inconclusive nonmanifest results were reported across genetic groups without an LRRK2 split in that passage [5, p 411 Results]. Table 2 reports positivity of 89.9% (95% CI 82.7–97.0) in 69 hyposmic cases and 34.7% (21.4–48.0) in 49 normosmic cases. Those rows account for 118 of 123, leaving five outside the displayed split [5, p 411 Table 2, p 412 Figure 1]. Barcelona found no significant smell score difference by assay among cases [3, p 4 Results]. Neither that comparison nor Norway’s AUC independently tests the [PPMI smell-stratified gradient](2026-12-15-OPR-003-barcelona-olfaction.md).

**A denominator clarified.** The earlier Norwegian draft gave upper bounds for the separate genetic regression. The full Results explicitly list 42/44 idiopathic and 8/10 LRRK2 cases positive in that regression, implying 54 participants and four negatives [1, p 4, second Results subsection]. This confirms the bounds and leaves the earlier weighting calculation unchanged. That regression has a different endpoint and sample from the carrier ranking analysis.

## Question for clinical

The case labels underpin the comparison in [1, pp 3–4]. A change in the clinical diagnosis could alter its interpretation. **Among people initially diagnosed with LRRK2 G2019S Parkinson’s, how often was the diagnosis revised after a negative versus positive CSF seed assay, accounting for time observed, loss to follow-up and whether clinicians knew the result?**

The next validation should apply the original model without refitting to a separate cohort, report exact analysis counts and show the ranking contributions by assay status alongside actual eligibility. The present analysis establishes neither later conversion nor treatment response, disease modification or treatment harms.

## Italiano

Nel campione norvegese, due persone con Parkinson e variante G2019S sono risultate negative. Se i due modelli hanno valutato gli stessi 40 portatori con il metodo empirico standard, i confronti che coinvolgono queste due persone spiegano almeno circa l’84% del miglioramento della capacità di distinguere i gruppi. Un criterio di accesso basato sulla positività le escluderebbe entrambe. Il risultato va verificato in un altro campione.

## Español

En la muestra noruega, dos personas con párkinson y la variante G2019S dieron negativo. Si ambos modelos evaluaron a los mismos 40 portadores con el método empírico habitual, las comparaciones que incluyen a esas dos personas explican como mínimo cerca del 84% de la mejora al distinguir los grupos. Exigir un resultado positivo excluiría a ambas. Falta validación independiente.

## Sources and checks

1. [Wiley](https://onlinelibrary.wiley.com/doi/pdfdirect/10.1002/mds.70553) · Theresa Lüth et al. α-Synuclein Seeding Discriminates Between LRRK2 G2019S Variant Carriers with and Without Parkinson’s Disease. Movement Disorders, 2026, published online 28 September, DOI 10.1002/mds.70553, PMID 42806694. Original cohort research. Wiley PDF text, pp 1–2 funding and Norwegian Study Cohort, p 3 Table 1 and Statistical Analysis, p 4 Results (first two subsections), p 6 Financial Disclosures. Figure S1 itself unavailable. Article-level peer review history unverified.
2. [PubMed](https://pubmed.ncbi.nlm.nih.gov/42806694/) · US National Library of Medicine, PubMed. Lüth et al. [1], 2026. Metadata and abstract, Results. Indexed ahead of print without volume, issue or final page range. The abstract gives the combined AUC. The full Results distinguish the two models.
3. [University of Edinburgh PDF](https://www.pure.ed.ac.uk/ws/portalfiles/portal/89495257/Garrido_et_al_2019_Annals_of_Clinical_and_Translational_Neurology.pdf) · Alicia Garrido et al. α-synuclein RT-QuIC in cerebrospinal fluid of LRRK2-linked Parkinson’s disease. Annals of Clinical and Translational Neurology, 2019, 6(6), 1024–1032. DOI 10.1002/acn3.772, PMID 31211166. Peer-reviewed primary cohort article [4]. University of Edinburgh archived PDF text, using printed numbering within that copy, p 2 patient groups, p 3 assay classification and Results, p 4 Table 1 and smell comparison, p 7 Discussion and Conflicts of Interest.
4. [Edinburgh Research Explorer](https://www.research.ed.ac.uk/en/publications/%CE%B1-synuclein-rt-quic-in-cerebrospinal-fluid-of-lrrk2-linked-parkin/) · University of Edinburgh Research Explorer. Garrido et al. [3], 2019. Research output classification and abstract, unpaginated. Same study.
5. [Journal PDF](https://mytohealth.net/wp-content/uploads/2023/05/Siderowf_Lancet-Nerology_2023.pdf) · Andrew Siderowf et al. Assessment of heterogeneity among participants in the Parkinson’s Progression Markers Initiative cohort using α-synuclein seed amplification: a cross-sectional study. The Lancet Neurology, 2023, 22(5), 407–417. DOI 10.1016/S1474-4422(23)00109-6, PMID 37059509. Primary cross-sectional analysis, individual review history unverified. Journal PDF text via MyToHealth, p 407 Summary, pp 409–410 Methods, p 411 Table 2 and Results, p 412 Figure 1, p 413 carrier results and p 415 genotype limitation.
6. [PubMed](https://pubmed.ncbi.nlm.nih.gov/37059509/) · US National Library of Medicine, PubMed. Siderowf et al. [5], 2023. Indexed citation and conflict of interest excerpts, LC-M disclosure. Direct page access limited.
7. [ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT01141023) · Michael J. Fox Foundation for Parkinson’s Research, Study to Identify Clinical, Imaging and Biologic Markers of Parkinson Disease Progression (PPMI). ClinicalTrials.gov, NCT01141023, 2010, update posted 14 November 2023. Registry, unpaginated, Study Overview, Locations for Norway and Spain and Study Record Dates. Site list only, no peer review.

**Funding and interests.** Norway reports GP2 and German Research Foundation support and advisory or consulting relationships including Centogene, Bial, Acurex and Synlab [1, pp 1, 6]. Barcelona investigators declared no competing interests [3, p 7]. PPMI reports Michael J. Fox Foundation and industry support [5, p 407] and author links to Amprion including employment, options and patent interests [6].

**Search record · 17 December 2026, Europe/Rome.** Main baseline `39831f7cfc512d31bf59ad970a7772cd211e6627`. Checked both streams, both dialogue files, opening questions, updates and highlights by identifier, population, time, endpoint and claim. No unanswered question for biomarkers. Earlier work covered positivity, smell and genetic weighting. Searched PubMed-indexed records, Wiley, primary PDFs and ClinicalTrials.gov using combinations of LRRK2, G2019S, seed amplification, CSF, hyposmia, Norway, Barcelona, PPMI, ROC, AUC, external replication and NCT01141023. Used unrestricted searches and `after:2026-12-09 before:2026-12-18` for recent overlap. Filters also returned older records. Checked titles and identifiers including 10.1002/mds.70553, 10.1002/acn3.772, PMID 37059509 and earlier sources including PMID 26852137 with correction, erratum, retraction or expression of concern. No applicable material notice surfaced in the results examined. Journal histories, supplements and separate local registrations remain incompletely verified. Public aggregate data only.
