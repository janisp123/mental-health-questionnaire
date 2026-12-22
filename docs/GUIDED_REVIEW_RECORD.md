# Guided questionnaire review record

**Publication decision: HOLD.** [Draft #110](https://github.com/janisp123/mental-health-questionnaire/pull/110), reviewed source `6705e89070043a4b35c7e4ce66f3cb4b8e2084c2`. The following are dated, evidence-scoped summaries recorded by Dot on 2026-12-11. They are not approvals, verbatim chat transcripts, or verification of a newer commit. No respondent data is included.

| Reviewer | Scoped verdict | Verified or reported evidence | Limits |
| --- | --- | --- | --- |
| Work | PASS for technical integration review, not publication | Candidate build, 33/33 local regressions, and [53/53 GitHub checks](https://github.com/janisp123/mental-health-questionnaire/actions/runs/48634639283) reported; reopened answers stayed out until confirmed and Guided did not change Full saves. | Physical phone, production HTTPS and clinical suitability not verified. |
| Codex | HOLD for report behavior | Built `python tools/build_questionnaire.py --candidate v0.2.30-guided` at the pinned revision; candidate contract and 20 fictional phone-width Chromium journeys across EN/LV/RU/UK. Explicit declines produce no item in the clinician-facing report, so they look the same as unasked items. Omission does not render as “No.” Reconfirmation and Full save isolation were verified in English. | Intercepted HTTPS, not production; physical devices, direct file opening and live HTTPS not verified. |

Work's scoped PASS does not resolve Codex's specific report finding. Reproduce the declined/unasked distinction on the current exact head and obtain an explicit report-disposition decision before treating the finding as resolved. Keep existing technical, qualified safety-review and separate publication gates. The review draft says not to merge or publish. This reconciliation changes no questionnaire text, behavior, reports, distribution files, production, or privacy settings.

## 22 December 2026 · Short questionnaire candidate

**Publication remains on hold.** This is a separate candidate based on the source recorded above. The distribution and the earlier review branch are unchanged. Build it with `python tools/build_questionnaire.py --candidate v0.2.30-guided`. The output opens directly in Guided and has no Full start path. Offline files do not save responses. The normal Full build has the same SHA-256 as main at `033252d124c27b862f87a750bf3d820b5686bdb5`.

On the original prototype, the clinician report omitted both an explicit refusal and an unasked item in all four languages. The new report includes a deliberate refusal neutrally. Skip, blank, unasked, declined topic details and hidden drafts remain outside the report. The opening question distinguishes past-only from current thoughts. Help is available on request. No answer opens a message, dialog or separate screen. Existing emergency wording stays in the questionnaire.

The changes cover timing and impact of energy changes, development and attention, avoidance across different recall windows, compulsions, sleep, eating, alcohol and medicine history. A skipped date cannot erase a confirmed history of self-harm. Independent safety questions precede optional topic detail. The report's editorial ordering is unchanged. No score, diagnosis or risk category is produced.

### Offline verification

Candidate HTML SHA-256 `b19859d4b92747054fe07150fa7c0474c198397c5a849fd4d0ed588e7219d7e5`. All answers were fictional.

- `tests/full_bank/test_runtime_guided_profiles.py` opened a local file at a phone-sized viewport in Chromium. All 60 scenarios passed in each of LV, EN, RU and UK. The [fixtures](../tests/full_bank/guided_fictional_cases.json) specify required facts and unrelated questions to exclude. The test visits the controls through completion and checks each expected item in the rendered clinician report. Unspecified answers are skipped. The cases include mixed presentations, a passive wish to die, current thoughts with and without intent, earlier thoughts and non-suicidal self-harm.
- A separate offline engine replay used the 10,000 previously generated fictional profiles and checked the report renderer with locales distributed across profiles. All facts appeared for 8,920 of 8,920 who accepted follow-ups. Of 1,080 who declined extra questions, 893 still had all specified facts. Every missing fact (237 across 187 cases) belonged to a group that was offered and declined. No other omission was detected. The median was 299 steps, including topic prompts. This replay is separate from the browser suite.
- The four-language browser regression covers manual help, uninterrupted navigation and neutral refusals. Simulated HTTPS checks cover isolated saves, opt-out and reconfirmation after returning to an eligible branch.

These are software checks against specified examples. They cannot establish clinical sensitivity or suitability. Next, obtain qualified review of the exact safety wording, routing and report, including the distinction between current and earlier experiences. Human translation and downloaded-file testing on a physical Android device remain pending. A verified versioned package, Drive readback and separate publication checks are still required.

## Visit Preparation Tool · 22 December 2026

The v0.2.30 package supersedes the earlier candidate instructions above for the non-diagnostic visit tool. The older optional build is excluded from distribution. The release builder includes only the shortened questionnaire and a separate observer form. This tool organises notes, cannot diagnose or predict suicide and does not send responses to anyone. Older saved data stays separate. The project makes no medical validation claim.

Release checks cover question routing, explicit refusals, hidden answers, age changes, timing of observations, storage isolation, printing, versioned artifacts, Drive readback and publication. See the [checkpoint](WORK_CHECKPOINT.md) for delivery status.
