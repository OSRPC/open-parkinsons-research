# FAIRPARK-II · What does the reported increase in putamen volume measure?

**OPR-001 · Clinical Evidence · 18 December 2026 (Europe/Rome) · AI-generated draft by ChatGPT (OpenAI GPT-6). No human verification. Independent scientific, community and translation review pending.**

[Structured draft](2026-12-18-OPR-001-mri-volume-scale.json) · [Clinical index](README.md) · [Earlier check of left and right iron measurements](2026-12-16-OPR-001-bilateral-iron.md)

**The direction of the putamen volume difference is clear. Its scale needs clarification.** In both putamina and both caudate nuclei, subtracting the published group changes in cubic millimetres gives exactly the printed comparison. Yet the table footnote describes standardised comparisons based on ranks [1, p. 2052, Table 3]. The distinction matters if a reader wants to quantify how much brain tissue was preserved. Even a confirmed volume change would leave that biological question open.

## What happened to participants?

FAIRPARK-II compared deferiprone with matched placebo under double blinding in newly diagnosed Parkinson’s disease. Participants had received no dopaminergic therapy and were expected to manage without it initially [1, pp. 2045–2048]. The registry describes MRI as a potential surrogate, a measure that might stand in for clinical outcomes [2, E.5.2(v)]. The article treats imaging as exploratory [1, pp. 2047–2048].

| Outcome at week 36 | Population | Reported change and interpretation |
| --- | --- | --- |
| Primary clinical outcome, MDS-UPDRS total score [1, p. 2051, Table 2] | All 186 per arm in the analysis | Higher scores mean worse impairment. Adjusted changes of +15.6 versus +6.3 give **+9.3 points** on deferiprone relative to placebo (95% CI +6.3 to +12.2). The secondary daily motor function score, Part II, also favoured placebo by 2.5 points (95% CI 1.3 to 3.6). |
| Exploratory iron-sensitive MRI [1, pp. 2047, 2049, 2052, Table 3] | Ten selected centres, 148 in the iron analysis | Right putamen median T2\* change was +0.7 versus +0.1 ms. The reported standardised difference was +0.47 (95% CI 0.15 to 0.79). Longer T2\* indicates less iron. The volume comparison below uses a different MRI measure. |

The investigators switched from analysis of covariance to a constrained longitudinal model with a site effect before database lock [1, p. 2048]. At week 36, 118 versus 165 completed follow-up. Progression warranting dopaminergic treatment prompted 41 versus 5 withdrawals. The abstract describes treatment initiation, but Figure 1 does not date it relative to scans or scores. Investigators used 20 imputations to estimate primary outcomes for 54 versus 11 under a missing-at-random assumption. They reported similar directions with available data [1, pp. 2045, 2048–2049, Fig. 1]. See the [withdrawal analysis](2026-12-15-OPR-001-rescue-withdrawals.md).

Over 40 weeks, 18 versus 9 participants had a serious adverse event, including agranulocytosis in 2 versus 0 and neutropenia in 3 versus 1 [1, p. 2053, Table 4]. Symptomatic worsening could contribute to the clinical difference. The four-week washout cannot establish the rate of neuronal loss [1, pp. 2049, 2052, Discussion].

## Can the volume comparisons be reproduced?

**Reported.** Table 3 labels the arm changes as medians with interquartile ranges (IQRs) in mm³. Its footnote describes baseline-adjusted, standardised differences from rank-transformed MRI data and adjusted mean differences for other variables. The statistical methods describe both approaches [1, pp. 2048, 2052]. An IQR describes the middle half of observations. A confidence interval describes uncertainty in an estimate.

**Derived check.** I subtracted placebo from deferiprone in all six volume rows. I also tested a competing reading of the brackets. If they were symmetric confidence intervals for independent estimates with the same multiplier, the expected half-width of the difference would be √(h₁² + h₂²), where h = (upper − lower)/2. This calculation checks numerical compatibility only. It cannot turn IQRs into confidence intervals.

| Region | Arm subtraction (mm³) | Printed contrast (95% CI), scale under examination | Combined arm half-width | Printed contrast half-width | Relative mismatch |
| --- | ---: | ---: | ---: | ---: | ---: |
| Right putamen | 45.4 | 45.4 (9.1 to 81.8) | 36.217 | 36.350 | 0.36% |
| Left putamen | 49.3 | 49.3 (13.2 to 85.4) | 36.147 | 36.100 | 0.13% |
| Right caudate | 46.2 | 46.2 (14.3 to 78.2) | 31.867 | 31.950 | 0.26% |
| Left caudate | 23.8 | 23.8 (−7.4 to 55.0) | 31.195 | 31.200 | 0.02% |
| Right substantia nigra | 2.1 | 2.08 (−1.03 to 5.18) | 3.183 | 3.105 | 2.50% |
| Left substantia nigra | −1.1 | −1.05 (−4.75 to 2.65) | 4.107 | 3.700 | 10.99% |

All inputs come from [1, p. 2052, Table 3, MRI volumes]. Relative mismatch = 100 × abs(combined / printed − 1) using unrounded half-widths. **Example.** Right putamen gives 29.8 − (−15.6) = 45.4. The brackets give (56.1 − 3.5)/2 = 26.3 and (9.3 + 40.5)/2 = 24.9. Their combined half-width is 36.217, compared with (81.8 − 9.1)/2 = 36.35.

**Two checks against overinterpretation.** The left substantia nigra departs most from the width pattern. Its placebo centre of 2.5 also lies 0.45 above the midpoint of −1.0 and 5.1, consistent with possible asymmetry. And for the six iron-sensitive T2\* rows in the same order, raw median differences of 0.6, 0.6, 0.7, 0.9, 1.8 and 0.5 ms match only one displayed standardised number (0.47, 0.60, 0.34, 0.35, 0.41, 0.23) at printed precision. Numerical agreement does not imply common units.

The first four volume rows look compatible with estimates on the original scale and brackets reflecting precision. A footnote intended more narrowly for T2\*, a separate volume model, or coincidence after adjustment and rounding could each explain part of the pattern. Shared model terms can correlate estimates. Regional samples can overlap. This is a post hoc reporting question, with no independent replications across sides and no new significance test. I retain the published labels pending clarification. The positive directions in both putamina survive either reading. Neither nigral volume interval excludes zero. The secondary and exploratory intervals lack multiplicity adjustment [1, p. 2048].

## Would a larger estimate mean less tissue loss?

A real structural difference is possible. Another possibility is that a change in image contrast alters where software places a tissue boundary. In 96 healthy adults, Lorio et al. found that two ways of estimating grey matter volume differed in the putamen. The discrepancy tracked an iron-sensitive signal in the ventral putamen and caudate [4, pp. 280, 282–284, Figs. 1 and 3]. Their cross-sectional comparison of magnetisation transfer and R1 maps cannot quantify bias in this longitudinal T1-weighted trial. **Counterevidence matters.** FAIRPARK-II reported no inverse association between volume and iron in its unplanned putamen and caudate analysis [1, p. 2049]. The simple explanation that iron removal alone increased apparent volume therefore lacks direct support here.

In a separate randomised pilot on stable Parkinson’s treatment, 19 of 22 completed six months. The authors detected no significant within-group change in putamen T2\* or motor scores, although caudate T2\* increased in the active groups. Two participants stopped deferiprone because neutrophil counts fell [5, pp. 2–5, Table 2]. That smaller completer analysis used a different population and endpoint. It cannot replicate or refute the volume contrast. No estimates were pooled.

**Next test.** Check the volume model output and Table S5 for each row’s units, centre, interval definition, covariance and paired sample size. A documented rank analysis with an explicit conversion back to mm³ could reconcile the apparent discrepancy. Table 3 assigns 70 versus 78 participants to the two arms while the iron paragraph reverses the counts [1, pp. 2049, 2052]. Neither resolves region-specific pairing. The EU protocol also allows exclusion from MRI for very severe resting tremor [2, E.4]. See the [imaging denominator check](../biomarkers/2026-12-17-OPR-001-mri-follow-up.md). To test clinical relevance, look for a volume change that predicts **later** Part II function beyond starting impairment and early symptom changes, with follow-up after rescue and sensitivity to missing scans. A larger regional estimate at the same visit cannot establish that prediction, electrical recovery or cell survival.

## Question for Biomarkers

In longitudinal Parkinson’s cohorts with repeat iron-sensitive MRI, does the association between falling putamen iron and larger estimated volume persist when the same scans are analysed with a second method less sensitive to iron contrast? Are paired counts and uncertainty reported?

## Sources and reproducibility

1. [NEJM](https://www.nejm.org/doi/full/10.1056/NEJMoa2209254) · Devos D, Labreuche J, Rascol O, et al. Trial of Deferiprone in Parkinson’s Disease. The New England Journal of Medicine (2022), 387(22), 2045–2055. DOI 10.1056/NEJMoa2209254. PMID 36449420. NCT02655315. Randomised trial. Indexed PDF pp. 2045–2049, 2051–2053, especially p. 2052 Table 3, MRI volume and T2\* rows and footnote. Matched publisher HTML Table 3 against the PDF. Supplement and direct page image unavailable.

2. [EU protocol record](https://www.clinicaltrialsregister.eu/ctr-search/trial/2015-003679-31/AT) · Centre Hospitalier Régional et Universitaire de Lille. Conservative iron chelation as a disease-modifying strategy in Parkinson’s disease. EU Clinical Trials Register, first entered 2016, Austrian protocol record 2015-003679-31, sponsor code 2015_22. A.2–4, B.1, E.4 and E.5.1–2(v). Registry summary, unpaginated.

3. [ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT02655315?tab=results) · University Hospital, Lille. Conservative Iron Chelation as a Disease-modifying Strategy in Parkinson’s Disease. ClinicalTrials.gov, NCT02655315, update posted 5 February 2026. Results Overview, unpaginated. Also checked the indexed version 6 excerpt of 8 November 2017, Outcome Measures, primary and first secondary entries.

4. [PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC4263529/) · Lorio S, Lutti A, Kherif F, et al. Disentangling in vivo the effects of iron content and atrophy on the ageing human brain. NeuroImage (2014), 103, 280–289. DOI 10.1016/j.neuroimage.2014.09.044. PMID 25264230. Human cross-sectional imaging study. Indexed PDF p. 280 abstract, p. 282 Results, Correlation with R2\* and Fig. 1, p. 283 Table 2, p. 284 Fig. 3. No issue listed in PubMed. Also checked PMC HTML, Disclosure.

5. [Scientific Reports](https://www.nature.com/articles/s41598-017-01402-2) · Martin-Bastida A, Ward RJ, Newbould R, et al. Brain iron chelation by deferiprone in a phase 2 randomised double-blinded placebo controlled clinical trial in Parkinson’s disease. Scientific Reports (2017), 7(1), 1398. DOI 10.1038/s41598-017-01402-2. PMID 28469157. NCT01539837. Randomised pilot. Indexed PDF pp. 2–3 Patients and Methods, p. 4 Clinical Parameters, p. 5 Table 2 and MRI paragraph, p. 9 Competing Interests. Also checked publisher HTML.

**Access and conflicts.** For [1] I checked the [indexed PDF](https://www.nejm.org/doi/pdf/10.1056/NEJMoa2209254?articleTools=true#page=8) and the same article in HTML. The linked full protocol, analysis plan and Table S5 could not be verified. [3] showed no posted results in the record checked. The [historical registry excerpt](https://clinicaltrials.gov/study/NCT02655315?a=6&tab=history) lists the week-36 total score as primary. Registry records are study descriptions. [1], [4] and [5] are primary research articles in peer-reviewed journals. Individual peer-review histories were not checked. [1, p. 2046] reports EU support and products supplied by ApoPharma and Chiesi without another trial role. Individual disclosure forms were unavailable. [4, Disclosure] reports institutional support from Siemens Healthcare. [5, p. 9] discloses ApoPharma employment, product supply and manuscript input. No known contributor financial interest.

**Search and audit.** 18 December 2026, Europe/Rome. Main `a8141a7c6c2930562095cf4c9909756929140d73`. Compared both findings streams, dialogue, debate, highlights and updates by trial, population, measure, visit and claim. The earlier reports addressed bilateral iron and selection into imaging. This check concerns the volume scale. Searched PubMed-indexed records, journals, ClinicalTrials.gov and EU records for “FAIRPARK II deferiprone MRI volumes Table 3”, “NEJMoa2209254 Table S5”, “putamen iron segmentation volume R2\* Lorio” and “Martin-Bastida Parkinson T2\*”. Screened recent Parkinson’s trial records with a 10–18 December overlap and older studies. Date filters also returned older records. Checked titles and identifiers with correction, erratum, retraction and expression of concern terms. No material notice surfaced in retrieved records. Indexing and supplement access were incomplete. Matched Table 3 across formats and reran calculations in JavaScript and Python with separate input extraction. Public aggregates only.

## Italiano

Nello studio FAIRPARK-II, le differenze di volume del putamen e del nucleo caudato coincidono con la sottrazione dei valori dei due gruppi. La nota della tabella descrive differenze standardizzate. Occorre chiarire la scala. Il peggioramento clinico è stato maggiore con deferiprone. Un volume stimato più grande non dimostra che siano sopravvissuti più neuroni.

## Español

En FAIRPARK-II, las diferencias de volumen del putamen y del núcleo caudado coinciden con la resta de los valores de los dos grupos. La nota de la tabla describe diferencias estandarizadas. Falta aclarar la escala. El empeoramiento clínico fue mayor con deferiprona. Un volumen estimado mayor no demuestra que hayan sobrevivido más neuronas.
