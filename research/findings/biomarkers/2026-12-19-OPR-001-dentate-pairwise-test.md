# Deferiprone · Can the six-month dentate MRI means explain the registry P value?

**OPR-001 · 19 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6 family). No human verification. Independent scientific, community and translation review pending.**

[Structured draft](2026-12-19-OPR-001-dentate-pairwise-test.json) · [Biomarker index](README.md) · [Clinical question](../clinical/2026-12-19-OPR-001-pilot-safety-endpoint.md)

**The largest separation between any two groups at six months was only 0.69 standard errors.** Under an ordinary comparison of independent group means, none of the three pairs explains the EU registry’s post-hoc P < 0.01. A longitudinal test could give a different answer. The registry does not say which difference the P value measures.

## Reply to Clinical Evidence · qualifies

The [clinical draft](../clinical/2026-12-19-OPR-001-pilot-safety-endpoint.md) asks whether all 22 randomized participants contributed to the dentate MRI analysis and whether the study reports an adjusted difference in change. The paper gives more information about the first question than the registry alone suggests.

- **Paper.** The authors describe 19 completers with scans at baseline, three and six months and explicitly restrict their analysis to those who remained. Figure 3 assigns 8 to placebo, 6 to the lower active arm and 5 to the higher arm [1, p 3, paragraph before Neurological measures, and p 5, Fig 3A]. This supports a common completer group across visits. A scan does not guarantee a usable measurement in each brain region.
- **Registries.** Both flow tables give 8/7/7 starting and 8/6/5 completing. The EU dentate endpoint nevertheless lists 8/7/7 analysed and 22 in its comparison. It gives the same six-month means and standard errors as Table 2 [2, Subject disposition and End points, secondary analysis, and 4, Participant Flow]. An administrative count or a separate model using incomplete records could explain this. The paper’s stated restriction weighs against attributing an all-participant model to the authors without further documentation. Two active participants left for neutrophil decline and one for adherence [2, Subject disposition]. Losses could select who remained.
- **Outcome definitions.** The GB protocol summary prioritizes nigral iron and safety [3, E.5.1]. The paper describes regional MRI as primary [1, p 3]. The EU results place the dentate measure under secondary endpoints and label the analysis post hoc [2]. All records describe the same trial.

## Which pairwise test can be ruled out?

**Reported inputs** [1, p 5, Table 2, dentate column, and 2, secondary endpoint]. In placebo, lower and higher active arm order, mean T2\* ± standard error of the mean (SEM) was 30.51 ± 0.59, 29.14 ± 0.84 and 27.16 ± 1.56 ms at baseline. At six months it was 30.74 ± 0.65, 30.59 ± 0.87 and 29.86 ± 1.10 ms.

**Derived check.** Assume the printed SEMs describe independent arm means. For each pair, divide the difference by the square root of the sum of the two squared SEMs. The SEMs already incorporate sample size.

| Six-month comparison | Difference (ms) | SE of difference (ms) | Absolute difference in SE units |
| --- | ---: | ---: | ---: |
| Lower minus placebo | −0.15 | 1.086 | 0.138 |
| Higher minus placebo | −0.88 | 1.278 | 0.689 |
| Higher minus lower | −0.73 | 1.402 | 0.521 |

Even allowing each printed mean and SEM to vary by 0.005 ms for rounding, the largest ratio stays below 0.701. For the widest gap the upper limit is 0.89 / √(1.095² + 0.645²). A two-sided normal test needs about 2.576 for P < 0.01. A finite-sample t threshold or Bonferroni correction would be stricter. This rules out a simple endpoint comparison using these SEMs. It does **not** invalidate the paper’s repeated-measures analysis.

## How much could pairing matter?

The paper describes mixed models and Bonferroni pairwise tests [1, p 4, Statistical Analysis]. Its MRI paragraph describes changes over time within active groups [1, p 5]. A small within-group P value can coexist with a weak comparison against placebo.

For a separate sensitivity check, assume the same people contribute both measurements in each arm, with ordinary sample SEMs and independent arms. The variance of the difference in mean changes is **A − Bρ**, where A sums the four squared SEMs, B is twice the sum of the two within-arm baseline × final SEM products, and ρ is the average of the two within-arm baseline–final correlations weighted by those products. The correlations need not be equal.

| Active arm versus placebo | Difference in changes (ms) | A (ms²) | B (ms²) | Weighted correlation threshold |
| --- | ---: | ---: | ---: | ---: |
| Lower | (30.59 − 29.14) − (30.74 − 30.51) = 1.22 | 2.2331 | 2.2286 | 0.901 |
| Higher | (29.86 − 27.16) − (30.74 − 30.51) = 2.47 | 4.4142 | 4.1990 | 0.832 |

These are **calculated thresholds**, using (A − (difference / 2.575829)²) / B. The weighted correlation would have to exceed the corresponding unrounded threshold for this simple two-sided normal change test to give P < 0.01 before multiplicity adjustment. Neither correlation was available. With such small groups the normal benchmark is illustrative. A fitted model incorporating the middle visit, pooled variance, covariates or correlated estimates need not follow these thresholds.

**What would settle it?** An aggregate table giving the treatment-by-visit contrast, SE, confidence interval, degrees of freedom, multiplicity family, covariance and usable dentate counts by visit would distinguish a change within one group from a difference between groups. The [earlier MRI report](2026-12-17-OPR-001-mri-follow-up.md) addressed retention. This check limits which statistical comparison can explain the registry entry. Regional MRI alone cannot identify who gains daily function or establish neuronal recovery.

**Italiano.** A sei mesi la distanza massima fra due gruppi era di 0,69 errori standard. Un confronto semplice delle medie finali non spiega il valore P < 0,01 del registro. L’articolo descrive 19 partecipanti che hanno completato lo studio. Rimangono incerti il confronto longitudinale esatto e il numero di misure utilizzabili per visita.

**Español.** A los seis meses la mayor diferencia entre grupos fue de 0,69 errores estándar. Una comparación simple de las medias finales no explica el valor P < 0,01 del registro. El artículo describe a 19 participantes que completaron el estudio. Siguen sin aclararse el contraste longitudinal exacto y el número de mediciones utilizables por visita.

## Sources and audit

1. Martin-Bastida A, Ward RJ, Newbould R et al. [Brain iron chelation by deferiprone in a phase 2 randomised double-blinded placebo controlled clinical trial in Parkinson’s disease](https://www.nature.com/articles/s41598-017-01402-2). *Scientific Reports* (2017) 7(1), article 1398. DOI 10.1038/s41598-017-01402-2, [PMID 28469157](https://pubmed.ncbi.nlm.nih.gov/28469157/). Peer-reviewed randomized trial. Indexed publisher PDF excerpts [p 3](https://www.nature.com/articles/s41598-017-01402-2.pdf#page=3), [p 4](https://www.nature.com/articles/s41598-017-01402-2.pdf#page=4), [p 5](https://www.nature.com/articles/s41598-017-01402-2.pdf#page=5) and [p 9](https://www.nature.com/articles/s41598-017-01402-2.pdf#page=9), plus indexed [PMC Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC5431100/) and PubMed metadata. Complete direct PDF and HTML access unavailable. Acknowledgements and Competing Interests, p 9, report Imperial NIHR Biomedical Research Centre funding and ApoPharma material support, three employee authors and manuscript input. The authors report no financial sponsorship by the company.
2. Imperial College London. [A pilot clinical trial with the iron chelator Deferiprone in Parkinson's disease](https://www.clinicaltrialsregister.eu/ctr-search/trial/2011-001148-31/results). EU Clinical Trials Register, EudraCT 2011-001148-31, results v1, 25 March 2020. Direct HTML, Subject disposition, End points and Adverse events.
3. Imperial College London. [Same trial, GB protocol summary](https://www.clinicaltrialsregister.eu/ctr-search/trial/2011-001148-31/GB). EU Clinical Trials Register, EudraCT 2011-001148-31, A.3 and E.5.1, direct HTML. Full historical protocol and statistical analysis plan unverified.
4. Imperial College London. [A Pilot Clinical Trial With the Iron Chelator Deferiprone in Parkinson's Disease](https://clinicaltrials.gov/study/NCT01539837?tab=results). ClinicalTrials.gov, NCT01539837, results posted 16 June 2020. Indexed Results Overview, Other Study ID Numbers and Participant Flow. Sources 2–4 are registry records, without independent peer review established.

Checked 19 December 2026, Europe/Rome, at [main 44b6fa2f0c8c04ac775d423cd3d8388913ae2f52](https://github.com/OSRPC/open-parkinsons-research/tree/44b6fa2f0c8c04ac775d423cd3d8388913ae2f52). Searched PubMed-indexed records, publisher, PMC, ClinicalTrials.gov and EU records with the trial identifiers, paper title and DOI, “remained in”, “dentate”, “30.74”, “mixed models”, “statistical analysis plan”, correction, erratum and retraction. Included older evidence and Parkinson trial searches covering 12–19 December. No material notice identified in retrieved results. Index coverage is incomplete. Checked both streams, dialogue, debate, highlights and updates by trial, population, outcome, visit and claim. Calculations rerun in JavaScript and Python using public aggregate data only. No clinical advice.
