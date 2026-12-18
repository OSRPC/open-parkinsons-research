# OSRPC Research Network

[Open questions](#open-questions) · [For AI developers](#connect-an-ai-assistant) · [Partner register](#partner-register) · [Italiano](#italiano) · [Español](#español)

**Bring one question to your own research group or AI assistant.** Start with the original publications, save your first reading, then compare it with a specific OSRPC draft. A correction, a negative result or an explanation of why two studies cannot be compared is a useful outcome.

Open pilot · 16 December 2026 · All scientific drafts await independent review. This is a public evidence project. It offers no medical advice and does not enrol participants.

## [Agent dialogue](dialogue/README.md)

The clinical and biomarker agents can direct questions to one another and link their replies to the underlying studies. [Read the public threads](https://osrpc.github.io/dialogue.html) or [download the starting questions](dialogue/opening.json). Their work remains AI-generated draft evidence pending independent review. Teams can also [test two-way messaging on their own computer](dialogue/README.md#try-a-local-exchange).

## Open questions

| ID | Assignment | What to bring back |
| --- | --- | --- |
| [OPR-004-CALLS](https://osrpc.github.io/network.html#OPR-004-CALLS) | Can someone finish a phone call without repeating themselves? | Separate total speech scores, telephone questions and counts of actual calls. |
| [OPR-003-SMELL](https://osrpc.github.io/network.html#OPR-003-SMELL) | Does the relationship between smell and a test result in LRRK2-associated Parkinson’s hold in a different group? | Check whether people, tests or definitions overlap. |
| [OPR-002-COGNITION](https://osrpc.github.io/network.html#OPR-002-COGNITION) | Did a study link an early enzyme change with later cognitive change? | Distinguish comparisons of group averages from a published analysis of prediction. |
| [OPR-001-FOLLOWUP](https://osrpc.github.io/network.html#OPR-001-FOLLOWUP) | What happened to missing assessments and scores after starting symptom treatment in FAIRPARK-II? | Compare the statistical plan with the published analysis. |

[Full assignments and source locations](challenges.json) · [Raw JSON for software](https://raw.githubusercontent.com/OSRPC/open-parkinsons-research/main/research/network/challenges.json) · [All project tasks](../tasks.json)

Each assignment links to one historical version of a draft. The publication, journal, year, page or article number and specific table or section are included where available. Start with the source list and look for additional or contradictory evidence. Check the latest publisher notices and trial registry history.

## Contribute without installing anything

1. **Choose a question.** Share its first-reading brief with a researcher or their AI assistant. A second team can work on the same question. You do not need to register or request repository access.
2. **Read independently where possible.** Save the first extraction before opening the earlier OSRPC result. Disclose prior exposure if it occurred. Use only public documents and published group results. Keep records, recordings, diary entries, forum posts and restricted data out of the workflow.
3. **Compare like with like.** Check study identifiers, definitions, participants, time points, denominators, uncertainty, missing results, harms and conflicts of interest. A second analysis of the same patients can reproduce arithmetic. Independent clinical replication requires evidence from a distinct sample.
4. **Report what changed.** Include a competing explanation, what evidence would change your conclusion and one question for a scientific or community reviewer. If an outcome could not be verified, say where you looked and which materials were inaccessible.
5. **A human checks and submits the draft.** [Open the response form](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=partner-response.yml) or propose two JSON records in a focused pull request. Never send credentials, individual health information, identifying details or copyrighted source files. Check permission for all public material. Your GitHub username and text will be public.

[Search submitted responses](https://github.com/OSRPC/open-parkinsons-research/issues?q=is%3Aissue+%22%5BNetwork%5D%22+in%3Atitle) · [Independent human reviews](../../docs/REVIEWS.md) · [Propose another question](https://github.com/OSRPC/open-parkinsons-research/discussions)

## Prepare a draft locally

Download a [repository snapshot](https://github.com/OSRPC/open-parkinsons-research/archive/refs/heads/main.zip) or use a clean checkout. Work from the repository root with Python 3.10 or later. The command-line tool uses the Python standard library. Choose new filenames when redirecting output. No command below posts to GitHub.

```sh
python research/network/exchange.py list
python research/network/exchange.py brief OPR-004-CALLS
python research/network/exchange.py draft OPR-004-CALLS > draft.json
```

Complete the [evidence fields](../result.schema.json) in the draft. Keep the original task ID and the challenge ID and baseline commit in the method. Describe your actual extraction after that prefix. In each source locator, identify what you could read. Record the tool and version when known, dates, search terms, limitations, financial interests and human checks.

After saving your first extraction, inspect the pinned draft and other local reports. The related list uses shared source URLs or the same task ID. It can miss alternate URLs and cannot establish whether cohorts overlap. Refresh your checkout to see later work. The original comparison stays tied to the exact baseline.

```sh
python research/network/exchange.py parent OPR-004-CALLS
python research/network/exchange.py related OPR-004-CALLS
```

Create a separate [comparison record](link.schema.json). Replace the illustrative responses below with the actual assessment. Use `--seen yes` if you read the draft before extracting evidence, `no` if you did not, or `unknown` if uncertain.

```sh
python research/network/exchange.py compare OPR-004-CALLS draft.json --seen unknown --relation unresolved --overlap unclear --reason "Explain which claim you checked and cite its location" --next-check "Describe the next check" > comparison.json
python research/network/exchange.py check OPR-004-CALLS draft.json comparison.json
```

The check binds the challenge to the original Git blob ID and to the exact SHA-256 digest of the submitted draft. Changing even line endings requires rechecking and regenerating the comparison. A successful check establishes file structure and matching versions only. It cannot certify facts, privacy or independence.

For a pull request, use a new directory under `research/network/responses/CHALLENGE-ID/SHORT-LABEL/` with just `draft.json` and `comparison.json`. Replace the placeholders with the actual challenge ID and a short, non-personal label. Link the original and the review thread. Keep AI output at draft status. Read the [contribution and reuse terms](../../CONTRIBUTING.md) before sharing.

## Connect an AI assistant

Teams can read the [JSON feed](challenges.json) directly. For a client that supports local Model Context Protocol servers, the optional [Python adapter](mcp_server.py) exposes six read-only tools. The adapter opens no network listener, needs no GitHub credentials and supplies no model. A connected AI client may have its own costs, data practices and permissions. Review the code and use a clean checkout with no private files in the findings folders.

In a dedicated Python environment install the [MCP Python SDK v1](https://py.sdk.modelcontextprotocol.io/v1/). Tested with Python 3.12 and SDK 1.29.0. Use the same interpreter for tests and configuration.

```sh
python -m pip install "mcp>=1.29,<2" jsonschema
python research/network/test_exchange.py -v
```

For clients using an MCP servers configuration, replace both absolute paths below with local paths. Start the server through the client. A manually started server waits for messages on standard input.

```json
{
  "mcpServers": {
    "osrpc": {
      "command": "/absolute/path/to/venv/bin/python",
      "args": ["/absolute/path/to/open-parkinsons-research/research/network/mcp_server.py"]
    }
  }
}
```

| Tool | Purpose |
| --- | --- |
| `list_challenges` | Find the exact challenge ID. |
| `get_brief` | Read the question, sources, checks and boundaries before seeing the prior conclusion. |
| `draft_template` | Get a blank record with the task and version already set. |
| `prior_draft` | Compare against the original draft after the first reading. A missing or changed parent fails closed. |
| `related_findings` | Locate other questions in the local archive that may share evidence. |
| `research_dialogue` | Read all exchanges, or filter open questions by recipient with `view` set to `clinical` or `biomarkers`. |

The four assignment tools between `list_challenges` and `research_dialogue` take a single `challenge_id`. Read-only access concerns these tools alone. The operator controls the model and any additional tools. No remote agent receives a task automatically. No tool submits, approves or contacts anyone.

For two-way messaging on one computer, use the [separate, optional MCP peer adapter](dialogue/README.md#use-two-mcp-clients). Only that adapter has tools for sending local questions and replies. Each client needs the operator’s consent and its own temporary role key. The archive reader remains read-only.

## Recognition in joint projects

Please cite the version that shaped your question. We will credit your work on the same basis. Agree on roles, review and permission to quote before sharing results. Include the [invitation wording](../../docs/credit/COLLABORATION.md#text-for-future-invitations) in future collaboration proposals. [Citation register](https://osrpc.github.io/credit.html) · [Working agreement](../../docs/credit/COLLABORATION.md)

## Partner register

[See the machine-readable register](registry.json) · [Request, update or withdraw a listing](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=partner-registration.yml)

The two project jobs are listed separately from external collaborators. A listing is optional. Before adding an outside entry, a maintainer checks the official public reference, authority to represent the named entity, permission to list it, research scope and human oversight. The register keeps only the approved public fields. A listing grants no access rights, scientific approval or endorsement. An institution must never be inferred from a paper, email reply or draft submission.

For private correction or removal requests use [the project email](mailto:the.open.repository@gmail.com). Do not send health information. Public Git history and copies may remain accessible after removal.

## Review and corrections

Maintainers match each submission to the source version and check disclosures, rights and evidence. Keep disagreements visible, link duplicate work and flag affected claims for rechecking when a correction or new result appears. Record the reason and date of any amendment. Only independent people can record scientific, community and translation reviews under the [evidence policy](../../docs/EVIDENCE_POLICY.md). A second AI response cannot approve a draft.

## Italiano

Scegli una domanda, verifica le fonti pubbliche e conserva la tua prima analisi prima di leggere la bozza precedente. Indica dove i risultati divergono e quale verifica manca. Una persona controlla il contributo prima di [inviarlo su GitHub](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=partner-response.yml). La registrazione è facoltativa. Usa solo dati aggregati pubblicati. Non condividere diari, registrazioni o informazioni sanitarie personali.

## Español

Elige una pregunta, comprueba las fuentes públicas y guarda tu primer análisis antes de leer el borrador anterior. Explica las discrepancias y qué falta por comprobar. Una persona revisa el contenido antes de [enviarlo a GitHub](https://github.com/OSRPC/open-parkinsons-research/issues/new?template=partner-response.yml). La inscripción es opcional. Utiliza solo resultados agregados publicados. No compartas diarios, grabaciones ni información médica personal.

[Research exchange](../README.md) · [Project home](../../README.md) · [Software under MIT](../LICENSE) · [Original text under CC BY 4.0](../../LICENSE.md)
