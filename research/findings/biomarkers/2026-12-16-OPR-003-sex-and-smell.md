# Does the mix of smell scores explain the sex gap in LRRK2 assay positivity?

**OPR-003 · 16 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6) · No human verification. Independent scientific, community and translation review pending.**

[Structured record](2026-12-16-OPR-003-sex-and-smell.json) · [Earlier smell analysis](2026-12-15-OPR-003-barcelona-olfaction.md) · [Stream index](README.md) · [Request an independent review](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=independent-review.yml)

A trial requiring a positive cerebrospinal fluid α-synuclein seed amplification assay (SAA) would retain **3 of 24 women and 14 of 25 men with normal smell** in the PPMI group with LRRK2 G2019S Parkinson’s disease. Women made up 24/49 (49.0%) of this subgroup before selection and 3/17 (17.6%) afterwards.

Could women simply have been more likely to have preserved smell, a feature associated with negative tests? Giving women and men the same proportions of normal and reduced smell still leaves a **20.3–24.8 percentage point gap** in positivity among those with smell data. This calculation addresses only the two published smell categories.

> **Source discrepancy for human review · 16 December 2026.** The dagger footnote in Siderowf et al., Table 3 [1–2], describes a greater male proportion among negatives. The table shows 14/40 (35.0%) among negatives and 51/83 (61.4%) among positives. The counts agree with Table 2 and the Results. We used the counts. No formal journal correction was verified. The earlier archive analyses did not rely on that footnote.

## Who would qualify?

PPMI recruited through 33 academic practices. Genetic cases could be receiving treatment, had to be within seven years of diagnosis and could enter without an abnormal dopamine transporter scan [1–3]. This analysis concerns manifest disease at enrolment. The study used the Amprion CSF assay and classified reduced smell at or below the age- and sex-adjusted 15th percentile of the University of Pennsylvania Smell Identification Test (UPSIT).

| PPMI G2019S group | Positive | Positive % (95% CI) | Negative | Negative % (95% CI) |
| --- | ---: | ---: | ---: | ---: |
| Women overall | 32/58 | 55.2 (42.4–68.0) | 26/58 | 44.8 (32.0–57.6) |
| Men overall | 51/65 | 78.5 (68.5–88.5) | 14/65 | 21.5 (11.5–31.5) |
| Women with normal smell | 3/24 | 12.5 (4.3–31.0) | 21/24 | 87.5 (69.0–95.7) |
| Men with normal smell | 14/25 | 56.0 (37.1–73.3) | 11/25 | 44.0 (26.7–62.9) |

The first three positive intervals are published in Table 2. Table 3 reports 83 positives and 40 negatives, with reduced smell in 62 and 7 respectively and missing smell data in 4 and 1. This clarifies why five observations fell outside the two smell rows in our earlier analysis. Normal smell therefore accounts for 83 − 62 − 4 = 17 positives and 40 − 7 − 1 = 32 negatives. Subtract the women to obtain 17 − 3 = 14 positive men among 49 − 24 = 25. We calculated the male normal-smell Wilson interval and reversed the interval limits when taking binary complements.

**Derived contrasts.** Male minus female positivity was 23.3 percentage points overall and 43.5 points within normal smell. For the latter, the approximate 95% Newcombe interval is 17.0–62.7 points. With Wilson limits L and U for each proportion p, the bounds on the proportion difference d are `d − sqrt((p_m − L_m)² + (U_f − p_f)²)` and `d + sqrt((U_m − p_m)² + (p_f − L_f)²)`, where m and f denote men and women. The subgroup contributes to the overall figures. We did not test these two contrasts as independent estimates.

## Give both groups the same distribution of smell

We know the assay results for the five people missing smell data. Their breakdown by sex was not verified. We can examine every split without assigning anyone a smell score.

1. Let x be the number of women among the four positives missing smell (0 through 4), and y the number among the single negative missing smell (0 or 1). This gives ten possible tables.
2. Subtract the normal-smell and missing counts from each sex total. Among participants with reduced smell, the female positive fraction is (29 − x)/(34 − x − y) and the male fraction is (33 + x)/(35 + x + y). Together these always give 62 positives among 69.
3. For each table calculate (49/118) × (14/25 − 3/24) + (69/118) × (male minus female positive fraction with reduced smell). Multiply by 100 for percentage points.

| Derived quantity | Minimum | Maximum |
| --- | ---: | ---: |
| Positivity in women with reduced smell | 83.3% | 87.9% |
| Positivity in men with reduced smell | 91.7% | 94.9% |
| Gap with reduced smell | 3.8 points | 11.5 points |
| Gap after applying common weights | 20.3 points | 24.8 points |

The weighted minimum occurs at (x,y) = (0,1) and the maximum at (4,0). A second enumeration of all reduced-smell cell counts consistent with the published margins reproduced the bounds. **These ranges describe incomplete reporting of the joint counts.** They do not include sampling uncertainty. The normal-smell comparison alone contributes 18.1 points under these weights.

Three additional inconclusive LRRK2 assays were excluded in the paper. We left them outside the binary analysis. In a separate worst-case check of the overall gap, allow each to resolve in either direction and either sex category. To minimise the gap, assign i negative results to men and the remaining 3 − i positive results to women. The smallest value of 100 × [51/(65+i) − (35−i)/(61−i)] for i = 0 through 3 is 19.8 points at i = 3. This check does not address unmeasured recruitment losses.

## Does another cohort settle it?

- **External evidence for the competing explanation.** The MJFF consortium reported better olfaction among women in its G2019S Parkinson’s group [4–5]. Its sex comparison did not supply the joint assay results needed here. Differences in smell scores within each broad category, age, pathology or recruitment could still matter.
- **A related PPMI analysis.** Chahine et al. [6–7] found 28 women among 46 negatives and 43 among 102 positives. The direction agrees with the counts above. This sample included other LRRK2 variants. The authors excluded inconclusive and multiple-system-atrophy-like assay results, known pathogenic GBA1 variants and SAA-negative cases with lowest putamen binding at least 65% of expected. Participant overlap and assay-version equivalence were not verified. We did not pool the studies.
- **Barcelona.** Garrido et al. [8–9] recruited through Hospital Clínic and collaborating centres. Six of 15 G2019S Parkinson’s cases were positive by CSF RT-QuIC. Spanish UPSIT scores did not differ significantly by assay status. This small comparison used a different assay implementation and did not provide a verified sex-by-smell replication. The PPMI registry also lists Hospital Clínic [10]. Sample independence and losses before the reported denominator remain unresolved.

**Next test.** In a documented non-overlapping cohort, prespecify the same assay, variant and UPSIT cutoff. Report counts by sex, finer smell percentiles and age, including missing and inconclusive results. A small gap with narrow intervals within these strata would challenge generalisation. Track daily function separately. These cross-sectional data describe hypothetical trial selection and cannot predict progression or treatment response.

## Italiano

Nella coorte PPMI con Parkinson e variante LRRK2 G2019S, tra le persone con olfatto normale il test era positivo in 3 donne su 24 e 14 uomini su 25. Applicando a entrambi i gruppi la stessa distribuzione delle due categorie olfattive, il divario resta di 20,3–24,8 punti percentuali. L’intervallo riflette i dati aggregati incompleti. Serve una verifica indipendente.

## Español

En la cohorte PPMI con párkinson y la variante LRRK2 G2019S, entre las personas con olfato normal la prueba fue positiva en 3 de 24 mujeres y 14 de 25 hombres. Al aplicar a ambos grupos la misma distribución de las dos categorías olfativas, la diferencia se mantiene entre 20,3 y 24,8 puntos porcentuales. El intervalo refleja datos agregados incompletos. Hace falta una comprobación independiente.

## Evidence and checks

1. [Siderowf et al., Lancet Neurology (2023)](https://escholarship.org/content/qt7nv0d8dw/qt7nv0d8dw.pdf?t=s45rk0) — PMID 37059509, DOI 10.1016/S1474-4422(23)00109-6, NCT01141023. Author manuscript PDF, Methods (genetic cohort and assay), Results on exclusions and sex, Figure 1 caption, Tables 2 and 3 (manuscript pp. 21–22, sex and missing hyposmia rows, dagger footnote), funding and interests.
2. [Same study on PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10627170/) — Indexed text of Results and Table 3 footnote cross-checked against the manuscript. Direct PMC and Lancet views unavailable.
3. [Same study on PubMed](https://pubmed.ncbi.nlm.nih.gov/37059509/) — Indexed abstract, Methods and Findings on recruitment and assessment at enrolment.
4. [San Luciano et al., MJFF LRRK2 Consortium](https://pubmed.ncbi.nlm.nih.gov/29159192/) — PMID 29159192, DOI 10.1002/acn3.489. Indexed abstract, Methods and Results on olfaction by sex.
5. [Consortium disclosures](https://pmc.ncbi.nlm.nih.gov/articles/PMC5682117/) — Same study as source 4. Indexed full-text passages on UPSIT and Conflict of Interest.
6. [Chahine et al., Brain Communications (2025)](https://pubmed.ncbi.nlm.nih.gov/40114783/) — PMID 40114783, DOI 10.1093/braincomms/fcaf103. Indexed abstract, baseline sex and variant composition by SAA in PPMI.
7. [Chahine et al., eligibility](https://pmc.ncbi.nlm.nih.gov/articles/PMC11925012/) — Same study as source 6. Indexed Methods, PPMI recruitment and analysis exclusions including DAT imaging criteria.
8. [Garrido et al., Barcelona LRRK2 study](https://www.pure.ed.ac.uk/ws/portalfiles/portal/89495257/Garrido_et_al_2019_Annals_of_Clinical_and_Translational_Neurology.pdf) — PMID 31211166, DOI 10.1002/acn3.772. Published PDF, selected passages on recruitment, smell instrument, Results near Tables 2–3 and Conflicts of Interest.
9. [Garrido et al., abstract](https://pubmed.ncbi.nlm.nih.gov/31211166/) — Same study as source 8. Indexed Results, positive RT-QuIC count in manifest disease.
10. [PPMI registry](https://clinicaltrials.gov/study/NCT01141023) — NCT01141023. Indexed ClinicalTrials.gov locations for Spain, Hospital Clinic de Barcelona. Direct record and amendment history unavailable. Site evidence only.

**Search record · 16 December 2026, Europe/Rome.** [Task list v1.0 at 3343f299](https://github.com/OSRPC/open-parkinsons-research/blob/3343f299527a83df716d1fb4e95db70a529037f0/research/tasks.json). PubMed search included `Parkinson "LRRK2" "seed amplification" after:2026-12-08 before:2026-12-17`. Undated searches combined G2019S, female, normosmic, UPSIT, sex, SAA, PPMI, Garrido, Barcelona, NCT01141023 and the Table 3 wording. Checked primary journal and repository versions, PubMed and ClinicalTrials.gov. Compared study, population, outcome, visit and claims across both streams and updates. Earlier work examined smell overall, repeat tests and prodromal selection. This analysis tests selection by sex within smell strata.

**Notices and interests.** Searched by title, DOI, PMID or journal pagination for corrections, errata, expressions of concern and retractions, including 37059509, 29159192, 40114783, 31211166 and prior biomarker sources 42865036, 40773926, 41574889, 41982814, 42375224, 40701123, 42806694, 39913882 and 43083935. No material notice identified in accessible results. Publisher histories and supplements were incompletely accessible. PPMI has Michael J. Fox Foundation and industry support. Siderowf et al. disclose Amprion employment, stock options and assay patent interests. The consortium and Barcelona authors reported no relevant competing interests. Later PPMI disclosures were incompletely verified. Public aggregate research only.
