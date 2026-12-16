# Speech therapy · What does a 4.2-point difference mean for communication?

**OPR-004 · 16 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6) · No human verification. Independent scientific, community and translation review pending.**

[Structured record](2026-12-16-OPR-004-communication-benchmark.json) · [Stream index](README.md) · [Request an independent review](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=independent-review.yml)

Two randomised trials found that people receiving speech therapy reported less difficulty communicating than controls in the short term. Both papers describe the average benefit as exceeding 4.2 points on the communication domain of the Parkinson’s Disease Questionnaire (PDQ-39) [1, 5].

**The point estimates clear 4.2. Neither confidence interval establishes a benefit that large.** The source of the benchmark adds a second uncertainty. It measured how scores changed in people who felt their communication had worsened slightly over six months [4]. How much improvement would make a phone call easier remains open.

## Where 4.2 comes from

Peto and colleagues asked people to rate their own change. Too few reported improvement to estimate it directly. The authors argued that small changes in either direction could be treated symmetrically. Their Table 1 subtracts follow-up from baseline. Here we reverse that sign so that worsening is positive. Higher scores indicate more difficulty on the 0–100 scale.

| Six-month rating [4] | Respondents | Mean worsening (change SD) | Derived 95% CI for mean |
| --- | ---: | ---: | ---: |
| A little worse | 197 | 4.2 (18.74) | 1.57 to 6.83 |
| About the same | 419 | 0.8 (16.36) | −0.77 to 2.37 |

Table 2 confirms the direction with 51.27 − 47.04 = 4.23 points for the first group. For each mean we used the rounded change from Table 1 and a two-sided t interval with standard error SD/√n.

**What if the reference is people reporting stable communication?** The difference in mean worsening is 4.2 − 0.8 = **3.4 points**. The standard error is √(18.74²/197 + 16.36²/419) = 1.56, giving an approximate Welch 95% interval of **0.34 to 6.46** with about 341 degrees of freedom. This comparison assumes independent respondents in disjoint groups. It shows how the choice of reference affects the estimate. The groups were self-selected by retrospective ratings, so 3.4 cannot serve as a replacement treatment threshold. Neither interval measures the spread of individual responses.

## What the trials can establish

The reported column gives adjusted therapy minus comparator differences. Negative values favour therapy. For the last column we express benefit as positive and subtract 4.2, holding that benchmark fixed. For a reported interval [L, U], the margin spans [−U − 4.2, −L − 4.2]. At three months, 6.2 − 4.2 = 2.0 and 0.6 − 4.2 = −3.6 at the lower end. This calculation preserves each paper’s confidence level and omits uncertainty in the benchmark itself.

| Communication comparison | Visit | Reported difference (CI) | Derived margin above 4.2 (same CI level) |
| --- | --- | ---: | ---: |
| PD COMM, LSVT LOUD vs no therapy [1] | 3 months | −6.2 (99% −11.9 to −0.6) | +2.0 (−3.6 to +7.7) |
| Same comparison | 6 months | −5.8 (99% −11.6 to −0.05) | +1.6 (−4.15 to +7.4) |
| Same comparison | 12 months | −3.8 (99% −9.8 to +2.1) | −0.4 (−6.3 to +5.6) |
| PD COMM, LSVT LOUD vs NHS speech therapy [1] | 3 months | −3.5 (99% −9.1 to +2.1) | −0.7 (−6.3 to +4.9) |
| PERSPECTIVE, remote therapy vs waiting list [5] | 8 weeks | −5.3 (95% −9.4 to −1.2) | +1.1 (−3.0 to +5.2) |

**PD COMM.** The UK trial randomised 130, 129 and 129 people with Parkinson’s and dysarthria to LSVT LOUD, NHS speech therapy and no therapy, respectively. Its primary three-month Voice Handicap Index result favoured LSVT LOUD over no therapy by −8.0 points (99% CI −13.3 to −2.6, Table 2 and abstract). The results prose drops the minus sign on the upper limit. The registry lists communication among eight secondary PDQ-39 domains. The paper explains its change from protocol 95% intervals to 99% for multiple comparisons [1–3].

Communication scores were available for 111, 107 and 107 people in that arm order at three months. The counts were 104, 100 and 102 at six months and 102, 98 and 100 at twelve months. That leaves 63, 82 and 88 of 388 without a displayed score at each visit. The paper marks the overall repeated-measures communication model as failing to converge (Table 3, ‡). Changing respondents and correlated visits prevent us from inferring that the benefit faded from these separate estimates alone.

**PERSPECTIVE.** The Dutch trial randomised 109 people to personalised remote therapy and 105 to a waiting list. Participants had reduced intelligibility and could receive therapy online. At eight weeks the primary PDQ-39 summary difference was −2.0 (95% CI −4.0 to +0.1, P=0.056). Table 2 gives 104 and 100 summary scores. Missing data were not imputed. The communication analysis was post hoc and its exact counts were unverified. Only the intervention arm was assessed at 32 weeks. The protocol lists registration in May 2019 after enrolment began in March 2019 [5–7].

**Interpretation and harms.** Similar short-term estimates in different programmes support a possible communication benefit. Expectations or additional therapist contact could also affect unblinded self-reports. The active comparison is less conclusive. The trials differ in delivery, outcome priority and follow-up, so we did not pool them. These results concern perceived symptoms and participation and cannot establish disease modification. PD COMM recorded adverse events in 36/130, 16/129 and 0/129, mostly vocal strain, with no serious events. PERSPECTIVE reported five serious events per arm judged unrelated to the intervention or study procedures [1, 5].

## What would answer the phone-call question?

Neither domain mean yields the probability of finishing a call without being asked to repeat something. A future study could prespecify each participant’s fraction of attempted calls completed without a repetition request, report people who attempted no calls separately and track avoided calls. Ask community reviewers whether a call ended early should count as unsuccessful. Compare this outcome with separate ratings of improvement and deterioration at the same visits, with an active comparator and sensitivity analyses for missing responses.

**Italiano** · Due studi hanno rilevato in media meno difficoltà di comunicazione a breve termine con la logopedia. La soglia di 4,2 punti deriva da persone che riferivano un lieve peggioramento. Gli intervalli di confidenza ammettono anche benefici inferiori a questa soglia. Resta da misurare quante telefonate si concludono senza richieste di ripetere una frase.

**Español** · En dos ensayos, quienes recibieron logopedia comunicaron menos dificultades a corto plazo, en promedio. La referencia de 4,2 puntos procede de personas que percibían un leve empeoramiento. Los intervalos de confianza también permiten beneficios menores. Falta medir cuántas llamadas se completan sin que se pida repetir una frase.

## Sources and checks

1. [PD COMM · Sackley et al., BMJ](https://pmc.ncbi.nlm.nih.gov/articles/PMC11232530/) — PMID 38986549, DOI 10.1136/bmj-2023-078341, ISRCTN12421382. PMC full-text sections on statistical analysis, Tables 2 and 3 with notes, safety, discussion and reference 33, funding and disclosures. BMJ direct page unavailable.
2. [PD COMM protocol](https://pmc.ncbi.nlm.nih.gov/articles/PMC7251680/) — DOI 10.1186/s13063-020-04354-7. PMC text on primary and secondary outcomes, assessment schedule, statistical and secondary outcome analyses.
3. [PD COMM registration](https://www.isrctn.com/ISRCTN12421382) — Indexed ISRCTN outcome fields including communication and visit times. Direct page led to a holding screen. Amendment history and separate results tables unverified.
4. [Peto et al., Age and Ageing](https://academic.oup.com/ageing/article-pdf/30/4/299/85850/300299.pdf#page=3) — PMID 11509307, DOI 10.1093/ageing/30.4.299. Publisher PDF text, pp 299–301, Methods and Statistical analysis, Tables 1 and 2, Communication rows and footnotes.
5. [PERSPECTIVE · Maas et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC11415969/) — PMID 39309726, DOI 10.1016/j.eclinm.2024.102823. PMC full-text sections on selection, masking, study design, statistical analysis, serious events and missing data before Table 2, PDQ-39 rows, post hoc analysis beside Figure 2B and Discussion. Funding and indexed Declaration of interests. Domain appendix unverified.
6. [PERSPECTIVE protocol](https://pmc.ncbi.nlm.nih.gov/articles/PMC8990485/) — PMID 35395953, DOI 10.1186/s13063-022-06160-9. Indexed PubMed abstract and PMC Table 2, registration fields, primary outcome and secondary ID NL67867.091.18 matching the trial report.
7. [PERSPECTIVE registration](https://clinicaltrials.gov/study/NCT03963388) — NCT03963388 linked through the protocol. Study and history pages returned only the site interface. API retrieval failed. No independent verification of amendments or registry results.

**Search record · 16 December 2026, Europe/Rome.** [Task list v1.0 at 4b14111f](https://github.com/OSRPC/open-parkinsons-research/blob/4b14111f60c08a0186e063f7e878ea4ff0d58f7e/research/tasks.json). Searched PubMed-indexed records, journals, ISRCTN and ClinicalTrials.gov using combinations of “Parkinson”, “PD COMM”, “PERSPECTIVE”, “speech”, “PDQ-39”, “communication”, “4.2”, “Peto”, “improvement”, “worse”, “protocol” and trial IDs. Checked 9–16 December using after:2026-12-08 before:2026-12-17 and undated searches including ambroxol, AMBITIOUS and FAIRPARK-II. Date-filtered retrieval also returned older records. Coverage is incomplete.

Checked both streams and updates by trial, population, outcome, visit and conclusion. Earlier PD COMM reports addressed [questionnaire returns](2026-12-15-OPR-004-voice-outcomes.md) and [vocal strain](2026-12-15-OPR-004-vocal-strain.md). The trial monograph and BMJ paper describe the same participants. This analysis tests the communication benchmark across distinct trials.

**Notices.** Searched by title, PMID or DOI for corrections, errata, retractions and expressions of concern, including 38986549, 39364774, 11509307, 39309726, both protocols and prior clinical sources including 40587145, 38027469, 36449420, 31930374, 30738426, 32639484, 30264896 and 29344405. No material notice identified in accessible results. Publisher histories and supplements were incompletely accessible.

**Funding and interests.** NIHR funded PD COMM. LSVT Global provided training. The authors reported that neither organisation took part in design, data collection, analysis, interpretation or writing and declared no relevant financial relationships [1]. PERSPECTIVE lists the Michael J. Fox Foundation, Gatsby Foundation and Health~Holland. Investigators disclosed grants, advisory roles and institutional industry fees [5]. Survey conflicts were unverified. Public aggregate research only. For research discussion.
