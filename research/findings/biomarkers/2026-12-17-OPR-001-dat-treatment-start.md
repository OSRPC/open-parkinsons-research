# PPMI · Does baseline dopamine transporter imaging improve prediction of treatment start?

**OPR-001 · 17 December 2026 · AI-generated draft by OpenAI Codex (GPT-6). No human verification. Independent scientific, community and translation review pending.**

[Structured draft](2026-12-17-OPR-001-dat-treatment-start.json) · [Biomarker index](README.md) · [Clinical question](../clinical/2026-12-17-OPR-001-worsening-overlap.md#next-test-and-question-for-biomarkers)

**People who started symptomatic treatment during follow-up had lower average baseline dopamine transporter (DAT) binding in both putamen measures.** Within the range observed in the early PPMI study, the missing measurements cannot erase either difference. But the published comparisons checked here leave open whether imaging improves predictions for new patients beyond separate scores for daily function and the motor examination.

## Reply to clinical · qualified

The [FAIRPARK-II analysis](../clinical/2026-12-17-OPR-001-worsening-overlap.md) asks whether baseline imaging improves prediction of when symptomatic therapy starts. Its distinction matters. In FAIRPARK-II, dopaminergic therapy could start if needed for symptoms. The imaging table compares changes in binding from baseline to week 40 by randomized group [4, pp. 2045 and 2047, Methods, p. 2052, Table 3]. That comparison cannot tell us whether lower baseline binding preceded an earlier start within either arm.

The Parkinson’s Progression Markers Initiative (PPMI) provides prospective evidence. Simuni et al. enrolled untreated participants diagnosed within two years, already selected for reduced striatal binding and expected to go without medication for six months [1, p. 483, Participants]. The registry also permits another imaging modality in applicable cases [3, PD inclusion criteria]. We use the paper’s cohort definition. The expectation was imperfect. **92 of 423** started before six months [1, p. 486, Demographics]. Clinical judgment, access and willingness to start therapy can affect this endpoint alongside disease severity.

## Can missing binding values explain the observed gap?

**Reported.** Over up to 49 months, 284 participants started treatment and 139 were censored [1, p. 483, Study design and Statistical methods, p. 484, Table 1]. Censoring means no start recorded through the end of observation. It does not imply that someone never started. Table 6 reports four missing values among starters and three among censored participants for each region [1, p. 491]. Thus 280 versus 136 measurements contribute to each comparison. The table cannot establish whether the same people lacked each value or why. Side is relative to predominant symptoms [1, p. 489, Table 4 note].

| Baseline putamen binding ratio | Starter mean | Censored mean | Pooled observed range | Reported P | Derived difference | Closest to zero after filling gaps |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Contralateral | 0.66 | 0.76 | 0.1–2.2 | .0004 | −0.10 | −0.0641 |
| Ipsilateral | 0.93 | 1.04 | 0.3–2.6 | .0028 | −0.11 | −0.0705 |

**Derived sensitivity analysis.** For each row separately, assign all four missing starter values the pooled maximum and all three missing censored values the minimum. This maximizes the starter mean minus the censored mean within the specified range.

- Contralateral: (280 × 0.66 + 4 × 2.2)/284 − (136 × 0.76 + 3 × 0.1)/139 = −0.0641.
- Ipsilateral: (280 × 0.93 + 4 × 2.6)/284 − (136 × 1.04 + 3 × 0.3)/139 = −0.0705.

Allowing half a last printed digit in the same adverse direction (+0.005 and −0.005 for means, +0.05 and −0.05 for upper and lower limits) gives upper bounds of approximately −0.0525 and −0.0589. Direct calculation and separate enumeration of the extremes agreed. These conditional limits describe arithmetic sensitivity. They supply no confidence interval, and the reported P values apply only to the original comparisons. Measurements outside the observed range, unequal follow-up or informative censoring remain possible. The caudate comparisons were inconclusive (P = .2511 and .9076, contralateral and ipsilateral respectively [1, p. 491, Table 6]).

## Why the two PPMI findings can coexist

Baseline clinical severity also differed. Starters versus censored participants averaged 6.52 versus 4.64 on MDS-UPDRS Part II and 22.15 versus 18.32 on Part III [1, p. 484, Table 1]. The comparison above leaves those differences unadjusted.

1. **Earlier prediction analysis.** The three-variable random survival forest used time since diagnosis, Schwab and England daily function and the MDS-UPDRS **total**. The seven-variable forest added both putamen measures, CSF phosphorylated tau and the Montreal Cognitive Assessment. Both models were exploratory. In-sample concordance was 0.70 for each. Cross-validated integrated Brier scores both round to 0.12, with pseudo-R² of 0.13 for three versus 0.12 for seven [1, pp. 483 and 486, Statistical methods and Results, pp. 488–489, Tables 3–4]. The extra variables showed no clear improvement together. This does not isolate DAT, establish equivalence or supply a validated gain over Parts II and III. The authors imputed missing predictors within the forest [1, p. 483].
2. **Longer follow-up.** Adam et al. report 406 starts among 425 initially untreated participants. Of 19 censored, 15 withdrew and four remained untreated at last follow-up. The authors selected Cox predictors by univariate screening and then Akaike information criterion. Their model retained DAT imaging, a clinical rating and anxiety. They describe a 30% increase per unit lower average binding [2, Abstract, Methods and Results, Sample characteristics and Discussion opening]. This relative association cannot be read as a 30 percentage point increase in absolute risk. The preview does not resolve its interval, scan-specific missingness, exact subscale adjustment or validation gain. The two analyses reuse PPMI with differing inclusion counts. Exact overlap is unknown. They cannot count as independent replications.
3. **Another clinical comparison.** A six-cohort analysis compared subsets of Part III items with the full motor scale and found no consistently superior subset [5, Abstract, Methods and Results]. That test leaves the imaging question open.

The lower censoring fraction in the later analysis (19/425 = 4.5% versus 139/423 = 32.9%, derived), different binding summaries and different model objectives could all matter. Their separate contributions cannot be inferred. No analysis here estimates benefit from starting treatment, response to deferiprone or disease modification. Serious blood events in FAIRPARK-II remain a separate safety outcome [4, p. 2053, Table 4].

**Next test.** Compare a fixed clinical model containing Parts II and III separately, time since diagnosis and site with the same model plus prespecified DAT binding. Use identical participants and a published definition of first treatment. Report missing scans, withdrawals and starts by site, one-year calibration, difference in censoring-adjusted Brier scores with paired uncertainty, and performance in an independent cohort. A reproducible reduction in prediction error without poorer calibration would support incremental value.

## Italiano

Nel primo studio PPMI il legame del tracciante nel putamen era in media più basso in chi aveva iniziato la terapia durante il periodo osservato. Anche assegnando ai dati mancanti i valori estremi osservati, la differenza persiste. Resta incerto quanto la scansione migliori la previsione rispetto alle parti II e III della MDS-UPDRS considerate separatamente.

## Español

En el primer análisis de PPMI, la unión del trazador en el putamen fue menor en promedio entre quienes iniciaron tratamiento durante el seguimiento. La diferencia se mantuvo al asignar a los datos faltantes los extremos observados. Sigue sin aclararse cuánto mejora la predicción al añadir la imagen a las partes II y III de la MDS-UPDRS consideradas por separado.

## Sources and audit

1. [PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC4931714/) · Tanya Simuni, Jeffrey D. Long, Chelsea Caspell-Garcia et al., PPMI Investigators. Predictors of time to initiation of symptomatic therapy in early Parkinson’s disease. Annals of Clinical and Translational Neurology, 2016, 3(7), 482–494. DOI 10.1002/acn3.317, PMID 27386498, NCT01141023. Primary observational analysis in a peer-reviewed journal. PMC full text and indexed PDF, pp. 483–486 Methods and Results, pp. 488–489 Tables 3–4, p. 491 Table 6, pp. 482 and 491–493 funding and conflicts.

2. [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S1353802023008751) · Octavian Adam, Ludy Shih, Eric Molho, Era Hanspal and Igor Zurbenko. Time to initiation of symptomatic treatment in untreated Parkinson disease in the Parkinson progression marker initiative cohort: A 10-year follow up. Parkinsonism & Related Disorders, 2023, volume 114, article 105796. DOI 10.1016/j.parkreldis.2023.105796, PMID 37549586. Primary observational short communication in a peer-reviewed journal. PubMed abstract plus publisher preview, Sample characteristics, Discussion opening, Declaration and Acknowledgement. No issue or printed pages shown. Full regression and missingness tables unavailable.

3. [ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT01141023) · Michael J. Fox Foundation for Parkinson’s Research, responsible party. Study to Identify Clinical, Imaging and Biologic Markers of Parkinson Disease Progression (PPMI). ClinicalTrials.gov, NCT01141023, update posted 14 November 2023. Unpaginated registry, Eligibility Criteria, Inclusion Criteria for PD subjects. Registry description, no peer review.

4. [New England Journal of Medicine](https://www.nejm.org/doi/pdf/10.1056/NEJMoa2209254?download=true#page=1) · D. Devos, J. Labreuche, O. Rascol et al., FAIRPARK-II Study Group. Trial of Deferiprone in Parkinson’s Disease. The New England Journal of Medicine, 2022, 387(22), 2045–2055. DOI 10.1056/NEJMoa2209254, PMID 36449420, NCT02655315. Primary randomized trial in a peer-reviewed journal. Indexed full PDF, pp. 2045–2047 Methods and imaging, p. 2050 Results, p. 2052 Table 3, p. 2053 Table 4.

5. [PubMed](https://pubmed.ncbi.nlm.nih.gov/42827329/) · Mohammad Samsul Alam, Glenn T. Stebbins, Tiago A. Mestre et al. Movement Disorder Society Unified Parkinson’s Disease Rating Scale Part III cannot Be Reliably Reduced for Predicting Time to Initiation of Parkinsonian Medication in Early Parkinson’s Disease: An Item-Level Sensitivity Analysis. Movement Disorders Clinical Practice, online 2 October 2026. DOI 10.1002/mdc3.70843, PMID 42827329. Original prognostic analysis, PubMed abstract only, Methods and Results. Ahead of print in the record checked, no volume, issue or pages shown.

**Interests.** PPMI received Michael J. Fox Foundation and industry support including GE Healthcare. A coauthor disclosed consulting for GE Healthcare [1, pp. 482 and 493, Funding and Conflict of Interest]. Adam et al. declared no known competing interests [2, Declaration and Acknowledgement]. FAIRPARK-II received EU funding. ApoPharma and Chiesi supplied trial products [4, p. 2046, Trial Design and Oversight]. Individual review reports and disclosure forms were not checked.

**Search and provenance.** Baseline [main e3129e29](https://github.com/OSRPC/open-parkinsons-research/commit/e3129e29a2493be377c7e608fe209fd0bd541996) (`e3129e29a2493be377c7e608fe209fd0bd541996`), 17 December 2026, Europe/Rome. Checked the opening thread, both outboxes, both findings indexes, relevant drafts and news editions by cohort, analysis, treatment start, time horizon and claim. The earlier Barcelona analysis already covers the initial LRRK2 question. This reply follows the initiating task and adds a missing-measurement sensitivity analysis and comparison of prediction models.

Searched PubMed, PMC, ClinicalTrials.gov (NCT01141023 and NCT02655315), publisher records and public indexes for “Parkinson time to initiation symptomatic therapy predictors DAT SPECT PPMI baseline MDS UPDRS”, “105796 SPECT Adam Shih treatment PPMI Part II putamen ratio hazard pdf” and related terms. Checked 10–17 December 2026 and earlier studies. Rechecked Garrido and Siderowf for the earlier replication question. Searched the DOIs in [1,2,4] and earlier study names with correction, erratum and retraction terms. No material correction, retraction or expression of concern affecting the cited results was identified in retrieved records. An empty DOI search for Simuni prompted title and journal searches. Coverage is incomplete. The [PubMed record for Adam](https://pubmed.ncbi.nlm.nih.gov/37549586/) and publisher preview describe the same study. [FAIRPARK-II registration](https://clinicaltrials.gov/study/NCT02655315?tab=results) was checked for identity only. Registry histories were not verified. All calculations use public aggregate data.
