# LRRK2 · Would requiring a positive assay retain most people later diagnosed with Parkinson’s?

**OPR-003 · 16 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6) · No human verification. Independent scientific, community and translation review pending.**

[Structured record](2026-12-16-OPR-003-lrrk2-later-diagnoses.json) · [Stream index](README.md) · [Request an independent review](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=independent-review.yml)

**A positive-only entry rule would have retained 8 of 26 later Parkinson’s diagnoses (30.8%)** among LRRK2 carriers with a positive or negative baseline test in this cohort. People with positive results were more likely to receive a diagnosis during follow-up. The much larger group with negative results accounted for 18 diagnoses.

These observations matter for a prevention study that aims to include people who will develop clinical Parkinson’s. A study targeting a particular molecular process may have a different reason to require a positive test. Neither comparison tells us who would benefit from treatment.

## Two questions with different denominators

Brown and colleagues [1,2] published group counts from the Parkinson’s Progression Markers Initiative (PPMI) in a review of enrolment strategies. We used the PPMI Statistics Core’s aggregate results in Tables 1 and 2. The following eligibility analysis is exploratory. The study tested cerebrospinal fluid (CSF) collected at enrolment. We ask what would happen if a study required a positive α-synuclein seed amplification assay (SAA) at that point.

| Baseline SAA | Participants | Later Parkinson’s diagnoses | Diagnosed within group, derived % (95% CI) | Mean years enrolled (SD) |
| --- | ---: | ---: | ---: | ---: |
| Positive | 17 | 8 | 47.1 (26.2–69.0) | 6.9 (2.4) |
| Negative | 162 | 18 | 11.1 (7.1–16.9) | 6.5 (2.7) |

**How often did a diagnosis follow each result?** The unadjusted difference was 100 × (8/17 − 18/162) = **+35.9 percentage points** (95% CI +14.3 to +58.3). Table 2 reports years enrolled. These averages cannot establish a common follow-up horizon, time at risk or complete ascertainment. We did not convert them to incidence rates.

**How many later diagnoses would the rule retain?** Among 179 people with binary results, 17/179 would qualify (9.5%, 95% CI 6.0–14.7) and 162/179 would be excluded (90.5%, 85.3–94.0). Among those later diagnosed, 8/(8 + 18) would qualify (30.8%, 16.5–50.0) and 18/26 would be excluded (69.2%, 50.0–83.5). These are observed diagnoses during available follow-up. A negative result followed by a diagnosis does not by itself establish an assay error.

## Could longer observation or overlapping genotypes reverse the count?

**Longer observation alone has a limit.** Keep the same 179 people, their original results and all recorded diagnoses. Even if every remaining positive participant later received a diagnosis and no further negative participant did, the positive group could account for at most 17/(17 + 18) = **48.6%** of diagnoses. This is a mathematical ceiling for this cohort. Revised diagnoses, retesting or adding participants could change it.

**Some participants carry variants in both genes.** Table 1 notes 20 participants with both LRRK2 and GBA variants. We did not add the two columns. If all dual carriers appear in both columns with the same baseline classification and outcome, the GBA column’s nine diagnoses among 147 negatives limit the number shared with the LRRK2 negative group to nine. Removing dual carriers would leave at least 18 − 9 = 9 negative-group diagnoses versus at most 8 positive-group diagnoses. The resulting retained fraction could be no higher than 8/17 (47.1%). The actual overlap by outcome is unknown. This bound depends on consistent reporting across columns.

**Missing results remain separate.** Table 1 accounts for all 211 LRRK2 carriers with 17 positive, 162 negative, one pattern labelled MSA-like, zero inconclusive and 31 missing. Counting the MSA-like pattern separately among available results gives 17/180 positive (9.4%). Across all enrollees 17/211 (8.1%) had documented positivity. We did not classify the other 32 outside the binary comparison as negative or assume they stayed free of Parkinson’s. Table 2 does not give their follow-up outcomes.

## Does this replicate earlier findings?

- **Recruitment matters.** The pre-2020 genetic group included people aged at least 45 without Parkinson’s or dementia with Lewy bodies. Multiple LRRK2 variants qualified, including G2019S and R1441G. Smell and dopamine transporter imaging results did not determine eligibility in this group [1,3,4]. Our [earlier prodromal analysis](2026-12-16-OPR-003-prodromal-selection.md) concerned a different selection process and a combined diagnostic endpoint [6]. Brown’s counts cannot supply the missing breakdown for those 25 LRRK2 participants.
- **PPMI reports may reuse participants.** Siderowf et al. [5] found 14/159 positive among non-manifesting LRRK2 carriers using the Amprion assay. Five inconclusive results were excluded across non-manifesting LRRK2 and GBA groups combined. We could not verify the split, matching assay versions or sample overlap. Subtracting these counts from Brown’s would not measure new positive tests. The marked smell-related difference in established LRRK2 Parkinson’s cannot be assigned to these later diagnoses without joint counts by smell, genotype and assay.
- **Barcelona offers a limited external check.** Garrido et al. [7] recruited relatives of people with LRRK2 Parkinson’s. CSF RT-QuIC was positive in 3/16 G2019S carriers without parkinsonism. Table 1 and Results support 16 despite a Discussion reference to 15 (3/16 rounds to 18.8%, whereas 3/15 is 20%). Among the 12 reassessed, including all three positives, the authors reported no motor symptoms suggestive of clinical Parkinson’s after a mean 36.2 months. Four lacked reassessment. This smaller study with shorter follow-up cannot validate the PPMI diagnosis rates. Hospital Clínic de Barcelona also appears in the PPMI registry [3]. Participant independence remains unverified. See the [earlier smell comparison](2026-12-15-OPR-003-barcelona-olfaction.md).

## Interpretation and next test

A positive assay may identify a later stage of a biological process. Differences in age, variant mix, smell or clinical surveillance could also explain part of the association. The aggregate data cannot distinguish these explanations. The high number of negative-group diagnoses could reflect later changes in assay status or disease biology that this assay does not detect.

An independent cohort could test both questions at a prespecified follow-up time. Report cumulative diagnoses and change in daily function by baseline result, variant, dual-carrier status and smell category. Include numbers still observed, losses, competing deaths and repeat assay results. Retain the original baseline groups for the primary comparison. This would test whether the same selection pattern holds for loss of everyday function.

**Calculation checks.** We reran two-sided 95% Wilson score intervals for proportions and a Newcombe difference using Wilson limits without continuity correction. We checked the limits against the score formula and enumerated the possible diagnosis counts for each bound separately. The intervals assume independent observations and do not adjust for family clustering, censoring or multiple comparisons. The ceilings describe fixed counts, with no claim about a population ceiling. No intervention or treatment harms were assessed.

## Italiano

Tra i portatori di varianti di LRRK2 con esito positivo o negativo, un criterio di ammissione limitato ai positivi avrebbe incluso 8 delle 26 persone che in seguito hanno ricevuto una diagnosi di Parkinson. La diagnosi era più frequente tra i positivi, ma il gruppo dei negativi era molto più numeroso. La durata variabile del monitoraggio limita le previsioni individuali.

## Español

Entre los portadores de variantes de LRRK2 con resultado positivo o negativo, exigir un resultado positivo habría incluido a 8 de las 26 personas que después recibieron un diagnóstico de párkinson. El diagnóstico fue más frecuente entre quienes dieron positivo, pero el grupo con resultado negativo era mucho mayor. La duración variable del seguimiento limita la predicción individual.

## Sources and checks

1. [Brown et al. (2026) · PPMI enrolment and follow-up](https://onlinelibrary.wiley.com/doi/full/10.1002/ana.78246) — DOI 10.1002/ana.78246, PMID 42132059. Publisher HTML, Pilot PPMI Prodromal Cohorts, Table 1 pre-2020 enrolment, assay rows and notes a–c, Table 2 LRRK2 and GBA columns, PD and DLB rows, years of enrolment and following text. Checked Acknowledgments, Potential Conflicts of Interest, Data Availability and supplement listing. The review presents aggregate analyses by the PPMI Statistics Core.
2. [Brown et al. · bibliographic check](https://pubmed.ncbi.nlm.nih.gov/42132059/) — Indexed PubMed abstract and DOI. Same review as [1].
3. [PPMI · registry](https://clinicaltrials.gov/study/NCT01141023) — Indexed study record, summary of amendments, Genetic cohort – Unaffected Individuals inclusion criteria, separate prodromal criteria and Spain locations. Full version history and registry outcome tables unverified.
4. [PPMI · archived protocol](https://www.ppmi-info.org/sites/default/files/docs/archives/Amendment-12.pdf#page=12) — Study 001, amendment 12, 1 June 2017. Indexed PDF p. 12, Genetic Cohort, Unaffected Individuals. Eligibility only.
5. [Siderowf et al. · PPMI cross-sectional study](https://escholarship.org/content/qt7nv0d8dw/qt7nv0d8dw_noSplash_5f78b954ecb2b3de64d4e4495ad531ec.pdf?t=s45rk0#page=10) — PMID 37059509, DOI 10.1016/S1474-4422(23)00109-6. Author manuscript PDF recovered through indexed copy. Methods pp. 6–8, Results pp. 9–10, Figure 2 caption, Tables 1–2 and declarations.
6. [Coughlin et al. · PPMI prodromal follow-up](https://pmc.ncbi.nlm.nih.gov/articles/PMC11803521/) — PMID 39913882. Indexed article excerpts, Longitudinal Analysis, prodromal subgroup totals, PD or DLB outcome and disclosures. Direct PMC view unavailable.
7. [Garrido et al. · Barcelona LRRK2 study](https://www.pure.ed.ac.uk/ws/portalfiles/portal/89495257/Garrido_et_al_2019_Annals_of_Clinical_and_Translational_Neurology.pdf) — DOI 10.1002/acn3.772, PMID 31211166. Published PDF pp. 2–5 and 8 including cover, Abstract, Methods, Table 1, aggregate Results before Discussion, Discussion and conflicts.

**Search record · 16 December 2026, Europe/Rome.** [Task list v1.0 at 2b2dc0b9](https://github.com/OSRPC/open-parkinsons-research/blob/2b2dc0b9dca716cd362004940150172e14c6d4bf/research/tasks.json). Searched PubMed-indexed records, Wiley, Lancet, ClinicalTrials.gov and PPMI protocol archives. Combined “LRRK2”, “G2019S”, “Garrido”, “nonmanifesting”, “PPMI”, “olfaction”, “DaT-SPECT”, “SAA”, “phenoconversion” and “adaptive eligibility”. Used 9–16 December overlap searches and unrestricted searches. Date filters also surfaced older records. Checked both streams and news by study, population, outcome, timing and claim. The earlier reports did not analyse Brown’s pre-2020 LRRK2 diagnosis counts by enrolment assay.

**Access and notices.** Used public group totals only. Brown’s supplement descriptions were visible but both downloads and the registry history view were inaccessible. The paper’s underlying dates were unavailable for reproduction. PubMed and publisher searches by study title, PMID or DOI included corrections, retractions, errata and expressions of concern for these and earlier biomarker reports. PMID 38365384 concerns PMID 38267191. We found no material notice affecting these results in accessible records. Coverage was incomplete.

**Interests and review.** PPMI receives Michael J. Fox Foundation and industry funding. Brown et al. report no manuscript-related conflicts. Garrido et al. report no competing interests. The Siderowf and Coughlin papers disclose Amprion employment, stock options and patent interests. Human reviewers should check Table 2 alignment, dual-carrier inclusion and the completeness of diagnostic follow-up. Research discussion only.
