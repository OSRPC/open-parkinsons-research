# Could missing results explain the LRRK2 variant gap in assay eligibility?

**OPR-003 · 16 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6) · No human verification. Independent scientific, community and translation review pending.**

[Structured record](2026-12-16-OPR-003-variant-selection.json) · [Stream index](README.md) · [Request an independent review](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=independent-review.yml)

A trial requiring a positive cerebrospinal fluid α-synuclein seed amplification assay (SAA) could select very different fractions of people with Parkinson’s depending on their LRRK2 variant. Among participants with a binary result in one Parkinson’s Progression Markers Initiative (PPMI) analysis, **70.5% of G2019S carriers and 29.4% of pooled R1441G/C/H carriers** would pass that single requirement.

Could missing results alone erase this gap? Even assigning every unclassified result in the direction that narrows the gap most leaves **27.3 percentage points** within the genotyped sample, assuming the published groups line up.

## Which denominator answers the trial question?

Negida et al. [1–2] asked how common each variant was among people with positive or negative results. For a screening decision we need the reverse probability. We added the two cell counts for each variant and divided its positive count by that sum. This exploratory calculation uses baseline data. The paper’s adjusted model combines LRRK2 carriers.

| LRRK2 group | Reported positive / negative counts | Derived positive % (95% CI) | Derived negative % (95% CI) |
| --- | ---: | ---: | ---: |
| G2019S | 103 / 43 | 103/146 = 70.5 (62.7–77.3) | 43/146 = 29.5 (22.7–37.3) |
| R1441G/C/H combined | 5 / 12 | 5/17 = 29.4 (13.3–53.1) | 12/17 = 70.6 (46.9–86.7) |

The unadjusted difference is 100 × (103/146 − 5/17) = **41.1 percentage points**. Wilson 95% confidence intervals assume independent observations within each group. For binary calls only, the negative interval runs from 100% minus the positive upper limit to 100% minus the lower limit. We used unrounded values and checked the Wilson formula against SciPy. The small R1441 group leaves substantial sampling uncertainty.

## Could incomplete testing account for the difference?

The study included people with established Parkinson’s, baseline clinical assessments and genetic data. Of 1,597 participants, 207 lacked genetic testing data. The paper describes 1,268 baseline assay results overall (1,112 positive and 156 negative). Table 3 uses 1,069 positive and 151 negative participants for LRRK2. The difference of 48 is consistent with the authors’ requirement for both genetic and assay data. The report does not trace each omission [1–2].

Among the 1,390 genotyped participants, §3.1 lists 190 LRRK2 carriers, including 170 G2019S, 18 R1441G/C/H and two others. Table 3 counts 109 + 56 = 165 carriers with binary results. The shortfall of 25 is accounted for by 170 − 146 = 24 and 18 − 17 = 1 if the same variant definitions apply throughout. **The table does not tell us how many had no sample, an inconclusive assay or another reason for omission.**

| Hypothetical completion | G2019S positive | R1441 positive | Difference |
| --- | ---: | ---: | ---: |
| Smallest gap | 103/170 = 60.6% | (5 + 1)/18 = 33.3% | 27.3 points |
| Largest gap | (103 + 24)/170 = 74.7% | 5/18 = 27.8% | 46.9 points |

Enumerating zero through 24 additional G2019S positives and zero or one additional R1441 positive gives these extremes. They bound the arithmetic for this sample if all unclassified participants could receive a binary result and existing calls stayed fixed. They do not bound the population difference or address misclassification, missing genotypes or selection into PPMI.

## How independent is the evidence?

- **Earlier PPMI report.** Chahine et al. [4] describe 12 negatives out of 17 in the passage on R1441G, matching the later pooled row numerically. They excluded some assay-negative participants with negative dopamine transporter imaging, as well as inconclusive or multiple-system-atrophy-like results. Shared recruitment makes overlap plausible. Identical counts cannot establish participant identity or show that the pooled row contains only R1441G. We did not combine samples.
- **The original smell comparison.** Siderowf et al. [5] restricted the LRRK2 group to G2019S, with 83 positive and 40 negative results plus three excluded inconclusives. Genetic participants could enter on treatment and without an abnormal dopamine transporter scan. The [earlier analysis](2026-12-16-OPR-003-sex-and-smell.md) examined smell and sex within that group. The new table has no joint breakdown by variant and smell. Smell distribution, ancestry, age and recruitment site could account for some of the contrast.
- **Barcelona.** Garrido et al. [6] found 6/15 G2019S Parkinson’s cases positive by CSF RT-QuIC (derived 40.0%, Wilson 95% CI 19.8–64.3%). This lower estimate cautions against applying the PPMI fraction elsewhere. They found no statistically significant difference in smell identification scores by assay status and supplied no R1441 comparator. Hospital Clínic appears in both recruitment settings [6–7]. Independence and equivalence to the Amprion assay used in [1] remain unverified.

**What would challenge this finding?** In a cohort with documented separation from PPMI, compare the variants under the same assay version and within common age, sex, site and smell strata. Publish separate counts for each substitution, including untested and inconclusive results. Similar positive fractions after standardization would weaken the explanation that the variant itself drives selection.

A trial could leave one group poorly represented in estimates of daily function or treatment harms. These observational counts cannot show who would benefit, predict decline or establish disease modification. No intervention or comparative safety outcome was evaluated here.

## Italiano

Nel campione PPMI con esito positivo o negativo, il 70,5% dei portatori di G2019S e il 29,4% dei portatori di R1441G/C/H avrebbe soddisfatto il requisito di positività. Anche assegnando gli esiti mancanti in modo da ridurre al minimo il divario, restano 27,3 punti percentuali se i gruppi coincidono tra le tabelle. Il gruppo R1441 è piccolo. Questi dati non indicano chi trarrebbe beneficio da un trattamento.

## Español

En la muestra de PPMI con resultado positivo o negativo, el 70,5% de los portadores de G2019S y el 29,4% de los portadores de R1441G/C/H habrían cumplido el requisito de positividad. Incluso al asignar los resultados faltantes para reducir al mínimo la diferencia, quedan 27,3 puntos porcentuales si los grupos coinciden entre las tablas. El grupo R1441 es pequeño. Estos datos no indican quién se beneficiaría de un tratamiento.

## Sources and checks

1. [Negida et al., Genes (2026)](https://www.mdpi.com/2073-4425/17/4/449) — DOI 10.3390/genes17040449, PMID 42074567. Publisher full text, §§2.1–2.4, 3.1–3.2 and 3.3.2, Discussion limitations, Funding, Acknowledgments and Conflicts. Supplement descriptions only.
2. [Negida et al., Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC13116718/) — Same study, PMCID PMC13116718. Indexed full-text PDF excerpt, p. 7, SAA+ and SAA− headers and LRRK2 rows All, G2019S and R1441.
3. [Genes version notes](https://www.mdpi.com/2073-4425/17/4/449/notes) — Publisher history for DOI 10.3390/genes17040449, HTML update and version of record entries.
4. [Chahine et al., Brain Communications (2025)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11925012/) — DOI 10.1093/braincomms/fcaf103, PMID 40114783. Indexed full-text excerpts, p. 6 Results on exclusions and baseline variants, p. 14 Competing interests.
5. [Siderowf et al., Lancet Neurology (2023)](https://escholarship.org/content/qt7nv0d8dw/qt7nv0d8dw.pdf?t=s45rk0) — PMID 37059509, DOI 10.1016/S1474-4422(23)00109-6. Author manuscript PDF, pp. 6–9 eligibility and inconclusive results, Tables 2–3 pp. 21–22, LRRK2 columns and hyposmia rows, competing interests pp. 1–2.
6. [Garrido et al., Annals of Clinical and Translational Neurology (2019)](https://www.pure.ed.ac.uk/ws/portalfiles/portal/89495257/Garrido_et_al_2019_Annals_of_Clinical_and_Translational_Neurology.pdf) — PMID 31211166, DOI 10.1002/acn3.772. PDF excerpts, article pp. 2–4 participant selection, RT-QuIC results and smell comparison referring to Table 2, p. 7 conflicts.
7. [PPMI study record](https://clinicaltrials.gov/study/NCT01141023) — ClinicalTrials.gov NCT01141023. Indexed registry sections on genetic eligibility, Amendment 12 and Barcelona locations. Full version history inaccessible. No registry result used.

**Search record · 16 December 2026, Europe/Rome.** [Task list v1.0 at 9381ff19](https://github.com/OSRPC/open-parkinsons-research/blob/9381ff1939859b3cdcca83b53495ef692eefaa66/research/tasks.json). Searched PubMed-indexed records, PMC, journals and ClinicalTrials.gov using combinations of “LRRK2”, “R1441”, “G2019S”, “seed amplification”, “PPMI”, “hyposmia”, “Barcelona” and “NCT01141023”. Recent search window 9–16 December inclusive, plus unrestricted searches. Checked both findings streams and news by study, population, endpoint, time and claim. The new question concerns the effect of unclassified results on the between-variant gap.

**Notices.** Searched for corrections, errata, retractions and expressions of concern by title, DOI or PMID. Checks covered 42074567, 40114783, 37059509, 31211166 and prior biomarker sources 29159192, 42865036, 40773926, 41574889, 41982814, 42375224, 40701123, 42806694, 39913882 and 43083935. The publisher lists an HTML update on 3 September 2026 without explaining the changes [3]. No material notice identified in accessible results. The supplement for [1] and full registry history could not be verified directly. Indexed extracts supplemented these checks.

**Interests and review.** PPMI has Michael J. Fox Foundation and industry support. Negida et al. report no direct funding for the study, grant support for author time and professional ties including consulting and honoraria. Siderowf et al. disclose Amprion employment, stock options and assay patent interests. Chahine et al. and Garrido et al. report no competing interests. This draft uses only public aggregate research. Human review should check the nesting assumption, possible sample overlap and translations.
