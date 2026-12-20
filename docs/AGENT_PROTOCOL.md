# Shared AI project protocol — v1.0

MEMORY-001: follow [MEMORY_PROTOCOL.md](MEMORY_PROTOCOL.md) for compact startup and exact repository/ref/PR recovery. Existing preflight requirements remain logical checks, not full historical reads; resume an existing authorized branch. No gate changes.


**Owner-approved 2026-11-18.** This convention governs coordination; project-specific privacy, product and release rules in `AGENTS.md` still apply.

## Fixed paths and one source of truth

- `AGENTS.md`: mandatory project instructions and constraints.
- `docs/TD_LIST.md`: the **only active backlog**; read the version on remote `main`, not an old branch, previous conversation or unmerged PR.
- `docs/WORK_CHECKPOINT.md`: latest verified state, revision, blocker and one next action.
- `docs/CHANGELOG.md`: evidence of verified completed work.
- `docs/DECISIONS.md`: owner-approved durable decisions; preserve superseding history.
- `docs/PROJECT_PLAYBOOK.md`: evidence-based lessons, not another TD list.
- `docs/AGENT_PROTOCOL.md`: this shared protocol.

## Mandatory project preflight for chat, cw and codex

Before **any project-specific action**, including reading task status, modifying TD, making code/docs changes, publishing or delegating:

1. Identify the repository. **Fetch remote `main:docs/TD_LIST.md` first.** If unavailable, report the limitation and do not act from a stale task list.
2. Read the compact AGENTS entry point, current TD entry and checkpoint. Verify current main and overlapping PRs. Retrieve only complete applicable rule sections and their prerequisites and exceptions; skip unrelated history. Hold the affected action if required rules are missing or conflict. A task absent from `main` may be **PENDING PR**; it is not yet recorded.
3. Confirm task ID, dependencies, authorization and conflicts. Adding a task or discussing an idea is **not** authorization to implement it. The owner approves scope and reserved or sensitive actions. A routine merge or deployment already covered by that scope need not be approved again; all exact independent review, required checks, project release controls and explicit holds remain mandatory.
4. For authorized writes, reuse a verified existing task branch when safe; otherwise start from fresh main. Use a small testable scope, a checked PR, and explicit evidence. Do not override branch protection or silently resolve conflicts.
5. After verification, record files, commit/PR, checks (PASS / FAIL / NOT RUN), remaining blockers and one exact next step. Remove completed tasks from TD only after checked integration and remote `main` readback. Distinguish local, pushed, PR, merged and deployed.

For read-only requests, do not open unnecessary branches. If an action is unavailable, state so; never assume another agent executed it.

## Vocabulary and attribution

A verified, correctly addressed handoff may route the next unfinished step without a second prompt only when existing Owner authorization, task, worker, scope and checkpoint still match. It never grants fresh authority, changes a read-only command into execution, or overrides a specific hold or STOP.

- **Owner** = human project owner and final approver.
- **chat** = regular ChatGPT conversation. “I'll ask chat” means this, not CW or Codex.
- **cw** = ChatGPT Work, a distinct agent/workflow.
- **codex** = Codex coding agent.

For new TD items, `Added by` identifies the agent actually saving the entry (`chat`, `cw`, `codex`, or `Owner`). `Requested by: Owner` may be recorded separately. `Implemented by` requires an actual commit and verified work. Keep historical labels unchanged; do not guess who did old work. Assignment is not automatic delegation or background execution.

Keep stable task IDs and record status (TODO / IN_PROGRESS / PARTIAL / BLOCKED / IN_REVIEW / DONE) without rewriting established project-specific statuses. Handoffs include repository, task ID, branch, SHA, changed files, real test results, blockers and one next action. Cross-agent communication is only confirmed when an actual durable file/PR or explicit connector action exists.

Never put private transcripts, health answers, credentials or sensitive personal data into a public repository. Preserve the project's existing safeguards.

## Enforcement and new projects

`python tools/check_project_protocol.py` and GitHub Actions check the required structure and canonical TD location. They **cannot prove** that an agent read or understood the instructions. PRs use the preflight checklist. For future projects, create and use the dedicated GitHub template described in `docs/NEW_PROJECT_SETUP.md`; blank repositories do not inherit these files.
