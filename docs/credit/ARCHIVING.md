# Disclosure and archive checklist

[Recognition policy](README.md) · [Dated register](REGISTER.md) · [Machine-readable records](records.json)

## Before public disclosure

For a new idea, record the date, people, roles, sources and difference from earlier work in a private note first. Check for third-party rights, patient data, confidential information and potentially patentable technical details. Keep sensitive or potentially patentable details out of public issues, branches, AI prompts, correspondence to prospective partners and deposits until appropriately cleared. Record who made the decision and what can be released.

If there may be an invention, consult the relevant technology transfer office or a qualified patent professional before sharing the details. Public disclosure can affect novelty under [European Patent Office guidance](https://www.epo.org/en/new-to-patents/is-it-patentable). Identify any earlier disclosures and their dates for that discussion. A DOI cannot undo disclosure. This checklist is not a patentability opinion.

**Initial check, 18 December 2026.** The seven selected versions were already in the public OSRPC repository. This archive preserves those versions as AI-generated drafts. It introduces no new experimental results. Rights to linked publications and third-party material stay with their respective holders. No patent search, inventorship determination or legal clearance has been performed.

## Maintaining the register

1. Confirm the ID, title and status against the hypothesis file and the [research register](../../research/hypotheses/register.json). In a full Git checkout inspect the file history with `git log --follow --format='%H %cI %s' -- research/hypotheses/HYP-006.md`, substituting the correct file. Check for renames and earlier work before describing the first record.
2. Keep the original revision and its UTC committer time. Pin the version selected for citation separately. Verify bytes with `git show COMMIT:research/hypotheses/HYP-006.md | sha256sum`. The digest covers the UTF-8 Markdown including its final newline. Git times are recorded metadata, not trusted timestamps.
3. For each new item or material revision add a dated record to records.json, preserve prior versions and link the new citation in REGISTER.md and on the [website](https://osrpc.github.io/credit.html). Confirm permission for named individuals. Record role credit separately from scientific review.
4. Check for an existing DOI and any existing Zenodo upload for that item. For an update use [a new version](https://help.zenodo.org/docs/deposit/manage-versions/) of the same record. Keep distinct hypotheses separate. Never mint a duplicate DOI for an unchanged version.
5. For a [Zenodo deposit](https://help.zenodo.org/docs/get-started/quickstart/), verify the source and checksum, rights, privacy, AI disclosure and [terms](https://about.zenodo.org/terms/). Include the exact file, public source link, collective creator, authorised human roles, licence and draft status. Exclude private information. Do not upload the entire working repository.
6. After publication check the landing page, creator, contributor role, status, licence, files and DOI resolution. Record the version DOI only after verification, then update the citation and website. A blank DOI means no verified version DOI is recorded. Keep a dated correction history.
