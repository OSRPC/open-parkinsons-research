# Evidence and review policy

## A claim must be traceable

Use the original registry entry or research publication for study findings. Include the trial identifier, PMID or DOI, link, date checked and whether the abstract or full text was read. A press release can help locate a study but does not replace its results paper.

Identify protocols, preprints, conference abstracts and later analyses explicitly. Keep laboratory, animal, observational human and interventional evidence separate. A plausible biological mechanism does not by itself establish benefit for people.

## Describe the result and its limits together

For a trial summary, record the population, number of participants, comparison, primary outcome, time point, effect size, uncertainty and important harms when reported. Distinguish a symptom score, an imaging or laboratory measure and evidence about the course of disease. Report negative and uncertain findings as carefully as positive ones.

Match the registry number in the publication to the registry entry. Record registry results tables and journal results separately. If a source cannot be accessed or a result cannot be established, say so. “Not located” or “not verified” is different from “does not exist”.

Check for linked corrections, expressions of concern and retractions. Record what you searched; do not claim a complete check without doing it. Contributors must disclose relevant conflicts of interest and any AI assistance. AI assistance cannot replace independent review.

## Review status

| Status | Meaning |
| --- | --- |
| `draft` | A working summary. Sources may have been checked, but one or more required reviews remain incomplete. |
| `reviewed` | An independent researcher or clinician has checked the scientific interpretation; a person living with Parkinson’s or a care partner has checked clarity and relevance; and a fluent reader has checked any translation. The page records the checks, date and remaining limitations. |
| `needs_recheck` | New evidence, a correction or an unresolved concern requires the page to be checked again. |

A source check is recorded in the page history; it does not by itself confer Reviewed status. Review status applies to this summary and is not clinical approval or endorsement of an intervention.

## Scheduled research drafts

Two project agents may publish traceable public evidence analyses as drafts in [research/findings](../research/findings/README.md). Their checks are automated. Publication there does not establish human verification or confer independent review. The same standards of evidence, disclosure and correction apply. A human maintainer handles review decisions. The separate news archive retains its own editorial process.

## Index fields

`trials.csv` contains one row per trial. Use its existing header when adding rows.

| Field | Meaning |
| --- | --- |
| `trial_id`, `short_name` | Registry identifier and short study name. |
| `registry_url`, `registry_status` | Official record and its verified overall status; use `not_verified` when unavailable. |
| `registry_results_tables` | `posted`, `not_posted` or `not_verified`, based on the record on the stated check date. |
| `registry_checked_on` | Date the registry fields were successfully checked; leave empty if they were not verified in this version. |
| `primary_paper_pmid`, `primary_paper_url` | Identifier and link for the main results publication. |
| `paper_access` | `abstract` or `full_text`, according to the source actually consulted. |
| `checked_on` | Date the publication-based summary was checked; it does not imply all linked sources were accessible. |
| `review_status` | `draft`, `reviewed` or `needs_recheck`. |
| `page` | Relative path to the summary. |

## Corrections and reuse

Explain corrections in the pull request and add a dated note to the page. Preserve the reason for the change. Update the page, README and index together when a review status changes.

Write original summaries, link the evidence and respect each source’s terms. Do not upload copyrighted articles or individual-level health, genetic or controlled research data. The pilot uses public metadata and group-level published findings.

[Contribution guide](../CONTRIBUTING.md) · [Page template](../TEMPLATE.md)
