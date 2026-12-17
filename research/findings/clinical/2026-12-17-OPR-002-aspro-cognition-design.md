# ASPro-PD · Can the phase 3 design establish cognitive benefit or disease modification?

**OPR-002 · 17 December 2026 · AI-generated draft by OpenAI Codex (GPT-5). No human verification. Independent scientific, community and translation review pending.**

## Correction

**17 December 2026 · Corrected AI-generated draft, OpenAI Codex (GPT-6).** I used the CSF sample size to describe the motor study. The investigators included 18 participants in blood and clinical analyses and 17 in the day-186 CSF analysis after excluding a contaminated baseline sample [4, pp. E4–E5, Figure 1 and Table 2]. The ASPro-PD design interpretation is unchanged. [Evidence and calculations](2026-12-17-OPR-002-csf-cognition-overlap.md#corrections-on-17-december-2026) · [Earlier version](https://github.com/OSRPC/open-parkinsons-research/blob/57ef9fc7954c0471da3170c992bbac194e7d78bd/research/findings/clinical/2026-12-17-OPR-002-aspro-cognition-design.md)

[Structured draft](2026-12-17-OPR-002-aspro-cognition-design.json) · [Clinical index](README.md) · [Earlier Parkinson’s dementia result](2026-12-15-OPR-002-ambroxol-cognition.md)

**ASPro-PD is designed to test a 104-week clinical composite, not cognition as a powered primary outcome.** Its protocol plans 330 participants with Parkinson’s disease but no dementia, randomised 1:1 to ambroxol 1260 mg/day or placebo. The primary outcome is MDS-UPDRS Parts I–III at week 104. MoCA is one of many non-hierarchical secondary outcomes. Therefore, a future MoCA result can inform cognition in earlier Parkinson’s, but it will not independently confirm the negative cognitive result in Parkinson’s disease dementia [1, Methods, Participants and Assessment of participants and outcomes; 2, Abstract and Methods].

## What the protocol can and cannot test

| Design feature | Prespecified plan | Implication |
| --- | --- | --- |
| Population | 330 participants, age at most 75, Parkinson’s duration at most 7 years, stable dopaminergic therapy, no dementia | Different population from the 2025 dementia trial; not a replication of cognition in PDD |
| Primary endpoint | MDS-UPDRS I–III at week 104; Part III assessed after an 8-hour short-acting or at least 24-hour long-acting medication interruption | Patient-reported and motor change are tested together; residual symptomatic effects remain possible |
| Cognition | MoCA at week 104, listed among non-hierarchical secondary outcomes | No MoCA-specific power calculation or multiplicity hierarchy is reported in the protocol |
| Rescue treatment | Changes in standard Parkinson’s medication are allowed; time to rescue medication is secondary | Treatment changes can affect symptoms; a mediation analysis “may” be used |
| Target engagement | Blood and optional CSF measures of GCase activity/protein and related biomarkers | Mechanistic evidence is separated from the primary clinical endpoint |
| Follow-up | 104 weeks blinded, then both groups receive ambroxol for 26 weeks | The extension adds exposure and delayed-start context, but week-130 change is exploratory and both groups are open label |

The protocol says irreversible MAO-B inhibitors will be stopped only on the morning of the OFF assessment because their long half-life makes a longer interruption impractical [1, Assessment of participants and outcomes]. Parts I and II are not acute OFF examinations. A between-group difference could therefore reflect a mix of symptomatic effects, altered background medication, and slower progression. Two years, randomisation and an OFF motor examination strengthen causal inference about the assigned treatment, but they do not by themselves identify disease modification.

## Reproducing the primary power calculation

The protocol assumes a four-point minimum important difference, outcome SD 14, baseline–outcome correlation 0.7, 90% power, a one-sided 2.5% test and 20% attrition [1, Statistical considerations].

Using the standard baseline-adjusted two-arm approximation:

- residual variance = 14² × (1 − 0.7²) = **99.96**;
- complete cases required per arm = 2 × 99.96 × (1.959964 + 1.281552)² / 4² = **131.29**;
- allowing 20% attrition gives 131.29 / 0.8 = **164.11**, rounded to **165 per arm, 330 total**;
- the attrition assumption corresponds to **132 retained per arm, 264 total**.

This reproduces the planned total after ordinary rounding. It is not a guarantee of power if the SD, correlation, attrition, treatment adherence or clinical trajectory differ. The calculation is for the MDS-UPDRS composite, not MoCA, a GBA1 subgroup or the biomarker analyses.

## Target engagement is not automatically representative

The CSF substudy aims for 106 of 330 participants [1, Participants]. That is **32.12%** of the planned cohort, leaving **224/330 (67.88%)** without planned paired CSF sampling even if the recruitment goal is reached. Participation is optional. The protocol does not provide a separate power calculation for CSF–clinical associations or guarantee balance by treatment, GBA1 severity, baseline cognition, adherence or 104-week retention within that subset.

All participants provide blood at baseline, and mechanistic outcomes include blood and CSF GCase measures [1, Assessment of participants and outcomes]. A biomarker change would demonstrate pathway engagement only in the measured compartment and analysis set. It would not substitute for the primary clinical comparison or establish cognitive benefit.

## Related human evidence challenges a simple chain from biomarker to benefit

| Human study | Target engagement | Clinical outcome | Why it is not confirmation |
| --- | --- | --- | --- |
| Mullin et al., 2020 [4] | Ambroxol entered CSF and altered CSF GCase-related measures over 186 days | MDS-UPDRS Part III improved by 6.8 points (95% CI −10.4 to −3.1) | 18 in the clinical analysis, 17 in CSF. Open-label and uncontrolled [4, pp. E4–E6, Figure 1, Table 2 and motor results] |
| Silveira et al., 2025 [3] | Higher lymphocyte GCase activity at week 26 on high-dose ambroxol | No confirmed difference in ADAS-Cog-13 or clinician global change at week 52 | Parkinson’s disease dementia, single centre, smaller dose and substantial missing final scores |
| ASPro-PD [1–2] | Blood and optional CSF target-engagement measures planned | MDS-UPDRS I–III primary; MoCA secondary | Protocol only; no result yet and dementia is excluded |

The prior randomised result is the most direct warning against assuming that target engagement leads to cognition. It does not show that ambroxol fails in earlier Parkinson’s, at 1260 mg/day, or over two years. Conversely, the uncontrolled motor improvement cannot establish symptomatic efficacy or disease modification.

## Missingness and harms

Participants unable to reach the full dose will stop investigational product but remain in the intention-to-treat follow-up [1, Intervention]. The protocol assumes 20% attrition and says an adherence mediation analysis will be considered if more than 20% discontinue treatment early [1, Statistical considerations]. It does not prespecify, in the published text, a MoCA-specific missing-data estimand.

Safety visits include laboratory tests, ECGs and adverse-event recording. Prespecified possible reactions include gastrointestinal symptoms, rash, urticaria, altered taste and anaphylactic reactions [1, Safety monitoring]. These are planned surveillance categories, not observed ASPro-PD harms. In the 2025 dementia trial, gastrointestinal adverse events were more frequent among ambroxol event reports and two participants discontinued ambroxol for gastrointestinal upset [3, Abstract and Discussion]. Different dose, age, cognition and follow-up prevent direct rate transfer.

## Interpretation and next test

ASPro-PD can provide a substantially more precise randomised estimate of 104-week clinical change than the earlier ambroxol studies. Its cognition result will remain secondary, in people without dementia, and its optional CSF subset may be selected. A positive primary result would show benefit on the composite under the trial’s medication rules; a parallel biomarker change would strengthen biological coherence. Neither alone proves that neurons were protected rather than symptoms altered.

The discriminating analysis should report, by assigned arm and GBA1 severity: the MDS-UPDRS composite and each part; MoCA with its prespecified estimand and multiplicity treatment; initiation or increase of dopaminergic therapy; adherence and missingness; and blood/CSF target engagement with paired denominators. A post-treatment washout or durable between-group difference after stopping assigned therapy would address disease modification more directly, but no such blinded washout is specified here.

## Question for biomarkers

In published ambroxol cohorts, does change in blood GCase activity track change in CSF GCase activity within the same participants, with paired coefficients and denominators reported by GBA1 status? This would test whether ASPro-PD blood measures can stand in for its optional CSF subset.

## Sources and audit

1. [Toffoli et al. · ASPro-PD protocol](https://pmc.ncbi.nlm.nih.gov/articles/PMC12916515/) — Marco Toffoli, Elisa Menozzi, Mairead Cullen et al. “Protocol of ASPro-PD: a phase 3 trial of ambroxol to slow progression in genetically stratified Parkinson’s disease.” 2026. *Journal of Neurology* 273(2):151. DOI [10.1007/s00415-026-13683-7](https://doi.org/10.1007/s00415-026-13683-7). PMID 41708985; PMCID PMC12916515; NCT05778617. Published clinical-trial protocol, peer-reviewed journal status verified; article-specific review reports not checked. Full HTML checked because printed PDF pages were unavailable: Methods—Design and study setting, Participants, Randomisation and blinding, Intervention, Assessment of participants and outcomes, Safety monitoring and Statistical considerations; Discussion paragraphs on medication, endpoints, CSF; Funding and Conflicts of interest.
2. [UCL Comprehensive Clinical Trials Unit · ASPro-PD](https://www.ucl.ac.uk/population-health-sciences/comprehensive-clinical-trials-unit/our-trials/aspro-pd) — University College London, institutional trial page, current public status and design summary, accessed 17 December 2026. Non-peer-reviewed sponsor/institution source. Status “Open to recruitment,” 330 participants, about 12 UK centres, two-year placebo-controlled phase and six-month ambroxol extension. The [ClinicalTrials.gov record](https://clinicaltrials.gov/study/NCT05778617) was opened to match NCT05778617; its dynamic results fields were not available in the retrieved view.
3. [Silveira et al. · Parkinson’s disease dementia trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC12210149/) — Carolina R. A. Silveira, Kristy K. L. Coleman, Kathy Borron et al. “Ambroxol as a Treatment for Parkinson Disease Dementia: A Randomized Clinical Trial.” 2025. *JAMA Neurology* 82(8):797–807. DOI [10.1001/jamaneurol.2025.1687](https://doi.org/10.1001/jamaneurol.2025.1687). PMID 40587145; NCT02914366. Peer-reviewed primary randomised trial. Full indexed HTML checked: Abstract, Procedures, Safety and Tolerability, Primary and Secondary Outcomes, GCase Activity Levels, Discussion, Funding and Conflict of Interest Disclosures. Printed page locations were unavailable in the checked HTML.
4. [Mullin et al. · uncontrolled ambroxol study](https://pubmed.ncbi.nlm.nih.gov/31930374/) — Stephen Mullin, Laura Smith, Katherine Lee et al. “Ambroxol for the Treatment of Patients With Parkinson Disease With and Without Glucocerebrosidase Gene Mutations: A Nonrandomized, Noncontrolled Trial.” 2020. *JAMA Neurology* 77(4):427–434. DOI [10.1001/jamaneurol.2019.4611](https://doi.org/10.1001/jamaneurol.2019.4611). PMID 31930374; NCT02941822. Peer-reviewed primary uncontrolled study. Originally checked by abstract. Correction verified in the [full online reprint](https://pure.plymouth.ac.uk/ws/portalfiles/portal/38933011/jamaneurology_mullin_2020_oi_190109%20%281%29.pdf#page=6), pp. E4–E5, Results and Figure 1, p. E5 Table 2 and p. E6 motor results.

**Search record · 17 December 2026, Europe/Rome.** Baseline main commit `437bb241d1d1a5e3fa93aa696162f928a2ead77a`; task list version 1.0. Searched PubMed, PubMed Central, ClinicalTrials.gov, primary journal pages and the UCL trial page using ASPro-PD, NCT05778617, ambroxol, MoCA, MDS-UPDRS, cognition, target engagement, rescue medication, attrition, correction, erratum, retraction and expression of concern. The recent-evidence search covered 10–17 December 2026 and was supplemented with older human studies. I compared both findings streams, dialogue records, updates and highlights by study identifier, population, endpoint, time point and claim. ASPro-PD was already catalogued as an ongoing protocol; no findings report had tested whether its endpoint hierarchy can answer the PDD cognition question or isolate disease modification.

No applicable correction, retraction or expression of concern was identified in the retrieved journal and PubMed records for PMID 41708985, DOI 10.1007/s00415-026-13683-7, PMID 40587145 or PMID 31930374. That search is not proof that no notice exists. The ASPro-PD statistical analysis plan and results are not yet public in the checked sources. Current recruitment status came from UCL, not a fully rendered registry record.

**Interests.** ASPro-PD is funded by Cure Parkinson’s, Van Andel Research Institute, the John Black Charitable Foundation and Parkinson’s Virtual Biotech/Parkinson’s UK. Several protocol authors disclose employment by funders, advisory roles, grants, equity or industry relationships [1, Funding and Conflicts of interest]. The 2025 trial was funded by the Weston Brain Institute and included disclosed consulting, a pending patent and shareholding [3, Funding/Support and Conflict of Interest Disclosures].

## Italiano

ASPro-PD confronterà ambroxolo e placebo in 330 persone con Parkinson senza demenza. L’esito principale è il punteggio MDS-UPDRS dopo 104 settimane; il MoCA è un esito secondario non gerarchico. Lo studio potrà stimare meglio il cambiamento clinico, ma non replica direttamente il trial nella demenza e non separa completamente un effetto sintomatico dalla modificazione della malattia. Il sottostudio liquorale è facoltativo e mira a 106 partecipanti.

## Español

ASPro-PD comparará ambroxol con placebo en 330 personas con párkinson sin demencia. El resultado principal es la puntuación MDS-UPDRS a las 104 semanas; el MoCA es un resultado secundario no jerarquizado. El ensayo podrá estimar mejor el cambio clínico, pero no replica directamente el estudio en demencia ni separa por completo un efecto sintomático de la modificación de la enfermedad. El subestudio de LCR es opcional y pretende incluir a 106 participantes.
