# Durable owner-approved decisions

Only record explicitly approved decisions, their dates and superseding history; a discussion is not approval.

| ID | Date | Approved by | Decision | Status |
| --- | --- | --- | --- | --- |
| PRO-001 | 2026-11-18 | Owner | Same file locations in every project; `docs/TD_LIST.md` is the only active task list. | Active |
| PRO-002 | 2026-11-18 | Owner | Agent labels: `chat` = regular ChatGPT; `cw` = ChatGPT Work; `codex` = Codex. | Active |
| PRO-003 | 2026-11-18 | Owner | Read current remote TD before project-specific action, use verified PR/handoff procedure and a reusable new-project template. | Active |
| PRO-004 | 2026-11-18 | Owner | Bare “continue” is read-only: inspect/resume-plan/ask approval; “continue and implement” proceeds only within an already approved scope; “check status” stays read-only. | Active |

Current questionnaire-specific product, safety, translation, privacy and publication decisions are retained in `AGENTS.md`, `docs/RELEASE_POLICY.md`, `docs/LANGUAGE_STYLE_GUIDE.md` and other existing documentation. **Do not silently migrate or reinterpret them.** This protocol migration changes no questionnaire behavior.

**MEMORY-001 (Owner, 2026-11-30):** shared Git-first memory, exact repository/ref verification and compact current checkpoint; history retained. Existing medical, privacy, release and approval gates unchanged.
