---
name: contract-first
description: "Define typed input/output contracts (Pydantic schemas, OpenAPI) before implementing. Every API boundary must have typed request/response schemas."
origin: ECC (https://github.com/affaan-m/ECC)
license: MIT
compatible_hosts: [opencode, claude-code]
activation: manual
---

# Contract-First Skill (ECC)

Portable skill from ECC (affaan-m/ECC), MIT License. Source:
skills/contract-first/SKILL.md in the ECC repository.

## Principle

Define typed input/output contracts before implementing code. Every API boundary must have typed request/response schemas.

## Practice

- Use Pydantic v2 for all request, response, config, and provider contracts in Python.
- Avoid exposing internal database models directly as API response objects.
- Define error response envelopes and HTTP status codes up front.
- Include correlation IDs, user context, and trace metadata in contracts.
- Version contracts; do not break existing consumers without a migration path.

## API Conventions

- Typed request/response schemas for every endpoint.
- Authentication and authorization policy documented per endpoint.
- Input size and format limits defined.
- Error response contract standardized.
- Request/correlation ID on every response.
- Logging policy defined.

---

**Verification**: Fetched from official ECC repository (https://github.com/affaan-m/ECC, skills/contract-first/SKILL.md).
