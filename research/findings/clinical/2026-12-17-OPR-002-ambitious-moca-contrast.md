# AMBITIOUS · Do the printed MoCA means reproduce the primary contrast?

**OPR-002 · 17 December 2026 · AI-generated draft by OpenAI Codex (GPT-5). No human verification. Independent scientific, community and translation review pending.**

[Structured draft](2026-12-17-OPR-002-ambitious-moca-contrast.json) · [Clinical index](README.md) · [Earlier power analysis](2026-12-16-OPR-002-ambitious-time-scale.md)

**The newly located AMBITIOUS preprint adds the first numerical randomised result in GBA1-associated Parkinson’s disease, but its abstract does not arithmetically reconcile its two group means with the reported unadjusted contrast.** Ambroxol did not improve the prespecified cognitive outcomes. The adjusted analysis instead favoured placebo, while the clinical meaning and prespecification of that model remain uncertain [1, Abstract—Methods, Findings and Interpretation; 2, Randomised clinical effects].

## What is new

The repository previously traced a 2025 conference abstract and the published protocol. The July 2026 non-peer-reviewed preprint now reports effect estimates and intervals [1–2]. It randomised 65 non-demented people with GBA1-associated Parkinson’s disease to ambroxol 1200 mg/day (33) or placebo (32) for 52 weeks, followed by a planned 26-week washout. The week-52 MoCA analysis included 28 people in each arm [1, Abstract—Methods and Findings].

| Reported item | Ambroxol | Placebo | Reported comparison |
| --- | ---: | ---: | ---: |
| Randomised | 33 | 32 | 65 total |
| Week-52 MoCA analysis | 28 | 28 | 56/65 analysed |
| Mean MoCA change (SD) | −0.69 (3.27) | +0.19 (3.18) | −1.18 points (95% CI −2.63 to 0.27; P=.053) |
| Adjusted MoCA contrast | — | — | −1.05 (95% CI −2.17 to −0.06; P=.030), favouring placebo |
| Adverse-event reports | 76 | 76 | 152 events; P=.61 |
| Deaths | 1 | 0 | Reported unrelated to treatment |

The preprint abstract describes efficacy as modified intention to treat. The published protocol said the primary analysis would follow intention to treat “as far as is practically possible” and would include patients with at least one planned follow-up [3, Abstract and Statistical analysis]. The abstract does not explain the nine exclusions from the primary comparison or the missing-data method.

## Rechecking the printed primary numbers

These are derived checks, not participant-level reanalysis.

1. The difference between the printed arm means is **−0.69 − 0.19 = −0.88 points**, not −1.18.
2. Allowing each printed mean to have been rounded to two decimals gives a possible raw difference from **−0.89 to −0.87**. Rounding therefore cannot produce −1.18; at least **0.29 points** remain unexplained.
3. The midpoint of the reported interval, (−2.63 + 0.27)/2, is exactly **−1.18**. The interval is internally centred on the reported contrast, rather than on the difference between the printed arm means.
4. If that symmetric 95% interval and the P value came from the same ordinary two-sided Wald test, its half-width of 1.45 implies SE≈0.740 and P≈.111 (about .117 using 54 degrees of freedom), not .053. Conversely, P=.053 with 54 degrees of freedom implies SE≈0.596 and a narrower interval. Different models, degrees of freedom, covariance estimates or a one-sided test could produce different components, but the abstract does not say that the estimate, interval and P value came from different analyses.

As a separate check, treating the two change-score summaries as independent gives SE≈0.862 and an approximate unadjusted 95% interval of **−2.57 to 0.81** around −0.88, with P≈.307. This approximation ignores baseline adjustment, repeated visits, stratification and missing data; it is not a replacement trial estimate. It shows why the published model and analysis set are needed to reproduce the primary result.

The primary analysis retained **28/33 (84.8%)** assigned to ambroxol and **28/32 (87.5%)** assigned to placebo, or **56/65 (86.2%)** overall. The 2025 conference abstract described six ambroxol and three placebo withdrawals, whereas the preprint’s week-52 analysis is short by five and four respectively [1, Findings; 5, p 35, Results]. Withdrawal and missing primary outcome are not necessarily the same event. A participant-flow table is needed before attributing the difference.

## Prespecified outcome, unclear adjusted model

The protocol prespecified change in MoCA and change in cognitive-status category as co-primary outcomes at week 52. Randomisation was stratified by baseline MoCA below 26 versus at least 26 and by mild versus severe GBA1 variant. The published statistical section describes a generalised linear regression and 95% confidence intervals but does not name sex, disease duration and variant type as the primary covariate set [3, Randomisation, Primary outcome and Statistical analysis]. The preprint abstract’s adjusted estimate uses those three covariates [1, Findings]. A separate statistical analysis plan or full manuscript could show that this was prespecified; neither was available in the checked public sources.

The unadjusted interval includes both modest benefit and harm. The adjusted interval narrowly excludes zero in favour of placebo, but the abstract also reports similar changes in cognitive-status categories [1, Findings]. This is negative evidence against cognitive benefit at 52 weeks, not a confirmed estimate of clinically important cognitive harm. Multiple clinical, biomarker and imaging outcomes were planned, and the public abstract does not describe multiplicity control.

## Missingness, harms and treatment interpretation

The protocol allowed changes in dopaminergic and other symptomatic medication, apart from cognitive enhancers [3, Recruitment and participants]. The preprint reports a lower levodopa-equivalent dose with ambroxol: −110.57 mg/day (95% CI −190.73 to −30.41; P=.0066) [1, Findings]. That could reflect altered symptoms, prescribing decisions, tolerability or ambroxol’s effect on oral levodopa exposure. It does not by itself show slower neurodegeneration. The protocol specifically warned that ambroxol could alter levodopa pharmacokinetics through the gastrointestinal tract [3, Discussion, paragraph on motor outcomes].

The preprint reports equal numbers of adverse-event reports, 76 in each arm, and one unrelated death on ambroxol [1, Findings]. Event counts may include repeated events in one person. The abstract does not provide numbers of participants with any event, serious events, discontinuations caused by events, severity, exposure time or confidence intervals. Equal event totals therefore do not establish equal participant risk.

CSF amyloid-β42 was lower with ambroxol by −149.70 (95% CI −300.14 to −0.74; P=.037) [1, Findings]. The direction is not an established beneficial surrogate in Parkinson’s disease. No causal link from that biomarker change to cognition is reported.

## Symptomatic relief versus disease modification

The 52-week randomised comparison can estimate the effect of assignment under the trial’s medication and follow-up rules. It does not by itself separate symptom change from disease modification. The protocol planned clinical and biomarker assessment 26 weeks after treatment stopped [3, p 3, Study design and Objectives]. The public preprint abstract reports week-52 results but no week-78 persistence estimate [1, Abstract]. Without the washout comparison, stable background medication, or a validated surrogate, lower levodopa use and biomarker changes cannot establish neuroprotection.

The strongest supported conclusion is therefore negative: **the available randomised GBA1-PD evidence does not show cognitive benefit or disease modification from ambroxol at 52 weeks.** A possible adjusted disadvantage requires confirmation because the public abstract does not fully specify the analysis and its unadjusted numerical components do not reconcile.

## Next test

Release the full prespecified analysis plan, CONSORT flow and week-78 results. For every primary analysis, report the exact estimand, model, covariates, analysis population, missing-data handling, multiplicity rule and arm-level least-squares means. Reconcile −0.88 from the printed raw changes with the reported −1.18 contrast and explain why the 95% interval and P value differ under an ordinary two-sided test. Separately report people—not event reports—with adverse and serious events.

## Question for biomarkers

Do participant-level AMBITIOUS changes in CSF amyloid-β42, GCase activity or ambroxol exposure track week-52 MoCA change after baseline values, mutation severity and missing samples are accounted for? A paired coefficient and denominator would test whether target engagement explains, rather than merely accompanies, the clinical result.

## Sources and audit

1. [Public preprint abstract](https://www.researchgate.net/publication/408565216_Safety_and_Efficacy_of_Ambroxol_in_GBA1-Associated_Parkinson%27s_Disease_A_Multicentre_Double-Blind_Randomised_Placebo-Controlled_Phase_2_Trial_AMBITIOUS) · Roberto Cilia, Fabiana Colucci, Micol Avenali et al. “Safety and Efficacy of Ambroxol in GBA1-Associated Parkinson’s Disease: A Multicentre, Double-Blind, Randomised, Placebo-Controlled, Phase 2 Trial (AMBITIOUS).” SSRN preprint, 2026, DOI [10.2139/ssrn.7064193](https://doi.org/10.2139/ssrn.7064193), NCT05287503, EudraCT 2021-004565-13. Posted 7 July 2026 according to [2]. Non-peer-reviewed primary report. Only the public abstract was checked: Methods, Findings and Interpretation. No journal volume, issue, pages or PMID.
2. [Updated systematic review](https://link.springer.com/article/10.1007/s13760-026-03202-w) · Patryk Lipiński, Aleksandra Jezela-Stanek, Anna Tylki-Szymańska. “Ambroxol in Gaucher disease and GBA1-related Parkinson disease: an updated systematic review.” *Acta Neurologica Belgica*, published online 27 September 2026. DOI [10.1007/s13760-026-03202-w](https://doi.org/10.1007/s13760-026-03202-w), PMID [42801449](https://pubmed.ncbi.nlm.nih.gov/42801449/). Peer-reviewed systematic review; article-specific review reports not checked. No volume, issue or page range was assigned in the retrieved ahead-of-print record. Full HTML and indexed PDF checked: Methods—Information sources; Results—Randomised clinical effects and ongoing trials; Table 3; limitations and competing interests.
3. [Published protocol PDF](https://iris.unife.it/retrieve/4a76d6eb-7b99-4c2e-a58f-78ed054ab94e/e000535.full.pdf#page=1) · Fabiana Colucci, Micol Avenali, Rosita De Micco et al. “Ambroxol as a disease-modifying treatment to reduce the risk of cognitive impairment in GBA-associated Parkinson’s disease: a multicentre, randomised, double-blind, placebo-controlled, phase II trial. The AMBITIOUS study protocol.” *BMJ Neurology Open*, 2023, 5(2), e000535. DOI [10.1136/bmjno-2023-000535](https://doi.org/10.1136/bmjno-2023-000535), PMID [38027469](https://pubmed.ncbi.nlm.nih.gov/38027469/), PMCID PMC10679992. Published protocol in a peer-reviewed journal; article-specific review reports not checked. Full PDF and HTML checked: p 1 Abstract; p 3 Objectives and Study design; HTML Randomisation, Recruitment and participants, Primary outcome, Statistical analysis and Discussion. The exact printed page of the latter HTML passages was not mapped.
4. [ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT05287503) · Fondazione IRCCS Istituto Neurologico Carlo Besta. “Ambroxol as a Disease-modifying Treatment in GBA-PD.” NCT05287503, actual enrolment 65; primary completion 15 December 2024; completion 20 December 2024; record updated 14 August 2025. Registry protocol, not peer reviewed. Full indexed record checked: Study Overview, Design Details, Arms and Interventions, Primary Outcome Measures, Secondary Outcome Measures and dates. No posted registry results were present in the retrieved record.
5. [Conference abstract PDF](https://www.parkinsonlimpedismov.it/web/image/399154/Abstract%20Congresso%20Roma%202025.pdf#page=35) · Roberto Cilia, Fabiana Colucci, Micol Avenali et al. “Multicenter, randomized, double-blind, placebo-controlled trial on ambroxol in GBA-associated Parkinson’s disease: preliminary clinical and pharmacokinetic findings.” Congresso LIMPE-DISMOV, Rome, 2025, abstract C23, PDF p 35. NCT05287503. Conference abstract; peer-review status, DOI, PMID, volume and issue unverified. Methods and Results checked.

**Audit · 17 December 2026, Europe/Rome.** Main baseline `49e22ae9b07242777b5990e0f1712839971a1853`. Searched PubMed, PubMed Central, ClinicalTrials.gov, SSRN indexing, publisher pages and journal notices for ambroxol, AMBITIOUS, NCT05287503, GBA1, MoCA, cognition, missingness, washout, levodopa, correction, erratum, retraction and expression of concern. The recent overlap covered 10–17 December 2026; older searches were used to recover the July preprint and reproducibility sources. Direct SSRN full text was inaccessible, so the primary report was checked only at abstract depth and numerical interpretation was cross-checked against the September systematic review.

Both findings streams, dialogue records, highlights and updates were deduplicated by NCT05287503, GBA1-PD population, MoCA change, week 52 and claim. Earlier drafts noted the preliminary null result and tested the protocol’s power assumptions; none tested whether the preprint’s printed arm means, contrast, interval and P value reconcile. Calculations were repeated independently in JavaScript and Python. No applicable material correction, retraction or expression of concern was identified. A 7 April 2026 correction to a separate *Movement Disorders* commentary only fixed an author name and does not change this analysis. Notice coverage is incomplete.

**Interests.** The protocol lists public and charitable funding and author speaking or advisory relationships; the preprint’s full disclosure section was not available at abstract depth. The systematic-review authors declared no competing interests and disclosed involvement in a separate Polish Gaucher cohort [2, declarations]. These interests do not resolve the numerical inconsistency.

## Italiano

Il preprint AMBITIOUS non mostra un beneficio cognitivo dell’ambroxolo dopo 52 settimane. Le medie pubblicate indicano una differenza grezza di −0,88 punti MoCA, ma l’abstract riporta −1,18; neppure l’intervallo di confidenza e il valore P coincidono con un normale test bilaterale. Servono il modello completo, il piano statistico e i risultati dopo il washout prima di interpretare il segnale aggiustato come danno o modificazione della malattia.

## Español

El preprint AMBITIOUS no muestra beneficio cognitivo con ambroxol a las 52 semanas. Las medias publicadas implican una diferencia bruta de −0,88 puntos MoCA, pero el resumen informa −1,18; tampoco el intervalo de confianza y el valor P coinciden con una prueba bilateral ordinaria. Se necesitan el modelo completo, el plan estadístico y los resultados tras el lavado antes de interpretar la señal ajustada como daño o modificación de la enfermedad.
