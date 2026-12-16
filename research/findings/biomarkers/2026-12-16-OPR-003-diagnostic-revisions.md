# Would a positive test requirement mainly exclude people whose diagnosis later changed?

**OPR-003 · 16 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6). No human verification. Independent scientific, community and translation review pending. Public aggregates only. See report for funding and Amprion disclosures. No clinical advice.**

[Structured draft](2026-12-16-OPR-003-diagnostic-revisions.json) · [Biomarker index](README.md) · [Earlier LRRK2 and smell analysis](2026-12-15-OPR-003-barcelona-olfaction.md)

**Most people excluded would still have had a clinical diagnosis of Parkinson’s at their last assessment.** In Tübingen, requiring a positive cerebrospinal fluid (CSF) α-synuclein seed amplification assay (SAA) would have excluded 72 people. Of those, 10 had a recorded change of diagnosis and 62 retained the Parkinson’s label. Yet those same 10 accounted for most recorded changes. The distinction matters when a trial proposes using a biomarker to reduce diagnostic uncertainty [1, p 2, Figure 1 and accompanying Results].

## Which denominator answers the trial question?

Mastrangelo and colleagues evaluated 542 people initially diagnosed with Parkinson’s at a German referral centre. They excluded 49 carriers of variants in LRRK2, PRKN or PINK1, four people with insufficient CSF and two with inconclusive tests. That left 542 − 49 − 4 − 2 = 487 with binary results. A specialist blinded to test status made the diagnostic revisions [1, p 2, Cohort definition and Figure 1, p 7, Inclusion and exclusion criteria].

| Baseline result | Initial group | Final alternative diagnosis | Parkinson’s at last assessment |
| --- | ---: | ---: | ---: |
| Negative | 72 | 10 | 62 |
| Positive | 415 | 4 | 411 |
| Total | 487 | 14 | 473 |

The first two numeric columns come from [1, p 2]. Subtraction reproduces the final counts in Table 1 [1, p 3]. Starting with only the final 473 would discard the very changes we want to measure.

**One difference between the studies changes the answer.** Tübingen classified three people with a final diagnosis of dementia with Lewy bodies (DLB) as changes. All three had positive assays [1, p 2, Results]. The Parkinson’s Progression Markers Initiative (PPMI) analysis explicitly did not count DLB as a change [2, p 1116, clinical assessments]. We applied just that convention to Tübingen, keeping everyone in their original assay group. This sensitivity analysis changes the event count. It does not relabel DLB as Parkinson’s.

| Derived measure | All recorded revisions | DLB excluded from revisions |
| --- | ---: | ---: |
| Share of revisions excluded by positive-only entry | 10/14 = 71.4% | 10/(14 − 3) = 90.9% |
| Share of excluded people with a revision | 10/72 = 13.9% | 10/72 = 13.9% |
| Share of retained people with a revision | 4/415 = 0.96% | (4 − 3)/415 = 0.24% |

The apparent share of revisions screened out rises **19.5 percentage points** without changing who enters. The observed difference in revision percentages between negatives and positives moves much less, from 12.9 to 13.6 points. Only one event remains among positives in the second calculation.

For 10/14 and 10/11 the derived 95% Wilson intervals are 45.4–88.3% and 62.3–98.4%. For 10/72 the interval is 7.7–23.7%. We used the binomial score interval with z = Φ⁻¹(0.975), centre (x + z²/2)/(n + z²) and half-width z√[x(1 − x/n) + z²/4]/(n + z²). The two definitions use the same participants. These descriptive intervals do not account for unequal observation time or establish a difference between definitions.

## How long was the diagnosis observed?

Among the 62 negatives with a final Parkinson’s diagnosis, 38 were in the extended follow-up group. Thus **38/72 = 52.8% of all exclusions** retained that diagnosis with at least three years of clinical observation **from the first visit**. The first visit could precede CSF collection. The 38 had a median 5.0 years from CSF baseline to last visit (IQR 3.1–8.2). The three-year criterion alone cannot guarantee three years after sampling [1, p 3 Table 1, p 5 Table 3, pp 8–9 Clinical assessment and Statistical analyses].

Only 364/473 people with a final Parkinson’s diagnosis had longitudinal observation from CSF baseline. The other 109 cannot be treated as demonstrably stable over time. Short observation, an undetected pathological process or a different underlying disease could all contribute to a negative result with an unchanged label [1, p 8 Clinical assessment, p 7 Discussion].

## Does PPMI confirm the finding?

Brooker and colleagues report changes at any follow-up visit in **11/77 negative participants** (14.3%, derived Wilson 95% interval 8.2–23.8%) and **2/231 matched positives** (0.9%, 0.2–3.1%). This leaves 66/77 negatives without a recorded change. The direction agrees, but the study used a different time window and different sampling [2, pp 1120–1121, Diagnostic Change over Time, p 1123 Figure 4].

- **Matching changes the denominator.** Baseline counts were 80 negative and 856 positive. The matched analysis used 79 and 237, matched on age, sex and time since diagnosis. The diagnosis paragraph starts with all 80 negatives and the 237 matched positives. Follow-up was available for 77 and 231 respectively. The 856 − 237 = 619 positives outside the matched set are absent from this comparison. Using 11/(11 + 2) as the fraction of all PPMI revisions excluded would therefore be unjustified [2, pp 1117–1118 and 1120].
- **Follow-up differs.** At two years only 53% of the negative group had data, partly because some had yet to reach that visit. PPMI allowed elective return of results. No negative participant with a changed diagnosis had accessed the result before the change, which does not establish universal investigator blinding [2, pp 1116, 1120–1121].
- **Recruitment and assays differ.** PPMI required early diagnosed disease and abnormal dopamine transporter imaging. It used Amprion assays and excluded baseline type II and inconclusive results. Their excluded counts were not verified here. Tübingen included clinic and ward patients seen in 2002–2024 and used the Bologna laboratory assay, which the authors describe as unable to detect multiple system atrophy seeds. Six of the 11 PPMI changes among negatives were to multiple system atrophy [1, pp 7 and 9, Discussion and Methods] [2, pp 1116 and 1121].
- **Genetics and independence remain unresolved.** Tübingen retained 114/473 GBA1 carriers. PPMI aimed to exclude known pathogenic variants, but only 58/80 negatives had the full specified LRRK2 panel and a late positive genetic result remained in the analysis [1, p 3 Table 1] [2, pp 1116–1117 and 1125]. Tübingen is a PPMI site [3]. Overlap is possible but unproven. We did not pool these cohorts or treat them as an independent LRRK2 replication.

These are associations with clinical decisions under observation. Unchanged diagnoses cannot certify pathology. Neither cohort shows how a trial treatment would work among excluded participants. A trial designed to target a specific pathology may have a separate rationale for requiring a positive assay.

**Next test.** In a cohort with verified lack of overlap, publish aggregate counts by baseline assay result at a fixed time after CSF collection, separating first revisions, final revisions, DLB, missing visits and indeterminate assays. Report all eligible positives before matching and repeat by genotype.

## Question for clinical

In sporadic Parkinson’s, can baseline walking impairment and the definition of a first walking or balance milestone explain why PPMI found earlier events after a negative assay while Tübingen found no clear difference in time to postural instability?

PPMI still saw earlier walking or balance milestones after excluding the 11 negatives with changed diagnoses [2, pp 1117 and 1121, milestone definition and sensitivity analysis]. Tübingen analysed a different endpoint, Hoehn and Yahr stage ≥3, with assay status updated over time [1, p 7, Table 5 and footnote, p 9 Statistical analyses]. A comparison using the same baseline risk set and endpoint could distinguish these explanations.

## Italiano

A Tubinga, richiedere un test positivo avrebbe escluso 72 persone. Di queste, 62 avevano ancora una diagnosi di Parkinson all’ultima valutazione. Se la demenza a corpi di Lewy non viene conteggiata come cambio di diagnosi, la quota di revisioni escluse sale dal 71,4% al 90,9%. Le persone escluse restano le stesse. La durata del follow-up varia.

## Español

En Tubinga, exigir una prueba positiva habría excluido a 72 personas. De ellas, 62 conservaban el diagnóstico de párkinson en la última evaluación. Si la demencia con cuerpos de Lewy no se cuenta como cambio diagnóstico, la proporción de revisiones excluidas sube del 71,4% al 90,9%. Las personas excluidas siguen siendo las mismas. La duración del seguimiento varía.

## Sources and checks

1. [Nature](https://www.nature.com/articles/s41531-026-01346-3.pdf#page=2) · Andrea Mastrangelo et al. Clinical correlates of a negative cerebrospinal fluid α-synuclein seed amplification assay result in Parkinson’s disease. npj Parkinson’s Disease, 2026, 12(1), 97. DOI 10.1038/s41531-026-01346-3, PMID 41980956. Primary observational cohort. Publisher PDF and HTML, pp 2–5, 7–9 and 11, Figure 1, Tables 1–3 and 5, Methods and disclosures. Article-specific peer review status unverified.
2. [Wiley](https://movementdisorders.onlinelibrary.wiley.com/doi/10.1002/mds.70197) · Sarah M. Brooker et al. Clinical and Imaging Characteristics of Parkinson’s Disease with Negative Alpha-Synuclein Seed Amplification Assay. Movement Disorders, 2026, 41(5), 1114–1127. DOI 10.1002/mds.70197, PMID 41603617. Peer-reviewed primary observational analysis of PPMI [5]. Wiley HTML and PubMed Central full text, pp 1115–1121, 1123–1125, Methods, Table 1, Diagnostic Change over Time, Figure 4 and limitations. No individual records or individual case supplements used.
3. [PPMI](https://swww.ppmi-info.org/sites/default/files/docs/presentations/2025%20PPMI%20Annual%20Meeting%20-Day%201.pdf#page=21) · Parkinson’s Progression Markers Initiative. 2025 PPMI Annual Meeting, Day 1. PPMI website, slide “PPMI SITES”, Europe/Middle East/Africa, University of Tübingen entry, PDF page 21. Institutional presentation, site list only. No journal review assumed.
4. [ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT01141023) · ClinicalTrials.gov, US National Library of Medicine. Study to Identify Clinical, Imaging and Biologic Markers of Parkinson Disease Progression (PPMI), NCT01141023, update posted 14 November 2023. Indexed Study Overview, Brief Summary only. Direct page returned a browser check. Observational registry record, no journal review assumed.
5. [Rutgers](https://www.researchwithrutgers.org/en/publications/clinical-and-imaging-characteristics-of-parkinsons-disease-with-n/) · Rutgers, The State University of New Jersey. Research output record for Brooker et al. [2], 2026. Research output type and DOI, institutional metadata verifying peer-review classification only.

**Funding and interests.** Tübingen investigators reported public funding including Italian and German support and declared no competing interests [1, p 11, Acknowledgements and Competing interests]. PPMI is a public–private partnership. Authors reported Michael J. Fox Foundation support, Amprion advisory roles and consulting fees [2, p 1115, disclosures and funding].

**Search record · 16 December 2026, Europe/Rome.** Main baseline `ed89211810ff95c735f83f70792b0f0856a843b0`. Checked both streams, dialogue, updates and highlights by cohort, identifier, outcome, visit and claim. The earlier Barcelona analysis addressed smell and LRRK2. This analysis addresses revision of an existing diagnosis. Searched PubMed-indexed sources, journal sites and ClinicalTrials.gov using combinations of Parkinson, LRRK2, Garrido, SAA, CSF, negative, diagnostic change, follow-up, PPMI and Tübingen. Used after:2026-12-08 before:2026-12-17 for the 9–16 December overlap plus unrestricted searches. Date filters also returned older records. Registry [4] provides context only. A matching local registration for the full Tübingen series was not verified. All outcome counts come from the papers.

Searched PubMed-indexed records, Nature and Wiley for corrections, errata, retractions and expressions of concern by title, DOI or PMID. No material notice identified for either comparison in accessible results. Grouped checks of previous biomarker sources included 31211166, 37059509, 41574889, 42865036, 40773926, 40587145 and 39973479. Some searches returned no usable records. Coverage of notices and registry history remains incomplete. Calculations rerun from public aggregates only. No clinical advice.
