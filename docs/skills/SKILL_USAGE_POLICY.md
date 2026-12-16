# RAG-buddy Skill Usage Policy

Defines when each installed skill is mandatory, which agents must use it, and how activation is verified.

## Mandatory Activation Rules

| Skill | Mandatory when | Required agents | Activation method | Verification |
|-------|---------------|-----------------|-------------------|--------------|
| Ponytail | Every implementation task (writing, fixing, refactoring, reviewing, choosing dependencies) | All four specialist agents + Main Agent | Manual; `full` level by default | Agent reports state "Ponytail applied" and describe the smallest-change choice made |
| ECC tdd-workflow | Implementation and regression testing; any new feature, bug fix, or refactor | Agent 2, Agent 4, Main Agent | Manual; write tests first, RED/GREEN/refactor | Agent shows failing test → passing test; coverage ≥80% |
| ECC verification-loop | Before any phase completion; after significant code changes; before PR | All agents + Main Agent | Manual; six-phase verification | Agent produces VERIFICATION REPORT with PASS/FAIL per phase |
| ECC security-review | Security-sensitive work: authN/authZ, uploads, URL fetching, secrets, citations, cache | Agent 3 (mandatory reviewer); all agents for self-review | Manual checklist | Agent 3 review findings recorded; no unresolved critical/high findings |
| ECC contract-first | API/contract design; any new endpoint or service boundary | Agent 1, Agent 2, Main Agent | Manual; Pydantic v2 schemas before implementation | Schemas exist and are referenced in implementation |
| ECC continuous-learning-v2 | End of every implementation session; every phase | Main Agent (owns docs); all agents contribute | Manual; document in `docs/learning/` and `docs/decisions/` | Learning guide exists per phase; ADRs for decisions |
| Paseo paseo / handoff / advisor / committee | Multi-agent coordination; difficult architecture decisions | Main Agent coordinates | `/paseo-*` commands in Paseo client | Handoff/advisor/committee records exist for coordinated work |

## Skill Selection Principles

1. **Ponytail first.** Always ask: does this need to exist? Is it already in the codebase? Can stdlib or an installed dependency do it? Can it be one line?
2. **ECC for discipline.** TDD, verification, security review, contract-first, and continuous learning are applied throughout development.
3. **Paseo for orchestration.** Agent delegation, handoffs, advisor second opinions, and committee reviews go through Paseo.
4. **No skill collection bloat.** Do not install skills that duplicate ECC/Ponytail/Paseo capability.

## What "Installed and Verified" Means

A skill is marked installed only when:
- Its `SKILL.md` is present at the recorded location in this repository, OR
- It is installed through Paseo's supported `npx skills add` mechanism and the `skills` CLI reports success.

A skill is marked verified only when its content has been compared against the official repository and the activation method has been documented. Hook-based or slash-command features that require Claude Code are documented as limitations, not counted as active.

## Unavailable / Incompatible Skills

The following capabilities are part of ECC/Ponytail but **cannot** be activated in this OpenCode/Paseo environment:

| Capability | Origin | Why unavailable | Portable alternative |
|------------|--------|-----------------|---------------------|
| ECC hook-based enforcement (PreToolUse/PostToolUse) | ECC Claude Code plugin | Requires Claude Code runtime | Manual verification-loop skill |
| ECC custom tools (`run-tests`, `security-audit`, `lint-check`, etc.) | ECC Claude Code plugin | Requires Claude Code runtime | Standard shell commands (pytest, ruff, mypy) |
| ECC slash commands (`/tdd`, `/security`, `/verify`, `/orchestrate`) | ECC Claude Code plugin | Requires Claude Code runtime | Manual skill application + agent instructions |
| ECC checkpoint commit conventions | ECC Claude Code plugin | Requires Claude Code runtime | Conventional commits; agent self-discipline |
| Ponytail `/ponytail-review`, `/ponytail-audit`, `/ponytail-task-to-pr` | Ponytail Claude Code plugin | Requires Claude Code runtime | Manual review using security-review + verification-loop skills |
| Ponytail Claude Code band | Ponytail Claude Code plugin | Requires Claude Code runtime | Agent-reported cost/token tracking |

## Updating This Policy

When a new skill is added or an existing skill's activation changes, update both this file and `docs/skills/SKILLS_REGISTRY.md`, and notify all agents via the Main Agent.
