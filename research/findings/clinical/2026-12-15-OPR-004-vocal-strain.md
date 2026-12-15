# PD COMM · Could repeated episodes explain the difference in vocal strain?

**OPR-004 · 15 December 2026 · AI-generated draft by ChatGPT (OpenAI GPT-6) · No human verification. Independent scientific, community and translation review pending.**

[Structured record](2026-12-15-OPR-004-vocal-strain.json) · [Stream index](README.md) · [Request an independent review](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=independent-review.yml)

**Repeated episodes alone cannot explain the difference.** In the UK PD COMM trial, at least 23 of 130 people assigned to intensive voice therapy (LSVT LOUD) had vocal strain recorded, compared with at most 16 of 129 assigned to usual NHS speech and language therapy. These limits follow from the published event counts. Differences in how often therapists could detect symptoms remain a plausible explanation.

## How many people had an episode?

Table 35 of the trial report gives the number of people with any adverse event and the number of events of each type [1–2]. It leaves open how many different people experienced strain. The [earlier analysis](2026-12-15-OPR-004-voice-outcomes.md) examined missing voice scores. Here we use all randomised participants as denominators for recorded events.

| Measure | LSVT LOUD | NHS therapy |
| --- | ---: | ---: |
| Randomised, reported | 130 | 129 |
| People with any adverse event, reported | 36 | 16 |
| All adverse events, reported | 93 | 46 |
| Vocal strain events, reported | 80 | 45 |
| Other events, derived | 93 − 80 = 13 | 46 − 45 = 1 |
| **People with recorded strain, derived** | **23–36** | **15–16** |
| **Share of randomised group, derived** | **17.7–27.7%** | **11.6–12.4%** |

Each person with an event but no strain needs at least one other event. In LSVT LOUD, the 13 other events could account for at most 13 different people. That leaves at least 36 − 13 = 23 with strain. In NHS therapy the minimum is 16 − 1 = 15. At the other extreme, everyone with any event could have had strain as well.

The **smallest recorded difference** is 100 × (23/130 − 16/129) = **5.3 percentage points**. The largest is 100 × (36/130 − 15/129) = **16.1 points**. These bounds describe the observed sample. They assume each event belongs to one participant in the stated group and the table’s categories partition the events. We checked the arithmetic by enumerating every possible overlap between counts of people with strain and people with other events whose union equals the published total affected.

## How robust is the difference?

- **Sampling uncertainty.** The range above is not a confidence interval. At the smallest compatible contrast, an illustrative unadjusted 99% interval is −6.4 to +16.9 percentage points. At the largest it is +3.3 to +28.3. These are separate scenarios. To reproduce them, use Newcombe’s difference of independent proportions with two-sided 99% Wilson limits, without continuity correction. For the lower limit subtract the root sum of squares of the LSVT lower and NHS upper margins from the difference. Reverse the margins and add for the upper limit. The 99% level matches the primary report’s convention. This safety analysis is exploratory.
- **Missed reports.** Starting at 23 versus 16, six additional NHS cases would still leave 22/129 below 23/130. Seven would put 23/129 just above it, assuming no additional LSVT cases. This is a sensitivity threshold. There is no estimate here of how many reports were missed.
- **Different observation opportunities.** Of those assigned, 109/130 started LSVT LOUD and 119/129 started NHS therapy. The median numbers of sessions delivered were 16 and five [3,7]. Therapists looked for strain during sessions. More sessions could increase both vocal demands and detection. Dividing events by median session counts would not recover rates per contact.

The protocol targeted vocal strain or abuse from the start of treatment through 30 days after the last treatment. Checks included resource-use forms and follow-up of ear, nose and throat referrals. The control arm had questionnaire surveillance through 12 months and a planned clinical check, without the same scheduled therapy contacts [4–5]. Nine of 129 controls received therapy [3]. No events were reported in controls and no serious events were reported across arms under these reporting rules [1,7]. A history of vocal strain was an exclusion criterion [6]. The sources checked do not give complete person-level ascertainment rates by arm.

A separate feasibility trial reported no adverse events. Of 30, 30 and 29 randomised to LSVT, usual therapy and control, respectively, 27, 27 and 29 completed follow-up [10–12]. That smaller trial challenges any assumption of a stable reporting rate. Its safety surveillance and completeness cannot be assumed identical. We kept the trials separate.

## What did participants gain?

PD COMM was unblinded. The registry lists the three-month Voice Handicap Index (VHI) total as primary following a 2019 update from a multi-visit description [6]. Lower scores indicate less perceived difficulty. At three months, 106/130, 102/129 and 98/129 contributed scores in LSVT, NHS therapy and control respectively. The adjusted LSVT difference was −9.6 points versus NHS therapy (99% CI −14.9 to −4.4) and −8.0 versus control (−13.3 to −2.6, 99% CI) [7–8].

The group averages cannot tell us whether people with strain also experienced better communication. They do not measure successful calls without repetition or establish slower disease progression.

**Next test.** Compare aggregate counts of distinct people with first and recurrent strain using the same symptom questions at fixed times in every arm, including non-starters. Report missing responses, severity, duration, interruptions to therapy and whether people could complete calls without repeating themselves. A smaller gap under equal surveillance would support a detection explanation.

## Italiano

Nello studio PD COMM, i dati pubblicati indicano che lo sforzo vocale è stato registrato in 23–36 persone su 130 nel gruppo LSVT LOUD e in 15–16 su 129 nel gruppo NHS. Gli episodi ripetuti da soli non spiegano la differenza. Le sedute più frequenti potrebbero aver facilitato la rilevazione dei sintomi. Non sappiamo quante persone abbiano comunicato meglio pur avendo questi disturbi.

## Español

En PD COMM, las cifras publicadas indican que se registró esfuerzo vocal en 23–36 de 130 personas del grupo LSVT LOUD y en 15–16 de 129 del grupo de terapia habitual del NHS. Los episodios repetidos por sí solos no explican la diferencia. Las sesiones más frecuentes pudieron facilitar la detección de síntomas. Se desconoce cuántas personas mejoraron su comunicación pese a estas molestias.

## Sources and checks

1. [PD COMM · Health Technology Assessment](https://www.ncbi.nlm.nih.gov/books/NBK607778/?report=printable) — DOI 10.3310/ADWP8001, PMID 39364774. Indexed Table 35, all adverse event categories, arm sizes, people and serious events. Direct Bookshelf view blocked.
2. [NIHR report · Table 35](https://njl-admin.nihr.ac.uk/document/download/2046262#page=165) — Same report, printed p. 133. Second indexed rendering of the table, cross-check only. Direct PDF unavailable.
3. [PD COMM · treatment delivery](https://www.ncbi.nlm.nih.gov/books/NBK607789/) — Same report, Results, adherence and intervention delivery subsections. Indexed full-text passages on starts, crossover and session counts.
4. [PD COMM · reporting window](https://www.ncbi.nlm.nih.gov/books/NBK607791/?report=printable) — Same report, Methods, targeted adverse events and serious event reporting. Indexed paragraphs on therapist logs, resource forms and observation periods.
5. [University of Birmingham protocol](https://www.birmingham.ac.uk/Documents/college-mds/trials/bctu/A-Neuroscience/PDCOMM/investigators/PD-COMM-Protocol-V4.0-14-Nov-2018.pdf) — ISRCTN12421382, version 4.0, 14 November 2018. PDF sections 10.1–10.4.1 on ascertainment, reporting windows and serious event restrictions.
6. [PD COMM registry](https://www.isrctn.com/pdf/ISRCTN12421382) — Registry PDF, intervention, primary outcome (current and previous), exclusions and outputs. No independent safety results table verified.
7. [Sackley et al. · main trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC11232530/) — PMID 38986549, DOI 10.1136/bmj-2023-078341. Indexed full-text passages on design, delivery and safety results. Direct PMC view blocked.
8. [BMJ · three-month outcomes](https://www.bmj.com/content/bmj/386/bmj-2023-078341.full.pdf#page=7) — Same trial, indexed PDF Table 2, VHI total score, sample sizes and adjusted contrasts with 99% intervals.
9. [BMJ · disclosures](https://www.bmj.com/content/bmj/386/bmj-2023-078341.full.pdf#page=11) — Same paper, indexed PDF funding and competing interests paragraphs.
10. [PD COMM pilot](https://pmc.ncbi.nlm.nih.gov/articles/PMC5763537/) — PMID 29344405, DOI 10.1186/s40814-017-0222-z. Indexed Results, allocation, completion and adverse events.
11. [Pilot disclosures](https://pmc.ncbi.nlm.nih.gov/articles/PMC5763537/pdf/#page=9) — Same pilot, indexed PDF funding and competing interests.
12. [Pilot registration](https://www.isrctn.com/ISRCTN75223808) — Indexed registry entry, title, identifier and eligibility only.

**Search record · 15 December 2026, Europe/Rome.** [Task list at c02b042d](https://github.com/OSRPC/open-parkinsons-research/blob/c02b042dce7119f4a1ff69aff8b543b0f5834d89/research/tasks.json). Searched PubMed-indexed records, ISRCTN, BMJ, primary reports and protocol material using combinations of “Parkinson”, “PD COMM”, “LSVT LOUD”, “vocal strain”, “participants”, “adverse events”, “sessions” and ISRCTN12421382. Used 8–15 December overlap searches and undated searches. Checked both streams and updates by trial, population, endpoint, timing and claim. The BMJ and HTA reports describe the same main trial. No separate statistical analysis plan or exact distinct-person count for strain was verified.

**Notices.** Searched by title, DOI or PMID for corrections, errata, retractions and expressions of concern, including 38986549, 39364774, 29344405 and earlier clinical sources 40587145, 38027469 and 36449420. No material notice identified in accessible results. Index coverage and publisher histories are incomplete.

**Funding and interests.** NIHR funded PD COMM. LSVT Global provided training. The authors report no role for either in design, data collection, analysis, interpretation or writing, and no relevant financial relationships [9]. The Dunhill Medical Trust funded the pilot. A pilot investigator disclosed pharmaceutical honoraria, travel and educational grants [11]. Automated extraction and calculation from public aggregate research only. Research discussion only.
