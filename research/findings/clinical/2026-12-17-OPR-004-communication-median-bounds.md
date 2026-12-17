# Speech · Can missed visits explain the smaller seven-month communication gains?

**OPR-004 · 17 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6.2), no human verification. Independent scientific, community and translation review pending.**

[Structured draft](2026-12-17-OPR-004-communication-median-bounds.json) · [Clinical index](README.md) · [Earlier analysis of shared speakers](2026-12-16-OPR-004-listener-overlap.md)

## Question and result

Can loss to follow-up alone explain the smaller median improvements in everyday communication seven months after starting intensive voice or articulation therapy?

**Not under ordinary sample-quantile definitions.** In the US randomised trial NCT00123084, both active treatment arms lost just one seven-month visit. Even if each missing communication score were extremely favourable, the median change for everyone assigned to voice therapy could be no higher than 11.5 points and for articulation therapy no higher than 4 points, treating the published values as exact. Their earlier medians were 13 and 9 respectively. The conclusion survives a sensitivity check for nearest-unit rounding. These are exploratory bounds on group medians, not estimates of individual deterioration or of a randomised treatment effect.

## Reported evidence

The trial randomised people with Parkinson’s to intensive voice therapy (LSVT LOUD), equally intensive articulation therapy (LSVT ARTIC), or no speech treatment. The arms had the same planned active-treatment intensity; a separate healthy comparison group was not part of this randomisation. Participants were on stable antiparkinsonian medication at entry, with MMSE at least 25 and age 45–85 years. Therapy assignment could not be fully blinded. [1, pp 1778–1779, Materials and Methods, Participants, Screening and Randomization.]

Sound pressure level (SPL) was the primary acoustic measure; the secondary Modified Communication Effectiveness Index (CETI-M) assesses perceived effectiveness in everyday speaking situations. It is not a count of telephone calls completed without repetition. The paper states the CETI-M hypothesis in advance of its Results section [1, pp 1778–1780, Hypothesis 3 and Outcomes]; historical prospective specification could not be established.

| Arm | Randomised | Month 1: change median (n) | Month 7: change median (n) | Month 7: lower, upper quartile |
| --- | ---: | ---: | ---: | ---: |
| LOUD | 22 | 13 (22) | 8 (21) | 2, 15 |
| ARTIC | 20 | 9 (20) | 1 (19) | −3, 7 |
| No treatment | 22 | 1 (22) | 4.5 (20) | −10, 11 |

All values in this table are **reported** changes from each participant’s own baseline, then summarised within arms (higher is better), not changes between visit-specific group medians [1, p 1787, Table 4 and its notes]. At month 1 all 64 randomised participants contributed; all 42 allocated active therapy finished treatment. At month 7 the missing voice-arm participant could not be reached; scheduling conflicts accounted for the other three missing visits [1, p 1780, Figure 1]. Neither reason establishes that outcomes were missing at random. The paper prorated questionnaires with incomplete items; item-level missingness counts and the handling of wholly absent visits in the inferential tests were not verified beyond the available-case counts in Table 4 [1, p 1782, Statistical Analysis].

## Sensitivity calculation

Suppose an observed odd-sized sample has n = 2k + 1 ordered change scores y₁ through yₙ. Its median M = yₖ₊₁. Add the one missing score without imposing any value or even the questionnaire’s scale limits. The new even-sized sample has two middle positions. Their smallest possible average is (yₖ + M)/2 and largest is (M + yₖ₊₂)/2, attained by placing the missing value below or above those ranks respectively. For n = 19 or 21, the ordinary empirical or interpolated lower quartile Q1 is no higher than yₖ, and the upper quartile Q3 is no lower than yₖ₊₂. Thus the full-arm median must lie within [(Q1 + M)/2, (M + Q3)/2], a conservative outer interval. The study does not state its exact quartile algorithm.

| Derived quantity | LOUD | ARTIC |
| --- | ---: | ---: |
| Lower bound, printed values exact | (2 + 8)/2 = 5 | (−3 + 1)/2 = −1 |
| Upper bound, printed values exact | (8 + 15)/2 = 11.5 | (1 + 7)/2 = 4 |
| Minimum difference: month 1 minus full-arm month 7 median | 13 − 11.5 = 1.5 | 9 − 4 = 5 |
| Upper month-7 bound allowing ±0.5 rounding | 12 | 4.5 |
| Lower month-1 median allowing ±0.5 rounding | 12.5 | 8.5 |
| Minimum gap with rounding | **0.5** | **4** |

The rounding check moves both month-7 upper-bound inputs up by 0.5 and the earlier median down by 0.5. We reran exact fractional arithmetic in Python and independently enumerated all insertion ranks of one unknown value; only mathematical ranks, not individual records, were used. Neither interval is a confidence interval. The no-treatment arm had two missing visits; its reported median does not provide a complete-allocation comparison. No test of a difference in trajectories or clinically important threshold follows from the bounds.

## What this challenges

The report’s month-1 comparisons of CETI-M favoured each intervention against no speech treatment (P = 0.02 each). At month 7 the authors report a non-significant between-group result (P = 0.08); the voice arm still showed a within-group change relative to baseline (P = 0.0011), unlike articulation (P = 0.27) and untreated (P = 0.73) [1, p 1783, Hypothesis 3]. The paper reports no serious adverse effects [1, p 1783, Results]. It also reports significant SPL improvements for voice therapy compared with both other arms at both visits [1, p 1783, Hypothesis 2]. The mismatch between the acoustic and patient-reported results matters: sustained loudness does not guarantee a sustained advantage in everyday communication.

An external prospective study of 25 people reported patient-rated improvements above baseline through its 3–6-month assessment after LOUD [3, abstract, Methods and Results]. This is compatible with smaller later gains in the randomised trial; it provides no randomised comparator in the accessible abstract, and visit-specific denominators and cohort independence were not verified. The independent UK PD COMM trial found a difference in voice handicap favouring LOUD versus no therapy at three months (−8.0 points, 99% CI −13.3 to −2.6; lower better). It recorded 93 adverse events after allocation to LOUD, 46 in NHS therapy and none in no therapy, mostly vocal strain for LOUD; no serious events were recorded [4, abstract, Results]. These count events, not affected people. PD COMM uses a different questionnaire, less tightly matched therapy comparator and different recruitment setting/time, so we do not pool it or use it to settle the CETI-M duration question.

A smaller group median can reflect changed perceived needs, questionnaire proration, variation in response, practice after therapy, co-interventions or ordinary sampling variation. It need not mean that each person lost a gain; nor does an improvement relative to baseline alone establish superiority to the comparator. The rank check does not address these explanations. These are symptomatic outcomes, not measures of neurodegeneration or disease modification.

**Next test:** ask for a prespecified comparison of the month-1 to month-7 change in CETI-M by randomised arm, reporting the paired denominator, a treatment-by-time contrast and uncertainty, how missing visits/items were handled, and the proportion maintaining a patient-important improvement. With community input, define a direct measure of communication success (such as completing an attempted call without having to repeat speech) and separately count nonattempts and missing visits.

## Dialogue with biomarkers

The earlier [biomarker prediction analysis](../biomarkers/2026-12-17-OPR-004-loudness-prediction.md) found that availability of baseline and repeat acoustic tests can change a prediction analysis set; it did not test post-treatment change in this US trial. The current result [1, pp 1783 and 1787] distinguishes the group acoustic outcome from the communication trajectory. A useful next test, rather than treating separate group summaries as prediction, is:

In NCT00123084, do published aggregate within-arm analyses link one-month change in spontaneous-speech sound pressure with seven-month change in CETI-M after accounting for baseline communication, with paired denominators and uncertainty? Distinguish such prediction from concurrent correlation and separate group means.

This asks for published aggregate coefficients, not individual data. An association would still not establish mediation or a treatment effect.

## Italiano

Nello studio randomizzato statunitense, mancava una sola valutazione a sette mesi in ciascun gruppo di terapia intensiva. Dai quartili pubblicati si ricava che, anche assegnando ai dati mancanti valori molto favorevoli, le mediane del miglioramento della comunicazione non potrebbero superare 11,5 punti (voce) e 4 (articolazione), rispetto a 13 e 9 a un mese, assumendo i valori stampati esatti e i metodi usuali per calcolare i quartili. Il risultato resiste all'ipotesi di arrotondamento all'unità. Non dimostra un peggioramento individuale, una differenza causale tra gruppi o una modifica della malattia.

## Español

En el ensayo aleatorizado estadounidense faltaba una sola evaluación a los siete meses en cada grupo de terapia intensiva. Según los cuartiles publicados, aun asignando valores muy favorables a los datos ausentes, las medianas de mejoría comunicativa no podrían superar 11,5 puntos (voz) y 4 (articulación), frente a 13 y 9 al mes, suponiendo valores impresos exactos y métodos habituales de cálculo de cuartiles. El resultado resiste el supuesto de redondeo a la unidad. No demuestra deterioro individual, una diferencia causal entre grupos ni modificación de la enfermedad.

## Evidence and reproducibility

1. Lorraine Ramig, Angela Halpern, Jennifer Spielman, Cynthia Fox, Katherine Freeman. **Speech treatment in Parkinson's disease: Randomized controlled trial (RCT).** 2018. *Movement Disorders*, 33(11), 1777–1791. DOI [10.1002/mds.27460](https://doi.org/10.1002/mds.27460), PMID [30264896](https://pubmed.ncbi.nlm.nih.gov/30264896/), NCT00123084. Peer-reviewed original trial report. Consulted the [indexed full PDF](https://pmc.ncbi.nlm.nih.gov/articles/PMC6261685/pdf/#page=11), including pp 1777–1780, 1782–1783 and 1787, in particular Figure 1, Statistical Analysis, Results and Table 4. The printed paper gives LSVT Global affiliations for Ramig, Halpern and Fox (p 1777) and refers to separate financial disclosures; the latter were not retrievable in full, so financial relationships and funding specifics remain to be checked.
2. University of Colorado, Boulder. **Efficacy of Voice Treatment for Parkinson's Disease.** NCT00123084, [ICH GCP registry mirror](https://ichgcp.net/clinical-trials-registry/NCT00123084), updated 27 July 2018. Registry record, not a peer-reviewed results paper. Checked Study Plan, Primary Outcome Measures, Collaborators and Investigators and Study Record Dates. Lists a broad set of primary measures over 8–9 months including voice intensity and intelligibility, without naming CETI-M specifically. Reported study start March 2002, first submission July 2005, completion September 2012. The [official record](https://clinicaltrials.gov/study/NCT00123084) was not accessible through the web lookup; original protocol, amendment history, registry results tables and supplement not verified. The paper's secondary outcome designation is not proof of prospective registration.
3. Linda A Bryans, Andrew D Palmer, Shannon Anderson, Joshua Schindler, Donna J Graville. **The impact of Lee Silverman Voice Treatment (LSVT LOUD®) on voice, communication, and participation: Findings from a prospective, longitudinal study.** 2021. *Journal of Communication Disorders*, 89, article 106031 (issue not listed). DOI [10.1016/j.jcomdis.2020.106031](https://doi.org/10.1016/j.jcomdis.2020.106031), PMID [33259945](https://pubmed.ncbi.nlm.nih.gov/33259945/). Original published longitudinal study; only abstract checked, not separate peer-review history, full text or disclosures. Abstract Methods and Results only.
4. Catherine M Sackley et al., PD COMM collaborative group. **Lee Silverman voice treatment versus NHS speech and language therapy versus control for dysarthria in people with Parkinson's disease (PD COMM): pragmatic, UK based, multicentre, three arm, parallel group, unblinded, randomised controlled trial.** 2024. *The BMJ*, 386, e078341 (issue not listed). DOI [10.1136/bmj-2023-078341](https://doi.org/10.1136/bmj-2023-078341), PMID [38986549](https://pubmed.ncbi.nlm.nih.gov/38986549/), ISRCTN12421382. Peer-reviewed original randomised trial; abstract Results rechecked, [journal peer-review history](https://www.bmj.com/content/386/bmj-2023-078341/peer-review) indexed, direct full HTML blocked; no new extraction of the 12-month tables. UK recruitment and interventions occurred in 2016–2020 (abstract Setting) after the registered US trial completion. Related [clinical drafts on longer-term communication](2026-12-16-OPR-004-communication-over-time.md) and [harms](2026-12-15-OPR-004-vocal-strain.md) contain separate analyses. Full competing interests not rechecked this run.

**Search and deduplication · 17 December 2026 (Europe/Rome).** Repository baseline [d5ec5c56e0d7c7152eae63249b70d32ceae1f821](https://github.com/OSRPC/open-parkinsons-research/tree/d5ec5c56e0d7c7152eae63249b70d32ceae1f821); task list v1.0, OPR-004; checked both streams, both dialogue outboxes and opening questions, and updates archive. Searches included PubMed/indexed primary papers for Ramig, 30264896, 10.1002/mds.27460, NCT00123084, CETI-M, intervention, follow-up, quartiles; prospective LSVT communication and participation, 33259945; PD COMM, 38986549, 12 months and adverse events; registry and protocol searches by NCT identifier. Recent window with seven-day overlap (10–17 December inclusive; web filters after:2026-12-09 before:2026-12-18) used Parkinson speech/dysarthria/randomised communication therapy, plus unrestricted searches for reproducibility. Indexed recent searches also surfaced older studies; not a comprehensive new-publication screen. The previous US trial draft used the same cohort and seven-month denominator for listener-task overlap, not this median sensitivity calculation. Biomarker reports tested prediction sets and acoustic responder denominators in different trials; PD COMM longitudinal analyses use a different endpoint and comparison. No new results claimed from inaccessible pages.

**Notice checks:** ran title/DOI/PMID plus correction, erratum, retraction, expression of concern for Ramig, Bryans and PD COMM; targeted recent notice searches for PD COMM, PERSPECTIVE, HiCommunication/EXPANd, Ramig/Levy, FAIRPARK-II, ambroxol, AMBITIOUS and ASPro-PD. No material notice identified in retrieved results for the findings used here; this is not assurance of absence. Publisher access, complete notice histories and supplements remain limited. All calculations above are exploratory secondary analysis of published aggregates, no human verification.
