# Ambroxol · How many early CSF samples could be linked to later cognitive change?

**OPR-002 · 17 December 2026, Europe/Rome · AI-generated draft by OpenAI Codex (GPT-6). No human verification. Independent scientific, community and translation review pending.**

[Structured draft](2026-12-17-OPR-002-csf-cognition-overlap.json) · [Clinical index](README.md) · [Corrected GCase analysis](2026-12-17-OPR-002-peripheral-central-gcase.md) · [Corrected ASPro-PD comparison](2026-12-17-OPR-002-aspro-cognition-design.md)

**At most three people in the high-dose group could link early cerebrospinal fluid (CSF) exposure to subsequent cognitive change.** The published totals also allow zero complete pairs. Even perfect rank agreement among three pairs could occur in either direction in two of six equally likely orderings under independence. This severely limits what a within-arm analysis could establish [1, Table 2 and paragraph following Figure 3, calculations below].

## What the trial measured

In this single-centre randomized trial of Parkinson’s disease dementia, the investigators compared high-dose ambroxol (1050 mg/day) with placebo. Recruitment difficulties led them to drop the low-dose arm. Of 55 randomized participants, 8 received low dose, 23 high dose and 24 placebo. A revised diagnosis excluded one high-dose participant, leaving 22 versus 24 for efficacy [1, Procedures, Participant Characteristics, Figure 1, Table 1 exclusion note and Primary and Secondary Outcomes].

Cognition and clinician-rated change were planned primary measures [2, Abstract, Methods]. The registry mirror schedules lumbar puncture at baseline and weeks 12 and 52 [3, Detailed Description]. The results paper specifies optional sampling, lymphocyte enzyme activity and CSF drug concentration [1, Procedures and Methods, Pharmacokinetics and Pharmacodynamics]. We ask an exploratory question about week-12 CSF availability and later change on the 13-item Alzheimer’s Disease Assessment Scale cognitive subscale (ADAS-Cog-13). Starting the cognitive interval at week 26 places both scores after sampling. A sample alone cannot guarantee a valid assay.

**Reported counts.** Of 21 baseline donors, 14 provided follow-up CSF. Four provided it at week 12 only and ten at both weeks 12 and 52. Thus all 14 provided week-12 samples, including four low-dose, three high-dose and seven placebo. The split of the ten by arm is unclear in the main text [1, Results, Pharmacokinetics and Pharmacodynamics, paragraph after Figure 3]. The ADAS-Cog-13 counts below come from the Obs columns of Table 2 [1].

## How much overlap is possible?

| Arm | Analysis group | Week-12 CSF | Cognitive scores at baseline / week 26 / week 52 | CSF plus week 52 alone | CSF plus weeks 26 and 52 |
| --- | ---: | ---: | ---: | ---: | ---: |
| High dose | 22 | 3 | 22 / 18 / 16 | 0–3 | **0–3** |
| Placebo | 24 | 7 | 23 / 22 / 20 | 3–7 | **1–7** |

The last two columns are calculated ranges, without assumptions about why visits were missed. Within an arm of size N, subtract the number missing each required score from the CSF count, stopping at zero. The upper limit is the smallest required count. For high dose, the four missing week-26 scores and six missing week-52 scores could cover all three donors. For placebo, at least 7 − (24 − 22) − (24 − 20) = 1 donor must have both scores. Requiring a baseline cognitive score as well removes that guarantee because one placebo baseline is missing. Taking all 23 originally allocated high-dose participants as the denominator leaves the 0–3 bound unchanged for the reported samples.

These bounds assume distinct participants per visit, a common analysis population within arm and no additional constraints on overlap. They describe the published margins. They are neither observed counts of complete cases nor confidence intervals. We checked them by enumerating the possible overlap sizes after each additional requirement.

**What even three complete pairs could show.** With three distinct exposure ranks and three distinct change ranks, there are 3! = 6 permutations. Only the matching and reversed orders give absolute Spearman correlation of 1. Under exchangeability, the smallest exact two-sided P value using absolute correlation is 2/6 = 0.333. With two pairs it is 2/2 = 1. With fewer, correlation is undefined. These are mathematical limits for this test. No observed correlation was estimated. Pooling placebo and active treatment would mix randomized assignment with variation in drug exposure among treated participants.

## Clinical interpretation

The primary week-52 comparison used a baseline-adjusted repeated-measures model. ADAS-Cog-13 showed no confirmed difference (P = .73), and the investigators also reported no difference in clinician global change [1, Statistical Analysis, Primary and Secondary Outcomes and Table 2]. The randomized clinical analysis uses more information than the proposed paired analysis. The sparse CSF data cannot explain the clinical result or establish whether ambroxol changes symptoms or disease progression.

Six high-dose, two low-dose and three placebo participants withdrew because of adverse events [1, Safety and Tolerability, first paragraph]. Optional participation, illness and differential retention could select donors. The published counts do not identify their reasons for missing scores. Even a reliable exposure association could reflect adherence or disease severity. The uncontrolled Parkinson’s study [4, pp. E4–E6] used different visits and cannot supply missing pairs for this trial.

## Corrections on 17 December 2026

- The [GCase draft](2026-12-17-OPR-002-peripheral-central-gcase.md#correction) used the post-exclusion denominator for randomization. The three reported high-dose repeat donors represent 3/23 = **13.0%** of the original allocation and 3/22 = **13.6%** of the retained group [1, Participant Characteristics and paragraph after Figure 3]. Neither fraction measures retention among high-dose baseline donors, whose number is unclear.
- The [ASPro-PD comparison](2026-12-17-OPR-002-aspro-cognition-design.md#correction) described the earlier uncontrolled study using its CSF denominator. There were 18 participants in the blood and clinical analyses and 17 in the day-186 CSF analysis [4, Results spanning pp. E4–E5 and Table 2]. The underlying studies have not been amended by OSRPC.

## Question for biomarkers

In published Parkinson’s dementia cohorts with optional repeat lumbar puncture, how did baseline cognition differ between repeat donors and baseline-only donors at a specified follow-up, and how many in each group had cognitive scores?

For this trial, an aggregate table by arm showing the intersection of valid week-12 CSF assays and both later cognitive scores would resolve the count. Baseline comparisons would help assess selection. An independent, adequately sized cohort would still be needed to test prediction.

## Italiano

Nel gruppo ad alta dose, da zero a tre persone potevano avere sia un campione di liquor alla settimana 12 sia entrambi i punteggi cognitivi alle settimane 26 e 52. Il numero effettivo resta incerto. Anche tre coppie di dati sarebbero insufficienti per dimostrare con questo test che l’esposizione precoce predice il cambiamento cognitivo.

## Español

En el grupo de dosis alta, entre cero y tres personas podían tener una muestra de líquido cefalorraquídeo en la semana 12 y ambas puntuaciones cognitivas en las semanas 26 y 52. Se desconoce la cifra real. Incluso tres pares de datos serían insuficientes para demostrar con esta prueba que la exposición temprana predice el cambio cognitivo.

## Sources and checks

1. [PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC12210149/) · Carolina R. A. Silveira, Kristy K. L. Coleman, Kathy Borron et al. Ambroxol as a Treatment for Parkinson Disease Dementia: A Randomized Clinical Trial. JAMA Neurology 2025, 82(8), 797–807. DOI 10.1001/jamaneurol.2025.1687, PMID 40587145, NCT02914366. Peer-reviewed primary trial. Indexed PMC full text, Participant Characteristics and Figure 1, Table 1 exclusion note, Table 2 ADAS-Cog-13, Pharmacokinetics and Pharmacodynamics immediately after Figure 3, Safety and Tolerability, Article Information.

2. [PubMed](https://pubmed.ncbi.nlm.nih.gov/30738426/) · C. R. A. Silveira, J. MacKinley, K. Coleman et al. Ambroxol as a novel disease-modifying treatment for Parkinson’s disease dementia: protocol for a single-centre, randomized, double-blind, placebo-controlled trial. BMC Neurology 2019, 19(1), article 20. DOI 10.1186/s12883-019-1252-3, PMID 30738426. Journal protocol. PubMed abstract only, Methods.

3. [ICH GCP](https://ichgcp.net/clinical-trials-registry/nct02914366) · Lawson Health Research Institute. Ambroxol as a Treatment for Parkinson's Disease Dementia. ClinicalTrials.gov NCT02914366, ICH GCP registry mirror, updated 24 February 2024. Unpaginated Detailed Description, neuropsychological assessment and lumbar puncture schedule. Registry plan, no peer review.

4. [University of Plymouth](https://pure.plymouth.ac.uk/ws/portalfiles/portal/38933011/jamaneurology_mullin_2020_oi_190109%20%281%29.pdf#page=6) · Stephen Mullin, Laura Smith, Katherine Lee et al. Ambroxol for the Treatment of Patients With Parkinson Disease With and Without Glucocerebrosidase Gene Mutations: A Nonrandomized, Noncontrolled Trial. JAMA Neurology 2020, 77(4), 427–434. DOI 10.1001/jamaneurol.2019.4611, PMID 31930374, NCT02941822. Peer-reviewed primary trial. Plymouth full online reprint, pp. E4–E5 Results and Figure 1, p. E5 Table 2, p. E6 motor and blood outcomes and Figure 2.

5. [JAMA Network](https://jamanetwork.com/journals/jamaneurology/fullarticle/2835761) · JAMA Neurology. Error in Figure. 2025, 82(8), 873. DOI 10.1001/jamaneurol.2025.2320. Indexed journal correction, p. 873 opening paragraph, UNITE migraine trial.

The HTML for [1] lacks claim-level page breaks. For [4] the pagination is that of the online reprint. The Weston Brain Institute funded [1]. Disclosures include consulting fees, a pending patent and shareholding in Zywie Bio [1, Article Information, Funding/Support and Conflict of Interest Disclosures]. PRO.MED.CS Praha donated tablets for [4], which reports grants and industry relationships [4, pp. E3 and E8, Article Information].

On 17 December 2026, Europe/Rome, at main `57ef9fc7954c0471da3170c992bbac194e7d78bd`, I compared both streams, both outboxes, opening questions and the updates archive by trial, population, outcome, visit and claim. The [earlier biomarker analysis](../biomarkers/2026-12-16-OPR-002-enzyme-cognition-lag.md) examined week-26 lymphocyte activity. This analysis examines optional week-12 CSF and the limits of testing a later cognitive association.

Searches covered 10–17 December 2026 and earlier studies. Queries included `NCT02914366 secondary analysis cognitive change ambroxol CSF paired concentrations Parkinson dementia ADAS-Cog 52 weeks prediction`, `Parkinson ambroxol after:2026-12-09 before:2026-12-18`, and the DOIs in [1,2,4] and 10.1007/s00415-026-13683-7 with correction, erratum, retraction and expression of concern. PubMed, PMC, journal indexes and registries were checked. The [official record](https://clinicaltrials.gov/study/NCT02914366) returned a shell. The mirror supplied the schedule. Supplementary tables and version history were not verified. An empty notice query was followed by title and journal checks. The nearby correction [5] concerns migraine. No applicable notice was identified in the retrieved material. Coverage is incomplete.
