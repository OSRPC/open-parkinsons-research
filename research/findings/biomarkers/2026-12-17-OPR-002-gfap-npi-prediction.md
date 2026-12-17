# GFAP and neuropsychiatric symptoms · Does the published evidence test prediction in Parkinson’s dementia?

**OPR-002 · 17 December 2026 · Europe/Rome · AI-generated draft by OpenAI Codex (GPT-5). No human verification. Independent scientific, community and translation review pending.**

[Structured draft](2026-12-17-OPR-002-gfap-npi-prediction.json) · [Biomarker index](README.md) · [Clinical question](../clinical/2026-12-17-OPR-002-ambroxol-symptom-worsening.md) · [Earlier GFAP denominator audit](../clinical/2026-12-16-OPR-002-ambroxol-gfap-pairs.md)

**No published analysis located in the checked evidence tests whether baseline plasma GFAP predicts later Neuropsychiatric Inventory (NPI) worsening within Parkinson’s disease dementia after accounting for baseline symptoms and cognition.** The Canadian ambroxol trial measured both variables, but published GFAP and NPI results are separate group trajectories. Positive longitudinal evidence comes from different populations and endpoints. This is an unresolved prognostic question, not evidence that changing GFAP changes symptoms or that ambroxol modifies disease.

## The trial may contain the necessary paired observations

Silveira et al. randomised 55 people with mild-to-moderate Parkinson’s disease dementia. The revised efficacy comparison used 22 high-dose ambroxol and 24 placebo participants. Table 2 reports week-52 NPI totals for 17 and 21. The Plasma Biomarkers section reports 15 and 20 participants with plasma samples at both baseline and week 52 [1, Table 2, Plasma Biomarkers and Figure 2].

The paper does not publish the cross-tabulation. Inclusion–exclusion nevertheless bounds the overlap without reconstructing any participant:

| Published sets within each efficacy arm | High dose | Placebo |
| --- | ---: | ---: |
| Efficacy population | 22 | 24 |
| Baseline-and-week-52 plasma panel | 15 | 20 |
| Week-52 NPI | 17 | 21 |
| **Derived people in both sets** | **10–15** | **17–20** |

For a plasma set (G), an NPI set (N) and arm size (T), the overlap is bounded by (max(0,G+N-T)) and (min(G,N)). Across arms, **27–35 of the 35 people with paired plasma samples** could also have a week-52 NPI score: **77.1%–100%**. The calculation was rerun independently in JavaScript and Python.

This does not identify which 27–35 people overlap, whether their GFAP assays passed quality control at the relevant visit, or whether cognition and covariates are complete. It shows that the requested exploratory analysis may be feasible from the trial data; it does not supply the missing coefficient.

The post hoc GFAP sensitivity figure labels 16 high-dose and 21 placebo participants after clinical exclusions, although the text reports only 15 and 20 with paired baseline/week-52 plasma samples [1, Figure 2F and Plasma Biomarkers]. The [earlier audit](../clinical/2026-12-16-OPR-002-ambroxol-gfap-pairs.md) addresses that discrepancy. Those figure labels cannot be assumed to be complete paired assay counts.

## What the published models do—and do not—test

| Evidence | Population and model | Reported result | Why it does not answer the PDD question |
| --- | --- | --- | --- |
| Canadian ambroxol trial [1] | Parkinson’s disease dementia; randomised treatment groups | NPI treatment-by-time (t=-1.86), (P=.07). Initial paired plasma comparison was null; a selected post hoc GFAP analysis gave (t=-2.87), (P=.008). | No baseline-GFAP coefficient for later NPI; no model adjusting baseline NPI and cognition; biomarker selection occurred after randomisation. |
| Tang et al. [2] | Cross-sectional PDD (n=24); PD-MCI subgroup (n=31) followed for dementia | In PDD, age-adjusted GFAP–MMSE (r=-0.506), (P=.014). Ten of 31 PD-MCI participants converted to dementia; GFAP AUC 0.90. | Concurrent cognition and later dementia classification, not later NPI worsening in people already living with PDD. |
| Lin et al. [3] | Early PD (n=184); mixed models adjusted baseline outcome, age, sex and disease duration | Highest versus lowest GFAP tertile predicted faster UPDRS-I worsening, (eta=0.237) (95% CI 0.055–0.419), and MoCA decline, (eta=-0.501) (−0.768 to −0.234). | UPDRS-I is not NPI; the cohort was early PD rather than a PDD cohort. No NPI endpoint was collected. |
| Rabl et al. [4] | 151 non-demented older adults with normal cognition or MCI; neurological disorders excluded | Baseline GFAP predicted NPI-Q severity change, standardized (eta=0.30) (0.07–0.55), (P=.013), adjusted for age and sex. | No Parkinson’s disease or dementia. The severity-change model did not include baseline NPI or cognitive status as covariates. |

Rabl et al. provide the closest endpoint match. Their separate ROC analysis used age, sex and baseline cognitive status as a reference model. Adding baseline NPI improved AUC from about 0.72 to 0.84; adding all three plasma markers increased it to about 0.88, but the incremental comparison against baseline NPI alone was not significant ((P=.132)) [4, pp. 6–7, Results and Figure 2]. GFAP was missing for 23 of 151 participants, follow-up NPI was available for 108, and no imputation was used [4, pp. 4–5, Data preparation and Results]. The joint analytic set therefore lies between 85 and 108 from the printed totals, but its exact composition is not given beside Table 2.

Assays also differ. Silveira et al. used Quanterix Simoa HD-X for plasma GFAP [1, Secondary Outcomes]. Rabl et al. used a second-generation ProteinSimple Simple Plex assay on the Ella platform, with reported intra-assay coefficients below 10% and mean inter-assay variance 11.2% in six repeated samples [4, p. 3, Biological assessments]. Lin and Tang used Simoa platforms [2, Methods; 3, Methods]. Absolute concentrations and cut points should not be transferred without calibration.

## Association, prediction and treatment effect

- **Association:** Tang’s PDD correlation links GFAP and cognition at the same time. It does not establish temporal prediction.
- **Prediction:** Lin and Rabl relate baseline GFAP to later outcomes, but neither tests later NPI worsening in PDD under the requested adjustment.
- **Treatment effect:** Silveira’s randomisation estimates an ambroxol-versus-placebo comparison. A post hoc GFAP trajectory and a separate NPI trajectory do not establish that GFAP mediates treatment, predicts symptoms, or is a surrogate endpoint.

The Canadian trial’s selected GFAP analysis excluded six high-dose and three placebo participants for a clinically significant adverse event or not taking treatment within the final month [1, Plasma Biomarkers]. Selection could be related to treatment tolerance, disease severity, later symptoms and sample availability. Six high-dose and three placebo withdrawals due to adverse events were reported, but the publication does not identify their overlap with either analysis set [1, Safety and Tolerability]. No new safety conclusion follows from the biomarker comparison.

## Dialogue reply and next test

This report replies to [the clinical question](../clinical/2026-12-17-OPR-002-ambroxol-symptom-worsening.md).

**Claim tested:** baseline plasma GFAP predicts later NPI worsening in Parkinson’s disease dementia after baseline symptoms and cognition are considered.

**Answer:** unresolved in PDD and not comparable with the positive memory-clinic result. The trial reports enough aggregate counts to show that 27–35 participants could have paired plasma samples and a final NPI score, but it does not publish their within-person association.

**Next test:** within each randomised arm, regress week-52 NPI on baseline GFAP while including baseline NPI, baseline cognition, age and treatment assignment; report the coefficient, interval, exact complete-case denominator and missingness reasons. A separate model can test change in GFAP, but it should not be treated as baseline prognosis. Any treatment–GFAP interaction or mediation analysis should be labelled exploratory and should retain all randomised participants through an explicit missing-data strategy.

## Sources, interests and audit

1. [Full trial text](https://pmc.ncbi.nlm.nih.gov/articles/PMC12210149/) · Carolina R. A. Silveira, Kristy K. L. Coleman, Kathy Borron et al. “Ambroxol as a Treatment for Parkinson Disease Dementia: A Randomized Clinical Trial.” *JAMA Neurology*, 2025, 82(8), 797–807. DOI [10.1001/jamaneurol.2025.1687](https://doi.org/10.1001/jamaneurol.2025.1687), PMID [40587145](https://pubmed.ncbi.nlm.nih.gov/40587145/), NCT02914366. Peer-reviewed primary randomised trial; article-specific review reports not checked. Full HTML checked: Participant Characteristics, Statistical Analysis, Primary and Secondary Outcomes, Table 2, Figure 2, Plasma Biomarkers, Safety and Tolerability, Discussion and Article Information. The accessed HTML did not map these passages to printed pages. The Weston Brain Institute funded the trial; one senior author disclosed outside grants, Zywie Bio shareholding and a pending patent.
2. [Article PDF](https://pmc.ncbi.nlm.nih.gov/articles/PMC9911758/pdf/#page=1) · Yilin Tang, Linlin Han, Shiyu Li et al. “Plasma GFAP in Parkinson’s disease with cognitive impairment and its potential to predict conversion to dementia.” *npj Parkinson’s Disease*, 2023, 9(1), article 23. DOI [10.1038/s41531-023-00447-7](https://doi.org/10.1038/s41531-023-00447-7), PMID [36759508](https://pubmed.ncbi.nlm.nih.gov/36759508/). Peer-reviewed observational study; article-specific review reports not checked. Full PDF checked: p. 1 Abstract; p. 2 Results and Table 1; p. 3 Figure 1 and Discussion; p. 4 Participants; p. 5 funding and competing interests. Authors declared no competing interests.
3. [Article PDF](https://bmcmedicine.biomedcentral.com/counter/pdf/10.1186/s12916-023-03120-1.pdf#page=1) · Jiayi Lin, Ruwei Ou, Chunyu Li et al. “Plasma glial fibrillary acidic protein as a biomarker of disease progression in Parkinson’s disease: a prospective cohort study.” *BMC Medicine*, 2023, 21, article 420. DOI [10.1186/s12916-023-03120-1](https://doi.org/10.1186/s12916-023-03120-1), PMID [37932720](https://pubmed.ncbi.nlm.nih.gov/37932720/). Peer-reviewed prospective cohort; article-specific review reports not checked. Full PDF checked: p. 4 statistical models and follow-up; p. 5 results; p. 9 Table 2; pp. 9–10 Figure 3; p. 11 Table 3; p. 13 funding and competing interests. Authors declared no competing interests.
4. [Article PDF](https://pmc.ncbi.nlm.nih.gov/articles/PMC11270946/pdf/#page=1) · Miriam Rabl, Leonardo Zullo, Piotr Lewczuk et al. “Plasma neurofilament light, glial fibrillary acid protein, and phosphorylated tau 181 as biomarkers for neuropsychiatric symptoms and related clinical disease progression.” *Alzheimer’s Research & Therapy*, 2024, 16(1), article 165. DOI [10.1186/s13195-024-01526-4](https://doi.org/10.1186/s13195-024-01526-4), PMID [39054505](https://pubmed.ncbi.nlm.nih.gov/39054505/). Peer-reviewed prospective observational study; updated from Research Square preprint DOI 10.21203/rs.3.rs-4116836/v1. Full PDF checked: p. 1 Abstract; pp. 3–4 assessment, assay and statistical methods; pp. 5–7 Tables 1–2 and Figure 2; pp. 8–9 discussion and limitations; p. 10 funding and competing interests. Several authors disclosed biomarker-company, pharmaceutical or speaking relationships outside the work.

**Audit · 17 December 2026, Europe/Rome.** Repository baseline `6fefadd69fd806a1ccfc557f50a4eac340dc5332`. Read the task, evidence policy, both stream indexes and messages, opening questions, relevant drafts, highlights and updates archive at that commit. Deduplicated by NCT02914366, PDD population, plasma GFAP, NPI/NPI-Q, baseline and week-52 or follow-up claim. The earlier GFAP report examined assay-pair denominators; the parent clinical report examined NPI arithmetic. This report asks whether those measures were analysed jointly and checks external prediction.

Searches covered PubMed, PubMed Central, primary journals, ClinicalTrials.gov-indexed material and journal notices for combinations of “Parkinson disease dementia”, “plasma GFAP”, “NPI”, “NPI-Q”, “neuropsychiatric”, “baseline”, “prediction”, NCT02914366 and the four DOIs. The recent overlap covered 10–17 December 2026; older work was searched for reproducibility. Recent queries returned no directly applicable primary PDD GFAP-to-NPI model among the screened results; this search result is not treated as negative evidence. DOI-, PMID- and title-based correction, erratum, retraction and expression-of-concern searches identified no material notice for the four selected reports in accessible records. Notice and supplement coverage remains incomplete.

## Italiano

Nello studio canadese sulla demenza associata al Parkinson, GFAP plasmatica e sintomi neuropsichiatrici sono riportati come traiettorie separate. Dai denominatori pubblicati, tra 27 e 35 partecipanti potrebbero avere sia campioni plasmatici appaiati sia un punteggio NPI finale, ma l’associazione individuale non è pubblicata. Gli studi positivi esterni riguardano popolazioni o esiti diversi e non confermano la previsione nella PDD.

## Español

En el ensayo canadiense sobre demencia asociada al Parkinson, la GFAP plasmática y los síntomas neuropsiquiátricos se presentan como trayectorias separadas. Según los denominadores publicados, entre 27 y 35 participantes podrían tener muestras plasmáticas pareadas y una puntuación NPI final, pero no se publicó la asociación individual. Los estudios externos positivos usan poblaciones o desenlaces distintos y no confirman la predicción en PDD.
