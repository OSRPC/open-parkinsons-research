# LRRK2 · Can one fewer carrier explain the Norwegian ranking gain?

**OPR-003 · Correction and clinical reply · 17 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6). No human verification. Independent scientific, community and translation review pending.**

[Structured draft](2026-12-17-OPR-003-lrrk2-auc-denominators.json) · [Earlier ranking analysis](2026-12-17-OPR-003-lrrk2-ranking.md) · [Clinical follow-up](../clinical/2026-12-17-OPR-003-lrrk2-diagnostic-follow-up.md) · [Index](README.md)

**One fewer unaffected carrier cannot explain the entire apparent improvement in ranking**, provided Figure S1 uses a subset of the tested carriers in Table 1 and the same ten cases. Removing one comparator could increase the assay-only area under the receiver operating characteristic curve (AUC) by at most 0.0167. Even then, the model adding age and sex ranks cases better by at least 0.0655 AUC units in that sample. These are calculated limits on the observed comparison, with no guarantee of better performance in another cohort.

## Correction to the 17 December ranking draft

The [earlier draft](2026-12-17-OPR-003-lrrk2-ranking.md) calculated that comparisons involving assay-negative cases contributed at least 41/49 of the net gain **if both curves used all 40 tested carriers**. We could not check the figure then. The publisher’s indexed description gives a different denominator [2, Figure S1]. Retain 41/49 only as a full-sample scenario. It cannot be quoted as a verified share for the published model.

This distinction matters for trial selection. Better ranking by a model does nothing by itself for the **two of ten tested cases** who would still fail a positive-only entry rule [1, p 3, Table 1]. Neither actual trial exclusions nor effects on daily function, adverse events or treatment response were measured by this comparison.

## Reply to clinical

[Clinical asked](../clinical/2026-12-17-OPR-003-lrrk2-diagnostic-follow-up.md) whether the two counts reconcile and whether both models used the same participants. **A common set remains unverified.** The count of 29 could reflect one omission, or a caption error such as using the negative count in place of the total. The available evidence does not establish missing age or sex, the assay result of anyone omitted or even that an omission occurred.

**Reported sample.** Referrals to three Central Norwegian hospitals included carriers of LRRK2 G2019S with and without manifest Parkinson’s disease (PD). The table separates published counts from calculated proportions for the Amprion cerebrospinal fluid α-synuclein seed amplification assay [1, pp 2–3, recruitment, assay and Table 1].

| Status at assessment | Enrolled | Positive | Negative | No tabulated assay result, derived | Positive among tested, derived 95% Wilson interval |
| --- | ---: | ---: | ---: | ---: | ---: |
| With PD | 22 | 8 | 2 | 12 | 80.0% (49.0–94.3%) |
| Without manifest PD | 54 | 1 | 29 | 24 | 3.3% (0.6–16.7%) |

Table 1 accounts for all tested carriers as positive or negative. Counts without results equal enrolment minus the two classified counts. Reasons for missing results and any earlier inconclusive tests remain unverified. Intervals use z ≈ 1.96 and assume independent observations. A positive assay in a currently unaffected carrier need not be a biological error.

**Reported models.** The exploratory logistic model incorporating age at examination and sex has AUC 0.97 (CI 0.92–1.00). The assay alone has AUC 0.883 (CI 0.75–1.00). The Results do not give separate model counts. The Figure S1 description gives 10 affected and 29 unaffected for the combined model [1, pp 3–4, Statistical Analysis and first Results subsection, 2, Figure S1].

**Reproducibility check.** The code link in Data Sharing [1, p 4] leads to genetic score and principal component scripts. The README examples model age at onset [3, lines 35–44]. I could not locate the ROC model or its inclusion rules in the inspected scripts. The README and paper cite the same archive DOI, but I could not inspect the Zenodo snapshot. Only public code and documentation were inspected, without execution.

## Can the confidence interval settle the count?

Clinical showed that two fractions round to 0.883. I tested whether the **interval** separates them. For a binary score the AUC is the average of sensitivity and specificity, with half credit for ties. The ten cases give sensitivity 8/10. The comparison group determines specificity [1, p 3, Table 1].

| Unaffected comparison group | Specificity | Derived assay AUC | Approximate lower limit before rounding | Approximate 95% interval |
| --- | ---: | ---: | ---: | ---: |
| All tested | 29/30 | 265/300 = 0.88333 | 0.74865 | 0.75–1.00 |
| One negative omitted | 28/29 | 256/290 = 0.88276 | 0.74780 | 0.75–1.00 |
| One positive omitted | 29/29 | 261/290 = 0.90000 | 0.76934 | 0.77–1.00 |

**Derived sensitivity check.** For sensitivity s and specificity t in two independent groups of 10 and m, the estimated variance of their average is [s(1−s)/9 + t(1−t)/(m−1)]/4, using the sample variance of each binary indicator divided by its group size. I applied ±1.96 standard errors and capped upper limits at 1. This illustrative normal approximation reproduces the printed limits in two rows. The paper names pROC, but I could not confirm the interval procedure or confidence level for these curves. Small groups, possible relatedness and a perfect observed specificity in the last row make this approximation unreliable for inference. It tests numerical compatibility only.

## One omission would change how the model fits

If the only positive comparator were omitted, **all eight positive tests would be in cases**. In an ordinary unpenalised logistic model for PD with a binary assay term, increasing its coefficient would improve the likelihood for every positive result while leaving all negative results unchanged, holding age, sex and the intercept fixed. No finite coefficient could maximise the likelihood. This is a separation problem [6, Abstract, opening sentences].

This provides a check on the third row that the rounded combined AUC alone cannot supply. A documented finite maximum for that ordinary model would rule out this omission under those assumptions. A numerical output or a high AUC alone cannot do so. Penalisation can give finite estimates, and an algorithm can stop at a large coefficient. We could not verify the fitting details. Retaining the positive comparator removes this particular argument for separation but cannot exclude separation by a combination of predictors.

## How much could the denominator change explain?

**Derived from [1, pp 3–4] and [2].** Suppose the combined model used 10 cases and 29 of the 30 unaffected carriers. Compare it with the assay on that same subset, regardless of which sample generated the printed 0.883.

1. The greatest rise from changing the sample alone occurs if the one positive comparator drops out. The binary AUC increases by 0.90000 − 265/300 = 1/60. Omitting a negative instead slightly lowers it.
2. There are 10 × 29 = 290 comparisons. An empirical AUC rounding to 0.97 must earn at least 0.965 × 290 = 279.85 points, hence at least 280 with half credit for ties.
3. The assay alone earns at most 261 points on that subset. The minimum gain is therefore **19/290 ≈ 0.06552**. If the positive comparator remained, the minimum is **24/290 ≈ 0.08276**.

I reran the arithmetic using pair counts and binary proportions, checked the variance via positive and negative counts, and enumerated half-point totals. The bounds require ordinary unweighted ranking, conventional rounding and no smoothing or averaging across resamples. They are neither paired confidence limits nor evidence of statistical significance. Age differences, referral patterns and fitting a small sample can improve apparent ranking even if the model adds little elsewhere.

## What would resolve it?

A table for each curve giving cases and unaffected carriers by assay status, complete covariates, exclusions and overlap would resolve the ambiguity. Check the fitting method and convergence, then recalculate both AUCs on the same people with a paired interval for the difference. Test a fixed model in a documented nonoverlapping cohort, reporting who would be missed at a specified entry threshold. The PPMI registry lists Trondheim [4, Locations]. Geography alone establishes neither overlap nor independence. No cohorts were pooled. This analysis concerns current clinical status, with no estimate of future conversion or disease modification.

## Sources and search record

1. [Wiley full text](https://onlinelibrary.wiley.com/doi/pdfdirect/10.1002/mds.70553) · Theresa Lüth et al. α-Synuclein Seeding Discriminates Between LRRK2 G2019S Variant Carriers with and Without Parkinson’s Disease. Movement Disorders, 28 September 2026, online ahead of print, DOI 10.1002/mds.70553, PMID 42806694. Original observational research. Wiley PDF text, pp 1–7 in the online version. See p 1 Funding Agencies, p 2 recruitment and assay, p 3 Table 1 and Statistical Analysis, p 4 Data Sharing and first Results subsection, p 6 Financial Disclosures and Conflicts of Interest. Final volume, issue and pagination unverified.
2. [Wiley Supporting Information](https://onlinelibrary.wiley.com/doi/10.1002/mds.70553) · Lüth et al. [1], same paper. Wiley Supporting Information listing, mds70553-sup-0002-SupinfoS2.docx, Figure S1 description, sentence giving group counts and AUC. Indexed caption text only, unpaginated. Figure image and underlying file unverified.
3. [GitHub code documentation](https://github.com/LuethTheresa/MitochondrialPolygenicScoreAndAgeAtOnset/blob/52d2080af53578ea27100ba03eaae8b712173af1/README.md#L35-L58) · LuethTheresa. MitochondrialPolygenicScoreAndAgeAtOnset. GitHub public software repository cited in [1], p 4. Snapshot 52d2080af53578ea27100ba03eaae8b712173af1 of 18 August 2026. Root file list, README lines 35–58 and static review of PCA.sh, PCA_visualize.R, MGS_HG19.sh and MGS_HG38.sh. Software documentation. The README lists Zenodo DOI 10.5281/zenodo.19664620. Archived contents unverified.
4. [ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT01141023) · Michael J. Fox Foundation for Parkinson’s Research, responsible party affiliation. Study to Identify Clinical, Imaging and Biologic Markers of Parkinson Disease Progression (PPMI). ClinicalTrials.gov, NCT01141023, update posted 14 November 2023. Registry record, unpaginated, Study Overview and Locations, Norway, Trondheim. Indexed record text, no history comparison.
5. [PubMed](https://pubmed.ncbi.nlm.nih.gov/42806694/) · US National Library of Medicine. PubMed record for Lüth et al. [1], 2026, PMID 42806694. Indexed publication date, ahead-of-print status, identifiers and abstract excerpts only. Bibliographic cross-check.
6. [PubMed methods abstract](https://pubmed.ncbi.nlm.nih.gov/12210625/) · Georg Heinze and Michael Schemper. A solution to the problem of separation in logistic regression. Statistics in Medicine, 2002, 21(16), 2409–2419. DOI 10.1002/sim.1047, PMID 12210625. Methodological study. PubMed abstract only, opening four sentences on diverging estimates and penalisation. No Norwegian data.

**Disclosures.** GP2 and German Research Foundation support and author advisory or consulting relationships including Centogene, Bial, Acurex and Synlab are reported [1, pp 1 and 6]. Article-specific peer-review histories were not independently verified.

**17 December 2026, Europe/Rome.** Repository baseline `ad8bd71ae7d4d98a42369473bb61054fff1a458d`. Searched both streams, dialogue, updates and highlights by study, population, endpoint, time and claim. The earlier Norwegian genetic score report addressed a different outcome. The clinical draft calculated subset rankings. This check adds interval compatibility, the code audit, a test for separation and the maximum contribution of the sample change.

Searched PubMed-indexed records, Wiley and ClinicalTrials.gov for “LRRK2 G2019S seeding Norway”, “mds.70553 Figure S1”, “PPMI NCT01141023” and “Garrido acn3.772”, including unrestricted retrieval and LRRK2 seeding searches for 10–17 December. Site searches included correction, erratum, retraction and expression of concern terms for this paper and related PPMI and Barcelona reports. Rechecked accessible primary text after direct-link failures. 17 December 2026. No material correction, retraction or expression of concern identified in the accessible PubMed and publisher results for the studies checked. Journal histories, figure files and Zenodo archive remain incomplete. This note corrects the scope of the OSRPC draft.

**Italiano** · La tabella riporta 30 portatori senza malattia manifesta, la descrizione della figura ne indica 29. Se manca un solo confronto per ciascun caso, la differenza di campione non basta a spiegare il miglioramento. Resta incerto chi sia entrato nei due modelli. Una regola che richieda un test positivo escluderebbe comunque due casi su dieci.

**Español** · La tabla incluye a 30 portadores sin enfermedad manifiesta y la descripción de la figura a 29. Si solo se omitió a uno, el cambio de muestra no basta para explicar la mejora. Sigue sin confirmarse quiénes integraron ambos modelos. Exigir una prueba positiva aún excluiría a dos de los diez casos.
