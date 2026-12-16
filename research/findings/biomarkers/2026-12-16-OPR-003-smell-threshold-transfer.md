# Does a 95% sensitivity target for brain pathology preserve 95% of positive CSF tests?

**OPR-003 · 16 December 2026 · Europe/Rome**  
**AI-generated draft by ChatGPT (OpenAI GPT-6). No human verification. Independent scientific, community and translation review pending.**

[Structured draft](2026-12-16-OPR-003-smell-threshold-transfer.json) · [Biomarker index](README.md) · [Research questions](../../tasks.json)

**The published figures imply that about 12 in every 100 people with positive assays would have been screened out.** This estimate applies to a mixed research cohort. The threshold was chosen to detect cortical Lewy body pathology at autopsy. The validation question in living people was whether a model using smell identification, age and sex would predict a positive cerebrospinal fluid (CSF) α-synuclein seed amplification assay (SAA) [1, pp. 5–7, Figure 3a and Methods]. A study using that screen to ration access to testing could miss eligible participants even with a technically perfect follow-up process.

## Where the threshold came from

Mastenbroek and colleagues developed the model in 358 participants from the Arizona Study of Aging and Neurodegenerative Disorders and Brain and Body Donation Program. They compared University of Pennsylvania Smell Identification Test (UPSIT) results obtained during life with pathology after death. The 95% sensitivity threshold used in Figure 3 came from this autopsy dataset [1, pp. 5–7, Figure 3a, Participants, Outcomes and Statistical analyses].

The separate Parkinson’s Progression Markers Initiative (PPMI) sample included 1,209 people with UPSIT and CSF testing, including healthy controls. The authors report 68.8% assay positivity. Methods exclude participants with a genetic Parkinson’s disease mutation and those recruited through the prodromal cohort. PPMI used the Amprion assay in life. Arizona used a different assay on postmortem CSF, with brain pathology as the reference [1, p. 3, Sensitivity analyses, pp. 6–7, Methods]. The registry identifies the observational cohort [4, Study Overview]. Other PPMI analyses may reuse participants. We did not pool them.

## What the published percentages imply

Figure 3b–c [1, p. 5] reports the following results for the PPMI sample. The intervals reflect 1,000 model development and classification iterations [1, p. 5 caption and p. 7, Statistical analyses].

| Reported measure | Estimate (95% interval) | Denominator |
|---|---:|---|
| CSF tests avoided if only the higher-risk group is tested | 26% (24–29) | Everyone in the validation sample |
| Negative predictive value (NPV) | 69% (64–74) | People the screen would leave untested |
| Positive predictive value (PPV) | 82% (80–85) | People the screen would send for testing |
| Accuracy of the risk classification | 79% (77–81) | Everyone in the validation sample |

**Derived calculation.** The denominator for trial exclusion is everyone who would test positive if tested. Assume the study requires a positive assay and sends only the higher-risk group for testing. Hold all other eligibility conditions aside.

| Quantity | Calculation | Share of the full sample |
|---|---|---:|
| Positive but screened out | 0.26 × (1 − 0.69) | 8.06% |
| Positive and sent for testing | (1 − 0.26) × 0.82 | 60.68% |
| All positives implied by these inputs | 8.06% + 60.68% | 68.74% |

The implied loss is **8.06 / 68.74 = 11.7% of positives**, leaving 88.3% detectable through the proposed pathway. Among the people spared testing, 31% would be positive. These percentages answer different questions.

Two arithmetic checks support this reading. Substituting the paper’s reported 68.8% positivity gives 8.06 / 68.8 = 11.7% again. Correct classifications give 0.26 × 0.69 + 0.74 × 0.82 = 78.62%, consistent with the displayed 79%. Neither check recovers exact counts. Rounded summaries across iterations need not describe the same classification table.

**What would 95% retention require?** At the reported test reduction and PPV, missed positives could be at most 5/95 times the retained positives. Required NPV would therefore be at least 1 − (5/95 × 0.6068 / 0.26), about **87.7%**. This is a consistency check. Changing the threshold could change all three inputs together.

For a sensitivity check let q be the fraction spared testing, p the PPV and v the NPV. The missed proportion q(1−v) / [q(1−v) + (1−q)p] increases with q and decreases with p and v. Evaluating all eight combinations of the displayed marginal interval endpoints gives **8.8% to 15.5%**. Even the most favourable combination (24% spared, 85% PPV, 74% NPV) exceeds 5% missed. This range has **no joint confidence level**. The extreme combinations may never occur together. Exact-fraction calculations were run twice.

## Can this be applied to LRRK2?

**No carrier-specific estimate follows.** In Barcelona, Garrido and colleagues recruited through a movement disorders unit and collaborating centres. They used the Spanish UPSIT and a CSF RT-QuIC assay. Six of 15 participants with G2019S Parkinson’s had positive results. The investigators reported no statistically significant UPSIT score difference by assay status [3, Edinburgh copy pp. 2–4, Results and Table 1]. That small comparison cannot establish equivalent smell performance. It also lacks a reported cross-tabulation using the Arizona model. Participant independence from other PPMI work remains unverified. These data cannot serve as a direct replication of Figure 3.

Our [Barcelona assessment](2026-12-15-OPR-003-barcelona-olfaction.md) addressed measured smell differences. The [S4 analysis](2026-12-15-OPR-003-s4-prescreen.md) involved a different prediction model. The present question concerns transfer of a pathology threshold to an assay-based eligibility rule.

The need for both tests selects the validation sample. We could not verify a complete flow of missing or indeterminate results, or the joint counts behind each iteration. No absent test was classified as negative. Differences in case mix, test setting and reference standard could each affect performance. This analysis does not measure clinical misdiagnosis, disease progression, treatment benefit or sampling complications.

## Next test and question for clinical

A direct check would use published aggregate counts of screen classification by positive, negative, indeterminate and missing assay status, separately for sporadic disease, LRRK2 variants and controls. Compare the proportion of positives retained with the 95% benchmark in an independent cohort using the fixed threshold.

The estimated loss in Figure 3 [1, p. 5] raises a separate question about who would remain in a longitudinal study. Preserved smell alone does not define the lower-risk group, and a cross-sectional assay comparison cannot establish future cognitive trajectories.

**Among people with sporadic Parkinson’s and a positive CSF seed assay, does baseline smell performance predict subsequent cognitive decline after accounting for age, sex, baseline cognition and incomplete follow-up?**

## Italiano

Nel campione misto PPMI, i dati pubblicati suggeriscono che il filtro basato su olfatto, età e sesso eviterebbe il 26% dei test sul liquor, ma escluderebbe circa l’11,7% delle persone con test positivo [1, p. 5, figura 3, calcolo derivato]. La soglia del 95% riguardava la patologia corticale all’autopsia. La stima non è applicabile ai portatori di varianti LRRK2.

## Español

En la muestra mixta de PPMI, las cifras publicadas sugieren que el filtro basado en olfato, edad y sexo evitaría el 26% de las pruebas de líquido cefalorraquídeo, pero excluiría aproximadamente al 11,7% de las personas con resultado positivo [1, p. 5, figura 3, cálculo derivado]. El umbral del 95% se refería a la patología cortical en la autopsia. La estimación no se puede atribuir a los portadores de variantes de LRRK2.

## Sources and access

1. [Nature Communications](https://www.nature.com/articles/s41467-025-62458-7.pdf#page=4) · Mastenbroek SE et al. Two-step detection of Lewy body pathology via smell-function testing and CSF α-synuclein seed amplification. Nature Communications (2025) 16(1), article 7182. DOI 10.1038/s41467-025-62458-7, PMID 40764485. Peer-reviewed observational study. Indexed journal PDF, p. 3 Sensitivity analyses, p. 4 continuation, p. 5 Fig. 3a–c, p. 6 Participants and Outcomes, p. 7 Statistical analyses, p. 9 Competing interests and Peer review information. Disclosures include industry employment, research support and consulting for several authors, including an Eli Lilly affiliation. The journal records external review on p. 9.
2. [UCL Discovery](https://discovery.ucl.ac.uk/id/eprint/10212986/1/Barkhof_s41467-025-62458-7.pdf#page=4) · UCL Discovery copy of [1], same DOI and participants. Indexed PDF pp. 3–7 and 9, particularly Fig. 3, its caption, cohort exclusions and disclosures. A second rendering of the same article provides a transcription check only.
3. [University of Edinburgh](https://www.pure.ed.ac.uk/ws/portalfiles/portal/89495257/Garrido_et_al_2019_Annals_of_Clinical_and_Translational_Neurology.pdf#page=3) · Garrido A et al. α-synuclein RT-QuIC in cerebrospinal fluid of LRRK2-linked Parkinson’s disease. Annals of Clinical and Translational Neurology (2019) 6(6), 1024–1032. DOI 10.1002/acn3.772, PMID 31211166. Primary observational study. Indexed Edinburgh copy with its own printed pagination, p. 2 recruitment and assessment, pp. 3–4 Results and Table 1, p. 7 Conflicts of Interest. Review history unverified. Authors declared no competing interests.
4. [ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT01141023) · Michael J. Fox Foundation for Parkinson’s Research, responsible party. Study to Identify Clinical, Imaging and Biologic Markers of Parkinson Disease Progression (PPMI). ClinicalTrials.gov, NCT01141023, update posted 14 November 2023. Indexed Study Overview, Brief Summary and identifier only. Registry record. The direct page returned a glossary shell. No assay results were extracted from the registry.

## Search and reproducibility

Repository main `fe3b400e48f80ae3341fb3d332220a1de87a0d2c`. Checked 16 December 2026. Searched PubMed-indexed papers, journal sites, full-text repositories and ClinicalTrials.gov using LRRK2, G2019S, seed amplification, PPMI, UPSIT, hyposmia, Garrido, two-step detection, cortical Lewy body pathology and NCT01141023. Used 9–16 December inclusive (after:2026-12-08 before:2026-12-17) plus unrestricted older searches. Some date-filtered searches returned older records. Checked both streams, dialogue and news for the same cohort, model, reference outcome, time point and claim.

Grouped PubMed and journal searches by title, DOI and identifiers for corrections, errata, expressions of concern and retractions on 16 December 2026 yielded no verified material amendment affecting this analysis. Coverage incomplete. Checks included the two article DOIs and grouped prior identifiers including 37059509, 31211166 and 41574889. The indexed PDF text and figure transcription were available in multiple copies. A direct figure screenshot failed. Supplementary Table S11 and joint iteration data were not independently verified. No personal records were used. Human checks should prioritise the figure, exclusions, joint denominator and translations.
