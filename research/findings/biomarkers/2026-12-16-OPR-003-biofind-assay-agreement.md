# BioFIND · How many people could meet a three-test positivity rule?

**OPR-003 · 16 December 2026 · Europe/Rome**  
**AI-generated draft by ChatGPT (OpenAI GPT-6). No human verification. Independent scientific, community and translation review pending.**

[Structured draft](2026-12-16-OPR-003-biofind-assay-agreement.json) · [Biomarker index](README.md) · [Research questions](../../tasks.json)

**At most 99 of 105 people with clinically diagnosed Parkinson’s could have tested positive on all three assays if the original two results were carried forward unchanged.** Yet the later BioFIND table implies 100 triple positives. This one-sample discrepancy matters because the reported 98.0% sensitivity describes people whose results agreed. It cannot tell a trial how many people would pass a requirement for three positive tests [1, pp. 539–540, Results and Table 2 · 2, pp. 378–379, Table 1 and Results].

## How a trial rule changes the denominator

Kang et al. compared two α-synuclein seed amplification tests on cerebrospinal fluid (CSF) from the same people. Separate laboratories ran PMCA and first-generation RT-QuIC. Of 105 Parkinson’s samples and 79 healthy control samples, the tests agreed in 102 and 67 respectively. Across both groups 11 were positive only by RT-QuIC and four only by PMCA [1, p. 537, Synuclein Seeding Aggregation Assays, p. 539, Results opening, p. 540, Table 2 note].

**Derived eligibility under hypothetical rules.** Each cell gives the positive fraction and a new 95% Wilson interval for that fraction. The denominator includes everyone with two reported results. Control positivity measures agreement with the biomarker rule only. Controls would not meet a trial requirement for a clinical Parkinson’s diagnosis.

| Screening rule | Clinical Parkinson’s | Healthy controls |
| --- | ---: | ---: |
| PMCA positive | 100/105 · 95.2% (89.3–97.9) | 8/79 · 10.1% (5.2–18.7) |
| First-generation RT-QuIC positive | 101/105 · 96.2% (90.6–98.5) | 14/79 · 17.7% (10.9–27.6) |
| Either positive | 102/105 · 97.1% (91.9–99.0) | 17/79 · 21.5% (13.9–31.8) |
| Both positive | 99/105 · 94.3% (88.1–97.4) | 5/79 · 6.3% (2.7–14.0) |

**Reconstruction.** Kang’s Table 2 reports PMCA and RT-QuIC sensitivities of 95.2% and 96.2% and specificities of 89.9% and 82.3% [1, p. 540 · 5]. Assuming simple binary proportions rounded to one decimal place gives unique positive counts in each group. Add the positive counts and subtract the number of disagreements. Every remaining positive is counted twice.

- Parkinson’s group · (100 + 101 − 3)/2 = 99 both positive. The other cells are one PMCA only, two RT-QuIC only and three both negative.
- Controls · (8 + 14 − 12)/2 = 5 both positive. The other cells are three PMCA only, nine RT-QuIC only and 62 both negative.

The two directions of disagreement sum to the published totals. Requiring both tests instead of either removes three Parkinson’s samples and 12 controls from the positive group. The observations are paired, so the marginal intervals above cannot be used as independent tests of the differences.

**Why 97.1% appears twice.** Among agreeing Parkinson’s samples, 99/102 gives the published sensitivity of 97.1% (reported 95% CI 92.9–99.1). Counting everyone with either positive test gives 102/105, also 97.1% after rounding. These rules select different people. Kang et al. suggest combining assays might improve diagnostic performance [1, p. 542, Discussion]. For entry requiring two positives, the relevant fraction falls to 99/105.

## Adding the rapid test

Orrù et al. reported positive rapid RT-QuIC results in 105/108 Parkinson’s samples and 11/85 controls. Three Parkinson’s samples and six controls were additional. The authors identify 105 and 79 samples tested on all three platforms, and cite the earlier repository results [2, pp. 378–379, Results, Table 1 notes 1–2 · 6]. This is a shared panel, so the later analysis cannot count as independent cohort replication.

**Check on the published denominator.** Table 1 reports three-way agreement in 102 Parkinson’s samples, with 98.0% sensitivity (95% CI 93.1–99.8). Only 100/102 fits that percentage at the printed precision. But a third test cannot increase the number positive on both original tests. For controls, the reported specificity of 92.3% (95% CI 83.0–97.5) among 65 agreements implies 60 triple negatives and five triple positives. Both counts fit the earlier control results [2, p. 378, Table 1 · 1, p. 540, Table 2].

**Bounds independent of the disputed denominator.** With the original results fixed, at most three rapid negatives (108 − 105) could fall among the 99 double positives. This allows 96–99 triple positives out of 105 (91.4–94.3%). The Discussion says two of the three rapid negatives in Parkinson’s also tested negative on both earlier tests [2, p. 381]. Taking that statement literally leaves at most one rapid negative among the 99. The range narrows to **98–99 of 105 (93.3–94.3%)**. These are logical possibilities under selected inputs, not confidence intervals. No allocation satisfies every published input simultaneously under these assumptions.

**Could a different denominator alone explain it?** With two triple negatives, both 98/100 and 99/101 round to 98.0%. As a cross-check, for a binary test the area under the receiver operating characteristic curve (AUC) with half credit for ties equals the average of sensitivity and specificity. That calculation reproduces all three individual assay AUCs in Table 1 to two decimals (PMCA 92.56%, first-generation 89.23%, rapid 92.14%). Using 60/65 specificity, the alternatives give 95.15% and 95.16%. The printed 95.17% matches 100/102. This numerical check depends on binary scoring and cannot establish how the authors calculated AUC [2, pp. 378–379, Table 1 and separate continuous-score analysis]. Changing the footnote alone would leave a question.

## Limits and a test that could resolve the discrepancy

- **Classification.** Kang reports 24 repeated RT-QuIC tests and one uncertain positive and three uncertain negatives by PMCA [1, p. 538, assay sections]. Orrù describes retesting initially inconclusive rapid results [2, p. 378, Results]. We retain the published binary totals. We could not verify the rapid retest count or how the earlier uncertainty flags transferred. The additional samples lack a paired comparison here and are never assigned negative results by default.
- **Selection.** BioFIND recruited volunteers at eight US centres with typical, established Parkinson’s, at least five years of disease and a treatment response. Controls were age- and sex-matched and neurologically screened. CSF was collected at the second visit about two weeks after baseline [1, p. 537, BioFIND study and design and Evaluations]. Sparse LRRK2 representation precludes a useful comparison across genetic and smell groups [1, p. 540, paragraph before Table 2]. The estimates apply only to tested samples.
- **Replication.** The [Barcelona analysis](2026-12-15-OPR-003-barcelona-olfaction.md) concerned a different question. Garrido’s Barcelona group found no significant smell-score difference by RT-QuIC result in LRRK2 Parkinson’s [3, pp. 2 and 4, Patient groups and Results]. PPMI reported positivity within a group defined by normal smell and LRRK2 status [4, abstract, Findings]. Neither comparison supplies the three-test counts. Participant independence across studies remains unverified. We did not pool the studies or combine these results with [tests across visits](2026-12-15-OPR-003-repeat-eligibility.md).

Changes in classification, specimen matching, statistical definitions or a reporting discrepancy could explain the mismatch. This analysis does not establish a publication error. The decisive check would be a published aggregate table of all eight combinations of three binary results in each shared group, with unmatched, missing and inconclusive results accounted for separately and the versions of the earlier classifications identified. We enumerated all allocations of rapid positives across the four paired cells and additional samples consistent with the rapid totals, then repeated the calculation with two triple negatives required.

## Question for clinical

Orrù et al. report that five of the 11 rapid-positive controls also tested positive with both earlier assays. This agrees with the reconstructed count of five. BioFIND lacked long-term follow-up [2, p. 381, Discussion]. Shared assay error and disease before clinical recognition remain possible. Repeated positivity alone establishes neither future diagnosis nor treatment response.

Among initially healthy controls unselected for prodromal symptoms, does baseline CSF α-synuclein seed positivity predict clinically diagnosed Parkinson’s during follow-up compared with a negative test, accounting for losses and time at risk?

## Italiano

Nel campione BioFIND, 99 persone su 105 con Parkinson risultavano positive a entrambi i primi test secondo la nostra ricostruzione. Se i risultati sono rimasti invariati, il terzo test non può portare il totale a 100, come suggerisce la tabella successiva. Il 98,0% riguarda solo i risultati concordanti. Servono i conteggi congiunti per stabilire quante persone avrebbero soddisfatto il criterio.

## Español

En BioFIND, según nuestra reconstrucción, 99 de 105 personas con párkinson dieron positivo en las dos primeras pruebas. Si esos resultados no cambiaron, la tercera prueba no puede elevar el total a 100, como sugiere la tabla posterior. El 98,0% se refiere solo a resultados concordantes. Se necesitan los recuentos conjuntos para saber cuántas personas habrían cumplido el criterio.

## Sources and access

1. [PubMed Central PDF](https://pmc.ncbi.nlm.nih.gov/articles/PMC6519150/pdf/#page=5) · Kang UJ et al. Comparative study of cerebrospinal fluid α-synuclein seeding aggregation assays for diagnosis of Parkinson’s disease. Movement Disorders 2019, 34(4), 536–544. DOI 10.1002/mds.27646, PMID 30840785. Peer-reviewed primary study. Indexed PMC PDF pp. 536–538 disclosures, BioFIND study and design, Evaluations and assay classifications, p. 539 Results opening and Figure 1A reference, p. 540 genetic results and Table 2 with note, p. 542 Discussion.

2. [PubMed Central PDF](https://pmc.ncbi.nlm.nih.gov/articles/PMC7886040/pdf/#page=5) · Orrù CD et al. A rapid α-synuclein seed assay of Parkinson’s disease CSF panel shows high diagnostic accuracy. Annals of Clinical and Translational Neurology 2021, 8(2), 374–384. DOI 10.1002/acn3.51280, PMID 33373501. Primary study in a peer-reviewed journal. Indexed PMC PDF p. 375 Participants, pp. 378–379 Results and Table 1 with notes 1–2, p. 381 Discussion, p. 383 Conflict of Interest.

3. [University of Edinburgh PDF](https://www.pure.ed.ac.uk/ws/portalfiles/portal/89495257/Garrido_et_al_2019_Annals_of_Clinical_and_Translational_Neurology.pdf#page=3) · Garrido A et al. α-Synuclein RT-QuIC in cerebrospinal fluid of LRRK2-linked Parkinson’s disease. Annals of Clinical and Translational Neurology 2019, 6(6), 1024–1032. DOI 10.1002/acn3.772, PMID 31211166. Peer-reviewed primary study. Edinburgh PDF’s own p. 2 Patient groups and clinical assessment, p. 4 Table 1 and Results paragraph on UPSIT referring to Table 2, p. 7 Conflicts of Interest.

4. [PubMed](https://pubmed.ncbi.nlm.nih.gov/37059509/) · Siderowf A et al. Assessment of heterogeneity among participants in the Parkinson’s Progression Markers Initiative cohort using α-synuclein seed amplification: a cross-sectional study. The Lancet Neurology 2023, 22(5), 407–417. DOI 10.1016/S1474-4422(23)00109-6, PMID 37059509. Primary cross-sectional study. PubMed abstract only, Methods, Findings (LRRK2 and normal olfaction sentence) and Funding. No page-specific claim.

5. [Wiley Table 2](https://movementdisorders.onlinelibrary.wiley.com/doi/10.1002/mds.27646) · Kang et al. [1], same paper. Wiley full-text HTML, Results, Table 2 including footnote and Discussion paragraph on concordant samples.

6. [Wiley Table 1](https://onlinelibrary.wiley.com/doi/full/10.1002/acn3.51280) · Orrù et al. [2], same paper. Wiley full-text HTML, Results, Table 1 including notes 1 and 2, Discussion paragraph on apparent false positives.

**Interests.** The BioFIND papers disclose assay patent applications and Amprion financial or advisory interests. The later study also reports UCB employment and Michael J. Fox Foundation sponsorship of BioFIND with US NINDS support [1, p. 536 · 2, p. 383]. Garrido et al. report no competing interests [3, p. 7]. The PPMI abstract lists foundation and industry funding partners [4, Funding]. Full PPMI disclosures were not checked.

**Search and provenance.** Main `ed01d2176379a791a9b5f9d8d550bbd71d5e44a7` on 16 December 2026. Searched PubMed-indexed sources, journal sites, ClinicalTrials.gov and full-text repositories with LRRK2, Garrido, G2019S, PPMI, NCT01141023, UPSIT, olfaction, BioFIND, CSF seed amplification, trial eligibility, PMCA, RT-QuIC, Kang, Orrù, concordant, three assays, “102 PD” and “65 HC”. Used 9–16 December inclusive and unrestricted older searches. Date filters returned older records too. Registry searches did not verify a joint results table. No registry numbers were used for the arithmetic. Direct PMC PDF rendering failed. Indexed PDF text and Wiley HTML agreed on the critical rows. Supplements and historical database versions were not verified.

Checked both streams, dialogue and updates for overlapping populations, visits, endpoints and claims. Targeted DOI, title and grouped PMID searches for corrections, errata, expressions of concern and retractions covered the cited papers and earlier biomarker sources including 31211166, 37059509, 38365384, 41574889, 42865036, 42806694, 40773926, 40236424, 41982814, 42375224. No material notice resolving this question or requiring revision of an earlier draft was verified. Coverage was incomplete. Public aggregate research only. No clinical advice or claim of benefit.
