### 2026-12-09 · v0.2.29: Clearer timeframes and answer explanations

Source candidate: put complete explanations directly on 40 frequency scales and 12 compatible interference scales, including the caregiving impact question. On reviewed 28-day scales use “the past month (the last 28 days)” without changing the source recall window. Preserve original frequency ranges, stored codes, reports, support, and saved progress.

### 2026-12-09 · v0.2.28: Plain-language frequency estimates

Source candidate: add estimation cues and optional original intervals to 40 day-frequency questions in four languages. The question bank, answer meanings, existing reports, safety paths and saved-progress format stay unchanged. See [answer scale review](ANSWER_SCALE_REVIEW.md).

### 2026-12-08 · v0.2.26: Browser-tab icon

Add an embedded light/dark-aware icon. Questions, guide content, and autosave are unchanged.

### 2026-12-07 · v0.2.25: Account-free browser autosave

Save committed answers and resume locally on a dedicated HTTPS origin. Default on with first-screen notice, controls to disable or delete, and manual files retained. Do not enable on a shared origin; other same-origin applications can access browser storage. No network or data collection is added.

### 2026-12-07 · v0.2.23: one-line Support and shorter help

Reduce in-app information and public landing copy further. The Support section is one emergency sentence; automatic safety prompts and questionnaire content are unchanged.

### 2026-12-07 · Questionnaire information sections — STARTED

Shorten the landing page and expandable in-app information, retaining the non-diagnostic, support, consent, and private-file safeguards. Branch `fix/short-questionnaire-information` starts from live v0.2.21 delivery `a392b6d4`. No question, answer, report, or feedback processing changes. [PR #92](https://github.com/janisp123/mental-health-questionnaire/pull/92) uses a five-step app guide, shorter help/privacy and feedback copy, and six compact landing sections. Version 0.2.22 is a source candidate; the verified app and Drive pair remain v0.2.21. Next: final checked-PR review and explicit publication decision.

### 2026-12-07 · v0.2.21: shorter first screen

Shortened the opening in all four languages, removed the updates list from the UI, and displayed the current app version. Support, instructions, file actions, question bank, clinical report logic, feedback contact and contributor wording remain unchanged. The Drive pair was verified; Pages is checked separately.

### 2026-12-07 · v0.2.20: project contact

Use the work mailbox for project feedback in all questionnaire languages. The email action still opens a draft for separate project feedback only; questions, answers, reports for clinicians and progress files are unchanged. The Drive copy was replaced and verified; GitHub Pages publication is checked separately.

## 2026-11-18 — Shared AI project protocol v1.0 (chat; documentation/CI only)

Owner-requested canonical TD preflight, chat/cw/codex vocabulary, separate decision/playbook files, PR checklist, automated structural check and future-project setup guidance. Preserved all pending TD items and questionnaire-specific privacy/clinical/release gates. This update does not modify questionnaire code, medical text, translations, reports, review package or public release. GitHub PR and CI determine integration status; no publication claimed.

# Active development changelog — mental-health-questionnaire

### 2026-11-17 · README presentation — LOCAL VERIFIED

README now puts the browser action first, describes the hobby project and ChatGPT/Codex assistance plainly, and summarizes the main user features. Opening/privacy instructions, technical guidance, source/package/history links and clinical/translation/device/reuse limitations are preserved. Build-command example now uses v0.2.19. File checkpoint: `README.md`, based on main `4f974b19306ff477ba0da7fd9ff3d7adff155386`.

Local README links, one stable Drive-folder download action, broad-count thresholds and whitespace checks pass. Hosted browser HTML was read back byte-identical to the existing v0.2.19 package (SHA256 `7da39069910957d64cfee923ac18c6eb940ea09d3d510c40bb91140e2c306ce3`). Current screenshot is unchanged. Documentation only; app, guide, packages, distribution metadata, TD list and active delivery checkpoint are unchanged. No new runtime or device verification is claimed. Remote publication pending checked PR; no Drive update or release required.

### 2026-11-16 · Usage/update-information v0.2.19 — LIVE VERIFIED

Existing task located on specified branch at107d0b5, latest-ten correction read; checked PR73 merged47ff67d before main-based implementation. Added by ChatGPT; Implemented by Codex through PR74 (clean source4960c24). Local48/48 and all source/delivery CI passed; independent review clean. Delivery PR76 merged f9d3416, Pages 43931263739 succeeded. Hosted/package/Drive HTML SHA2567da39069910957d64cfee923ac18c6eb940ea09d3d510c40bb91140e2c306ce3 matches exactly. Stable Drive pair/sharing preserved,18 archived, one-page guide inspected, README screenshot current.

Live all-language guide/links/keyboard, ten truthful dated compact entries, absence of plans/empty sections, three widths, old/current progress and clinician PDF checks passed with no browser errors or answer requests. Detailed source history retained; five unrelated TD items unchanged, completed existing task removed after verification. No bank/answer/recovery/report changes. Evidence: review/checks/2026-11-16-usage-update-information-live.json. Nothing partially implemented; human reviews/device tests and indexing remain pending.

### 2026-11-16 · Usage/update-information v0.2.19 — DRIVE VERIFIED

Existing task Added by ChatGPT at107d0b5/PR73; Implemented by Codex through PR74, checked/merged tree identical. Local48/48 and all source CI passed, including real offline opening in CI. Both opening modes, dated latest10 short summaries with retained truthful detailed records, and complete patient-facing plans removal verified across LV/EN/RU/UK. Keyboard/three-width/feedback/progress/report checks and independent review passed. Clean-source4960c24 package and one-page guide rendering inspected;18 archived. Stable Drive pair read back byte-identical, IDs/folder/sharing preserved. Original TD entry removed only after verification; five unrelated tasks remain. No question/answer/recovery changes. Evidence: review/checks/2026-11-16-usage-update-information-drive-sync.json. Next: checked delivery and hosted verification.

### 2026-11-16 · v0.2.19 source and Drive — VERIFIED CHECKPOINT

PR74 merged75f8a43, identical checkedf30c63d tree. Source app43927704762/discovery43927704839/full43927704772 passed, including real offline opening. Drive19 HTML/PDF replaced in original IDs and downloaded byte-identical; folder/permissions preserved and exactly two current files. Hosted remains18 pending checked delivery metadata. Local full suite still finishing with no failures so far; do not claim its final result yet. Source/Drive evidence is verified independently of that pending local run. Next: complete verification record, TD completion and hosted delivery.

### 2026-11-16 · Usage/update-information v0.2.19 — PACKAGE STAGED

Clean-source4960c24 HTML/PDF/ZIP built and verified against current source. Previous18 pair archived intact. Focused catalog/browser checks, all-language keyboard disclosures/compact-history/date correspondence, three widths and no-request checks passed; independent review found no issues. Full suite remains running; original TD retained pending final verification. Guide rendering/visual inspection and source PR checks precede deliberate Drive/hosted delivery. Verified distribution remains18.

### 2026-11-16 · Usage/update-information task — SOURCE CHECKPOINT

Existing task Added by ChatGPT at107d0b5 fetched from its specified branch, including latest-ten correction; checked PR73 merged47ff67d. Main-based implementation by Codex adds both opening modes and deliberate links, separate compact dated summaries aligned to retained detailed records, removes patient-facing plans labels/markup and aligns guide opening instructions. No duplicate TD task, bank/answer/recovery changes or new distribution. Catalog regression failed first then passed. Target19; focused/full checks, review and package/delivery pending. See current checkpoint and plan.

### 2026-11-16 · Durable descriptions v0.2.18 — LIVE VERIFIED

Implemented by Codex through PR70; all required source/delivery CI and local48/48 passed. Delivery PR71 merged 907a236, Pages 43880298345 succeeded. Live HTML equals package/Drive SHA256207a7eb5d7ae57361a4d5d94a6e7a9f31776fedf53a781c7f984118c85276d97. Stable Drive IDs/folder/sharing preserved; old17 archived. Landing body/meta/embedded summaries, README and all-language footer use broad truthful totals; exact technical counts remain. GitHub About has no exact totals. Existing release description stale totals corrected in EN/RU/LV and read back; historical tag/title/target/assets preserved. Independent review, browser layouts and no-error/no-answer-network checks passed. Rule/regressions guard future descriptions. No question/runtime/branching/recovery changes. Evidence: review/checks/2026-11-16-durable-descriptions-live.json. Nothing partially implemented; five unrelated TD items and human reviews/indexing remain pending.

### 2026-11-16 · Durable descriptions v0.2.18 — DRIVE VERIFIED

Source PR70 merged after local48/48 and all three required CI checks, identical checked/merged tree. Independent review found no issues. All-language footer and phone/desktop widths passed. HTML/PDF read back byte-identical from existing Drive IDs; parents/sharing preserved. Clean-source18 package, guide rendering and previous17 archive verified. GitHub About already uses durable copy. Exact technical counts remain718/15; no question/runtime changes. Evidence: review/checks/2026-11-16-durable-descriptions-drive-sync.json. Next: checked delivery merge, guarded Pages publication and live readback. Human reviews remain pending.

### 2026-11-16 · Durable-description package — STAGED

Clean-source18 HTML/PDF/ZIP built and verified; previous17 pair archived. Source changes only public wording/notes/instructions and tests, not question data/runtime. Source publication guard must retain17 until verified18 Drive metadata lands; a rejected early publication cannot alter the live site. Next: full/exact-head CI, verified distribution and final live readback.

### 2026-11-16 · Durable public descriptions — SOURCE CHECKPOINT

Public README, three landing locales/English metadata/embedded summaries and all active app footer catalogs now use over700 questions in more than10 sections or localized equivalents. Removed stale footer712/15/48 wording. Exact technical counts/progress/archives retained. GitHub About has no exact totals and remains accurate; “git devotions” interpreted as repository descriptions/metadata. Added repository instruction and threshold/copy regressions; old footer-expectation test failed then updated to the approved public contract. Target18 due app text/package change; no clinical/runtime/question changes. Next: full checks, clean-source package, checked delivery and live readback.

### 2026-11-16 · M06 action/intent history v0.2.17 — LIVE VERIFIED

Implemented by Codex through PR67 (2dad8c3, checked25c6bcc tree preserved); local48/48 memory and all required real-file CI passed. Scope-loss review regression reproduced then fixed: essential context survives clinician PDFs. Delivery PR68 merged0132859, identical checked tree, app43874698978/discovery43874698947/full43874698903 passed. Pages43875827407 succeeded.

Drive/hosted/package17 HTML is byte-identical, SHA256 `6df6f99569de95371037d653d3072ecef7d8aea8ad1c17e50a648ba6ef421e31`. Stable Drive pair read back; folder/permissions preserved. Live all-language M06_26/27 routing, old/current progress, PDF scope, hidden stale timing, phone/desktop widths and zero browser errors/answer requests passed. Landing counts718/links and README current. Evidence: review/checks/2026-11-16-action-history-live.json. Nothing partially implemented; human clinical/translation/device review and editorial calibration remain pending, five unrelated TD items unchanged. Next: those reviews or separately authorized work.

### 2026-11-16 · Action history v0.2.17 source/Drive — VERIFIED

PR67 merged as2dad8c3, checked25c6bcc tree preserved. Source c98fac6. Local48/48 memory; app43873327127/discovery43873327541/full43873327055 passed, including real offline opening. Independent review report-scope issue reproduced then fixed and verified in all locales/PDFs; all history/timing choices, old/current recovery, stale-hidden-child, existing urgent prompts and rollback comparison passed. Drive17 pair downloaded byte-identical, IDs/folder/sharing preserved; guide rendered/inspected,16archived. Landing718 and distribution metadata travel together. Evidence: review/checks/2026-11-16-action-history-drive-sync.json. Next: checked delivery merge and live verification. Human reviews pending; no clinical score or automatic attempt classification.

### 2026-11-16 · v0.2.17 package — SOURCE CHECKPOINT

Source `c98fac6` clean build, current-source HTML/PDF/ZIP verification passed. HTML SHA256 `6df6f99569de95371037d653d3072ecef7d8aea8ad1c17e50a648ba6ef421e31`; guide unchanged, rendered and inspected. Archived v0.2.16 pair intact. Final full checks are running; no new Drive/hosted delivery yet. Next: checked source PR, deliberate Drive readback and matching landing718 publication.

### 2026-11-16 · Independent M06 action history — LOCAL SOURCE CHECKPOINT

Added by Codex; implemented locally, delivery pending. Separate catalog/hook adds M06_26 after M06_09 and M06_27 timing only for affirmative A–D. Existing No to self-harm/attempt/current thoughts does not hide the new independent item. Seven approved distinctions, lifetime occurrence with most-recent-occasion intent, and self-harm/indifference scope help. Timing labels copied from unchanged M06_09. Broad action history is not automatically classified as an attempt; existing source/runtime/emergency rules preserved.

Build regression observed missing IDs, then passed with malformed-data rejection, exact recency labels and disabled-hook rollback comparison. Disabled-hook browser regression failed on the missing item. Initial all-answer/locale progress/PDF/branch run passed. Independent review found that clinician reports omitted essential scope held only in help; regression reproduced the omission. Scope is now mandatory in report-visible wording, with short help retained in the UI. Final full-suite verification is running. Target17/718; current verified distribution remains16. Next: focused/full checks, clean package and checked release.

### 2026-11-16 · M06_25 v0.2.16 — LIVE VERIFIED

Optional M06_25 is implemented by Codex through PR #64 in the existing M06/current section, with a separately removable catalog and explicit editorial priority (more likely4, every other choice3). No clinical score, current-risk inference or new emergency trigger. Delivery PR #65 merged as `ee8060222e3b4ebdc18903e78f0227b8aee497bb`, tree equal to checked `6fcdc43c28ed1290c3a615e119cdc1e125552085`. All required delivery checks passed (43842642981 / 43842642732 / 43842642747). Automatic Pages **43843288872** succeeded.

Actual live v0.2.16 response is byte-identical to verified Drive/package HTML, SHA256 `6eccfdbedb9e1cd2bf33ff2b4cbf501ec3babf777e8e652e4db8914ab6c46495`. All native landing pages match checked bytes, show716, retain one stable Drive-folder download and open exact current HTML. Live LV/EN/RU/UK question wording, metadata priorities, negative-current-thought reachability, affirmative/uncertain progress, clinician PDF text, phone/desktop layouts and hosted/offline recovery transfer passed. Zero browser errors or answer-related requests. During final audit, corrected the synthetic prior-release fixture from an ignored appVersion field to the real version field; repeated all24 response/locale PDF/recovery combinations and live prior-version imports passed. No app/package bytes changed for that test correction. [Live evidence](review/checks/2026-11-16-m06-context-live.json).

GitHub source/package, stable Drive pair, README and hosted/landing descriptions are current at v0.2.16/716 items. Five unrelated TD items remain. Nothing is partially implemented. Human clinical/translation and physical-device testing, and calibration of draft editorial priorities remain pending. Next: those reviews or separately authorized TD work.

### 2026-11-16 · M06_25 v0.2.16 implementation and Drive — VERIFIED

Implemented by Codex through PR #64, merge `f5ba8acd326cbb89d202c2597636253765c80737` matching checked head `5d1d4c75c727ebac7d224842ed91b88166de40d7` tree. Local suite46/46 in memory mode; all three required CI checks passed (43841399631 / 43841399706 / 43841399665), including real offline opening. All choices/locales, progress, PDF, skip/back, independent additive rollback, old-source parity, current urgent prompts and phone renders passed. Independent review found no actionable issue. New hypothetical question uses editorial review priority4 for more likely and3 for all other codes, without a clinical score or new emergency trigger.

Replaced existing Drive HTML/PDF in place with v0.2.16 and downloaded both byte-identical; IDs/folder/permissions preserved and folder contains exactly the pair. HTML SHA256 `6eccfdbedb9e1cd2bf33ff2b4cbf501ec3babf777e8e652e4db8914ab6c46495`. Guide bytes unchanged/rendered inspected; v0.2.15 archived and review/v0.2.16 tagged. Delivery evidence: `docs/review/checks/2026-11-16-m06-context-drive-sync.json`; source/runtime evidence in corresponding verification JSON. README/current docs are updated; landing716 is committed with verified distribution metadata to avoid publication ahead of Drive. Five unrelated TD items unchanged.

Next: checked delivery merge, Pages deployment and live byte/M06/progress/report verification. Existing hosted copy remains15 until that deployment. Human clinical/translation/physical-device review and editorial calibration remain pending.

### 2026-11-16 · v0.2.16 package and release-preview correction — VERIFIED

Clean package source `d981f1f` includes M06_25 and its modular editorial rule. HTML/PDF/ZIP current-source verification passed; HTML SHA256 `6eccfdbedb9e1cd2bf33ff2b4cbf501ec3babf777e8e652e4db8914ab6c46495`. Guide bytes unchanged and rendered page inspected. Previous v0.2.15 pair archived intact. Full maintained checks are running.

Release staging exposed a publication-test coupling: checking landing counts against a newly staged package would force advertising v0.2.16 before Drive verification, triggering the publication guard on the source merge. Reproduced with staged716/verified715; count regression now follows the verified distribution count, while upcoming landing716 changes are deferred to the delivery-record commit. All five publication tests pass after the correction. App/package bytes and strict version/source/hash deployment guard remain unchanged. Next: required exact-head CI/merge, intentional Drive readback, then update distribution and landing counts together.

### 2026-11-16 · M06 responsibilities context — LOCAL SOURCE CHECKPOINT

Added by: Codex. Implemented by: Codex (local source; release pending). Added one optional M06_25 after M06_24 in existing M06/current section, isolated in `src/questionnaire/m06-responsibility-context.json` with LV/EN/RU/UK text and code-specific editorial metadata. More likely=4; less likely/no change/nonapplicable/uncertainty/refusal=3. No clinical score, automatic emergency inference or changed current-intent/safety questions. Existing 712 frozen records, M46 items and recovery schema remain unchanged.

Build regression observed missing-item failure before implementation then passed; malformed metadata rejected and disabling only this hook reproduces the prior bundle exactly. Report-priority/source/translation/catalog checks pass. Runtime test against the old bundle failed on absent M06_25; the implementation run exposed a test expecting Previous on the end-of-section Results screen, corrected to the existing Back path. All-response/locales/progress/PDF run now passed, including skip/back and existing current-intent emergency prompts; no requests or browser errors. Phone renders inspected. Independent review found no actionable issue. Full maintained suite is running. Target v0.2.16/716; no new Drive/hosted version yet. Next: finish review/tests, clean-source package and verified publication. Newer progress containing the new ID needs a retained reader or explicit migration when rolling back; never silently discard its response.

### 2026-11-16 · Public surfaces synchronized — LIVE VERIFIED

PR #62 merged as `07fca71975418337dedbd594eb82cf7ad61b247a`, tree identical to checked `a2fc14808f4470ee8da51e2669451fbe826d40d8`. Three required CI checks passed (43835941086 / 43835940991 / 43835941043); automatic Pages **43836481721** succeeded. All English/Latvian/Russian landing responses match checked output byte-for-byte and describe 715 questions, added coordination/speech/rare-stuttering coverage and immediate/copy/save-later feedback privacy. Open actions return exact v0.2.15 package HTML, each page retains one stable Drive-folder download link, and 320/390/1280px checks pass without browser errors. Screenshots visually inspected. [Readback evidence](review/checks/2026-11-16-public-overview-live.json).

README already describes v0.2.15/715 and both additions. Drive names/sizes/parents/modification times still match the byte-verified pair; no identical upload or version bump was made. Architecture, file index, release-policy distinction and current publication pointers are aligned. Existing GitHub About description/homepage remain accurate; an optional wording change was denied HTTP 403 by the integration and did not change repository settings. No app/question/guide/package bytes changed. Search indexing, clinical/language review and physical-device testing retain their pending status. Next: those reviews or separately authorized TD work; no required release or public-page update remains.

### 2026-11-16 · Public overview parity correction — SOURCE VERIFIED

Follow-up audit found stale public landing descriptions after the v0.2.15 app delivery: published count still said 712 and the English feedback description mentioned saved feedback only. Corrected all three landing locales (including embedded language summaries and English metadata) to 715 active questions, focused coordination/speech/rare-stuttering coverage, immediate/copy/save-later feedback and deliberate email privacy. Updated two active documentation count descriptions and clarified release-policy baseline versus active count. README already correctly records v0.2.15, 715 questions and both additions. Drive metadata confirms the same byte-verified v0.2.15 pair and unchanged IDs/modified times.

Dynamic publication-count regression failed on 712 versus delivered 715, then all five discovery tests passed. Real local HTTPS landing/open/offline/progress/report/phone-width checks passed (offline component labelled memory mode). Independent review found no actionable issue. App/package/source-question bytes remain unchanged; no new version or duplicate Drive upload is needed. Next: checked PR, Pages deployment and actual live landing-byte readback.

### 2026-11-16 · v0.2.15 feedback/M46 release — LIVE VERIFIED

Both completed tasks: Added by ChatGPT, implemented by Codex through PR #59. Final delivery records merged through PR #60 as `fb680457a81ef9a6d0d8ee3ac798fdd9bd6ca1d2`, identical to checked head `8d94f409bebae35abaec44d22e3997a8d96ccd76` tree. All three required delivery CI runs passed (43833883839 / 43833883898 / 43833883910). Automatic Pages run **43834305197** succeeded.

Live questionnaire returned HTTPS 200 with HTML content type and exact v0.2.15 package/Drive bytes: SHA256 `71c9036ed014b2e7d2a91b37cd1c431ec7c829fe17dad0cf6738218e07ad242e`. Actual live browser flows passed in LV/EN/RU/UK at 320/390/1280px: question-only feedback/copy, edited-draft invalidation, immediate attempts excluded from queue, M46 additions after negative broad screen, rare-stuttering choice, old/current progress and all three new question texts in clinician PDFs. No browser errors or answer-related HTTP requests. Initial live test left its cancellation stub active for later progress imports; corrected test setup and complete live rerun passed. No real email sent. [Live evidence](review/checks/2026-11-16-feedback-m46-live.json).

GitHub, existing Drive files and hosted questionnaire now agree on v0.2.15. Five unrelated TD items remain. Nothing is partially implemented. Human clinical/translation, draft-priority calibration and physical-phone checks remain pending. Next: those reviews or a separately authorized remaining TD task; no further hosting/package change is needed.

### 2026-11-16 · v0.2.15 implementation and Drive delivery — VERIFIED

Added by: ChatGPT (both original TD items). Implemented by: Codex, verified through PR #59. Merge `45c4c8cfc1db56ed2f58b8b8caa7602216781198` equals checked head `ffea6336a5231c9204d5661cf838649593d82ade` tree. Final local suite: 44/44 in labelled memory mode. All required exact-head CI passed (43832907609 / 43832907547 / 43832907669), including real offline opening. Both changes are implemented in all active locales; no new diagnostic score, old-answer reinterpretation or recovery migration. Independent-review stale-copy fix passed its observed-failing regression and full suite. Phone-width controls and guide visually inspected. No real email sent.

Existing Drive HTML/PDF replaced in place, renamed to v0.2.15 and downloaded byte-identical; IDs, folder and permissions preserved. Folder contains exactly the current pair. HTML SHA256 `71c9036ed014b2e7d2a91b37cd1c431ec7c829fe17dad0cf6738218e07ad242e`; PDF hash unchanged. Archived v0.2.14 and retained review/v0.2.15 snapshot. Delivery evidence: `docs/review/checks/2026-11-16-feedback-m46-drive-sync.json`; technical evidence: corresponding verification JSON. Removed only these two completed TD items; five unrelated tasks remain.

Next: merge checked delivery metadata, observe Pages refresh and verify actual live bytes/feedback/M46/progress/PDF behavior before final handoff. Current hosted copy remains v0.2.14 until that deployment. Human clinical/translation and physical-phone review remain pending.

### 2026-11-16 · v0.2.15 package — CLEAN SOURCE CHECKPOINT

Source `2b81137` contains both additions and the independent-review stale-copy fix. The new regression observed the stale preview before the fix and now passes with all focused feedback checks. Built v0.2.15 from clean source (`source_dirty: false`); current-source HTML/PDF/ZIP verification passed. HTML SHA256 `71c9036ed014b2e7d2a91b37cd1c431ec7c829fe17dad0cf6738218e07ad242e`; guide remains byte-identical and its rendered page was visually inspected. Archived the v0.2.14 repository pair intact. Final full suite is running in labelled memory mode; real offline CI, PR merge and Drive/hosted readback remain pending. Existing public distribution remains v0.2.14 until deliberate verified delivery.

### 2026-11-16 · Immediate feedback and M46 additions — LOCAL SOURCE CHECKPOINT

Added by: ChatGPT (TD entries preserved). Implemented by: Codex (local source; release pending). Added explicit single-question email preparation/copy/manual fallback without sending, queuing, medical data or navigation changes. Existing save-for-later retained. Added independent M46_07/08/09 after M46_03 in a validated supplemental catalog; all 712 frozen source records unchanged, 715 active items. LV/EN/RU/UK and patient-facing notes aligned; shared target v0.2.15.

Node feedback regression and M46 builder checks observed failing before implementation, then passing. Focused browser feedback and M46 old/current recovery, all-locale clinician PDF and negative-broad-screen navigation passed in labelled memory mode. Initial browser/file-mode attempts were blocked by managed environment; no device/file-opening claim. First full run: 43 passes, one new test failure due to a Playwright stub returning/invoking an assigned arrow; corrected and focused test passed. Independent source review found stale manual-copy feedback after edits; reproduced with a failing regression and corrected by invalidating the preview. Phone-width layout checks passed at 320/390px in all locales. No actual email was sent.

Synchronization: changes are local only; main, hosted app and Drive remain v0.2.14. Next: finish review-fix regression/full checks, clean-source package, checked PR and verified distribution. Human clinical/language and physical-phone reviews remain pending.


### 2026-11-15 · Open questionnaire from landing pages — LIVE

Added by: Codex. Implemented by: Codex, verified through PR #56 and live readback. PR #56 merged as `6206bab5bf6a2887ea3a611c5e395a4f2deed686`, preserving checked head `675dd99c5a90a46ffa2fa6eee29766cf61878d46` tree. All three required checks passed (app 43748773348, discovery 43748773277, full 43748773297), including all 41 maintained checks with real offline file opening. Automatic Pages publication **43749133437** succeeded for that merge.

English/Latvian/Russian landing pages now provide online-open and existing Drive-folder download actions. Hosted `/questionnaire/` is exact v0.2.14 package HTML, also compared with an actual Drive download: SHA256 `7400e18606e857b8782fa12079dba9cdb794895a4207533414fddaedd630dbf2`. Every live landing page, sitemap and app returned HTTPS 200 and byte-identical checked output. No separate app source, changed questionnaire/guide/translation, version bump or Drive upload. Future hosted refresh follows verified Drive-sync records; strict version/source/pair/hash checks prevent publishing a newer package ahead of Drive. Preview CI remains compatible with unshipped packages.

Local HTTPS and live browser flows passed from all landing locales: 320/390/1280px layouts, fallback-font headings, app languages, hosted/offline progress transfer, clinician PDF with negative/uncertain/refused/medicine responses, private invitation and no answer-related requests. Local offline loading was labelled memory mode; CI used real file opening. One independent review identified future-release test coupling, corrected with regression evidence. CI also exposed Russian narrow-heading overflow, reproduced and fixed with heading wrapping. The live verifier now reads the actual browser navigation response rather than issuing a duplicate API-client request. Desktop actions and narrow translated heading visually inspected.

Evidence: `docs/review/checks/2026-11-15-hosted-questionnaire-live.json`. Removed the completed online/offline task from TD; existing attribution rule and five unrelated pending/deferred items remain. Checkpoint records current live state. Human clinical/language and physical-device review, search indexing and other TD remain pending. Next: review those outstanding items separately; no further hosting or download change is pending for this task.


### 2026-11-15 · Hosted landing-page font fallback — VERIFIED

Exact-head CI for `3601a8d7f473ebdfa00961877a743425eb268dc0` passed 40 checks but exposed a Russian landing-page heading overflow in the new hosted test. Reproduced at 320px with a wider system-font fallback: the privacy heading exceeded its card and page width. The new font regression was observed failing; shared heading `overflow-wrap: anywhere` now keeps it within the card and the full focused HTTPS/offline flow passes. Added locale/width/overflow diagnostics to avoid opaque future layout failures. All five publication tests also pass.

No app/package/guide/Drive bytes changed. Next: push this corrected final head to PR #56, require fresh exact-head CI, merge and observe Pages publication, then verify actual live bytes and hosted/offline behavior before completing TD.


### 2026-11-15 · Hosted questionnaire — REVIEW CORRECTION VERIFIED

Source checkpoint `88023e3ed4e51b55c611df97552f1a84d2d4b2de` is pushed in draft PR #56. One independent review found a future-release deadlock in test callers: the positive guard fixture assumed real repository Drive parity, and ordinary HTTPS CI staging enabled the deployment-only guard. A synthetic unshipped-package fixture reproduced the failure. Corrected tests synthesize matching metadata only for the positive guard case, prove ordinary previews work before Drive upload and publication rejects mismatches before staging, and keep CI hosted staging in preview mode. Deployment retains strict verified parity. No other actionable findings were reported.

All five publication tests pass after the correction. The actual current Drive HTML was downloaded and matches repository v0.2.14 byte-for-byte (`7400e18606e857b8782fa12079dba9cdb794895a4207533414fddaedd630dbf2`); no upload occurred. Hosted/offline integration is rerunning after this test-only correction. Next: final exact-head CI, ready/merge PR #56, observe automatic Pages deployment, live HTTPS/byte/browser readback, then finish TD/checkpoint documentation.


### 2026-11-15 · Hosted questionnaire — SOURCE CHECKPOINT

Planning/TD checkpoint `3087dc3` is pushed. Implemented localized open/download actions and instructions, exact package-byte staging at `/questionnaire/`, and deployment guards requiring matching recorded Drive distribution. Website publication will run after verified Drive-sync evidence or approved website edits, while package/source commits alone do not publish a newer app ahead of Drive. Current downloadable v0.2.14 HTML/PDF and all app sources remain unchanged; no new package or Drive upload is needed.

The publication regression failed before implementation (hosted artifact absent) and now passes with five-file allowlisting, metadata/canonical preservation, checksum/unsafe-name/dirty-package rejection and preview-versus-publication guards. Current review package equivalence and original source index pass. Added a real local HTTPS hosted/offline integration check; its initial round-trip failure was a missing test dialog handler for the existing replace-session confirmation, now aligned with established helpers. Real HTTPS launch from every landing locale, 320/390/1280px layouts, all app languages, hosted/offline progress transfer, clinician report/PDF, private invitation and absence of answer-related network requests now pass. Offline loading is explicitly memory mode locally; physical-device testing is not claimed. Next: one independent review, exact-head CI and checked deployment/live readback.


### 2026-11-15 · Hosted questionnaire option — STARTED

Base main `65454bf06301d775b6383f026d09c1f8b1a62940`; branch `feat/host-questionnaire-20261115`. Implement an online launch action on the English/Latvian/Russian landing pages, retaining the stable Drive-folder offline download. Pages will publish the exact already-verified v0.2.14 HTML at `/questionnaire/`; no app/source question, release version or Drive-byte change is planned. Keep a single artifact and add a publication guard/trigger so later hosted updates follow verified Drive delivery.

Task is now recorded in TD with verified Codex attribution; plan/resume checklist: `docs/superpowers/plans/2026-11-15-hosted-questionnaire.md`. Current live site still offers download only. Next: failing publication regressions, builder/landing/workflow implementation, hosted/offline synthetic tests and one review; then checked PR, deploy, exact live-byte/readback evidence and final TD/changelog cleanup.


### 2026-11-15 · Completed TD entries removed

Documentation-only cleanup from main `ddf3238ed0a727f460c400ce1ca35aab86dbb51b`. Removed the fulfilled About-description/topics task after public metadata readback confirmed both are populated, the completed branch-migration section, the delivered panic-peak task details and six-area audit instructions/history. Retained only their genuine follow-ups: remaining wording/answer-choice proposals and question-focus accessibility proposal E4. Search-index verification remains pending; both optional-context and frequency-wording tasks remain deferred. Five pending/deferred entries remain, with existing content-approval gates intact.

Scope is only TD and this changelog. Questionnaire, package, translations, website, Drive distribution and v0.2.14 are unchanged. Next: review the remaining pending proposals separately; this cleanup does not authorize their implementation. No app build or Drive upload is needed.


### 2026-11-15 · Medication and safety guidance v0.2.14 — DELIVERED

PR #52 merged as `7c755fa0325ed20dd3a77874770cff531cc999f6`, preserving checked head `633c9c0ab15833b9b78acfec260afceacfab6d81` tree. Required app/discovery/full CI passed (43733188539 / 43733188532 / 43733188566) with real offline file opening. Clean source `8e63aefa0c53a505af0867db964e7848f1ad7215` builds the matching verified v0.2.14 pair/ZIP. Optional M14_02 observation examples and M02_09 safety-section guidance plus clearer medicine instructions/labels are present in all active locales. Original 712 questions, answer codes/conditions/support, progress format, reports and frequency scales remain unchanged; optional general-context question is deferred in TD.

All 40 local checks pass in labelled memory mode; focused failing-then-passing regressions, independent source review, 320/390px guidance, packaged older progress and clinician preview/PDF preservation are recorded. Guide rendered/inspected and unchanged. Both same-ID Drive downloads match exactly: HTML `7400e18606e857b8782fa12079dba9cdb794895a4207533414fddaedd630dbf2`; PDF `08b7a8b4042b7530453c1b65d3533a9e1023022c73085518d44cdb551ee61f75`. Clean version-ending names, folder/sharing and exactly the current pair are preserved. Previous v0.2.13 pair and snapshot `review/v0.2.14` retain rollback. Evidence: `docs/review/checks/2026-11-15-appointment-guidance-drive-sync.json`. Manifest/checkpoint now reflect actual readback; localized landing pages and stable Drive-folder download links remain valid without edits.

Next: human language/clinical review, professional report-priority calibration and outstanding TD/device/indexing work. No further app or Drive change is pending for this update.


### 2026-11-15 · Guidance v0.2.14 — LOCAL VERIFICATION COMPLETE

All 40 maintained checks pass (`dist/checks-appointment-guidance-final/results.json`, memory mode). Both previously observed failures now pass; legacy disabled-language builds and every guidance locale at 320/390px are covered. One independent review found no additional actionable issues. Clean source `8e63aef` and package/checksums remain unchanged; current package equivalence and source index pass. Evidence: `docs/review/checks/2026-11-15-appointment-guidance-verification.json`.

Resume: finish PR #52 using the final pushed head, require all relevant exact-head CI before merge, confirm merge tree matches, tag `review/v0.2.14`, replace the existing Drive HTML/PDF IDs, verify metadata plus byte-identical downloads, then update delivery evidence/checkpoint. Drive remains v0.2.13 until then. Optional general-context question and frequency redesign remain deferred; no further app changes are pending for this update.


### 2026-11-15 · Guidance v0.2.14 — PACKAGE PREPARED

Clean source `8e63aef` builds verified v0.2.14 HTML/PDF/ZIP with `source_dirty: false`. HTML SHA256 `7400e18606e857b8782fa12079dba9cdb794895a4207533414fddaedd630dbf2`; guide bytes remain `08b7a8b4042b7530453c1b65d3533a9e1023022c73085518d44cdb551ee61f75`. Guide rendered and visually inspected. Actual packaged synthetic older-progress import and all 18 clinician preview/PDF response rows/order pass in every active locale, without page errors or network requests; memory mode is explicit. The corrected help test passes at 320/390px; legacy translation-pack regressions pass. Independent source review found no additional actionable findings.

Preserved exact v0.2.13 pair/manifest under `archive/four-language/v0.2.13/`; current repository pair/README now point to v0.2.14. Drive still holds verified v0.2.13, unchanged. Final full checks are running at `dist/checks-appointment-guidance-final/results.json`; after PASS push/ready PR #52, wait for exact-head CI, merge, replace same Drive IDs and verify both downloaded bytes. No new question, clinical score or frequency change.


### 2026-11-15 · Guidance compatibility corrections — VERIFIED

Source checkpoint `7ee542ec30830467ea7518782fd53767e9408c15` is pushed in PR #52. Initial full run: 38 passed, 2 failed. Root causes: exact active-locale equality rejected the maintained legacy build with Ukrainian disabled; the expanded browser assertion matched both new guidance and existing medicine instructions. Validate the complete configured guidance catalog but apply active locales only; locate the expected rendered helper exactly. Translation-pack and focused guidance checks now pass; the browser correction is being verified. One independent whole-branch review found no additional actionable issues; readiness depends on these regressions and final suite. Drive access is resolved; current pair still v0.2.13. Next: final full suite, clean source commit/package, exact-head CI, merge and verified Drive update.


### 2026-11-15 · Medication and safety guidance — SOURCE IMPLEMENTED

Checkpoint: `a2035ac` plan/start record is pushed; draft PR #52 tracks `fix/medication-safety-guidance-20261115`. Added optional localized help to existing M14_02/M02_09 via a strictly validated overlay; corrected medicine instructions/strength labels and clarified observations/dose timing in LV/EN/RU/UK. Original questions/choices/conditions/support triggers/recovery/report priority remain unchanged. General-context question stays deferred. Source is now v0.2.14; current repository package and Drive remain v0.2.13 until reviewed delivery.

Focused regression was observed failing for missing M14_02 help before implementation, then passing; malformed schema/IDs/locales/blank text are rejected, original question text is preserved and helpers do not become clinician answers. Existing build/source-safety checks pass. Full maintained suite is running in labelled memory mode at `dist/checks-appointment-guidance/results.json`. Next: read results, one independent branch review, clean-source package, exact-head CI/merge and same-ID Drive readback.


### 2026-11-15 · Medication and safety guidance v0.2.14 — STARTED

Base main `6032f999587532e1e709cda85a4b5b8a04d7b437`; branch `fix/medication-safety-guidance-20261115`. Scope: clarify medicine-entry instructions/strength labels and optional examples; add M02_09 guidance locating the existing separate safety questions in LV/EN/RU/UK. Preserve 712 questions, original IDs/titles/choices/conditions, report priority, support triggers, recovery format and frequency scales. Optional general-context question remains deferred. Plan/resume checklist: `docs/superpowers/plans/2026-11-15-medication-safety-guidance.md`.

Checkpoint: planning recorded before product edits; current GitHub/Drive distribution remains verified v0.2.13. Next: focused builder/preservation regression, localized guidance implementation, maintained suite and one branch review; then clean v0.2.14 package, checked PR, same-ID Drive replacement and byte readback. Do not claim a candidate is distributed until readback evidence is recorded.

### 2026-11-15 · Report review-priority v0.2.13 — DELIVERED

PR #50 merged as `0f2f0b62cb1584bc39e751ed4d732ed8c66464d3`, preserving checked head `63fd436c02552ba28a3b99029ff4f02c26e6090d` tree. Required full/app/discovery CI passed (43716679186 / 43716679194 / 43716679044) with real offline file opening. Clean source `2bb5f012ea6504427db1ffcc3c9c15cfa0599f89` builds verified v0.2.13 HTML/PDF/ZIP. Report-only 1–5 editorial priorities now place explicit review cues first while preserving condition/named context and stable ties. All coded responses in every active locale preserve exactly the same ID/plain/HTML payload; original questionnaires/answers/navigation/recovery/feedback and 650 ms timing remain intact. Preview, PDF, HTML and text share the order; no summed/displayed clinical score or triage is produced.

Independent-review direction fixes and identifier placement were covered by regressions observed failing before and passing after corrections; all 39 final local checks pass in labelled memory mode. Real preview/PDF and old/current progress round trips, packaged phone widths and guide/clinician PDF inspected. Corrected app CI's missing pinned PDF-reader dependency; fresh exact-head checks passed. Drive downloads match byte-for-byte: HTML `bb125b991597d6af763501ed1bbc72452bb2f3c7c907c41fd385635590cf2fac`, unchanged PDF `08b7a8b4042b7530453c1b65d3533a9e1023022c73085518d44cdb551ee61f75`. Clean names, stable IDs/folder/sharing and exactly current pair. Archived v0.2.12 and snapshot `review/v0.2.13` preserve rollback. Evidence: `docs/review/checks/2026-11-15-report-priority-drive-sync.json`. Professional clinical calibration of priorities, human language/clinical and physical-device review remain pending. Localized Pages and unrelated TD are unchanged; checkpoint/manifest updated after readback.


### 2026-11-15 · App CI PDF dependency corrected

The new runtime priority check reads generated PDFs with the existing pinned pypdf dependency. App-component CI previously installed only Playwright and failed with ModuleNotFoundError, while the full local 39-check suite passed with review dependencies installed. Aligned app CI with `tools/review-requirements.txt` plus Playwright, as used by the full workflow. This changes test setup only; application/guide/package bytes and source provenance remain unchanged. Require fresh exact-head CI before merge.


### 2026-11-15 · Final report-priority candidate prepared

Clean source `2bb5f012ea6504427db1ffcc3c9c15cfa0599f89` includes the reviewed priority fixes and background placement for optional identifiers. Rebuilt/verified v0.2.13 package: HTML `bb125b991597d6af763501ed1bbc72452bb2f3c7c907c41fd385635590cf2fac`; guide unchanged `08b7a8b4042b7530453c1b65d3533a9e1023022c73085518d44cdb551ee61f75`. This supersedes the earlier unreleased candidate package; v0.2.12 archive and current Drive pair remain unchanged. Focused regressions and packaged locale layout checks pass; final full-suite verification and updated-head CI are in progress before merge/distribution.


### 2026-11-15 · Report-priority identifier placement

Packaged visual inspection identified that the two free-text source fields are optional name/surname, not symptom narratives. Kept both at background priority 1 instead of the generic text default; added a regression observed failing before this correction. No answer wording/content, source questions, recovery or clinical cue mapping changed. Shared release remains the unreleased v0.2.13 candidate; rebuild from the new clean source before distribution.


### 2026-11-15 · Report-priority v0.2.13 package prepared

Clean source `188574dd048cab90883f91000c3342e896776893` builds verified HTML/PDF/ZIP with `source_dirty: false`. HTML SHA256 `c496144ec577aee9d45bd3833105cec99e98a09b6f8bbaca32a9b01b63f358aa`; guide PDF remains `08b7a8b4042b7530453c1b65d3533a9e1023022c73085518d44cdb551ee61f75`. Original v0.2.12 archived exactly; current repository package/README point to v0.2.13. All 39 local checks pass after reviewed direction fixes; packaged locale layouts/PDF and unchanged guide inspected. Required real-file CI, checked merge, version snapshot and same-ID Drive readback remain pending. Drive still holds verified v0.2.12. No Pages update is needed; priority values remain internal editorial draft, not clinically validated scores.


### 2026-11-15 · Report review priority — source verified

Implemented report-only internal 1–5 editorial ordering with complete explicit ID/code metadata, context-family preservation and stable original-order ties. All clinician renderers share the same entry order; existing callers without policy retain legacy order. Every coded choice in every active locale retains exactly the same ID/plain/HTML payload; no question/answer/policy object mutation. Original question/choice/condition/navigation data, progress schema, feedback, existing help triggers and 650 ms timing remain unchanged. Uncertainty/refusal remain explicit neutral entries; values are never summed/displayed as a clinical score.

Independent review identified protective/safe-care inversions, graded dependence and extreme-vs-severe impact direction errors, plus supporting-context negatives treated as absence. All were corrected in one covered fix pass: new ID/code regressions were observed failing then passing. Complete metadata validation, stable/context edge cases, runtime preview/PDF ordering, old/current progress round trips, offline phone widths and all 39 maintained checks pass (`dist/checks-report-priority-reviewed/results.json`, explicitly labelled memory mode). No unaddressed implementation findings remain from that review. The table remains editorial draft with professional clinical calibration pending. Clean packaging, real-file CI, checked merge and Drive readback are next.


### 2026-11-15 · Report review priority — IN PROGRESS

Start from main `39eab2399a118e761e219c6add3537fddbc4d8fb`. Implement approved report-only 1–5 editorial priority ordering with explicit answer-code rules, linked context and stable ties. Keep every previously included response and original text, questionnaire navigation, frozen data, recovery and feedback unchanged. Plan: `docs/superpowers/plans/2026-11-15-report-review-priority.md`. Planned shared release v0.2.13; Drive remains verified v0.2.12 until delivery. No validated clinical severity/risk score or triage claim is introduced.

Focused regressions pass: complete 712-ID/code metadata validation, all coded choices preserved verbatim across every active locale, stable descending/contextual ordering, protective inversions, current/history distinctions, neutral uncertainty/refusal, and no mutation. Runtime preview/PDF order, old/current progress round trips, offline phone widths passed. Context-parent absence and neutral-status/weight guards failed before fixes and pass afterward. Complete bundle comparison confirms frozen questionnaire/navigation/choice/condition/presentation data unchanged except the separate reportPriority field, version and UI notes. Full maintained checks are running; independent review, packaging, checked integration and Drive delivery remain pending.


### 2026-11-15 · Localized discovery pages — PUBLISHED

PR #48 merged as `dc6b46d8ea5a0a68e181ff5aacf7777513300372`, preserving checked head `a3e3ad1f023e9e1e146e8ffbc7bdca9db272cc3d` tree. Required full/app/discovery CI passed (43706704797 / 43706704763 / 43706704773); manual Pages deployment 43706924365 succeeded for the exact merge. English root, Latvian `/lv/`, Russian `/ru/` and sitemap returned HTTPS 200 and match the tested builder byte-for-byte. Every page has native visible copy/title/description, a single self-canonical, reciprocal absolute language alternatives, visible language navigation, social preview metadata and one stable Drive-folder download action. No script/tracking or bot/training-policy change; artifact contains only localized HTML and sitemap.

Artifact regression failed before implementation and passes afterward. No-JS 320/390/1280 layouts, keyboard skip links and language navigation passed. Independent review found no issues. Root robots returned 404 (default access); simulated Googlebot/bingbot/OAI-SearchBot requests to every locale returned the same page bytes. Firecrawl retrieved the live Latvian/Russian native content and metadata. These checks establish public content availability, not actual crawler visits, indexing or AI recommendations; Search Console/Bing owner verification and index requests remain pending. Evidence: `docs/review/checks/2026-11-15-localized-discovery-live.json`. App/guide/Drive stay verified v0.2.12; no repeat release/upload. Current checkpoint/TD/indexing notes reflect delivery and remaining indexing work.


### 2026-11-15 · Localized landing-page discovery — source verified

After verified GitHub/Drive v0.2.12 delivery, add English/Latvian/Russian static discovery URLs with localized metadata and useful visible content, reciprocal language alternatives, self-canonicals, language navigation and a complete sitemap. Plan: `docs/superpowers/plans/2026-11-15-localized-discovery.md`. Keep the root URL and one Drive-folder download per page; preserve offline app bytes, non-diagnostic scope and existing bot/training policy. Real indexing/AI suggestions are not claimed.

The publication regression failed before localized output existed and now passes. Artifact contains only English root, Latvian/Russian index pages and sitemap. Verified locale-specific titles/descriptions, single self-canonical, reciprocal absolute en/lv/ru/x-default links, visible language navigation, social metadata, no scripts/noindex and one stable Drive folder action per page. JavaScript-disabled 320/390/1280 layouts, keyboard skip links and actual language navigation round trip passed; localized copy visually inspected. Google/OpenAI official guidance reviewed and linked from launch notes. Current app package equivalence still passes; no app/Drive bytes changed. Independent review found no issues. Required CI, manual deployment and live readback remain pending.


### 2026-11-15 · Report actions, sharing and contributions v0.2.12 — DELIVERED

PR #46 merged as `282a8dcd62beb427ea70bdc51164c67e097af25a`, preserving checked head `80466c571c4a8dd82cb91879d85e5e7978c4186d` tree; required full/app/discovery CI passed (43688233639 / 43688233520 / 43688233475) with real offline file opening. Source `2e152a732b7077e9d35d5154b8c2828fdc13b4d6` produces verified v0.2.12. Report preview adds confirmed restart and static public-invitation sharing/copying, never session/health/feedback payloads. Provided negative, uncertain and refused choices remain. Only missing/skipped/blank entries are omitted; clinician header is simplified, omission meaning stated, empty printing action removed. Contributions remains visible even without names; consent required. Current public wording uses multilanguage. Original questions, recovery and 650 ms delay remain intact.

All 36 local checks passed in labelled memory mode; independent review found no issues. Synthetic native/clipboard success/unavailable/rejected/cancelled APIs, manual selection, reset/cancellation, localized mobile/empty reports and print isolation verified. Guide instructions unchanged; title metadata now says Multilanguage. Drive downloads match exactly: HTML `bab9d2dcacb8949fa03242817b4144d60e2b650ecebb9c25b67941a413032332`, PDF `08b7a8b4042b7530453c1b65d3533a9e1023022c73085518d44cdb551ee61f75`. Stable IDs/folder, sharing matches verified release baseline; exactly current pair. Previous v0.2.11 archived; snapshot `review/v0.2.12`. Evidence: `docs/review/checks/2026-11-15-report-sharing-drive-sync.json`. Physical OS sharing, human language/clinical/device checks remain pending. Separate localized landing-page work is next; no further app republish is needed for it.


### 2026-11-15 · Report actions v0.2.12 package prepared

Clean source `2e152a732b7077e9d35d5154b8c2828fdc13b4d6` produced verified HTML/PDF/ZIP with `source_dirty: false`. HTML SHA256 `bab9d2dcacb8949fa03242817b4144d60e2b650ecebb9c25b67941a413032332`; PDF `08b7a8b4042b7530453c1b65d3533a9e1023022c73085518d44cdb551ee61f75`. Guide instructions remain unchanged; PDF title metadata now uses Multilanguage. Previous v0.2.11 archived exactly; repository package/README point to v0.2.12. All 36 local checks passed in labelled memory mode; independent review found no issues. Localized screen/clinician PDF and companion guide render inspection completed. Required real-file CI, checked integration, Pages wording publication and exact same-ID Drive readback remain pending; current Drive is still v0.2.11.


### 2026-11-15 · Report actions, public sharing and contributions — source verified

Starting from main `f6d19effe375a5241dae8eb9cefe3c4dbb5cbcc8`. Approved implementation plan: `docs/superpowers/plans/2026-11-15-report-sharing-contributions.md`. Add report reset/public-link sharing, restore empty Contributions, keep every provided answer including uncertainty/refusal, simplify clinician-only header and handle empty reports, use multilanguage public wording. Preserve original questions/recovery and deferred TD. Planned shared version v0.2.12; current Drive remains v0.2.11 until verified delivery.

All 36 maintained checks passed in labelled memory mode (`dist/checks-report-sharing/results.json`). Focused report-action/header, missing Contributions and blank restored-text regressions failed before their fixes and pass afterward. Synthetic native-share/clipboard success, unavailable APIs, cancellation/rejection and manual selection are verified across active locales, without actual external sharing or HTTP requests. Confirmed reset clears session answers/feedback/selections while retaining language; cancellation preserves the session. Report keeps No/uncertain/refused answers, excludes skipped/missing/blank entries, and prints only provided-answer count plus omission explanation. Mobile report/share/empty layouts and PDF print isolation were checked. Complete question/presentation data matches v0.2.11; recovery unchanged. Independent review and clean-source packaging/CI/publication remain pending.


### 2026-11-15 · Faster single-answer advance v0.2.11 — DELIVERED

PR #44 merged as `9bd0b3b19113d9b39a24a3349c956be0bb3c3ec8`, preserving checked head `66284ec410a875c8dfb9b45ed0236327b98d77a9` tree. Required full/app/discovery CI passed (43683758114 / 43683758095 / 43683758099) with real offline file opening. The automatic single-choice save/advance delay is halved from 1,300 to 650 ms across LV/EN/RU/UK. The selected choice remains highlighted, answers save before advancing, and navigation/Skip cancel pending saving. Multi-select, text, medication, question/answer/condition and recovery contracts remain unchanged.

All 35 local checks passed in labelled memory mode; existing timing regression failed before and passes after. Actual package verified in every locale at virtual 649/650 ms, including saved-answer backup, no errors/network calls. Independent review found no issues. Clean source `a80a4e1278eca9ca53c3798ba66b7b95556fe2da` builds verified v0.2.11 HTML/PDF/ZIP. Guide bytes unchanged and render inspected. Drive readback matches exactly: HTML `e07141d4f8198a479dca66352b51c9a6617a479020e912d09c066f9f99d399ae`, PDF `b479f037a089360370aa08544ba35141dd0e39ab2ae1a39e5d8fe43c306a1ec9`; clean version-ending filenames, same IDs/folder/sharing and exactly two current files. Previous v0.2.10 preserved; snapshot `review/v0.2.11`. Evidence: `docs/review/checks/2026-11-15-faster-single-answer-drive-sync.json`. Changelog/checkpoint/manifest updated after readback; unrelated/deferred TD work stays pending. Download the new HTML to use the faster timing.


### 2026-11-15 · Faster single-answer v0.2.11 package prepared

Clean source `a80a4e1278eca9ca53c3798ba66b7b95556fe2da` produced verified HTML/PDF/ZIP with `source_dirty: false`. HTML SHA256 `e07141d4f8198a479dca66352b51c9a6617a479020e912d09c066f9f99d399ae`; guide PDF remains byte-identical. Original v0.2.10 archived; current repository package/README updated to v0.2.11. All 35 local checks passed in labelled memory mode; independent review found no issues. Guide render inspection completed. Drive remains v0.2.10 pending required real-file CI, checked integration and same-ID replacement/readback. Download routes remain one stable Drive folder link per README/landing page.


### 2026-11-15 · Faster single-answer advance — source verified

Starting from main `a51f5dc5b08b3db386ee7335ab7cf893d63b35f1`: reduce the existing single-choice selection delay from 1,300 to 650 milliseconds. Preserve answer saving, cancellation on navigation, other answer kinds and all question/recovery contracts. Planned product version v0.2.11 with aligned four-language notes, checked integration and same-ID Drive replacement/readback. Current reviewer distribution remains verified v0.2.10 until delivery.

The existing browser regression failed with the original 1,300 ms delay and passes with 650 ms: the selected choice stays visible initially, advances by 750 ms, saves its answer, and a later Skip cancels pending saving. All 35 maintained checks pass in labelled memory mode (`dist/checks-faster-single-answer/results.json`). Direct file opening awaits required CI. Compared complete bundles: only release version and four latest-ten note lists differ; runtime differs only in the timer literal. Frozen questions, answer choices/conditions, other UI text, saved-data schema and guide remain unchanged. Clean-source packaging, independent review, checked integration and verified Drive replacement are next.

### 2026-11-15 · One Google Drive folder download link — PUBLISHED

PR #42 merged as `8063c261f1b33a23f3b78ade95a48178601cb6bf`, preserving checked head `d4192daa760b707889d14a5493b2bc52eea1b761` tree; all required CI checks passed. Manual Pages deployment 43682403681 succeeded for that exact merge. Live page and sitemap downloaded byte-identical to the tested page-only artifact; main README bytes/blob match the merged source. Both pages have exactly one “Download from Google Drive” link to the same stable folder, with no separate PDF button, individual Drive-file link or raw GitHub artifact download link. Opening instructions consistently say the guide is in the same folder. Canonical and sitemap are correct. Evidence: `docs/review/checks/2026-11-15-single-drive-download-links.json`.

Source/layout checks and independent review passed; actual publication/readback is verified. Closed queued-only PR #27 as fulfilled without merging a completed TD entry. Current app/guide/Drive package remains v0.2.10; no questionnaire, guide bytes, Drive IDs/sharing, in-app notes or bot/training policy changed. Website/documentation work is recorded by these commits and deployment, with no repeat product build/upload. Actual search indexing and AI suggestions remain unverified.


### 2026-11-15 · One Google Drive download destination — prepared

README and discovery-page source now each offer one “Download from Google Drive” link to the stable review folder. Removed the separate raw-GitHub PDF link and individual Drive PDF button; aligned instructions say the guide is in the same folder. README technical source browsing points to `src/app/` instead of a packaged HTML file. Recorded the single-folder preference in AGENTS.md. Current app/guide/Drive files stay v0.2.10; no package rebuild or in-app note is needed for this website/documentation update.

Two existing isolated artifact checks passed. Direct link checks confirm exactly one matching folder destination per page and no individual HTML/PDF download link; JavaScript-disabled 320/390/1280 layouts, keyboard skip link and phone screenshots passed inspection. Independent review found no material issue. Checked integration, manual Pages deployment and live README/site readback remain pending. Queued-only PR #27 covers the same README request and will be closed as fulfilled after delivery, without adding a completed TD entry.


### 2026-11-15 · Clean versioned downloads v0.2.10 — DELIVERED

PR #40 merged as `d89cb1848df11223c0e571111bb689155a7156e3`, preserving checked head `9a277bc846e17dec90ca691f4b7b49764b813683` tree. Required full/app/discovery CI passed with real offline file opening (43680973892 / 43680973918 / 43680973893). Current repository and Drive use `Mental_Health_Questionnaire_v0.2.10.html` and `Mental_Health_Questionnaire_Guide_v0.2.10.pdf`, built from clean source `538427b6eb0a3dfa65be50a5b830194605a5d69e`. Both Drive files read back byte-identical: HTML `e82d10c93be6b85b96672f53ba1651dabc53f0b5b35500fce91fea1e83482e93`, unchanged guide PDF `b479f037a089360370aa08544ba35141dd0e39ab2ae1a39e5d8fe43c306a1ec9`. Same IDs, parents, sharing and stable folder label; exactly the current pair in the folder. Snapshot `review/v0.2.10` and original-named v0.2.9 archive preserve rollback.

New public names contain only the descriptive name and shared version before the extension. Builder/verifier and policy enforce the convention; delivered app/guide/package changes receive a new version reflected in release records, while exact Git commits track internal steps. All 35 maintained checks and eight package tests passed; negative HTML/ZIP prefix checks protect the rule. Independent review found no blocking issue; its minor ZIP-coverage suggestion was addressed. Four-language notes align; only embedded version/notes differ from v0.2.9, with all other questionnaire/runtime and guide content preserved. Manifest/checkpoint updated after verified delivery. Evidence: `docs/review/checks/2026-11-15-clean-download-names-drive-sync.json`. Unrelated TD and deferred frequency wording remain unchanged; human language/clinical and physical-device checks remain pending.


### 2026-11-15 · v0.2.10 clean-name package prepared

Clean source `538427b6eb0a3dfa65be50a5b830194605a5d69e` builds verified HTML/PDF/ZIP with the new descriptive version-ending names. HTML SHA256 `e82d10c93be6b85b96672f53ba1651dabc53f0b5b35500fce91fea1e83482e93`; guide PDF remains byte-identical. Promoted current repository pair, README links and development manifest; exact v0.2.9 archived under original names. Drive still holds v0.2.9 until checked integration and exact-byte readback. Folder/landing-page links remain stable and need no rewrite.


### 2026-11-15 · Clean versioned download names — source verified

Assigned v0.2.10 and replaced public package-name templates with `Mental_Health_Questionnaire_v<version>.html`, `Mental_Health_Questionnaire_Guide_v<version>.pdf` and optional `Mental_Health_Questionnaire_Package_v<version>.zip`. Versions end each basename immediately before its extension; internal sequence IDs, question/language counts and build-detail suffixes are removed from new public downloads. One builder helper supplies all names; the verifier rejects mismatched/prefixed names. Historical archives preserve their original names.

Recorded the shared release-version rule in AGENTS/release policy: each delivered app/guide/package change increments its version and updates changelog/manifest/checkpoint; internal work steps use exact Git commit checkpoints. Four-language latest-ten user notes explain the shorter downloads. No question, answer, runtime or guide content changed. Two naming regressions failed before implementation; eight package tests and all 35 maintained checks pass (local browser mode: memory). Independent review found no Critical/Important issue; direct negative ZIP-name coverage was added for its minor test suggestion. Clean-source packaging, required real-file CI and verified same-ID Drive replacement remain pending.


### 2026-11-15 · Drive folder label corrected

Verified that both current Drive filenames already identify v0.2.9 and match the release manifest. The enclosing folder still carried its historical v0.2.0/three-language label; renamed it to “Mental health questionnaire — current review files”. Readback confirms the new label, the same two versioned files, and unchanged folder ID, parents and sharing. This folder label needs no version rewrite after future patches. No app, guide, file bytes or download URLs changed; no package rebuild or new app patch note is needed. Evidence: `docs/review/checks/2026-11-15-drive-naming.json`.

### 2026-11-15 · Report counts and completion labels — DELIVERED

PR #37 merged as `3b96647acf662276830e43a4f868af984bf4000d`, preserving checked head `be485f1bd6399b31c5294084588bf9aec5b8cd77` tree. Required full/app/discovery CI passed with real offline file opening (43645566104 / 43645566062 / 43645566075). v0.2.9 is current in the repository and Drive from clean source `792b192cf0f993ef9e98ed46a5dbca411154442d`. HTML `20628db35f523ef89881582c5a19ad183f42d40cc5ffa4867de2c52c7f20c01c` and unchanged guide PDF `b479f037a089360370aa08544ba35141dd0e39ab2ae1a39e5d8fe43c306a1ec9` downloaded byte-identical; same IDs, parents and permissions; exactly the current pair in the folder. Snapshot `review/v0.2.9` and archived v0.2.8 preserve rollback.

Audit E2/E3 are completed: correct selected/saved applicable coverage, preserved previous answers, and consistent covered/answered/skipped labels in all four locales. All 35 local checks passed in labelled memory mode; focused regressions observed failing before fixes and passing afterward. Partial progress, restored records and conditional visibility verified; summaries and generated clinician PDFs visually inspected. Independent review found no blocking issue; a minor partial-state test gap was addressed. Questions, scales and recovery remain unchanged; frequency wording stays deferred. Evidence: `docs/review/checks/2026-11-15-report-counts-drive-sync.json`. TD/checkpoint/manifest updated after verified delivery. Human language/clinical and physical-device checks remain pending.

Search follow-up is recorded in `docs/discovery-preview/INDEXING_STATUS.md`: public eligibility checks passed, but actual Google/Bing indexing and AI recommendations remain unverified. No index request or website change occurred; owner-account inspection is the next step.


### 2026-11-14 · v0.2.9 report-count package prepared

Clean source `792b192cf0f993ef9e98ed46a5dbca411154442d` builds verified matching HTML/PDF/ZIP. HTML SHA256 `20628db35f523ef89881582c5a19ad183f42d40cc5ffa4867de2c52c7f20c01c`; guide PDF bytes remain unchanged. Archived exact v0.2.8, promoted repository pair and download pointers. Drive is still v0.2.8 until checked integration and exact-byte readback. Stable landing-page links need no version rewrite; search-account ownership/indexing remains unverified.


### 2026-11-14 · Report count consistency — source verified

Corrected audit findings E2/E3: report coverage excludes untouched unselected questions while retaining applicable saved answers/skips from other sections. Existing conditional visibility is unchanged. Summary and clinician report now share covered/answered/skipped labels and a clear coverage explanation; section progress separates answers and skips and labels the full-bank total as a maximum. Four-language labels and latest-ten patient notes align. No question, answer-scale, recovery, feedback or clinical interpretation change; frequency wording stays deferred.

Model/results/selector regressions and the four-language browser regression reproduced the defects before production changes and pass afterward. All 35 maintained checks passed in labelled memory mode; additional partial-answer and optional-parent boundary cases passed. Independent review found no Critical/Important issues; its minor partial-state test gap was covered. Real full-bank summaries show 63 covered (62 selected applicable plus one previous saved answer), 2 answered and 1 skipped in all four locales; phone layouts and printed clinician PDFs visually inspected. Source version v0.2.9; clean package, real-file CI and verified Drive delivery pending.

### 2026-11-14 · Search indexing follow-up checked

Live page/sitemap HTTPS 200, correct canonical and no observed noindex; simulated Google/Bing/OAI search user agents returned 200. Two limited public-provider searches did not return the target. Direct Google retrieval failed; Bing retrieval was unrelated and not reliable indexing evidence. Google/Bing indexed status, actual crawler visits and AI recommendations remain unverified; no index request was submitted. Owner-account steps recorded in `docs/discovery-preview/INDEXING_STATUS.md`; evidence `docs/review/checks/2026-11-14-search-indexing.json`. No website, bot/training policy or questionnaire change for this research.


### 2026-11-14 · Four-language helpline reassurance — DELIVERED

PR #35 merged as `3c4d9833e42f83751f61b9e9f0598dea205094ac`, preserving checked head `81d0a4d1009a19384749d81a0559e445e3339a43` tree. All required CI checks passed, including real offline file opening (full 43643161675 / app 43643161619 / discovery 43643161661). v0.2.8 is current in the repository and Drive, built from clean source `7c961f6cfaf95e62c52aa70f852b759b35ea8a7c`. Both Drive files downloaded byte-identical: HTML `c2dbf5888b3e9523c124737b7e246efbcbe6af2f05301c79b02a58604c4aa638`, unchanged guide PDF `b479f037a089360370aa08544ba35141dd0e39ab2ae1a39e5d8fe43c306a1ec9`. Same IDs, folder and sharing preserved; folder contains exactly the current HTML/PDF pair. Snapshot `review/v0.2.8` and exact archived v0.2.7 preserve rollback.

Shared support now includes the aligned reassurance before the existing opening phrase in LV/EN/RU/UK, retaining urgent guidance first and trusted-local-help search. Confidentiality is something to ask about, without absolute secrecy or referral guarantees. All 34 local checks passed in labelled memory mode; all four support panels and the guide were visually inspected; independent review found no material issues. Questions, answer scales and recovery remain unchanged. Removed only the completed helpline TD item; frequency wording remains deferred. Manifest/checkpoint updated after readback. Evidence: `docs/review/checks/2026-11-14-helpline-reassurance-drive-sync.json`. Old downloaded copies require a fresh HTML download; human language/clinical and physical-device review remain pending.


### 2026-11-14 · v0.2.8 helpline reassurance package prepared

Built and verified HTML/PDF/ZIP from clean source `7c961f6cfaf95e62c52aa70f852b759b35ea8a7c`. HTML SHA256 `c2dbf5888b3e9523c124737b7e246efbcbe6af2f05301c79b02a58604c4aa638`; guide PDF remains byte-identical to the reviewed v0.2.7 guide. Current repository package/pointers updated and exact prior pair archived. Drive still holds v0.2.7 pending checked integration and readback-verified replacement. The landing page already uses stable links and needs no rewrite. No frequency-scale changes.


### 2026-11-14 · Helpline reassurance — source verified

Extended shared support text in LV/EN/RU/UK before the existing short opening phrase: no prepared speech, listening/help without judgment, possible specialist/local-support suggestions, and an invitation to ask about confidentiality before sharing personal details. No unconditional secrecy/anonymity/referral guarantee. Emergency guidance remains first; trusted-local-number search and the original opening phrase are preserved. Only support text, latest-ten patient notes and build version change; questions, answer scales, saved data, runtime and recovery remain intact. Frequency wording stays deferred.

All 34 maintained checks passed in labelled memory mode; existing four-language footer/manual/triggered support checks, recovery and reports passed. Full support panels visually inspected in all four locales; 320/390px overflow checks passed with no errors/network. Independent review found no Critical/Important or actionable minor concerns. Exact v0.2.7 pair archived. New source version is v0.2.8; clean packaging, real-file CI and verified Drive delivery remain pending.


### 2026-11-14 · Frequency wording review deferred in TD

Recorded a deferred review of natural frequency labels, numerical guides, regular versus clustered patterns, clinical recall windows, four-language consistency and saved-answer compatibility. Neither new answer ranges nor implementation are approved; coordinate with the existing wording audit when resumed. This is a backlog/checkpoint update only. Current v0.2.7 questionnaire, package, Drive distribution and website are unchanged.

### 2026-11-14 · Footer email cleanup — DELIVERED

PR #32 merged as `454aae3987104633fbf3e0227087ee775911eff4`, preserving checked head `1a01922e30a02f008d7cc1807df2c10180c82322` tree. All three required CI checks passed, including real offline file opening (full 43637161224 / app 43637161170 / discovery 43637161166). v0.2.7 is current in the repository and Drive, built from clean source `e6771d25db407ec24e70df9dd8f79cb09d228122`. Both Drive files downloaded byte-identical: HTML `5e2082ab524cf2f5c947cfd7358e81669e671d2046f7b6859218948f1281a89e`, unchanged guide PDF `b479f037a089360370aa08544ba35141dd0e39ab2ae1a39e5d8fe43c306a1ec9`. Same IDs, parents and sharing retained; folder contains only the current HTML/PDF pair. Snapshot `review/v0.2.7` and exact prior v0.2.6 archive preserve rollback.

The displayed footer email and resulting empty panel are removed in LV/EN/RU/UK. The creator GitHub link and dedicated Send feedback action/recipient remain. All 34 local memory-mode checks, four-language packaged footer checks, package verification and independent review passed. Questions, saved answers and recovery remain intact. Evidence: `docs/review/checks/2026-11-14-footer-email-drive-sync.json`. Updated manifest and checkpoint after readback; unrelated TD tasks remain queued. Existing downloaded copies require a fresh HTML download. Human language/clinical and physical-device review remain pending.


### 2026-11-14 · v0.2.7 footer cleanup package prepared

Built the clean v0.2.7 source and verified matching HTML/PDF/ZIP. Archived the exact v0.2.6 pair and updated repository download pointers. Guide PDF bytes remain unchanged. The public discovery page already uses stable labels/links and needs no release-specific rewrite. Current Drive still holds v0.2.6 until checked integration and verified in-place replacement. No question, saved-answer or feedback-recipient change.

### 2026-11-14 · Footer contact cleanup — source verification

Removed the duplicated contact email and the otherwise empty feedback/acknowledgements footer panel in the shared runtime, across all four locales. The creator credit and its GitHub link remain. Dedicated feedback composition retains its verified recipient and separate report; questionnaire IDs, answers and recovery are unchanged. Added four-language user notes and assigned source version v0.2.7. Focused regression was observed failing before the change and passes afterward. All 34 maintained scripts pass in labelled memory mode; independent review found no Important issues. Dedicated feedback, recovery and four-language footer checks pass. Real-file PR CI and verified distribution remain pending.

### 2026-11-14 · Helpline reassurance task queued

Added a pending TD task to place brief reassuring guidance before the existing “I’m having a hard time” opening phrase, aligned across LV/EN/RU/UK. The task preserves local-help/emergency instructions and avoids universal confidentiality/referral guarantees. Proposed wording is a draft for later implementation; no app, package, Drive or website bytes changed.

### 2026-11-14 · Worldwide help and panic-peak explanation — DELIVERED

PR #28 merged as `e46f025ae7a8e73dbae146d443386ae7358e80c9`, tree equal to checked head `bccc22536b85c0cb7dead6bb9121fbfcf56e0870`. Full/app/discovery CI passed with real offline file opening (43633128671 / 43633128667 / 43633128651). Current repository package and Drive distribution are v0.2.6 in LV/EN/RU/UK. Both Drive files downloaded byte-identical: HTML `896f60cf7d4c013bfdd76fdd215af47563595d6a5e6f73a980cfca48e122d453`, unchanged guide PDF `b479f037a089360370aa08544ba35141dd0e39ab2ae1a39e5d8fe43c306a1ec9`. IDs, parents and permissions preserved. Downloaded HTML contains the local-help instructions, M04_01 help and dated patch notes in every locale. Prior pairs archived; legacy/current progress compatibility passed. Old offline copies must be downloaded again to receive updates.

Evidence: `docs/review/checks/2026-11-14-support-peak-drive-sync.json`. Completed feedback/local-help TD entries removed and remaining wording/effectiveness proposals explicitly distinguished from delivered changes. Broader clinical wording, report/accessibility repairs and dependency-security updates were not silently added. Human language/clinical and physical-device review remain pending.

### 2026-11-14 · v0.2.6 package — awaiting checked integration and Drive sync

Clean source `f77d91c` builds the v0.2.6 four-language package. HTML/PDF/ZIP current-source equivalence passes; HTML SHA256 `896f60cf7d4c013bfdd76fdd215af47563595d6a5e6f73a980cfca48e122d453`, unchanged guide PDF `b479f037a089360370aa08544ba35141dd0e39ab2ae1a39e5d8fe43c306a1ec9`. Exact prior repository v0.2.4 and distributed v0.2.5 packages are archived. Refreshed repository download pointers and README summary; the version-independent discovery page needs no copy change. Current Drive files are still v0.2.5 until checked integration and verified replacement. This release supersedes the older pending package PR #23; it must not be merged later over v0.2.6.

### 2026-11-14 · Worldwide support and panic-peak explanation — source verification

Replaced country-specific helpline/emergency numbers and local-service availability/anonymity assurances with four-language instructions for finding a trusted mental-health helpline in the user’s country or city. Footer and all support cards put immediate local emergency guidance before web-search instructions; no lookup, geolocation or network request is added. Preserved the short supportive introduction.

Added a separate four-language help explanation for M04_01: peak means the strongest point in that episode, reached within minutes, rather than the worst imaginable anxiety. Original title, time and choices are preserved. A narrowly scoped build presentation file updates only the emergency-service reference in M15_19/M18_13/M30_17 time text after locale packs load. Frozen originals, question titles/choices, IDs, conditions, time windows and recovery format are unchanged. Source-index integrity and focused contract tests pass. The first complete 32-script run passed in labelled memory mode; independent review found the manual Support path omitted the urgent preface, reproduced by a failing browser regression and corrected. Independent review of the added M04_01 help found no Critical/Important issues. Exactly sixteen localized presentation fields differ: three emergency notices × four locales and one peak explanation × four locales. Final local verification passes all 34 maintained scripts in labelled memory mode, including manual/emergency help, four-language visible peak help, recovery, reports, layout sweep and packaging. Real-file PR CI remains pending. The previous distribution is preserved until clean-source packaging and byte-verified Drive replacement.

### 2026-11-14 · Stable discovery-page download wording

Removed hard-coded package filenames, release numbers and a manual checked-on date from the public landing page. Download buttons now refer to the latest questionnaire (.html) and PDF guide; opening steps describe the file type. Stable Drive links are preserved. Version details link to the tags index, leaving exact versions/checksums in release records. Routine patches no longer require rewriting these public instructions. No app, question, answer format or Drive file changes.

### 2026-11-14 · Discovery page published

PR #24 merged as `a37f254d17d63316e8f211005350645b8f1fe02c`, with the checked PR tree preserved. Owner enabled GitHub Pages after integration settings access was denied. Publishing workflow 43603795913 succeeded. Live URL: https://janisp123.github.io/mental-health-questionnaire/ . Page/sitemap HTTPS 200, correct canonical, no noindex and simulated crawler-user-agent responses 200; actual indexing/AI recommendations remain unverified. README now links the live page. A narrow-screen long-filename overflow found in live verification is corrected by wrapping; requires checked integration/redeployment and live readback. No questionnaire or Drive bytes changed.

### 2026-11-14 · AI-search discovery — prepared for deployment review

Prepared an isolated static description page, updating the earlier unpublished preview for distributed v0.2.5. Added factual depression-related search copy and FAQ while retaining the appointment-preparation/non-diagnostic purpose and absent clinical validation. Existing Drive download links avoid dependence on the separately unmerged repository-package PR. Updated README with matching depression-preparation copy. No questionnaire, guide, question bank or Drive bytes changed.

Added a manual-only Pages workflow, a page-only artifact builder using the actual configured canonical URL, and sitemap generation. No robots/training policy, Pages settings, deployment or indexing submission changed. A merged workflow does not auto-publish. Baseline: repository has_pages false, Pages GET 404, exact-name search returned no results (not proof of universal absence). Deployment and indexing require explicit owner approval and post-launch checks. Focused artifact tests pass; JavaScript-disabled 320/390/1280 browser layouts, fragment links and keyboard skip-link checks pass. Desktop screenshot inspected. Independent review found no Critical/Important issues; its invalid-URL test concern was corrected. Public Drive folder, stable PDF link and v0.2.5 snapshot resolve.

**Active branch:** `develop`; `main` and the frozen v16 Git reference remain unchanged. The old Drive v16 copies were removed from the link-shared review folder; the current technical-review candidate is indexed in the manifest.
**Current build:** one self-contained offline HTML with 48 unchanged source modules / 712 questions grouped into 15 user-facing sections. GitHub app and full-bank workflows passed; the current technical-review HTML and trilingual PDF are in the linked Drive folder. This is not a public release or clinical validation.
**Outstanding external checks:** actual Android Chrome use; human review of LV interface wording and EN/RU translations; professional/clinical review. Do not mark those complete without evidence.
**History:** the prior pilot and full-build chronology is preserved in [CHANGELOG_HISTORY_2026-11-06.md](history/CHANGELOG_HISTORY_2026-11-06.md). Read it only when a task needs that history.

## 2026-11-07 · TRANSLATION-AUDIT-RECOVERY · IN_PROGRESS

Resumed from `85f4332`. Verified GitHub's last successful checkpoint is S10 (`d0ac047`); S13's three subsequent runs failed. Reproduced the index failure: `tests/fixtures/181_MODULE_INDEX_v16.json` is 11906 bytes, but the manifest recorded 11816. Its recorded Git blob hash was already correct. Repaired only the byte count.

Established local Python/Playwright/Chromium checks on Windows. Restored exact Git text bytes after checkout CRLF conversion; frozen reference content is unchanged. Fixed the CLI build test to invoke the current Python interpreter instead of assuming `python3`. Source-audit failures now identify the affected question and language, and the audit checks every LV record against the frozen 712-question baseline.

Baseline after the manifest repair: 23/24 local checks passed, including full offline browser journey, recovery, report, print PDF, responsive layout and all three locales. The remaining source-audit failure identifies malformed RU keys (`choices.E`, `choices.F`, `choices.B`) on M32_36, M32_40 and M32_42. S13 review and repair are in progress; do not mark it complete from the browser pass alone.

Drive folder read on this session: HTML modified 14:18, PDF 13:57. Read access works; write access awaits a connected Drive session. No files uploaded in this recovery session yet. Exact next action: complete S13 corrections, refresh indexes, rerun all checks, commit the verified checkpoint, then S12. Detailed task checklist: `docs/superpowers/plans/2026-11-07-translation-completion.md`.

## 2026-11-07 · REPORT-AND-ANSWER-VISIBILITY · IN_PROGRESS

**Starting commit:** `b78a9c278bc4cb75ca5a39150f95f3d2e1139e85` on GitHub `develop`.

1. [DONE] Make single-choice selection unmistakable before delayed advance; preserve immediate Skip and duplicate-tap protection.
2. [DONE] Put selected / completed / skipped counts at the top of the clinician report, omit skipped answers, place technical feedback after answers, and retain explicit safety-answer bolding.
3. [DONE] Place name and surname at the report’s upper left if provided; show writable name/date lines when absent.
4. [DONE] Keep the report screen to Print / save PDF, Back to answers, and Select sections; remove the contact email from results and the reviewer PDF while retaining it in the legal notice and project-feedback copy.
5. [DONE] Explain the accuracy-review workflow in the Latvian, English, and Russian in-app guides and the Latvian reviewer PDF.
6. [DONE] Run focused report/screen/selection checks and the full offline Chromium journey; refresh both Drive files in place and verify their readback hashes.
7. [TODO] User check on Android Chrome: confirm the single-choice cue and Print / save PDF flow are clear on their device.

**Workflow:** work in small verified batches on `develop`; refresh the Google Drive HTML/PDF after each user-testable batch. Preserve the 48 source modules, 712 question IDs, recovery schema, and frozen references.

**Batch 1 — selection cue:** the selected radio renders checked with a stronger green card and a separate checkmark, then advances after about 1.3 seconds. Skip cancels the pending timer; duplicate taps are coalesced.
**Checks:** app-component workflow `42361043110` PASS and full offline questionnaire workflow `42361043037` PASS on `cfb8f6868fc04a801339063faea79614861bd166`.
**Drive refresh:** replaced HTML and one-page A4 Latvian reviewer PDF in place, preserving their IDs. Readback hashes matched: HTML `5e4ee429be88e60d7a2e11b91d1384e1e096882ae103a1478bcecb5192749fa3`; PDF `38a2e723364211863f9a0aaa4c9907d7b1815e1709ec1d226c44d8a16263b0bf`. PDF rendered and visually inspected.
**Reviewer guide:** records the build commit, describes the visible selection cue, and contains no contact email.

**Batch 2 — concise report:** the report screen now exposes only Print / save PDF, Back to answers, and Select sections. Print output puts name/date lines and selected/completed/skipped counts at the top; skipped responses are omitted. Technical feedback appears after medical answers. Explicit configured bolding remains applied to designated safety answers. The visible results page has no project contact email; project-feedback copy retains the project contact.
**Accuracy-review instructions:** in-app guides in LV/EN/RU and the trilingual reviewer PDF tell reviewers to skip acceptable questions, flag unclear or incorrect items, choose a reason, then print/save and return the PDF. The reviewer PDF states that skipped responses are omitted and that technical feedback is separated after answers.
**Checks:** report/component checks and syntax/locale checks passed. Full offline Chromium workflow `42365207780` PASS after correcting a stale test assertion: the test opened the app in English but compared Latvian labels. Full workflow `42365507785` PASS on source/test commit `3e7e1f402d7d396477fe70f99fa8698075eeffe7`; it verified the report and all three accuracy-guide translations. App-component workflow `42365400460` PASS.
**Drive refresh:** replaced the existing HTML and PDF in place, preserving IDs. Readback SHA-256 values match: HTML `57101a80db86081f6e44d158cdf6b80519ec15796bb85c86ca4916c37086652e`; PDF `60bb9aeec4a12735999d96daf90db246559da4ee7c74b96b40fce7d9624c8333`. The Latvian reviewer PDF was rendered and visually inspected as a clean one-page A4 document.
**Trilingual README:** consolidated the reviewer instructions into one file, `docs/review/README_LV_EN_RU_v0.2.0.md`, with Latvian, English, and Russian sections. Replaced the Latvian-only PDF in the existing Drive entry with one A4 page per language; its ID/link stayed the same. The trilingual PDF readback hash matches: `9c3cd316081dfa830e71be4de4d33172e1ecf3aad6f8c1a5cfbd7d8f4cc5a5d6`. Both PDF guides were visually inspected.
**Translation audit — Section S11:** reviewed all 62 questions and answer options in Latvian, English, and Russian. The structure was complete, but the review found meaning, grammar, time-frame, and gender-agreement problems. Corrected the identified English/Russian strings in source modules 16, 17, 23, 33, and 43; Latvian source text, question IDs, and answer codes were preserved. Updated the module and fixture integrity indexes. This is a section-by-section audit; English and Russian remain marked as drafts until the full bank is reviewed.
**Checks:** full offline Chromium workflow `42368219970` PASS on `d6c60525c3ec2c6a39e0c4f80a3c7ce9c161ca20`. It verifies the rebuilt 712-question application and targeted translation corrections. The generated HTML was independently checked for all 62 S11 questions and 11 corrected-string checks.
**Drive refresh:** replaced the existing HTML and trilingual reviewer PDF in place, preserving their IDs. Readback SHA-256 values match: HTML `d5d319dcbe51340d66ce6e24b89a5abfa7bee9437a07bba74bbe8999ae70b897`; PDF `1db6de44a7110117ba5e25d477ef35d41648cc8cb0815e93c35f7299bc6fa294`.
**Translation audit progression:** compare Latvian source meaning, timeframe, and answer-option intent against English and Russian; check grammar and natural phrasing; change only translation strings; preserve Latvian text, IDs, codes, and conditions. After each section, update source/fixture integrity indexes, run full CI and inspect the built section, then refresh Drive HTML and reviewer PDF. Record findings and stop point here before moving on.
**Audit build checkpoint:** `d6c60525c3ec2c6a39e0c4f80a3c7ce9c161ca20`; Section S11 corrections are verified and distributed.

| Order | Section | Questions | Status |
|---:|---|---:|---|
| 1 | S11 — Everyday life, goals, digital habits and spending | 62 | DONE |
| 2 | S01 — Health history, medicines and memory | 61 | DONE |
| 3 | S09 — Sleep, fatigue and pain | 50 | DONE |
| 4 | S06 — Attention, learning and development | 43 | DONE |
| 5 | S10 — Alcohol, nicotine and other substances | 37 | DONE |
| 6 | S13 — Family, social context and caregiving | 70 | DONE locally |
| 7 | S12 — Relationships and emotional patterns | 42 | DONE |
| 8 | S14 — Eating, appearance and health concerns | 49 | DONE |
| 9 | S15 — Sexuality and reproductive health | 47 | DONE |
| 10 | S07 — Intrusive thoughts and repetitive habits | 45 | DONE |
| 11 | S08 — Trauma, loss and life changes | 48 | DONE |
| 12 | S02 — Mood and energy | 38 | DONE |
| 13 | S03 — Anxiety, panic-like episodes and stress | 40 | TODO |
| 14 | S04 — Wellbeing, safety and unusual experiences | 44 | TODO |
| 15 | S05 — Anger and impulses | 36 | TODO |

**Translation audit — Section S01:** reviewed all 61 questions and answer options across source modules 01, 14, and 30. Corrected identified EN/RU meaning, grammar, inclusivity, and timeframe issues, including the exact one-month boundary, diagnosis-status wording, medication-dose reasons, memory terminology, and the urgent hand-movement note. Latvian wording, question IDs, answer codes, and conditions were preserved. All EN/RU option-code sets match Latvian.
**Checks:** full offline Chromium workflow `42369805843` PASS on source commit `421c526e0eaee40dddd2e16cee4669faeeb0ee7a`. The run rebuilt and exercised all 712 questions; S01-specific assertions cover 61 questions, corrected wording, and Russian gender-neutral uncertainty. The generated HTML was checked for the S01 corrections.
**Distribution:** refreshed the existing Drive technical-review HTML and trilingual PDF in place. Read-back SHA-256 matched the uploaded files: HTML `8ededc611dc63fdc495d72b2a5bbf936550824b13028c8aa1dcf49e0738d26f2`; PDF `8613fd1ce73767ada568d464541862a0f5398f048840f6e6e281bda98b7851d0`. The README now makes feedback voluntary and unpaid, directs feedback to the project email, and removes the statement that Latvian is primary while EN/RU are untranslated. The answer PDF is described as material for the user’s appointment; it does not need to be sent to the project.
**Audit build checkpoint:** `421c526e0eaee40dddd2e16cee4669faeeb0ee7a`; S11 and S01 are verified and distributed.
**Translation audit — Section S09:** reviewed all 50 questions and answer options in source modules 11, 12, and 13. Corrected EN/RU wording for the workday/weekend sleep comparison, the exact one-month onset boundary, the lifetime timeframe, and variable pain responses. Standardized gendered Russian uncertainty options to gender-neutral wording. Latvian text, question IDs, answer codes, and conditions were preserved; EN/RU option-code sets match Latvian.
**Checks:** full offline Chromium workflow `42370999829` PASS on source commit `337746c23b27ff9d07396243a9bed7fb581354af`. It rebuilt and exercised the full 712-question application; the S09 browser assertions cover all 50 questions and key corrected strings. The generated HTML was checked for the corrections.
**Distribution:** refreshed the existing Drive technical-review HTML in place and verified read-back SHA-256 `1d7e964db1996edb536afc405a61181d3efce7e11eb36714648560ae5273fa14`. The trilingual PDF remains the refreshed S01 copy, SHA-256 `8613fd1ce73767ada568d464541862a0f5398f048840f6e6e281bda98b7851d0`.
**Audit build checkpoint:** `337746c23b27ff9d07396243a9bed7fb581354af`; S11, S01, and S09 are verified and distributed.
**Translation audit — Section S06:** reviewed all 43 questions and answer options in source modules 07, 08, 25, and 46. Corrected EN/RU meaning and grammar for social exhaustion, childhood dialogue, mathematical calculation difficulties, developmental and language concerns, and previous assessments. Standardized Russian uncertainty options to gender-neutral wording and made M46_04 responses grammatically consistent. Latvian text, question IDs, answer codes, and conditions were preserved; EN/RU option-code sets match Latvian.
**Checks:** full offline Chromium workflow `42371371509` PASS on source commit `60921b9cd256a3fb76a57beb58d26f7b54dea6e1`. It rebuilt and exercised all 712 questions; S06-specific assertions cover all 43 questions and key corrected strings. The generated HTML was checked for the corrections.
**Distribution:** refreshed the existing Drive technical-review HTML in place and verified read-back SHA-256 `e6469902184583c123f5c2d6a5654c1d3729adeae123320e519f57ac50574dba`. The trilingual PDF remains unchanged from the refreshed S01 copy, SHA-256 `8613fd1ce73767ada568d464541862a0f5398f048840f6e6e281bda98b7851d0`.
**Audit build checkpoint:** `60921b9cd256a3fb76a57beb58d26f7b54dea6e1`; S11, S01, S09, and S06 are verified and distributed.
**Translation audit — Section S10:** reviewed all 37 questions and answer options in source module 15. Corrected EN/RU meaning and grammar for “none” options, lifetime wording, alcohol-use frequency, use outside medical instructions, and the distinction between general substances and narcotics. Fixed the repeated “occasion” wording and the “for other substances” answer fragments. Standardized Russian uncertainty options. Latvian text, question IDs, answer codes, and conditions were preserved; EN/RU option-code sets match Latvian.
**Checks:** full offline Chromium workflow `42371760581` PASS on source commit `3e024abc12c040a1024690f66c817c9d7e2b76fc`. It rebuilt and exercised all 712 questions; S10-specific assertions cover all 37 questions and key corrected strings. The generated HTML was checked for the corrections.
**Distribution:** refreshed the existing Drive technical-review HTML in place and verified read-back SHA-256 `31d49bc94a520e15e9d2d638e5b4e66f9a4189a00504c6cb42340ed08221f927`. The trilingual PDF remains unchanged from the refreshed S01 copy, SHA-256 `8613fd1ce73767ada568d464541862a0f5398f048840f6e6e281bda98b7851d0`.
**Audit build checkpoint:** `3e024abc12c040a1024690f66c817c9d7e2b76fc`; S11, S01, S09, S06, and S10 are verified and distributed.
**Exact next action:** begin S13 — Family, social context and caregiving (70 questions). Continue in section order only after the source/index checks, full CI, and built-section inspection pass. External human and clinical reviews remain outstanding.

## 2026-11-07 · QUESTION-ANSWER-CLARITY · IN_PROGRESS

**Starting commit:** `50b3f7ca6162c65b870a26702c638a1f31fd7dd0` on `develop`.

1. [DONE] Add localized per-question instructions for multiple-choice questions, using the original `maxChoices` value where defined and otherwise saying multiple answers are allowed.
2. [DONE] Keep a single-choice answer visibly selected for one second before saving and advancing. Preserve Skip and ensure a pending timer cannot overwrite a later action.

**Workflow:** verify and record each task separately, then rebuild and refresh the Drive HTML/PDF after each completed task so the user can test that checkpoint.

**Task 1 checkpoint — multi-answer guidance:** added LV/EN/RU help beside each multi-select question. Questions with `maxChoices` state the exact limit; questions without it say multiple answers are allowed. The synthetic fixture verifies the three-answer cap and rejected fourth choice.
**Files:** `src/app/screens/question.js`, `src/app/i18n/ui.lv.json`, `src/app/i18n/ui.en.json`, `src/app/i18n/ui.ru.json`, `tests/app/runtime_fixture.py`, `tests/app/test_question_screens.js`, `tests/app/test_runtime_answers.py`.
**Checks:** screen renderer, locale catalog, app build manifest, model/flow/recovery/events checks, JS/Python syntax, offline HTML build and `git diff --check` PASS. Focused browser workflow `42357466056` PASS on `cee47ce3e3e5f7de740dbd9f2b3045ef7816f85d`; local browser unavailable. Two initial browser failures were test expectation issues and corrected before the passing run.
**GitHub commits:** feature `e57b866aae511658b94d478f1b2e4e554a94d5eb`; test corrections `379a7b86585193c4f51dfe8b54bde0697d4a17ab`, `21c1d2650fec887d60209839a609801c08ca075d`, `cee47ce3e3e5f7de740dbd9f2b3045ef7816f85d`.
**Drive refresh:** replaced the current HTML and PDF in place, preserving their file IDs. HTML SHA-256 `5f97ae67e6099776ae6aa48e13cf9a9464903814c208d0c3334e43638ed2476c`; PDF SHA-256 `791cb6deb85b5b32ea600044a6aa4ce3cf5a4e11660e250bcfa0b7eba2df5e46`. Downloaded Drive readbacks match both local hashes.
**Manifest/README:** updated source commit to `cee47ce3e3e5f7de740dbd9f2b3045ef7816f85d` and recorded current artifact checksums; reviewer PDF now describes the multiple-answer guidance.
**Metadata Git commit:** `035d5bcae48e66e0094f0f814973938532373953`.
**Next action:** finish task 2, run the focused and full-bank browser checks, then rebuild and refresh Drive.

**Task 2 checkpoint — visible single-choice selection:** implementation started from `035d5bcae48e66e0094f0f814973938532373953` on `develop`. The selected radio is now left native and highlighted for one second before saving and advancing. Skip/navigation cancels a pending timer; duplicate click/change events for the same choice are coalesced.
**Tests added/updated:** focused browser case checks immediate highlight, no early advance, one-second advance, and Skip winning over a pending answer; full-bank helper now waits for the delayed transition and keeps the double-tap case.
**Local checks:** event, answer-flow, app-build-manifest, locale-catalog, screen-renderer, JavaScript/Python syntax, and `git diff --check` PASS. Local Chromium is unavailable, so browser tests remain pending in GitHub Actions.
**CI findings:** app-component workflow `42358174072` PASS. Full-bank runs `42358094071` and `42358174069` exposed test-harness assumptions: multi-select remains on the question, and this offline app CSP blocks Playwright string-evaluation waits. The helper now uses a fixed 1.1-second wait for single-choice only; multi-select remains manual-save.
**Final CI:** focused app workflow `42358261344` PASS and full offline questionnaire workflow `42358261312` PASS on `65797713807f273ef61d31d8bb3684844248e197`. The focused browser case confirmed immediate visual selection, no early advance, one-second advance, and Skip cancelling the pending answer. Full 712-question Chromium journey passed. Earlier failures were test assumptions and were corrected before this pass.
**Verified artifacts:** HTML SHA-256 `40f3b74ae1284388ea3f4f880f722a102005fd82c7fc326e3d3559d893def614`; Latvian PDF SHA-256 `0aed2c2006ea9e16a6d9ee34ba7cb5e38cb1c30ae934bc166bde198d81b81958`. Both files replaced in Drive in place; readback hashes match. The PDF renders as one A4 page and was visually inspected.
**Commits:** runtime `e2e44e24fd32aa02d3893415b41cbb92053ab4e7`; browser-helper corrections `4abccbc0821fa106d3c31cc87955461ebd0e44a2`, `65797713807f273ef61d31d8bb3684844248e197`.
**Remaining limitation:** actual Android-device testing is not done. Desktop Chromium verified the offline build; human review of language and clinical content remains separate.
**Exact next action:** test the refreshed Drive HTML on your devices and report any issues.

## 2026-11-07 · SECTION-END-SAVE-PROMPT · DONE

**Starting commit:** `b2964d660afdb319e4dd695485e2be50797489f9` on `develop`.

**Change:** removed automatic recovery-file downloads while answering. When a user reaches the end of a section, the app now recommends saving and offers “Save and continue” or “Continue without saving” in LV/EN/RU. The existing manual save control remains. A section-boundary recovery file points to the next question so it resumes in the right place.

**Files:** `src/app/core/app.js`, `src/app/i18n/ui.lv.json`, `src/app/i18n/ui.en.json`, `src/app/i18n/ui.ru.json`, `tests/app/runtime_fixture.py`, `tests/app/test_runtime_answers.py`, `tests/app/test_runtime_layout.py`, `tests/full_bank/browser_helpers.py`, `tests/full_bank/test_runtime.py`, `docs/QUESTIONNAIRE_ARCHITECTURE.md`, `docs/CHANGELOG.md`.

**Checks:** locale catalogs, app source/screens/logic, JavaScript syntax, offline HTML build, and `git diff --check` PASS. The first CI runs exposed outdated test assumptions; updated the synthetic section fixture and full-bank recovery check. Focused workflow 42353404253 and full-bank workflow 42353404241 PASS. Local Chromium is unavailable; the browser checks ran in CI with desktop Chrome. Android device testing was not done.

**Latest verified code commit:** `706f335e7ca3de752db306b138fcb89c0a68a5f7` on `develop`. The regenerated 712-question HTML has SHA-256 `65fc98d91471bea56bffe21d7f8e839822a7749da59a675f2949835dccdb7b32`.

**Next action:** user-facing Android check if desired; no Google Drive copy was updated.

## 2026-11-07 · SECTION-SAVE-DRIVE-REFRESH · DONE

**Source:** verified application code commit `706f335e7ca3de752db306b138fcb89c0a68a5f7` on `develop`.
**Change:** updated the Drive HTML and matching Latvian PDF in place for testing. The PDF now describes the end-of-section save choices and identifies the matching source commit. Added a standing rule to refresh the Drive test files after every verified batch intended for user testing.
**Files:** `AGENTS.md`, `docs/review/README_LV_v0.2.0.md`, `project-manifest.json`, `docs/CHANGELOG.md`, Google Drive review candidate.
**Artifacts:** HTML SHA-256 `65fc98d91471bea56bffe21d7f8e839822a7749da59a675f2949835dccdb7b32`; PDF SHA-256 `b62fa740bb39307816f8232f0abaa0500f2a79fa86ba4d1afdaf456ccf9ccd3e`.
**Verification:** PDF rendered and visually inspected as one A4 page; Drive file bytes and hashes read back after replacement. App behavior checks remain those recorded for the source commit above.
**Git commit:** `247c503695fd59e96c33619433be59ff92375838` (artifact metadata, review PDF source, and automatic Drive-refresh handoff rule).
**Next action:** continue Android and human review; refresh Drive after each future verified testing batch.

## 2026-11-06 · FULL-GIT-REVIEW-CANDIDATE · PREPARED

**Source:** GitHub `develop` application and question sources, commit `7e236310e4b57ceb7f2e9e8e3e8988387e6c1814` (48 modules, 712 questions). Manifest checkpoint `af284d880efeb0032e4ad4391e43aa6d33d992d4`.

**Candidate:** [Google Drive review folder](https://drive.google.com/drive/folders/1BUlc5W7tRw06JOUE250wCuTe-1ick9xb). It contains `187_Questionnaire_FULL_712Q_v0.2.0_REVIEW_BUILD.html` (SHA-256 `a6998ab5539d037493b97e724b7dda6080196d67fb7cb5b75f905dbc9b4bbb70`) and `188_README_LV_v0.2.0_REVIEW_BUILD.pdf`. The editable Markdown source is kept privately in `04_DOCUMENTATION`. Latvian is the reference language; EN/RU are unreviewed drafts. This is not a final or clinically validated release.

**Old Drive copies:** The frozen v16 HTML and README had direct “anyone with the link” reader access and were permanently removed from the shared Drive folder. Their unchanged frozen copies remain under `reference/baseline/` in Git.

**Verification:** Local builder, `test_build.py`, `test_source_adapter.py`, and `test_source_audit.py` PASS. Full GitHub workflow 42276293734 PASS on `af284d880efeb0032e4ad4391e43aa6d33d992d4`, including full offline desktop Chromium journey; focused app workflow 42258847072 PASS. Local Playwright was unavailable, so no separate local browser run. Native Android and clinical review remain outstanding.

**Next action:** Share this candidate with professionals if you choose; collect review notes against the candidate version. Do not treat the build as clinical validation.

## 2026-11-06 · RUNTIME-MODULARITY-AND-FOCUSED-TESTS · IN_PROGRESS

**Goal:** make current project status unambiguous, separate runtime tests by behavior, and split shared runtime logic only along independently testable boundaries. Preserve the 48-module bank and single-file offline build.

**Baseline:** `d250271a83dfcb17799fdbf66f26bf416488722a` on `develop`; it matches the GitHub branch. Checklist commit: `5ef185a`.
**Latest verified implementation commit:** `731455a`. GitHub `develop` is `af615ac8ca0573aae4f2744d4b2e4429deef2364`; local and remote trees match exactly.
**Latest verified workflow commit:** focused workflow 42258847072 passed on the current branch head.

**Verified baseline:** component workflow 42247708071 and full offline Chromium workflow 42247707973 passed at code commit `4d6ff92002b1b3a686954eaf95743b0d61c5f398`. Source integrity confirmed 48 modules/712 IDs; no physical Android check was run.

**Checklist:**

1. [DONE] Audit current source, test, and branch state.
2. [DONE] Replace pilot-first status with this active handoff and archive the previous chronology.
3. [DONE] Split runtime browser checks into focused synthetic-data cases; answer, feedback, and recovery browser cases passed CI.
4. [DONE] Extract query/model, answer-flow, and recovery behavior into tested modules.
5. [DONE] Add a focused browser layout check for CSS changes.
6. [DONE] Update architecture, file index, manifest, and CI routing as needed.
7. [DONE] Run focused checks and the full integration workflow after structural work.
8. [BLOCKED] Physical Android testing and human language/clinical review require a device or reviewers.
9. [DONE] Isolate delegated DOM event wiring behind tested callbacks; focused and full CI passed.
10. [DONE] Reuse runner-provided Chrome in focused CI; install bundled Chromium only when unavailable.
11. [DONE] Use plain-language file save/resume labels and explicitly warn that session progress is lost when the browser closes unless saved to a file.

**Guardrails:** keep source questions, IDs, codes, conditions, and frozen references unchanged; preserve recovery compatibility; keep script and style order explicit in `src/app/build.json`; add no runtime dependencies. Work in small verified commits.

**Checkpoint 1 — changelog cleanup:** moved the previous 495-line chronology byte-for-byte to docs/history/CHANGELOG_HISTORY_2026-11-06.md; the active changelog is now a concise current status/checkpoint. Updated docs/FILE_INDEX.md so archived pilot IN_PROGRESS entries cannot be mistaken for current work.

**Files:** docs/CHANGELOG.md, docs/history/CHANGELOG_HISTORY_2026-11-06.md, docs/FILE_INDEX.md.
**Checks:** archive compared byte-for-byte with the starting changelog; git diff --check PASS. No application test needed.
**Commit:** e77f79ae1f136574dfb15185a98bd452412f6512.
**Next action:** add focused synthetic feedback/recovery cases; retain the existing full-bank browser journey as the integration gate.

**Checkpoint 2 — focused runtime test foundation:** added a three-question synthetic bundle and an isolated browser case for one-tap choice, deferred multi-select save, skip, and offline operation. Added a focused app workflow so screen/style/locale edits run the app checks without automatically triggering the full 712-question integration workflow. The full-bank workflow remains the integration gate and can still be run manually.

**Files:** .github/workflows/app-component-checks.yml, .github/workflows/questionnaire-checks.yml, tests/app/runtime_fixture.py, tests/app/test_runtime_answers.py, docs/FILE_INDEX.md, docs/QUESTIONNAIRE_ARCHITECTURE.md, docs/CHANGELOG.md.
**Checks:** app source manifest, locale catalogs, all isolated screen renderers, Python syntax, synthetic bundle assembly, and `git diff --check` PASS. Focused Chromium run 42252272675 exposed a test expectation issue: the browser preserves selection order, so the assertion was corrected to compare the selected codes without ordering. Local Playwright Chromium download returned a truncated archive.
**Commit:** 19afae8; focused test correction: fa5207b.
**Next action:** extract question visibility, active queue, and progress queries into an independently tested model module; then extend the synthetic cases for feedback and recovery.

**Checkpoint 3 — question model extracted:** moved lookup tables, conditional visibility, active/report question lists, safety tagging, and progress counts into `src/app/core/model.js`. `app.js` now delegates those queries. Added the module to the explicit build manifest and a Node test for parent conditions, optional sections, progress, order, and duplicate IDs.

**Files:** src/app/core/model.js, src/app/core/app.js, src/app/build.json, tests/app/test_model.js, .github/workflows/app-component-checks.yml, docs/QUESTIONNAIRE_ARCHITECTURE.md, docs/CHANGELOG.md.
**Checks:** model behavior, app source manifest, UI catalogs, isolated screen tests, JS syntax, synthetic bundle assembly, and `git diff --check` PASS. Focused CI workflow 42252272675 passed after the test assertion correction; it did not execute the newly added model test in this checkpoint.
**Commit:** de529e8; checkpoint note: 077bbf7.
**Next action:** split feedback/recovery browser behavior into focused synthetic cases, then move validated recovery parsing out of the coordinator. Consolidate the new focused steps into the repository's existing app-component workflow; remove the redundant duplicate workflow file.

**Checkpoint 4 — recovery, flow, and layout boundaries:** extracted recovery validation/normalization to `src/app/core/recovery.js` and queue/back/next transitions to `src/app/core/answer-flow.js`, each with direct Node tests. Added a small synthetic browser layout check for mobile/desktop overflow, fixed Skip placement, and the question-feedback flag's accessible label. Removed the accidental duplicate workflow and extended the repository's original app-component workflow instead.

**Files:** src/app/core/recovery.js, src/app/core/answer-flow.js, src/app/core/app.js, src/app/build.json, tests/app/test_recovery.js, tests/app/test_answer_flow.js, tests/app/test_runtime_layout.py, .github/workflows/app-component-checks.yml, .github/workflows/questionnaire-checks.yml, docs/FILE_INDEX.md, docs/QUESTIONNAIRE_ARCHITECTURE.md, docs/CHANGELOG.md.
**Checks:** model, recovery, and answer-flow pure tests plus app/component checks PASS. First full workflow run 42253582892 failed because the source audit expected medication recovery validation in `app.js`; the audit now checks `recovery.js`.
**Commit:** b240504; source-audit correction: 873438f.
**Next action:** rerun the complete source/build/report/offline Chromium workflow after the audit correction.

**Checkpoint 5 — integration verified:** full workflow 42253832767 passed on GitHub, including source integrity, all 48 modules/712 IDs, report/build checks, and the offline Chromium journey. Focused workflow 42253582837 passed on the same code tree, including pure model/flow/recovery tests and synthetic answer, feedback, recovery, and layout browser checks. The local tree matches GitHub `develop`.

**Files:** docs/CHANGELOG.md.
**Checks:** full workflow 42253832767 PASS; focused workflow 42253582837 PASS; local/remote Git tree match PASS; working tree clean at checkpoint.
**Commit:** 873438f locally; GitHub `develop` 42f658c.
**Next action:** hands-on Android Chrome check and human review of LV interface wording, EN/RU drafts, and clinical content; those need a device and human reviewers.


**Checkpoint 6 — final coordinator boundary:** user-facing screens, question model, answer transitions, recovery validation, reports, and styles are separate. One clean boundary remains: move delegated click/change/input routing to `core/events.js` and test its callback dispatch with synthetic events. Keep UI and answer state in the coordinator.

**Files:** docs/CHANGELOG.md.
**Checks:** prior code verification remains at implementation commit 873438f; no application code changed in this checkpoint.
**Commit:** f2a59f7.
**Next action:** extract and test event delegation, then rerun both CI workflows.

**Checkpoint 7 — event routing extracted:** moved delegated click/change/input listeners into `src/app/core/events.js`; the coordinator supplies the existing behavior as callbacks. Added a synthetic dispatch test for radio taps, actions, section jumps, medicine controls, restore, locale, modules, answers, and text inputs. The module is in the explicit script order.

**Files:** src/app/core/events.js, src/app/core/app.js, src/app/build.json, tests/app/test_events.js, .github/workflows/app-component-checks.yml, docs/FILE_INDEX.md, docs/QUESTIONNAIRE_ARCHITECTURE.md, docs/CHANGELOG.md.
**Checks:** event-routing test, model/flow/recovery tests, screen renderers, manifest, catalogs, JS syntax, and `git diff --check` PASS locally. Focused workflow 42254680909 and full workflow 42254680875 PASS.
**Commit:** 972b3f1.
**Next action:** hands-on Android Chrome check and human review of LV interface wording, EN/RU drafts, and clinical content; those need a device and human reviewers.

**Checkpoint 8 — CI startup cost:** the focused app workflow now uses the runner's Google Chrome when present and downloads Playwright Chromium only as a fallback. GitHub run 42255642293 used preinstalled Chrome 156.0.8078.79 and passed all focused checks.

**Files:** .github/workflows/app-component-checks.yml, docs/CHANGELOG.md.
**Checks:** focused workflow 42255642293 PASS; its logs show `/usr/bin/google-chrome`, with no Playwright browser download step. Full integration remains covered by 42254680875.
**Commit:** 863ae0d; GitHub `develop` 71c8107.
**Next action:** hands-on Android Chrome check and human review of LV interface wording, EN/RU drafts, and clinical content; those need a device and human reviewers.

**Checkpoint 9 — plain-language progress controls:** starting implementation commit `e70d0f427c159a01d40ede1f35b778ca1a780cd0` on `develop`. Changed save/resume labels to plain language, removed `.json` from visible labels, and explained that closing the browser loses session answers unless a progress file is saved. Updated guide, privacy, backup, restore, and related prompts in LV/EN/RU. The recovery file schema and behavior are unchanged.

**Files:** src/app/i18n/ui.lv.json, src/app/i18n/ui.en.json, src/app/i18n/ui.ru.json, docs/CHANGELOG.md.
**Checks:** UI catalog consistency, offline app assembly, start/section screen rendering, question/medicine/feedback screen rendering, `git diff --check`, and focused GitHub app workflow 42258847072 PASS. Full questionnaire workflow was not needed for copy-only changes.
**Commit:** 731455a.
**Next action:** human review of EN/RU draft wording; the LV progress warning is now explicit and the save/resume labels are plain language.


## 2026-11-07 · REVIEW-PACKAGE-FORMAT · DONE

**Change:** set the reviewer guide format to a concise, visually checked PDF; kept editable Markdown private; updated the review-candidate listing to match the Drive folder. The reviewer folder contains the self-contained HTML and PDF only.

**Files:** `AGENTS.md`, `docs/CHANGELOG.md`, Google Drive review package.
**Verification:** PDF rendered and visually inspected; A4 one-page layout and extracted text checked. The review folder listing and project index were read back. No application tests run; this change does not affect runtime behavior.
**Commit:** `db72f2134c58383b46cf384be6b0bf0b31b62e27` (review-package standard in `AGENTS.md`).
**Next action:** use this standard for future reviewer-facing document updates.


## 2026-11-07 · LIVE-GITHUB-STATUS-CHECK · DONE

**Change:** added a rule to check the live GitHub branch before reporting ahead/behind counts or push status. Local tracking refs are used only after a successful fetch; API/CLI updates are confirmed by reading back the remote branch/files.

**Files:** `AGENTS.md`, `docs/CHANGELOG.md`.
**Checks:** GitHub readback confirmed the new instruction; documentation-only change, no application tests run.
**Commit:** `e55f4e52163e8bdc1afbf4811583c3c2e0244bad` (branch-status verification rule).
**Next action:** use the live-branch check before future push/status reports.



## 2026-11-07 · UI-CLARITY-PRIVACY-SUPPORT · DONE

**Starting commit:** `ef4f0fc947cbd4fe9a0b5f5c00cbc0361402456a` on GitHub `develop`.
**Change:** removed the guided picker and the non-clickable footer progress chips, retaining completion counts in section selection. Rewrote privacy/review-status text in LV/EN/RU, replaced stale version history with the Riga last-change timestamp and brief categories, clarified the 116123 six-digit number and anonymity/confidentiality limits, and fixed its dial link to `tel:116123`. Added a repository rule to keep future localized change timestamps current.

**Files:** `AGENTS.md`, `src/app/core/app.js`, `src/app/screens/start.js`, `src/app/screens/section-selector.js`, `src/app/styles/base.css`, `src/app/i18n/ui.lv.json`, `src/app/i18n/ui.en.json`, `src/app/i18n/ui.ru.json`, `tests/app/test_screens.js`, `tests/app/test_runtime_layout.py`, `tests/app/test_ui_catalogs.py`, `tests/full_bank/test_runtime.py`, `docs/CHANGELOG.md`.
**Local verification:** app manifest/catalog/screen/model/flow/recovery/event tests, source-integrity audit (48 modules/712 IDs), module titles/conditions, full-bank layout/report checks, full offline HTML build, JS/Python syntax, and `git diff --check` PASS. Built HTML SHA-256: `46417a3a2a6d4972cf30e6e26201597d1ea7ef4e14c39baeb39ba73a0b80b6e5`.
**Browser verification:** local Playwright unavailable. GitHub focused app workflow `42341713103` PASS on selector-test fix `3449505000586957ea8e7dbabc48ab7d8f9866cb`; full questionnaire workflow `42341599375` PASS on `1afb5328c3b1207c9e2065537ba92399e36b6738`, including the full offline 712-question Chromium journey. Initial runs `42341394945` and `42341394954` failed only on newly added brittle assertions; both were corrected and rerun successfully.
**Implementation commits:** `40637a3188905c6e139c9e698d040c4e3304ff1e`, `1afb5328c3b1207c9e2065537ba92399e36b6738`, `3449505000586957ea8e7dbabc48ab7d8f9866cb`.
**Limitations:** Android-device use and human EN/RU, interface, and clinical review remain outstanding. The wording does not promise absolute anonymity; call history or a phone bill may show the call.
**Next action:** compile the next review build from GitHub `develop`; do not use the old Drive HTML. Human and Android checks remain separate review steps.


## 2026-11-07 · GOOGLE-DRIVE-REVIEW-CANDIDATE-REFRESH · DONE

**Starting GitHub commit:** `805e0873ec97881bba2cb042a9b01ff75926be8e` on `develop`.
**Change:** rebuilt the full offline HTML from `develop` application sources at `40637a3188905c6e139c9e698d040c4e3304ff1e`, then replaced the current HTML and Latvian PDF in the existing Drive review folder in place. Their Drive IDs and existing links were preserved. The folder contains the two current review files only; no historical v16 reference was changed.

**Files in Drive:** `187_Questionnaire_FULL_712Q_v0.2.0_REVIEW_BUILD.html` (SHA-256 `46417a3a2a6d4972cf30e6e26201597d1ea7ef4e14c39baeb39ba73a0b80b6e5`) and `188_README_LV_v0.2.0_REVIEW_BUILD.pdf` (SHA-256 `f4639c80d9ea36e37632638913b29f6618f9808891a5f522dc86501725947e21`). The PDF was text-checked, confirmed as one A4 page, and visually inspected after rendering.
**Git files:** `project-manifest.json`, `docs/FILE_INDEX.md`, `docs/CHANGELOG.md`. The manifest now records the current candidate checksums and distinguishes it from a public release; the file index no longer describes the folder as v16-only.
**Local checks:** `tools/verify_project_index.py` (79/79 originals, 48 modules, 712 IDs), app build manifest, UI catalogs, and `git diff --check` PASS. Drive readback confirmed the updated HTML/PDF names and modification dates.
**Git commit:** `f0260ff752a2d6182a5e2fa28bfb10042009936d` updates the manifest and file index. The following changelog checkpoint records the workflow result.
**GitHub verification:** full questionnaire workflow `42344703148` PASS on `f0260ff752a2d6182a5e2fa28bfb10042009936d`, including source integrity, complete build, and offline Chromium journey. Drive readback confirmed both files and current content.
**Next action:** use this Drive pair for professional technical review when ready; Android-device testing and human review of translations/clinical content remain outstanding.


## 2026-11-07 · GENTLE-ENTRY-AND-SECTION-CONSOLIDATION · DONE

**Starting commit:** `8728cdced85f402b89ac733f1bb44816af540835` on GitHub `develop`.
**Tasks:** 1) make Start lead directly to section choice, with one-tap “select all and continue” and a separate selected-sections continue action; 2) consolidate the 48 immutable source modules into 15 user-facing sections containing 36–70 source questions each; 3) use concise completion-only results; 4) revise friendly introduction, privacy, backup and soft-language explanations in LV/EN/RU; 5) add and follow a reusable language-style guide for future text edits; 6) rebuild and replace the current Drive HTML/PDF after Git changes and full verification. **All tasks complete.**
**Source audit:** the screenshot’s `0/1` is a count of currently visible questions before conditional follow-ups; it does not mean the source module has one question. The source bank has 48 modules and 712 questions, with several modules genuinely under 30. The final balanced grouping changes navigation only; frozen question wording, IDs, answer codes, conditions and periods remain untouched.
**Checkpoint 1 — implemented:** Start now opens section choice; the picker offers select-all-and-continue and continue-with-selected. The 48 source modules are grouped into 15 user-facing sections (36–70 questions each). Results show completed answers only. Localized copy covers gentle tone, backup-loss risk, file privacy, and formal address. Added `docs/LANGUAGE_STYLE_GUIDE.md`; recovery maps older selected-module files to the new groups.
**Files changed:** `src/app/`, `src/questionnaire/layout.json`, `src/questionnaire/presentation.json`, `src/app/i18n/`, `tools/build_questionnaire.py`, focused tests, `AGENTS.md`, `README.md`, manifest, architecture and file index.
**Verification:** source integrity (79 original files, 48 module hashes, 712 IDs/orders), source fidelity, user-section counts/order, report semantics, UI catalogs, isolated runtime rules and the full HTML build passed. GitHub App Component Checks `42350377334` passed; Offline Questionnaire Checks `42350796659` passed, including the full offline Chromium journey. Local browser execution was unavailable. The initial full-browser run exposed a test that assumed a merged section began at `M06_01`; the test now navigates within the section to that question.
**GitHub commits:** implementation `2339b3f`; grouped-section browser-test correction `1f87aba`; reviewer-guide source and index `96e69e1`, then wording refinement `cc04a9e`. All on `develop`.
**Drive refresh:** replaced HTML and PDF in place; existing file IDs preserved. HTML SHA-256 `b18e843582f5d5de46c554decf939ad36d9b91c6289c2adcd0efd0ee33adf202`; PDF SHA-256 `842ca0d54432c9fdbab933070992335c269c75f44b9cc5245fc3b5ead4bda136`. Readback bytes and hashes match the local artifacts. Versioned PDF source: `docs/review/README_LV_v0.2.0.md`.
**Remaining limitations:** actual Android-device testing and human review of language and clinical content remain outstanding. This is technical readiness for professional review, not clinical validation.
**Next action:** use this current Drive candidate for professional technical review when ready.

### Recovery checkpoint — S13 complete locally
All 70 S13 questions and 423 option labels per language reviewed. Corrected meanings and formal address; repaired five invalid RU option keys. Independent review findings applied. Full local 24/24 checks PASS, including browser and print/recovery journeys, index integrity and exact frozen LV record parity. Evidence: docs/review/audit-S13.md and docs/review/checks/S13-local.txt. Drive/GitHub not updated; user requests local work until 8 November evening. Next: S12 (42 questions).

### 2026-11-08 · S13 repository synchronization

Verified S13 source checkpoint: `eecfc0f`. The repository review package is in `MH_Public_version`. The HTML is the exact build from the 24/24 local checks (SHA-256 `2975ab219d501726874e76dd5529edf4c5a86ae177c1825ac40b114660c4ec0c`); the existing trilingual guide remains applicable (SHA-256 `8613fd1ce73767ada568d464541862a0f5398f048840f6e6e281bda98b7851d0`). The owner copies the two files to the shared Drive folder. Next translation audit: S12.

### 2026-11-08 · S12 checkpoint 1 · module 19

Audited all 19 module 19 questions and their English and Russian options and time notes. Corrected the Russian day counts and formal address, clarified controlling behavior and privacy wording, and preserved the Latvian records, answer codes and ordering, and questionnaire logic. Updated module integrity metadata and all three in-app change notes. Source integrity, frozen Latvian parity, the source adapter, UI catalogs, and the full offline HTML build passed. S12 remains in progress. Next: module 24, then module 38 and section-level browser verification. The reviewer package still represents S13.

### 2026-11-08 · S12 complete · modules 24 and 38

Reviewed the remaining 23 questions, completing all 42 in S12. Clarified long-standing patterns and formal Russian address. Corrected the separation-fear frequency scale (more than half of the days) and changed the duration question from a future prediction to elapsed duration in both draft languages. Preserved Latvian source, IDs, option codes, conditions and logic. Source integrity, frozen Latvian parity, source adapter, UI catalogs, full HTML build and Chromium offline journey passed. The built HTML was also inspected for the corrected frequency option in all three languages.

Repository reviewer HTML: SHA-256 `6004e75f72d30525105da6ca0713e3f228896c158efba84827fe803e22e9dd86`. The existing trilingual PDF guide remains applicable. The owner copies the HTML to the shared Drive folder. Next: S14.

### 2026-11-08 · S14 checkpoint 1 · module 20

Reviewed all 16 questions and answer labels in module 20. Corrected Russian wording that asked about the urge to eat rather than eating, day-count choices that could imply a continuous spell, and the zero-episodes answer. Clarified night-eating wording in both drafts and used formal Russian address. Latvian records, answer codes, ordering and logic are unchanged. Source integrity, frozen Latvian parity, source adapter, UI catalogs and offline HTML build passed. The reviewer package remains at S12. Next: module 28.

### 2026-11-08 · S14 checkpoint 2 · module 28

Reviewed the 12 health-concern questions in English and Russian. Clarified day-count responses, wording about medical tests and ongoing health worries, and respectful Russian address. Preserved Latvian wording, conditions, IDs and answer codes. Source integrity, frozen Latvian parity, source adapter, locale catalogs and full offline HTML build passed. S14 is at 28 of 49 questions. Next: module 36. The repository reviewer package remains at S12 until the S14 browser check.

### 2026-11-08 · S14 checkpoint 3 · modules 36 and 37

Reviewed 11 questions on eating restrictions and appearance concerns. Corrected the elapsed-duration question in both drafts and repaired appearance answer labels that referred to skis or asked a question instead of naming a body feature. Preserved Latvian wording, conditions, IDs and answer codes. Source integrity, frozen Latvian parity, source adapter, locale catalogs and the full offline HTML build passed. S14 is at 39 of 49 questions. Next: modules 44 and 45, followed by browser verification and the reviewer HTML refresh.

### 2026-11-08 · S14 complete · modules 44 and 45

Reviewed the remaining 10 questions, completing all 49 in S14. Corrected duration versus future frequency, medical assessment wording, and the existing safety note about poisoning, choking and inability to take in fluids. Clarified the body-odour questions and formal Russian address. Preserved the Latvian source, IDs, answer codes and branching. Source integrity, frozen Latvian parity, locale catalogs, full HTML build and Chromium offline journey passed. Inspected the built HTML for all 49 S14 questions and the corrected appearance, duration and safety wording.

Repository reviewer HTML: SHA-256 `0668b4d7a97c11708db1cef236a0c70b9f0b9cfb8e302e1397b5f1ecd5d632fb`. The existing trilingual PDF guide remains applicable. The owner copies the HTML to the shared Drive folder. Next: S15.

### 2026-11-08 · S15 checkpoint 1 · module 26

Reviewed all 10 questions and answer labels in module 26. Distinguished asking for a separate conversation from the following question that explicitly asks for a private conversation. Clarified questions about personal distress and quality of life and used formal Russian address. Preserved the frozen Latvian records, IDs, options and branching. Source integrity, Latvian parity, source adapter, locale catalogs and the full offline build passed. The reviewer build remains at S14. Next: module 27.

### 2026-11-08 · S15 checkpoint 2 · module 27

Reviewed 19 questions about hormonal and reproductive health. Fixed the Russian psychosis response that attributed the experience to the specialist, the cycle response that incorrectly referred to commitments, and the family-history note that referred to the respondent instead of relatives. Clarified the postpartum time ranges and who is in the respondent's care. Preserved Latvian records, conditions, IDs and answer codes. Source integrity, frozen Latvian parity, source adapter, locale catalogs and full offline HTML build passed. S15 is at 29 of 47 questions. Next: modules 34 and 40. The reviewer build remains at S14.

### 2026-11-08 · S15 complete · modules 34 and 40

Reviewed the remaining 18 questions, completing all 47 in S15. Corrected form of address versus physical address, gender expression versus identity, peers versus coworkers, and elapsed duration versus future duration. Preserved voluntariness, Latvian records, IDs, options and branching. Source integrity, frozen Latvian parity, source adapter, locale catalogs, full HTML build and Chromium offline journey passed. Inspected the built HTML for all 47 S15 questions and key corrected labels.

Repository reviewer HTML: SHA-256 `d8173b058cdd1575caa110e058df793ff4177d0c1ea46b712bbae8b0e2c9200f`. The existing trilingual PDF guide remains applicable. The owner copies the HTML to the shared Drive folder. Next: S07.

### 2026-11-08 · S07 checkpoint 1 · module 09

Reviewed all 17 questions and answer labels. Preserved the distinction between helpful routines and actions the respondent feels compelled to repeat, clarified day counts and time boundaries, and improved formal Russian address. Frozen Latvian records, IDs, option codes and branching are unchanged. Source integrity, Latvian parity, source adapter, locale catalogs and full offline HTML build passed. The reviewer package remains at S15. Next: module 29.

### 2026-11-08 · S07 checkpoint 2 · module 29

Reviewed all 12 questions about repetitive habits. Clarified skin picking, hair pulling, interference with everyday activities and exact duration boundaries. Preserved the frozen Latvian records, IDs, answer codes and branching. Source integrity, Latvian parity, source adapter, locale catalogs and the full offline HTML build passed. S07 is at 29 of 45 questions. Next: modules 39, 47 and 48, then browser checks and the reviewer HTML refresh.

### 2026-11-08 · S07 complete · modules 39, 47 and 48

Reviewed the remaining 16 questions, completing all 45 in S07. Clarified age of onset, movements and sounds, and urges that are hard to control. The translation no longer treats the movements as an established disease or limits unexplained episodes to convulsions. Preserved the Latvian source, answer codes and branching. Source integrity, frozen Latvian parity, source adapter, locale catalogs, full HTML build and Chromium offline journey passed. Inspected the built HTML for all 45 S07 questions and key corrected labels.

Repository reviewer HTML: SHA-256 `fefb5156df1bb3c924393708ca6230584e898572d80c8329a3f4bc3ad45c40c2`. The existing trilingual PDF guide remains applicable. The owner copies the HTML to the shared Drive folder. Next: S08.

### 2026-11-08 · S08 checkpoint 1 · M10_01–M10_14

Reviewed the first 14 questions in module 10. Corrected the inclusive one-month boundary, the response meaning more than half of the days, and the distinction between a threat to life and a serious medical situation. Preserved the Latvian source, IDs, answer codes and branching. Source integrity, frozen Latvian parity, source adapter, locale catalogs and full offline HTML build passed. Reviewer package remains at S07. Next: M10_15–M10_28.

### 2026-11-08 · S08 checkpoint 2 · M10_15–M10_28

Reviewed the remaining 14 questions of module 10. Corrected day-count units, the rolling-month label, elapsed duration, and persistent difficulties with closeness versus sexual intimacy. Clarified the distinction between the respondent's actions and the actions of others. Preserved Latvian source, IDs, options and branching. Source integrity, Latvian parity, source adapter, locale catalogs and full offline HTML build passed. S08 is at 28 of 48 questions. Next: modules 35, 41 and 42. Reviewer package remains at S07.

### 2026-11-08 · S08 complete · modules 35, 41 and 42

Reviewed the final 20 questions, completing all 48 in S08. Corrected the grief day count, timing of difficulties after an event, the distinction between observing oneself and being observed, and episodes around falling asleep or waking rather than difficulty sleeping. Preserved the Latvian source, IDs, answer codes and branching. Source integrity, frozen Latvian parity, source adapter, locale catalogs, full HTML build and Chromium offline journey passed. Inspected all 48 S08 records in the build and checked the corrected wording at the artifact boundary.

Repository reviewer HTML: SHA-256 `54aec5d8b8477d959031001b1ede5c5babb533921676ba89f72ab708c7a3fd2c`. The existing trilingual PDF guide remains applicable. The owner copies the HTML to the shared Drive folder. Next: S02.

### 2026-11-08 · S02 checkpoint 1 · module 02

Reviewed 21 questions in module 02. Preserved the first nine legacy screening records in all languages. The source and reuse conditions for named instruments still need confirmation before a translated release. Corrected elapsed duration boundaries, the day-count answers, concurrent events versus causal claims, and low mood versus a diagnosis of depression. Preserved all Latvian records, IDs, answer codes and branching. Source integrity, frozen Latvian parity, source adapter, locale catalogs and full offline HTML build passed. Reviewer package remains at S08. Next: module 05.

### 2026-11-08 · S02 complete · module 05

Reviewed all 17 module 05 questions, completing all 38 in S02. Clarified the instruction to use the same episode in linked answers, preserved the exact duration boundaries, and distinguished low mood from a diagnosis while making clear that the reported features occurred at the same time. Preserved the Latvian source, IDs, answer codes and branching. Source integrity, frozen Latvian parity, source adapter, locale catalogs, full HTML build and Chromium offline journey passed. Inspected all 38 S02 records in the build and checked the corrected timing wording.

Repository reviewer HTML: SHA-256 `a6055cc039433ad4eecc71de86c8b326ee953fefb5d7e3ebe8416cd443430fd5`. The existing trilingual PDF guide remains applicable. The owner copies the HTML to the shared Drive folder. Next: S03.

### 2026-11-08 · S03 checkpoint 1 · module 03

Reviewed 12 questions and preserved the seven legacy screening records in all languages. Clarified how anxiety affects daily life, the count of days when necessary tasks were put off or left undone, and the Russian duration ranges. Preserved Latvian records, IDs, answer codes and branching. Source integrity, frozen Latvian parity, source adapter, locale catalogs and full offline HTML build passed. The reviewer package remains at S02. Next: S03 module 04, then module 22.

### 2026-11-08 · S03 checkpoint 2 · module 04

Reviewed 12 questions. Clarified how to count days, aligned the wording with the 28-day window, and distinguished panic-like episodes from questions that explicitly refer to panic attacks. Preserved Latvian records, IDs, answer codes and branching. Source integrity, frozen Latvian parity, source adapter, locale catalogs and full offline HTML build passed. The reviewer package remains at S02. Next: S03 module 22 and the reviewer HTML refresh.

### 2026-11-08 · S03 complete · module 22

Reviewed the final 16 questions, completing all 40 in S03. Clarified the day counts for exhaustion, the wording about recovery after rest, and the Russian choices about the effects of world events. Preserved the distinction between wishing for an end to uncertainty, emotional suffering or one’s life. Preserved Latvian records, IDs, answer codes and branching. Source integrity, frozen Latvian parity, source adapter, locale catalogs, full offline HTML build and Chromium offline journey passed. Checked all 40 S03 records in the reviewer HTML.

Repository reviewer HTML: SHA-256 `7872e6b68f33678b2865be32408d3cdf9e7dbbcbaa647e60182de816d0448b34`. The existing trilingual PDF guide remains applicable. The owner copies the HTML to the shared Drive folder. Next: S04.

### 2026-11-08 · S04 checkpoint · module 06

Reviewed 25 questions. Preserved the distinctions among current thoughts, intent, plan, and intentional self-harm with or without a wish to die. Corrected the one-month boundary in both recency questions and clarified the wording about distress and medical care. Latvian records, answer codes, order and conditions were preserved. Source integrity, frozen Latvian parity, source adapter, locale catalogs and offline HTML build passed. Next: module 21.

### 2026-11-08 · S04 complete · module 21

Reviewed the final 19 questions. Clarified wording about dreams versus wakefulness, the timing of unusual experiences, and the distinction between low mood and a diagnosis. Preserved Latvian records, answer codes, order and conditions. Source integrity, frozen Latvian parity, source adapter, locale catalogs, offline build and Chromium offline journey passed. Checked all 44 S04 records in the reviewer HTML. Next: S05.

Repository reviewer HTML: SHA-256 `8446c5e06b1d00f56da3a768e0d98b3541dea060430893efae2fbd26075b7e2b`. The existing trilingual PDF guide remains applicable. The owner copies the HTML to the shared Drive folder.

### 2026-11-08 · S05 and full-bank translation audit complete · module 18

Reviewed the last 36 questions. Corrected day counts, one-month boundaries, the time window for urges, the distinction among urges, unwanted thoughts, plans and current intent, and answer labels about who was affected by an action. Compared all 80 S04 and S05 records against the pre-batch source and verified unchanged Latvian records, IDs, branching and answer codes. Source integrity, frozen Latvian parity, source adapter, locale catalogs, full offline HTML build and Chromium offline journey passed. Verified all 80 S04 and S05 questions in the final reviewer HTML.

All 712 questions across 15 sections have passed the translation audit. English and Russian remain drafts pending human language and clinical review. Actual Android device testing is outstanding.

Repository reviewer HTML: SHA-256 `9e93741ebbd74c83191e6c2c3dca59059d31713c5c8287946f5672935272a3d8`. The existing trilingual PDF guide remains applicable. The owner copies the HTML to the shared Drive folder.

### 2026-11-08 · Technical QA baseline

Tested reviewer artifact at c09987a. All 23 active checks passed on Windows. Additional checks on the packaged HTML covered offline recovery, emergency support, old-layout backup migration, hidden answers and 45 viewport and locale combinations. Recorded the untranslated toolbar landmark, retired pilot test failures and Android and human review gates in the [reviewer test plan](superpowers/plans/2026-11-08-reviewer-release-testing.md).

### 2026-11-08 · Localized toolbar accessibility label

The toolbar landmark now uses the same localized name as the visible tools heading. The regression reproduced the Latvian failure before the fix and passed in all three languages after it. Locale catalogs, project index, full HTML build and offline Chromium journey passed. Verified all three toolbar labels in the packaged HTML, SHA-256 `d2b45db8346d9a9da08617eb299185a56881636bae4ff0577fd03f729a901d71`. Next: physical Android testing and human review.

### 2026-11-08 · Visible project feedback email

The start and results screens show the configured project feedback address as a mail link. The focused feedback and layout checks, locale catalogs, full HTML build and offline Chromium journey passed. Verified both screens in LV, EN and RU at 320 px on the packaged reviewer HTML, SHA-256 `0f04ffda95e88c28d7f4dc1e67c25d5fe43bce0ce8cb5c9828e8a490bfd613e7`.

### 2026-11-08 · Help, feedback and acknowledgements

Grouped the creator byline, project feedback email and acknowledgements in the last expandable section in Latvian, English and Russian. The feedback, layout, locale, build and full offline Chromium checks passed. Verified the collapsed and expanded states on the start and results screens in the packaged HTML at 320 px. Reviewer HTML SHA-256 `8dca22bab083603f9b882a7e1bde51b468b4577e0fd7da6242eb5c740b560166`.

### 2026-11-08 · Feedback and acknowledgements heading

Renamed the final expandable section in all three languages. The locale, feedback and build checks passed. Verified the heading, creator byline and email link in the rebuilt reviewer HTML, SHA-256 `ae2c557fc19152e30fdb5d5868a3ca74066f15b0a1d9803fba7dcc3184ce7fbf`.

### 2026-11-08 · Simplified feedback section

Kept the contact invitation and clickable email as the only text in the final expandable section. The browser feedback regression, locale check and full-bank build passed. Verified both start and results screens in all three languages in the reviewer HTML, SHA-256 `8f61ab9fd66dde19eaf764b13deceb0a83d4e0180988a96b2a9f9c859d3474c6`.

### 2026-11-08 · Footer creator credit

Added “made by Janis Paegle 2026” as the final line of the questionnaire footer. Confirmed inherited font styling and final placement in the reviewer HTML in all three locales. The locale, feedback and full-bank build checks passed. Reviewer HTML SHA-256 `b7e48c2ab3a48d1e14be0fa976089d6bd308ca81028abdb9ba3eef4f452193e4`.

### 2026-11-08 · Polite Latvian feedback wording and contributor heading

Used “sūtiet” in the Latvian feedback invitation and added a contributor heading below the email in all three languages. The feedback regression, locale check and full-bank build passed. Verified the wording and layout in the reviewer HTML, SHA-256 `8a520e8355722d70d2992a46bff11407e232700711cfcb2e2b925d0410c1e781`.

### 2026-11-08 · Formal address in the Latvian HTML interface

Updated the welcome screen, controls, help, support and privacy text to use formal Latvian address. Screened all 712 frozen Latvian records, including choices and help, for informal pronouns and common informal verbs. No matches were found in the question bank. Source parity, locale, build and offline Chromium checks passed. Verified the reviewer HTML, SHA-256 `022a5e2b20ae52023ae4223cda1b175f3b079a32a8a667bac5dd258deeb25295`. The separate PDF guide still needs the formal wording pass.

### 2026-11-08 · Reviewer notices and PC zoom instructions

Removed the translation draft notices from the reviewer HTML. Added the Ctrl and mouse wheel instructions to the HTML and trilingual PDF guide and updated the PDF’s Latvian address to match the app. Verified the HTML offline in all three languages and visually checked the three A4 PDF pages. Reviewer HTML SHA-256 `f29cb584ad62fbb37ab1d983236d9c27dc14dae24e05f05ae71acf076179b054` and PDF SHA-256 `17b84900179dfff97f47b375e91824ce11d6cf1b439f315ba0486a0cdbd9a8bc`.

### 2026-11-08 · Questionnaire footer wording

Kept the question counts, removed the reference-language and technical-review wording from the footer, and added the non-diagnostic and professional interpretation note. Moved the creator credit inline. The locale catalog and build checks passed. Verified the footer offline in all three languages. Reviewer HTML SHA-256 `04e478523d7a9126a34ab1ef0ec2b2bd1c0808b0dddeffdb47c1400abb956fda`.

### 2026-11-08 · Free non-commercial use wording

Added a localized statement after the inline creator credit that anyone can use the questionnaire for free for non-commercial purposes. The locale and build checks passed. Verified placement in the offline reviewer HTML in all three languages. Reviewer HTML SHA-256 `2f6b6a4a443c3c4dd0a8fd0c57659944c9f154a1d334f6c08e8e733429ba4488`.

### 2026-11-08 · Free for everyone to use

Simplified the footer in all three languages and clarified in the README that clinicians can use the free questionnaire during paid appointments. The locale and build checks passed. Verified the inline wording in the offline reviewer HTML, SHA-256 `6c2386b615255f0da8ab20994c904af7bab7804fbe5d7d9cb8c11c3010556c5e`.

### 2026-11-08 · Project future plans

Added professional review and follow-up revisions, and additional translations based on requests, to the final expandable section in all three languages. The locale, feedback and build checks passed. Verified the packaged HTML offline at 320 px in all three languages. Reviewer HTML SHA-256 `01b5344a61434ddec2de3622df5bdfaef0b59fea786123e84af15d4f307cfa81`.

### 2026-11-08 · Latest changes and future plans

Moved the future plans beneath the ten latest dated updates in the expandable updates panel. Feedback and acknowledgements have their own panel. The locale, feedback, layout and build checks passed. Verified order and mobile-width layout in all three languages in the offline reviewer HTML, SHA-256 `fcf6d557acba6577c183a3b15dc446f88d22d2394e69cf9e44185c11cb211da4`.

### 2026-11-08 · Separate clinician report language

The results screen lets patients choose the clinician report language independently of the questionnaire language. It defaults to the current questionnaire language. Question and answer labels are rendered in the chosen language, and typed text stays as entered. Screen, event, locale, full offline journey and build checks passed. Verified all three report languages and generated PDFs from the packaged HTML, SHA-256 `39f562880a83b55257b3f355a1174136ea8e2dbb8278abadf8f923cd114338f4`.

### 2026-11-08 · Project feedback PDF

Replaced the clipboard button with a visible feedback report and Print / save PDF. The report displays the project email and instructions for manually sending the PDF. Tested that flagged comments and the contact address appear while synthetic questionnaire answers stay out. The screen, feedback, locale, report, offline Chromium and build checks passed. Verified PDFs in all three languages from the packaged reviewer HTML, SHA-256 `28b5e7160b7a1f4a3e0ca7d0efddd1eb2ccfc36f00924f103d176b67e814f5c7`.

### 2026-11-08 · Keep local file paths out of PDFs

The clinician and feedback print layouts preserve spacing inside each page instead of giving the browser space for its automatic headers and footers. Reproduced the path in the previous HTML and verified its absence in both rebuilt PDFs, including all pages with browser headers and footers enabled. The locale, full build and offline Chromium checks passed. Reviewer HTML SHA-256 `98b50ec80c665ec5bb7c4d476f706f824949ab0c6f0cb4eb0d9d99d93a45ab39`.

### 2026-11-08 · Mobile section picker button spacing

Reused the shared action-row spacing for Continue and Back. Reproduced the touching buttons in Latvian before the fix. The screen, layout, locale and build checks passed. Verified a visible gap at 320 and 390 px in all three languages in the reviewer HTML, SHA-256 `01acf4a8d9771cbd79a2b4ca5b1a0f89e13a4a8bc16946f4a0a0575ceb8aba46`.

### 2026-11-08 · Improvement goals checklist

Removed the three-choice limit from M23_11 in the built questionnaire. The frozen source, answer codes and mutually exclusive choices are preserved. Source parity, locale, build and offline Chromium checks passed. Verified selecting, saving and restoring all 12 applicable choices at phone width. Reviewer HTML SHA-256 `2764a577fa532a5af171c4914a83494393e1d114078197a0c4628a3edc7977a4`.

### 2026-11-08 · Isolated translation-pack loader

Local checkpoint on `codex/translation-pack-loader`. The opt-in registry in `src/questionnaire/build.json` is empty, so the test build includes LV/EN/RU only. The loader reads validated translations by question ID and answer code without rewriting frozen modules. The test command writes only to the isolated `dist/translation-pack-test/` directory.

The test HTML contained byte-identical questionnaire data to the sent reviewer baseline in `MH_Public_version`. Offline Chromium matched both language menus, navigation, restored answers, and extracted PDF text for all three clinician report languages and project feedback. Both print paths suppressed local file paths. An in-memory Ukrainian test restored progress and Ukrainian feedback and rendered Latvian report labels while preserving typed Ukrainian. The saved TEST file still contains only LV/EN/RU. The two reviewer files retained their SHA-256 hashes, HTML `2764a577fa532a5af171c4914a83494393e1d114078197a0c4628a3edc7977a4` and PDF `17b84900179dfff97f47b375e91824ce11d6cf1b439f315ba0486a0cdbd9a8bc`.

Next: complete Ukrainian language and clinical safety review, then test a separate four-language release candidate on Android. Decide how to handle rollback of progress files with Ukrainian feedback. The frozen reviewer build rejects feedback recorded in a language it does not recognize.

### 2026-11-08 · Four-language v0.2.1 review candidate

Local checkpoint on `codex/four-language-candidate`. Build the versioned profile with `python tools/build_questionnaire.py --candidate v0.2.1-review`. The candidate opens in Latvian and offers LV/EN/RU/UK in the questionnaire and the separate report selector. The default three-language build configuration, frozen modules, and previously sent reviewer package remain unchanged.

Verified the actual candidate file in offline Chromium at desktop and phone widths. Ukrainian answers and feedback restored from a progress file, all four report previews used the chosen language, and the Latvian clinician PDF preserved typed Ukrainian. The feedback PDF excluded the typed questionnaire answer. Neither print path exposed the local file path, and the browser recorded no network requests. The one-page README was rendered and checked in all four languages. Editable copy is `docs/review/README_LV_EN_RU_UK_v0.2.1.md`.

Local artifacts in `dist/candidates/v0.2.1-review/` have SHA-256 values `cefff1005db6c36d068780f4b69e00b53f1eb82c170cd0740b5f43a88e1bced2` for the HTML and `526c593257856bb83884f5e420b09bd537959d9098f5cc0fa8e2d54597562412` for the PDF. Next before distribution: Ukrainian language and clinical safety review and native Android testing.

### 2026-11-08 · Separate clinician and feedback PDFs

Local checkpoint on `codex/four-language-candidate`. Results has one report action and retains its independent language selector. The clinician report opens in a visible preview and shows the feedback preview action only when a question was flagged. Each preview has its own print control. The clinician report reads questionnaire answers, while the feedback report reads flags and optional comments. The comment field retains its privacy reminder.

Rebuilt in `dist/candidates/v0.2.1-reports/` using `python tools/build_questionnaire.py --candidate v0.2.1-reports`. Offline Chromium verified the exact four-language HTML at 320, 390 and 1280 pixels. Confirmed the zero-flag case, optional feedback, Latvian report labels with typed Ukrainian preserved, PDF contents kept separate, and no printed local paths or network requests. The test at 320 pixels also verifies the visible clinician preview fits on a narrow screen. HTML SHA-256 `8279967643c62e59abc67e545c407eb232b08129854b098cc41dbdbed666b7c8`. The matching short README is the same checked PDF as the previous v0.2.1 candidate. The earlier candidate and shared reviewer files were left in place. Physical Android testing and clinical review are pending.

### 2026-11-09 · Four-language QA corrections — VERIFIED

Owner requested fixes for the audit of candidate commit `9f62ed84f35137e110695c48c23bbe0a97c735cb`. Working on `codex/fix-four-language-qa`, based on that candidate. Scope: medication form widths, seven Russian title/flag layouts, unsaved feedback during language changes, and clinician heading locale. Plan: `docs/superpowers/plans/2026-11-09-four-language-qa.md`. Baseline: 20 non-browser scripts and five browser scripts passed, the latter using in-memory HTML because this managed Chromium blocks file navigation. No clinical or physical-device validation implied. Existing reviewer files stay frozen.

All four regressions failed on the original build (17 subtest failures) and pass after the correction. Medication controls now fit their card at 320/390 pixels in LV/EN/RU/UK; all seven Russian headings wrap with the flag inside the card. Feedback drafts survive language changes and re-renders without entering progress files or reports before submission. The clinician heading uses the report locale; the separate feedback report retains the interface locale. Question content and recovery format are unchanged.

Verification: 26 active test scripts passed, including the four new browser tests wired into the full-questionnaire workflow. Six browser scripts used an external test-only in-memory loader because managed Chromium blocks file navigation. The rebuilt candidate passed 112 screen/locale/viewport combinations and 2,848 question/locale renders with zero overflows, console errors or network requests. Extracted clinician and feedback PDFs preserve the data separation and omit local paths. A separate code review found no blocking issues; its optional privacy/language assertions were added and the focused tests passed again.

Build command: `python tools/build_questionnaire.py --candidate v0.2.1-reports`. HTML SHA-256: `4bbcccbdfd06a124bb28d13fd843e23e303464c0e05796a4d403dad3848a82b7`. Evidence: `docs/review/checks/2026-11-09-four-language-qa.json`. The previously shared reviewer package was not replaced. Source changes are prepared on the fix branch; remote synchronization is verified separately in the session handoff. Next: review/integrate this fix into the four-language candidate, then test opening the downloaded HTML on a physical phone and obtain human language/clinical review before promotion.

### 2026-11-09 · Multilingual main migration — Task 1 verified

Executing the approved plan on `codex/promote-four-language-main`, starting from planning commit `25ef87a` (fixed application `46b138e`). The main history was merged through `89c5e38`; the develop merge preserves both future-idea documentation commits. Archival tags pin pre-promotion main/develop/candidate. Separate hashed archives preserve the old repository/Drive three-language packages and the exact distributed four-language v0.2.1 pair. Legacy Latvian `downloads/` paths stay available to preserve existing links and are explicitly historical. All six archive files and the 79 imported source files verify. No Drive content changed during this step. Next: promote the default configuration and add regression coverage.

### 2026-11-09 · Multilingual main migration — Task 2 verified

Default `build.json` now produces the four-language 0.2.2 technical-review build. Archived v0.2.1 profiles preserve earlier configuration; tests use the ordinary build and a separate three-language loader fixture. The four-language expectation failed before configuration promotion, then passed. Source-adapter/source-audit checks confirm unchanged question IDs, codes and source wording. Dated interface updates were added in all four languages. `SOURCE_LANGS` explicitly identifies the immutable three-language input bank; Ukrainian remains a required active pack in the default config. Default CLI, source tests and six translation-pack tests pass. Next: package generation and compatibility/CI checks.

### 2026-11-09 · Multilingual main migration — Task 3 builder verified

Added one package CLI that uses the normal four-language builder and current guide source, pinned ReportLab and licensed, hashed DejaVu fonts. It emits HTML/PDF, a provenance/checksum manifest and a two-file ZIP; existing destinations are refused. Three CLI tests pass, including two separate builds with byte-identical PDF/HTML/ZIP/manifest and the overwrite guard. PDF invariant mode fixes internal metadata, while ZIP timestamps use the configuration epoch. A separate verifier checks current-source equivalence and file/ZIP hashes. Package source provenance explicitly records dirty source instead of claiming an uncommitted tree is HEAD. Next: commit builder inputs, generate the clean-source reviewer package and check the PDF visually.

### 2026-11-09 · Multilingual main migration — Tasks 3–5 verified

Builder source checkpoint `1b73a45` generated a clean-source 0.2.2 review package. HTML SHA-256 `8e700bf8cf23b689f44a02c7c11e688284bff5d353408c37d33ff92042433cc9`; PDF SHA-256 `adbfe1f41acbdfc7275ae0068afff0379bbd37fa9a3b212d1166966d2e3bade1`. Both are in MH_Public_version with a machine manifest. One-page four-language guide was text-checked and visually reviewed. Immutable source verification and package/source equivalence pass.

All 28 maintained checks pass with explicitly recorded memory-mode Chromium loading, including 5,696 phone layouts, synthetic older-three-language recovery import, Ukrainian feedback round trip and report separation. Six browser scripts no longer need an external adapter: the shared test helper has an explicit mode; CI defaults to real file opening. Main/PR workflows run the maintained suite and build/verify HTML/PDF/ZIP before uploading the multilingual artifact. Source-fidelity tests continue checking the frozen three-language records separately.

README, AGENTS, contributor guidance, architecture, language style, Ukrainian integration status, manifest and current checkpoint now describe one main-based four-language product. FEATURE_DEVELOPMENT documents stable engine/screen/event/report/recovery contracts, additive feature integration and deliberate distribution. Old checkpoint history is retained. No question bank or core answer/navigation/recovery behavior changed. Drive remains v0.2.1 until the verified promotion package is deliberately uploaded. Next: independent review, remote PR checks, merge, Drive readback verification and synchronization handoff.

### 2026-11-09 · Migration final review correction

Independent review found no runtime/source-bank changes or archive problems, but identified a weakness in the new verifier: matching embedded data alone did not prove current JavaScript/CSS or guide content. Reproduced with three failing negative tests (stale runtime, stale PDF, two HTML files). The verifier now compares the full generated HTML and regenerated pinned PDF and requires exactly one of each; all six package tests and the current package check pass. Stale active develop/Latvian-guide instructions in FILE_INDEX and the Ukrainian checkpoint header were corrected. Full suite is rerun before promotion.

### 2026-11-09 · Promotion verification checkpoint

After the final review correction, all 28 maintained scripts pass again; six package tests include the three negative release-gate cases. Package bytes remain unchanged and regenerate from clean source `e2ce2fa86749012e8336eccca9c89898df3df69f`. GitHub's initial main-promotion checks passed with real file opening: Multilingual Questionnaire Checks run 42586109623 and App Component Checks run 42586109371 at head 252e1a7. The reviewed head will receive a final remote check before merge. All archived branch tips are ancestors of the integrated branch; no history was reset. Next: merge checked PR #2 and replace/read back the same Drive file IDs.

### 2026-11-09 · Four-language main migration — DONE

PR #2 merged as `1a68d31f385208263be79de5da8c27e3df90354a`. The merge tree exactly equals checked head `505187b9b127fe375dafab9b3e341cf4d863ac3b`. Final GitHub full/app workflows both passed with real offline file opening (42586610302, 42586610292). Local 28-script suite and 5,696-layout sweep passed; six package tests cover reproducibility and stale-package rejection. All runtime/answer/navigation/recovery/question-bank files remain unchanged from the fixed four-language baseline.

The matching v0.2.2 HTML/PDF replaced the existing Drive files in place. Both downloads match repository bytes: HTML `8e700bf8cf23b689f44a02c7c11e688284bff5d353408c37d33ff92042433cc9`; PDF `adbfe1f41acbdfc7275ae0068afff0379bbd37fa9a3b212d1166966d2e3bade1`. IDs, folder and sharing are unchanged. Readback/provenance evidence is `docs/review/checks/2026-11-09-main-drive-sync.json`. The package source commit remains truthfully recorded as `e2ce2fa86749012e8336eccca9c89898df3df69f`; promotion SHA is recorded separately. PR #1 was closed as superseded, not discarded. Tag `review/v0.2.2` pins the promoted technical-review snapshot; archival tags and exact old packages preserve rollback. No branch deletion or force-push occurred.

Next action: start the next requested feature from main using FEATURE_DEVELOPMENT contracts and the standard four-language check/package commands. Physical-device downloaded-file testing and human language/clinical review remain outstanding; main adoption is not clinical validation.

### 2026-11-09 · Main front page and release policy refreshed

Main already contained the current four-language app, but its front page did not clearly showcase the latest version and RELEASE_POLICY retained pre-CI instructions. README now foregrounds v0.2.2, the four languages, current features/downloads, package manifest, snapshot, main CI badge and a screenshot captured from the checked HTML. Policy now maps the implemented source/runtime/locale/recovery/layout/package gates to their workflows, documents actual single-choice/session saving versus explicit backup download, and separates technical-review distribution from pending human/physical-device/clinical claims. Removed the obsolete CI-not-implemented/import-reconciliation statements. AGENTS now names the four-language reviewer package instead of the historic Latvian release.

Documentation-only: no app, question, guide, build config, current package or Drive file changed. Changed links resolve; screenshot rendering has four locale options and no JavaScript errors; original source integrity and exact current HTML/PDF verification pass. Future reviewer updates must refresh README version/download/feature pointers alongside package metadata. No identical reviewer package was republished.

### 2026-11-09 · TD source link and portfolio polish — IN PROGRESS

Owner authorized completing the two TD items. Preflight against current main `e4c9e88` found no feature/queued-task conflict: the source link is absent from the app About area and current guide, and employer-facing stack/AI-assistance wording is still missing. Work is isolated on `codex/complete-source-link-and-portfolio-td`. Scope: an explicit four-locale About link, a clickable four-locale guide link outside answer reports, truthful README portfolio wording and metadata inspection/edit where supported. Existing references/current distributed package remain unchanged until the new version is verified. TD entries remain pending until merge and reviewer readback verification.

### 2026-11-09 · TD implementation checkpoint — focused checks passed

Both requested link regressions first failed on main (no About link, no PDF annotations), then passed. App About now contains an explicit, localized GitHub link in LV/EN/RU/UK, with a constant destination, a separate tab and no referrer. It is outside question controls and absent from the clinician report/PDF. The guide has four actual PDF URI annotations and technical-review disclaimers, still on one A4 page. Safe Markdown-to-PDF link rendering escapes prose and permits HTTPS links; pypdf is pinned for annotation checks. Question/source/recovery logic is unchanged. UI change notes are updated in all four locales. v0.2.2 exact package is archived before building v0.2.3.

README now describes the actual HTML/CSS/JS, Python/ReportLab, JSON/i18n, Playwright and GitHub Actions stack and the offline/multilingual/recovery problems solved. It identifies Janis Paegle’s product/specification/review/QA/coordination role and AI/Codex implementation assistance without claiming independent code authorship or clinical approval. Repository description/topics were read; authenticated PATCH/PUT attempts both returned HTTP 403 “Resource not accessible by integration.” Metadata remains unchanged; this narrow settings action will stay pending in TD, while completed app/PDF and README work will be removed only after verification/publication.

### 2026-11-09 · TD publication verification checkpoint

All 28 maintained scripts pass for source checkpoint `cd854fa8315443e7fca8c5a86cbd12152b1b9fbc`, including six multilingual browser QA tests, seven package tests, 5,696 phone layouts, old-progress imports and report separation. The v0.2.3 guide was visually reviewed as one A4 page with four clickable repository annotations. Local mode was explicitly memory; remote CI will verify normal file opening. Current package HTML/PDF exact-source verification passes. Evidence: `docs/review/checks/2026-11-09-td-source-links.json`. HTML hash `2ea357d37748529682f4c0a86ce1a618afdb5599d38d84a0fc253f44ecc9aa81`; PDF hash `defc5d5fe6271b98a0c3fe5fd01521b75eaf3d6415237b4ecb47bdf1fcf03627`. TD remains pending until main publication and Drive readback; the denied metadata setting edit will remain as the sole narrow followup.

### 2026-11-09 · TD app/PDF source links and README portfolio — DONE

PR #7 merged as `7684de605c5cbf619cf4ecee05ebfb676a351abd` after both GitHub workflows passed with real offline file opening (42597279496 and 42597279500). Its tree exactly matches checked head `ec4f4b032306a7c532c6142367ce1e66404abc87`. Independent review found no blocking/important issues. Local 28-script suite, six multilingual QA tests and seven package tests pass. The one-page guide has four actual repository URI annotations; the clinician report PDF excludes the source link. App links are localized, deliberate and do not introduce automatic network requests. README technology/problem summary and owner/AI-assisted attribution are complete and verified.

Both existing Drive file IDs were replaced in place with v0.2.3 and downloaded back byte-identical: HTML `2ea357d37748529682f4c0a86ce1a618afdb5599d38d84a0fc253f44ecc9aa81`; PDF `defc5d5fe6271b98a0c3fe5fd01521b75eaf3d6415237b4ecb47bdf1fcf03627`. Parents, sharing and links are unchanged. Exact v0.2.2 files are archived; review/v0.2.3 pins the new snapshot. Source provenance remains cd854fa; merge and CI refs are recorded separately in `docs/review/checks/2026-11-09-td-drive-sync.json`.

Removed the completed source-link and broad README portfolio TD entries. Retained one precise followup: repository About description/topics. Both authenticated settings edits returned HTTP403 “Resource not accessible by integration,” so those settings are unchanged; proposed text/topics and the required owner/settings access are recorded in TD. This limitation is not a failure of app/guide/README verification. Next: owner may change those settings or enable suitable integration access, then verify metadata and remove the last TD item.

### 2026-11-09 · Creator-credit source link — IN PROGRESS

Owner clarified that AI/Codex attribution belongs in GitHub documentation only, not the downloadable app or guide. Current app/guide contain no such disclosure; GitHub README attribution remains intact. The owner explicitly requested the app source link immediately after “made by Janis Paegle,” superseding its former About placement. Work is isolated on a main-based branch. Add a regression for credit placement and absence of AI-disclosure wording in the app/guide, preserve report exclusion, and publish only after package/CI verification. Existing blocked repository-settings TD action is unrelated and unchanged.

### 2026-11-09 · Creator-credit placement — focused verification passed

The new placement regression failed on v0.2.3, then passed after moving the existing link from the About details to a short GitHub anchor immediately after “made by Janis Paegle,” before the year. Localized accessible names, explicit HTTPS navigation, no-referrer and noopener/noreferrer are preserved. All four app UI views and extracted PDF guide text contain no AI/Codex disclosure; the truthful attribution remains only in repository documentation. Seven package and six multilingual QA tests pass, including clinician-PDF exclusion. Companion guide wording/links are unchanged; previous v0.2.3 bytes are archived before v0.2.4 generation.

### 2026-11-09 · Creator-credit publication verification

All 28 maintained scripts pass for clean source `3a8f9227bda6a85b509703c17cf10b1b37de514e`. The app displays “made by Janis Paegle GitHub 2026,” with only GitHub linked immediately after the name and no duplicate About link. Accessible source labels remain localized in all four languages. App UI/catalog scan and extracted guide text/metadata contain no AI/Codex attribution; the repository README retains the accurate AI-assisted implementation section. The guide PDF bytes are unchanged from the previously visually checked v0.2.3 guide. Existing report-PDF exclusion and offline checks pass. Screenshot updated to match visible credit. Evidence: `docs/review/checks/2026-11-09-creator-credit.json`.

New v0.2.4 HTML hash: `8d3dba5b3652b0d137f9c19cbfa30b9aec541dc779a576e243c09c8b89ab0b91`; guide PDF hash remains `defc5d5fe6271b98a0c3fe5fd01521b75eaf3d6415237b4ecb47bdf1fcf03627`. Current Drive remains verified v0.2.3 pending checked merge and readback-verified replacement.

### 2026-11-09 · Creator-credit placement and repository-only attribution — DONE

PR #9 merged as `20b5adb765f8dbe3c949518a7edf9bf736e31ab6` after full/app GitHub checks passed with real offline file opening (42599111309 and 42599111111). Merge tree equals checked head b602d25. All 28 local scripts passed; the placement regression failed before and passes after. Current app credit is “made by Janis Paegle GitHub 2026,” with only GitHub linked immediately after the name. No duplicate About link or clinician-report source link remains. Localized accessible labels and safe external navigation are preserved.

Current app UI and guide PDF text/metadata contain no AI/Codex attribution. Truthful AI-assisted implementation information remains in the repository README only. AGENTS records this owner preference to prevent future accidental product disclosure; frozen questions are unchanged.

Drive HTML replaced in place and PDF versioned name aligned without changing its bytes. Both downloaded files match the checked v0.2.4 package: HTML `8d3dba5b3652b0d137f9c19cbfa30b9aec541dc779a576e243c09c8b89ab0b91`; PDF `defc5d5fe6271b98a0c3fe5fd01521b75eaf3d6415237b4ecb47bdf1fcf03627`. IDs/folder/sharing are unchanged; exact v0.2.3 is archived and review/v0.2.4 pins the new product snapshot. Evidence: `docs/review/checks/2026-11-09-credit-link-drive-sync.json`. Existing permission-blocked repository settings TD item is unchanged.

### 2026-11-09 · Update-note audience policy

Added standing audience/privacy rules to AGENTS and linked them from feature/release instructions. App update notes describe patient/doctor-relevant product changes; repository-only maintenance does not create an app entry or reviewer distribution. Public technical logs must not reproduce private conversations or motives without explicit publication authorization.

Reviewed the embedded update notes in all four locales in the current Drive HTML; no prohibited entries were found. No application, guide, question-bank or package bytes changed, and no in-app entry was added. Work branches from main checkpoint `80b9172ab5ab77ace14a22ed41a0b11a5a741755`. Verification: relative documentation links and `git diff --check` pass; `verify_review_package.py MH_Public_version` confirms exact current-source HTML/PDF and checksums. Downloaded Drive HTML is byte-identical to the repository artifact. Next: merge this documentation change only after its PR checks pass; no Drive update is required.

### 2026-11-09 · Opening-instructions guide — in progress

Simplified the companion PDF source to four-language HTML download/browser-opening instructions only. Removed project links and review-status text from the guide; repository technical-review status remains unchanged. Updated the existing guide-content check and standing guide rule. This guide-only revision preserves application version v0.2.4 and exact HTML bytes, with new package source/checksums identifying the revision. No application update entry is added. Next: verify/render the revised PDF, merge the checked package, then replace and read back the existing Drive PDF.

Source checkpoint `ef965b39f241bc0515dbc505232baf536796e7be` builds from clean source. Seven package tests, complete package/ZIP equivalence, original source-index integrity and whitespace checks pass. The one-page PDF was visually inspected; it has four language headings, opening instructions and no URI annotations. HTML hash is unchanged; PDF is `6b0cfe0f3eaab3ed5360fd665053c2054e586596b6edba527e9595069b1141d4`. Archived the prior pair under `archive/four-language/v0.2.4/`; current repository pair is updated. Drive publication remains pending checked merge/readback.

### 2026-11-09 · Opening-instructions guide — DONE

PR #12 merged as `fd2765b9c844321db81075e75c79e3567404ab9e`; tree matches checked head `a2081b7123d12a19cc60b047f4205173b742775d`. Both GitHub workflows passed (full 42601226659; app 42601226670) with real offline file opening. Replaced only the existing Drive PDF bytes, preserving its ID, name, parent and sharing. Both current Drive downloads exactly match the checked repository pair. Published PDF has one page, four language sections containing opening instructions only and zero links. App HTML and in-app notes remain unchanged. Evidence: `docs/review/checks/2026-11-09-opening-guide-drive-sync.json`. Tag `review/v0.2.4-guide-instructions` preserves this package revision; previous tag/package remain available. No Drive update remains pending.

### 2026-11-09 · Guide privacy and medical purpose — in progress

Added a concise privacy/medical-purpose notice beneath the opening instructions in LV/EN/RU/UK: no data collection/transmission, preparation for a medical visit rather than diagnosis, and interpretation of answers only by a medical professional. Updated the standing guide rule and its existing content check. This is a guide-only revision; questionnaire HTML, version, questions and in-app notes remain unchanged. Next: verify/render the PDF, preserve the previous package, merge checked changes and replace/read back the existing Drive PDF.

Clean source `1c928a49c5f3475bcc04e9e5992b8bf2dd1185b2` builds the updated pair. Seven package tests, complete package/ZIP equivalence and whitespace checks pass. Visually checked the one-page PDF: all four language notices are legible, no links, no project-status or AI attribution. HTML remains byte-identical; new PDF SHA256 `b479f037a089360370aa08544ba35141dd0e39ab2ae1a39e5d8fe43c306a1ec9`. Previous pair archived. Repository pair updated; Drive publication remains pending checked merge/readback.

### 2026-11-09 · Guide privacy and medical purpose — DONE

PR #14 merged as `6819c21b06c0c6307f9191b8f84a706aa6d05fc7`; tree matches checked head `c534254a9d4448fcd9c379f104478df270ef54f6`. Both GitHub workflows passed (full 42602725439; app 42602725470) with real offline file opening. Replaced only the existing Drive PDF bytes and read back both files byte-identical. Published PDF has one page and the requested privacy, non-diagnostic visit-preparation purpose and professional-only interpretation statements in all four languages, with no links. HTML, application version, questions, in-app notes, file IDs, names, parent and sharing remain unchanged. Evidence: `docs/review/checks/2026-11-09-medical-purpose-guide-drive-sync.json`. Snapshot: `review/v0.2.4-guide-medical-purpose`; previous guide/package preserved. No Drive update remains pending.

### 2026-11-09 · Direct README PDF download

The README guide link previously opened GitHub's repository file preview. Changed it to the direct raw-file endpoint and added a short download/PDF-viewer instruction with a mobile-browser fallback. The direct endpoint returned HTTP 200, `application/octet-stream`, a valid PDF header and 49,212 bytes exactly matching the current package (SHA256 `b479f037a089360370aa08544ba35141dd0e39ab2ae1a39e5d8fe43c306a1ec9`). This bypasses the preview; phone-specific link handling remains unverified. Documentation-only branch from main `3b4ac1187cdc09653db22eaa41a534b18d3a453f`; no app, guide, package, in-app note or Drive change. Next: merge after PR checks pass.

### 2026-11-09 · Repository downloads and checkpoint maintenance

Moved the README download/opening steps above the technical overview. Drive is the primary HTML download route; PDF uses the direct file endpoint. Labelled the GitHub HTML link as source and documented browser/PDF-viewer opening, progress-file handling and the actual phone-testing limit. Both raw HTML endpoints returned HTTP 200 and exact artifact bytes with `text/plain`, so they are not presented as a running app.

Preserved the previous working checkpoint byte-for-byte in `docs/history/WORK_CHECKPOINT_2026-11-09_before-download-cleanup.md` and replaced the active file with current product/package pointers, synchronization, applicable evidence, blocker and next action. Added a standing rule against accumulating old release summaries in the active checkpoint; FILE_INDEX points to the archive.

Retried the approved About description/topics via the authenticated API; both still returned HTTP 403 “Resource not accessible by integration.” Current description/topics remain unchanged. TD retains this one blocked item with copy-ready text and manual steps. This documentation-only work branches from `e31cbd9be2841b2dd64a1dd6afbf20af3e90a48c`; app, guide, questions, package, in-app notes and Drive are unchanged. Next: verify links/archive and merge after PR checks pass.

Verification: changed documentation links resolve; current package/source pointers agree; checkpoint shortened from 1,181 to 439 words; archived checkpoint matches the original bytes exactly; `git diff --check` passes. Metadata readback confirms the original description and empty topics remain unchanged. Only Markdown files are changed.

### 2026-11-14 · Feedback email/copy — source candidate

Implemented separate feedback email drafts and a permanent copy/manual-selection fallback in LV/EN/RU/UK. Reuses saved question feedback only; answers, identity, medication and recovery data do not enter the message. Email requires deliberate confirmation and the user sends in their own client. Conservative 1,800-character encoded URL budget falls back without truncation. Isolated UTF-16 surrogates are replaced in the URI only to prevent a restored/truncated emoji from breaking the report. Original report text stays available for copying. Results now links directly to saved feedback. Frozen questions and distributed v0.2.4 files remain unchanged; source candidate is v0.2.5.

Verification so far: 30 maintained scripts passed with explicitly labelled memory loading before the final Unicode fix; its new regression was observed failing and then passing. Final full verification, independent review, PR/file-opening CI and candidate packaging are pending. Managed Chromium file URLs return ERR_BLOCKED_BY_ADMINISTRATOR. No actual email was sent and no physical-phone/email-client compatibility is claimed.

Retried approved About description and topics through authenticated GitHub CLI on 14 November: both still HTTP 403 Resource not accessible by integration. Readback confirms existing description and empty topics; settings task stays pending.

Final local verification: all 30 maintained scripts pass on the v0.2.5 source after the malformed-Unicode fix, browser mode memory (`dist/checks-feedback-reviewed/results.json`). Independent source review found no remaining Critical/Important issues. Deferred minor issues: repeated copying creates additional status messages; positive email-client launch and successful/absent Clipboard API branches have not been exercised. Cancellation, rejected clipboard, full manual selection, long/multiple feedback, all four locales, 390px layout and keyboard Enter were exercised. Actual delivery remains user-controlled and was not tested by sending mail.

Source checkpoint `af67cf0f5bf13b0fd155cd75232d0e99bce0f467` produced a clean (`source_dirty: false`) v0.2.5 candidate under `dist/review-0.2.5-candidate`. HTML/PDF/ZIP current-source equivalence and checksums pass. HTML SHA256 `beb618b17b9d25c5080598aa38d0d8005dfd15fdf10a43f26026defd3232baf7`; unchanged guide PDF SHA256 `b479f037a089360370aa08544ba35141dd0e39ab2ae1a39e5d8fe43c306a1ec9`. Rendered and visually inspected the one-page four-language PDF. Candidate is not distributed: main repository package and Drive pair stay v0.2.4. Next: checked PR/file-opening CI and explicit distribution decision.

## 2026-11-30 — MEMORY-001 STARTED (chat)

Owner approved shared memory upgrade; baseline 05826964c935718f4ddcb9c75e9bf935878b5954. Documentation-only candidate; verified source PR pointers, previous checkpoint retained at exact revision. No questionnaire content, release, data or workflow changes. Tests NOT RUN at start.

### 2026-12-10 · App footer credit — LOCAL VERIFIED (not released)

The app credit uses paegle.dev · 2026. A phone-sized browser verified the link opens separately without a referrer. No publication.
Source-only branding update; no question content, clinical routing, reports or live review package changed.

### 2026-12-10 · App footer browser checks — STARTED

Correct the browser-test selectors and expectations for the draft footer. No runtime, distribution package or release changes in this follow-up.

Focused Chromium test verified all four locales and preserved feedback, recovery, and report behavior; no clinical or routing logic changed. GitHub checks pending; draft only.

### 2026-12-11 — Priority 1 Guided handoff reconciliation (Dot)

STARTED at `c631d7d6bcd3aba9df2ee3da0a5b95dd3e93b650` with owner approval for documentation only. Record the distinct Work/Codex review outcomes at Guided `6705e89070043a4b35c7e4ce66f3cb4b8e2084c2` and keep publication on HOLD. No app, clinical text, distribution or release changes. Pilot/runtime checks were not rerun by this documentation change.

### 2026-12-22 — Guided-only technical review

STARTED from main `033252d124c27b862f87a750bf3d820b5686bdb5` and the separate Guided prototype `6705e89070043a4b35c7e4ce66f3cb4b8e2084c2`. Review conditional follow-ups, access to important questions, support messages, report omissions and four-language wording. Leave the distributed build unchanged.

Guided-only HTML `b19859d4b92747054fe07150fa7c0474c198397c5a849fd4d0ed588e7219d7e5` passed 240 offline Chromium journeys and the 10,000-profile replay with no unexplained omissions. Updated conditional questions, manual help, explicit refusal reporting and four-language copy. [Technical evidence and next review](GUIDED_REVIEW_RECORD.md). No release, live verification or clinical approval.

### 2026-12-22 · Visit preparation v0.2.30

On the guided branch a8b275b, add an alternative age-adapted observation form, keep the short adult flow, and replace the package entry point. The visit tool does not diagnose. New regressions exercise both paths, stale answers, local-only storage, age boundaries and time of an event. Previous distribution metadata is preserved until verified delivery.

### 2026-12-22 · v0.2.30 download verification

Both delivered files match the verified v0.2.30 package from the checked tree `0fd79d0229588ebdfbda6cfbfb35618325d9c303`. The [evidence](review/checks/2026-12-22-visit-preparation-drive-sync.json) records the revisions and both SHA-256 values. The previous pair remains in the archive. Website verification is separate.

### 2026-12-22 · Visit preparation v0.2.31

v0.2.30 was published from `acb4e352419e2d560e3e75c83813cbbf73aaa614` in [Pages run 51084891236](https://github.com/janisp123/mental-health-questionnaire/actions/runs/51084891236). Both forms opened on the public site.

Add a localized dark mode switch beside the language menu on both visit forms. The preference is separate from responses. Offline use stays in memory and printing uses light colours. The dedicated Chromium test covers both forms, all four locales, narrow screens, keyboard activation, persistence, blocked storage and preservation of draft answers.

### 2026-12-22 · v0.2.31 navigation

[PR #117](https://github.com/janisp123/mental-health-questionnaire/pull/117) also adds a one-second auto-continue switch, off by default, and a shortcut below Skip that opens a partial report. The observer route now waits for Continue when automatic advance is off. Users can return to the same question. The language selector has no globe icon. Synthetic Chromium checks cover selection changes, cancellation, multi-select input and early reports on both routes.

### 2026-12-22 · v0.2.31 download verification

Both delivered files match the checked package from tree `cd83a62a626d205b729bbfa287e42875cfe931d5`. The [evidence](review/checks/2026-12-22-visit-dark-mode-drive-sync.json) records the revisions, CI checks and SHA-256 values. The previous pair remains in the archive. Website verification is separate.

### 2026-12-22 · v0.2.32 report options

Both completed and partial reports support opening an email draft with the displayed text and a link to the questionnaire. The user chooses the recipient. The full message remains available to copy if a mail app shortens it. The print option also supports saving as PDF through the device print dialog. The adult form now shows its completed report directly.

### 2026-12-22 · v0.2.32 download verification

Both delivered files match the checked package from tree `8e4de9b1b19c848056017076413ef337e9e24c78`. The [evidence](review/checks/2026-12-22-visit-report-drive-sync.json) records the revisions, CI checks and SHA-256 values. The previous pair remains in the archive. Website verification is separate.

### 2026-12-22 · v0.2.33 private safety reminder

Both forms can show a reminder at completion or early finish. A selected answer can qualify on its own. No scores are added, and there is no interpretation of typed notes. The reminder stays outside the report, email and print output. The adult and observer routes keep their existing questions and follow-ups. The browser checks use synthetic answers and intercept outgoing drafts.

### 2026-12-22 · v0.2.33 download verification

Both delivered files match the checked package from tree `83573f698fa66fb3575cf8cfaccae4097fa72de1`. The [evidence](review/checks/2026-12-22-visit-safety-drive-sync.json) records the revisions, CI checks and SHA-256 values. The previous pair remains in the archive. Website verification is separate.

### 2026-12-23 · VISIT-SAFETY-002 · STARTED

Work (cw) on fix/visit-immediate-reminder from 1071a734edaf63dc36d3cb7d59d8ebb692752cc1. Show the private reminder at selection in both forms. Offer two ways to dismiss it and pause automatic navigation while it is open. Keep today's selected-answer rules, question text, report guidance, privacy and optional drafts unchanged. Check four languages, manual and timed navigation, early finish, edits and new sessions before packaging v0.2.34.

### 2026-12-23 · v0.2.34 immediate safety reminder · In review

VISIT-SAFETY-002 · Work (cw) · 629c54371882bb26d8f018febedb17b7a1bd76d4 recorded the start. The private reminder opens on a qualifying selection. Closing it permits later reminders. Muting lasts only for this questionnaire. Auto-continue waits until dismissal. Existing safety guidance and the report fallback for unseen restored answers remain available. No change to question content, selected-answer rules, saved progress or report delivery. The original build failed the timing check. The updated components passed focused Chromium checks for four languages, early finish, edits, age-specific wording, reload, automatic timing and cancellation. The release package and public website require separate verification.

### 2026-12-23 · v0.2.34 report delivery · In review

VISIT-EXPORT-001 · Work (cw) · fix/visit-answer-exports from eefd90f49cd7529cf48b8dcd331fc4fad8e476bd. [#123](https://github.com/janisp123/mental-health-questionnaire/pull/123) integrated the immediate reminder with four successful checks. The same upcoming package now formats mail, copied text, PDF and print from answered entries. Retain the source, partial status, timing, uncertainty, refusals, free text and answer order. Keep warnings and instructions on screen. Omit empty drafts and remove embedded instructions from selected report labels without changing the question bank. A synthetic browser regression reproduced the former whole-page export. Chromium checks passed in LV, EN, RU and UK, including early reports, print layout, edits, timing, mute and navigation. Distribution still uses v0.2.33 pending the checked combined build.

### 2026-12-23 · v0.2.34 verified review package

VISIT-SAFETY-002 and VISIT-EXPORT-001 · Work (cw). [#123](https://github.com/janisp123/mental-health-questionnaire/pull/123) and [#124](https://github.com/janisp123/mental-health-questionnaire/pull/124) integrated. Main `b61559e6106e770faf757573a82196942fac5c8d` matches tree `143600fb4f268ea6b739b7ae07cf2ce21388306c` of the clean [CI package](https://github.com/janisp123/mental-health-questionnaire/actions/runs/51303653167) at `231a3ce8c8ed8615dd53c4c5eaefc64716260f27`. Both routes give immediate private reminders and concise clinician exports. Synthetic checks covered four languages, early and full reports, email drafts, copy fallback, PDF, edits, reset and timing. Guide unchanged and visually inspected. Archived v0.2.33 unchanged. [Drive checks](review/checks/2026-12-23-visit-immediate-drive-sync.json) confirmed the named v0.2.34 pair, file bytes and unchanged permissions. Website verification belongs to the separate Pages run on the distribution merge. Technical review only.

### 2026-12-23 · Short-form wording, question focus and discovery review

EXTERNAL-FEEDBACK-001 and E4 · Codex · documentation on `docs/visit-review-discovery` from [main a7364a4](https://github.com/janisp123/mental-health-questionnaire/commit/a7364a4fd0a55d366be813d227be34409cf2a636). [Reviewed eleven items](review/VISIT_WORDING_FOCUS.md) in the published v0.2.34 short forms. Offline synthetic Chromium checks passed for heading and dialog focus in LV, EN, RU and UK. Verified [deployment 51307540772](https://github.com/janisp123/mental-health-questionnaire/actions/runs/51307540772), the three HTTPS landing pages and sitemap against the release artifact. [Search evidence](discovery-preview/INDEXING_STATUS.md) records 37 results without a project link. Indexing and generated citations remain unverified. No clinical or human translation sign-off, physical screen-reader test, application change or new distribution. Next review the proposed M23_06 and M23_11 clarifications before editing content.
