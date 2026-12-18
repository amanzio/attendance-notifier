# Agent instructions — attandance-notifer

## Scope and sources
Educational four-developer project. Read the assigned mission and only the relevant documents under `docs/`. Functional priority: `docs/USER-STORIES.md` + validated `docs/BUSINESS-RULES.md` > mockup > suggestions. Do not silently invent rules. Respect KISS, YAGNI, SoC, and pragmatic DRY.

## ABSOLUTE SECRET HANDLING RULES
- **NEVER open, read, print, search, grep, cat, type, summarize, copy, transmit or index any `.env` file or file containing real secrets.** This includes `.env`, `.env.*` (except explicitly non-secret `.env.example`), credential stores, API tokens, private keys, SSH keys, password dumps and DB dumps containing real data.
- **NEVER read secret values from process environment** (`printenv`, `env`, `echo $TOKEN`, etc.) or from program output. Never expose them in logs, screenshots, test reports, commits, chat prompts or tool calls.
- **Do not use broad file-search, glob, archiving or code-analysis commands that could ingest secret files.** Scope searches to tracked source/docs and approved paths; use excludes.
- `.env.example` may contain **variable names and synthetic placeholders only**; never copy values from an existing `.env`.
- Runtime libraries MAY obtain configuration from environment variables as required; that is not permission for an AI agent to inspect the values. Humans provision local secrets.
- If a task cannot proceed without a secret, stop that subtask and request a safe human-provided mechanism **without asking for the secret's value**.
- Never attempt to circumvent these restrictions.

## Engineering workflow
1. Inspect assigned User Stories, validated rules, contracts and relevant skills (`docs/SKILLS.md`).
2. Check dependency boundaries and the files owned by the assigned lot.
3. Implement the smallest functional slice; no Docker, CI, microservices, Redis, WebSockets or NgRx unless explicitly approved.
4. Add and run relevant automated tests locally; record exact commands/results.
5. Report changed files, tests, limitations and open decisions. Never claim unrun tests passed.

## Collaboration
- Branch per lot; Conventional Commits; PR review before merging.
- Shared ORM, API DTOs, session status, notification contracts and design tokens need coordination.
- Never force-push shared branches, alter another owner's files silently, or auto-merge.
- Do not prematurely build generic repositories, interfaces or state frameworks.
- Use English names in code and French interface/business documentation.

## Instruction inheritance
Read the nested `backend/AGENTS.md`, `frontend/AGENTS.md` and `tests/AGENTS.md` for the relevant scope. The root secret rules apply everywhere and cannot be weakened by subordinate documents.

## Short exercise workflow (all lots)
Prioritize KISS, YAGNI and the existing foundation over optional quality work.
Read only necessary files and skills. No additional audits, unrelated refactors,
unnecessary external research, infrastructure, subagents or unsolicited docs.
Proceed autonomously for routine actions. Run only essential targeted tests
and one final integration check. Avoid repeating completed checks, exhaustive
or performance suites, temporary PostgreSQL clusters and rollback tests.
Preserve existing tests. Stop once the requested features work.
Security, secret handling and authorization rules always apply.
