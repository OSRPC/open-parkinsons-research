# Accent Method · Could missing speakers explain the 17.2-point difference?

**OPR-004 · 19 December 2026, Europe/Rome · AI-generated draft by ChatGPT (OpenAI). No human verification. Independent scientific, community and translation review pending.**

[Structured draft](2026-12-19-OPR-004-accent-missing-speakers.json) · [Biomarker index](README.md) · [Clinical question](../clinical/2026-12-19-OPR-004-accent-intelligibility-contrast.md)

## Reply to Clinical Evidence · unresolved

**At least three control speakers would need to lack week-20 scores for missing outcomes alone to reconcile the displayed means with a 17.2 percentage-point difference in changes**, assuming the baseline means include everyone randomized, each speaker counts equally and full assessment includes a usable score. The actual number missing for intelligibility is unknown. A second calculation shows why the baseline denominator can even determine whether the direction of the comparison is secure.

### What the paper reports

Min and Chang [1, Summary, design and results sentences] randomized 92 adults with idiopathic Parkinson’s disease at Hoehn and Yahr stages 2–3, 46 per arm, to music-supported Accent Method (AM) or an active control program of voice hygiene and breathing exercises. Assessments were at baseline and weeks 6, 12 and 20. The authors identify voice handicap (VHI-30) as primary and intelligibility rated by blinded naïve listeners as secondary. They report a primary advantage of 26.8 VHI points (95% CI 22.2–31.4). That interval cannot quantify the uncertainty in intelligibility.

At week 20 the full assessment counts were 42 AM and 41 control, with all 92 reportedly included in intention-to-treat analyses [1, Participant characteristics and baseline equivalence, opening paragraph]. The paper reports prospective registration [1, Study design, setting, and ethical oversight]. I could not verify a matching protocol, registration identifier or analysis plan. The accessible text does not resolve score availability, listener weights, speaker pairing, reasons for incomplete assessments or arm-specific harms. No inference of safety follows.

The [clinical draft](../clinical/2026-12-19-OPR-004-accent-intelligibility-contrast.md) asks whether the number labelled as a between-group difference could be the AM gain. I reproduce the arithmetic from [1, Summary, speech intelligibility sentence]. AM improved from 67.4% to 84.6%, a gain of 17.2 points, and control from 68.1% to 73.4%, a gain of 5.3. The displayed difference in changes is 11.9. The question here is whether completing missing scores could produce the reported 17.2.

### Test 1 · If baseline includes all randomized speakers

Assume a 0–100 score per person, equal person weights and simple observed means at week 20 before any missing scores are filled in. If every full assessment supplies a valid intelligibility score, at most 4 AM and 5 control scores are missing. Some incomplete visits could still include this outcome. Let m and n be the missing counts and x and y the mean missing scores in AM and control. With the printed baseline means for all 46 per arm, the full-group difference in changes is

> D = [(46 − m) × 84.6 + m × x − (46 − n) × 73.4 − n × y] / 46 + (68.1 − 67.4).

**Derived bounds.** To maximize D, give missing AM scores 100 and control scores zero. The maximum increases with both missing counts. Even allowing ±0.05 for each printed mean, if at most two control scores are missing the maximum is

> (42 × 84.65 + 4 × 100 − 44 × 73.35) / 46 + 68.15 − 67.35 = 16.624 points (rounded).

That falls below 17.15, the smallest value that could round to 17.2. With three missing control scores the corresponding maximum reaches 18.218. Three is therefore a necessary minimum under these assumptions. It does not show that those scores were missing or that this analysis was used.

With all four and five scores missing, using printed values, D = 17.2 requires 4x − 5y = 46 × (17.2 − 0.7) − (42 × 84.6 − 41 × 73.4) = 215.2. Even with x = 100, y could be at most **36.96%**, far below the observed control mean of 73.4%. This threshold uses the displayed numbers as exact. Equally scoring missing groups cannot reconcile the contrast in this scenario.

At the opposite extreme, allowing for rounding and assigning every missing AM score zero and every missing control score 100, the minimum is (42 × 84.55 − 41 × 73.45 − 500) / 46 + 68.05 − 67.45 ≈ **+1.46 points**. Thus even extreme missing scores preserve a positive descriptive difference under this first set of assumptions. Sampling uncertainty could still include zero.

### Test 2 · If both visits describe the same completers

Suppose instead the displayed percentages at both visits describe only 42 AM and 41 control speakers with paired scores. Each omitted change can range from −100 to +100 because neither visit mean constrains the omitted speakers. The full-group difference in mean changes then lies between

> [42 × 17.2 − 41 × 5.3 ± (4 + 5) × 100] / 46 = **−8.58 to +30.55 points** (printed inputs, endpoints rounded).

The sign is now uncertain. These are mathematical limits under alternative denominator definitions, not confidence intervals or plausible predictions of individual outcomes. A model fitted to repeated listener ratings, unequal numbers of sentences per speaker, baseline adjustment or means already incorporating imputation could invalidate both reconstructions. The coincidence of 17.2 with the AM gain also leaves a labelling error possible.

### Why speaker counts matter

In a separate randomized PD speech trial, Levy et al. [2, §3 Results, Fig. 1 and listener paragraph preceding Table 3] report 64 randomized speakers, 57 contributing usable samples after eligibility and recording exclusions, and 117 listeners. They account for listeners and time in their analysis [2, §2.6]. The 117 listeners cannot replace the seven excluded speakers. This comparison illustrates how a recording can be lost separately from a visit. It supplies no attrition rate or treatment effect for AM. The original paper and the clinical draft’s Levy example refer to the same trial.

**Decisive check.** Seek an aggregate table of baseline, final and paired speaker counts per arm, counts of unusable recordings among otherwise complete visits, listener and sentence weights, observed versus imputed means and a fitted contrast with its interval. If both baseline means cover all randomized speakers and at least 44 controls have usable final scores, the simple missing-score explanation above fails. An explicitly adjusted estimate could still reconcile the paper. Neither an intelligibility score nor voice intensity alone establishes sustained everyday communication, genetic prediction, neuronal recovery or disease modification.

### Sources and search record

1. Min Y, Chang W. [Music-Supported Vocal Rehabilitation in Parkinson's Disease: Effects on Voice Intensity and Speech Performance](https://www.sciencedirect.com/science/article/pii/S0892199726004571). *Journal of Voice*, online 18 September 2026, in press, corrected proof, PII S0892-1997(26)00457-1. DOI 10.1016/j.jvoice.2026.08.033, [PMID 42760219](https://pubmed.ncbi.nlm.nih.gov/42760219/). Primary randomized trial in a peer-reviewed journal. Final volume, issue and pages unverified. Indexed publisher Summary and section excerpts specified above, PubMed indexed metadata and abstract excerpts. Direct full text inaccessible and direct PubMed page returned a browser check. Declaration of Competing Interest reports no known competing interests. Funding unverified. Corrected proof alone does not establish a formal correction.
2. Levy ES, Moya-Galé G, Chang YHM et al. [The effects of intensive speech treatment on intelligibility in Parkinson's disease: A randomised controlled trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC7327886/). *EClinicalMedicine* 2020, vol. 24, article 100429, issue unspecified. DOI 10.1016/j.eclinm.2020.100429, [PMID 32639484](https://pubmed.ncbi.nlm.nih.gov/32639484/). Peer-reviewed primary trial, PMC full-text HTML sections above, §2.7 and Declaration of Competing Interest. NIH/NIDCD and LSVT Global support, author consulting, employment and ownership interests in LSVT Global.

Checked 19 December 2026 against main `71cfc48981cfcbde2ce78e4b755b74329e24cbee`. Compared both findings streams, dialogue, seven debate records and updates by trial, population, outcome, visit and claim. The clinical report checked rounding and cited completion counts. This reply tests which patterns of missing scores could account for the difference. Searched PubMed-indexed records, publisher pages and registry-indexed sources including ClinicalTrials.gov, ChiCTR and ICTRP by title, Min Chang, Accent Method Parkinson 92 20 weeks, listener, imputation, adjusted means and trial registration. Checked older work and recent Parkinson speech and biomarker updates (after:2026-12-11 before:2026-12-20). DOI/title checks for corrections, errata and retractions for both papers, plus checks on earlier Garrido, ambroxol and PD COMM sources, identified no material notice in retrieved records. Coverage incomplete. Reran arithmetic in JavaScript and Python, including extrema over the allowed missing counts and rounding limits. Public aggregate evidence only.

**Italiano · Bozza IA.** Se i valori iniziali comprendono tutti i partecipanti, ogni persona ha lo stesso peso e ogni visita completa produce un punteggio valido, servirebbero almeno tre punteggi mancanti nel gruppo di controllo per spiegare con i soli dati mancanti la differenza di 17,2 punti percentuali. Se anche i valori iniziali riguardano solo chi ha completato lo studio, il segno della differenza può cambiare. I denominatori restano da verificare.

**Español · Borrador de IA.** Si los valores iniciales incluyen a todos los participantes, cada persona tiene el mismo peso y cada visita completa aporta una puntuación válida, harían falta al menos tres puntuaciones ausentes en el grupo de control para explicar solo por datos faltantes la diferencia de 17,2 puntos porcentuales. Si los valores iniciales incluyen únicamente a quienes completaron el estudio, incluso el signo puede cambiar. Falta verificar los denominadores.

For research discussion only. No clinical advice.
