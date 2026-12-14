# Optional research pilot

**Development only. Enrolment is closed.** Use synthetic records and a simulated inbox. The [local diary](../README.md) works without this software. This directory is not a live study, a place to submit responses or a registration page.

[Read the review record and try the patient usability tasks](REVIEW.md)

## Test without collecting information

From this directory, in an isolated Python 3.12 environment, run the following commands.

```sh
python3 -m pip install -r requirements.txt
python3 -m unittest -v
node --test ../test-diary.mjs
```

The Python suite uses temporary private storage, an in-process HTTP client and fictitious addresses. The JavaScript suite uses Node.js 22 or later. It checks the interface, translation strings, missing answers, editing, encryption and the separate portal view. Neither suite contacts a participant or an email server.

## What joining would mean

- A person reads the operator's participant notice and requests an email link. The one-use link expires after ten minutes. It also requires the browser cookie that was set when requesting the link. Use the newest link in the requesting browser. Opening it alone does not create an account. Joining requires confirmation and a separate consent check. The version of the notice is recorded.
- The service uses a keyed lookup derived from the email and a random account identifier. It has no name, nationality, country, postal address or location fields. The app handles the email during delivery. The mail provider sees it. The two databases share a join key and one service can access both. This design is **pseudonymous**. An email address can identify someone.
- The account holds up to 520 Sunday-ending weeks of eight optional counts and one current research priority. Zero is a response. A missing answer is excluded. Quiz answers stay in the browser.
- Group sharing starts off. Joining a group report requires a separate affirmative choice in **My data**. With permission, previously recorded weeks and future weeks may contribute. A participant can stop sharing, export a CSV, delete a week, sign out or delete the account. Deletion removes the active account, diary, current sessions, sign-in links and throttling records. Existing releases, copies already downloaded and provider backups require separate consideration.
- The personal diary view and released group reports are available whether or not a participant opts into sharing. There is no list of participants, search by person, public results API or raw export for researchers.

## Comparing weeks

The operator can preview the proposed report with `study.preview(end)`, using a Python date for the Sunday that closes a fixed 28-day window. Cycles are aligned to 4 January 2026, with at least a seven-day reporting delay. The week boundary for the portal uses UTC. The local diary uses the device’s calendar.

For each symptom, include one answer per account at both week 1 and week 4. Compare each participant with themselves. Count fewer, unchanged and more days, then report the number of pairs and rounded percentages. This is a measure of reported difficulty. Selection bias, missing weeks, ordinary fluctuations and changes in care can affect the counts. No causal or clinical inference follows. The optional priority table uses the latest choice among consenting accounts present in both weeks.

The proposed rules suppress an entire table below 30 contributors or if **any** category has fewer than five contributors, including zero. They are conservative test settings, without a guarantee of anonymity. There are no demographic filters. Review the risk from repeated releases, outliers and linkage before any release. Only an operator can call `study.freeze(end, reviewed)` with the reviewed result. A changed preview requires fresh review. Each period can be frozen once. Participants see only the most recent released report.

## Requirements before inviting people

1. Identify an accountable operator, a private contact route and the intended population. Agree on a protocol with people living with Parkinson’s and clinicians. Check wording, translations, accessibility and the distinction between personal tracking and research. Obtain any required research ethics and data protection reviews.
2. Document the applicable legal basis and health-data condition, purposes, risks, information rights, retention, withdrawal and data deletion including backups. Complete the privacy impact assessment appropriate to the project. Review hosting and mail providers, contracts, access and international transfers. Ensure the notice is readable in each supported language and versioned outside this repository.
3. Arrange a dedicated HTTPS service and independent security review. Test key rotation, disaster recovery, revocation, abuse controls, lost email access and safe handling of account changes. Restrict operator access and avoid collecting IP addresses or storing request bodies in logs, traces, analytics and crash reports. Use a trusted edge with request size limits and mail-abuse controls. Check the installed dependency versions and lock the reviewed deployment environment.
4. Test delivery, sign-out, consent and deletion end to end with a controlled mailbox. Test the disclosure policy on simulated populations. Arrange support and a response plan for privacy incidents. No one is monitoring diaries for clinical emergencies.

## Implementation notes

`app.create_app` is an ASGI factory. It fails closed without explicit configuration. Configuration belongs in a dedicated environment or secrets manager, outside both the repository and the local diary. No public deployment is configured. The built-in mail adapter uses authenticated SMTP over TLS on port 465.

| Setting | Purpose |
| --- | --- |
| `OPR_ENABLE` | The deployment gate recognises `approved-pilot`. This setting cannot provide approval. |
| `OPR_ORIGIN` | Dedicated HTTPS origin without a path, query or trailing slash |
| `OPR_PRIVATE_DIR` | Private directory outside the repository, accessible only to the service account |
| `OPR_SECRET` | Persistent 32-byte random secret, hex encoded. Losing it can make diaries irrecoverable. |
| `OPR_NOTICE` | Path to the participant notice as a UTF-8 plain text file |
| `OPR_SMTP_HOST`, `OPR_SMTP_USER`, `OPR_SMTP_PASSWORD`, `OPR_SENDER` | Reviewed mail provider and sender credentials |

The service keeps separate SQLite files for access and encrypted diary payloads. It uses separate keys derived from one master secret. Group releases and operational metadata are stored in the clear inside the private directory. The server enforces an absolute 30-minute session limit and a ten-minute limit since the last authenticated diary or sharing request. Session and request cookies are secure and HTTP-only. The portal clears the visible diary on expiry. Reloading the portal prompts for a new link. It will not automatically show a diary on a shared device. The operator can read the records with the service key. This is not end-to-end encryption.

Further reading includes the [EDPB health and research overview](https://www.edpb.europa.eu/topics/specific-domains/health-and-research_en) and [OWASP guidance for one-time email links](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html).
