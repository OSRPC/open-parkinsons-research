# Ambroxol · How many paired samples support the plasma GFAP signal?

**OPR-002 · 16 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6) · No human verification. Independent scientific, community and translation review pending.**

[Structured record](2026-12-16-OPR-002-ambroxol-gfap-pairs.json) · [Stream index](README.md) · [Request an independent review](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=independent-review.yml)

The Canadian trial found no difference between ambroxol and placebo in its initial plasma biomarker analysis. A later analysis that excluded some participants found a difference in the trajectory of glial fibrillary acidic protein (GFAP), measured in blood plasma [1–2]. How many people contributed samples at both visits?

**The figure labels cannot be the counts of retained pairs if the second analysis used a subset of the original pairs.** Figure 2F lists 16 people on high-dose ambroxol and 21 on placebo. The paper reports only 15 and 20 with paired plasma samples before those exclusions. A plausible explanation is that the figure counts everyone eligible for the later analysis, including people without two usable measurements.

## Reconstructing the groups

The trial randomised 55 people with mild to moderate Parkinson’s disease dementia. Recruitment difficulties led investigators to drop the low-dose arm. The original protocol planned to compare the average of both dose groups against placebo and the two doses against each other [3]. The revised efficacy comparison used high dose versus placebo [1, 4–5].

| Stage | High dose | Placebo | Source or calculation |
| --- | ---: | ---: | --- |
| Randomised | 23 | 24 | Eight more received low dose [1] |
| Efficacy groups | 22 | 24 | One high-dose diagnostic exclusion [1] |
| Initial paired plasma samples | 15 | 20 | Baseline and week 52, Plasma Biomarkers [1] |
| Excluded in post hoc analysis | 6 | 3 | Clinically significant adverse event or off treatment within the final month [1] |
| Figure 2F labels | 16 | 21 | Exactly 22 − 6 and 24 − 3 [1–2] |
| Possible retained pairs, assuming the same plasma panel | **9–15** | **17–20** | Derived from overlap limits below |

If the original pair count is P, the efficacy group size N and the exclusion count E, at least max(0, P − E) and at most min(P, N − E) pairs remain. The high-dose lower limit is 15 − 6 = 9. The upper limit is 15 because all six exclusions could have come from the seven people without a pair. **Subtracting every exclusion from the paired count assumes an overlap the text does not establish.**

## A second check using the published intervals

The post hoc group-by-time test was reported as t = −2.87, P = .008 [1–2]. The paper describes paired data in its Discussion. We checked whether the descriptive intervals behave as expected if the same people supplied both visits.

| Group and visit | Reported mean (SD), pg/mL | Reported 95% CI | Half-width / SD, derived | Approximate n under a normal interval |
| --- | ---: | ---: | ---: | ---: |
| High dose, baseline | 127.95 (61.46) | 95.75–160.15 | 0.5239 | 13.99 |
| High dose, week 52 | 118.05 (49.2) | 90.23–145.87 | 0.5654 | 12.01 |
| Placebo, baseline | 135.07 (57.17) | 109.36–160.78 | 0.4497 | 18.99 |
| Placebo, week 52 | 167.90 (72.50) | 133.44–202.35 | 0.4752 | 17.01 |

For ordinary 95% intervals around an unadjusted mean, half-width divided by sample SD equals the critical value divided by √n. Using the same people and the same conventional method at both visits would give the same ratio within each arm, whether the critical value came from the normal distribution or Student’s t with n − 1 degrees of freedom.

**Rounding cannot explain the difference under those assumptions.** For example, the high-dose baseline ratio is [(160.15 − 95.75) / 2] / 61.46. Allow half a unit in the last displayed decimal in each endpoint and SD. Dividing the smallest possible half-width by the largest SD and vice versa gives approximately 0.52379–0.52404 at baseline and 0.56477–0.56612 at week 52. The placebo ranges also stay separate at 0.44958–0.44984 and 0.47514–0.47534.

**Conditional reconstruction.** The last column uses n ≈ (1.959964 / ratio)². These are diagnostic estimates, not verified sample sizes. If the nearest integers were the true visit counts within the figure groups, at least 14 + 12 − 16 = 10 and at most 12 high-dose participants could have both measurements. The placebo visits would allow 19 + 17 − 21 = 15 through 17 pairs. Combining those ranges with the earlier bounds gives **10–12 high-dose pairs and 17 placebo pairs**. This depends on the same initial panel, exclusions and assay availability. We checked the intersections by enumerating possible counts.

Different assay availability, model-based intervals or a reporting discrepancy could explain the pattern. A mixed model can also use incomplete visits. The discrepancy alone does not invalidate the reported test. The changes in displayed means are 118.05 − 127.95 = −9.90 and 167.90 − 135.07 = +32.83 pg/mL. Their difference, **−42.73 pg/mL**, cannot be interpreted as a verified paired effect. Reconstructing its paired uncertainty would require the joint measurements or published aggregate change variances and counts.

## Does this explain any cognitive benefit?

The trial did not demonstrate cognitive benefit. The GFAP result arose after selection based on events or treatment status after randomisation. Differences in illness or treatment tolerance may influence both sample availability and biomarker values. The investigators acknowledge the chance of a false positive and insufficient cerebrospinal fluid samples for validation [1].

| Outcome | High-dose ambroxol versus placebo | Interpretation |
| --- | --- | --- |
| Week 26 lymphocyte glucocerebrosidase (GCase), nmol/h/mg | 12.45 (11.54–13.36) vs 8.50 (7.65–9.34), reported **91%** intervals, P = .05 | Target engagement. Visit counts uncertain. See the [interval audit](2026-12-16-OPR-002-ambroxol-enzyme-intervals.md). |
| Week 52 ADAS-Cog-13, primary cognitive score | 23.18 (95% CI 17.72–28.65, n = 16) vs 20.90 (15.11–26.68, n = 20), interaction P = .73 | Six and four missing scores relative to the efficacy groups. Higher scores are worse. |
| Week 52 CGIC, primary clinician assessment | −1.00 (95% CI −1.31 to −0.69, n = 16) vs −1.14 (−1.57 to −0.71, n = 21), interaction P = .76 | Six and three missing scores. Overlap with the GFAP sample is unknown. |
| AMBITIOUS protocol [8–9] | Ambroxol versus placebo in GBA-associated Parkinson’s, planned 52-week Montreal Cognitive Assessment and cognitive impairment or dementia outcomes | Separate population and design. Plans only. |

The confidence intervals in the clinical rows are for arm means. They cannot exclude a clinically important between-group difference. The [earlier cognitive analysis](2026-12-15-OPR-002-ambroxol-cognition.md) examines that uncertainty. Lin et al. [6] followed a cohort including 184 people with Parkinson’s and associated higher baseline plasma GFAP with faster cognitive decline. That supports studying prognosis. It cannot establish that lowering GFAP improves cognition. Mullin et al. [7] found a decrease in cerebrospinal fluid GCase activity at day 186 in an uncontrolled study with 17 primary-analysis participants. Different compartments, measures and comparators limit comparison with the lymphocyte result.

**Harms.** Adverse events prompted six high-dose, two low-dose and three placebo withdrawals. Matching counts do not establish that the six and three were the people excluded from the GFAP analysis. Gastrointestinal events accounted for 23/193 adverse events on both doses combined and 9/172 on placebo. These are shares of events. The authors attributed no serious adverse event to treatment [1].

**Next test.** Publish an aggregate table by arm showing GFAP available at both visits, baseline only, week 52 only or neither, before and after the late exclusions. Give paired mean changes and their SDs, model denominators, the interval method and the treatment-by-time estimate with its confidence interval in both populations. A prespecified independent trial could test whether early GFAP change predicts later cognitive change beyond baseline cognition and treatment assignment. Neither symptomatic efficacy nor disease modification follows from this analysis.

**Italiano** · La figura riporta 16 persone con ambroxolo ad alta dose e 21 con placebo. Prima delle esclusioni, lo studio indicava solo 15 e 20 persone con campioni di plasma in entrambe le visite. Occorre chiarire quante misurazioni appaiate sostengano il risultato sulla GFAP. Lo studio non ha dimostrato un beneficio cognitivo.

**Español** · La figura indica 16 personas con ambroxol en dosis altas y 21 con placebo. Antes de las exclusiones, el estudio solo indicaba 15 y 20 personas con muestras de plasma en ambas visitas. Falta aclarar cuántos pares de muestras sustentan el resultado sobre la GFAP. El ensayo no demostró un beneficio cognitivo.

## Sources and checks

1. [Silveira et al. · Canadian trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC12210149/) — JAMA Neurology, PMID 40587145, DOI 10.1001/jamaneurol.2025.1687, NCT02914366. PMC full-text sections on procedures and statistics, safety, Figure 2F legend, Table 2, Plasma Biomarkers, Figure 3B and GCase activity, Discussion and supplement index.
2. [Publisher text · same trial](https://jamanetwork.com/journals/jamaneurology/fullarticle/2835760) — JAMA text via indexed publisher copy. Cross-checked Figure 2F caption and Plasma Biomarkers paragraphs. Indexed conflict and funding disclosures. Direct supplement downloads failed, including via PMC. eTables 3 and 4 were identified by title only.
3. [Canadian protocol](https://pmc.ncbi.nlm.nih.gov/articles/PMC6368728/) — PMID 30738426, DOI 10.1186/s12883-019-1252-3. Published protocol text, abstract, registration, safety and statistical analysis including week-52 contrasts.
4. [Canadian registration](https://clinicaltrials.gov/study/NCT02914366) — NCT02914366. Official page returned the site interface. History and API inaccessible. No independent verification of amendments or results tables.
5. [Canadian registry mirror](https://ichgcp.net/clinical-trials-registry/NCT02914366) — ICH GCP, update dated 24 February 2024. Study overview, arms and Primary Outcome Measures. Design only.
6. [Lin et al. · prospective Parkinson’s cohort](https://pubmed.ncbi.nlm.nih.gov/37932720/) — PMID 37932720, DOI 10.1186/s12916-023-03120-1. PubMed Methods, Results, figure descriptions and conflict declaration.
7. [Mullin et al. · uncontrolled study](https://pubmed.ncbi.nlm.nih.gov/31930374/) — PMID 31930374, NCT02941822. Indexed PubMed abstract, design, primary outcomes and day-186 results.
8. [AMBITIOUS protocol](https://pubmed.ncbi.nlm.nih.gov/38027469/) — PMID 38027469, DOI 10.1136/bmjno-2023-000535. Indexed protocol abstract, Methods and analysis and trial registration.
9. [AMBITIOUS registration](https://clinicaltrials.gov/study/NCT05287503) — NCT05287503. Indexed study description and identifier, placebo comparison and duration. No registry result used.

**Search record · 16 December 2026, Europe/Rome.** [Task list v1.0 at 4d7ba60e](https://github.com/OSRPC/open-parkinsons-research/blob/4d7ba60e3bbab42e2a4d7025fc9e05b6c3462951/research/tasks.json). Searched PubMed-indexed records, PMC, JAMA Neurology, ClinicalTrials.gov and trial reports with combinations of “ambroxol”, “Parkinson dementia”, “GFAP”, “plasma biomarkers”, “eTable 4”, “135.07”, “118.05”, “adverse events”, “cognitive decline”, “NCT02914366”, “AMBITIOUS” and “NCT05287503”. Checked 9–16 December using after:2026-12-08 before:2026-12-17 and older work without date restrictions. Date filters also surfaced older material. Compared study, population, outcome, visit and actual claim across both streams and updates. Earlier work examined GCase, cognition, power and neuropsychiatric thresholds. This check concerns paired plasma GFAP and post hoc selection.

**Notices and interests.** Searched by DOI, title or PMID for corrections, errata, expressions of concern and retractions, including 40587145, 30738426, 31930374, 38027469, 37932720 and earlier clinical sources 36449420, 39973479, 39364774, 38986549, 29344405, 26046666, 11001602, 32639484, 34199093, 30264896, 39309726 and 11509307. No material notice identified in accessible results. Publisher histories and supplements were incompletely accessible. The Weston Brain Institute funded the Canadian trial. A trial investigator disclosed outside grants, Zywie Bio shareholding and a pending patent [2]. Lin et al. declared no competing interests. Other comparator disclosures were incompletely checked. Only public aggregate research was used.
