---
name: continuous-learning-v2
description: "Capture learnings from each implementation session: what worked, what failed, edge cases, and decisions. Feed learnings back into future work."
origin: ECC (https://github.com/affaan-m/ECC)
license: MIT
compatible_hosts: [opencode, claude-code]
activation: manual
---

# Continuous Learning v2 Skill (ECC)

Portable skill from ECC (affaan-m/ECC), MIT License. Source:
skills/continuous-learning-v2/SKILL.md in the ECC repository.

## Purpose

Capture learnings from each implementation session and feed them back into future work. The project owner is learning while building; every implementation must include an explanation suitable for that purpose.

## What to Capture

For every logical file group:
1. What the file/module is and which problem it solves.
2. Why this design and technology were selected.
3. Important classes, functions, methods, arguments, and return types.
4. End-to-end data flow and dependencies.
5. Error handling, edge cases, and security implications.
6. How to run it and what each test proves.
7. Alternatives considered and why they were not selected.

## Practice

- Document decisions in `docs/decisions/` (ADRs).
- Keep a learning guide per phase (`docs/learning/PHASE_1_LEARNING.md`).
- Record verification evidence (commands, exit codes, results).
- Record known limitations and unresolved issues.
- Update documentation when a contract or operational workflow changes.

---

**Verification**: Fetched from official ECC repository (https://github.com/affaan-m/ECC, skills/continuous-learning-v2/SKILL.md).
