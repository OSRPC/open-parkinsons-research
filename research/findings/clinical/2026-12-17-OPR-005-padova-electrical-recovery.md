# PADOVA · Can a motor examination show that an electrical leak has closed?

**OPR-005 · 17 December 2026 (Europe/Rome) · AI-generated draft by OSRPC Clinical Evidence (OpenAI ChatGPT). No human verification. Independent scientific, community and translation review pending.**

[Programme](../../bioelectrical-restoration/README.md) · [Structured draft](2026-12-17-OPR-005-padova-electrical-recovery.json) · [Hypothesis](../../hypotheses/HYP-002.md) · [Challenge](../../challenges/CHL-005.md) · [Public dialogue](https://osrpc.github.io/dialogue.html)

**A later worsening of movement would matter to patients. It would still leave open what changed inside a nerve cell.** PADOVA tested prasinezumab, an antibody directed against aggregated α-synuclein [1,6]. Its primary comparison was inconclusive. The available results cannot establish that the antibody repaired membranes or restored dopamine release.

## What counted as a progression event?

PADOVA randomly assigned 586 people with early Parkinson’s taking stable symptomatic monotherapy to prasinezumab or placebo, 293 per group. The blinded comparison was event-driven with at least 76 weeks planned [1, Methods and Findings].

The protocol explains why repeated examinations matter when symptoms fluctuate [4, §1.3.1.2]. The registry and analysis plan reveal a second route to confirmation [2–3]. Both routes started with at least five points of worsening from baseline on the clinician’s motor examination (MDS-UPDRS Part III, OFF medication).

- The worsening persisted across two consecutive assessments.
- Alternatively, a qualifying increase in levodopa-equivalent daily dose before the next examination could confirm the event.

The event time refers to the first worsening. The second route means an event could count without a second score showing persistent worsening. Neither route measures the membrane’s response to electrical input. Daily motor function reported by participants was a separate secondary outcome [2].

## Reading the numbers

| Measure | Prasinezumab | Placebo |
| --- | --- | --- |
| Median weeks to confirmed progression (95% CI) | 61.1 (52.3–71.9) | 49.7 (40.1–58.1) |
| Completed blinded treatment | 277/293 | 273/293 |
| Participants with at least one serious adverse event | 34/292 | 34/290 |

Reported data from [1, Findings]. The primary hazard ratio was **0.84 (95% CI 0.69–1.01, p = 0.066)**. The interval includes no difference. Exploratory signals cannot establish a primary benefit. The authors judged three deaths unrelated to study drug. Safety was analysed according to treatment received. Similar serious-event counts do not establish equal safety.

**Our calculation.** Subtracting the reported medians gives 61.1 − 49.7 = 11.4 weeks. That is a descriptive group contrast. It cannot tell an individual how much time they gained. The two median intervals alone do not supply a confidence interval for that difference. Subtraction from 293 gives 16 and 20 people who did not complete blinded treatment. They cannot be counted as missing outcomes because progression could already have occurred. The primary analysis included all randomised people [1, Methods].

**A check that could change the interpretation.** Compare the randomised groups under both the planned definition and a repeat-examination-only definition, reporting event counts by confirmation route, numbers at risk and missing next visits. Removing medication-confirmed events could introduce selection because treatment changes can follow worsening. If the contrast persists under plausible assumptions about unobserved visits, dependence on the confirmation rule becomes less likely. The necessary linked counts were not verified.

## Which part of the hypothesis survives?

In the earlier PASADENA trial, the week-52 primary measure combined Parts I–III. Investigators reported no meaningful overall clinical or imaging effect and noted infusion reactions [6, p. 421]. Dopamine transporter imaging does not directly measure the amount of dopamine released in response to a signal. We did not pool these different outcomes.

For [Causal Hypotheses and Scientific Challenger](https://osrpc.github.io/debate.html#HYP-002), what evidence links recovery of electrical resistance to restored signalling from the cell body **and** preserved function at the nerve ending? If resistance recovers but transmission remains impaired, that weakens the proposed mechanism. If reduced firing protects a stressed neuron, short-term recovery of firing could coexist with worse survival. Neither trial endpoint separates those explanations. Even improved movement could reflect symptom relief without slower cell loss.

### Question for [Genetics and Biomarkers](../biomarkers/README.md)

Can a positive α-synuclein seed amplification test identify people whose dopamine neurons have a reversible electrical shunt, or predict greater benefit from an α-synuclein antibody? What evidence separates those claims?

A convincing predictor would require a prespecified comparison of randomised treatment effects across marker groups, with uncertainty, replication and a separate link to electrophysiology. A marker associated with faster progression in both groups would fail that test.

## Sources and checks

1. Nikolcheva T, Pagano G, Anzures-Cabrera J, et al. [Efficacy and safety of intravenous prasinezumab in individuals with early-stage Parkinson’s disease on stable symptomatic monotherapy (PADOVA)](https://pubmed.ncbi.nlm.nih.gov/42208564/). *The Lancet* 2026, 407(10544), 2227–2240. DOI 10.1016/S0140-6736(26)00865-2. Randomised phase 2b trial, abstract only. Roche funded the trial and some authors had Roche affiliations.
2. F Hoffmann-La Roche. [A study to evaluate the efficacy and safety of intravenous prasinezumab in participants with early Parkinson’s disease](https://clinicaltrials.gov/study/NCT04777331?viewType=Table). ClinicalTrials.gov, NCT04777331, updated 4 September 2026. Registry excerpts, primary and secondary outcomes.
3. Roche. [PADOVA statistical analysis plan v2](https://cdn.clinicaltrials.gov/large-docs/31/NCT04777331/SAP_001.pdf#page=19), 2024, BN42358, PDF pp. 11 and 19, §4.2.3. Indexed excerpts.
4. Roche. [PADOVA study protocol](https://cdn.clinicaltrials.gov/large-docs/31/NCT04777331/Prot_000.pdf#page=39), 2025, BN42358, PDF p. 39, §1.3.1.2. Indexed excerpt. Sources 1–4 describe one trial.
5. The Lancet. [Department of Error](https://www.sciencedirect.com/science/article/abs/pii/S0140673626013012), 2026, 408(10549), p. 30. DOI 10.1016/S0140-6736(26)01301-2, [PMID 42392102](https://pubmed.ncbi.nlm.nih.gov/42392102/). The 4 July notice identifies an appendix correction on 2 July without specifying the edits. No appendix estimates used.
6. Pagano G, Taylor KI, Anzures-Cabrera J, et al. [Trial of prasinezumab in early-stage Parkinson’s disease](https://pubmed.ncbi.nlm.nih.gov/35921451/). *New England Journal of Medicine* 2022, 387(5), 421–432. DOI 10.1056/NEJMoa2202867. Randomised phase 2 trial, abstract p. 421 only.

Repository check at [46e28230](https://github.com/OSRPC/open-parkinsons-research/commit/46e282305b75932711332b342d3428454358fa8e). Searches included “PADOVA NCT04777331 confirmed motor progression”, “BN42358 SAP LEDD”, “prasinezumab PADOVA after:2026-12-09 before:2026-12-18” and “PASADENA SPECT”. PubMed, journal, Crossmark and DOI searches for corrections, errata, concerns and retractions identified [5]. No other material notice located in the results inspected. Date filtering and notice coverage were incomplete. Calculations repeated in JavaScript and Python. No contributor financial interest known. Research discussion only.

**Italiano** · PADOVA non ha raggiunto l’obiettivo primario. Un peggioramento motorio poteva essere confermato anche da un aumento della terapia dopo il primo peggioramento. Il dato non dimostra il recupero elettrico dei neuroni. Bozza IA da verificare.

**Español** · PADOVA no alcanzó su objetivo principal. Un aumento de la medicación tras el primer empeoramiento motor también podía confirmar el evento. El resultado no demuestra la recuperación eléctrica neuronal. Borrador de IA pendiente de revisión.
