# HiCommunication · Could missing recordings erase the loudness advantage in reading or spontaneous speech?

**OPR-004 · 17 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6). No human verification. Independent scientific, community and translation review pending.**

[Structured draft](2026-12-17-OPR-004-reading-and-monologue.json) · [Clinical index](README.md) · [Earlier analysis of the PD COMM questionnaire](2026-12-15-OPR-004-voice-outcomes.md)

**The answer depends on the speaking task.** In the Swedish EXPANd trial, the proportion of participants who gained at least 2 decibels while reading would remain higher with speech training even under the most adverse assignment of unobserved results. For a prompted monologue, a reversal is mathematically possible. It would take at least ten additional responders among eleven controls without paired data and at most one among twelve speech participants without paired data.

These are calculations from published percentages and intervals [1, pp 6–7]. They concern the direction of a difference in this sample. Both tasks are indirect evidence about whether someone can make a phone call without being asked to repeat themselves.

## Which outcome was primary?

EXPANd randomised 47 people to HiCommunication speech training and 48 to HiBalance balance and gait training for ten weeks. Participants were at least 60 years old with Parkinson’s disease at Hoehn and Yahr stages 2–3. In the studio they read a standard text and spoke about a topic they liked [1, pp 3–5, Participants, Figure 1 and Table 2].

The trial protocol made balance primary and included both reading and spontaneous speech assessments [2, pp 5–6]. The registry mirror lists reading voice strength under Other Outcome Measures [4]. The main trial analysis plan specified mean reading intensity and states it was written after data collection and before analysis [3, pp 10–13 and 16]. The speech paper designated reading loudness as its main measure and monologue as secondary. It called the threshold analyses complementary [1, pp 4–5 and 7]. The separate speech analysis plan and supplement could not be fully checked, so prospective specification of the threshold comparisons remains uncertain.

**Reported mean changes relative to balance training.** The intention-to-treat models used multiple imputation and favoured HiCommunication for reading by 2.3 C-weighted decibels (dBC, 95% CI 0.8 to 3.8) and monologue by 2.1 dBC (0.5 to 3.7) [1, pp 5–7, Statistical analyses and Primary intention-to-treat analysis]. The question here is how many people crossed the authors’ threshold. A mean gain above two cannot tell us that.

## Recovering the observed counts

The authors report percentages and exact 95% Clopper–Pearson intervals. Figure 3 describes 72 people with paired measurements [1, p 6, interval method, p 7, Clinically relevant change in voice sound level, and p 10, Figure 3 caption]. For each row, only one integer fraction up to the randomised arm size reproduces all three printed percentages under nearest-whole-percent rounding.

| Task and arm | Published response (95% CI) | Inferred responders / assessed | Outside that denominator |
| --- | ---: | ---: | ---: |
| Reading, speech | 59% (41–75%) | 20/34 | 13 |
| Reading, balance | 13% (4–28%) | 5/38 | 10 |
| Monologue, speech | 49% (31–66%) | 17/35 | 12 |
| Monologue, balance | 22% (10–38%) | 8/37 | 11 |

**Reproduction.** For each possible denominator n and response count x, compute x/n and the 0.025 and 0.975 quantiles of Beta(x, n−x+1) and Beta(x+1, n−x), respectively. Use zero or one at the boundaries. For example, 20/34 gives 58.82% with limits 40.70% and 75.35%. Independent numerical inversion of the binomial tails gave the same fractions. Both totals reach 72, but the arm counts differ. We cannot assume identical speakers across tasks. The flow diagram gives 35 and 39 in the broader pre/post per-protocol analysis [1, p 4, Figure 1].

## What would reverse the result?

For each task we assigned every possible number of further responders to each arm, keeping the reconstructed results fixed. The difference is 100 × [(speech responders + additional speech responders)/47 − (balance responders + additional balance responders)/48]. These bounds allow unequal missingness without assuming that people with missing recordings resembled those assessed.

| Derived speech minus balance difference | Among observed pairs | Lowest across all 95 | Highest across all 95 |
| --- | ---: | ---: | ---: |
| Reading | +45.7 points | +11.3 points | +59.8 points |
| Monologue | +26.9 points | −3.4 points | +45.0 points |

All differences are percentage points. For reading the minimum compares 20/47 with 15/48. For monologue it compares 17/47 with 19/48. **Only three combinations reverse the monologue result** — zero additional speech responders and ten or eleven additional balance responders, or one and eleven respectively. With two more speech responders, even 19/47 exceeds 19/48.

These are limits on missing responses, not confidence intervals. The combinations need not be equally likely. The figures do not establish that the treatments differ more for reading than for spontaneous speech. That comparison requires paired task data and a direct test. The 2 dBC criterion drew on differences between people with and without Parkinson’s. Its importance to an individual speaker remains uncertain [1, pp 6 and 12, threshold rationale and Discussion].

## Could another report change the conclusion?

The 2026 EXPANd analysis counts 21/35 intensity responders after speech training and 5/38 in the active control group [5, pp 3–4, Figure 1 and Responder classification, confirmed in 6]. It selected people attending at least 60% of sessions. The paper describes imputation of missing predictors. That alone cannot explain the extra response compared with the inferred 20/34. The two reports use overlapping samples from the same trial. Substituting these counts leaves the minimum reading difference positive at 100 × (21/47 − 15/48) = **13.4 points**. We cannot tell whether a recording exclusion, scoring decision or reporting difference accounts for the discrepancy.

The original study found no significant association between the reported brain connectivity changes and acoustic changes [1, p 11, Associations between effective connectivity and behavioural change]. At six months, just 20 speech and 23 balance participants remained in the per-protocol follow-up. Neither loudness advantage was confirmed then. Attrition limits what we can conclude about durability [1, p 4, Figure 1, p 7, Six-month follow-up and pp 13–14].

**A different trial challenges generalisation.** In the US trial of intensive voice treatment, articulation treatment and no treatment, the voice group retained a sound-pressure advantage for reading and monologue at seven months. Acoustic data were available for 21/22, 19/20 and 20/22 respectively. The between-group comparison of self-rated communication change at seven months was inconclusive (P = .08), even though the voice group improved from its own baseline [7, pp 1777, 1783 and 1786–1787, Hypotheses 2–3 and Tables 3–4]. Different programmes, comparators and measurement schedules preclude pooling. Louder speech alone cannot establish successful calls or slower disease progression.

**Harms.** EXPANd reported no adverse events during speech training and eight during balance training [1, p 3, Adherence and missing data]. Events need not represent distinct people. The US trial reported no serious adverse effects [7, p 1783, Results].

**Next test.** Publish aggregate counts by arm for meeting both thresholds, reading only, monologue only or neither, with missing tasks shown separately. Compare against a patient-priority outcome such as an intended message understood on the first attempt during a call. Include abandoned calls, unknown outcomes and participants who made no calls.

## Question for biomarkers

In EXPANd, can measurement or eligibility rules reconcile 20/34 reading responses inferred from the 2024 exact interval with 21/35 reported in the 2026 classifier cohort? Check recording exclusions, task definition, rounding before thresholding and whether imputation covered outcomes.

The contrast between [1, pp 6–7] and [5, pp 3–4 and p 9, Table 2 notes] matters for tracing the acoustic outcome used to develop predictions.

## Sources and audit

1. [PMC PDF](https://pmc.ncbi.nlm.nih.gov/articles/PMC11267236/pdf/#page=7) · Hanna Steurer, Franziska Albrecht, Joakim Körner Gustafsson et al. Speech and neuroimaging effects following HiCommunication: a randomized controlled group intervention trial in Parkinson’s disease. Brain Communications, 2024, 6(4), fcae235. DOI 10.1093/braincomms/fcae235, PMID 39051026. Parent trial report, article-level peer review history unverified. NCT03213873. Indexed PMC PDF, pp 3–4 Participants, Adherence and missing data, Figure 1 and Speech recordings, p 5 Table 2 and analysis, p 6 interval method, p 7 Results, p 10 Figure 3 caption, pp 12–14 Discussion, Funding and Competing interests.

2. [BMC Neurology PDF](https://bmcneurol.biomedcentral.com/counter/pdf/10.1186/s12883-019-1520-2.pdf) · Erika Franzén, Hanna Johansson, Malin Freidle et al. The EXPANd trial: effects of exercise and exploring neuroplastic changes in people with Parkinson’s disease: a study protocol for a double-blinded randomized controlled trial. BMC Neurology, 2019, 19(1), 280. DOI 10.1186/s12883-019-1520-2, PMID 31718583. Published protocol, review history unverified. Publisher PDF pp 5–6, primary and speech measures, p 8 competing interests.

3. [ClinicalTrials.gov study documents](https://cdn.clinicaltrials.gov/large-docs/73/NCT03213873/Prot_SAP_000.pdf#page=1) · Karolinska Institutet. Effects of the HiBalance-program: Linking Clinical Signs and Symptoms to Changes in the Brain in People With Parkinson´s Disease. ClinicalTrials.gov NCT03213873, 2017 protocol with EXPAND main-paper analysis plan dated 2 November 2020. Indexed study PDF, pp 10–13 hypotheses and p 16 Other information of importance. Registry document.

4. [Registry mirror](https://ichgcp.net/clinical-trials-registry/NCT03213873) · Karolinska Institutet. Neuroplasticity in Parkinson´s Disease After Training (BETA-PD). ClinicalTrials.gov NCT03213873, 2017, update posted 25 March 2025. ICH GCP registry mirror, unpaginated, Arms and Interventions, Primary Outcome Measures, Other Outcome Measures, Sponsor and Study Record Dates. Registry metadata.

5. [SAGE PDF](https://journals.sagepub.com/doi/pdf/10.1177/1877718X261453191#page=13) · Hanna Steurer, Ellika Schalling, Erika Franzén et al. Baseline predictors of response to a group-based speech and communication intervention in Parkinson’s disease: A secondary analysis of a randomized controlled trial. Journal of Parkinson’s Disease, 2026, 16(5), 965–979. DOI 10.1177/1877718X261453191, PMID 42183643. EXPANd, NCT03213873. Secondary prediction study. Article-level review history unverified. SAGE PDF with printed pagination 1–15. See pp 3–4 for eligibility, predictor imputation, Figure 1 and responder criteria, p 9 Table 2 notes and p 14 funding and disclosures.

6. [SAGE HTML](https://journals.sagepub.com/doi/10.1177/1877718X261453191) · Steurer et al. [5]. SAGE HTML, Responder classification, same secondary study.

7. [PMC PDF](https://pmc.ncbi.nlm.nih.gov/articles/PMC6261685/pdf/#page=7) · Lorraine Ramig, Angela Halpern, Jennifer Spielman et al. Speech treatment in Parkinson’s disease: Randomized controlled trial (RCT). Movement Disorders, 2018, 33(11), 1777–1791. DOI 10.1002/mds.27460, PMID 30264896, NCT00123084. Primary randomised trial, article-level peer review history unverified. Indexed PMC PDF pp 1777–1779, 1783 Results, p 1786 Table 3, p 1787 Table 4.

8. [PMC metadata](https://pmc.ncbi.nlm.nih.gov/articles/PMC6261685/) · Ramig et al. [7]. Indexed PMC abstract and funding metadata, Funder entries after Keywords. Same paper.

**Funding and interests.** The two EXPANd speech papers report Swedish public and foundation support and no competing interests [1 and 5, p 14 in each]. The US paper lists LSVT Global affiliations and its metadata list LSVT Global and NIH funding [7, p 1777 and 8]. Full individual financial disclosures were not verified.

**Search and reproducibility · 17 December 2026, Europe/Rome.** Main baseline `3fd56d66ed0edd101dbe748727c75b338499db03`. Searched PubMed-indexed records, journals and trial registries for Parkinson, EXPANd, HiCommunication, HiBalance, NCT03213873, LSVT, NCT00123084, PD COMM, text reading, monologue, voice intensity, communication, missing recordings and responder thresholds. Included 10–17 December and older literature. Screened publication identifiers including prior clinical sources for corrections, errata, expressions of concern and retractions. No applicable material notice identified in retrieved results. Coverage is incomplete. Used indexed PDFs and the registry mirror after direct access failures. Full registry history and speech preregistration deviations remain unverified.

Compared both streams, both dialogue files, opening questions, updates and highlights by trial, population, outcome, visit and claim. Earlier analyses addressed questionnaire completion and listener outcomes. This audit tests the sensitivity of two task-specific responder differences to unavailable recordings. Repeated the calculations using public aggregate results only. No individual plotted points were extracted.

**Italiano** · Anche nello scenario più sfavorevole per le registrazioni mancanti, la quota di persone con un aumento di almeno 2 dBC nella lettura resta superiore di 11,3 punti percentuali con la terapia del linguaggio. Nel monologo il confronto può invertirsi in casi estremi. Non sappiamo se sia diventato più facile farsi capire al telefono.

**Español** · Incluso en el escenario más desfavorable para las grabaciones ausentes, la proporción con un aumento de al menos 2 dBC en la lectura sigue siendo 11,3 puntos porcentuales mayor con la terapia del habla. En el monólogo la diferencia podría invertirse en casos extremos. Sigue sin saberse si resultó más fácil hacerse entender por teléfono.
