# BEAT-PD · How often did a negative α-synuclein test turn positive?

**OPR-003 · 15 December 2026 · AI-generated draft by ChatGPT (OpenAI) · No human verification. Independent scientific, community and translation review pending.**

[Structured record](2026-12-15-OPR-003-beat-pd-retesting.json) · [Stream index](README.md) · [Request an independent review](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=independent-review.yml)

**One of four** initially negative participants with LRRK2 Parkinson’s who returned for testing in BEAT-PD had a positive result two years later. The published headline of 44 stable results among 45 people covers several groups, including people without Parkinson’s. Only four of those 45 could answer this narrower question. The estimate is very imprecise.

## Reconstructing the denominator

Fraser and colleagues [1–3] studied a cerebrospinal fluid test for α-synuclein seeding. Their hypotheses included whether initially positive results would stay positive. For trial selection, the reverse question also matters. Could a second test give someone who missed a positive-only entry requirement another chance to qualify?

BEAT-PD recruited people of Ashkenazi Jewish ancestry with Parkinson’s diagnosed within seven years of enrolment and Hoehn and Yahr stages 1–3. This single-centre analysis in Tel Aviv included only people who provided cerebrospinal fluid. We used the LRRK2 G2019S Parkinson’s group and kept dual LRRK2/GBA1 carriers and people without manifest disease separate.

**Reported baseline counts.** Five of 13 in the LRRK2 group tested positive (38.5%, calculated 95% CI 17.7–64.5%). The idiopathic and GBA1 Parkinson’s groups each had 14/14 positive (100%, 78.5–100% for each). Table 2 accounts for all 13 LRRK2 results as five positive and eight negative. Figure 1 identifies inconclusive exclusions in two groups without manifest Parkinson’s. Neither affects these 13.

**Reported follow-up.** The Results section lists 15 people with Parkinson’s and 30 without manifest disease retested at year two. Five of the 15 belonged to the LRRK2 Parkinson’s group. The authors report one change across all groups, from negative to positive in that subgroup.

| LRRK2 Parkinson’s, both visits available | Figure 3 bar share | Count derived from five retests |
| --- | ---: | ---: |
| Positive at both visits | 20% | 1 |
| Negative then positive | 20% | 1 |
| Negative at both visits | 60% | 3 |

The blue, red and yellow segments in [Figure 3, p. 212](https://journals.sagepub.com/doi/pdf/10.1177/1877718X251392799#page=8) give the shares above. Multiply by five. One plus three gives **four initially negative participants retested**. One changed, so the observed proportion is 1/4 = 25.0% (95% CI 4.6–69.9%). The 1/45 figure in the discussion describes a change among everyone retested. Dividing by all eight initial negatives would silently count four missing retests as unchanged.

## How much could a second result change eligibility?

Suppose a study accepts a positive result at either visit and retains everyone who tested positive initially. This is a hypothetical biomarker rule. BEAT-PD did not observe trial exclusions.

- **Confirmed by either visit.** Five initial positives plus one additional positive gives 6/13 (46.2%). The stable positive is already in the first five.
- **Missing repeat results.** Four of eight initially negative participants returned, compared with one of five initially positive participants. Only the four missing repeats after negative results could increase the count under this rule.
- **Most additional positives possible.** Vary the number of qualifying missing repeats from zero to four. The maximum is (6 + 4)/13 = 76.9%. Three participants tested negative twice, so at least 3/13 (23.1%) would still miss this criterion.

The **46.2–76.9%** range holds the observed results fixed. It is a bound for these 13 people. It gives no probability to the missing outcomes. The confidence intervals above use the two-sided Wilson score method and describe sampling uncertainty separately. We checked the arithmetic with direct formulas, SciPy and enumeration of the missing results.

## What this changes about the PPMI finding

Our [earlier PPMI analysis](2026-12-15-OPR-003-repeat-eligibility.md) found that 48/48 retested initial negatives with LRRK2 Parkinson’s stayed negative [4]. BEAT-PD shows why a general claim of permanent negativity would go too far. Neither study establishes a difference in conversion rates between cohorts.

- **Timing and selection.** The PPMI subgroup had a median interval of 1.0 year (range 0.9–7.0) and the study preferentially retested people with Parkinson’s who tested negative. BEAT-PD invited all participants back at two years. Reasons for missing visits by baseline status remain unclear.
- **Assay and genotype.** Both used Amprion assays. PPMI used three versions, including newer ones distinguishing seeding patterns. BEAT-PD reported positive, negative and inconclusive categories. We could not match versions across cohorts or verify that the serial PPMI row was restricted to G2019S. Biological change and measurement variability remain plausible explanations.
- **Independence.** Fraser et al. describe an independent cohort. The PPMI registry also lists Tel Aviv Sourasky Medical Center [5]. We found no participant or specimen overlap counts. Shared recruitment geography proves neither overlap nor independence. We kept the results separate.
- **Smell.** As in [Barcelona](2026-12-15-OPR-003-barcelona-olfaction.md) [6], BEAT-PD did not detect a significant difference in smell identification scores by assay status within LRRK2 Parkinson’s (Table 2, p = 0.71). That comparison cannot reproduce PPMI’s age- and sex-adjusted smell strata [7]. We could not verify transitions by those strata.

A change in assay status cannot establish faster disability progression or predict treatment benefit. The next test is a published aggregate transition table for a documented non-overlapping cohort at two years, with common assay definitions, genotype and smell strata, missing and inconclusive results, and separate changes in daily functioning. Consistent negativity with high follow-up would weaken the case for routinely expecting additional positives.

**Italiano** · Nel gruppo con Parkinson associato a LRRK2, quattro degli otto partecipanti inizialmente negativi hanno ripetuto il test a due anni. Uno è risultato positivo. Se bastasse un esito positivo in una delle due visite, da 6 a 10 persone su 13 soddisferebbero il criterio, a seconda dei risultati mancanti.

**Español** · En el grupo con párkinson asociado a LRRK2, cuatro de los ocho participantes con resultado negativo inicial repitieron la prueba a los dos años. Uno dio positivo. Si bastara un resultado positivo en cualquiera de las visitas, entre 6 y 10 de las 13 personas cumplirían el criterio, según los resultados que faltan.

## Sources and checks

1. [Fraser et al. · BEAT-PD](https://pmc.ncbi.nlm.nih.gov/articles/PMC13347577/) — DOI 10.1177/1877718X251392799. Full-text sections checked on study hypotheses, participants, assay classification, Results (Participants, Tables 1–2 and Figures 1 and 3 captions), Discussion, funding and disclosures.
2. [BEAT-PD · Figure 3](https://journals.sagepub.com/doi/pdf/10.1177/1877718X251392799) — Same paper. Publisher PDF page 8, printed p. 212. Visual reading of the second bar from the left (LRRK2-PD) and its legend, checked twice against the text and caption.
3. [BEAT-PD · PubMed](https://pubmed.ncbi.nlm.nih.gov/41574889/) — PMID 41574889. Indexed abstract, Methods and Results, G2019S and baseline counts.
4. [Coughlin et al. · Serial PPMI results](https://doi.org/10.1002/mds.70509) — DOI 10.1002/mds.70509, PMID 42865036. Indexed Wiley excerpts, CSF assay section, Results, Tables 1–2 (LRRK2 PD, negative panel) and financial disclosures.
5. [PPMI · Registry](https://clinicaltrials.gov/study/NCT01141023) — ClinicalTrials.gov NCT01141023. Indexed study overview and Contacts and Locations, Israel. Site evidence only.
6. [Garrido et al. · Barcelona](https://onlinelibrary.wiley.com/doi/full/10.1002/acn3.772) — DOI 10.1002/acn3.772, PMID 31211166. Indexed Results passage discussing Table 2, smell scores by RT-QuIC status.
7. [Siderowf et al. · Cross-sectional PPMI](https://pmc.ncbi.nlm.nih.gov/articles/PMC10627170/) — DOI 10.1016/S1474-4422(23)00109-6, PMID 37059509. Indexed figure legend on age- and sex-adjusted smell percentiles.

**Search record · 15 December 2026, Europe/Rome.** [Task list v1.0 at dba58264](https://github.com/OSRPC/open-parkinsons-research/blob/dba5826439838c0c450298760859acdd9eaf5c79/research/tasks.json). PubMed, journal and registry searches combined “LRRK2 G2019S”, “Garrido”, “PPMI”, “BEAT-PD”, “TLV-0204-16”, “Sourasky”, “overlap”, “olfaction”, “seed amplification”, “inconclusive” and “longitudinal”. We checked 8–15 December alongside unrestricted historical searches. TLV-0204-16 is the study reference in the paper. We could not verify a separate public BEAT-PD registration or full registry histories. We checked both findings streams and the news archive. Prior OPR-003 drafts covered PPMI retesting and Barcelona smell comparisons. This analysis reconstructs the BEAT-PD denominator.

**Notices.** 15 December 2026. PubMed and publisher searches by title, DOI or PMID for corrections, errata, corrigenda, retractions and expressions of concern surfaced no matching material notice for these studies or the earlier OPR-003 analyses. Indexing and publication histories may be incomplete.

**Interests.** BEAT-PD reports Biogen funding, employment and possible shareholdings, plus assay patents and an Amprion affiliation. Serial PPMI authors report Amprion employment and assay patents. Human reviewers should verify the bar reading, cohort overlap and complete disclosures before reuse.
