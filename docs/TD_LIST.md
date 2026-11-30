# TD list — pending tasks for Codex

## Current index — 2026-11-30

- Source: `janisp123/mental-health-questionnaire`, canonical `main` (not develop); website https://janisp123.github.io/mental-health-questionnaire/. Verify hosted and distributed package evidence separately.
- v0.2.19 delivery #74/#76 merged; last checkpoint records verified publication. No current implementation task identified by the prior checkpoint. Open PRs #78 (completion-screen proposal), #47 (symptom audit proposal), #30 (evaluation draft), #81 (command convention), #82 (security tooling) are not integrated; inspect exact scope/authorization before action.
- MEMORY-001 (Owner approved, added by chat; documentation merged; cross-client acceptance pending): compact current checkpoint, exact identity and revisions; [memory protocol](MEMORY_PROTOCOL.md). Read [current checkpoint](WORK_CHECKPOINT.md) before selecting any task. Preserve clinical and privacy safeguards.

## Existing backlog and historical context

**Project protocol v1.0 (2026-11-18):** This file remains the sole active backlog on `main`. Every project-specific agent (`chat`, `cw`, `codex`) checks it first, then `AGENTS.md` and the checkpoint. New `Added by` labels use these exact actor names; historical attributions stay unchanged. Task presence does not authorize implementation.

**Single source of truth:** `docs/TD_LIST.md` on `main`. Add approved tasks here when the project owner asks; Codex may implement them when explicitly instructed. The list is **not** a changelog or a record of completed work.

- Before acting on a task, read `AGENTS.md`, `docs/WORK_CHECKPOINT.md` and relevant project/release rules, and check whether the task is still necessary.
- **Shared-agent handoff:** ChatGPT and Codex must follow the read/PR/merge/readback procedure in `AGENTS.md` → “Shared TD-list handoff.” An unmerged PR is **PENDING PR**, not a completed addition to this list; always verify an update by fetching remote `main` after merge.
- **Conflict check:** Compare each TD request against the current `main` product, active work, other queued tasks, existing changes, safety/privacy rules and release gates. If anything conflicts or could overwrite existing work, **explain the conflict, consequences and safe options to the owner *before implementation***. Do not choose a resolution silently. Leave that task pending until the owner decides.
- If a task is already completed or outdated, do not repeat it; report evidence and clarify whether it should be removed.
- For non-conflicting, authorized work: use a short-lived branch from current `main`, verify changes, and follow the project PR/release workflow. After a task is implemented and verified, remove it from TD and record the result in `docs/CHANGELOG.md`.
- Unapproved possibilities belong only in `docs/FUTURE_IDEAS.md`. TD edits do not by themselves start Codex.
- **Task attribution:** Every newly added TD item must include `Added by: ChatGPT` or `Added by: Codex`, based on who actually saved the entry to the repository. Record `Implemented by: Not yet` until implementation is verified; then use `Implemented by: ChatGPT` or `Implemented by: Codex` only with evidence (such as a commit/PR). If another agent edits or completes a task, preserve its original `Added by` value. Do not retroactively guess attribution for existing items. These fields track verified actions, not intentions or chat-only claims.

## To do

- [ ] **Deferred: optional general-context question.** Consider one optional prompt for experiences or circumstances that existing choices do not let a person explain. No implementation is authorized yet. Assess duplication with existing medicine notes and functional questions, added report length, stable ID/text limits, all active translations, recovery compatibility and blank/skip handling before any later change.

- [ ] **Deferred: make frequency wording more natural while retaining clear numerical meaning.**
  - **Status:** Parked for later review; no questionnaire rewrite, answer-scale redesign or distribution update is authorized by this entry. Other tasks take priority. Coordinate with the existing wording audit rather than repeat it.
  - **Goal:** Let respondents estimate without counting exact days: consider natural frequency labels with short numerical guides, consistent within each kind of scale, and a brief best-estimate reassurance. Preserve a clear place for “once a week, every week”; distinguish regular patterns from symptoms clustered into an episode where clinically relevant.
  - **Starting evidence:** Screenshot question M41_04 uses a 28-day period and ranges 0 / 1–3 / 4–10 / 11–20 / 21–28 days. A read-only v0.2.7 English inventory found 37 questions with those numerical ranges and 201 time fields mentioning 28 days; these are different counts and do not establish that all items should change.
  - **Review first:** Compare adding natural labels to unchanged ranges with redesigning selected ranges. Neither approach or exact new scale is approved. Separate days affected, occurrence counts, intensity, episode duration and lifetime/developmental history. Preserve clinically relevant recall windows; check instrument provenance before changing established wording. Diagnostic duration/frequency criteria are not minimum requirements for deserving help; infrequent safety concerns must not be dismissed. References: [NIMH depression](https://www.nimh.nih.gov/health/publications/depression), [NIMH panic disorder](https://www.nimh.nih.gov/health/publications/panic-disorder-when-fear-overwhelms), [NICE self-harm assessment](https://www.nice.org.uk/guidance/ng225/chapter/Recommendations).
  - **Compatibility and languages:** Evaluate English meanings first, then align any later approved implementation across LV/EN/RU/UK. Preserve question IDs, branching and stored answer meanings. Existing recovery files store choice codes, so changed meanings require explicit version handling rather than silently relabelling older answers. Clinician reports must retain the numerical meaning and recall period.
  - **Later implementation gate:** Return a small, concrete proposal for review before edits. If separately authorized, check representative questions, old/current progress imports, reports, language switching and phone readability before wider rollout; follow normal patch-note, PR and verified distribution rules. Do not change the current app or republish it for this TD addition.

- [ ] **Verify actual search indexing and observe AI discovery of the published questionnaire landing pages.**
  - **Reference:** [Indexing status and owner-account steps](discovery-preview/INDEXING_STATUS.md).
  - **Remaining work:** Establish owner Search Console/Bing access, inspect indexed status/selected canonical for each locale, request indexing/submit sitemap if appropriate, and record actual outcomes. After indexing, observe realistic appointment/depression/anxiety queries in conventional and AI search, with actual links/citations and dates. No account verification, indexing request or real AI recommendation is claimed yet.
  - **Goal and limits:** Help people find a free offline pre-appointment questionnaire; preserve non-diagnostic scope, no tracking/answer collection and one stable Drive-folder download per page. Do not claim clinical validation, professional endorsement, guaranteed indexing, rankings or AI recommendations. Do not change bot/training policy without approval; do not request sign-in secrets or repeat shipped releases for this follow-up.

- [ ] **Review remaining wording and answer-choice proposals.**
  - **Work:** Review the outstanding proposals from the existing wording triage; select only clarifications that materially improve understanding or answer accuracy. Preserve the distinction between episode timing, intensity, frequency and duration. Coordinate with the deferred frequency-wording task.
  - **Before any implementation:** Identify exact question IDs, current wording/choices/recall periods and branch conditions; propose a brief English clarification with rationale, affected languages and practical priority. Check current main against the existing proposals so already-delivered changes are not repeated. Keep active-language meanings aligned and preserve source attribution, IDs, stored answer meanings and saved-progress compatibility.
  - **Approval gate:** Specific question/choice changes still require owner approval. Do not rewrite the bank, repeat the completed triage or publish a distribution update merely because this follow-up remains listed.

- [ ] **Review question-focus accessibility proposal (E4).**
  - **Work:** Evaluate moving keyboard/screen-reader focus to the heading when a new question is displayed, preserving sensible navigation and existing support-message focus. Return a small, concrete proposal with expected benefit and relevant keyboard, screen-reader and phone checks.
  - **Approval gate:** This remains an unimplemented proposal. No runtime change is authorized by this TD entry; preserve answer saving, auto-advance, medication/feedback controls and saved-progress behavior if later approved.
