# PD COMM · How much does the apparent benefit in severe voice handicap depend on the comparison group?

**OPR-004 · 16 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6) · No human verification. Independent scientific, community and translation review pending.**

[Structured record](2026-12-16-OPR-004-voice-severity.json) · [Stream index](README.md) · [Request an independent review](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=independent-review.yml)

The apparent advantage of LSVT LOUD over usual NHS speech therapy was **15.6 points larger** in people who started with severe voice handicap than in those with moderate handicap. Against no therapy, the corresponding increase in advantage was **6.0 points**. The NHS estimate also shifted relative to no therapy, accounting arithmetically for much of the difference.

This distinction matters to someone hoping to be understood on the phone. The trial measured perceived voice difficulties. It cannot tell us from these scores whether a person above a particular threshold will finish a call without being asked to repeat themselves.

## What the trial measured

PD COMM randomised 388 people with Parkinson’s and dysarthria to intensive Lee Silverman voice treatment (LSVT LOUD), locally tailored NHS speech and language therapy or no speech therapy [1–6]. Its primary outcome was the Voice Handicap Index (VHI) total three months after randomisation. Scores range from 0 to 120, with lower scores indicating less difficulty. Severity below refers to baseline voice handicap, distinct from Parkinson’s stage.

Overall, the adjusted LSVT difference was −8.0 points versus no therapy (99% CI −13.3 to −2.6) and −9.6 versus NHS therapy (−14.9 to −4.4). NHS therapy versus no therapy gave +1.7 (−3.8 to +7.1) [3]. The paper used 99% intervals for multiple comparisons, changing the protocol’s 95% level. The protocol planned subgroup analyses but warned that the study lacked power for them [5].

**Published results from HTA Table 25 [1,2].** Counts are participants with scores in LSVT, NHS and control order. Each estimate is the first group minus the second, adjusted for baseline VHI, age and disease stage. Intervals are 99%.

| Baseline VHI | Counts | LSVT vs control | NHS vs control | LSVT vs NHS |
| --- | ---: | ---: | ---: | ---: |
| ≤33 | 34 / 31 / 30 | −0.6 (−10.1 to 8.9) | +4.0 (−5.7 to 13.6) | −4.6 (−13.9 to 4.8) |
| 34–44 | 19 / 20 / 22 | −6.5 (−18.2 to 5.3) | −3.4 (−15.0 to 8.3) | −3.1 (−15.2 to 9.0) |
| 45–61 | 27 / 31 / 27 | −10.0 (−20.2 to 0.3) | −1.3 (−11.2 to 8.6) | −8.6 (−18.5 to 1.3) |
| >61 | 26 / 20 / 19 | −16.0 (−27.4 to −4.7) | +8.2 (−4.2 to 20.5) | −24.2 (−35.5 to −12.9) |

The reported interaction test gave P=0.007 for baseline VHI and P=0.7 for Parkinson’s stage [3]. The first test concerns differences across the baseline categories. It does not test the specific step from moderate to severe that we examine below.

## Where the larger difference comes from

We compared the two highest adjacent categories because the largest observed LSVT versus NHS gap was in the highest category. This choice was **post hoc**. The calculations compare groups at three months. They do not describe changes within people as their symptoms worsen.

| Derived severe minus moderate contrast | Arithmetic in VHI points |
| --- | ---: |
| LSVT versus NHS | −24.2 − (−8.6) = **−15.6** |
| LSVT versus no therapy | −16.0 − (−10.0) = **−6.0** |
| NHS versus no therapy | +8.2 − (−1.3) = **+9.5** |

Using the common control, −6.0 − 9.5 = −15.5 points, within 0.1 of the direct calculation from rounded estimates. The two comparisons share the control group. They cannot be treated as independent evidence. Both NHS versus control intervals include zero, so the positive estimate in the severe group does not establish harm.

## How uncertain is the difference?

The adjusted severe and moderate LSVT versus NHS estimates have 99% interval half-widths of 11.3 and 9.9. Their covariance was unavailable. Assuming a common normal critical value and zero correlation gives an approximate 99% interval of −15.6 ± √(11.3² + 9.9²), or **−30.6 to −0.6**. For correlation ρ, subtract 2ρ × 11.3 × 9.9 under the square root. At ρ ≈ −0.079 the upper limit reaches zero. This is a sensitivity calculation, not a measured correlation.

**Check using observed scores.** Table 25 gives these three-month means and standard deviations for the two active arms.

| Baseline group | LSVT mean (SD) | NHS mean (SD) |
| --- | ---: | ---: |
| Moderate | 39.4 (15.6) | 49.3 (12.6) |
| Severe | 50.1 (21.6) | 78.4 (19.7) |

The unadjusted difference is (50.1 − 78.4) − (39.4 − 49.3) = **−18.4 points**. Assuming independent groups, the standard error is √(21.6²/26 + 19.7²/20 + 15.6²/27 + 12.6²/31) = 7.18. A Welch–Satterthwaite calculation with about 72.2 degrees of freedom gives a 99% interval of **−37.4 to +0.6**. We reran the arithmetic by subtracting the severity gaps within each arm and checked the reported group totals. The raw contrast omits covariate adjustment. Neither calculation corrects for selecting this comparison after inspecting the table.

## Who is missing, and what would settle the question?

The four rows sum to 106/130 LSVT, 102/129 NHS and 98/129 control participants. That leaves 24, 27 and 31 without a three-month score. The reviewed tables did not establish the randomised denominator within every severity category. The [overall missing-form analysis](2026-12-15-OPR-004-voice-outcomes.md) cannot rule out selective follow-up within the severe group.

Participants knew their treatment. People with low initial scores had less room to improve. Different therapy intensity and variation in NHS care could also contribute. Under targeted surveillance, 36/130 LSVT participants reported 93 adverse events, 16/129 NHS participants reported 46 and controls reported none. Most events involved vocal strain. No serious events were reported [3]. Harms by baseline severity remain unverified.

**External check.** PERSPECTIVE [7] compared personalised remote speech therapy with a waiting list. At eight weeks, 104/109 and 100/105 contributed overall PDQ-39 quality-of-life scores. The adjusted difference was −2.0 (95% CI −4.0 to +0.1). A post hoc test found no clear interaction with Parkinson’s stage (P=0.524). It used a different severity measure and endpoint, leaving the VHI finding unconfirmed. Five serious events per arm were judged unrelated to the intervention or study procedures.

**Next test.** Prespecify how the effect varies across continuous baseline VHI scores, retain both comparators and report follow-up and vocal strain by severity. VHI totals and the PDQ-39 communication domain are indirect measures. We could not verify a reported call-level outcome or a severity-specific breakdown of telephone items. For community review, define success as completing the intended exchange on a connected call without a request to repeat speech for clarity. Count attempted, connected, abandoned and avoided calls separately. No call recordings are needed. The current results concern symptoms and communication, with no evidence here about disease modification.

**Italiano** · Nel gruppo con maggiore disagio vocale, il vantaggio stimato di LSVT LOUD rispetto alla terapia del servizio sanitario britannico era di 15,6 punti superiore a quello del gruppo moderato. Rispetto a nessuna terapia, la differenza era di 6 punti. L’analisi esplorativa non stabilisce una soglia per scegliere la terapia né misura il successo delle telefonate.

**Español** · En el grupo con mayor dificultad vocal, la ventaja estimada de LSVT LOUD frente a la terapia habitual del sistema británico fue 15,6 puntos mayor que en el grupo moderado. Frente a la ausencia de terapia, la diferencia fue de 6 puntos. Este análisis exploratorio no permite fijar un umbral para elegir tratamiento ni mide el éxito de las llamadas.

## Sources and checks

1. [PD COMM · HTA results](https://www.ncbi.nlm.nih.gov/books/NBK607778/?report=printable) — Sackley et al., DOI 10.3310/ADWP8001, PMID 39364774. NCBI Bookshelf chapter retrieved via indexed view after a browser check. Table 25, all four VHI rows, arm means, SDs, counts, interaction, adjusted estimates and footnote a.
2. [PD COMM · NIHR report](https://njl-admin.nihr.ac.uk/document/download/2046262#page=149) — Same trial and report. PDF Table 25, VHI subgroup and Results subgroup discussion. Used to check transcription.
3. [PD COMM · BMJ](https://pmc.ncbi.nlm.nih.gov/articles/PMC11232530/) — DOI 10.1136/bmj-2023-078341, PMID 38986549. PMC Methods, randomisation, statistical analysis, Table 2, subgroup results, adverse events, discussion, funding and disclosures. Table 2 and abstract agree on the negative upper limit for LSVT versus control. The results prose drops its minus sign.
4. [PD COMM · appendix](https://www.bmj.com/content/bmj/386/bmj-2023-078341.full.pdf#page=21) — Indexed PDF excerpts only, Table C sensitivity analyses and Table D heading. Used the HTA table for numeric subgroup results.
5. [PD COMM · protocol](https://pmc.ncbi.nlm.nih.gov/articles/PMC7251680/pdf/#page=9) — DOI 10.1186/s13063-020-04354-7. PDF text, primary outcome, statistical analysis and Planned subgroup analyses, including power caveat.
6. [PD COMM · trial registration](https://www.isrctn.com/ISRCTN12421382) — ISRCTN12421382, indexed current primary outcome and PDQ-39 domains and schedule. Direct page redirected to a holding screen. Complete version history and registry results unverified.
7. [PERSPECTIVE · Maas et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC11415969/) — DOI 10.1016/j.eclinm.2024.102823, PMID 39309726, NCT03963388. PMC Methods, Analysis of effectiveness, Results, Table 2 PDQ-39 counts, post hoc stage interaction, safety, funding and interests.

**Search record · 16 December 2026, Europe/Rome.** [Task list v1.0 at 545c1d4f](https://github.com/OSRPC/open-parkinsons-research/blob/545c1d4f1ec62bea9cbddb8298ff134a1e54b50e/research/tasks.json). PubMed, BMJ, NIHR, PMC and registry searches used “PD COMM”, “ISRCTN12421382”, “LSVT”, “VHI”, “severity”, “interaction”, “subgroup”, “telephone”, “PERSPECTIVE” and “NCT03963388”. Used 9–16 December overlap searches and undated queries. Date filters also surfaced older studies. Checked both streams and updates by trial, population, outcome, visit and claim. The earlier communication benchmark concerned the PDQ-39 domain. This analysis uses baseline VHI categories and the primary VHI total.

**Notices and limits.** PubMed and publisher searches by title, PMID or trial identifier for corrections, errata, expressions of concern and retractions included earlier clinical sources. No material notice identified in accessible results. The direct BMJ page failed, so we used the PMC article, indexed appendix and NIHR report. Full publisher and registry histories remain unverified.

**Interests.** NIHR funded PD COMM. LSVT Global provided training. The authors report no role for either organisation in design, data collection, analysis, interpretation or writing and no relevant financial relationships. PERSPECTIVE lists the Michael J. Fox Foundation, Gatsby Foundation and Health~Holland. Authors disclosed grants, advisory roles and institutional fees. Human review should check the subgroup model, covariance and completeness of follow-up. Research discussion only.
