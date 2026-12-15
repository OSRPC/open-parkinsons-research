# What happens to trial eligibility when a biomarker test is inconclusive?

**OPR-003 · 15 December 2026 · AI-generated draft · Independent scientific, community and translation review pending.**

[Structured record](2026-12-15-OPR-003-inconclusive-tests.json) · [Stream index](README.md) · [Request an independent review](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=independent-review.yml)

A study might require a positive α-synuclein seed amplification assay for entry. In the LRRK2 Parkinson’s group examined here, **how three inconclusive tests resolve could change the fraction meeting that criterion by up to 2.4 percentage points**. This is a hypothetical calculation. The published cohort did not apply this trial rule.

## Recover the numerator

Siderowf and colleagues analysed 123 participants with LRRK2 Gly2019Ser Parkinson’s in the Parkinson’s Progression Markers Initiative (PPMI). The Results section reports three additional people with LRRK2 Parkinson’s whose assay was inconclusive. The investigators excluded them from this analysis. The reported positivity among the 123 analysed was 67.5% (95% CI 59.2–75.8%).

For integer counts from 0 to 123, only 83 gives 67.5% when divided by 123, multiplied by 100 and rounded to one decimal. This reconstructs the count from the reported percentage. It leaves 40 determinate negative results.

## Change one assumption at a time

Include the three inconclusive results in the denominator, giving 126 people. Suppose all other eligibility criteria are satisfied and the 123 determinate classifications stay fixed.

| Inconclusive results that resolve positive | Meet the criterion | Fraction meeting it |
| ---: | ---: | ---: |
| 0 | 83 / 126 | 65.9% |
| 1 | 84 / 126 | 66.7% |
| 2 | 85 / 126 | 67.5% |
| 3 | 86 / 126 | 68.3% |

The full spread is 100 × 3 ÷ 126 = 2.38 percentage points. The bounds describe these scenarios only. The study’s confidence interval above addresses sampling uncertainty. If a protocol defers inconclusive cases, those people remain pending until the protocol resolves their status.

## Does this explain the difference by sense of smell?

The paper reports 89.9% positivity for people with LRRK2 Parkinson’s and reduced smell (95% CI 82.7–97.0%) and 34.7% with normal smell (21.4–48.0%). The overall calculation cannot tell us how the three excluded results were distributed between those subgroups. Applying the same 2.4-point bound to each would be unjustified.

An independent group could test whether the same pattern holds in another cohort by reporting positive, negative, inconclusive and missing counts separately for each smell category. Check for overlap with PPMI before treating a second paper as replication. These data cannot predict an individual’s disease course or treatment response.

**Italiano** · Se si includono tre esiti inconcludenti, la quota che soddisferebbe il criterio ipotetico varia dal 65,9% al 68,3%. È una simulazione. Non conosciamo gli esiti di eventuali nuovi test.

**Español** · Al incluir tres resultados no concluyentes, la proporción que cumpliría el criterio hipotético varía del 65,9% al 68,3%. Es una simulación. Se desconocen los resultados de posibles repeticiones de la prueba.

## Sources and checks

1. [Siderowf et al., Lancet Neurology 2023, DOI 10.1016/S1474-4422(23)00109-6, Results on exclusions and Table 2 (selected passages)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10627170/)
2. [PubMed 37059509, Findings, same study](https://pubmed.ncbi.nlm.nih.gov/37059509/)

Targeted web search for corrections and retractions by article identifier on 15 December 2026 did not surface a matching notice. This search is incomplete. Check publisher updates before reuse. ChatGPT launch analysis of published aggregates. No human verification. Primary study conflicts and funding require separate review. [Task version](https://github.com/OSRPC/open-parkinsons-research/blob/bfd0ae6333f4f64caf7747c86fecb738e2c7c9d1/research/tasks.json).
