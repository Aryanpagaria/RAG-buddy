---
name: tdd-workflow
description: "Test-driven development workflow: write a failing test first, watch it fail, implement the smallest change to green, then refactor with 80%+ coverage across unit, integration, and E2E tests."
origin: ECC (https://github.com/affaan-m/ECC)
license: MIT
compatible_hosts: [opencode, claude-code]
activation: manual or via opencode.json instructions array
---

# Test-Driven Development Workflow (ECC)

Portable skill from ECC (affaan-m/ECC), MIT License. Source:
skills/tdd-workflow/SKILL.md in the ECC repository.

## When to Activate

- Writing new features or functionality
- Fixing bugs or issues
- Refactoring existing code
- Adding API endpoints
- Creating new components
- When told to write failing tests first

## Core Principles

1. **Tests BEFORE code.** Always write tests first, then implement code to make tests pass.
2. **Coverage requirements.** Minimum 80% coverage (unit + integration + E2E). All edge cases covered. Error scenarios tested. Boundary conditions verified.
3. **RED/GREEN/Refactor cycle.** Write a failing test (RED), implement minimal code (GREEN), refactor with tests still green.

## Workflow Steps

### Step 0: Detect the Test Runner
Resolve the project's test runner before starting. Do not assume `npm test`. Inspect `package.json` `scripts.test` and test files to determine the runner (pytest for Python, jest/vitest/bun test for JS/TS).

### Step 1: Write User Journeys
For each feature, write user journeys:
"As a [role], I want to [action], so that [benefit]"

### Step 2: Generate Test Cases
Create comprehensive test cases for each journey, covering happy paths, edge cases, error paths, and boundary conditions.

### Step 3: Run Tests (RED)
Tests must fail before implementation. A test that was only written but not compiled and executed does not count as RED.

### Step 4: Implement Code
Write minimal code to make tests pass.

### Step 5: Run Tests Again (GREEN)
Confirm the previously failing test now passes.

### Step 6: Refactor
Improve code quality while keeping tests green.

### Step 7: Verify Coverage
Run coverage and confirm 80%+ achieved.

### Step 8: Write TDD Evidence Report
Document the source plan, user journeys, task report (validation command, output, guarantee), test specification table, coverage, and known gaps.

## Testing Patterns

### Python (pytest)
```python
import pytest

def test_feature_returns_expected():
    # Arrange
    # Act
    # Assert
    assert result == expected
```

### API Integration Test Pattern
Test HTTP endpoints with the project's test client. Validate status codes, response shapes, and error cases.

## Common Mistakes to Avoid

- Testing implementation details instead of user-visible behavior
- Brittle selectors
- No test isolation (tests depending on each other)
- No test for error paths

---

**Verification**: This skill was fetched from the official ECC repository (https://github.com/affaan-m/ECC, skills/tdd-workflow/SKILL.md). The full ECC skill includes additional patterns (Bun native test, Supabase/Redis/OpenAI mocking, coverage thresholds). Use the portable version above for OpenCode/Paseo; hook-based enforcement (e.g., pre-commit TDD gates) is not available outside Claude Code and is documented as a limitation in SKILLS_REGISTRY.md.
