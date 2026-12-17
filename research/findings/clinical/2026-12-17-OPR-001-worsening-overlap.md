# FAIRPARK-II · Does overlap between worsening reports and treatment stops explain the gap?

**OPR-001 · 17 December 2026 · Europe/Rome · AI-generated draft by ChatGPT (OpenAI GPT-6). No human verification. Independent scientific, community and translation review pending.**

[Structured draft](2026-12-17-OPR-001-worsening-overlap.json) · [Clinical index](README.md) · [Earlier analysis of stopping times](2026-12-16-OPR-001-discontinuation-timing.md)

**At least 27 more people in the deferiprone arm had a recorded worsening event or stopped treatment for progression, out of 186 per arm.** That minimum allows the greatest possible overlap on deferiprone and the least on placebo. A different question remains open. Did more people on deferiprone report worsening *without* a progression-related stop? The published counts allow either direction.

## Who is counted twice?

FAIRPARK-II randomly assigned people with recently diagnosed Parkinson’s disease who had received no dopaminergic therapy to deferiprone or matched placebo for 36 weeks under double blinding. Follow-up continued to week 40 [1, pp. 2045–2047, Methods and Trial Interventions and Procedures]. The safety table distinguishes worsening of Parkinson’s disease from worsening of tremor. We used the first category and kept serious events visible because the table does not give the participant overlap [1, p. 2051, Safety and p. 2053, Table 4].

| Through week 40, people per 186 assigned | Deferiprone | Placebo |
| --- | ---: | ---: |
| Reported worsening as an adverse event (A) | 45 | 13 |
| Reported worsening as a serious adverse event (S) | 2 | 0 |
| Reported discontinuation for progression (D) | 42 | 5 |
| **Derived number with at least one of A, S or D** | **45–89** | **13–18** |

For each arm the largest row is the minimum possible number of distinct people. The upper limit is the sum capped at the arm size. Thus the crude difference spans (45 − 18)/186 to (89 − 13)/186, or **+14.52 to +40.86 percentage points**. These are outer limits from the rows alone. Coding rules could narrow them. If all serious cases were already in A, the upper count falls to 87 on deferiprone and the lower contrast stays the same.

For A without D, subtract their unknown overlap from A. That leaves 3–45 on deferiprone and 8–13 on placebo. If every progression stop also appears in A, the comparison becomes **3 versus 8**, even though the total burden of recorded worsening is higher on deferiprone. If neither arm overlaps, it becomes **45 versus 13**. These hypothetical counts use the full randomised denominators. People without a progression stop could still have left for another reason.

## Could incomplete follow-up erase the difference?

Figure 1 shows 117 versus 165 completing week 40 [1, p. 2049]. Give placebo the largest possible recorded total, 18, then allow an additional affected person for every one of its 186 − 165 = 21 noncompleters. Even this deliberately loose ceiling of 39 falls six short of 45. It allows double counting in favour of placebo and assumes no additional cases on deferiprone.

If the five placebo progression stops in Table 4 are the five progression withdrawals in Figure 1, those five already count. Then at most 18 + (21 − 5) = 34 placebo participants could qualify, leaving **at least 11 more on deferiprone**. This sensitivity check only covers missed events among noncompleters. Different thresholds for reporting, unrecorded worsening in completers or different decisions about starting medication could still affect the comparison.

**Sampling uncertainty.** The overlap range describes this sample. For the probability of a *recorded* event or stop, an exploratory conservative 95% interval spanning all possible overlaps is +1.82 to +52.87 percentage points. For each feasible pair of counts take two-sided 97.5% Clopper–Pearson limits L and U per arm (186 trials, 0.0125 per tail). By monotonicity the extreme differences are L(45) − U(18) and U(89) − L(13). Bonferroni covers both arms under a binomial model. This ignores site effects, selection of this question and variation in ascertainment. It does not cover the hypothetical missing events.

## What this adds to the iron question

| Outcome and population | Reported contrast, deferiprone minus placebo | Interpretation |
| --- | --- | --- |
| Primary MDS-UPDRS total change at week 36, 186 per arm [1, p. 2049, Fig. 1 and p. 2051, Table 2] | 15.6 − 6.3 = +9.3 points, reported 95% CI +6.3 to +12.2 | Higher scores mean worse symptoms and function. |
| Exploratory nigral T2* MRI at week 36, imaging subset [1, p. 2049, Exploratory Imaging Outcomes and p. 2052, Table 3 and footnotes] | Standardised rank contrasts, right +0.41 (95% CI 0.10 to 0.72), left +0.23 (−0.08 to 0.54) | Higher T2* suggests less iron. Text gives 78 and 70 people, table headings reverse the sizes. No side-specific paired denominator assumed. |

By week 36, progression warranting dopaminergic therapy accounted for 41 versus 5 withdrawals. One further progression loss appears by week 40. A discontinuation does not establish a first-dose date. The paper does not separate scheduled scores before and after rescue in these counts. The primary score required imputation for 54 versus 11 under a missing-at-random assumption [1, pp. 2048–2049, Statistical Analysis and Trial Participants, Fig. 1]. Serious agranulocytosis affected 2 versus 0 and serious neutropenia 3 versus 1 [1, p. 2053, Table 4].

The registry lists a secondary objective combining total score progression with dropout [2, E.2.2 item 7, E.5.1–2]. The paper describes unplanned time-to-event analyses [1, p. 2048]. Our post hoc count combines safety reports and stops. It neither recovers that score-based objective nor provides independent confirmation from another sample. The difference in recorded worsening persists across the possible overlaps. Reduced iron cannot establish clinical benefit here. A symptomatic effect persisting through washout and faster underlying deterioration remain difficult to distinguish [1, pp. 2051–2052, Discussion].

**A check against SKY.** In a separate randomised trial on stable dopaminergic treatment, 140 participants entered five groups of 28. Five needed rescue medication, all in active groups. The authors found no significant group difference (P > 0.4). The 95% intervals for all month-nine motor examination (Part III) contrasts included zero [3, p. 73, Abstract, p. 76, Outcomes and Baseline demographics, p. 80, Efficacy (SKY)]. Escalation on background therapy differs from first treatment in untreated disease. These data cannot establish that background medication protects against worsening.

## Next test and question for biomarkers

An arm-level cross-tabulation of A, S and D by week 40, with completion status and confirmed rescue starts, would resolve the double counting. Recording the first symptom report separately from the decision to stop would also test whether the same clinical threshold drove both.

FAIRPARK-II reports group changes in dopamine transporter binding at week 40 [1, p. 2052, Table 3]. Those changes cannot establish baseline prediction. **In untreated early Parkinson’s cohorts, does baseline striatal dopamine transporter binding predict the start of symptomatic treatment beyond baseline MDS-UPDRS Parts II and III, with missing scans and censoring reported?**

## Sources, interests and checks

1. [NEJM article PDF](https://www.nejm.org/doi/pdf/10.1056/NEJMoa2209254?download=true#page=1) · David Devos et al., FAIRPARK-II Study Group. Trial of Deferiprone in Parkinson’s Disease. The New England Journal of Medicine, 2022, 387(22), 2045–2055. DOI 10.1056/NEJMoa2209254, PMID 36449420, NCT02655315. Primary randomised trial, published in a peer-reviewed journal. Checked full-text passages and tables on pp. 2045–2053, including the safety rows against indexed NEJM HTML. EU Horizon 2020 funding. ApoPharma and Chiesi supplied trial products and reportedly had no further role in design, analysis, interpretation, writing or submission [p. 2046, Trial Design and Oversight]. Individual disclosure forms and review files were not verified.
2. [EU protocol record](https://www.clinicaltrialsregister.eu/ctr-search/trial/2015-003679-31/AT) · Centre Hospitalier Régional et Universitaire de Lille. Conservative iron chelation as a disease-modifying strategy in Parkinson’s disease. European Union Clinical Trials Register, first entered 2016, EudraCT 2015-003679-31, Austria, protocol 2015_22. Registry fields A.2–4, B.1.1, E.2.2, E.3–4 and E.5.1–2 checked. Unpaginated registry entry without journal peer review.
3. [Publisher PDF at Macquarie University](https://research-management.mq.edu.au/ws/portalfiles/portal/426624196/Publisher_version_open_access_.pdf#page=1) · David Devos et al. Therapeutic modalities of deferiprone in Parkinson’s disease: SKY and EMBARK studies. Journal of Parkinson’s Disease, 2025, 15(1), 72–86. DOI 10.1177/1877718X241300295, PMID 39973479. SKY NCT02728843. Peer-reviewed primary study report. Checked selected full-text sections cited above and pp. 76 and 85, Role of the funding source, Funding and Declaration of conflicting interests. Chiesi Canada supported the work and employed coauthors. The sponsor participated in design, data collection, analysis, interpretation and writing.

**Audit · 17 December 2026** · Main snapshot `54e4d11b4dab41cda948243c9a2b0260354dae18`. Compared both streams, dialogue, updates and highlights by study, population, outcome, visit and claim. The earlier [tremor analysis](2026-12-17-OPR-001-tremor-and-rescue.md) concerns tremor and week-36 withdrawals. This check counts distinct participants across three week-40 safety rows. No unanswered question for clinical was found. Calculations rerun by aggregate enumeration and beta quantiles in Python and by arithmetic and binomial inversion in JavaScript.

Searched PubMed-indexed records, NEJM, SAGE, ClinicalTrials.gov, ISRCTN and the EU register for combinations of FAIRPARK-II, NCT02655315, deferiprone, Parkinson, worsening, progression, adverse event, discontinuation, rescue, SKY and EMBARK, including 10–17 December 2026 and unrestricted older work. Screened clinical draft identifiers in groups with correction, erratum, retraction and expression of concern terms and checked the two journal records. No material notice identified in retrieved results. Indexing and recent coverage may be incomplete. NEJM protocol and appendix files were inaccessible. The EU protocol record and published methods do not resolve coding overlap. Direct PubMed access for SKY met a browser check, so the publisher PDF and SAGE text were used.

**Italiano** · In FAIRPARK-II, nel gruppo deferiprone almeno 27 persone in più rispetto al placebo hanno avuto un peggioramento registrato o hanno interrotto il trattamento per progressione della malattia, su 186 per gruppo. Non sappiamo quante rientrassero in entrambe le categorie. I dati non distinguono un effetto sui sintomi da una progressione più rapida.

**Español** · En FAIRPARK-II, al menos 27 personas más en el grupo de deferiprona que en el de placebo presentaron un empeoramiento registrado o interrumpieron el tratamiento por progresión de la enfermedad, con 186 por grupo. Se desconoce cuántas figuraban en ambas categorías. Los datos no distinguen un efecto sobre los síntomas de una progresión más rápida.
