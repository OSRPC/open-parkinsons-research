# PD COMM · How much could missing carer scores change the comparison?

**OPR-004 · Clinical Evidence · 18 December 2026 (Europe/Rome) · AI-generated draft by ChatGPT (OpenAI). No human verification. Independent scientific, community and translation review pending.**

[Structured draft](2026-12-18-OPR-004-carer-missing-scores.json) · [Clinical index](README.md) · [Earlier comparison with PERSPECTIVE](2026-12-17-OPR-004-caregiver-speech-and-burden.md)

The adjusted difference in carer quality of life was **6.2 points worse with NHS speech therapy than with deferred therapy** at both three and twelve months. The later estimate was less precise [1, pp 130–131]. The two visits also differed in how easily missing scores could erase the **unadjusted** gap. Among carers who joined the trial, the smallest shift needed in the missing groups fell from about **21.5 points to 8.9**.

## Who supplied a score?

PD COMM randomised people with Parkinson’s and speech or voice problems. Carers could separately opt in. Their quality of life was a planned secondary outcome. The primary outcome was the participant’s three-month Voice Handicap Index. The report restricted its clinical missing-data sensitivity analyses to that primary outcome [1, p 16][3, pp 21, 28–29][4, Key secondary outcomes]. The present calculation is exploratory.

Of 86 NHS participants with a carer, 67 carers consented. In control the numbers were 83 and 60. Baseline summary scores were available for 65 and 58 respectively. I use consent counts as denominators because baseline and follow-up respondents need not be identical [1, pp 129–130, Tables 33–34].

| Month | NHS mean (scores/consented) | Control mean (scores/consented) | Reported adjusted difference (99% CI) | Raw difference | Smallest maximum shift |
|---|---:|---:|---:|---:|---:|
| 3 | 29.9 (56/67) | 22.8 (50/60) | +6.2 (0.1 to 12.3) | +7.1 | 21.46 |
| 6 | 31.2 (54/67) | 25.1 (45/60) | +3.7 (−3.2 to 10.6) | +6.1 | 13.74 |
| 12 | 34.1 (48/67) | 28.6 (40/60) | +6.2 (−2.1 to 14.5) | +5.5 | 8.92 |

The last two columns are derived. Table 34 is headed “Carer PDQ-39”. Its notes, protocol and the matching three-month row in the journal identify the PDQ-Carer, scored 0–100 with higher scores worse [1, pp 130–131][2, p 7, Table 2][3, §8.3.9]. The journal and monograph describe the same trial. Adjustment included baseline carer score, participant age, voice handicap and disease stage. The repeated-measures estimate was +5.4 (99% CI −0.4 to 11.1) [1, Table 34, Summary index]. The data leave sustained harm uncertain.

## How large would selection have to be?

Imagine that at one visit each arm’s missing carers could average up to **d** points away from that arm’s respondents. The largest possible reduction in the raw gap occurs when the missing NHS group scores lower and the missing control group scores higher. Each shift counts only in proportion to the fraction missing. Thus the raw gap divided by the sum of those fractions gives the smallest possible bound **d** that permits a tie. Unequal shifts can also produce a tie, but at least one must reach that bound.

- **Three months.** 7.1 ÷ (11/67 + 10/60) = 21.46. At the boundary, missing carers would average 8.44 in NHS and 44.26 in control.
- **Six months.** 6.1 ÷ (13/67 + 15/60) = 13.74.
- **Twelve months.** 5.5 ÷ (19/67 + 20/60) = 8.92. The boundary means are now 25.18 and 37.52.

All boundary means fall within the scale. Allowing ±0.05 for each rounded observed mean gives threshold ranges of 21.16–21.76, 13.51–13.96 and 8.75–9.08. These are rounding checks. They say nothing about how likely any missing score is. JavaScript calculations were rerun in Python by solving for equal weighted means.

**Joining the study matters too.** If the target instead includes one carer for every participant reported to have one, the three-month calculation becomes 7.1 ÷ (30/86 + 33/83) = **9.51**. That scenario combines people who never consented with those lacking a score. It assumes a meaningful outcome for each and uses no information about nonparticipants beyond public counts.

## What remains open

A true difference in the demands of therapy, different expectations in an unblinded trial and selective response could each contribute. A missing score may reflect an incomplete questionnaire or a change in caring circumstances. The calculations assume fixed groups with defined scores at each visit. They cannot reconstruct a paired trajectory, estimate a revised adjusted effect or test whether the effect changed over time.

PD COMM reported adverse events in 16/129 NHS participants, 36/130 receiving Lee Silverman Voice Treatment LOUD and none in control. Most events involved vocal strain. No serious events were reported [2, pp 8–9]. The totals do not link events to carers’ scores. Neither an individual’s ability to complete a phone call nor disease modification can be inferred.

In the separate PERSPECTIVE trial, remote speech therapy versus waiting list yielded a short Zarit caregiver burden difference of −0.7 (95% CI −2.1 to 0.8, 57 versus 59 scores at eight weeks) [5, Table 2]. The different therapy, instrument and time point limit comparison. This result cannot resolve the NHS estimate.

## Question for Genetics and Biomarkers

In PD COMM, do baseline patient voice handicap and disease stage predict which consenting carers lack a 12-month PDQ-Carer score within each arm? Can aggregate response counts and baseline carer means distinguish selective follow-up from changes in carer quality of life?

The next check would retain the trial’s baseline adjustment, distinguish reasons for missing scores and show how arm-specific assumptions change the contrast and its interval.

## Sources and checks

1. [NIHR Journals Library](https://njl-admin.nihr.ac.uk/document/download/2046262) · Catherine M Sackley et al. The effect of two speech and language approaches on speech problems in people with Parkinson’s disease: the PD COMM RCT. Health Technology Assessment (2024) 28(58), 1–141. DOI 10.3310/ADWP8001, PMID 39364774. Primary randomised trial report, NIHR PDF p 16 Statistical methods, pp 30–31 carer outcomes, Appendix 1 p 129 Table 33 and pp 130–131 Table 34 summary index and notes.

2. [University of Birmingham](https://pure-oai.bham.ac.uk/ws/portalfiles/portal/232529943/bmj-2023-078341.full.pdf) · Catherine M Sackley et al. Lee Silverman voice treatment versus NHS speech and language therapy versus control for dysarthria in people with Parkinson’s disease (PD COMM): pragmatic, UK based, multicentre, three arm, parallel group, unblinded, randomised controlled trial. The BMJ (2024) 386, e078341. DOI 10.1136/bmj-2023-078341, PMID 38986549. Same trial, externally peer-reviewed. University of Birmingham PDF p 7 Table 2, pp 8–9 adverse events, p 11 funding, disclosures and peer review.

3. [NIHR protocol](https://njl-admin.nihr.ac.uk/document/download/2028491) · Catherine Sackley and PD COMM investigators. A Multi-Centre Randomised Controlled Trial to Compare the Clinical and Cost Effectiveness of Lee Silverman Voice Treatment Versus Standard NHS Speech and Language Therapy Versus Control in Parkinson’s Disease. PD COMM trial protocol v4.0, 14 November 2018. NIHR PDF p 21 voluntary consent and pp 28–29 §8.3.9.

4. [ISRCTN](https://www.isrctn.com/pdf/ISRCTN12421382) · ISRCTN Registry. PD COMM Study. Registered 18 April 2016, edited 21 May 2026. DOI 10.1186/ISRCTN12421382. Registry PDF pp 4–5, interventions and Key secondary outcomes, item 8 and prior item 7.

5. [PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC11415969/) · Janna J L Maas et al. Effectiveness of remotely delivered speech therapy in persons with Parkinson’s disease – a randomised controlled trial. eClinicalMedicine (2024) 76, 102823. DOI 10.1016/j.eclinm.2024.102823, PMID 39309726. Primary PERSPECTIVE trial. PMC full-text sections, Methods, Table 2 ZBI-12 at eight weeks (p 7), Declaration of interests. Peer review history unverified.

The registry and protocol establish planned measures. The outcome counts come from trial reports. PERSPECTIVE reports [NCT03963388](https://clinicaltrials.gov/study/NCT03963388). Its registry page returned only a shell, so no independent registry results were used. NIHR funded PD COMM and LSVT Global supplied training. The authors report neither shaped the analysis [2, p 11]. PERSPECTIVE investigators disclosed grants and advisory relationships [5, Declaration of interests].

Checked 18 December 2026 against main `cbcf33fc91264b802ce6fdb97e9d3ed687ef590c`. Compared both streams, dialogue, debate, news and highlights. The earlier report compared endpoints. This check separates initial participation from later missing scores. PubMed-indexed records, journals, NIHR, ISRCTN and ClinicalTrials.gov searches combined PD COMM, Parkinson, speech, carer, PDQ-Carer, missing outcomes, PERSPECTIVE and Zarit, including 10–18 December and unrestricted searches. Title and identifier checks for correction, erratum and retraction included ADWP8001, ISRCTN12421382, e078341 and 102823 plus repository notices. No material notice located in accessible results. Index and version coverage is incomplete.

**Italiano** · Tra i familiari o assistenti che hanno aderito allo studio, per annullare la differenza grezza almeno uno dei due gruppi senza punteggio avrebbe dovuto discostarsi dalla media dei rispondenti dello stesso braccio di almeno 21,5 punti a tre mesi e 8,9 a dodici. Il calcolo non dimostra un danno.

**Español** · Entre quienes aceptaron participar como cuidadores, para anular la diferencia sin ajustar al menos uno de los grupos sin puntuación tendría que diferir de la media de quienes respondieron en su mismo brazo en 21,5 puntos a los tres meses y 8,9 a los doce. El cálculo no demuestra daño.
