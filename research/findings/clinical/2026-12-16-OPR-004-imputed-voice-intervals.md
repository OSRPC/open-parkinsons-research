# PD COMM · Do the intervals for missing voice scores fit the stated 99% level?

**OPR-004 · 16 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6). No human verification. Independent scientific, community and translation review pending.**

[Structured record](2026-12-16-OPR-004-imputed-voice-intervals.json) · [Stream index](README.md) · [Request an independent review](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=independent-review.yml)

**The PD COMM analysis that estimated missing voice scores may look more precise than intended.** Its two comparisons against no therapy have confidence intervals labelled 99% that fit the reported P values more closely at 95%. The neighbouring analysis fits 99% better. Under a normal approximation, widening the imputation intervals to 99% would still favour LSVT LOUD over no therapy. The original model output is needed to explain the discrepancy.

## Which result is at issue?

The UK trial randomised people with Parkinson’s and dysarthria to intensive voice therapy (LSVT LOUD), usual NHS speech and language therapy or no speech therapy. The registered primary outcome was the Voice Handicap Index (VHI) total at three months [1,6]. Lower scores on its 0–120 scale mean less perceived impact. PD COMM was unblinded.

- **Main result [1].** Table 2 includes 106/130, 102/129 and 98/129 scores respectively. Thus 388 − 306 = 82 randomised participants lacked a reported total in this analysis. The adjusted LSVT minus control difference was −8.0 points (99% CI −13.3 to −2.6). NHS minus control was +1.7 (−3.8 to +7.1). Our question concerns a separate sensitivity analysis.
- **Plan [1,4–6].** The protocol specified 95% intervals and a two-sided significance threshold of 0.01. The BMJ report explicitly changed to 99% intervals for multiple comparisons. The longer Health Technology Assessment (HTA) report specifies 99% throughout. Both comparisons against control were primary in the final analysis. Comparing the therapies directly was secondary.
- **Missing scores [2–3].** Multiple imputation uses several plausible completions of missing values to account for uncertainty. The investigators used treatment, domain scores, age and disease stage. The printed 20 counts imputed datasets. The row does not establish how many participants entered each fitted contrast. The [earlier denominator analysis](2026-12-15-OPR-004-voice-outcomes.md) explains why filling blanks in returned forms cannot cover every missing score.

## Check the interval against the test

BMJ appendix Table C and HTA Table 24 report the same estimates and limits for the same trial. The table below uses BMJ P values because the HTA rounds 0.39 to 0.4. The last two columns are **our calculations**. Each asks what two-sided P value the printed limits would imply under a normal test of zero difference using the same standard error.

| Multiple imputation at three months | Published adjusted difference (limits labelled 99%) | Published P | Implied P at 99% | Implied P at 95% |
| --- | ---: | ---: | ---: | ---: |
| LSVT minus control | −6.9 (−10.9 to −2.9) | 0.0008 | 0.0000089 | 0.00072 |
| NHS minus control | +1.8 (−2.3 to +5.9) | 0.39 | 0.258 | 0.390 |
| LSVT minus NHS | −8.7 (−12.7 to −4.7) | <0.0001 | <0.0001 | <0.0001 |

**Reproduction.** Let *h* be half the interval width and *d* the estimate. The implied standard error is *h* divided by the two-sided normal critical value *z*. Calculate P = 2Φ(−|*d*| × *z* / *h*), where Φ is the standard normal cumulative distribution. For NHS versus control, *h* = (5.9 + 2.3)/2 = 4.1. Using 2.57583 gives P ≈ 0.258 and using 1.95996 gives P ≈ 0.390. We reran the normal calculations with the complementary error function. The censored P value for the direct therapy comparison cannot distinguish the two levels.

**A check against another row.** Immediately above, replacing missing items by a domain mean gives 111 + 107 + 105 = 323 scores. For LSVT versus control the authors report −7.0 (−12.4 to −1.6), P = 0.0009. The same calculation gives 0.00084 at 99% and 0.0111 at 95%. This argues against applying a blanket change to the appendix.

**Could rounding or small samples explain it?** Allowing ±0.05 for each one-decimal estimate and limit, the largest normal P compatible with the NHS comparison at 99% is approximately 0.2774, using 1.75/4.15. For a Student t check we substituted the matching t critical value and two-sided tail at each integer degree of freedom from 1 through 10,000. Even with that favourable rounding the largest NHS P was below 0.278. The LSVT comparison alone is less conclusive. At 5 and 6 degrees of freedom its printed values give 0.00094 and 0.00069 at 99%, bracketing the reported 0.0008. We do not know the actual degrees of freedom, which may be fractional and differ across comparisons.

## What changes for patients?

If the imputed intervals used 95% normal limits, multiplying each half-width by 2.57583/1.95996 gives approximate 99% intervals of **−12.16 to −1.64** for LSVT versus control, **−3.59 to +7.19** for NHS versus control and **−13.96 to −3.44** for LSVT versus NHS. These conditional estimates preserve the direction of both LSVT comparisons. They are illustrative, pending a check of the authors’ pooled standard errors. Different tests, pooling rules or transcription could also explain the pattern. Informative dropout could still bias estimated effects.

**Harms [1].** Adverse events were reported in 36/130 people assigned LSVT and 16/129 assigned NHS therapy, with none reported in controls. Most events involved vocal strain. No serious events were reported. The trial focused on speech-therapy harms and excluded people with previous vocal strain. Contact and reporting could differ by arm.

**Communication [7].** In the separate PERSPECTIVE trial, personalised remote therapy versus a waiting list showed no clear improvement on the primary eight-week PDQ-39 summary score (−2.0, 95% CI −4.0 to +0.1). Its post hoc communication domain favoured therapy (−5.3, −9.4 to −1.2). This different intervention and outcome cannot validate PD COMM’s intervals. Both questionnaires give indirect evidence about conversation. Neither a VHI total nor the communication domain establishes a fraction of successful calls. We could not verify an arm-level result linking individual telephone items to repeat requests. Neither trial establishes disease modification.

**Next test.** Check the pooled estimate, standard error, degrees of freedom, P value and confidence setting for each contrast against the aggregate analysis output. Report how many whole questionnaires and individual items were imputed by arm. For community review, define a successful call as an attempted call that reaches its intended conversational goal without a request to repeat speech. Count avoided calls, failed connections and missing follow-up separately so that making fewer calls cannot masquerade as better communication.

**Italiano** · Nell’analisi dei dati mancanti di PD COMM, i valori di P dei due confronti con il controllo sono più compatibili con intervalli al 95% che con il 99% indicato. Con un ricalcolo approssimativo al 99% il risultato resta favorevole a LSVT LOUD rispetto al controllo. Occorre verificare i risultati statistici originali.

**Español** · En el análisis de datos faltantes de PD COMM, los valores de P de las dos comparaciones con el control concuerdan mejor con intervalos del 95% que con el 99% indicado. El cálculo aproximado al 99% sigue favoreciendo a LSVT LOUD frente al control. Queda por verificar el análisis estadístico original.

## Sources and checks

1. [Sackley et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC11232530/) — BMJ 2024, DOI 10.1136/bmj-2023-078341, PMID 38986549. PMC full text, Methods (outcomes and statistical analysis), Results allocation, Table 2 VHI total and scale notes, adverse events.
2. [PD COMM appendix](https://www.bmj.com/content/bmj/386/bmj-2023-078341.full.pdf#page=21) — Same BMJ trial. Indexed PDF, Table C heading, domain mean and multiple imputation rows, adjustment and imputation footnotes. Funding and competing interests in main PDF.
3. [PD COMM report](https://www.ncbi.nlm.nih.gov/books/n/ukhta2858/pdf/#page=148) — HTA, DOI 10.3310/ADWP8001, PMID 39364774. Indexed PDF p. 148, Table 24 continuation including footnotes a and b. Same trial.
4. [PD COMM methods](https://www.ncbi.nlm.nih.gov/books/n/ukhta2858/pdf/#page=48) — Same HTA report, indexed PDF p. 48, Statistical methods, primary and secondary comparisons, two-sided tests and interval convention.
5. [PD COMM protocol](https://pmc.ncbi.nlm.nih.gov/articles/PMC7251680/) — DOI 10.1186/s13063-020-04354-7. Indexed PMC statistical analysis and sample size passages, 95% intervals and testing threshold.
6. [PD COMM registry](https://www.isrctn.com/ISRCTN12421382) — ISRCTN12421382. Indexed primary outcome and timing only. Direct page led to a holding screen. Version history and separate results tables unverified.
7. [Maas et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC11415969/) — PERSPECTIVE, NCT03963388, PMID 39309726, DOI 10.1016/j.eclinm.2024.102823. Indexed PMC summary, Methods, Findings, analysis of effectiveness and declarations of interest.

**16 December 2026 · Europe/Rome.** [Task list v1.0 at 84232e4c](https://github.com/OSRPC/open-parkinsons-research/blob/84232e4ce7026d057333bc68d3abf53588153bcd/research/tasks.json). Searched PubMed-indexed records, BMJ, NIHR, NCBI Bookshelf, Trials, PMC and ISRCTN with combinations of “PD COMM”, “ISRCTN12421382”, “VHI”, “Table C”, “Table 24”, “multiple imputation”, “0.0008”, “95%”, “99%”, “telephone”, “repeat”, “LSVT” and “PERSPECTIVE”. Used 9–16 December overlap and unrestricted searches. Indexed PDF text and protocol passages covered direct access failures. Compared both streams and updates by trial, population, measure, visit and claim. The previous ambroxol interval analysis concerns a different trial and endpoint.

16 December 2026. Targeted searches of PubMed-indexed records and journal notices for corrections, errata, retractions and expressions of concern found no material notice in accessible results. Coverage incomplete. This draft raises a question for verification. Searches included titles, DOIs or grouped PMIDs 38986549, 39364774, 39309726, 30264896, 35395953, 32639484, 34199093, 36449420, 39973479, 40587145, 30738426, 38027469, 29344405, 28469157, 38334258, 31930374, 37932720, 26046666, 11001602 and 11509307.

**Interests.** NIHR funded PD COMM and LSVT Global supplied training. The authors report neither had a role in trial design, collection, analysis, interpretation or writing and report no relevant financial relationships [2]. PERSPECTIVE investigators disclosed grants and institutional industry fees [7]. Public aggregate evidence only.
