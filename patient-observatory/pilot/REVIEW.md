# Patient Observatory review record

**14 December 2026 · Public personal diary available · Research enrolment closed**

The [personal diary](../README.md) runs in the browser. The separate email pilot was exercised with artificial accounts and simulated inboxes. No real health records were used. This is an internal implementation and evidence check. Independent review and clinical validation have not taken place.

## What people can do now

People living with Parkinson’s and care partners can test the diary with fictional answers. A tester can try the following tasks and tell us which words, buttons or steps were difficult.

1. Enter zero for speech, skip walking and record three days for tremor. Check whether the review page makes the difference easy to understand.
2. Edit the tremor answer, save a week and find it in **My trends**. Enlarge the text and switch languages. Are the options still readable and easy to tap?
3. Choose **Community** and **Sleep**. Explain why the percentages can change even if the same number of people reported sleep problems.
4. Take the research quiz. Check that an announcement of a trial cannot be mistaken for a treatment result.
5. Use a fictional week to try encrypted saving, restore an encrypted backup in an empty browser and practise erasing the diary. Use a test passphrase unrelated to any real password.

Use the [contribution guide](../../CONTRIBUTING.md) to suggest clearer wording or report an interface problem. Describe only the step, what you expected and what happened. Never include real symptoms, contact details, a passphrase, files, photos or screenshots of a filled diary in a public report.

## Review of the eight questions

Every answer counts distinct days in a Monday-to-Sunday week. Respondents may skip any question. The pilot needs review by people with Parkinson’s, clinicians and native speakers of each language. In particular, the following interpretations need testing before study use.

| Topic | What the diary counts | What to check with reviewers |
| --- | --- | --- |
| Speech | Days with difficulty making oneself heard | Noise and a listener’s hearing can affect the answer. Test wording for volume and intelligibility. |
| Walking | Days with difficulty walking | Check how to handle days without walking, walking aids and freezing. |
| Tremor | Days when shaking made a task harder | Distinguish interference from noticing a tremor at rest. |
| Stiffness | Days when stiffness slowed movement | Check overlap with slowness, pain and joint problems. |
| Sleep | Mornings when sleep felt unrefreshing | Check the meaning for people with irregular sleep schedules. |
| Fatigue | Days when tiredness prevented a desired activity | Check how respondents distinguish tiredness and sleepiness. |
| Mood | Days with low mood for much of the day | Review distress wording, access to support and how to explain that no one monitors entries. |
| Independence | Days when help was needed for a normally independent task | Ask how to handle ongoing support and changes in usual tasks. |

The diary does not diagnose Parkinson’s, stage the illness, screen for depression or generate medication advice. No combined severity score is computed. Before adopting a question for research, agree on its intended interpretation and a versioning plan for any changes.

## Completed technical checks

| Check | Result with synthetic data |
| --- | --- |
| Local diary and languages | English, Italian and Spanish views, larger text support, skip versus zero, editing, erasure, link selection, evidence calculations and quiz feedback checked. |
| Local storage | Encrypted recovery succeeded. Incorrect passphrases, modified backups and stale overwrites were rejected. |
| Email pilot | Same-browser, single-use links, failed delivery, consent, expiry, cross-account isolation, stale changes, sign-out and deletion exercised. |
| Reporting | In a 32-account scenario, 31 opted in. One withdrew before release. The old preview was rejected. The revised 30-account table was eligible. Missing answers and small categories were withheld. |
| After release | Account deletion removed access and excluded the account from a fresh calculation. The frozen group publication remained unchanged. |

Run `node --test test-diary.mjs` in the parent directory and `python3 -m unittest -v` in this directory. The tests do not assess delivery by a real email provider, validate the questionnaire or certify a deployment.

## Before enrolment

| Review | Evidence still needed |
| --- | --- |
| Patient and clinical | Record feedback on all eight questions, recall window, accessibility, translations and support pathways. Resolve issues and identify the accepted version. |
| Research | Name a responsible study operator. Define the research question, eligibility, recruitment, planned analysis, missing-data handling and how participants will hear about results. Document the applicable ethics determination. |
| Privacy | Identify the controller, a private contact, jurisdictions, purposes, appropriate legal bases, health-data conditions, rights, storage, deletion and retention periods. Check service providers, transfers, backups and the need for a data protection impact assessment. |
| Security | Select the separate host and mail provider. Check TLS, key management, rate limits, abuse response, audit access, recovery, real message delivery with controlled accounts, deletion and failover. Obtain a separate security review. |
| Release | Review identification risks, including repeated reports and external information. Re-evaluate the proposed group thresholds. Publish participant information in all supported languages before inviting people. |

For each review, retain the reviewer’s role, date, version examined, findings, outcome and follow-up privately. Publish only an appropriate outcome with permission. Do not place signatures, personal details, secret keys or participant records in GitHub.

## Reference material

- [Published sources and calculations](../EVIDENCE.md)
- [EDPB guidance on health and research](https://www.edpb.europa.eu/topics/specific-domains/health-and-research_en) and [pseudonymisation](https://www.edpb.europa.eu/topics/ai-and-technology/anonymisation-pseudonymisation_en)
- [ICO guidance on research](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/the-research-provisions/) and [special category data](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/lawful-basis/special-category-data/what-are-the-rules-on-special-category-data/)
- [OWASP session management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)

These references inform the review plan. The operator must determine which obligations apply to the specific study.
