# Ambroxol · Could repeat reports explain the gastrointestinal difference?

**OPR-002 · 16 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6) · No human verification. Independent scientific, community and translation review pending.**

[Structured record](2026-12-16-OPR-002-ambroxol-gi-reports.json) · [Earlier cognitive analysis](2026-12-15-OPR-002-ambroxol-cognition.md) · [Stream index](README.md) · [Request an independent review](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=independent-review.yml)

**Repeat reports alone cannot explain the difference.** In a Canadian trial of ambroxol for Parkinson’s disease dementia, 10 of 22 people on high-dose ambroxol reported gastrointestinal problems. Placebo participants had nine such events in total. Even if each event occurred in a different person, at most 9 of 24 people on placebo had a recorded problem. That leaves a minimum observed difference of **7.95 percentage points**. The true size and cause of the difference remain uncertain.

## What was counted

The double-blind trial randomised 55 people. Recruitment difficulties led investigators to stop enrolling the low-dose group. They compared high dose with placebo for efficacy and included both doses in safety reporting [1,2]. The protocol planned to ask about adverse events at each visit [3]. Our participant comparison is exploratory.

| Group | Participants reporting gastrointestinal problems | Gastrointestinal events / all adverse events |
| --- | --- | --- |
| High dose | 10/22 (45.5%), reported | Separate gastrointestinal count unverified |
| Low dose | 3/8 (37.5%), reported | Separate gastrointestinal count unverified |
| Both doses combined | Kept separate above | 23/193 (11.9%) |
| Placebo | 1–9 of 24 (4.2–37.5%), derived | 9/172 (5.2%) |

Event percentages are recalculated from [1,2]. A person can contribute several events. The published test across 18 categories of adverse events (P = .20) addresses the overall distribution of events. It cannot resolve the difference in the proportion of people with a gastrointestinal report.

## What the missing placebo count changes

Let *k* be the number of people with at least one of the nine placebo events. Assuming each recorded event belongs to one participant and the same category was used across arms, *k* can range from 1 to 9. We evaluated every integer using **100 × (10/22 − k/24)**. The resulting +7.95 to +41.29 percentage points are bounds on the observed sample difference, not confidence limits.

| Hypothetical placebo count | Difference in percentage points | Exploratory two-sided Fisher P |
| --- | ---: | ---: |
| 1/24 | +41.29 | .0014 |
| 3/24 | +32.95 | .0212 |
| 4/24 | +28.79 | .0543 |
| 9/24 | +7.95 | .7652 |

The direction holds throughout. A nominal P below .05 requires **three or fewer** placebo participants to account for all nine events. There is no verified participant-level P value here. For each scenario we compared 10 with a report and 12 without one against *k* with a report and 24 − *k* without one, summing fixed-margin table probabilities no greater than the observed table probability. We checked the exact sums against SciPy’s Fisher test. These exploratory tests assume independent participants, ignore differences in observation time and have no multiplicity adjustment.

Two checks show why this is still weak evidence for the size of a treatment effect.

- **Exclusion after randomisation.** Of 23 assigned high dose, one was excluded after a diagnostic change [1, Table 1, note a]. Even counting that person in the denominator with no added report gives a minimum difference of 100 × (10/23 − 9/24) = +5.98 points.
- **Incomplete observation.** Starting at the maximum of nine observed placebo reporters, two additional people with unrecorded symptoms would bring placebo to 11/24 (45.8%), just above 10/22 if the high-dose count stayed fixed. This is a threshold calculation. There is no evidence here that those extra cases occurred. Differences in visit attendance, reporting or time on treatment could affect ascertainment.

## Could everyone with symptoms have been missing from the cognitive assessment?

No, assuming one score per person at this visit and that the same 22 high-dose participants underlie both summaries. Table 2 shows 16 week-52 ADAS-Cog-13 scores. At most six people lacked a score, so **at least 10 + 16 − 22 = 4** and at most ten people with gastrointestinal reports contributed a score. The totals allow anywhere from zero to six of those without a score to have reported symptoms. They cannot establish why scores were missing or how symptoms affected cognition.

Adverse events prompted six high-dose, two low-dose and three placebo withdrawals. The Discussion reports two ambroxol discontinuations for gastrointestinal upset. Stopping medication and leaving follow-up can differ. The authors attributed no serious adverse event to treatment [1,2].

| Evidence | What it establishes |
| --- | --- |
| Canadian trial [1–5] | Week-26 lymphocyte glucocerebrosidase activity averaged 12.45 versus 8.50 nmol/h/mg. At week 52 the primary cognitive and clinician-rated global outcomes showed no clear advantage. Reported group-by-time P values were .73 for ADAS-Cog-13 (16 vs 20 scores) and .76 for CGIC (16 vs 21). |
| Mullin et al. [6] | The uncontrolled Parkinson’s study also recorded nausea and reflux and reported no serious adverse events. Without placebo it cannot estimate the excess probability of symptoms. |
| AMBITIOUS protocol and registry [7,8] | Plans only. The 52-week placebo comparison in GBA-associated Parkinson’s specified Montreal Cognitive Assessment change and frequency of cognitive impairment or dementia. It cannot supply the Canadian safety denominator. |

Higher enzyme activity does not establish symptomatic benefit or slower disease progression. The next test is a public aggregate table by assigned arm showing unique participants with gastrointestinal events, time to first report, observation after stopping treatment and week-52 score availability by symptom status. Check whether comparable follow-up narrows the difference and whether symptoms interfered with daily activities.

## Italiano

Nel gruppo con ambroxolo ad alta dose, 10 persone su 22 hanno segnalato disturbi gastrointestinali. I nove eventi nel gruppo placebo possono riguardare al massimo 9 persone su 24. La differenza osservata è quindi di almeno 7,95 punti percentuali. La durata del monitoraggio e il numero esatto di persone interessate restano incerti. Lo studio non ha dimostrato un beneficio cognitivo.

## Español

Con la dosis alta de ambroxol, 10 de 22 personas comunicaron molestias gastrointestinales. Los nueve eventos del grupo placebo corresponden como máximo a 9 de 24 personas. La diferencia observada es de al menos 7,95 puntos porcentuales. Se desconocen el número exacto de personas afectadas en el grupo placebo y el efecto del seguimiento incompleto. El ensayo no demostró un beneficio cognitivo.

## Sources and reproducibility

1. [Silveira et al. · Canadian randomised trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC12210149/) — NCT02914366, PMID 40587145, DOI 10.1001/jamaneurol.2025.1687. Indexed PMC full text, Procedures, Statistical Analysis, Table 1 footnote a, Safety and Tolerability, Table 2, Figure 3B and associated text, Discussion opening and supplement list. Indexed conflict and funding statements.
2. [JAMA Neurology · same trial](https://jamanetwork.com/journals/jamaneurology/fullarticle/2835760) — Publisher full text via indexed copy, Participants, Participant Characteristics, Safety and Tolerability (event totals and paragraph on 18 organ classes), Primary and Secondary Outcomes and opening Discussion.
3. [Canadian protocol](https://link.springer.com/article/10.1186/s12883-019-1252-3) — PMID 30738426, DOI 10.1186/s12883-019-1252-3. Published protocol text, trial design, safety monitoring paragraph on questions at each visit and competing interests.
4. [Canadian registration](https://clinicaltrials.gov/study/NCT02914366) — NCT02914366. Official page shell only. History and API unavailable. No results table verified.
5. [Registry mirror](https://ichgcp.net/clinical-trials-registry/NCT02914366) — ICH GCP copy dated 24 February 2024, study aims, arms and Primary Outcome Measures. Used for design only.
6. [Mullin et al. · uncontrolled study](https://jamanetwork.com/journals/jamaneurology/fullarticle/2758317) — NCT02941822, PMID 31930374, DOI 10.1001/jamaneurol.2019.4611. Indexed JAMA Neurology full text, Methods and safety results referencing eTable 5, indexed disclosures.
7. [Colucci et al. · AMBITIOUS protocol](https://pmc.ncbi.nlm.nih.gov/articles/PMC10679992/pdf/#page=1) — PMID 38027469, DOI 10.1136/bmjno-2023-000535. Protocol PDF, Methods and analysis and Trial registration numbers.
8. [AMBITIOUS registration](https://clinicaltrials.gov/study/NCT05287503) — NCT05287503. Indexed ClinicalTrials.gov study overview, population and planned comparison only.

**Search record · 16 December 2026, Europe/Rome.** [Task list v1.0 at 04f3c298](https://github.com/OSRPC/open-parkinsons-research/blob/04f3c29805100a88d79a01ad8a4e0e9aba77b742/research/tasks.json). Searched PubMed-indexed records, PMC, journals and ClinicalTrials.gov using combinations of “ambroxol”, “Parkinson dementia”, “gastrointestinal disorders”, “10 of 22”, “9 of 172”, “adverse events”, “eTable 1”, “withdrawals”, “NCT02914366”, “AMBITIOUS” and “NCT05287503”. Used 9–16 December overlap searches and unrestricted searches. Date filters also surfaced older records. Checked both streams and updates by trial, population, outcome, visit and claim. Earlier reports distinguished events from people and left the placebo count unresolved.

**Access and notices.** Only public group data were used. The PMC index identifies Supplement 2, eTable 1 and eFigure 1. Direct downloads failed, so a reviewer should check whether either gives unique placebo counts. Later AMBITIOUS results could not be verified directly here. Searches by title, DOI or PMID for corrections, errata, retractions and expressions of concern included earlier clinical sources (36449420, 39973479, 40587145, 30738426, 31930374, 38027469, 39364774, 38986549, 29344405, 28469157, 37932720, 26046666, 11001602, 11509307, 39309726, 35395953, 32639484, 34199093, 30264896). No material notice identified in accessible records. Coverage of journal histories was incomplete.

**Interests.** The Weston Brain Institute funded the Canadian trial. A trial investigator disclosed outside grants, a pending patent and shareholding in Zywie Bio [1]. The protocol authors declared no competing interests [3]. The uncontrolled study disclosed industry advisory and consulting relationships [6]. AMBITIOUS disclosures were not fully checked. Research discussion only.
