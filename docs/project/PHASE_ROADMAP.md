# Technical Intelligence RAG — Phase Roadmap & Timeline

This roadmap follows `PLAN.md` phases 0–13. It is an execution guide, not permission to skip gates. The estimates assume approximately 12 focused hours per week, a constrained Windows i3 / 8 GB development machine, free-tier-first services, and incremental learning/review. Calendar time is indicative; actual duration depends on provider access, integration issues and test results.

## Proposed timeline

| Phase | Scope | Estimate | Main exit evidence |
|---|---|---:|---|
| 0 | Architecture freeze, tool/provider verification, ADRs, contracts, environment preflight | 3–5 days | Approved ADRs, verified local prerequisites, agent ownership map |
| 1 | Repository foundation, backend/frontend skeleton, Docker Compose, CI | 1 week | Clean startup, health checks, migrations, CI green |
| 2 | Authentication, three roles, source grants, server-side RBAC, audit foundation | 1 week | Positive and negative authorization tests pass |
| 3 | Document/URL ingestion, parsing, chunking, provenance, source lifecycle | 1 week | Repeatable ingestion, update/delete tests, safe URL fetching |
| 4 | Embeddings, pgvector, full-text search, baseline top-k retrieval | 1 week | Labelled retrieval baseline and trace artifacts |
| 5 | Hybrid search, query processing, reranking experiments, context builder | 1 week | Controlled comparison showing quality/latency trade-offs |
| 6 | Grounded generation, citations, answer modes, abstention | 1 week | End-to-end technical answers with validated citations |
| 7 | Runtime orchestrator and retrieval/analysis/response agents | 4–6 days | Bounded agent workflow, traces, tests, baseline comparison |
| 8 | Exact and semantic cache, scoped keys, invalidation | 4–6 days | Cache benchmarks and cross-user isolation tests |
| 9 | Separate evaluation module and benchmark CLI | 1–1.5 weeks | Reproducible retrieval and answer reports |
| 10 | Security hardening and adversarial validation | 1 week | Security report; no unresolved critical/high findings |
| 11 | Observability, performance, failure injection and reliability | 4–6 days | P50/P95 report, traces, failure/recovery evidence |
| 12 | Docker release and cost-reviewed AWS deployment | 1 week | Reproducible Docker run; AWS only with approved cost plan |
| 13 | Final benchmarks, documentation, demo and resume evidence | 4–6 days | Reproducible final report, demo, evidence-backed resume bullets |

**Expected overall duration: approximately 12–15 weeks** at the stated part-time pace, allowing for learning, review, rework and external-provider constraints. This is a planning estimate, not a guarantee. Keep AWS deployment optional until pricing and free-tier eligibility are verified.

## Phase execution rules

### Before every phase
1. Main Agent restates the phase goal and exit criteria from `PLAN.md`.
2. Main Agent identifies dependencies and exact file ownership.
3. Specialists read relevant existing code and contracts.
4. Main Agent issues small tasks using `AGENT_WORKFLOW.md`.
5. Human owner approves the phase scope.

### During every phase
1. Implement one logical file group at a time.
2. Explain each file and important function before moving to the next group.
3. Add tests with the implementation, not at the end only.
4. Run focused checks after each group.
5. Security Engineer reviews security-sensitive changes.
6. Evaluation/QA Engineer records reproducible evidence where applicable.
7. Main Agent integrates and checks for regressions.

### At every phase exit
- Deliverables exist and are documented.
- Acceptance criteria are demonstrated with actual test/run evidence.
- Known failures and limitations are recorded.
- Security review is complete for affected trust boundaries.
- Main Agent presents a phase report.
- Human owner explicitly approves the next phase.

## Suggested weekly cadence

| Session | Activity |
|---|---|
| 1 | Review phase goal, architecture and task breakdown; learn relevant concepts |
| 2 | Implement first small file group with the owning agent |
| 3 | Implement next file group; inspect code and data flow |
| 4 | Tests, debugging, security/QA review and documentation |
| 5 | Integration, demo, phase report and human approval |

Use this cadence flexibly; do not force five sessions if a phase needs more validation.

## Milestones for portfolio evidence

- **M1 — Secure foundation:** reproducible app startup, authentication, RBAC and negative authorization tests.
- **M2 — Retrieval baseline:** versioned corpus, labelled query set, Precision@K, Recall@K, MRR and nDCG@K.
- **M3 — Technical intelligence:** comparisons, structured extraction, gap analysis and recommendations with validated citations.
- **M4 — Quality evidence:** faithfulness, answer relevance, context precision/recall, citation and abstention evaluation.
- **M5 — Efficiency and reliability:** exact/semantic cache hit and false-hit rates, P50/P95 latency, token/cost estimates, failure tests.
- **M6 — Release evidence:** security report, reproducible Docker setup, cost-reviewed AWS deployment if approved, final benchmark report.

Only publish measured values with run IDs, dataset version, configuration, sample count and environment. Do not turn target metrics into claimed results.
