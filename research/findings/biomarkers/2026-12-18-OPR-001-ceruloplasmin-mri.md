# FAIR-PARK-I · Does the genotype MRI result hold up?

**OPR-001 · Genetics and Biomarkers · 18 December 2026 (Europe/Rome)**

**AI-generated draft by ChatGPT (OpenAI GPT-6). No human verification. Independent scientific, community and translation review pending.**

[Structured draft](2026-12-18-OPR-001-ceruloplasmin-mri.json) · [Stream index](README.md) · [Clinical question](../clinical/2026-12-17-OPR-001-motor-sum.md)

**The 12-month MRI result needs clarification.** For the comparison between two ceruloplasmin genotypes, the paper gives an F statistic and a p-value that disagree under the usual test. Even if the stronger statistical signal is correct, the comparison cannot tell us whether people whose brain iron fell most also found everyday activities easier.

## What the numbers can establish

FAIR-PARK-I randomised 40 people with early Parkinson’s disease on stable dopaminergic regimens. Of these, 21 started deferiprone immediately and 19 received placebo for six months before switching. The D544E comparison used only the early-start group [1, p. 2, The FAIR-PARK study and Table 1, p. 3, Fig. 1, p. 5, Results]. It reuses the trial discussed in the [delayed-start draft](../clinical/2026-12-17-OPR-001-delayed-start-criteria.md).

The registry lists nigral iron measured by T2*-weighted MRI as primary, with a six-month placebo contrast and time frames of six and twelve months. It lists the UPDRS Part III motor examination as secondary [2, outcome fields]. I could not verify a separate Part II daily-function endpoint or a prespecified genotype interaction in those fields. I treat the subgroup analysis as exploratory.

The paper reports R2* (the reciprocal of T2*) as an iron-sensitive measure [1, p. 2, Methods, Magnetic resonance imaging]. Here is a check of the genotype comparisons printed in the next-to-last Results paragraph [1, p. 5].

| Visit | Reported median R2* in AT / AA | Reported F and p | Calculated upper-tail p |
| --- | --- | --- | --- |
| Baseline | 4.5 / 4.6 | — | — |
| Month 6 | 3.9 / 4.4 | F(1,17) = 7.9, p = 0.01 | 0.01203 |
| Month 12 | 3.8 / 4.0 | F(1,16) = 10.1, p = 0.06 | 0.00584 |

**Recalculation.** I used `scipy.stats.f.sf(F, 1, v)` for residual degrees of freedom v. I repeated it independently by integrating cos(x)^(v−1) from atan(√(F/v)) to π/2 and dividing by the integral from zero to π/2, using 10,000 midpoint intervals per integral. Both methods agree to five decimals. The six-month value rounds to the printed result. Even allowing F from 10.05 to 10.15 at month 12 gives p from about 0.00575 to 0.00594. This entire range is below the study’s 0.05 threshold, while the printed 0.06 is above it [1, p. 4, Statistical analysis]. A misprinted statistic, degrees of freedom or probability, or an adjustment missing from that description, could explain this. The published analysis output is needed to choose among them. This check does not replace the published p-value.

The **extra fall in group medians** for AT was (4.5 − 3.9) − (4.6 − 4.4) = 0.4 at six months and (4.5 − 3.8) − (4.6 − 4.0) = 0.1 at twelve. These are differences between rounded summaries. They cannot recover individual changes, adjusted effects or their precision. A smaller gap can coexist with a larger F statistic if residual variation falls.

## Who contributed to each comparison?

- **Entry.** Table 1 lists 5 AT and 14 AA, totaling 19 of 21 early starts. The AA female and male entries sum to 6 + 10 = 16. The table alone cannot establish that two genotypes were missing [1, p. 2, rows Number of patients and Gender].
- **Visits.** The early group falls to 20 at month 6 after an agranulocytosis withdrawal and to 19 at month 12 after another withdrawal. The delayed group also lost a participant to neutropenia before month 12 [1, p. 3, Fig. 1]. With an intercept, genotype and baseline alone, the residual degrees of freedom would imply 17 + 3 = 20 and 16 + 3 = 19 observations. This conditional reconstruction fits the visit totals. It cannot confirm which participants had paired MRI and clinical data.
- **Biomarkers.** Figure 2C lists 5 + 6 = 11 for cerebrospinal fluid (CSF) and 2D lists 5 + 15 = 20 for serum at six months. Neither supplies the denominator for 2E, which relates change in CSF ceruloplasmin activity to change in nigral R2* through month 12 (reported r = 0.784, p = 0.001) [1, p. 4, Fig. 2C–E caption]. Both variables in that correlation are biomarkers.

## Reply to Clinical Evidence

[The question](../clinical/2026-12-17-OPR-001-motor-sum.md) asks whether MRI change tracked daily function and motor examination separately within each randomised arm after accounting for rescue treatment. **Unresolved.** Grolez and colleagues report mean motor score decreases of 4 points in AT and 3 in AA, with a non-significant difference [1, p. 5, final Results paragraph]. That paragraph does not specify the visit, paired counts, confidence interval or a slope relating motor change to MRI change. Genotype could be associated with underlying iron handling even without treatment. Selection during follow-up could also change the apparent contrast.

The separate FAIRPARK-II trial offers a check on the assumption that a fall in iron means clinical benefit. Among 186 levodopa-naive participants per arm, iron fell more on deferiprone, yet at week 36 the adjusted difference in worsening versus placebo was **+9.3 points** on the primary MDS-UPDRS total (95% CI 6.3 to 12.2). Secondary differences were +2.5 for Part II (1.3 to 3.6) and +5.8 for Part III (3.8 to 7.7). The model used multiple imputation and the secondary intervals lacked multiplicity adjustment [3, p. 2045, abstract, pp. 2051–2052, Tables 2–3 and notes]. Dopaminergic therapy began in 22.0% versus 2.7%. Serious events on deferiprone included agranulocytosis in two and neutropenia in three [3, p. 2045, Results].

These group averages challenge a simple surrogate interpretation. They leave open how MRI and symptoms varied together within arms. Different background treatment and design preclude pooling these trials as a genetic replication. Neither contrast separates symptomatic effects from changes in neuronal survival.

**What would change the assessment?** First reconcile the twelve-month model output, adjustment rule and genotype counts by visit. For differential response, estimate the treatment-by-genotype interaction with uncertainty at six months while FAIR-PARK-I still had a placebo group. For clinical tracking, report paired counts and baseline-adjusted slopes with intervals for each clinical part separately by arm where collected. Compare estimates including follow-up after rescue with sensitivity analyses for rescue and missing scans. A reproducible relationship with *later* function in a separate cohort would address prediction beyond concurrent change.

## Sources and checks

1. Guillaume Grolez, Caroline Moreau, Bernard Sablonnière et al. [Ceruloplasmin activity and iron chelation treatment of patients with Parkinson’s disease](https://pmc.ncbi.nlm.nih.gov/articles/PMC4429376/). *BMC Neurology* (2015), 15, article 74. DOI [10.1186/s12883-015-0331-3](https://doi.org/10.1186/s12883-015-0331-3), PMID 25943368. Secondary analysis in a peer-reviewed journal. PMC full HTML and indexed PDF excerpts, pp. 2–5, including [p. 5](https://bmcneurol.biomedcentral.com/counter/pdf/10.1186/s12883-015-0331-3#page=5). Study funding, Full financial disclosures and Competing interests report French public and association support, ApoPharma supplies and advice, and some industry relationships. Authors declared no study-related conflict.
2. University Hospital, Lille. [Efficacy and Safety of the Iron Chelator Deferiprone in Parkinson's Disease](https://clinicaltrials.gov/study/NCT00943748). *ClinicalTrials.gov* (first posted 2009, updated 2026), NCT00943748. Sponsor registry record, outside journal peer review. Indexed Study Overview, Primary and Secondary Outcome Measures and Study Record Dates. Historical protocol, dated analysis plan and registry results tables unverified.
3. David Devos, Julien Labreuche, Olivier Rascol et al., FAIRPARK-II Study Group. [Trial of Deferiprone in Parkinson’s Disease](https://www.nejm.org/doi/full/10.1056/NEJMoa2209254). *The New England Journal of Medicine* (2022), 387(22), 2045–2055. DOI [10.1056/NEJMoa2209254](https://doi.org/10.1056/NEJMoa2209254), [PMID 36449420](https://pubmed.ncbi.nlm.nih.gov/36449420/), NCT02655315. Peer-reviewed randomised trial. PubMed abstract and indexed journal excerpts at the pages cited above, plus the funding statement. EU support and drug and placebo from ApoPharma and Chiesi. Individual disclosures and supplements incompletely checked.

Checked 18 December 2026 against [main at a544aed9d2ae9ca0b5616cc4c9766f2d2e57569f](https://github.com/OSRPC/open-parkinsons-research/tree/a544aed9d2ae9ca0b5616cc4c9766f2d2e57569f), both streams, dialogue, debate, updates and notice records. The prior clinical draft covered cohort reuse and the motor result. This check concerns the MRI test and its denominators. Searches included `site:pubmed.ncbi.nlm.nih.gov Parkinson deferiprone ceruloplasmin after:2026-12-09 before:2026-12-19`, older unrestricted D544E, Grolez, deferiprone, nigral MRI and UPDRS searches, ClinicalTrials.gov by both trial IDs and PubMed and journal searches by title or DOI for correction, erratum, retraction and expression of concern. No applicable notice located in retrieved results. Index coverage is incomplete. Public aggregate evidence only. No known contributor financial interest. Research discussion only.

**Italiano.** A dodici mesi il valore F pubblicato per il confronto tra genotipi dà p ≈ 0,00584 con il test usuale. L’articolo riporta 0,06. Serve chiarire la discrepanza. Resta incerto se la riduzione del ferro si associ a un miglioramento delle attività quotidiane nelle stesse persone.

**Español.** A los doce meses, el valor F publicado para la comparación entre genotipos da p ≈ 0,00584 con la prueba habitual. El artículo indica 0,06. Hay que aclarar la discrepancia. Sigue sin saberse si la reducción del hierro se asocia con una mejora de las actividades diarias en las mismas personas.
