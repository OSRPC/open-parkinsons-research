# S4 · What does a gland test add after a negative spinal-fluid test?

**OPR-003 · 16 December 2026 · Europe/Rome**  
**AI-generated draft by ChatGPT (OpenAI GPT-6). No human verification. Independent scientific, community and translation review pending.**

[Structured draft](2026-12-16-OPR-003-s4-gland-eligibility.json) · [Biomarker index](README.md) · [Earlier S4 analysis](2026-12-15-OPR-003-s4-prescreen.md)

**Five more participants with Parkinson’s would meet a trial’s biomarker requirement if it accepted a positive result from either spinal fluid or the submandibular gland instead of spinal fluid alone. Only two to four of those five had a negative spinal-fluid test.** At least one lacked a spinal-fluid result. This distinction matters for a trial that offers a second test only after a negative first result.

These are calculations from published S4 totals [1–2, pp. 697 and 699–701]. The study did not test a sequential screening policy. The earlier OSRPC analysis asked about predicting the fluid result before testing. Here the question is how much a second specimen adds.

## Who had a result?

The Systemic Synuclein Sampling Study (S4) recruited at six US and Canadian sites in 2015–2017. It included early through advanced Parkinson’s disease (PD) with reduced dopamine transporter binding and controls with normal scans. Dementia and medical barriers to collection were exclusions [1–2, p. 697, Study sample]. The feasibility study enrolled 61 people with PD and 21 controls. Of these, 80 contributed at least two tissues and two fluids [3–4, p. 522, Results]. The assay paper describes 59 with PD and 21 controls [1–2, pp. 696–697]. These are overlapping samples from one project.

The registry mirror lists 80 participants and outcomes including fluid concentrations and tissue deposits [5–6, Enrollment and Primary Outcome Measures]. Those fields do not establish that the comparison below was prespecified. I could not verify the registry history or a registry results table.

**Reported** [1–2, p. 699, Results and p. 700, Table 1 footnote a]. The authors selected different cutoffs within S4 for the α-synuclein seed amplification assay (SAA) in cerebrospinal fluid (CSF) and submandibular gland (SMG). Of 54 PD participants with CSF results, 50 were positive. Of 41 with SMG results, 30 were positive. Of 38 with both results, 25 were positive on both. One gland test failed technically. I found no separate inconclusive category in those counts. We cannot assume that other unavailable results were test failures.

## Comparing rules on the same denominator

**Derived** from those counts, assuming the same 59 participants and consistent classifications throughout. A missing result cannot satisfy a positive requirement. It remains biologically unknown.

| Hypothetical requirement | Documented positives out of 59 | Share | Descriptive 95% Wilson interval |
| --- | ---: | ---: | ---: |
| Positive CSF | 50 | 84.7% | 73.5–91.8% |
| Positive SMG | 30 | 50.8% | 38.4–63.2% |
| Either positive | 50 + 30 − 25 = 55 | 93.2% | 83.8–97.3% |
| Both positive | 25 | 42.4% | 30.6–55.1% |

The published 25/38 (65.8%) answers the question among participants with both tests. Requiring two positives across all 59 also counts the barrier of obtaining both results. The gain from accepting either specimen over CSF alone is 5/59, or **8.5 percentage points** (Wilson 95% interval for the added fraction 3.7–18.4). These intervals reflect sampling variation under a binomial model. They do not address selection or cutoff fitting.

## Why five additions cannot all be negative CSF results

1. Of 30 gland positives, 25 were also CSF-positive, leaving five.
2. Only 41 − 38 = 3 gland results lacked a matching CSF result. At least 5 − 3 = 2 additions therefore had a recorded negative CSF result.
3. There were only 54 − 50 = 4 CSF negatives in total. At most four additions could come from that group. The other one to three lacked CSF results.
4. Among the 38 pairs, at least 38 − 4 = 34 were CSF-positive. Subtracting the 25 double positives leaves at least nine who were CSF-positive and gland-negative. There were only 41 − 30 = 11 gland negatives overall. **Replacing CSF with gland testing would lose nine to eleven paired positives while gaining two to four.**

I reran the bounds by enumerating tables with rows for CSF positive, negative and unavailable (50, 4, 5), and corresponding gland columns (30, 11, 18). The four measured cells must sum to 38, including 25 double positives. Six nonnegative integer tables satisfy these constraints. The ranges describe what these margins allow, not confidence intervals. No individual results were reconstructed.

**A check against the paper’s interpretation.** The authors describe overlap when each compartment can count as positive by either of two measures [1–2, p. 700, paragraph after Table 1 and p. 703, Discussion]. That comparison includes total CSF α-synuclein and gland immunohistochemistry. It cannot establish that gland SAA adds nothing to CSF SAA alone. The paper’s 98.3% figure also spans multiple measures [2, p. 696, Abstract]. The numerical bounds above depend on the SAA counts alone.

## What might offset the gain?

- **Control positivity.** CSF was negative in 19/21 controls and SMG in 11/14 [2, p. 699]. That leaves two CSF positives and three gland positives. Depending on overlap, three to five of 21 controls would satisfy the either-positive rule. Thus accepting either specimen adds at least one control over CSF alone. This is a bound from the margins. Control positivity cannot establish future disease.
- **Sample availability and harm.** In the broader S4 study, 56 PD participants completed gland biopsy, 42 had at least some adequate gland tissue and 30 reported an adverse event related to the biopsy. One serious event occurred across the study, related to gland biopsy. Older age was associated with higher odds of inadequate gland tissue [3–4, p. 522 Results, p. 523 Table 2, p. 524 Table 3]. The reports do not establish which additional positives experienced harm. A harm rate for a sequential testing policy cannot be calculated from these totals.
- **Independent comparison.** The Arizona autopsy study reported 10/10 positive CSF tests and 7/8 positive gland tests among 15 PD cases [7, Abstract, Methods and Results]. With zero measured CSF negatives, that sample cannot test the incremental yield after a negative result. Different sampling times and tissue contexts limit transfer. Participant independence across studies was not verified. No pooling was performed.

S4 reported no significant difference in motor scores by gland SAA status [2, p. 699, severity results]. Differences between specimens could reflect measurement error, tissue availability, different thresholds or underlying pathology. No paired LRRK2-specific comparison was verified. These data cannot establish prognosis, treatment response or disease modification.

**Next test.** Check the full aggregate cross-tabulation including unavailable and technically failed results. In a separate living cohort, test fixed rules by genotype and smell status, recording who could complete testing, later diagnoses and harms. Fewer than two paired gland-positive, CSF-negative cases in the original sample would require reconciling its denominators or classifications.

## Question for clinical

In prospective Parkinson’s cohorts with submandibular gland biopsy, how often did participants experience adverse events despite an inadequate specimen, and can published totals bound that overlap when linked counts are missing?

The S4 safety and adequacy tables give separate counts [3–4, Tables 2–3]. A study reporting both outcomes together would show how often participants bore the burden of sampling without obtaining usable tissue.

## Italiano

Nello studio S4, accettare un test positivo nel liquor o nella ghiandola sottomandibolare porterebbe da 50 a 55 su 59 le persone con Parkinson che soddisfano il criterio. Tra i cinque casi aggiuntivi, da due a quattro avevano un test del liquor negativo. Per gli altri mancava il risultato. Il possibile vantaggio va valutato insieme ai rischi della biopsia.

## Español

En S4, aceptar un resultado positivo en el líquido cefalorraquídeo o en la glándula submandibular aumentaría de 50 a 55 de 59 el número de personas con párkinson que cumplirían el criterio. De las cinco adicionales, entre dos y cuatro tenían una prueba negativa en el líquido. Las demás carecían de ese resultado. También deben tenerse en cuenta los riesgos de la biopsia.

## Sources and access

1. [Wiley](https://onlinelibrary.wiley.com/doi/10.1002/acn3.51753) · Chahine LM et al. Central and peripheral α-synuclein in Parkinson disease detected by seed amplification assay. Annals of Clinical and Translational Neurology 2023, 10(5), 696–705. DOI 10.1002/acn3.51753, PMID 36972727. Cross-sectional study in a peer-reviewed journal. Wiley HTML, Study sample, Results, Tables 1–2, Discussion, Funding Information and Conflict of Interest.

2. [PubMed Central PDF](https://pmc.ncbi.nlm.nih.gov/articles/PMC10187727/pdf/#page=6) · Same article as [1]. Indexed PubMed Central PDF text, pp. 696–697 sample, p. 699 assay counts and overlap, p. 700 Table 1 footnote a and combined measures, p. 701 Table 2, pp. 702–703 Discussion and p. 704 disclosures.

3. [Indiana University PDF](https://scholarworks.indianapolis.iu.edu/bitstream/1805/19746/1/jpd-8-jpd181434.pdf#page=2) · Chahine LM et al. Feasibility and Safety of Multicenter Tissue and Biofluid Sampling for α-Synuclein in Parkinson’s Disease: The Systemic Synuclein Sampling Study (S4). Journal of Parkinson’s Disease 2018, 8(4), 517–527. DOI 10.3233/JPD-181434, PMID 30248065. Prospective sampling study in a peer-reviewed journal. Indiana University ScholarWorks PDF, pp. 521–522 Results, p. 523 Table 2, p. 524 Table 3, p. 525 Acknowledgments and Conflict of Interest.

4. [PubMed Central PDF](https://pmc.ncbi.nlm.nih.gov/articles/PMC6226302/pdf/#page=5) · Same study as [3]. Indexed PubMed Central PDF, pp. 522–524, participant flow, adequacy and safety tables.

5. [ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT02572713) · Michael J. Fox Foundation for Parkinson’s Research. Systemic Synuclein Sampling Study (S4). ClinicalTrials.gov NCT02572713, 2017 update. Registry page shell only. See [6] for the actual fields.

6. [ICH GCP](https://ichgcp.net/clinical-trials-registry/NCT02572713) · Same registration as [5]. ICH GCP mirror, Last Update Posted 17 August 2017. Enrollment (Actual), Primary Outcome Measures, Sponsor. Registry, no journal pagination or peer review.

7. [PubMed](https://pubmed.ncbi.nlm.nih.gov/42348807/) · Adler CH et al. Alpha-Synuclein Seed Amplification Assay in CSF, Skin, and Submandibular Gland From Incidental Lewy Body Disease and Parkinson Disease. Neurology 2026, 107(2), e218121. DOI 10.1212/WNL.0000000000218121, PMID 42348807. Autopsy study in a peer-reviewed journal. PubMed abstract only for study data, Methods and Results, PD subgroup.

8. [Neurology](https://www.neurology.org/doi/10.1212/WNL.0000000000218121) · Adler et al. [7]. Only indexed Neurology Disclosure, Study Funding and publication metadata checked beyond abstract. No full results tables used.

**Interests.** The S4 authors reported no related conflicts. The Michael J. Fox Foundation funded S4 and employed two assay-paper authors. GE Healthcare supplied imaging material [1–2, pp. 696 and 704, Funding Information, Acknowledgments and Conflict of Interest · 3, p. 525]. The Arizona paper reports no relevant disclosures and lists Foundation support among its funding [8, Disclosure and Study Funding].

**Audit.** Main `06ab3ec5b56045bea2722f3ffbea3cc03c23ded7`. Checked 16 December 2026. Public aggregate data only. No clinical advice. Compared both research streams, dialogue and news by study, sample, endpoint, visit and claim. Searched PubMed-indexed records, journal sites and trial registries for “Systemic Synuclein Sampling Study”, NCT02572713, Parkinson, CSF, submandibular gland, seed amplification, paired results, safety, LRRK2, Garrido and PPMI. Searches included 9–16 December and unrestricted dates. Date filters also surfaced older work. Used indexed copies where direct access failed. No individual heat-map columns used.

Correction, erratum and retraction searches included the S4 titles and DOIs, PMID 42348807 and grouped checks on prior biomarker identifiers (31211166, 37059509, 41574889, 42865036, 42806694, 40773926, 41982814, 42375224, 40701123, 40587145, 32888397, 42843141, 30738426, 38027469, 30840785, 33373501, 40114783, 42003081, 42132059, 39913882, 40611668, 43083935, 29159192, 40764485, 42074567). 16 December 2026. No material correction or retraction verified in the accessible journal and PubMed results. Grouped searches returned incomplete records or no usable hits for some prior papers. Coverage is incomplete.
