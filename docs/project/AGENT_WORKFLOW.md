# Paseo Multi-Agent Workflow

## Team
Use exactly five roles:
- Main Agent — Architect, Technical Lead & Orchestrator
- Agent 1 — Platform & Full-Stack Engineer
- Agent 2 — RAG & AI Engineer
- Agent 3 — Security, Privacy & Guardrails Engineer
- Agent 4 — Evaluation, QA & Reliability Engineer

The role instructions are in `agents/`. Configure these roles in Paseo's agent settings using the corresponding Markdown file as each agent's instruction source. Paseo UI/configuration options may differ by version; do not invent unsupported configuration keys or commit machine-specific settings. The Markdown files are the portable source of truth.

## Main Agent startup instruction
Read `PLAN.md`, `agents/MAIN_AGENT.md`, all four specialist files, `docs/project/PHASE_ROADMAP.md`, and the current repository state. Do not code immediately. Report the current phase, architecture understanding, file ownership map, dependencies, risks, and Phase 0 checklist. Wait for human approval.

## Task handoff template
Every task assigned to a specialist must contain:

```text
PHASE / TASK ID:
OBJECTIVE:
WHY THIS MATTERS:
FILES YOU MAY CREATE OR MODIFY:
FILES OUT OF SCOPE:
DEPENDENCIES / CONTRACTS:
ACCEPTANCE CRITERIA:
REQUIRED TESTS:
LEARNING EXPLANATION REQUIRED:
EXPECTED COMPLETION REPORT:
```

## Concurrency policy
- Parallelize only independent tasks with non-overlapping write ownership.
- One agent owns a file group; other agents review it rather than editing it concurrently.
- Agent 3 reviews security-sensitive work before merge.
- Agent 4 defines test/evaluation contracts with Agent 2 before metric instrumentation is finalized.
- Main Agent owns integration, cross-module changes, and conflict resolution.
- If a contract changes, stop dependent tasks, update the contract, and obtain Main Agent approval before resuming.

## Git and review policy
- Use feature branches and small commits.
- Never overwrite uncommitted human changes.
- Never commit `.env`, tokens, credentials, private source files, local databases, raw private prompts, or generated secrets.
- Run formatter, linter, type checker and relevant tests before handoff.
- Main Agent inspects diffs and runs integration tests before merge.
- Do not mark a phase complete until its exit criteria in `PLAN.md` are evidenced and the human owner approves.

## Human learning protocol
For each logical file group, explain purpose, design, important functions/classes/parameters, data flow, failure handling, security implications, test commands, and alternatives. Deliver small coherent changes rather than generating the whole codebase at once.

## Approval gates
Explicit human approval is required before:
- Moving to the next phase.
- Changing locked architecture or dependencies materially.
- Using paid APIs or cloud resources.
- Deploying publicly or exposing private knowledge sources.
- Running destructive migrations/deletions or changing retention policies.
- Weakening a security control.

## Evidence standard
A statement such as "implemented", "secure", "passed", "deployed", or a benchmark score must be backed by an executed command, test artifact, trace, report, or deployment record. Label unverified work as unverified.
