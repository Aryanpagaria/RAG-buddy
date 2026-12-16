---
name: security-review
description: "Security review checklist and patterns for adding authentication, handling user input, managing secrets, creating API endpoints, or implementing payment and sensitive features."
origin: ECC (https://github.com/affaan-m/ECC)
license: MIT
compatible_hosts: [opencode, claude-code]
activation: manual or via opencode.json instructions array
---

# Security Review Skill (ECC)

Portable skill from ECC (affaan-m/ECC), MIT License. Source:
skills/security-review/SKILL.md in the ECC repository.

## When to Activate

- Implementing authentication or authorization
- Handling user input or file uploads
- Creating new API endpoints
- Working with secrets or credentials
- Storing or transmitting sensitive data
- Integrating third-party APIs

## Security Checklist

### 1. Secrets Management
- No hardcoded API keys, tokens, or passwords
- All secrets in environment variables
- `.env` in `.gitignore`; commit only `.env.example`
- No secrets in git history (rotate if committed)

### 2. Input Validation
- All user inputs validated with schemas (Pydantic v2 for Python)
- File uploads restricted server-side: size, type detected from content (magic bytes), not filename extension or client MIME type
- Whitelist validation (not blacklist)
- Error messages don't leak sensitive info

### 3. SQL Injection Prevention
- All database queries use parameterized queries (SQLAlchemy ORM)
- No string concatenation in SQL

### 4. Authentication & Authorization
- Passwords hashed with Argon2id
- Server-side authorization on every protected endpoint (deny by default)
- Role-based access control; no scattered `if user == ...` checks
- Tokens in httpOnly cookies or secure header-based auth

### 5. XSS Prevention
- User-provided HTML sanitized
- Content Security Policy headers configured
- No unvalidated dynamic content rendering

### 6. CSRF Protection
- CSRF protection on state-changing operations
- Session cookies `SameSite=Lax` or `Strict`
- No state changes on `GET` requests

### 7. Rate Limiting
- Rate limiting on all API endpoints
- Stricter limits on expensive operations

### 8. Sensitive Data Exposure
- No passwords, tokens, or secrets in logs
- Generic error messages for users; detailed errors only in server logs
- No stack traces exposed to users

### 9. Website Ingestion / SSRF
- Only `http` and `https` schemes
- Block localhost, loopback, link-local, private, reserved, internal network destinations
- Resolve DNS and validate resolved IP addresses
- Revalidate redirects and every redirect destination
- Restrict ports; set connection and total timeouts
- Enforce response-size limits; restrict content types
- Record the final canonical URL

### 10. Dependency Security
- `pip audit` / `safety` clean
- Lock file committed; reproducible installs

## Pre-Deployment Security Checklist

- [ ] No hardcoded secrets; all in env vars
- [ ] All user inputs validated
- [ ] All queries parameterized
- [ ] User content sanitized (XSS)
- [ ] CSRF protection enabled
- [ ] Authentication and role checks in place
- [ ] Rate limiting enabled
- [ ] HTTPS enforced in production
- [ ] Security headers configured
- [ ] No sensitive data in logs or errors
- [ ] Dependencies up to date, no known vulnerabilities
- [ ] File uploads validated server-side

---

**Verification**: Fetched from official ECC repository (https://github.com/affaan-m/ECC, skills/security-review/SKILL.md). Hook-based enforcement and the `security-audit` custom tool are Claude Code plugin features not available in OpenCode/Paseo; documented as a limitation in SKILLS_REGISTRY.md.
