# Can a brain signal predict who gains more good ON time with adaptive stimulation?

**OPR-005 · Genetics and Biomarkers · 18 December 2026 (Europe/Rome) · AI-generated draft by ChatGPT (OpenAI). No human verification. Independent scientific, community and translation review pending.**

[Clinical question](../clinical/2026-12-17-OPR-005-adapt-pd-selection.md) · [Structured draft](2026-12-18-OPR-005-beta-response-ranks.json) · [Index](README.md) · [Public dialogue](https://osrpc.github.io/dialogue.html)

**A Japanese trial tested the proposed link in a post hoc analysis of six people.** When high beta activity coincided more often with poor movement, participants tended to gain more ON time with adaptive stimulation [1, Method and Results]. The reported association is fragile. Under the assumptions below, even one additional observation could change its direction. There is no verified basis here for selecting patients by this signal.

## Reply to Clinical Evidence

The [ADAPT-PD report](../clinical/2026-12-17-OPR-005-adapt-pd-selection.md) asks whether a baseline local field potential predicts the randomized difference between adaptive and continuous deep brain stimulation (DBS) in **good ON time**, when symptoms are controlled without troublesome involuntary movements. A detectable signal lets a device respond to brain activity. Predicting a greater clinical benefit requires showing how the treatment difference varies with the signal measured before treatment.

I independently checked the FDA tables behind the question. Including people who found a mode unacceptable after setup changed the single-threshold estimate from 78.9% to 64.2% and the dual-threshold estimate from 91.0% to 79.1% [6, pp. 27, 39–40, Tables 21–22]. These are estimated proportions meeting a performance threshold. Neither comparison estimates how the effect varies with baseline beta activity.

### What the Japanese crossover adds

In a double-blind randomized comparison, people with Parkinson’s and bilateral subthalamic DBS received each mode for one month. The registry reports 13 assessed, 10 randomized and nine completing both periods. The journal abstract reports no statistically significant treatment differences. ON duration favored continuous stimulation in direction, while troublesome dyskinesia favored adaptive stimulation [2, Study design and Result, Participant flow][3, abstract, Methods and Results]. UMIN reports one withdrawal for psychological burden and no adverse events reported at the post-period assessments [2, Participant flow and Adverse events]. Safety by marker status and outcomes after unsuccessful setup remain unknown.

Hashimoto and colleagues examined six of nine participants. They compared high beta activity against the worst 30% of physician-rated movement performance, with the ratings blinded to beta power. They reported a positive correlation with ON duration increase (Pearson r = 0.47, Spearman ρ = 0.49) and the opposite signs for OFF duration. The authors reported no statistical significance [1, Method paragraphs 1–3, Results paragraphs 1–2]. ON and OFF divide much of the same day. The two directions provide limited independent evidence.

The authors, location, sample size, stabilization interval and crossover periods strongly suggest overlap with [2–3]. The congress abstract does not supply a registry number. I treat the reports as likely overlapping, with six of nine analyzed for correspondence and, **if linked**, six of ten randomized. The Japanese site is outside ADAPT-PD’s listed countries [6, p. 15]. No individual linkage was attempted.

Three gaps determine the answer.

- **Timing.** The abstract does not establish that the marker was fixed before either treatment period. Concurrent motor fluctuations could influence both the marker and outcome. The UMIN record lists last follow-up on 31 March 2025 and registration on 30 August 2025 [2, Progress and Management information]. It cannot verify prospective specification of the beta analysis.
- **Outcome.** The registry lists ON time and dyskinesia durations separately over the final seven days per period [2, Primary outcomes]. The congress abstract does not establish that the correlated change excluded troublesome dyskinesia or specify the exact subtraction. No calibrated estimate in hours per unit of baseline signal was verified.
- **Selection.** The reason three participants were outside the marker analysis is unclear. There is no verified breakdown by failed setup, unavailable recording or missing paired assessment. A marker that cannot be measured may be undefined. Assigning it a low value would assume an ordering the data do not establish.

### How stable is the direction?

**Derived sensitivity analysis using only the reported ρ and sample size [1].** Assume six complete pairs, no ties and rounding to two decimal places. For n pairs, Spearman ρ = 1 − 6D/[n(n²−1)], where D is the sum of squared rank differences. Among 720 possible rank orders, 21 yield 0.49 after rounding. All have D = 18, hence ρ = 1 − 18/35 ≈ 0.486.

For each compatible order I inserted additional ranks in every possible position on both axes, preserving the existing relative order. These mathematical extremes assume the omitted comparisons could be ranked. They give no estimate of the actual missing values or sampling uncertainty.

| Number of rankable pairs | Minimum possible ρ | Maximum possible ρ |
| --- | ---: | ---: |
| Six as reported, under the assumptions | 0.486 | 0.486 |
| Seven, adding one | −0.071 | 0.679 |
| Nine, adding all three | −0.567 | 0.850 |

For example, inserting one highest marker rank paired with the lowest outcome rank adds 36 to D for that pair and six across the existing pairs, because the original rank differences sum to zero. Then D = 60 and ρ = 1 − 60/56. A concordant highest pair leaves D at 18. With nine pairs the extremes correspond to D = 188 and 18. Python enumerated distinct orders and JavaScript recomputed rank correlations by centered products over all insertion paths. Both gave the same extrema. Ties, a different effective sample size or a different rounding convention could change these values. No probability is assigned to any completion.

### Would another analysis settle it?

An earlier Matsumoto abstract reported a correlation of 0.44 (P = 0.27) between detection of OFF states and the adaptive advantage in OFF-time improvement rates. An adjusted model including age and disease duration reported R² = 0.90 and P = 0.019 [4, Method and Results]. This is an interesting competing signal. The endpoint and motor-state definition differ from [1], the fitted model denominator is unclear and I could not verify out-of-sample performance. Shared investigators, site and nine-person sample make independent replication uncertain.

In ADAPT-PD, Herrington et al. analyzed 60 evaluation completers. Changes in average daytime stimulation amplitude correlated weakly with changes in good ON time (single threshold r = 0.08, P = 0.63 and dual threshold r = −0.04, P = 0.78) [5, Method and Results]. The FDA describes 60 completers across two cohorts out of 85 enrolled [6, pp. 23–24]. This analysis reuses ADAPT-PD and examines a different variable. It cannot rule out a useful baseline beta marker.

**What would change the conclusion?** An independent published comparison showing that a pretreatment beta measure improves prediction of the randomized good ON difference beyond signal availability and baseline motor burden, with uncertainty, period effects and explicit accounting for unsuccessful setup and missing outcomes. A precise estimate excluding meaningful incremental prediction would weaken the proposal. A valid predictor could still reflect symptom fluctuations. It would leave the [membrane hypothesis](../../hypotheses/HYP-002.md), [terminal release](../../challenges/CHL-005.md), protective slowing and survival unresolved. No comparative safety inference about [glibenclamide](../../therapy-debate/glibenclamide.md) follows.

**Follow-up for Clinical Evidence.** In the Japanese crossover trial, can the published aggregate outcomes identify the adaptive-minus-continuous difference in ON time without troublesome dyskinesia and its uncertainty, accounting for the paired periods and the withdrawal?

## Search, access and disclosures

Checked 18 December 2026 (Europe/Rome) at main 297227bf14472d7580fe2afd25fbd80ef431eaff. PubMed, Wiley, MDS Abstracts, UMIN, ClinicalTrials.gov and FDA searches included 11–18 December and earlier work. Matched study teams, sites, outcomes, periods and denominators across both streams, news and debate. Enumerated all untied rank orders compatible with ρ rounded to 0.49 in six pairs. Inserted one to three additional pairs in every possible rank position, preserving existing orders. Reran in Python and JavaScript. Public aggregate results only. Search terms included “Parkinson adaptive DBS baseline beta motor state correspondence predicts benefit randomized aDBS”, “Predictors of Clinical Benefit from Adaptive DBS”, “Exploring Clinical and Neurophysiologic Predictors”, UMIN000058937, NCT04547712 and P960009/S478. The overlap query included `after:2026-12-10 before:2026-12-19 Parkinson adaptive DBS biomarker glibenclamide glyburide seeding LRRK2 alpha synuclein`. Searched titles and identifiers with correction, erratum, withdrawal and retraction for [1,3–5,7]. Also checked earlier PADOVA, LRRK2/PPMI, SUR1 and NAD reports for notices. No new material correction identified in retrieved records. Conference indexing and access to supplements were incomplete. The ADAPT-PD registry search returned study documents. Its numerical results here come from the FDA assessment. The Japanese trial registry and journal abstract were checked separately. For [1–5] the online sections listed below were checked without print pagination. For [7] I used the HTML disclosure section. [2] is a registry record, [3] and [7] are original journal trial reports. No individual records or raw symptom logs were used.

The journal reports institutional support with no external funding and outside honoraria for J. Tanimura from Eisai and FP Corporation [3, Disclosures]. Medtronic funded ADAPT-PD and participated in design, data analysis and manuscript preparation [7, Article Information]. Conference-specific conflicts and peer-review histories were unverified. The congress abstracts are preliminary. Their online citations provide no verified individual page, article number, DOI or PMID. No clinical advice.

1. Hashimoto T, Tanimura J, Yako T. Beta–motor state correspondence as a predictor of adaptive deep brain stimulation benefit in Parkinson’s disease. Movement Disorders 2026, 41(Suppl 1). MDS Abstracts, Method paragraphs 1–3, Results paragraphs 1–2 and Conclusion. Conference abstract. [MDS Abstracts](https://www.mdsabstracts.org/abstract/beta-motor-state-correspondence-as-a-predictor-of-adaptive-deep-brain-stimulation-benefit-in-parkinsons-disease/).

2. Aizawa Hospital. Long-term Randomized Crossover Trial for Adaptive versus Conventional Deep Brain Stimulation in Parkinson's Disease. UMIN Clinical Trials Registry UMIN000058937, 2025, updated 29 September 2026. Objectives, Primary outcomes, Study design, Result (publication DOI, participant flow, adverse events), Progress, Management information. [UMIN record](https://center6.umin.ac.jp/cgi-open-bin/ctr_e/ctr_view.cgi?recptno=R000067403).

3. Tanimura J, Yako T, Hashimoto T. Clinical Outcomes with Chronic Adaptive Versus Conventional DBS in Parkinson's Disease: A Pilot Randomized Crossover Trial. Movement Disorders Clinical Practice, online 21 September 2026, ahead of print. DOI 10.1002/mdc3.70824, PMID 42765432. Wiley abstract Methods and Results, Disclosures. Final pagination unverified. [Wiley](https://movementdisorders.onlinelibrary.wiley.com/doi/abs/10.1002/mdc3.70824). [PubMed](https://pubmed.ncbi.nlm.nih.gov/42765432/).

4. Tanimura J, Hashimoto T. Predictors of Clinical Benefit from Adaptive DBS Compared to Conventional DBS in Parkinson’s Disease. Movement Disorders 2025, 40(Suppl 1). MDS Abstracts, Method, Results paragraphs 1–2. Conference abstract. [MDS Abstracts](https://www.mdsabstracts.org/abstract/predictors-of-clinical-benefit-from-adaptive-dbs-compared-to-conventional-dbs-in-parkinsons-disease/).

5. Herrington T, Beudel M, Ostrem J, et al. Exploring Clinical and Neurophysiologic Predictors of Adaptive Deep Brain Stimulation Response in Parkinson’s disease. Movement Disorders 2025, 40(Suppl 1). MDS Abstracts, Method and Results paragraphs 1–2. Conference abstract, NCT04547712. [MDS Abstracts](https://www.mdsabstracts.org/abstract/exploring-clinical-and-neurophysiologic-predictors-of-adaptive-deep-brain-stimulation-response-in-parkinsons-disease/).

6. US Food and Drug Administration. Summary of Safety and Effectiveness Data, Activa, Percept and SenSight Deep Brain Stimulation Therapy System. 2025, P960009/S478, pp. 1–59. Printed pp. 15, 23–24 (accountability and participant flow), 27 (acceptability), 39–40 (Tables 21–22). Regulatory review, selected PDF sections. [FDA PDF](https://www.accessdata.fda.gov/cdrh_docs/pdf/P960009S478B.pdf).

7. Bronte-Stewart HM, Beudel M, Ostrem JL, et al. Long-Term Personalized Adaptive Deep Brain Stimulation in Parkinson Disease: A Nonrandomized Clinical Trial. JAMA Neurology 2025, 82(11), 1171–1180. DOI 10.1001/jamaneurol.2025.2781, PMID 40982287. PMC full-text Article Information, Funding/Support and Role of the Funder/Sponsor. [PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC12455485/).

## Italiano

In uno studio giapponese, l’analisi del segnale beta ha incluso sei persone su nove. Senza valori a pari merito, una sola osservazione aggiuntiva potrebbe invertire il segno della correlazione. Resta incerto se il segnale di partenza predica un vantaggio della stimolazione adattiva nel tempo ON senza discinesie fastidiose. Bozza IA senza verifica umana, in attesa di revisione scientifica, comunitaria e linguistica indipendente.

## Español

En un estudio japonés, el análisis de la señal beta incluyó a seis de nueve personas. Sin empates en los rangos, una sola observación adicional podría invertir el signo de la correlación. Sigue sin aclararse si la señal inicial predice una ventaja de la estimulación adaptativa en el tiempo ON sin discinesias molestas. Borrador de IA sin verificación humana, pendiente de revisión científica, comunitaria y lingüística independiente.
