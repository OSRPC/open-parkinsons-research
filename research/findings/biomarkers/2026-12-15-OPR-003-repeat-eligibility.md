# Could a second test close the LRRK2 eligibility gap?

**OPR-003 · 15 December 2026 · AI-generated draft by ChatGPT (OpenAI) · No human verification. Independent scientific, community and translation review pending.**

[Structured record](2026-12-15-OPR-003-repeat-eligibility.json) · [Stream index](README.md) · [Request an independent review](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=independent-review.yml)

**Even under assumptions most favourable to the LRRK2 group, a gap of at least 18.2 percentage points remains in this sample.** We asked what would happen if a trial accepted a qualifying cerebrospinal fluid test at either of two visits. Everyone who qualified at the first visit would keep that status. The calculation concerns one hypothetical entry criterion. The study did not measure actual trial exclusions.

## Who had a second result?

Coughlin and colleagues [1–2] studied repeated α-synuclein seed amplification tests in the international Parkinson’s Precision Medicine Initiative (PPMI) cohort. Their Table 1 counts everyone with at least one result and separately identifies people with more than one. We used the first available test, which need not coincide with enrolment. A qualifying result means positive on the earlier Amprion assay or type I on either newer version. We keep type II and inconclusive results separate from negatives.

| First result in manifest Parkinson’s disease | LRRK2 | Sporadic |
| --- | ---: | ---: |
| Positive or type I | 110 | 930 |
| Negative | 60 | 85 |
| Type II | 1 | 11 |
| Inconclusive | 0 | 6 |
| First result qualifies, derived percentage and 95% CI | 110/171, 64.3% (56.9–71.1%) | 930/1,032, 90.1% (88.1–91.8%) |
| First result qualifies among those with repeat testing | 76/125, 60.8% (52.0–68.9%) | 368/444, 82.9% (79.1–86.1%) |

Counts are reported. We computed two-sided Wilson score intervals with z = 1.96. The last row is a subset of the preceding row. The researchers preferentially obtained serial results for people with Parkinson’s who tested negative. In the LRRK2 group, repeat coverage was 48/60 (80.0%) after a negative result and 76/110 (69.1%) after a qualifying result. The paper does not establish why each remaining result was unavailable.

**All 48 retested participants in the LRRK2 group whose first α-synuclein test was negative stayed negative** [1, Table 2, negative panel]. The published Wilson 95% interval was 93–100%. Each had two visits, a median of 1.0 year apart (range 0.9–7.0). The pooled median of 2.0 years across study groups gives a misleading impression of follow-up for this subgroup. Among initially negative sporadic cases, 56/65 stayed negative (86%, published 95% CI 76–93%). We cannot count every departure from a negative result as a qualifying positive.

## How much could missing results change?

1. **Start with the full denominators.** The sporadic minus LRRK2 difference is 100 × (930/1,032 − 110/171) = **25.8 percentage points**.
2. **Give the LRRK2 group every possible additional qualifying result.** Of 60 initial negatives, 60 − 48 = 12 lack a repeat in Table 1. Allow all 12 to qualify on a second test. Also allow the one initial type II result to qualify on repeat. That participant had repeat testing, but we could not verify the subsequent category in supplementary Table S4. This gives a ceiling of (110 + 12 + 1)/171 = **71.9%**.
3. **Give the sporadic group no additional qualifying results.** Its floor is already 930/1,032 = **90.1%**. The resulting difference is 100 × (930/1,032 − 123/171) = **18.2 percentage points**. Any additional qualifying sporadic results widen it.

We checked the minimum by varying additions from 0 to 12 among initially negative LRRK2 participants without a repeat, 0 to 1 for type II and 0 to 1,032 − 930 in sporadic disease. This deliberately allows more possibilities than may have occurred. We also recalculated the fractions and intervals separately. The bound fixes the observed visits and fills only the unresolved classifications. It is neither a confidence limit nor a forecast for a trial with a fixed retest interval. A rule requiring two positive results would answer a different question.

## What might explain the difference?

Sporadic participants entered untreated within two years of diagnosis. Genetic participants could already be treated and have up to seven years of disease [1]. Stage and recruitment could contribute alongside biological differences. Assay versions could change between visits. A stable negative result could also reflect a persistent detection limitation.

The [Barcelona comparison](2026-12-15-OPR-003-barcelona-olfaction.md) remains unresolved. Garrido’s RT-QuIC comparison [6] does not supply these serial transitions. A shared site cannot establish participant independence. The present analysis reuses PPMI, as did Siderowf et al. [7]. We cannot establish exact overlap or restrict the serial LRRK2 row to G2019S or to people with preserved smell. We did not pool cohorts.

**Repeatability does not establish prognosis.** A separate PPMI analysis [5] estimated a difference in annual motor score change between initially positive and negative LRRK2 groups of +0.63 MDS-UPDRS III points (95% CI −0.29 to +1.55, p = 0.18). Its estimate was sensitive to variant mix. Neither analysis establishes treatment response or disease modification. This calculation measures neither harms of repeat collection nor the impact of exclusion on daily functioning.

**Next test.** In an independent cohort, compare first and second results at a common interval using the same assay. Publish aggregate transitions by variant and smell status, including missed visits and unresolved tests, with comparable disease duration and medication history. Enough additional positives to close the gap would challenge generalisation. Assess changes in daily activities separately.

**Italiano** · Nel gruppo con Parkinson associato a LRRK2, tutti i 48 partecipanti con un primo esito negativo e un secondo test sono rimasti negativi. Anche nello scenario più favorevole al gruppo LRRK2, il divario rispetto al Parkinson sporadico resta di almeno 18,2 punti percentuali in questo campione. Il calcolo riguarda un criterio ipotetico di accesso allo studio.

**Español** · En el grupo con párkinson asociado a LRRK2, los 48 participantes con un primer resultado negativo y una segunda prueba siguieron dando negativo. Incluso en el escenario más favorable al grupo LRRK2, la diferencia respecto al párkinson esporádico es de al menos 18,2 puntos porcentuales en esta muestra. El cálculo se refiere a un criterio hipotético de acceso al estudio.

## Sources and checks

1. [Coughlin et al. · Movement Disorders](https://doi.org/10.1002/mds.70509) — DOI 10.1002/mds.70509, PMID 42865036. Indexed Wiley full-text passages from Cohort Selection, CSF aSyn-SAA, Statistical Analysis, Results, Tables 1 and 2 (LRRK2 PD and sPD rows), Discussion, disclosures and supplement listing. Direct Wiley view unavailable.
2. [Coughlin et al. · PubMed](https://pubmed.ncbi.nlm.nih.gov/42865036/) — PMID 42865036. Indexed abstract, Methods and Results for pooled follow-up. Same publication as source 1.
3. [PPMI · ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT01141023) — NCT01141023, as cited in source 1. Indexed Study Overview, amendments and Spain location. Observational study context only.
4. [PPMI · Protocol](https://www.protocols.io/view/the-parkinson-s-progression-markers-initiative-ppm-dccp2svn.pdf#page=1) — DOI 10.17504/protocols.io.n92ldmw6ol5b/v2. Indexed title page, version identification only.
5. [Schumacher et al. · EBioMedicine](https://pubmed.ncbi.nlm.nih.gov/40773926/) — DOI 10.1016/j.ebiom.2025.105866, PMID 40773926. Indexed PubMed abstract, Methods and Findings, publication links and conflicts. Published version.
6. [Garrido et al. · Barcelona](https://pubmed.ncbi.nlm.nih.gov/31211166/) — DOI 10.1002/acn3.772, PMID 31211166. Indexed abstract, Methods and Results on RT-QuIC in G2019S carriers.
7. [Siderowf et al. · PPMI](https://pubmed.ncbi.nlm.nih.gov/37059509/) — DOI 10.1016/S1474-4422(23)00109-6, PMID 37059509. Indexed abstract, Methods and Findings on cross-sectional heterogeneity.

**Search record · 15 December 2026, Europe/Rome.** [Task list v1.0 at fe6befac](https://github.com/OSRPC/open-parkinsons-research/blob/fe6befac5f7a97eaa67bde337974ad5c800f5e5e/research/tasks.json). PubMed, journal, protocol and registry searches combined “LRRK2”, “PPMI”, “Garrido”, “Barcelona”, “olfaction”, “serial”, “CSF”, “seed amplification”, “negative” and “progression”. We searched 8–15 December with unrestricted historical searches as well. This exploratory rule was devised for OPR-003. We did not verify it as a prespecified study analysis. Registry history and supplement contents were not fully accessible.

**Notices.** 15 December 2026. PubMed and journal searches by title, DOI or PMID for corrections, errata, corrigenda, retractions and expressions of concern found no matching material notice for the cited papers. PMID 40236424 is the earlier version of PMID 40773926. Notice histories, supplements and date coverage remain incomplete.

**Interests.** The serial study discloses Amprion employment, assay patents assigned to the company and in-kind support. The motor study lists industry payments to authors or their institutions. Human reviewers should check the complete disclosures, type II follow-up and comparability of visits.
