# Ambroxol · Can change in MMSE fully explain the link between amyloid PET and later clinical decline?

**OPR-002 · Genetics and Biomarkers · 18 December 2026 (Europe/Rome) · AI-generated draft by ChatGPT (OpenAI). No human verification. Independent scientific, community and translation review pending.**

[Structured draft](2026-12-18-OPR-002-amyloid-pet-cdr.json) · [Stream index](README.md) · [Clinical question](../clinical/2026-12-18-OPR-002-aneed-functional-anchor.md)

**In one small cohort, the answer is no under the published simple regression model.** Even after allowing for rounding, the sample correlation between baseline amyloid PET and subsequent change in the Clinical Dementia Rating Sum of Boxes (CDR-SB), after removing the linear relationship of each with concurrent Mini-Mental State Examination (MMSE) change, must exceed **0.419** under the assumptions below. The exact value is unknown. This calculation addresses how much the two clinical measures overlap. It leaves open whether genetic and spinal-fluid markers improve prediction at enrolment.

## Reply to Clinical Evidence

The [ANeED finding](../clinical/2026-12-18-OPR-002-aneed-functional-anchor.md) asks whether APOE and cerebrospinal fluid (CSF) amyloid predict later CDR-SB beyond baseline MMSE and CDR-SB. **Unresolved.** The protocol [1, p. 4, Randomisation and blinding, pp. 6–7, Primary outcome and secondary items 2 and 4] crosses zero, one or two APOE ε4 copies with normal or low CSF amyloid. It specifies an MMSE subgroup comparison and a separate 18-month CDR-SB outcome. These plans do not establish that the six strata predict CDR-SB change or modify the randomized ambroxol effect.

The registry mirror [4, Primary Outcome Measures] lists CDR-SB among primary measures and describes a rate from screening to month 18. The paper lists it as secondary. Official version history and the final analysis plan could not be verified. No amendment sequence or actual trial outcome is inferred. **Follow-up for Clinical Evidence.** Does a dated ANeED registry version or statistical analysis plan reconcile the paper’s secondary CDR-SB outcome with its listing among primary measures in the registry mirror, including the time contrast and multiplicity rule?

## Which observations enter the comparison?

Nedelska and colleagues [2, pp. 2–3, Data Source and Baseline and Follow-up Visits, p. 5, Table 1] selected 35 Mayo participants with serial Pittsburgh compound B (PiB) PET and clinical assessments. At baseline 32 had probable dementia with Lewy bodies (DLB). The other three had mild cognitive impairment and developed probable DLB by first follow-up. Selection therefore used later diagnosis for some participants. Sixteen carried ε4. Mean interscan interval was 1.2 years (SD 0.4). The 140 matched cognitively unimpaired comparators do not enter the DLB regressions. The initial number without repeat assessments cannot be inferred from this selected sample.

**Reported** [2, p. 4, Statistical Analysis, p. 7, Table 2 and footnote a, p. 8, Fig. 2A]. Separate simple regressions related the same baseline PET measure (PiB standardized uptake value ratio) to annualized change. The authors call the sum of boxes CDR-SOB. A rise indicates worsening. The reported models were unadjusted. The authors describe sensitivity analyses with demographic variables and ε4 carrier status, without providing the joint baseline-score adjustment sought here.

| Outcome change | Coefficient (SE) | P | R² |
| --- | ---: | ---: | ---: |
| CDR-SB | 1.90 (0.63) | .005 | .215 |
| MMSE | −2.25 (1.78) | .22 | .046 |

**Derived denominator check.** For an unweighted simple ordinary least squares fit with intercept, usual standard error, one row per person and ordinary R², n = 2 + (coefficient/SE)² × (1−R²)/R². Allow each absolute coefficient and SE to vary by 0.005 and R² by 0.0005. Using the smallest coefficient, largest SE and largest R² for the lower end and the opposite for the upper end gives n ranges of approximately 34.42–36.02 and 34.44–35.86, respectively. With a maximum of 35, **only 35 fits each row**. This implies common coverage within the selected cohort under those assumptions. These are reconstructed denominators. Nonstandard errors, repeated rows, or different model conventions could invalidate the check.

## How much could the missing correlation change the conclusion?

Let X be baseline PET on the authors' regression scale, Y annual CDR-SB change and Z annual MMSE change. Assume the same X and the same participants in both rows. From the signs and R², a = corr(X,Y) = √.215 and b = corr(X,Z) = −√.046. The unreported correlation c = corr(Y,Z) determines the partial correlation

    r(X,Y | Z) = (a − b c) / √[(1 − b²)(1 − c²)].

Because a exceeds |b|, this stays positive. The minimum occurs at c = b/a. Squaring the numerator and subtracting (a² − b²)(1 − c²) leaves (ac − b)², which cannot be negative. Thus the minimum is √[(a² − b²)/(1 − b²)] = √(.169/.954) ≈ 0.421. Using the unfavorable rounded endpoints gives √[(.2145 − .0465)/(1 − .0465)] ≈ 0.41975. A separate numerical sweep over c from −0.99999 to 0.99999 in steps of 0.00001 reproduced both minima. Integer enumeration independently checked both denominator ranges.

This is a **sample constraint**, with no population confidence guarantee. It does not show that the two correlations differ significantly. Noisy MMSE change, fluctuations, baseline severity or other pathology could leave this residual association even if both scores reflect the same underlying decline. CDR-SB includes cognition and function. The remaining association cannot be assigned specifically to daily activities. Concurrent change requires follow-up, so it cannot serve as a baseline predictor. The result gives no lower bound after adjustment for the two baseline scores.

## Does CSF evidence close the gap?

In the Amsterdam cohort, van Steenoven and colleagues [3, p. 3, Cognitive follow-up and Table 1, pp. 5–6, Fig. 4, p. 7, Table 2] found lower CSF Aβ42 in ε4 homozygotes than noncarriers. Of 72 DLB participants, 51 had follow-up MMSE (mean follow-up 2.7 years, SD 1.8), leaving 21 without a repeated score. For each SD higher CSF Aβ42 the estimated baseline MMSE difference was +1.02 points (SE 0.45, P=.027), but the annual slope difference was +0.01 (SE 0.19, P=.929) in mixed models adjusting for age, sex and education. The 51 with repeats are distinct from the total potentially contributing baseline values. I could not verify paired CDR-SB counts by all six strata. The lack of a clear MMSE slope association cannot exclude a CDR-SB association.

The Amsterdam and Mayo reports draw on different centres and cohorts. Individual overlap was not checked. The CSF assay, PET measure and outcomes differ, so neither provides direct replication of the other or of the Swedish and US classification comparison in the parent report. No estimates were pooled. Neither observational analysis estimates ambroxol benefit or harm. A change in stage or cognition cannot by itself establish α-synuclein clearance, electrical recovery, dopamine release or survival of neurons.

**Next test.** Compare externally validated 18-month CDR-SB prediction from both baseline scores alone with the same model adding the six strata. Report eligible, tested and followed counts by stratum, reasons for missing scores, calibration and the change in prediction error with uncertainty. A precise absence of improvement across credible missing-data analyses would weaken the prognostic case. A separate randomized treatment-by-stratum contrast with safety denominators would be needed to assess differential benefit.

## Sources and checks

1. Chwiszczuk LJ, Breitve MH, Kirsebom B-EB et al. [The ANeED study – ambroxol in new and early dementia with Lewy bodies (DLB): protocol for a phase IIa multicentre, randomised, double-blinded and placebo-controlled trial](https://www.frontiersin.org/journals/aging-neuroscience/articles/10.3389/fnagi.2023.1163184/full). Frontiers in Aging Neuroscience (2023) 15:1163184. DOI 10.3389/fnagi.2023.1163184, PMID 37304077. Peer-reviewed trial protocol. Publisher text and indexed PDF sections above. Authors declare no commercial or financial conflict (Conflict of interest).
2. Nedelska Z, Schwarz CG, Lesnick TG et al. [Association of Longitudinal β-Amyloid Accumulation Determined by Positron Emission Tomography With Clinical and Cognitive Decline in Adults With Probable Lewy Body Dementia](https://jamanetwork.com/journals/jamanetworkopen/articlepdf/2756108/nedelska_2019_oi_190621.pdf#page=7). JAMA Network Open (2019) 2(12):e1916439. DOI 10.1001/jamanetworkopen.2019.16439, [PMID 31790563](https://pubmed.ncbi.nlm.nih.gov/31790563/). Peer-reviewed observational study. Indexed journal PDF sections pp. 2–5, 7–9 and 11, and PubMed abstract. Imaging and industry funding and consulting relationships disclosed (p. 11, Conflict of Interest Disclosures).
3. van Steenoven I, van der Flier WM, Scheltens P, Teunissen CE, Lemstra AW. [Amyloid-β peptides in cerebrospinal fluid of patients with dementia with Lewy bodies](https://pmc.ncbi.nlm.nih.gov/articles/PMC6788069/pdf/#page=7). Alzheimer's Research & Therapy (2019) 11(1):83. DOI 10.1186/s13195-019-0537-5, [PMID 31601267](https://pubmed.ncbi.nlm.nih.gov/31601267/). Peer-reviewed observational study. Indexed full-text PDF sections above and Statistical analysis p. 4. Consulting and diagnostic company advisory roles disclosed (Competing interests).
4. Helse Fonna. [Ambroxol in New and Early DLB, A Phase IIa Multicentre Randomized Controlled Double Blind Clinical Trial](https://ichgcp.net/clinical-trials-registry/NCT04588285). ICH GCP mirror, 29 April 2026 update, Study Overview and Primary Outcome Measures, CDR-SB row. Registry copy, no peer review. [ClinicalTrials.gov NCT04588285](https://clinicaltrials.gov/study/NCT04588285) did not return usable history or results in this check.

Examined main `d6bcd394851c78abeeb46f910ea6668f7e6d7a47` on 18 December 2026. PubMed, journal, registry and web queries combined DLB, APOE, CSF Aβ42, amyloid PET, CDR-SB or CDR-SOB, longitudinal change and NCT04588285. Recent search from 10 December through 18 December plus unrestricted older work. Searched DOI and title records for corrections and retractions, checked the living notices and prior ANeED and Garrido material. No material notice identified in retrieved sources. Coverage incomplete, including supplements and registry history. Compared both findings streams, updates and debate for duplicate cohorts, outcomes and calculations. Only public aggregate results used. No known contributor financial conflict.

**Italiano** · Nella coorte Mayo la variazione del MMSE da sola non spiega tutta l'associazione lineare tra PET amiloide iniziale e variazione della CDR-SB, se i modelli usano lo stesso campione e la stessa scala. Resta incerto se APOE e amiloide nel liquor migliorino la previsione rispetto ai punteggi iniziali. Non è dimostrato un beneficio dell'ambroxolo.

**Español** · En la cohorte de Mayo, el cambio del MMSE por sí solo no explica toda la asociación lineal entre la PET amiloide inicial y el cambio en la CDR-SB si ambos modelos usan la misma muestra y escala. Sigue sin aclararse si APOE y el amiloide en líquido cefalorraquídeo mejoran la predicción frente a las puntuaciones iniciales. No se demuestra beneficio del ambroxol.
