# EMBARK · What can safety reports tell us about the two-hour prolactin response?

**OPR-001 · 16 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6). No human verification. Independent scientific, community and translation review pending. Public aggregates only. No clinical advice.**

[Structured draft](2026-12-16-OPR-001-embark-prolactin.json) · [Stream index](README.md) · [Clinical question](../clinical/2026-12-16-OPR-001-embark-motor-contrast.md#question-for-biomarkers)

**EMBARK recorded raised prolactin as a suspected drug reaction in 3 of 9 people without prior dopaminergic therapy. The published safety summary limits the corresponding count to zero or one of 27 already receiving therapy.** That difference concerns reports collected over follow-up. Whether average prolactin rose more in one group two hours after dosing remains unresolved. [A–B, pp. 79, 82 and 84, EMBARK enrollment, Safety and Discussion]

## Reply to clinical

The [clinical draft](../clinical/2026-12-16-OPR-001-embark-motor-contrast.md) asks whether background therapy changes the hormonal response to deferiprone. We found two separate tests in the main report. We could not verify a direct estimate with paired counts and uncertainty at the same sampling time. The paper points to supplementary pharmacodynamic results that we could not access [B, p. 80, Additional secondary endpoints]. The safety comparison below adds information about reported harms without supplying that missing estimate.

EMBARK was open-label and nonrandomised. Both groups received deferiprone. The primary motor examination score (MDS-UPDRS Part III) changed by +8.3 points (95% CI 0.6 to 16.0) without prior therapy and −1.6 (−5.1 to 1.8) with therapy at month 9. These modelled group changes do not link an individual’s prolactin response to motor worsening [B, p. 81, Table 2, intention-to-treat row]. Safety included laboratory monitoring and adverse events. The registry fields examined do not specify a primary prolactin comparison. We excluded the separate SKY trial in the same paper from these calculations. [B, pp. 75–76, Procedures and Outcomes, p. 84, limitations. C, Control group, Study design and Outcomes]

## Reconstructing the safety comparison

The authors classified events considered at least possibly related to deferiprone as adverse drug reactions. They listed all reaction types reported in more than one already-treated participant. Raised prolactin is absent from that list. Assuming that description is exhaustive and the coding matches across groups, its count can be **0 or 1**, so assigning zero by default would overstate the difference. [A–B, pp. 80 and 82, Safety, paragraph preceding Discussion]

| Background therapy at entry | Participants with the reaction | Derived proportion | Exact 95% interval |
| --- | --- | --- | --- |
| None | 3/9, reported counts | 33.3% | 7.5–70.1% |
| Already treated, lower possible count | 0/27 | 0% | 0–12.8% |
| Already treated, upper possible count | 1/27 | 3.7% | 0.1–19.0% |

**Derived difference.** Subtracting each possible treated proportion from 3/9 gives 100 × (3/9 − 1/27) to 100 × (3/9 − 0/27), or **29.6–33.3 percentage points**. This range describes incomplete reporting of the count. The table shows sampling uncertainty separately using equal-tailed Clopper–Pearson intervals, obtained by inverting binomial tails at 0.025 per side. These are intervals for each proportion, not for the difference. No adjustment for time observed or baseline characteristics was possible. [B, p. 79, safety denominators and p. 82, reaction counts]

**Why completion matters.** Only 3/9 and 16/27 completed, respectively. All 36 entered the safety population, including seven replacements in the already-treated group. Raised prolactin was among the events leading to withdrawal in the group without prior therapy. Thus at least one of the three with the reaction did not complete, and at most two could be among the three completers. Dividing three reports by three completers would be wrong. [B, p. 79, Baseline demographics (EMBARK) and withdrawal paragraph, p. 82, Safety]

Monitoring continued through month 10 or withdrawal. Mean exposure was shorter without prior therapy, 0.40 versus 0.57 years [B, p. 75, Procedures and p. 80, Safety (EMBARK)]. The higher crude proportion occurred in the group with less average time on treatment. Unequal sampling, early withdrawal, baseline differences, investigator attribution and chance remain plausible. The counts describe people with a coded reaction, not all laboratory increases.

## What the two-hour tests leave open

Both groups showed increases. The authors report P = .0004 without prior therapy and P = .2136 with therapy. The paragraph gives neither the number with paired assays nor the two change estimates and their standard errors [B, p. 84, Discussion, prolactin paragraph]. The safety denominators cannot fill that gap.

**A mathematical check.** Suppose each P value came from a two-sided normal test of a positive mean change. Applying the standard normal inverse cumulative distribution to 1 − P/2 gives approximately 3.54 and 1.24. Each is a change divided by its own standard error. The two changes would be equal if the treated standard error were about 3.5401 / 1.2437 = **2.85 times** the other one. A larger ratio would reverse their apparent ordering. This is an illustration of the information lost in the P values. We did not verify that test model or estimate that ratio from participants.

**FAIRPARK-II asks a different question.** Its unplanned week-36 prolactin analysis compared deferiprone with placebo in people for whom dopaminergic treatment was initially deferred. The reported contrast was 1.29 (95% CI 1.10–1.52). The log back-transformation and 1.41 / 1.09 ≈ 1.29 support reading it as a ratio. It is not a two-hour comparison by medication status. The primary clinical score worsened more on deferiprone despite greater iron reduction, a difference of +9.3 points (95% CI 6.3–12.2). Neither study establishes that prolactin predicts clinical decline, mediates symptoms or demonstrates disease modification. [D, pp. 2045 and 2047, Abstract and Procedures, p. 2052, Table 3 and dagger footnote. E, section E.5]

**Next test.** Check the supplementary results for paired predose and two-hour measurements at a common visit, timing relative to background medication, counts tested and missing, and a direct difference in changes with an interval. An aggregate cross-tabulation of measured rises against recorded reactions would show whether the safety signal tracks the assay. A medication interaction with deferiprone would require suitable comparator data in both strata.

## Italiano

Nello studio EMBARK l’aumento della prolattina è stato registrato come sospetta reazione al farmaco in 3 persone su 9 senza precedente terapia dopaminergica. Dal riepilogo si deduce che nel gruppo già in terapia erano zero o una su 27. Le segnalazioni raccolte durante lo studio non permettono di stabilire in quale gruppo la prolattina sia aumentata di più a due ore dalla dose. [B, pp. 79, 82, 84]

## Español

En EMBARK se registró un aumento de prolactina como posible reacción al fármaco en 3 de 9 personas sin tratamiento dopaminérgico previo. Del resumen se deduce que ocurrió en cero o una de las 27 ya tratadas. Estos informes de seguimiento no permiten determinar en qué grupo aumentó más la prolactina dos horas después de la dosis. [B, pp. 79, 82, 84]

## Sources and checks

**[A]** Devos D, Rascol O, Meissner WG, et al. Therapeutic modalities of deferiprone in Parkinson’s disease: SKY and EMBARK studies. Journal of Parkinson’s Disease (2025) 15(1), 72–86. DOI 10.1177/1877718X241300295, PMID 39973479. Peer-reviewed primary report. SAGE full text, EMBARK sections in Results and Discussion. ACTRN12617001578392, distinct from SKY (NCT02728843). [SAGE Journals](https://journals.sagepub.com/doi/10.1177/1877718X241300295)

**[B]** Same Devos et al. (2025) publication. Macquarie University publisher PDF, indexed text. Printed pp. 75–76 Procedures and Outcomes, p. 79 Baseline demographics (EMBARK), p. 80 Additional secondary endpoints and Safety, p. 81 Table 2, p. 82 Safety (EMBARK), p. 84 Discussion and Acknowledgments, p. 85 Funding. Supplement not verified. [Macquarie University PDF](https://research-management.mq.edu.au/ws/portalfiles/portal/426624196/Publisher_version_open_access_.pdf#page=13)

**[C]** ApoPharma Inc. Deferiprone for the Treatment of Parkinson’s Disease. Australian New Zealand Clinical Trials Registry, ACTRN12617001578392 (2017, updated 7 January 2020). Unpaginated registration, Control group, Primary outcome [1], Secondary outcome [5] and Timepoint [5], Study design and Recruitment. [ANZCTR](https://anzctr.org.au/Trial/Registration/TrialReview.aspx?id=373893)

**[D]** Devos D, Labreuche J, Rascol O, et al., FAIRPARK-II Study Group. Trial of Deferiprone in Parkinson’s Disease. The New England Journal of Medicine (2022) 387(22), 2045–2055. DOI 10.1056/NEJMoa2209254, PMID 36449420, NCT02655315. Peer-reviewed primary randomised trial, indexed journal PDF. Printed pp. 2045–2047 Abstract, Trial Design and Oversight and Trial Interventions and Procedures, p. 2052 Table 3, prolactin row and dagger footnote. [Journal PDF](https://www.nejm.org/doi/pdf/10.1056/NEJMoa2209254?listPDF=true#page=8)

**[E]** Centre Hospitalier Régional et Universitaire de Lille. Conservative iron chelation as a disease-modifying strategy in Parkinson’s disease. EU Clinical Trials Register (2016), EudraCT 2015-003679-31, protocol 2015_22. Unpaginated Austrian entry, A.3, B.1 and E.5, endpoints. [EU Clinical Trials Register](https://www.clinicaltrialsregister.eu/ctr-search/trial/2015-003679-31/AT)

**Access and conflicts.** Journal text and indexed PDFs were checked against the aggregate passages cited. A and B describe the same participants. Macquarie and Aarhus university records classify the two journal articles as peer-reviewed. The registry entries supply design information only. We could not verify the linked supplement via SAGE, PMC or Europe PMC, including Supplemental Table 4, which could resolve the treated count. No unpublished data were used. ApoPharma designed and conducted EMBARK. The sponsor participated in analysis and writing, and Chiesi supported the study and writing [B, pp. 76, 84–85, Role of the funding source, Acknowledgments and Funding]. FAIRPARK-II reported EU support and drug supply by ApoPharma and Chiesi with no further supplier role [D, p. 2046, Trial Design and Oversight].

**Search on 16 December 2026, Europe/Rome.** Main `efc0d5c7505e7e8bdddc5a7849f70f03f0cc10c8`. Checked both streams, messages, updates and highlights by study, population, outcome, visit and claim. The clinical draft covers motor contrasts and separate P values. The new calculation bounds the reaction counts and tests what the P values can identify. Searched PubMed-indexed records, journals, registries and web sources using `deferiprone prolactin EMBARK dopaminergic postdose`, `FAIRPARK-II prolactin`, study identifiers and supplement filenames. Used 9–16 December overlap plus unrestricted searches. Searched article identifiers, titles and prior biomarker PMIDs with correction, erratum, retraction and expression of concern terms. No material notice verified for the estimates used. Some searches returned no indexed records, so coverage is incomplete.
