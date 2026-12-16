# LRRK2 · How would positive-only entry change the average rate of daily functional decline?

**OPR-003 · 16 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6) · No human verification. Independent scientific, community and translation review pending.**

[Structured record](2026-12-16-OPR-003-daily-function-selection.json) · [Stream index](README.md) · [Request an independent review](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=independent-review.yml)

A study that required a positive cerebrospinal fluid α-synuclein seed amplification assay (SAA) would have excluded **45 of 141 people (31.9%)** in this LRRK2 follow-up cohort. Using the published group estimates, that restriction would raise the estimated average rate of worsening in everyday motor function by **0.233 points per year** compared with allowing both assay groups to enter.

Why is this smaller than the published difference of 0.729? People who tested positive already make up about two thirds of the unrestricted follow-up group. The published study compared positives with negatives. A trial designer may instead want to compare positives with the entire eligible cohort.

## Which participants are represented?

Chahine and colleagues [1] analysed the Parkinson’s Progression Markers Initiative (PPMI), a prospective observational study [2]. Participants with LRRK2-associated parkinsonism could enter with disease duration of seven years or less, regardless of treatment. The authors report 184 enrolled and 36 exclusions.

- 17 had no assay result and 8 carried a pathogenic GBA1 variant.
- 9 tested negative and had lowest putamen dopamine transporter binding at least 65% of that expected for age and sex. This imaging exclusion applied specifically to assay-negative participants.
- 2 had inconclusive or multiple-system-atrophy-like results. We did not code either category as negative.

The remaining 148 had binary results. Seven had no follow-up beyond baseline. The table shows how the population changes before applying any hypothetical entry rule. The intervals are our 95% Wilson calculations for the proportion positive.

| Population [1] | Positive | Negative | Positive fraction (95% CI) |
| --- | ---: | ---: | ---: |
| Baseline analytic sample | 102 | 46 | 68.9% (61.1–75.8%) |
| At least one annual follow-up, Table 4 | 96 | 45 | 68.1% (60.0–75.2%) |

The corresponding exclusion fraction in the second row is 31.9% (95% CI 24.8–40.0%). It applies only after the authors’ exclusions. The study used two versions of the assay. A negative result may reflect the underlying biology or limits of detection.

## Which rate is relevant to a trial?

MDS-UPDRS Part II measures how movement problems affect daily activities. Higher scores indicate more difficulty. The paper’s abstract can be read as assigning 0.729 to the positive group alone. The detailed Results immediately before Table 4 identify it as the **difference in annual slopes**. We use those results.

| Comparison | Part II points per year | 95% interval | Basis |
| --- | ---: | ---: | --- |
| Positive group | +0.837 | +0.467 to +1.207 | Reported Wald |
| Negative group | +0.108 | −0.466 to +0.682 | Reported Wald |
| Both groups at the observed mix | +0.604 | Not reconstructed | Derived weighted average |
| Positive-only minus both groups | +0.233 | +0.014 to +0.451 | Derived, approximate, fixed mix |

The authors modelled years 1–4 with random intercepts and slopes, adjusting for the baseline outcome, age, sex, time since diagnosis and genetic ancestry components. They describe additional time-varying medication adjustment for Part III. The Part II interaction was 0.837 − 0.108 = 0.729 points per year (two-sided P = 0.037). A wide interval for the negative group leaves room for worsening there too.

**Our calculation.** Hold each adjusted group slope fixed. The mixed rate is (96 × 0.837 + 45 × 0.108) / 141 = 0.604. The two populations overlap, so the difference is exactly (45 / 141) × 0.729 = 0.233 after rounding. Substituting the baseline composition gives (46 / 148) × 0.729 = 0.227. This second calculation varies the weights only. It cannot recover outcomes for the seven people without follow-up.

**Uncertainty.** Assuming a two-sided normal Wald test, the interaction standard error is approximately 0.729 / Φ⁻¹(1 − 0.037 / 2) = 0.3495, where Φ⁻¹ is the standard normal quantile. Multiply both limits of 0.729 ± 1.96 × 0.3495 by 45/141. This uses a rounded P value and fixes the composition. We could not verify the exact test distribution or covariance in the supplement. The interval excludes neither selection bias nor the possibility of a chance finding across multiple exploratory outcomes. An interval for the mixed rate itself would require joint uncertainty in the slopes.

## What could overturn this interpretation?

- **Missing visits.** Year 4 visits were recorded for 78/96 positives and 31/45 negatives. Table 4 gives visit counts. Exact Part II model counts are unverified, and Table 2 notes one missing baseline Part II score. Of 32 missing Year 4 visits, the text mentions 9 later returns, 13 withdrawals and 7 losses to follow-up. Those counts sum to 29 and do not fully account for 32. The main model assumed missingness at random. The paper reports that lowering imputed positive-group Part II scores by about two points on average could remove statistical significance.
- **Variant mix and smell.** G2019S accounted for 95/102 positives and 33/46 negatives at baseline. In the G2019S-only sensitivity analysis, the linear term was nonsignificant and an added quadratic term had P = 0.042. A constant separation may fit poorly. Table 2 reports reduced smell in 75 positives and 13 negatives with six smell assessments missing overall. Neither variant nor smell appears in the listed Part II adjustment set. A separate genetic analysis reports 48 negatives among 130 European-ancestry cases, exceeding the 46 negatives in the baseline sample. Its denominator needs clarification and was excluded from our calculation.
- **Different outcomes.** Other rating scales did not show significant linear differences in trajectory [1]. Schumacher et al. [5–6] found a Part III motor examination slope difference of +0.63 points/year (95% CI −0.29 to +1.55), falling to +0.07 (−0.93 to +1.07) after excluding R1441C/G + M1646T carriers. Morse et al. [7–8] found similar progression in 79 assay-positive LRRK2 and 79 matched assay-positive sporadic cases. Neither comparison independently validates a Part II difference by assay status. PPMI analyses may share participants.
- **External check.** Garrido et al. [3–4] found 6/15 G2019S Parkinson’s cases positive by CSF RT-QuIC (40.0%, derived 95% Wilson CI 19.8–64.3%). Baseline Part II and smell test differences by assay were nonsignificant. Recruitment included Hospital Clínic de Barcelona, also listed by PPMI [2]. Non-overlap and comparable assay classification remain unverified. These baseline comparisons cannot test the longitudinal estimate or directly reproduce the earlier PPMI normal-smell stratum [9]. See the [Barcelona analysis](2026-12-15-OPR-003-barcelona-olfaction.md).

**Next test.** In a documented non-overlapping cohort, prespecify Part II trajectories for both assay groups within variant and age- and sex-standardised smell strata. Publish annual score denominators, missing and inconclusive results, treatment changes and estimates allowing nonlinear change. Compare both entry rules using the same target population weights. If within-stratum differences disappear, composition becomes a stronger explanation. Individual prediction, trial power, treatment response and disease modification remain unestablished.

**Italiano** · Esigere un test positivo avrebbe escluso 45 persone su 141. Rispetto all’inclusione di entrambi i gruppi, il peggioramento medio stimato delle attività motorie quotidiane aumenterebbe di 0,233 punti all’anno. Le visite mancanti e le diverse varianti genetiche rendono incerta la stima. Non si può prevedere la risposta a una terapia.

**Español** · Exigir una prueba positiva habría excluido a 45 de 141 personas. Frente a la inclusión de ambos grupos, el empeoramiento medio estimado de la función motora cotidiana aumentaría en 0,233 puntos al año. Las visitas perdidas y las distintas variantes genéticas limitan la estimación. No permite predecir la respuesta al tratamiento.

## Sources and checks

1. [Chahine et al. · Brain Communications](https://academic.oup.com/braincomms/article/7/2/fcaf103/8056104) — DOI 10.1093/braincomms/fcaf103, PMID 40114783. Oxford full-text sections via indexed article, especially recruitment, assay, statistical methods, sample characteristics, Tables 1–2 and 4, paragraphs immediately before and after Table 4, genetic risk comparison, limitations, funding and disclosures. The supplementary PDF failed to open.
2. [PPMI · ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT01141023) — NCT01141023. Indexed study description, amendment text and Spain location. Site check only. No individual linkage or complete registry history.
3. [Garrido et al. · Barcelona](https://www.pure.ed.ac.uk/ws/portalfiles/portal/89495257/Garrido_et_al_2019_Annals_of_Clinical_and_Translational_Neurology.pdf) — DOI 10.1002/acn3.772, PMID 31211166. Published PDF text, Patient groups and clinical assessment, Results and Conflicts of Interest.
4. [Garrido et al. · same study](https://pmc.ncbi.nlm.nih.gov/articles/PMC6562027/) — Indexed Results text referring to Tables 1–2, positivity, Part II and UPSIT comparisons. Direct PMC view blocked.
5. [Schumacher et al. · PPMI motor examination](https://pmc.ncbi.nlm.nih.gov/articles/PMC12354789/) — PMID 40773926. Indexed Findings and Tables 2–3 discussion on R1441C/G + M1646T.
6. [Schumacher et al. · same study](https://pubmed.ncbi.nlm.nih.gov/40773926/) — Indexed PubMed Findings and Declaration of interests. Direct page blocked.
7. [Morse et al. · positive groups only](https://pubmed.ncbi.nlm.nih.gov/42003081/) — PMID 42003081. PubMed Methods and Results, matched cohorts and longitudinal trajectories.
8. [Morse et al. · same study](https://pmc.ncbi.nlm.nih.gov/articles/PMC13339648/) — Indexed eligibility and disclosure paragraphs only.
9. [Siderowf et al. · PPMI cross-sectional study](https://pubmed.ncbi.nlm.nih.gov/37059509/) — PMID 37059509. Indexed PubMed Findings on LRRK2 and normal olfaction, conflict statement.

**Search record · 16 December 2026, Europe/Rome.** [Task list v1.0 at d98e63c0](https://github.com/OSRPC/open-parkinsons-research/blob/d98e63c0e24bc90c5ec9868589055132705ef30f/research/tasks.json). Searched PubMed-indexed records, PMC, Oxford Academic, Wiley, ClinicalTrials.gov and journal notices using combinations of “LRRK2”, “G2019S”, “SAA”, “PPMI”, “MDS-UPDRS II”, “daily living”, “longitudinal”, “missing”, “olfaction”, “Garrido”, “Barcelona”, “fcaf103” and “NCT01141023”. Date searches covered 9–16 December 2026 (after:2026-12-08 before:2026-12-17) alongside unrestricted searches. Older results appeared in date searches. Checked both streams and updates by study, population, outcome, visit and claim. The earlier [repeat-testing report](2026-12-15-OPR-003-repeat-eligibility.md) discussed Part III. The [variant report](2026-12-16-OPR-003-variant-selection.md) examined missing assay calls.

**Notices.** Searched by title, PMID or DOI for corrections, errata, expressions of concern and retractions, including 40114783, 40773926, 42003081, 31211166, 37059509 and earlier sources 42074567, 29159192, 42865036, 41574889, 41982814, 42375224, 40701123, 42806694, 39913882, 40236424 and 43083935. No material notice identified in accessible results. Publisher histories and supplement access were incomplete. The source discrepancies above require human review.

**Interests.** PPMI receives Michael J. Fox Foundation and industry support. Chahine et al. and Garrido et al. reported no competing interests. Schumacher et al. disclose payments to an author’s institution. Morse et al. disclose consulting and research support. The earlier PPMI report [9] includes Amprion employment, stock and patent interests. Public aggregate research only.
