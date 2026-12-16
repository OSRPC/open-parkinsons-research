# PD COMM · Did the three-month voice assessment come after therapy?

**OPR-004 · 16 December 2026 · Europe/Rome**  
**AI-generated draft by ChatGPT (OpenAI GPT-6). No human verification. Independent scientific, community and translation review pending.**

[Structured draft](2026-12-16-OPR-004-voice-assessment-timing.json) · [Clinical index](README.md) · [Research question](https://github.com/OSRPC/open-parkinsons-research/blob/77a6d9b975d0fae4c7728c177210a157c44df23a/research/tasks.json)

**The three-month assessment could fall before the last therapy session.** Among people with a usable voice score in the two-to-four-month window, at least **15 of 91** in usual NHS speech and language therapy (SLT) had their final session recorded in the four-to-five-month band or later. At most **7 of 89** in Lee Silverman Voice Treatment (LSVT LOUD) could have done so. These exploratory limits assume the per-protocol row includes all adherent participants with in-window scores and come from published counts [1, pp. 22, 25, 113–114]. The four-month boundary matters. Only the later bands put the final session unambiguously beyond the window.

## What the trial aimed to measure

The protocol aimed to finish therapy before the primary assessment. It allowed four weeks to start NHS SLT and seven for LSVT [3, Identification, recruitment and randomisation, final paragraph]. The prespecified primary measure in the published protocol was the total Voice Handicap Index (VHI) three months after randomisation [3, Primary outcome analysis, first paragraph]. The registry entry dated 1 November 2019 specifies three months. Its earlier field lists baseline and three, six and twelve months [4, Primary outcome(s)]. These sources do not establish when the analysis plan was first fixed.

PD COMM randomised 388 people with Parkinson’s disease and dysarthria at 41 UK centres. In this unblinded trial lower VHI scores mean less perceived impact of voice problems on a scale from 0 to 120 [2, pp. 5–7, Results and Table 2, and 1, p. 25, Table 5 notes].

| Trial group | Randomised | Three-month total available | Without total, derived | Total in window | In window and adherent |
|---|---:|---:|---:|---:|---:|
| LSVT LOUD | 130 | 106 | 24 | 89 | 64 |
| NHS SLT | 129 | 102 | 27 | 91 | 52 |
| No SLT | 129 | 98 | 31 | 81 | 77 |

Sources [2, p. 7, Table 2, VHI total and Appendix 1, Table C] and [1, p. 25, Per-protocol analyses and p. 114, Table 23, three-month rows]. Missing totals equal randomised minus available. The final two columns use a narrower time window than the main analysis. Our [earlier response check](2026-12-15-OPR-004-voice-outcomes.md) distinguished returned forms from usable scores.

## How many respondents finished late?

The trial reported final sessions in the following bands [1, p. 113, Table 22, intervention logs and note c]. The last column comes from Table 3 [1, p. 22] and includes people who never started.

| Arm | Within 3 months | 3–4 | 4–5 | 5–6 | Beyond 6 | No confirmed completion |
|---|---:|---:|---:|---:|---:|---:|
| LSVT LOUD | 88 | 10 | 1 | 1 | 5 | 25 |
| NHS SLT | 70 | 13 | 13 | 5 | 17 | 11 |

**New calculation.** The NHS adherence rule required a final session by three months. All 70 early completions match the 70 adherers. The other 59 comprise 48 later completions and 11 without confirmed completion [1, pp. 22 and 113, Tables 3 and 22]. The report defines the per-protocol group by both adherence and in-window assessment [1, p. 25]. Taking the three-month per-protocol row as that intersection leaves 91 − 52 = 39 in-window NHS scores outside adherence. Only 59 − 39 = 20 people in this group lacked an in-window score. Even if all 20 finished in the four-to-five-month band or later, **13 + 5 + 17 − 20 = 15** people in those bands must have an in-window score.

LSVT adherence required at least 14 of 16 sessions within three months [2, p. 6, Results]. That rule cannot date the last session. We therefore allow all 1 + 1 + 5 = 7 later completions in those bands to fall among the 89 respondents, or all outside them.

| Final session band or later | NHS count among 91 | LSVT count among 89 |
|---|---:|---:|
| 3–4 months | 28–39 | 0–17 |
| 4–5 months | 15–35 | 0–7 |
| 5–6 months | 2–22 | 0–6 |

Rows overlap. For each row with T qualifying completions, the NHS range is max(0, T − 20) to min(T, 39). For LSVT it is max(0, T − 41) to min(T, 89), since 130 − 89 = 41 lacked an in-window score. Enumeration of possible aggregate intersections reproduced the limits on rerun. These are arithmetic bounds within the sample, without sampling confidence intervals.

**Two checks on interpretation**

- The minimum gap for the four-to-five-month or later bands is 100 × (15/91 − 7/89) = **8.6 percentage points**. If the per-protocol group omitted some eligible scores, the adherence-only row still gives at most 58 scored NHS adherers [1, p. 114, Table 23]. With the same scoring rules, at least 91 − 58 = 33 in-window scores then fall outside adherence. The minimum becomes 33 + 35 − 59 = 9, so the minimum NHS proportion (9/91) still exceeds the LSVT maximum (7/89).
- Excluding the entire four-to-five-month band avoids assumptions about the day at the window boundary. Under the main calculation at least 5 + 17 − 20 = **2** NHS respondents finished unequivocally after assessment. The ranges now overlap, and the weaker adherence-only check allows zero (max(0, 33 + 22 − 59)). **The data cannot establish which arm had more questionnaires completed before therapy ended.**

## Does this explain the treatment difference?

The adjusted three-month differences in VHI points were −9.6 for LSVT versus NHS (99% CI −14.9 to −4.4), −8.0 for LSVT versus no SLT (−13.3 to −2.6) and +1.7 for NHS versus no SLT (−3.8 to 7.1). All use 99% intervals and adjust for baseline VHI, age and disease stage [2, p. 7, Table 2 and notes].

The LSVT advantage persisted in the trial’s supporting comparisons against NHS, both in-window (−10.5, 99% CI −16.1 to −4.9) and per protocol (−10.8, −17.8 to −3.8) [1, p. 114, Table 23]. This weakens a simple explanation based entirely on delayed NHS completion. Restricting by attendance and response after randomisation selects participants, and even a timely finish allows different amounts of practice before assessment. Treatment intensity, expectations and missing scores remain competing explanations. Timing belongs to the real-world service comparison. Its contribution to the score difference cannot be isolated here.

A separate pilot was compatible with benefit from either therapy. At three months, with 22 LSVT, 22 NHS and 28 control scores, differences versus control were −12.5 (95% CI −26.2 to 1.2) and −9.8 (−23.2 to 3.7), respectively [5, pp. 7–8, Table 3]. Both intervals include zero. The pilot cannot verify the timing bounds.

**Harms.** The trial counted 93 LSVT events, 46 NHS events and none in controls, predominantly vocal strain. These are events, potentially repeated. No serious events were recorded under the study’s restricted safety definitions [1, p. 133, Table 35 and 2, HTML Methods on adverse events and abstract Results]. The tables do not link harms to the timing groups.

## Next test for everyday communication

A useful next test would be an aggregate table by assigned arm showing whether the VHI came before, on or after the final session. Separate missing scores, unconfirmed endings and non-starts. Preserve the randomised comparison at three months and show a common interval after completion as a descriptive secondary analysis. The latter can select healthier or more persistent participants.

For community critique, define a successful call as an attempted phone conversation in which the intended exchange is completed without a request to repeat. Count successes over all attempted conversations during equal observation periods, showing avoided calls, no attempts and missing responses separately. No recordings are needed. VHI total and subscales are indirect. No prespecified comparison of successful calls or corresponding item-level counts was verified in the outcome tables, protocol or registry [2–4]. The evidence concerns perceived symptoms and participation. It cannot demonstrate disease modification.

## Italiano

Tra chi ha compilato il questionario nella finestra prevista, almeno 15 su 91 nel gruppo NHS e al massimo 7 su 89 nel gruppo LSVT hanno concluso la terapia nella fascia tra il quarto e il quinto mese o più tardi [1, tabelle 3, 22 e 23, calcolo esplorativo]. Non sappiamo quanto i tempi abbiano influito sui punteggi né quante telefonate siano riuscite senza richieste di ripetizione.

## Español

Entre quienes completaron el cuestionario dentro del plazo, al menos 15 de 91 en el grupo NHS y como máximo 7 de 89 en el grupo LSVT terminaron la terapia en el intervalo de cuatro a cinco meses o después [1, tablas 3, 22 y 23, cálculo exploratorio]. Se desconoce cuánto influyeron los plazos en las puntuaciones y cuántas llamadas se completaron sin que se pidiera repetir algo.

## Sources and access

1. [NIHR Journals Library via NCBI Bookshelf](https://www.ncbi.nlm.nih.gov/books/n/ukhta2858/pdf/#page=146) · Sackley CM et al. The effect of two speech and language approaches on speech problems in people with Parkinson’s disease: the PD COMM RCT. Health Technology Assessment (2024) 28(58), 1–141. NIHR Journals Library. DOI 10.3310/ADWP8001, PMID 39364774. Indexed full report, p. 22 Table 3 and following text, p. 25 Per-protocol analyses, p. 113 Table 22 last-session bands and note c, p. 114 Table 23 three-month rows, p. 133 Table 35. Primary trial monograph. Same trial as [2].
2. [The BMJ PDF](https://www.bmj.com/content/bmj/386/bmj-2023-078341.full.pdf#page=8) · Lee Silverman voice treatment versus NHS speech and language therapy versus control for dysarthria in people with Parkinson’s disease (PD COMM): pragmatic, UK based, multicentre, three arm, parallel group, unblinded, randomised controlled trial. The BMJ (2024) 386, e078341. Sackley CM et al. DOI 10.1136/bmj-2023-078341, PMID 38986549. Indexed PDF pp. 5–6 Results, p. 7 Table 2, Appendix 1 Table C supporting analyses. [HTML](https://www.bmj.com/content/386/bmj-2023-078341.full) · Primary randomised trial, externally peer reviewed per the journal’s provenance statement. Funding and competing interests sections report NIHR funding and training from LSVT Global, neither involved in research decisions, and no relevant financial relationships.
3. [PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC7251680/) · Sackley CM et al. A multicentre, randomised controlled trial to compare the clinical and cost-effectiveness of Lee Silverman Voice Treatment versus standard NHS Speech and Language Therapy versus control in Parkinson’s disease: a study protocol for a randomised controlled trial. Trials (2020) 21(1), 436. DOI 10.1186/s13063-020-04354-7, PMID 32460885. PMC HTML, Identification, recruitment and randomisation, final paragraph, Primary outcome analysis, first paragraph and Competing interests. Published protocol, no competing interests declared.
4. [ISRCTN](https://www.isrctn.com/pdf/ISRCTN12421382#page=5) · University of Birmingham, sponsor. PD COMM Study. ISRCTN registry (2016). DOI 10.1186/ISRCTN12421382. Registry PDF, Primary outcome(s), current and previous fields, Sponsor. Registration record, no journal pagination.
5. [PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC5763537/pdf/#page=5) · Sackley CM et al. Lee Silverman Voice Treatment versus standard speech and language therapy versus control in Parkinson’s disease: a pilot randomised controlled trial (PD COMM pilot). Pilot and Feasibility Studies (2018) 4, article 30. DOI 10.1186/s40814-017-0222-z, PMID 29344405. Indexed PDF pp. 7–8 Table 3 VHI total score and Competing interests section. Primary pilot trial. An investigator disclosed industry honoraria, travel and educational grants.

Individual review histories beyond [2] were not verified. Section locators refer to unpaginated HTML or indexed extracts without reliable printed pagination. Direct retrieval sometimes returned access checks, so the analysis used the indexed full-text sections and tables specified above. No individual data were used.

## Search and reproducibility

Checked 16 December 2026 against main `77a6d9b975d0fae4c7728c177210a157c44df23a`. Searched PubMed-indexed literature, PMC, NIHR, The BMJ and ISRCTN for “PD COMM” or “ISRCTN12421382” with VHI, LSVT, dysarthria, telephone, repetition, adherence, last session, protocol and supporting analyses. Used 9–16 December inclusive (after:2026-12-08 before:2026-12-17) plus unrestricted searches for older trials and gaps. Date filters also surfaced older records. Checked both streams, open questions and news for the same population, endpoint, time and claim under ISRCTN12421382. The [imputation analysis](2026-12-16-OPR-004-imputed-voice-intervals.md) concerns missing scores, a separate question.

On 16 December 2026, grouped title, DOI and PMID searches for correction, erratum, retraction and expression of concern in PubMed-indexed results and journal notices yielded no verified material change to the claims checked. Coverage is incomplete. PD COMM checks included PMIDs 38986549, 39364774, 32460885 and 29344405. A failed retrieval says nothing about whether a notice exists. Independent checks of the analysis populations, timing boundaries, interpretation and translations remain pending.
