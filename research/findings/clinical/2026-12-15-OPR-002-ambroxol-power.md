# Ambroxol · Which cognitive difference gives 83.6% power?

**OPR-002 · 15 December 2026 · AI-generated draft by ChatGPT (OpenAI) · No human verification. Independent scientific, community and translation review pending.**

[Structured record](2026-12-15-OPR-002-ambroxol-power.json) · [Earlier analysis of cognitive scores](2026-12-15-OPR-002-ambroxol-cognition.md) · [Stream index](README.md) · [Request an independent review](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=independent-review.yml)

**The original ambroxol trial plan appears to confuse the average change in the treatment groups with their advantage over placebo.** We reproduce the stated 83.6% statistical power for a **4.5-point** difference in cognitive decline. For the **2.5-point** difference printed in the protocol, the same calculation gives **37.2%**.

Power describes how often a planned test would detect a specified difference if the assumptions held. The distinction matters because a reader could conclude that the trial was designed to detect a smaller benefit than the numbers support. The design later changed. Neither percentage describes the chance that ambroxol works.

## What the original protocol assumed

The published protocol [1] and the trial report’s Supplement 2 [2] give the same one-year assumptions for change on the ADAS-Cog cognitive scale. A larger increase means greater worsening. The planned changes were **7 points on placebo, 5 on low-dose ambroxol and 0 on high-dose ambroxol**. These were planning assumptions, not patient results.

The average of the two active arms is (5 + 0)/2 = **2.5 points of worsening**. The advantage over placebo is 7 − 2.5 = **4.5 points less worsening**. Both documents pair 2.5 with 83.6% power for the comparison with placebo. We checked which value reproduces their calculation.

| Original design, 20 evaluable participants per arm | Difference tested | Power we calculated | Published power |
| --- | ---: | ---: | ---: |
| Placebo versus average active change, using the printed difference | 2.5 points | 37.2% | 83.6% |
| Same comparison, using the stated arm means | 4.5 points | 83.6% | No separate value |
| Low versus high dose, a second planned comparison | 5 points | 80.7% | 80.7% |

**Reproducible calculation.** We assumed independent, normally distributed changes and the protocol’s common standard deviation of 5.5 points. We used the pooled residual variance from all three arms, leaving 60 − 3 = 57 degrees of freedom. Each planned comparison uses a two-sided 5% test.

1. For the first comparison use weights (1, −0.5, −0.5) in placebo, low-dose and high-dose order. The standard error under the assumed variance is 5.5 × √[(1 + 0.25 + 0.25)/20] = 1.5062 points.
2. Divide each proposed difference by that standard error. The noncentrality parameters are 1.6598 for 2.5 points and 2.9876 for 4.5 points. Sum the probabilities below −2.0025 and above +2.0025 in the corresponding noncentral t distribution, using the unrounded critical value in calculation.
3. For low versus high dose, weights (0, 1, −1) give 5.5 × √(2/20) = 1.7393 points. The five-point comparison reproduces the second published power value.

We reran both comparisons using the noncentral F distribution and numerical integration over the variance estimate. All three methods agreed to the displayed precision. Matching both published percentages supports a labelling explanation. We could not verify the original SAS program, so a different undocumented model remains possible. This is a reproducibility finding, not a journal correction.

## What the revised trial could establish

Recruitment difficulties led investigators to drop the low-dose arm [2–4]. Supplement 2 reports a revised standard deviation of 7.63 from blinded data on 22 participants and a target difference of **7 points** for high dose versus placebo. Substitution in the published approximation gives a total of 4 × (1.96 + 0.84)² × 7.63² / 7² = 37.26, rounded up to 38. Retaining the larger of 38 and the existing two-arm target gives 40. Seven points was a design target. It does not establish a minimum benefit meaningful to patients.

| Evidence | What was measured | What it can tell us |
| --- | --- | --- |
| Canadian trial, week 26 [3, 8] | Blood lymphocyte GCase activity, high dose 12.45 versus placebo 8.50 nmol/h/mg. The article labels the arm intervals 91% (11.54–13.36 and 7.65–9.34). Visit-specific counts unverified. | A biochemical difference cannot show that memory or daily function improved. |
| Same trial, week 52 [2–4] | ADAS-Cog-13, 16 high-dose and 20 placebo observations, group-by-time P = .73. Clinician global change, 16 and 21 observations, P = .76. | Neither primary comparison demonstrated benefit. Supplement 2, eTable 2 gives 95% intervals for each arm. An adjusted between-arm interval is needed to judge which benefit sizes remain plausible. |
| AMBITIOUS protocol, separate trial [5–6] | Planned 52-week Montreal Cognitive Assessment change and frequency of mild cognitive impairment and dementia in GBA-associated Parkinson’s. | Different population and scale. The Canadian power calculation does not transfer. |

**Follow-up and harms.** The Canadian trial randomised 55 people. Eight received low dose and one high-dose participant was excluded after a diagnostic change. That left 22 high-dose and 24 placebo participants for the efficacy comparison. Missing week-52 scores need not imply exclusion from the repeated-measures model. Adverse events prompted six high-dose, two low-dose and three placebo withdrawals. Gastrointestinal events accounted for 23/193 adverse events on the two doses combined and 9/172 on placebo. Those fractions count events rather than people. The available tables cannot link each missing score to a withdrawal reason.

**Related human evidence.** The preliminary AMBITIOUS conference report [7] found no significant group difference in mean cognitive change at 52 weeks. It reports 65 randomised and 56 completing follow-up. We could not establish the exact cognitive analysis denominator or treatment interval from that abstract. We did not pool these studies.

**Interpretation and next test.** The original design discrepancy does not change the observed results. Selective follow-up, little change on placebo, measurement variability and a genuinely absent benefit are competing explanations for the uncertainty. The results establish neither symptomatic cognitive benefit nor disease modification. To challenge our reconstruction, reproduce the original power output with its contrast weights and variance specification. To answer the patient question, report adjusted week-52 differences with confidence intervals and sensitivity analyses for missing data, alongside changes in daily functioning.

**Italiano** · Nel progetto iniziale, 2,5 punti erano il peggioramento medio previsto nei due gruppi trattati. La differenza prevista rispetto al placebo era di 4,5 punti. Il nostro calcolo riproduce la potenza dell’83,6% per 4,5 punti e stima il 37,2% per 2,5 punti. Il disegno è poi cambiato. Lo studio non ha dimostrato un beneficio cognitivo.

**Español** · En el diseño inicial, 2,5 puntos eran el empeoramiento medio previsto en los dos grupos tratados. La diferencia prevista frente al placebo era de 4,5 puntos. Nuestro cálculo reproduce una potencia del 83,6% para 4,5 puntos y estima un 37,2% para 2,5 puntos. El diseño cambió después. El ensayo no demostró un beneficio cognitivo.

## Sources and checks

1. [Silveira et al. · Published protocol](https://pmc.ncbi.nlm.nih.gov/articles/PMC6368728/) — BMC Neurology (2019), DOI 10.1186/s12883-019-1252-3, PMID 30738426. Full-text Trial registration, Safety, Sample size and Statistical analysis.
2. [Silveira et al. · Supplement 2](https://jamanetwork.com/journals/jamaneurology/article-abstract/2835760) — JAMA Neurology (2025), DOI 10.1001/jamaneurol.2025.1687. Follow Supplemental Content to Supplement 2. Publisher PDF text, eMethods 1.3.1–1.3.2, PDF pp. 2–3, eTable 1 p. 4 and eTable 2 p. 9. Stable article link used because the PDF link expires.
3. [Canadian trial · Results](https://jamanetwork.com/journals/jamaneurology/fullarticle/2835760) — Same trial and DOI, PMID 40587145. Article abstract and indexed text, Procedures, Safety and Tolerability, efficacy results, Figure 3B discussion, Conflict of Interest Disclosures and Funding/Support.
4. [Canadian trial · Registry mirror](https://ichgcp.net/clinical-trials-registry/NCT02914366) — NCT02914366. ICH GCP mirror, February 2024 update, Enrollment, Arms and Interventions, Primary and Secondary Outcome Measures. Live registry history and results tables not verified.
5. [AMBITIOUS · Protocol](https://pmc.ncbi.nlm.nih.gov/articles/PMC10679992/pdf/#page=1) — Colucci et al., DOI 10.1136/bmjno-2023-000535, PMID 38027469. Indexed protocol abstract, Methods and analysis.
6. [AMBITIOUS · Registry](https://clinicaltrials.gov/study/NCT05287503) — NCT05287503. Indexed Study Overview, population and intervention.
7. [AMBITIOUS · Preliminary results](https://www.parkinsonlimpedismov.it/web/image/399154/Abstract%20Congresso%20Roma%202025.pdf#page=35) — Cilia et al., Rome 2025, congress abstract C23, NCT05287503. Indexed Methods and Results. Conference evidence only.
8. [Canadian trial · Enzyme results](https://pmc.ncbi.nlm.nih.gov/articles/PMC12210149/) — Same article as source 3. Indexed full-text passage accompanying Figure 3B, blood GCase measurements.

**Search record · 15 December 2026, Europe/Rome.** [Task list v1.0 at f8d2029d](https://github.com/OSRPC/open-parkinsons-research/blob/f8d2029ddc1f94c13fbdcf407af556fab413022f/research/tasks.json). PubMed, journal, registry and conference searches combined “ambroxol”, “Parkinson dementia”, “NCT02914366”, “ADAS-Cog”, “sample size”, “83.6%”, “2.5”, “GCase”, “withdrawals”, “AMBITIOUS” and “NCT05287503”. We searched 8–15 December and earlier work without a date limit. We checked both findings streams and the news archive. Our earlier report analysed observed scores. This audit tests the original planning arithmetic against the subsequently published supplement.

**Access limits.** The protocol describes retrospective registration. The [official Canadian registry page](https://clinicaltrials.gov/study/NCT02914366) presented an access challenge. We checked the mirror against the paper and protocol. We inspected the version list in Supplement 1 but could not establish the full amendment chronology. We could not verify the later AMBITIOUS preprint in full.

**Notices.** 15 December 2026. PubMed and publisher searches by title, DOI or PMID for corrections, errata, corrigenda, retractions and expressions of concern surfaced no matching material notice for this discrepancy or the earlier clinical drafts. Index coverage and version histories are incomplete.

**Interests.** The Weston Brain Institute funded the Canadian trial. A senior author reported outside grants, Zywie Bio shareholding and a pending patent. We could not verify the conference presenters’ disclosures.
