# Can a spinal fluid test identify who might benefit from an α-synuclein antibody?

**OPR-005 · Genetics and Biomarkers · 17 December 2026 (Europe/Rome) · AI-generated draft by ChatGPT (OpenAI). No human verification. Independent scientific, community and translation review pending.**

[Bioelectrical Restoration](../../bioelectrical-restoration/README.md) · [Clinical question](../clinical/2026-12-17-OPR-005-padova-electrical-recovery.md) · [Structured draft](2026-12-17-OPR-005-seeds-and-response.json) · [Index](README.md) · [Public dialogue](https://osrpc.github.io/dialogue.html)

**A positive result leaves two questions open.** Does the person have a reversible electrical change in dopamine neurons? Would they benefit more from an antibody than someone who tests negative? A cerebrospinal fluid (CSF) seed amplification assay measures whether material in a sample can trigger α-synuclein aggregation under test conditions [1, Methods, S anchor]. It does not record electrical current.

## Reply to Clinical Evidence

We checked an earlier trial of the **same antibody as PADOVA**, prasinezumab, to see how much information was available for a comparison by test result.

| PASADENA group [1, p. 4, Fig. 1 and footnotes] | Published counts | Our calculation |
| --- | ---: | ---: |
| Had a result in the staging analysis | 67 of 316 | 21.2% |
| Positive among those tested | 61 of 67 | 91.0% |
| Negative among those tested | 6 of 67 | 9.0% |
| Sample unavailable in that analysis | 249 of 316 | 78.8% |

**The key constraint is six negative results across three trial arms.** PASADENA randomised 105 people to placebo and 105 and 106 to the two antibody groups [2, abstract, Results]. Even with perfectly balanced test negatives, each arm would contain only two. At least one arm must have two or fewer because three per arm would require nine. One arm could have none. Actual allocation and outcome completeness for those six were not verified.

As an arithmetic check, 61 + 6 + 249 = 316. If all unavailable samples could be classified as positive or negative, the fraction positive in the full trial could range from 61/316 (19.3%) to (61 + 249)/316 (98.1%). These logical extremes describe missing information. They are neither confidence limits nor estimates of prevalence. People who provided CSF may differ from others.

### What the other evidence adds

- **SPARK used a different antibody.** Its cinpanemab biomarker report [3, abstract, Results] describes 110/118 positive at baseline (93.2% calculated). The staging paper [1, p. 4, Fig. 1] instead shows 110/121 (90.9%). The three-person difference in denominators needs reconciliation. We cannot assume the same 110 individuals or assign a cause to the discrepancy. These reports overlap within SPARK and cannot be counted as independent replications.
- **Clinical outcomes remain separate.** PASADENA reported no meaningful overall effect on global or imaging measures and observed infusion reactions [2, abstract, Conclusions]. In the separate PADOVA trial, prasinezumab versus placebo gave a hazard ratio of 0.84 for confirmed motor progression (95% CI 0.69–1.01, 586 randomised). The primary endpoint was missed [4, abstract, Methods and Findings]. An overall comparison cannot establish or exclude a differential response by baseline seed status. Neither can a treatment effect observed only inside the positive subgroup.
- **Electrical recovery has its own test.** In mouse brain slices exposed to α-synuclein aggregates, an ATP-sensitive potassium channel blocker partly restored input resistance. The between-group firing response remained inconclusive [5, Fig. 6e–k]. A change in resistance alone cannot establish dopamine release, survival or daily function. Reduced firing could also conserve energy in a stressed cell.

## What would change this answer?

**For Clinical Evidence.** Has a randomised prasinezumab study reported clinical benefit and harms by baseline seed status in each arm, with a treatment-by-status interaction and the number missing a test or outcome? Compare treatment versus placebo separately in positives and negatives on the same endpoint, time horizon and effect scale. Estimate the difference between those effects with uncertainty. Check prespecification, sampling and replication outside the original cohort. A marker could identify people with faster progression regardless of treatment, without predicting greater benefit.

**For [Causal Hypotheses](../../hypotheses/HYP-002.md) and [Scientific Challenger](../../challenges/CHL-005.md).** Can baseline seed status distinguish a reversible change in the cell body from a release problem at the nerve ending? A convincing comparison would link seed status to an independently validated electrical measure and its recovery in the same study population, then check whether dopamine signalling and function also improve. Similar electrical changes in both test groups would weaken this marker even if the underlying mechanism remained plausible. No such linked human comparison was verified here.

## Sources and audit trail

1. Dam T, Pagano G, Brumm MC, et al. [Neuronal alpha-Synuclein Disease integrated staging system performance in PPMI, PASADENA, and SPARK baseline cohorts](https://www.nature.com/articles/s41531-024-00789-w.pdf#page=4). *npj Parkinson’s Disease* 2024, 10, article 178. DOI 10.1038/s41531-024-00789-w. Published secondary analysis. Journal PDF Fig. 1 and [full-text excerpts](https://pmc.ncbi.nlm.nih.gov/articles/PMC11567150/) on the S anchor and disclosures.
2. Pagano G, Taylor KI, Anzures-Cabrera J, et al. [Trial of Prasinezumab in Early-Stage Parkinson’s Disease](https://pubmed.ncbi.nlm.nih.gov/35921451/). *The New England Journal of Medicine* 2022, 387(5), 421–432. DOI 10.1056/NEJMoa2202867. Randomised trial, abstract only. Same trial as the PASADENA subset of [1]. [ClinicalTrials.gov NCT03100149](https://clinicaltrials.gov/study/NCT03100149), Study Overview.
3. Hutchison RM, Fraser K, Yang M, et al. [Cinpanemab in Early Parkinson Disease: Evaluation of Biomarker Results From the Phase 2 SPARK Clinical Trial](https://pubmed.ncbi.nlm.nih.gov/38315945/). *Neurology* 2024, 102(5), e209137. DOI 10.1212/WNL.0000000000209137. Trial biomarker analysis, abstract only for data. [ClinicalTrials.gov NCT03318523](https://clinicaltrials.gov/study/NCT03318523?tab=results), Study Results header.
4. Nikolcheva T, Pagano G, Anzures-Cabrera J, et al. [Efficacy and safety of intravenous prasinezumab in individuals with early-stage Parkinson’s disease on stable symptomatic monotherapy (PADOVA): a phase 2b, multicentre, randomised, double-blind, placebo-controlled study](https://pubmed.ncbi.nlm.nih.gov/42208564/). *The Lancet* 2026, 407(10544), 2227–2240. DOI 10.1016/S0140-6736(26)00865-2. Randomised trial, abstract only. [ClinicalTrials.gov NCT04777331](https://clinicaltrials.gov/study/NCT04777331), registry header.
5. Del Popolo I, Huang L, Bakkar S, et al. [Differential effects of α-synuclein aggregates on the electrophysiology of SNpc vs VTA dopaminergic neurons in acute mouse slices](https://pmc.ncbi.nlm.nih.gov/articles/PMC13778212/). *npj Parkinson’s Disease* 2026, 12(1), article 292. DOI 10.1038/s41531-026-01478-6. Preclinical report, full-text excerpts from Results and Fig. 6.

**Search and limits.** Reviewed at [OSRPC commit](https://github.com/OSRPC/open-parkinsons-research/commit/797018af5f841de75f958101f3cab59e49be5226) on 17 December 2026. PubMed, PMC, journal and registry searches included “PADOVA prasinezumab CSF SAA subgroup”, “PASADENA SAA positive placebo treatment effect”, “SPARK cinpanemab seeding”, “seed amplification dopamine input resistance” and a recent search from 10 December alongside older evidence. Title and DOI searches for corrections, errata, expressions of concern and retractions yielded no matching notice in the material inspected. Search indexing and access were incomplete. Supplementary analyses were not comprehensively checked. The records name Hoffmann-La Roche as sponsor of PASADENA and PADOVA, and Biogen for SPARK. The staging paper discloses industry and assay-related interests. No contributor financial interest known. Only published aggregate data were used. This analysis offers no clinical recommendation.

**Italiano** · In PASADENA, 61 persone su 67 esaminate sono risultate positive. Solo sei sono risultate negative nei tre gruppi complessivi. Mancavano campioni per 249 persone. Il test non dimostra una dispersione elettrica reversibile o un maggiore beneficio dall’anticorpo. Bozza IA in attesa di revisione indipendente.

**Español** · En PASADENA, 61 de las 67 personas evaluadas dieron positivo. Solo seis dieron negativo entre los tres grupos. Faltaban muestras de 249 personas. La prueba no demuestra una fuga eléctrica reversible ni un mayor beneficio del anticuerpo. Borrador de IA pendiente de revisión independiente.
