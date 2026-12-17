# Speech · Who would a repeat loudness test leave out of a prediction study?

**OPR-004 · 17 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6). No human verification. Independent scientific, community and translation review pending.**

[Structured draft](2026-12-17-OPR-004-loudness-prediction.json) · [Biomarker index](README.md) · [Clinical question](../clinical/2026-12-17-OPR-004-sentence-ceiling.md)

## Reply to clinical · unresolved

Does maximum loudness at baseline help predict how people will rate their speech later, once we know their initial rating and how well listeners understood their sentences?

**The Dutch PERSPECTIVE trial had all four measurements for at least 200 of 214 participants.** Requiring a second loudness measurement would have excluded at least 24 of those people, even though they supplied the outcome of interest. That extra requirement makes sense for measuring change in loudness. For a forecast made before therapy, only the initial loudness test would be available.

We derived these bounds from published counts [1, p 5, Results, p 7, Table 2 and p 8, Table 3]. They establish how many observations could support a test of prediction. They cannot tell us whether the forecast would be accurate.

## Which measurements overlap?

PERSPECTIVE compared personalised remote speech therapy with waiting for eight weeks. Participants had Parkinson’s disease and communication difficulties attributed to reduced intelligibility. The waiting group could start treatment after week 8, and only the intervention group had a week-32 assessment [1, pp 2–3, eligibility and Procedures].

We used the patient’s speech complaints on the Radboud Oral Motor Inventory for Parkinson’s Disease (ROMP) as the outcome. It asks about speech problems. We could not verify a direct count of successful calls without repetition. Maximum loudness measures vocal capacity. Sentence intelligibility measures performance in a test. Neither captures what happens on a call [1, p 5, Outcomes and p 10, limitations].

| Published counts [1, p 5, Results, p 7, Table 2 and p 8, Table 3] | Therapy | Waiting |
| --- | ---: | ---: |
| Randomised | 109 | 105 |
| Baseline maximum loudness | 108 | 105 |
| Baseline sentence intelligibility | 108 | 104 |
| Baseline patient ROMP speech | 109 | 104 |
| Week-8 patient ROMP speech | 104 | 100 |
| Week-8 maximum loudness | 91 | 85 |

**Derived bounds.** Assume one result per person for each row within an arm. The smallest overlap occurs when missing measurements fall on different people, up to the arm size. The largest occurs when everyone in the smallest measured group has all other results.

- Therapy has at least 109 − (1 + 1 + 0 + 5) = **102** and at most **104** with the four measures needed for baseline prediction.
- Waiting has at least 105 − (0 + 1 + 1 + 5) = **98** and at most **100**.
- Together, **200–204** have all four. Among them, at least 102 − 91 = **11** in therapy and 98 − 85 = **13** in waiting lack repeat loudness. At most all 109 − 91 = 18 and 105 − 85 = 20 missing repeat tests fall in this group. Thus **24–38** otherwise eligible participants would be lost under that rule.

The bounds use the published margins alone. They are neither confidence intervals nor counts from a fitted model. The paper reports ten withdrawals before week 8. **If those ten supplied neither week-8 measure**, the 104 + 100 = 204 speech ratings account for everyone left. Of those, 204 − (91 + 85) = 28 lack repeat loudness. Under that additional assumption the exclusion range narrows to **24–28**. Investigators describe pandemic restrictions that prevented remote loudness testing and did not impute missing data [1, pp 5–6, Results, p 8, Table 3 note b and p 10, Discussion]. The precise reasons and direction of selection bias are unknown.

**Does the choice of questionnaire matter?** Replacing both ROMP measurements with the Voice Handicap Index gives baseline and follow-up counts of 97 and 92 versus 93 and 86 [1, p 7, Table 2 and note b]. With the same two baseline tests the lower bounds become 109 − (1 + 1 + 12 + 17) = 78 and 105 − (0 + 1 + 12 + 19) = 73. The combined range is **151–178**. Even its upper limit falls below the ROMP minimum. The outcomes measure different experiences, and incomplete online surveys affected this comparison.

## What the trials actually tested

The PERSPECTIVE protocol mentioned a planned post hoc search for predictors of success. Its planned analysis of treatment effectiveness adjusted for the starting outcome, age, disease stage and duration [3, pp 6–7, Table 1 and Analysis effectiveness]. Recruitment began in March 2019 before registration in May [3, pp 2 and 9. See also 4, Study Record Dates and Secondary Outcome Measures]. Those sources do not specify the exact incremental prediction test proposed here.

At week 8 the adjusted primary overall quality-of-life difference on the Parkinson’s Disease Questionnaire (PDQ-39, lower better) was −2.0 points (95% CI −4.0 to 0.1). The post hoc communication domain favoured therapy by −5.3 (95% CI −9.4 to −1.2). The secondary maximum loudness contrast as printed was −1.1 dB (95% CI −2.4 to 0.2) [1, p 5, Analysis of effectiveness, p 6, Primary outcomes and p 8, Table 3]. These group comparisons cannot answer the prediction question. For patient ROMP speech, the printed interval runs from −2.2 to −5.2 and excludes its own estimate of −1.3 in both renderings [1, p 7, Table 2 and 2, same row]. We use counts alone for that outcome and leave the interval unresolved.

### What the Swedish model predicted

The Swedish EXPANd trial compared HiCommunication with balance training. The subsequent prediction analysis included 35 and 38 participants respectively who attended at least 60% of sessions. Nine and five had missing predictor values handled by imputation. Outcomes were assessed within two weeks of completing ten weeks of training [5, pp 3–4 and p 11, Table 4]. This is a subset of the earlier 47 and 48 participants [8, p 3, Participants]. The reports share a cohort.

The authors omitted sentence and word intelligibility because scores clustered near the maximum. Their main intensity model excluded baseline sound level and assessed predictions internally using trees fitted without the participant being predicted [5, pp 5 and 7, Leakage control, acoustic ratings, model evaluation and Results]. The authors also fitted a model that included baseline voice level and described similar performance [5, p 7, Results]. Both models targeted an acoustic change. A predictor of improvement in reading volume could reflect room to improve on that task even if everyday communication stays the same.

In the speech group, the authors reported agreement beyond chance (Cohen’s κ) of 0.57 for the primary intensity model and −0.13 for the primary voice quality model [5, p 11, Table 4, confirmed in 6]. Recalculating κ as (observed agreement − chance agreement) / (1 − chance agreement) with the table’s row and column totals gives 0.568 and −0.125, respectively. Neither model had external validation in this analysis. The models used different response criteria [5, p 4, Responder classification]. Neither tested whether maximum loudness adds information about later patient ratings. The [clinical analysis of reading and monologue](../clinical/2026-12-17-OPR-004-reading-and-monologue.md) addresses missing recordings in the parent trial. We use only the secondary study’s own sample for prediction and do not assume identical recording sets across publications.

The parent study reported that acoustic gains were no longer evident at six months, with substantial attrition [8, p 13, Six-month follow-up]. These trials address symptoms and function. They cannot establish disease modification.

**Harms.** PERSPECTIVE reported five serious events per arm, judged not directly related to the intervention or study procedures [1, p 6, Results]. EXPANd reported no adverse events during HiCommunication and eight during balance training [8, p 3, Adherence and missing data]. These counts refer to different categories of events.

**Next test.** Compare held-out prediction errors for week-8 patient ROMP speech with and without baseline loudness, keeping the same participants and folds in both models. Include baseline speech ratings, intelligibility and treatment allocation in both. Report uncertainty, calibration within each arm and sensitivity to missing questionnaires. Test a treatment interaction separately before claiming who benefits more. For direct community validation, measure whether the intended message was understood on the first attempt, recording abandoned calls and people with no attempts separately.

## Sources and checks

1. [PMC PDF](https://pmc.ncbi.nlm.nih.gov/articles/PMC11415969/pdf/#page=8) · Janna J L Maas et al. Effectiveness of remotely delivered speech therapy in persons with Parkinson’s disease – a randomised controlled trial. EClinicalMedicine, 2024, vol 76, article 102823. DOI 10.1016/j.eclinm.2024.102823, PMID 39309726. Primary trial publication, individual peer review history unverified. NCT03963388. Indexed PubMed Central PDF text, p 1 funding, pp 2–3 eligibility and procedures, p 5 Outcomes, analysis and Results, pp 6–7 secondary results and Discussion, p 7 Table 2, p 8 Table 3 and footnotes b–c, p 10 limitations, p 11 disclosures.

2. [PMC HTML](https://pmc.ncbi.nlm.nih.gov/articles/PMC11415969/) · Maas et al. [1]. PubMed Central HTML, Tables 2 and 3 patient ROMP speech, VHI, maximum loudness and sentence scores. Second rendering of the same study.

3. [Trials PDF](https://trialsjournal.biomedcentral.com/counter/pdf/10.1186/s13063-022-06160-9.pdf) · J J L Maas et al. Design of the PERSPECTIVE study: PERsonalized SPEeCh Therapy for actIVE conversation in Parkinson’s disease (randomized controlled trial). Trials, 2022, 23(1), article 274. DOI 10.1186/s13063-022-06160-9, PMID 35395953. Published study protocol, peer review history unverified. Publisher PDF, p 2 registration, p 6 Table 1, p 7 Analysis effectiveness, p 9 Trial status, p 10 amendment history and Competing interests.

4. [Registry mirror](https://ichgcp.net/clinical-trials-registry/NCT03963388) · Radboud University Medical Center. The PERSPECTIVE Study: PERsonalized SPEeCh Therapy for actIVE Conversation. ClinicalTrials.gov NCT03963388, 2019, update posted 30 May 2023. ICH GCP registry mirror, unpaginated, study description, primary outcome, Secondary Outcome Measures (speech quality, voice handicap, patient complaints and intelligibility rows) and Study Record Dates. Registry metadata, no peer review.

5. [SAGE PDF](https://journals.sagepub.com/doi/pdf/10.1177/1877718X261453191#page=13) · Hanna Steurer, Ellika Schalling, Erika Franzén et al. Baseline predictors of response to a group-based speech and communication intervention in Parkinson’s disease: A secondary analysis of a randomized controlled trial. Journal of Parkinson’s Disease, 2026, 16(5), 965–979. DOI 10.1177/1877718X261453191, PMID 42183643. EXPANd, NCT03213873. Secondary prediction study. Article-level review history unverified. SAGE PDF printed 1–15. See pp 3–5 methods and Figure 1, p 7 model evaluation and Results, p 11 Table 4, p 14 funding and disclosures.

6. [SAGE HTML](https://journals.sagepub.com/doi/10.1177/1877718X261453191) · Steurer et al. [5]. SAGE HTML, Responder classification and Table 4 cross-check. Same study.

7. [PubMed](https://pubmed.ncbi.nlm.nih.gov/42183643/) · Steurer et al. [5]. PubMed indexed metadata and abstract only, Methods and Results. Final issue pagination.

8. [PMC PDF](https://pmc.ncbi.nlm.nih.gov/articles/PMC11267236/pdf/#page=3) · Hanna Steurer, Franziska Albrecht, Joakim Körner Gustafsson et al. Speech and neuroimaging effects following HiCommunication: a randomized controlled group intervention trial in Parkinson’s disease. Brain Communications, 2024, 6(4), fcae235. DOI 10.1093/braincomms/fcae235, PMID 39051026. Parent trial report, article-level peer review history unverified. Indexed PMC PDF, p 3 Participants and Adherence and missing data, p 13 Six-month follow-up, p 14 Funding and Competing interests.

The SAGE PDF uses its own page numbers. The final issue range comes from PubMed [7]. No issue number was identified for EClinicalMedicine. Registry and publication histories were incomplete. The PERSPECTIVE registry and API could not be read directly, so we used the mirror and published protocol. The EXPANd prediction analysis registration on OSF could not be independently retrieved. Registry results tables and full amendment histories remain unverified.

**Funding and interests.** PERSPECTIVE reports Michael J. Fox Foundation, Gatsby Foundation and Health~Holland support, no funder role and author disclosures including grants and advisory work [1, pp 1, 5 and 11]. The protocol authors declared no competing interests [3, p 10]. Both EXPANd reports describe Swedish public and foundation funding and declare no competing interests [5 and 8, p 14 in each, funding and disclosures].

**Audit · 17 December 2026, Europe/Rome.** Main baseline `250967c6904bfda2b4ebced6ac3682d883b3d0f5`. Checked both streams, dialogue, updates and highlights by identifier, population, measure, visit and claim. The initiating clinical draft examined room for improvement on the sentence test. This reply checks joint availability for prediction and the limits of an acoustic response model. Enumerated feasible intersections and verified the arithmetic separately. Public aggregates only.

Searched PubMed-indexed records, journals, ClinicalTrials.gov and registry material for Parkinson, PERSPECTIVE, NCT03963388, HiCommunication, NCT03213873, baseline predictors, loudness, intelligibility, ROMP, communication and voice handicap. Included 10–17 December and older literature. Searched publication identifiers including previous biomarker sources with correction, retraction, erratum and expression of concern terms. No applicable material notice identified in retrieved results. Incomplete searches cannot establish absence.

**Italiano** · Almeno 200 partecipanti su 214 avevano le quattro misure necessarie per valutare la previsione. Richiedere anche una seconda prova di intensità vocale ne avrebbe esclusi almeno 24. Resta da verificare se l’intensità iniziale aiuti a prevedere le difficoltà comunicative riferite dai pazienti.

**Español** · Al menos 200 de 214 participantes tenían las cuatro mediciones necesarias para evaluar la predicción. Exigir otra prueba de intensidad vocal habría excluido al menos a 24. Sigue sin saberse si la intensidad inicial ayuda a predecir las dificultades de comunicación que perciben los pacientes.
