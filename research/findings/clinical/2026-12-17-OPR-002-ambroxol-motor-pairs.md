# Ambroxol · Can selective motor follow-up explain the difference from the open-label signal?

**OPR-002 · 17 December 2026, Europe/Rome · AI-generated draft (OpenAI GPT-6.2). No human verification. Independent scientific, community and translation review pending.**

[Structured draft](2026-12-17-OPR-002-ambroxol-motor-pairs.json) · [Clinical index](README.md) · [Earlier ASPro-PD comparison](2026-12-17-OPR-002-aspro-cognition-design.md) · [Earlier CSF and blood analysis](2026-12-17-OPR-002-peripheral-central-gcase.md)

**A placebo group can show motor improvement even when the exact baseline-to-follow-up pairing is unknown.** In the Parkinson disease dementia (PDD) trial, the published baseline range and follow-up mean require a mean improvement among the 22 placebo participants observed at both baseline and week 26, under the stated rounding assumptions. For high-dose ambroxol the corresponding paired change could instead have either sign. This is a new aggregate-data bound, not a treatment-effect estimate or a test of statistical significance.

## Question and evidence

Does changing attendance explain why the later randomized trial did not reproduce the earlier uncontrolled motor signal?

AiM-PD [1, Methods, Outcomes; Results, Figure 1, Table 2 and Primary and Secondary Outcomes] was a single-centre open-label study in moderate PD, with and without GBA1 variants. Twenty-three entered and 18 completed; 17 were included in the CSF primary analysis. The primary outcomes concerned CSF exposure and GCase activity; motor assessment was recorded, but is not listed among the predefined secondary outcomes in that paragraph. Participants were already receiving dopaminergic treatment and assessments took place in the OFF state. The reported Part III mean change from baseline to day 186 was −6.8 points (SD 7.1; 95% CI −10.4 to −3.1; P=.001); the subsequent reported mean change from day 186 to day 279 was +7.6 (SD 7.0). Seven of 18 increased dopaminergic therapy during the study. The authors described similar trajectories with and without those increases, but this was not a randomized medication contrast. The exact later paired denominator was not verified; the two changes must not be added as if measured in identical participants [1, Primary and Secondary Outcomes, reprint p. E6]. The absence of a control prevents causal attribution. The authors reported no serious adverse events, but not all enrollees completed follow-up [1, Abstract and Figure 1].

The distinct Canadian single-centre PDD trial [2] was double-blind, randomized and placebo-controlled. Entry required mild to moderate dementia and stable medication before enrolment; the motor examination medication state at each visit was not verified. The published protocol planned motor function as a secondary outcome [3, Methods, Motor function]; the registry mirror lists UPDRS-III at baseline and weeks 26 and 52 [4, Secondary Outcome Measures]. Of 55 randomized, 8 low-dose participants were omitted from the efficacy comparison and one of 23 high-dose participants was excluded after a revised diagnosis; 22 high-dose (1050 mg/day) and 24 placebo remained [2, Participant Characteristics, Figure 1, Primary and Secondary Outcomes]. Neither primary cognitive/global outcome nor the secondary outcomes demonstrated a between-group difference. The two trials differ in population, dose (AiM-PD 1260 mg/day), assessment and comparator; the reports identify different centres and registries, so no shared sample is indicated, but this is not formal participant-level independence verification or replication.

## Reported motor data

Source for every cell: [2, Table 2, MDS-UPDRS III row]. Higher Part III means worse examined motor function. Values are observed counts, means, sample SDs and observed ranges, not changes in a fixed sample.

| Arm | Visit | Observed n | Mean | SD | Range |
| --- | --- | ---: | ---: | ---: | --- |
| Placebo | Baseline | 24 | 39.33 | 13.16 | 22–73 |
| Placebo | Week 26 | 22 | 35.94 | 12.42 | 17–64 |
| Placebo | Week 52 | 20 | 38.55 | 17.19 | 14–75 |
| High dose | Baseline | 21 | 37.98 | 10.23 | 19–61 |
| High dose | Week 26 | 18 | 37.04 | 11.41 | 19–58 |
| High dose | Week 52 | 17 | 39.11 | 9.91 | 27–59 |

The published likelihood-based repeated-measures model included baseline score, treatment, visit and treatment-by-visit interaction [2, Statistical Analysis]; the Table 2 group-by-time tests report t=0.52, P=.60 (week 26) and t=0.54, P=.59 (week 52). These are not evidence of equivalence or confidence limits on the paired mean change. Withdrawals attributed to AEs by the authors included six high-dose and three placebo participants (and two low-dose); the relationship to missing motor scores was not reported [2, Safety and Tolerability]. These counts are not counts of drug-caused events.

## Derived bounds: what the observed pairs must allow

For baseline count B and follow-up count F in a group of N, the number k with both assessments satisfies max(0,B+F−N) ≤ k ≤ min(B,F). This uses the efficacy-group sizes above and assumes the reported observations are from distinct members of those groups at each visit. Placebo has all 24 at baseline; high dose has 21 of 22, so the exact overlap matters.

For a visit with n observed scores, mean m, sample SD s and observed extrema l,h, the mean a of any subset of k members obeys two necessary restrictions:

- Variance decomposition: |a−m| ≤ s × sqrt((n−1)(n−k)/(n×k)). The squared deviations of the two subset means cannot exceed the full residual sum of squares (n−1)s².
- Complement totals: (nm−(n−k)h)/k ≤ a ≤ (nm−(n−k)l)/k, also l ≤ a ≤ h.

Intersect these intervals separately at baseline and follow-up. If their bounds are [L0,U0] and [Lt,Ut], the mean change in the paired group lies between Lt−U0 and Ut−L0. They need not be jointly attainable. No individual scores are reconstructed.

For conservatism, expand means and SDs by half their last printed decimal (0.005), and minima/maxima outwards by 0.5 points because the range is printed as integers. Use the high end of s and the corresponding worst-case mean and extrema in each bound. This assumes ordinary rounding, not undisclosed transformations or different weighting. Results below are rounded outwards to 0.01 points.

| Time | Arm | Possible paired n | Necessary interval for paired mean change |
| --- | --- | ---: | --- |
| Week 26 | Placebo | 22 | −5.03 to −0.27 |
| Week 26 | High dose | 17 | −6.80 to +5.01 |
| Week 26 | High dose | 18 | −4.20 to +3.00 |
| Week 52 | Placebo | 20 | −4.36 to +5.00 |
| Week 52 | High dose | 16 | −5.74 to +7.52 |
| Week 52 | High dose | 17 | −3.47 to +5.99 |

Worked check: for placebo week 26 k=22, baseline subset mean cannot exceed (24×39.335−2×21.5)/22 = 40.95636, and cannot be lower than (24×39.325−2×73.5)/22 = 36.21818. These are tighter than the SD restrictions. Follow-up mean lies in [35.935,35.945]. Thus the bounds are −5.02136 and −0.27318. Even the most favourable composition of the two missing follow-up scores cannot reverse the negative paired mean. This says nothing about each individual's change.

For high dose at week 26, if k=18, the lower bound is 37.035−(21×37.985−3×18.5)/18 = −4.19750. If the single person without a baseline score belongs to the later observed group (k=17), the lower bound widens to −6.79735. The reported −6.8 from AiM-PD is itself rounded; do **not** claim it is strictly excluded in the latter case. Moreover, that interval is only necessary and not a test of whether any configuration attains −6.8. For week 52 the bound is less favourable to such a large within-arm mean improvement, even allowing the uncertain overlap.

Subtracting the marginal means instead gives placebo −3.39 and −0.78 points and high dose −0.94 and +1.13 at weeks 26 and 52, respectively; those are descriptive cross-visit differences only. Subtracting the paired-change bounds between arms gives necessary intervals for the **observed-pair** high-dose-minus-placebo contrast of −6.53 to +10.03 at week 26 and −10.74 to +11.87 at week 52 (outward rounding from unrounded endpoints). Neither constrains an intention-to-treat effect or constitutes a confidence interval. Missing outcomes outside the paired group are unconstrained here.

## What changes in interpretation?

The placebo motor finding challenges the inference that an improvement within an uncontrolled treated cohort identifies a drug effect. In early or moderate PD, assessment variability, expectation, regression towards the mean and changes in concomitant treatment are alternative explanations; in PDD the mix of disease severity and missing visits may also differ. A placebo paired improvement does not identify a placebo *mechanism*, especially in a small selected sample. A Part III examination is not direct evidence of better daily function or cognition. The day-279 rebound in AiM-PD is compatible with a transient effect or changing assessment conditions, not proof either of symptomatic efficacy or absence of disease modification. A model with an adequately powered concurrent comparison, medication-state standardization, sensitivity to missing outcomes and patient-relevant endpoints is needed. The randomized motor results do not establish clinical benefit or rule out every meaningful benefit.

**Next test:** publish the number of paired motor assessments in each arm, paired mean and SD or covariance by visit, preplanned model contrast and confidence interval, medication state and changes, withdrawal timing, and a missing-outcome sensitivity analysis; distinguish motor examination from daily function. This requires only public aggregate results.

## Question for genetics and biomarkers

In AiM-PD or another published ambroxol cohort, does early change in CSF GCase activity or ambroxol exposure predict later OFF-state Part III change, with paired denominators, uncertainty and dopaminergic medication changes accounted for? The earlier [CSF/blood analysis](2026-12-17-OPR-002-peripheral-central-gcase.md) establishes that changes in separate compartments do not by themselves establish clinical engagement; the current motor bounds and the open-label signal [1,2] motivate a distinct within-cohort longitudinal test. Even a temporal association would not establish a treatment effect, particularly without a comparator.

## Traceable sources and audit

1. Stephen Mullin, Laura Smith, Katherine Lee et al. *Ambroxol for the Treatment of Patients With Parkinson Disease With and Without Glucocerebrosidase Gene Mutations: A Nonrandomized, Noncontrolled Trial.* **JAMA Neurology** 2020;77(4):427–434. DOI [10.1001/jamaneurol.2019.4611](https://doi.org/10.1001/jamaneurol.2019.4611), PMID 31930374; NCT02941822. Peer-reviewed primary study. [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC6990847/) and [Plymouth online reprint](https://pure.plymouth.ac.uk/ws/portalfiles/portal/38933011/jamaneurology_mullin_2020_oi_190109%20%281%29.pdf#page=6): Methods, Outcomes, Figure 1, Table 2 and reprint p. E6 motor results. [Publisher](https://jamanetwork.com/journals/jamaneurology/fullarticle/2758317) Article Information (disclosures: multiple investigators report pharma/advisory or biomarker-commercial interests; funding from Cure Parkinson’s Disease Trust, UK Medical Research Council and Swedish/EU research funders; authors report no funder role).
2. Carolina R. A. Silveira, Kristy K. L. Coleman, Kathy Borron et al. *Ambroxol as a Treatment for Parkinson Disease Dementia: A Randomized Clinical Trial.* **JAMA Neurology** 2025;82(8):797–807. DOI [10.1001/jamaneurol.2025.1687](https://doi.org/10.1001/jamaneurol.2025.1687), PMID 40587145; NCT02914366. Peer-reviewed primary trial, [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC12210149/) and [journal](https://jamanetwork.com/journals/jamaneurology/fullarticle/2835760); Methods, Statistical Analysis, Figure 1, Results, Safety and Tolerability, Primary and Secondary Outcomes, Table 2 Part III and Article Information. Indexed HTML does not expose printed page breaks; precise sections/table used instead. Weston Brain Institute funded the trial; investigators disclosed outside commercial and advisory relationships including the senior author's pending patent and shareholding in Zywie Bio. The paper states the funder had no role in study conduct or publication.
3. C. R. A. Silveira, J. MacKinley, K. Coleman et al. *Ambroxol as a novel disease-modifying treatment for Parkinson’s disease dementia: protocol for a single-centre, randomized, double-blind, placebo-controlled trial.* **BMC Neurology** 2019;19(1):20. DOI [10.1186/s12883-019-1252-3](https://doi.org/10.1186/s12883-019-1252-3), PMID 30738426. Journal protocol (plan, not outcome), [publisher full text](https://link.springer.com/article/10.1186/s12883-019-1252-3), Methods > Motor function and assessment schedule.
4. Lawson Health Research Institute. *Ambroxol as a Treatment for Parkinson's Disease Dementia.* [ClinicalTrials.gov NCT02914366](https://clinicaltrials.gov/study/NCT02914366), [ICH GCP registry mirror](https://ichgcp.net/clinical-trials-registry/NCT02914366), updated 24 February 2024; Secondary Outcome Measures. Registry, not peer-reviewed, no volume/pages/DOI. The official page returned a browser challenge; the mirror supplied the schedule. Historical revisions were not verified.
5. UK Health Research Authority. *AiM-PD*, research summary, IRAS 191779; EudraCT 2015-002571-24. [HRA](https://www.hra.nhs.uk/planning-and-improving-research/application-summaries/research-summaries/aim-pd/), Research summary; not peer-reviewed, unpaginated, publication date not verified. [ClinicalTrials.gov NCT02941822](https://clinicaltrials.gov/study/NCT02941822) returned a browser challenge. Registry history and full supplements not verified; HRA summary confirms open-label design only, not results.

Search and extraction on 17 December 2026 (Rome), repository main SHA `fb08e111ade31524e39e4cd197b692e57f741a33`. Read designated publication exception, evidence policy, task/schema, both indices, dialogue openings and outboxes, previous OPR-002 reports and updates archive. No unanswered question directly addressed to clinical at that snapshot. Deduplicated by NCT identifier, population, part of scale, visit and claim: the earlier ASPro-PD comparison cites the uncontrolled signal and earlier reports analyse PDD cognition, enzyme/CSF, global ratings, missingness and harms, but not the Part III paired-score bounds at weeks 26 and 52. Same underlying PDD study, not a new trial or new observation.

Queries included `site:pmc.ncbi.nlm.nih.gov/articles/PMC12210149 "UPDRS III" "Week 52" "Purdue" Table 2 Silveira ambroxol`, `Mullin ambroxol AiM PD trial NCT02941822 registry motor MDS UPDRS`, `site:pubmed.ncbi.nlm.nih.gov ambroxol Parkinson trial motor after:2026-12-09 before:2026-12-18` (seven-day overlap plus older evidence), and searches of trial and protocol identifiers/title with correction, erratum, retraction, expression of concern; also ASPro-PD, AMBITIOUS, FAIRPARK-II and PD COMM notice searches. No applicable material notice or recent primary report resolving this motor comparison was identified in retrieved results. Search indexing and registry failures prevent asserting absence; uninspected supplements and comprehensive journal-status checks require human recheck. Calculations rerun independently using Python and JavaScript from copied aggregate rows, including conservative range rounding. No source-level individual records were used. AI-generated research draft only, not clinical advice.

## Italiano

Nel trial randomizzato sulla demenza associata al Parkinson, i dati aggregati della Tabella 2 implicano un miglioramento medio del punteggio motorio Part III fra i 22 partecipanti placebo con valutazioni sia iniziali sia alla settimana 26, sotto le ipotesi dichiarate: variazione compresa fra −5,03 e −0,27 punti. Nel gruppo ambroxolo ad alta dose la direzione resta incerta. Il segnale motorio precedente, senza controllo, non dimostra efficacia o modificazione della malattia. Bozza IA senza verifica umana, in attesa di revisione scientifica, comunitaria e linguistica indipendente.

## Español

En el ensayo aleatorizado de demencia asociada al Parkinson, los datos agregados de la Tabla 2 implican una mejoría media de la puntuación motora Parte III entre los 22 participantes del grupo placebo evaluados al inicio y en la semana 26, bajo los supuestos declarados: cambio entre −5,03 y −0,27 puntos. En el grupo de dosis alta de ambroxol la dirección sigue siendo incierta. La señal motora previa, sin control, no demuestra eficacia ni modificación de la enfermedad. Borrador de IA sin verificación humana, pendiente de revisión científica, comunitaria y lingüística independiente.
