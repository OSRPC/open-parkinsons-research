# PD COMM · Did the communication benefit fade between months 3 and 12?

**OPR-004 · 16 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6). No human verification. Independent scientific, community and translation review pending.**

[Structured draft](2026-12-16-OPR-004-communication-over-time.json) · [Clinical index](README.md) · [Earlier analysis of the communication benchmark](2026-12-16-OPR-004-communication-benchmark.md)

**The estimated trend depends on the comparison.** Between months 3 and 12, the estimated advantage of intensive voice therapy (LSVT LOUD) shrank by 2.4 points against no therapy and grew by 1.4 points against usual NHS speech and language therapy. Neither change establishes how long a benefit lasts. The trial’s overall model for communication failed to converge [1, p 8, Table 3, ‡].

## What changed when the comparator changed?

PD COMM randomly assigned 388 people with Parkinson’s disease and dysarthria to LSVT LOUD, NHS therapy or no speech and language therapy in the UK. Participants knew their assignment [1, pp 1 and 5, Figure 1]. The Parkinson’s Disease Questionnaire (PDQ-39) communication domain measures perceived difficulty on a 0–100 scale. Lower is better [1, p 7, Table 2].

The middle columns give **reported adjusted differences** in points with 99% confidence intervals [1–2, p 7, Table 2 and p 8, Table 3, communication rows]. Negative values favour the first group. The final column is **our exploratory calculation**, month 12 minus month 3.

| Comparison | Month 3 | Month 12 | Change in difference |
| --- | ---: | ---: | ---: |
| LSVT LOUD vs no therapy | −6.2 (−11.9 to −0.6) | −3.8 (−9.8 to 2.1) | +2.4 |
| LSVT LOUD vs NHS | −3.5 (−9.1 to 2.1) | −4.9 (−10.9 to 1.1) | −1.4 |
| NHS vs no therapy | −2.7 (−8.4 to 3.0) | 1.0 (−5.0 to 7.1) | +3.7 |

Subtracting the two LSVT changes cancels the shared LSVT arm. The resulting 2.4 − (−1.4) = **3.8 points** agrees within rounding with the 3.7-point shift between the comparators. These comparisons share participants. They cannot count as independent evidence of waning. The shift could reflect changing respondents, differences between the comparator groups over time or sampling variation. It does not show that NHS care caused deterioration.

One indexed PDF extraction gave −0.7 for NHS versus no therapy at month 3. We used −2.7 after checking the university copy [2, p 7, Table 2], the indexed PubMed Central table [6] and the publisher’s appendix [1, Table E, Communication, 3 months]. The interval midpoint is also (−8.4 + 3.0)/2 = −2.7. This is a transcription check, with no assumption of a journal correction.

## What would it take to distinguish change from noise?

A difference can be statistically detectable at one visit and uncertain at another even when the underlying effect stays the same. The same people could contribute at both visits, so the two estimates can move together. The paper gives their individual intervals but we could not verify their covariance.

**Derived sensitivity test.** Let h and k be the two interval half-widths, each calculated as (upper − lower)/2. Under a common normal approximation, the 99% half-width for the difference d is √(h² + k² − 2ρhk). Here ρ is the correlation between the two **estimated treatment contrasts** across repeated samples. It differs from the correlation between individual questionnaire scores. Solving for a half-width smaller than |d| requires ρ > (h² + k² − d²)/(2hk).

| Comparison | h at month 3 | k at month 12 | Approximate correlation needed to exclude zero |
| --- | ---: | ---: | ---: |
| LSVT LOUD vs no therapy | 5.65 | 5.95 | Above 0.916 for narrowing |
| LSVT LOUD vs NHS | 5.60 | 6.00 | Above 0.973 for widening |
| NHS vs no therapy | 5.70 | 6.05 | Above 0.803 for a shift towards higher NHS scores |

These thresholds use rounded inputs and a common critical value. They are neither observed correlations nor trial tests. No additional multiplicity adjustment was applied. A direct time-by-treatment contrast with its uncertainty would supersede this calculation.

**How many people could have supplied both scores?** Using only the marginal totals, the overlap lies between max(0, n₃ + n₁₂ − N) and min(n₃, n₁₂). For example, 111 + 102 − 130 = 83 is the minimum for LSVT LOUD [1, p 5, Figure 1 and pp 7–8, Tables 2–3].

| Arm | Randomised | Month 3 | Month 12 | Possible overlap |
| --- | ---: | ---: | ---: | ---: |
| LSVT LOUD | 130 | 111 | 102 | 83–102 |
| NHS | 129 | 107 | 98 | 76–98 |
| No therapy | 129 | 107 | 100 | 78–100 |
| Total | 388 | 325 | 300 | 237–300 |

These are limits from the displayed counts alone. The 63 and 88 missing scores at the respective visits need not belong to the same people. Even knowing the exact overlap would leave the covariance and the outcomes of nonrespondents unresolved.

## What the trials can tell us

- **Outcome choice matters.** PD COMM’s primary outcome was the three-month Voice Handicap Index (VHI). LSVT LOUD versus no therapy gave −8.0 points (99% CI −13.3 to −2.6) at three months and −6.7 (−12.6 to −0.8) at twelve. The latter is a secondary analysis with 97 and 96 scores, respectively [1, pp 7–8, Tables 2–3]. A continuing difference in perceived voice handicap can coexist with uncertainty about everyday communication.
- **The plan matters.** The current registry singles out three-month VHI as primary from November 2019. Its previous version listed several visits. Communication appears among the secondary domains in the April 2019 update [4, Primary outcome(s) and Key secondary outcome(s), item 2]. The protocol planned separate follow-ups and a repeated analysis over months 3, 6 and 12. The paper used 99% intervals for multiple comparisons in place of the protocol’s 95% and adjusted for baseline scores, age and disease severity [3, pp 2 and 8, Secondary outcome analyses and preceding statistical plan] [1, pp 3–4, Statistical analysis]. Our change calculations were exploratory.
- **A separate trial cannot settle durability.** PERSPECTIVE randomised 109 people to remote speech therapy and 105 to a waiting list. At eight weeks its primary PDQ-39 summary difference was −2.0 (95% CI −4.0 to 0.1, 104 and 100 scores). Communication favoured therapy in a post hoc comparison, −5.3 (−9.4 to −1.2, 95% CI). We could not verify the domain-specific denominator. Only the intervention arm was assessed at 32 weeks [5, Procedures, Table 2 and paragraph before Figure 2]. There is no concurrent late comparison to pool.
- **Harms matter.** PD COMM recorded 93 events with LSVT LOUD, 46 with NHS therapy and none with no therapy, predominantly vocal strain. These are event counts. Surveillance focused on therapy-related problems and serious vocal injury or strain. No serious events were reported [1, pp 1, 3 and 8–9, Outcomes and adverse event results]. PERSPECTIVE recorded five serious events per arm, judged unrelated to the intervention or procedures [5, Results before Table 2].

**Next test.** Report paired counts, the covariance of the adjusted estimates and direct contrasts of change for each comparator, with sensitivity analyses for missing outcomes. Neither published score directly establishes whether someone completed a call without being asked to repeat themselves. For community review, define success as conveying a prespecified message correctly on the first attempt without a repeat request. Compare the proportion succeeding on a standardised call at both visits, recording unattempted calls separately by reason. These symptom and participation measures cannot establish disease modification.

## Italiano

Il vantaggio stimato di LSVT LOUD nella comunicazione si è ridotto di 2,4 punti rispetto a nessuna terapia, ma è aumentato di 1,4 punti rispetto alla logopedia abituale del NHS. I dati pubblicati non stabiliscono se il beneficio si attenui nel tempo né se sia più facile concludere una telefonata senza dover ripetere il messaggio.

## Español

La ventaja estimada de LSVT LOUD en la comunicación se redujo en 2,4 puntos frente a la ausencia de terapia y aumentó en 1,4 puntos frente a la logopedia habitual del NHS. Los datos publicados no permiten determinar si el beneficio disminuye con el tiempo ni si resulta más fácil terminar una llamada sin tener que repetir el mensaje.

## Sources and checks

1. [The BMJ](https://www.bmj.com/content/bmj/386/bmj-2023-078341.full.pdf#page=7) · Catherine M Sackley et al. Lee Silverman voice treatment versus NHS speech and language therapy versus control for dysarthria in people with Parkinson’s disease (PD COMM): pragmatic, UK based, multicentre, three arm, parallel group, unblinded, randomised controlled trial. The BMJ, 2024, 386, e078341. DOI 10.1136/bmj-2023-078341, PMID 38986549. Externally peer-reviewed primary trial report (p 11). Publisher PDF text, pp 1, 3–5, 7–9 and 11, Figure 1, Tables 2 and 3 including ‡, appendix 1 Table E, Communication rows.
2. [University of East Anglia](https://ueaeprints.uea.ac.uk/id/eprint/98613/1/Sackley_etal_bmj-2023-078341.pdf#page=7) · University of East Anglia copy of [1], same paper and participants. PDF text, p 7 Table 2 and p 8 Table 3, communication rows.
3. [PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC7251680/pdf/#page=2) · C M Sackley et al. A multicentre, randomised controlled trial to compare the clinical and cost-effectiveness of Lee Silverman Voice Treatment versus standard NHS Speech and Language Therapy versus control in Parkinson’s disease: a study protocol for a randomised controlled trial. Trials, 2020, 21(1), 436. DOI 10.1186/s13063-020-04354-7, PMID 32460885. Published protocol, listed as peer reviewed in [4]. PMC PDF, p 2 abstract continuation and p 8 analysis plan, especially Secondary outcome analyses.
4. [ISRCTN](https://www.isrctn.com/pdf/ISRCTN12421382#page=1) · University of Birmingham (sponsor). PD COMM Study. ISRCTN registry, 2016, edited 21 May 2026. DOI 10.1186/ISRCTN12421382. Registry PDF, Primary outcome(s), Key secondary outcome(s), Sponsor information and Study outputs. Unpaginated record, no journal peer review assumed.
5. [PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC11415969/) · Janna J L Maas et al. Effectiveness of remotely delivered speech therapy in persons with Parkinson’s disease – a randomised controlled trial. eClinicalMedicine, 2024, 76, 102823. DOI 10.1016/j.eclinm.2024.102823, PMID 39309726. Primary trial article, article-level peer review unverified here. PMC HTML, Summary, Procedures paragraphs 1–2, Results before Table 2, Table 2 PDQ-39 rows, text before Figure 2, Long-term follow-up measurement, Declaration of interests and Acknowledgements.

6. [PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC11232530/) · PubMed Central copy of [1], same paper. Indexed full-text extract only, Table 2, PDQ-39 communication row (p 7 in the journal PDF). Direct PMC page returned a browser check.

Issue numbers for [1] and [5] were unavailable in the checked PubMed records. Registry outcomes were checked separately from journal results. We did not verify every historical registry version, an independent registry results table or the PERSPECTIVE domain appendix.

**Funding and interests.** NIHR funded PD COMM. LSVT Global supplied training. The authors report no role for either in design, data collection, analysis, interpretation or writing and no relevant financial relationships [1, p 11, Funding and Competing interests]. PERSPECTIVE lists the Michael J. Fox Foundation, Gatsby Foundation and Health~Holland. Authors disclosed grants, advisory roles and fees paid to institutions [5, Declaration of interests and Acknowledgements].

**Search and reproducibility · 16 December 2026, Europe/Rome.** Main baseline `8736de377cf4a1ffd4553be7e871806f935f5ac3`. Searched PubMed-indexed records, journals, ISRCTN and ClinicalTrials.gov with combinations of Parkinson, dysarthria, PD COMM, ISRCTN12421382, LSVT, PDQ-39, communication, phone, 12 months, repeated measures and PERSPECTIVE. Used after:2026-12-08 before:2026-12-17 for the 9–16 December overlap and unrestricted searches for earlier evidence. Date filters also returned older records. Indexed PDFs supplied trial tables when direct pages failed. Both streams, dialogue and news were checked by trial, population, outcome, visit and claim. The earlier benchmark analysis considered a fixed 4.2-point reference. This analysis tests changes against both comparators and the dependence needed to distinguish them from zero.

Searched PubMed-indexed records and journal notices by name, identifier or title with correction, erratum, retraction and expression of concern, including PD COMM, 38986549, 32460885, 39309726 and prior clinical reports. No material notice identified in accessible matches. Searches were incomplete and some returned unrelated records or no usable result. Prior clinical PMID queries included 40587145, 36449420, 39973479, 31930374 and 39364774. Arithmetic was rerun from aggregate data. No clinical advice.
