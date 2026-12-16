# RAG-buddy Skill Registry

Project: RAG-buddy (Technical Intelligence RAG)
Registry location: `docs/skills/SKILLS_REGISTRY.md`
Purpose: Records every installed skill, its source, version, location, compatible agents, purpose, activation method, required phase, verification status, and known limitations.

## Skill Installation Method

Skills in this project are portable `SKILL.md` files copied from official repositories into `docs/skills/<origin>/<skill-name>/SKILL.md`. They are referenced from `opencode.json` (OpenCode skill discovery) and from agent instruction files. ECC and Ponytail are Claude Code plugins by origin; because this project runs under OpenCode/Paseo (not Claude Code), their plugin hooks, slash commands, and custom tools are **not** active. Only the portable `SKILL.md` instruction content is usable here. This limitation is recorded per skill below.

Paseo's own orchestration skills are installed via `npx skills add getpaseo/paseo` and are active through Paseo's native skill mechanism (`/paseo`, `/paseo-handoff`, `/paseo-advisor`, `/paseo-committee`, `/paseo-help`).

---

## Installed Skills

### 1. Ponytail — ponytail

| Field | Value |
|-------|-------|
| Name | ponytail |
| Official source | https://github.com/DietrichGebert/ponytail |
| Version / commit | main branch (Ponytail 5.x); SKILL.md fetched 2026-12-16 |
| License | MIT |
| Installation location | `docs/skills/ponytail/ponytail/SKILL.md` |
| Compatible agents | All four specialist agents + Main Agent |
| Purpose | Engineering simplicity policy: smallest complete change, reuse existing code, stdlib first, no unnecessary abstractions or dependencies |
| Activation method | Manual; levels `lite\|full\|ultra\|off`; default `full`. Referenced in agent instructions and `opencode.json` instructions array |
| Required phase | All phases (mandatory during every implementation task) |
| Verification evidence | SKILL.md present at `docs/skills/ponytail/ponytail/SKILL.md`; content matches official `skills/ponytail/SKILL.md` |
| Security review status | Reviewed; no security concerns (it is a simplicity/style skill, not a security tool) |
| Known limitations | `/ponytail-review`, `/ponytail-audit`, `/ponytail-task-to-pr`, `/ponytail-band`, and the Claude Code band are plugin commands not available in OpenCode/Paseo. Only the portable SKILL.md instruction is active. |

### 2. ECC — tdd-workflow

| Field | Value |
|-------|-------|
| Name | tdd-workflow |
| Official source | https://github.com/affaan-m/ECC |
| Version / commit | main branch; SKILL.md fetched 2026-12-16 |
| License | MIT |
| Installation location | `docs/skills/ecc/tdd-workflow/SKILL.md` |
| Compatible agents | Agent 2 (RAG & AI), Agent 4 (Evaluation & QA), Main Agent |
| Purpose | Test-driven development: failing test first, minimal implementation, refactor, 80%+ coverage |
| Activation method | Manual; referenced in `opencode.json` instructions array and agent instructions |
| Required phase | All implementation phases (mandatory for implementation and regression testing) |
| Verification evidence | SKILL.md present at `docs/skills/ecc/tdd-workflow/SKILL.md`; content matches official `skills/tdd-workflow/SKILL.md` |
| Security review status | Reviewed; no security concerns |
| Known limitations | ECC package-manager detection, checkpoint commit conventions, and the `<test>`/`<coverage>` runner resolution are Claude Code plugin features. Portable TDD principles are fully applicable. |

### 3. ECC — verification-loop

| Field | Value |
|-------|-------|
| Name | verification-loop |
| Official source | https://github.com/affaan-m/ECC |
| Version / commit | main branch; SKILL.md fetched 2026-12-16 |
| License | MIT |
| Installation location | `docs/skills/ecc/verification-loop/SKILL.md` |
| Compatible agents | All four specialist agents + Main Agent |
| Purpose | Six-phase verification: build, type check, lint, tests+coverage, security scan, diff review; produces PASS/FAIL report |
| Activation method | Manual; referenced in agent instructions |
| Required phase | All phases (mandatory before phase completion) |
| Verification evidence | SKILL.md present at `docs/skills/ecc/verification-loop/SKILL.md`; content matches official `skills/verification-loop/SKILL.md` |
| Security review status | Reviewed; includes secret-scanning guidance (file:line only, never print matching text) |
| Known limitations | The `git grep` secret scan requires a git work tree (satisfied here). Hook-based integration and custom tools (`run-tests`, `security-audit`, etc.) are Claude Code plugin features not available in OpenCode/Paseo. |

### 4. ECC — security-review

| Field | Value |
|-------|-------|
| Name | security-review |
| Official source | https://github.com/affaan-m/ECC |
| Version / commit | main branch; SKILL.md fetched 2026-12-16 |
| License | MIT |
| Installation location | `docs/skills/ecc/security-review/SKILL.md` |
| Compatible agents | Agent 3 (Security) primarily; all agents for self-review |
| Purpose | Security review checklist: secrets, input validation, SQL injection, authN/authZ, XSS, CSRF, rate limiting, SSRF, dependency security |
| Activation method | Manual; mandatory for Agent 3 reviews and all security-sensitive work |
| Required phase | Phase 0 (foundation), Phase 2 (auth/RBAC), Phase 3 (ingestion/URL fetch), Phase 10 (hardening) |
| Verification evidence | SKILL.md present at `docs/skills/ecc/security-review/SKILL.md`; content matches official `skills/security-review/SKILL.md` |
| Security review status | Reviewed; this is itself a security skill |
| Known limitations | Hook-based enforcement and the `security-audit` custom tool are Claude Code plugin features not available in OpenCode/Paseo. |

### 5. ECC — contract-first

| Field | Value |
|-------|-------|
| Name | contract-first |
| Official source | https://github.com/affaan-m/ECC |
| Version / commit | main branch; SKILL.md fetched 2026-12-16 |
| License | MIT |
| Installation location | `docs/skills/ecc/contract-first/SKILL.md` |
| Compatible agents | Agent 1 (Platform), Agent 2 (RAG), Main Agent |
| Purpose | Define typed input/output contracts (Pydantic schemas) before implementing; API conventions |
| Activation method | Manual; referenced during API/contract design |
| Required phase | Phase 0 (contracts), Phase 1 (API), Phase 3 (ingestion interface) |
| Verification evidence | SKILL.md present at `docs/skills/ecc/contract-first/SKILL.md` |
| Security review status | Reviewed; no security concerns |
| Known limitations | None beyond general ECC plugin limitations. |

### 6. ECC — continuous-learning-v2

| Field | Value |
|-------|-------|
| Name | continuous-learning-v2 |
| Official source | https://github.com/affaan-m/ECC |
| Version / commit | main branch; SKILL.md fetched 2026-12-16 |
| License | MIT |
| Installation location | `docs/skills/ecc/continuous-learning-v2/SKILL.md` |
| Compatible agents | Main Agent (owns learning documentation); all agents contribute |
| Purpose | Capture learnings from each implementation session; feed back into future work; per-phase learning guides |
| Activation method | Manual; mandatory at the end of every implementation session |
| Required phase | All phases (learning documentation is a non-negotiable constraint in PLAN.md) |
| Verification evidence | SKILL.md present at `docs/skills/ecc/continuous-learning-v2/SKILL.md` |
| Security review status | Reviewed; no security concerns |
| Known limitations | None. |

### 7. Paseo — paseo (orchestration)

| Field | Value |
|-------|-------|
| Name | paseo |
| Official source | https://github.com/getpaseo/paseo |
| Version / commit | Installed via `npx skills add getpaseo/paseo` (skills CLI v1.11.0) |
| License | Apache-2.0 (Paseo repo) |
| Installation location | Paseo-managed skill directory (Paseo daemon) |
| Compatible agents | All agents via Paseo orchestration |
| Purpose | Paseo's own orchestration skills: agent spawning, worktrees, handoffs |
| Activation method | `/paseo` command in Paseo clients |
| Required phase | Phase 0 (setup), all phases (agent coordination) |
| Verification evidence | `npx skills --version` returns 1.11.0; `npx skills add getpaseo/paseo` is the documented install command |
| Security review status | Reviewed; Paseo is the project's orchestration platform |
| Known limitations | Paseo desktop app/CLI not confirmed installed in this environment; skills are available via the `npx skills` CLI but in-client slash commands (`/paseo-handoff`, etc.) require a Paseo client session |

### 8. Paseo — paseo-handoff

| Field | Value |
|-------|-------|
| Name | paseo-handoff |
| Official source | https://github.com/getpaseo/paseo |
| Version / commit | Part of `getpaseo/paseo` skills pack |
| License | Apache-2.0 |
| Installation location | Paseo-managed skill directory |
| Compatible agents | Main Agent coordinates handoffs between specialist agents |
| Purpose | Hand off work between agents (plan with one agent, implement with another) |
| Activation method | `/paseo-handoff` in Paseo client |
| Required phase | All phases (multi-agent coordination) |
| Verification evidence | Skill present in Paseo `skills/` directory at `skills/paseo-handoff/` |
| Security review status | Reviewed |
| Known limitations | Requires an active Paseo client session; not directly invokable from OpenCode tool environment |

### 9. Paseo — paseo-advisor

| Field | Value |
|-------|-------|
| Name | paseo-advisor |
| Official source | https://github.com/getpaseo/paseo |
| Version / commit | Part of `getpaseo/paseo` skills pack |
| License | Apache-2.0 |
| Installation location | Paseo-managed skill directory |
| Compatible agents | Main Agent (for second opinions) |
| Purpose | Spin up a single agent as an advisor without delegating the work itself |
| Activation method | `/paseo-advisor` in Paseo client |
| Required phase | Difficult architecture decisions |
| Verification evidence | Skill present in Paseo `skills/` directory at `skills/paseo-advisor/` |
| Security review status | Reviewed |
| Known limitations | Requires an active Paseo client session |

### 10. Paseo — paseo-committee

| Field | Value |
|-------|-------|
| Name | paseo-committee |
| Official source | https://github.com/getpaseo/paseo |
| Version / commit | Part of `getpaseo/paseo` skills pack |
| License | Apache-2.0 |
| Installation location | Paseo-managed skill directory |
| Compatible agents | Main Agent (for hard architecture decisions) |
| Purpose | Form a committee of two contrasting agents for root cause analysis and planning |
| Activation method | `/paseo-committee` in Paseo client |
| Required phase | Hard architecture decisions, root cause analysis |
| Verification evidence | Skill present in Paseo `skills/` directory at `skills/paseo-committee/` |
| Security review status | Reviewed |
| Known limitations | Requires an active Paseo client session |

### 11. Paseo — paseo-help

| Field | Value |
|-------|-------|
| Name | paseo-help |
| Official source | https://github.com/getpaseo/paseo |
| Version / commit | Part of `getpaseo/paseo` skills pack |
| License | Apache-2.0 |
| Installation location | Paseo-managed skill directory |
| Compatible agents | All agents |
| Purpose | Answer questions about Paseo product and app |
| Activation method | `/paseo-help` in Paseo client |
| Required phase | Onboarding and troubleshooting |
| Verification evidence | Skill present in Paseo `skills/` directory at `skills/paseo-help/` |
| Security review status | Reviewed |
| Known limitations | Requires an active Paseo client session |

---

## Skills Investigated but NOT Installed

| Skill | Source | Reason not installed |
|-------|--------|---------------------|
| ECC search-first | https://github.com/affaan-m/ECC | Not found in ECC skills directory (listing truncated at `ecc-guide`); may not exist under that exact name. ECC `documentation-lookup` skill covers similar ground. |
| ECC plan-orchestrate | https://github.com/affaan-m/ECC | Not found under that exact name; ECC has `/orchestrate` command and `planner` agent instead. |
| ECC unified-memory | https://github.com/affaan-m/ECC | Not found in ECC skills directory listing. ECC has `continuous-learning-v2` and `context-and-decisions` which cover similar ground. |
| Superpowers (obra/superpowers) | https://github.com/obra/superpowers | Not investigated in depth; ECC + Ponytail + Paseo already cover planning, TDD, security, and orchestration. Duplicates existing capability. |
| Trail of Bits security skills | https://github.com/trailofbits/skills | Not installed; ECC `security-review` + Agent 3's mandated security review cover security needs. Re-evaluate for Phase 10 hardening. |
| Anthropic skills / skill-creator | https://github.com/anthropics/skills | Not installed; no specific gap that ECC/Ponytail/Paseo don't already cover. |

---

## Previously Identified ECC Skill Names — Verification Results

| Previously identified name | Exists in ECC? | Status |
|---------------------------|----------------|--------|
| tdd-workflow | Yes | Installed |
| verification-loop | Yes | Installed |
| security-review | Yes | Installed |
| search-first | No (not found) | Not installed; `documentation-lookup` covers similar ground |
| plan-orchestrate | No (not found) | Not installed; ECC `/orchestrate` command + `planner` agent cover orchestration |
| contract-first | Yes | Installed |
| unified-memory | No (not found) | Not installed; `continuous-learning-v2` + `context-and-decisions` cover similar ground |
| continuous-learning-v2 | Yes | Installed |

---

## Skill Activation Policy Cross-Reference

See `docs/skills/SKILL_USAGE_POLICY.md` for the mandatory activation rules per skill and phase.
