---
name: verification-loop
description: "Run a six-phase verification of completed work — build, type check, lint, tests with coverage, security scan, and diff review — then produce a PASS/FAIL verification report."
origin: ECC (https://github.com/affaan-m/ECC)
license: MIT
compatible_hosts: [opencode, claude-code]
activation: manual
---

# Verification Loop Skill (ECC)

Portable skill from ECC (affaan-m/ECC), MIT License. Source:
skills/verification-loop/SKILL.md in the ECC repository.

## When to Use

- After completing a feature or significant code change
- Before creating a PR
- After refactoring
- When quality gates must pass

## Verification Phases

### Phase 1: Build Verification
Verify the project builds/lints without errors.

### Phase 2: Type Check
Run the project's type checker (mypy/pyright for Python; tsc for TypeScript). Report all type errors.

### Phase 3: Lint Check
Run the project's linter (ruff for Python; eslint for TypeScript). Report warnings and errors.

### Phase 4: Test Suite
Run tests against local or dedicated test resources only. Never run against shared or production databases/APIs. Report:
- Total tests, passed, failed
- Coverage % (target 80% minimum)

### Phase 5: Security Scan
Scan tracked and untracked files for secrets (API keys, private keys, tokens). Print file names and line numbers only, never matching text. Use `git grep` or a dedicated scanner (gitleaks, trufflehog).

### Phase 6: Diff Review
Review changed files for unintended changes, missing error handling, and edge cases.

## Output Format

```
VERIFICATION REPORT
==================

Build:     [PASS/FAIL]
Types:     [PASS/FAIL] (X errors)
Lint:      [PASS/FAIL] (X warnings)
Tests:     [PASS/FAIL] (X/Y passed, Z% coverage)
Security:  [PASS/FAIL] (X issues)
Diff:      [X files changed]

Overall:   [READY/NOT READY] for PR
Target:    [VERIFIED/FAILED/NOT PERFORMED/NOT APPLICABLE]
```

---

**Verification**: Fetched from official ECC repository (https://github.com/affaan-m/ECC, skills/verification-loop/SKILL.md). Hook-based integration and the `git grep` secret scan require a git work tree; available in this project since git is initialized.
