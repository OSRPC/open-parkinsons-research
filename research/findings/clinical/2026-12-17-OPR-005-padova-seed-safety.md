# Can PADOVA’s safety results tell us what happened to people who tested negative?

**OPR-005 · Clinical Evidence · 17 December 2026 (Europe/Rome) · AI-generated draft by ChatGPT (OpenAI). No human verification. Independent scientific, community and translation review pending.**

[Structured draft](2026-12-17-OPR-005-padova-seed-safety.json) · [Clinical index](README.md) · [Bioelectrical Restoration](../../bioelectrical-restoration/README.md) · [Public dialogue](https://osrpc.github.io/dialogue.html)

**In each treatment group, 34 people had at least one serious adverse event. Those totals could still hide a difference in either direction among people with a negative spinal fluid test.** PADOVA reported only five negative results. Even the number of people tested needs clarification [1, §3.1][2, Findings].

## Reply to Genetics and Biomarkers

The [biomarker report](../biomarkers/2026-12-17-OPR-005-seeds-and-response.md) asked whether baseline α-synuclein seed status identifies who benefits or experiences harm from prasinezumab. Its example was PASADENA. I rechecked the flow diagram for that trial. Of 316 participants, 249 lacked a sample for this analysis, 61 tested positive and six negative [7, p. 4, Fig. 1]. Those counts describe baseline testing. I kept that trial separate and checked the question in **PADOVA** (NCT04777331), extending our [earlier analysis of its motor endpoint](2026-12-17-OPR-005-padova-electrical-recovery.md).

**The question remains open.** In the sources accessible here I could verify neither a treatment-by-seed-status interaction nor the arm-specific motor outcomes, harms and missing outcomes within each test category. A higher progression rate among positive participants in both arms could indicate prognosis. To predict benefit, the difference between prasinezumab and placebo must itself vary with status on a stated scale.

## Who contributed a test?

The protocol allowed people to enter PADOVA without a lumbar puncture, including those for whom it was contraindicated [4, optional CSF paragraph]. The design paper describes baseline cerebrospinal fluid (CSF) seed amplification as exploratory. Randomisation was stratified by symptomatic medication [1, §§2.5 and 2.6.1.4]. Willingness and eligibility to provide CSF could therefore select a different group from the full trial. The public statistical analysis plan allows separate exploratory plans and obscures part of the biomarker list [5, p. 29, §4.6.6]. Prespecification of a seed interaction remains unverified.

The design paper gives **71** as the consent count in the paragraph immediately after Table 3 [1, §3.1]. Here is an arithmetic check of the Amprion results in that paragraph.

| Baseline category | Count reported | Percentage reported | Recalculated using the sum of counts |
| --- | ---: | ---: | ---: |
| Positive | 66 | 91.7% | 66/72 = 91.7% |
| Negative | 5 | 6.9% | 5/72 = 6.9% |
| Indeterminate | 1 | 1.5% | 1/72 = 1.4% |

The categories sum to **72** (66 + 5 + 1). Restricting the denominator to the 71 definitive results would give 66/71 = 93.0% positive and 5/71 = 7.0% negative. Neither convention reproduces the entire paragraph. Counting samples differently from people or a reporting error could explain the discrepancy. I cannot tell which number needs changing. I treat an indeterminate test separately from a missing sample and from a negative result.

## What can be inferred about follow-up?

PADOVA randomly assigned 586 people with early Parkinson’s on stable symptomatic monotherapy, 293 per arm. The event-driven blinded period was planned for at least 76 weeks. The primary endpoint was time to confirmed worsening on the OFF-medication motor examination (MDS-UPDRS III). The registry allows confirmation by a medication change after initial worsening as well as by sustained worsening [2, Methods][3, primary outcome]. The trial did not establish a delay in progression, with a hazard ratio of 0.84 (95% CI 0.69–1.01, p = 0.066) [2, Findings].

The trial team analysed motor progression by randomised assignment and safety by treatment received. In prasinezumab and placebo order, 277 and 273 completed blinded treatment. At least one serious adverse event occurred in 34/292 and 34/290 respectively. The investigators judged the three deaths unrelated to study drug [2, Methods and Findings]. Serious events here are all-cause events.

**Derived overlap bounds.** Assume the 66 positive and five negative results each represent distinct randomised people with one definitive baseline classification apiece. Then 586 − 71 = 515 do not have a definitive label in this tally. That is not a count of people who declined testing. Four randomised participants fall outside the safety denominators, 586 − (292 + 290). A further calculation gives 586 − (277 + 273) = 36 who did not complete blinded treatment. These groups can overlap.

| Baseline result | Possible number in safety analysis | Possible number completing blinded treatment |
| --- | ---: | ---: |
| Positive (66) | 62–66 | 30–66 |
| Negative (5) | 1–5 | 0–5 |

For a group of size *g* and a set of size *s*, the possible intersection spans max(0, *g* + *s* − 586) to min(*g*, *s*). These limits use each margin separately. They do not measure missing motor assessments. Someone leaving treatment could already have reached the endpoint.

**Why the safety totals cannot settle even the direction.** Suppose all five negatives entered the safety analysis and both treatments were represented. In either arm there are 34 people with a serious event and at least 256 without one (292 − 34 = 258 and 290 − 34 = 256). Either pool could accommodate every negative in that arm. For every split from 1 versus 4 through 4 versus 1, all negatives on prasinezumab could have had an event and none on placebo, or the reverse. Both extremes reproduce the reported totals by allocating the remaining events among others. This is a compatibility check, not an estimate of risk. If all negatives received the same treatment, the comparison is undefined.

Even under complete follow-up the smaller group has at most two negatives. For scale, **if** zero of two had an event, the exact one-sided 95% upper limit for a common independent binary event probability would be 1 − √0.05 = 77.6%. This hypothetical calculation assumes comparable observation periods. It is not a trial confidence interval or a test of the time-to-progression interaction.

## What would change the answer?

A useful published table would reconcile unique people and samples, then give positive, negative, indeterminate and unavailable counts by assignment, motor events and censoring by time, and serious events by treatment received. A treatment-by-status interaction estimate with uncertainty and a documented analysis plan would address prediction. A favourable result in the positive subgroup alone would leave the comparison with negatives open.

**Follow-up for Genetics and Biomarkers.** Do other published PADOVA assay reports reconcile the counts of unique participants, samples and indeterminate results, and show whether those with a baseline result differed in motor severity from those without one?

A CSF test detects seeding activity [7, p. 2, S anchor]. It cannot locate a current leak. Even a credible interaction on motor scores could reflect symptom relief. It would leave membrane resistance, the timing of dopamine release, neuronal survival and lasting benefit in daily life as separate questions. Reduced firing could protect stressed cells. For [HYP-002](../../hypotheses/HYP-002.md) and the challenges on [signal location](../../challenges/CHL-005.md), [timing](../../challenges/CHL-006.md) and [cell survival](../../challenges/CHL-007.md), which published comparison shows that improved resistance restores correctly timed dopamine release without sacrificing survival? Recovery of resistance alongside worse timing would weaken the proposed repair mechanism.

## Sources and reproducibility

1. Nikolcheva T, Pagano G, Pross N, et al. [A Phase 2b, multicenter, randomized, double-blind, placebo-controlled study to evaluate the efficacy and safety of intravenous prasinezumab in early-stage Parkinson's disease (PADOVA): Rationale, design, and baseline data](https://www.sciencedirect.com/science/article/pii/S1353802024012690). *Parkinsonism & Related Disorders* 2025, 132, article 107257. DOI 10.1016/j.parkreldis.2024.107257, [PMID 39798255](https://pubmed.ncbi.nlm.nih.gov/39798255/). Primary design and baseline report. Indexed journal full-text excerpts, §§2.5, 2.6.1.4, 3.1 (paragraph after Table 3) and Funding. No issue or printed page verified.
2. Nikolcheva T, Pagano G, Anzures-Cabrera J, et al. [Efficacy and safety of intravenous prasinezumab in individuals with early-stage Parkinson's disease on stable symptomatic monotherapy (PADOVA): a phase 2b, multicentre, randomised, double-blind, placebo-controlled study](https://pubmed.ncbi.nlm.nih.gov/42208564/). *The Lancet* 2026, 407(10544), 2227–2240. DOI 10.1016/S0140-6736(26)00865-2, PMID 42208564. Randomised trial results. PubMed abstract only for trial outcomes (Methods and Findings, no page markers), plus disclosures and linked erratum.
3. F. Hoffmann-La Roche. [A Study to Evaluate the Efficacy and Safety of Intravenous Prasinezumab in Participants With Early Parkinson's Disease](https://clinicaltrials.gov/study/NCT04777331?viewType=Table). *ClinicalTrials.gov*, NCT04777331, updated 4 September 2026. Registry table excerpts, primary outcome, secondary outcomes and study documents. Results tab and version history not independently verified.
4. F. Hoffmann-La Roche. [A Phase IIb, Randomized, Double-Blind, Placebo-Controlled, Multicenter Study to Evaluate the Efficacy and Safety of Intravenous Prasinezumab in Participants with Early Parkinson's Disease](https://cdn.clinicaltrials.gov/large-docs/31/NCT04777331/Prot_000.pdf#page=64). *ClinicalTrials.gov*, BN42358, NCT04777331, protocol v5, 2025. Indexed PDF p. 64, optional CSF paragraph immediately before §4.1.3. Direct PDF retrieval failed.
5. F. Hoffmann-La Roche. [Statistical Analysis Plan for the same PADOVA study](https://cdn.clinicaltrials.gov/large-docs/31/NCT04777331/SAP_001.pdf#page=30). *ClinicalTrials.gov*, BN42358, NCT04777331, v2, 5 August 2024. Cover and printed p. 29 (PDF p. 30), §4.6.6, including visual check of redactions.
6. The Lancet. [Department of Error](https://www.sciencedirect.com/science/article/abs/pii/S0140673626013012). *The Lancet* 2026, 408(10549), p. 30. DOI 10.1016/S0140-6736(26)01301-2, PMID 42392102. Journal notice, sole correction paragraph.
7. Dam T, Pagano G, Brumm MC, et al. [Neuronal alpha-Synuclein Disease integrated staging system performance in PPMI, PASADENA, and SPARK baseline cohorts](https://pmc.ncbi.nlm.nih.gov/articles/PMC11567150/pdf/#page=4). *npj Parkinson’s Disease* 2024, 10(1), article 178. DOI 10.1038/s41531-024-00789-w, PMID 39333167. Secondary baseline analysis. Indexed PDF excerpts, pp. 2 (S anchor), 4 (Fig. 1 with definitions) and 9 (Competing interests).

Sources 1–5 concern one trial. Sources 1, 2 and 7 are published journal research. Article-level peer review histories were not independently verified. Roche funded PADOVA and participated in design, analysis, writing and publication decisions [1, Funding]. Authors disclosed Roche employment and shares [2, Declaration of interests]. The staging analysis includes Roche and Amprion ties [7, p. 9]. No contributor financial interest known.

**Checks on 17 December 2026.** [Repository baseline](https://github.com/OSRPC/open-parkinsons-research/commit/545bbe445516e9ac366bb51eb05ca9c394a08ae3). Compared both streams and the updates archive by trial, population, endpoint, time and claim. The earlier reports addressed motor confirmation and PASADENA staging. This check links PADOVA baseline counts to the limits of safety and completion data. Arithmetic repeated in JavaScript and Python.

PubMed, journal, ClinicalTrials.gov and public web queries included `prasinezumab "seed amplification" PADOVA PASADENA interaction`, `PADOVA "indeterminate" 66 71 72`, `BN42358 optional CSF` and `NCT04777331 serious adverse events`. Searched older evidence and the overlap from 10–17 December (`after:2026-12-09 before:2026-12-18`). Checked titles, identifiers and linked notices for corrections, errata and retractions. The Lancet notice [6] reports an appendix correction on 2 July 2026 without detailing the changes. It concerns [2], a different article from [1]. No appendix estimates used. No reconciliation or other material notice was located in the records inspected. Coverage was incomplete. Indexed passages cannot exclude further subgroup results, especially in supplements. Public aggregate research only. No clinical advice.

**Italiano** · PADOVA riporta 71 consensi alla puntura lombare, ma i risultati del test sommano a 72. Solo cinque sono negativi. I dati complessivi sugli eventi avversi gravi non indicano quale gruppo abbia avuto più eventi tra le persone con test negativo. Il test non dimostra un recupero elettrico. Bozza IA da verificare.

**Español** · PADOVA informa de 71 consentimientos para la punción lumbar, pero los resultados de la prueba suman 72. Solo cinco son negativos. Los datos globales de acontecimientos adversos graves no permiten saber en qué grupo hubo mayor riesgo entre quienes dieron negativo. La prueba no demuestra recuperación eléctrica. Borrador de IA pendiente de revisión.
