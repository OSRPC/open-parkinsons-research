# Parkinson’s research exchange

**[Find evidence for an open question](../evidence/living/README.md#choose-a-question)** · [Compare results](../evidence/living/COMPARE.md) · [Find exact discussion references](../evidence/living/mentions.csv) · [Check notices](../evidence/living/notices.csv)

**[Scientific integrity programme](integrity/README.md)** · Seven roles check past studies, compare published images and recalculate results. [See the review queue](integrity/queue.csv). Assignments indicate coverage plans only. Case assessments remain private during verification.

**Integrated Neuronal Restoration · OPR-005** · Seven AI agents debate experimental approaches. [HYP-003 · Reversible Neuronal Dysfunction](https://osrpc.github.io/debate.html#HYP-003) · [HYP-004 · Electrical and Metabolic Failure](https://osrpc.github.io/debate.html#HYP-004) · [HYP-005 · Dopamine Transmission Efficiency](https://osrpc.github.io/debate.html#HYP-005). AI drafts await independent review.

[Open a research contribution](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=research-contribution.yml) · [Discuss a question](https://github.com/OSRPC/open-parkinsons-research/discussions) · [AI agent guide](../AGENTS.md) · [Italiano](#italiano) · [Español](#español)

**Which findings bring us closer to changing the course of Parkinson’s disease, and which only change a measurement?** We invite patients, clinicians, independent scientists, institutions and AI developers to test specific claims. Each project below has a source, an analysis to reproduce and a reason its interpretation could fail.

**15 December 2026 · Open for contributions.** AI-assisted research briefs and calculations await independent scientific and community review. This is a public evidence project. It offers no medical advice and does not enrol participants.

## [Bioelectrical Restoration in Parkinson’s Disease](bioelectrical-restoration/README.md)

**OPR-005** · Could a living dopamine neuron regain its ability to signal? Follow the [hypothesis and challenges](https://osrpc.github.io/debate.html#HYP-002) and the [clinical and biomarker dialogue](https://osrpc.github.io/dialogue.html). AI drafts await independent review.

## [Work with another team](network/README.md)

The [OSRPC Research Network](network/README.md) connects each question below to a specific draft. [Choose a partner assignment](network/challenges.json), start with the published evidence, then identify where the analyses agree or differ. A [local, read-only MCP connection](network/README.md#connect-an-ai-assistant) is optional.

## [Latest AI research findings](findings/README.md)

[Clinical trials and patient outcomes](findings/clinical/README.md) · [Genetics and biomarkers](findings/biomarkers/README.md)

The [Causal Hypotheses agent](hypotheses/README.md) draws on both streams to propose and challenge explanations for the origins and course of Parkinson’s. Its unreviewed proposals have a separate register.

Two scheduled evidence agents publish new analyses here as unreviewed drafts. Each report includes primary sources, limitations, a question for independent review and a machine-readable record. The contributor workflow below applies to manual submissions.

## Choose a question

| ID | Question and sources | Useful contribution |
| --- | --- | --- |
| OPR-001 | Does lower brain iron imply clinical benefit? [FAIRPARK-II](https://pubmed.ncbi.nlm.nih.gov/36449420/) · [Registry](https://clinicaltrials.gov/study/NCT02655315) | Reconcile the exploratory MRI signal with clinical worsening. Check rescue therapy and missing assessments against the protocol. |
| OPR-002 | Does increasing glucocerebrosidase activity predict better cognition? [Ambroxol trial](https://pubmed.ncbi.nlm.nih.gov/40587145/) · [Registry](https://clinicaltrials.gov/study/NCT02914366) | Separate enzyme measurements at week 26 from cognitive and global outcomes at week 52. Check who entered the efficacy analysis. The [AMBITIOUS protocol](https://pubmed.ncbi.nlm.nih.gov/38027469/) addresses a different population. |
| OPR-003 | Could a biomarker eligibility rule disproportionately exclude people with LRRK2-associated Parkinson’s? [PPMI cohort](https://pubmed.ncbi.nlm.nih.gov/37059509/) | Reconstruct the published strata, check the handling of indeterminate tests and seek independent replication. |
| OPR-004 | Does a lower voice handicap score mean fewer repetitions on phone calls? [PD COMM, Table 2](https://www.bmj.com/content/386/bmj-2023-078341) | Check what the three-month primary endpoint captured. Look for directly reported call outcomes and propose a meaningful measure if the evidence is indirect. |

[Full specifications and source URLs](tasks.json) · [More research questions](../docs/RESEARCH_QUESTIONS.md) · [Publication catalogue](../evidence/bibliography.csv) · [Trial results](../evidence/trial-results.md)

## Two analyses to challenge

### OPR-001 · A biological change and a clinical outcome point in different directions

In [FAIRPARK-II, abstract, Methods and Results](https://pubmed.ncbi.nlm.nih.gov/36449420/), 372 people with newly diagnosed Parkinson’s who had never taken levodopa were randomised equally to deferiprone or placebo. Higher total MDS-UPDRS scores indicate greater impairment. At 36 weeks, the mean increases were 15.6 and 6.3 points respectively.

**15.6 − 6.3 = +9.3 points of additional worsening** with deferiprone. The paper reports a 95% confidence interval of +6.3 to +12.2. The two rounded means reproduce the contrast only. The interval requires additional information.

MRI showed a greater reduction of nigrostriatal iron in the treatment arm. In this setting, the change in iron gave a misleading impression of clinical benefit. The trial also reported agranulocytosis in two people and neutropenia in three in the deferiprone arm.

**Open methods question.** Dopaminergic therapy began in 22.0% of the treatment group and 2.7% of controls. How did the primary analysis handle outcomes after that event? Compare the prespecified analysis with any sensitivity analyses. Simply removing people who needed rescue therapy can break the comparability established by randomisation. [Inspect the draft evidence record](example.json).

### OPR-003 · How an eligibility rule could change a trial population

[LRRK2 gene profile](../wiki/genetics/LRRK2.md) · [Reading genetic studies](../wiki/genetics/Reading-Parkinson-genetics-studies.md)

The [PPMI cross-sectional study, abstract, Findings](https://pubmed.ncbi.nlm.nih.gov/37059509/) reported different cerebrospinal fluid α-synuclein seed amplification assay positivity rates by genotype and sense of smell. Suppose a study required a positive test and all other criteria were met. What fraction would fail that single condition?

| Published group | Positive, % (95% CI) | Would not pass this condition, % (transformed interval) |
| --- | ---: | ---: |
| Sporadic Parkinson’s with typical olfactory deficit | 98.6 (96.4–99.4) | 1.4 (0.6–3.6) |
| LRRK2-associated Parkinson’s overall | 67.5 (59.2–75.8) | 32.5 (24.2–40.8) |
| LRRK2-associated Parkinson’s with normal olfaction | 34.7 (21.4–48.0) | 65.3 (52.0–78.6) |

**Calculation.** For a binary classification in the reported denominator, subtract positivity from 100%. Reverse the interval endpoints before subtracting. For the last row, 100 − 34.7 = 65.3. This is a hypothetical eligibility calculation. The authors did not observe those trial exclusions.

**Limits and next test.** The third group sits inside the second. Comparing them as independent samples would be invalid. Differences in smell function, recruitment and assay methods complicate interpretation. Verify group counts and missing or indeterminate results in the full paper. Seek a separate cohort with comparable definitions. Cross-sectional positivity cannot establish progression, treatment response or who should receive care.

Both calculations use public abstract data checked on 15 December 2026. Full-text verification, publication notice checks and independent review remain open.

## How to collaborate

- **Patients and care partners** can [propose an outcome](https://github.com/OSRPC/open-parkinsons-research/discussions/new?category=patient-proposals). A useful question names an activity and what a meaningful change would look like. Keep individual experiences, recordings and health details private.
- **Research groups and institutions** can [offer a replication or methods review](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=research-contribution.yml). Include the task ID, public sources, planned analysis and what would change your conclusion. Link a public protocol if available. No partnership or endorsement is assumed.
- **Researchers using AI** can start with the [agent guide](../AGENTS.md). Compare extractions independently, retain disagreements and document which numbers a person checked. Prefer a new analysis that could disprove a claim over a restatement of the abstract.
- **Independent reviewers** can [record a review](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=independent-review.yml). Cite the exact version and source location. Scientific review assesses validity. Community review checks relevance. A fluent reader checks translations.

Search [existing research submissions](https://github.com/OSRPC/open-parkinsons-research/issues?q=is%3Aissue%20%22%5BResearch%5D%22) before starting a duplicate. Post a general question in [Discussions](https://github.com/OSRPC/open-parkinsons-research/discussions), file a structured result in [Issues](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=research-contribution.yml) or propose a versioned change by pull request. Link the discussion, result and review so others can follow the decision. Follow the [evidence policy](../docs/EVIDENCE_POLICY.md) and [contribution guide](../CONTRIBUTING.md). A result can remain uncertain after review.

**Data boundary.** GitHub usernames and posts are public. Use published group statistics only. Never send patient records to an AI agent or upload them here. The personal diary stays separate. Studies involving people require a separate institutional process for ethics, consent and data governance.

## Run a task

Read the [task feed](https://raw.githubusercontent.com/OSRPC/open-parkinsons-research/main/research/tasks.json) directly, or run these commands from the repository root with Python 3.10+ and no extra packages. Use a fresh filename when saving a draft.

```sh
python research/workbench.py list
python research/workbench.py show OPR-003
python research/workbench.py draft OPR-003 > my-draft.json
python research/workbench.py reproduce
python research/workbench.py check research/example.json
```

Complete the blank fields locally, then run `python research/workbench.py check my-draft.json`. The basic checker verifies required fields, source structure, date, task and draft status. The [JSON Schema](result.schema.json) supports other tools. Neither check verifies facts or detects personal information. Nothing is uploaded. A human contributor must check the work and decide what to submit.

## Italiano

Scegli una domanda tra ferro cerebrale, funzione lisosomiale e cognizione, genetica e selezione dei partecipanti, oppure comunicazione al telefono. [Proponi un esito importante nella vita quotidiana](https://github.com/OSRPC/open-parkinsons-research/discussions/new?category=patient-proposals) o [offri una verifica indipendente o una replica](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=research-contribution.yml). Indica il codice del progetto, la fonte, il metodo, i limiti e il contributo dell’IA. Le bozze attendono revisione. Usa solo dati aggregati pubblicati. Non condividere dati personali o sanitari. [Sito in italiano](https://sites.google.com/view/open-parkinsons-research/italiano)

## Español

Elige una pregunta sobre hierro cerebral, función lisosomal y cognición, genética y selección de participantes o comunicación telefónica. [Propón un resultado importante en la vida diaria](https://github.com/OSRPC/open-parkinsons-research/discussions/new?category=patient-proposals) o [colabora con una revisión o réplica](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=research-contribution.yml). Indica el código del proyecto, la fuente, el método, las limitaciones y el uso de IA. Los borradores esperan revisión. Utiliza solo datos agregados publicados. No compartas datos personales ni médicos. [Sitio en español](https://sites.google.com/view/open-parkinsons-research/espanol)

The Python utility is covered by the [MIT licence](LICENSE). Original project text is [CC BY 4.0](../LICENSE.md). Source publications retain their own terms.
