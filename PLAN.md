# Production RAG --- Master Project Plan

**Document:** `PLAN.md`\
**Status:** Architecture and planning baseline\
**Purpose:** Authoritative project brief for Paseo, its multi-agent
development team, and human contributors\
**Implementation status:** Not started\
**Primary outcome:** A secure, technically useful RAG application with
reproducible evaluation evidence

------------------------------------------------------------------------

## 1. Project identity

### 1.1 Working title

**Technical Intelligence RAG**

The final repository and product name can be selected before
implementation. Until then, use `technical-intelligence-rag` as the
repository/project identifier.

### 1.2 One-sentence definition

A secure, multi-user technical intelligence application that ingests
documents and websites, retrieves and ranks evidence, analyzes technical
information, and produces detailed, cited answers, comparisons, reports,
and evidence-backed recommendations---with a separate, reproducible
evaluation module for measuring the quality of the RAG pipeline.

### 1.3 What this project is---and is not

This is not a basic PDF chatbot, document summarizer, generic chat
wrapper, autonomous coding agent, or a collection of fashionable
technologies.

It is an engineering-focused knowledge and analysis system for questions
involving:

-   Software architecture and system design.
-   API documentation and integration behaviour.
-   Technical specifications and requirements.
-   Engineering trade-offs and technology comparisons.
-   Architecture and implementation decision records.
-   Documentation across multiple sources and versions.
-   Risks, constraints, inconsistencies, and missing evidence.
-   Technical recommendations with explicit evidence and uncertainty.

The application must retrieve evidence from the configured knowledge
sources and explain how that evidence supports its conclusions. It must
not invent facts, imply that it inspected a source it did not ingest, or
make unsupported high-impact decisions.

### 1.4 Primary users and access model

The demonstration is intentionally limited to **three named application
accounts**. It is not a public self-service SaaS product.

Implement configurable user records and roles, with three seeded
demonstration identities:

  -----------------------------------------------------------------------
  Demonstration identity  Role                    Intended permissions
  ----------------------- ----------------------- -----------------------
  User A                  Administrator           Manage users and roles,
                                                  ingest and manage all
                                                  approved sources,
                                                  manage permissions,
                                                  inspect audit events,
                                                  run evaluations

  User B                  Engineer                Ingest and manage
                                                  sources they own or are
                                                  granted access to;
                                                  query authorized
                                                  sources; inspect their
                                                  own sessions

  User C                  Reader / Reviewer       Query only explicitly
                                                  authorized sources;
                                                  view citations and
                                                  reports; no source
                                                  administration
  -----------------------------------------------------------------------

The exact demonstration usernames and passwords must be configured
securely during setup. Do not commit real credentials. Seed accounts
must require password changes or use generated development-only
credentials.

The application must enforce authorization on the server for every
relevant operation. Hiding a UI control is not authorization.

The three-account limit is a product/demo constraint, not permission to
hard-code identity checks throughout the codebase. Use a maintainable
user/role/permission model that can support additional users later
without turning the initial project into a multi-tenant SaaS platform.

**Explicitly out of scope for the initial release:** organization
provisioning, billing, public signup, enterprise SSO, complex tenant
administration, and a large-scale SaaS control plane.

------------------------------------------------------------------------

## 2. Product goals and success criteria

### 2.1 Product goals

1.  Answer meaningful technical questions across multiple ingested
    documents and websites.
2.  Support detailed, structured, comparative, and evidence-backed
    outputs.
3.  Retrieve relevant evidence with a measurable retrieval pipeline.
4.  Prevent users from retrieving sources or cached answers they are not
    authorized to access.
5.  Make every important answer traceable to source references and
    retrieved evidence.
6.  Abstain or request clarification when evidence is insufficient.
7.  Support controlled ingestion, re-indexing, source updates, and
    deletion.
8.  Expose a practical evaluation runner that can benchmark the RAG
    application independently of normal chat usage.
9.  Produce reproducible results suitable for technical documentation
    and a resume.
10. Run reproducibly in Docker and have a carefully cost-controlled AWS
    deployment path.

### 2.2 Non-functional goals

-   Correctness and evidence traceability over fluent but unsupported
    answers.
-   Security by design, with deny-by-default access.
-   Deterministic behaviour where practical.
-   Clear error handling, timeouts, retries, and failure reporting.
-   Observable ingestion, retrieval, generation, and evaluation stages.
-   Versioned configuration for embedding models, prompts, chunking, and
    retrieval.
-   No requirement to run an LLM locally.
-   Low memory and CPU requirements for the developer's Windows i3 / 8
    GB machine.
-   Hosted APIs must be configurable; the application must not depend on
    one provider-specific SDK throughout its core logic.

### 2.3 Measurable project outcomes

Do not invent or pre-fill benchmark scores. Establish a baseline, run
controlled experiments, save raw results, and report actual values.

The final project evidence should include:

-   Retrieval quality by configuration.
-   Generation quality by configuration.
-   Citation and abstention quality.
-   Security test outcomes.
-   P50 and P95 latency.
-   Token usage and estimated cost per request.
-   Exact-cache and semantic-cache hit rates.
-   Failure and regression results.
-   Reproducible commands, configuration, dataset versions, and run
    identifiers.

------------------------------------------------------------------------

## 3. User experience and core workflows

### 3.1 Main workflow

1.  A user signs in.
2.  The server resolves the user's role and effective permissions.
3.  The user submits a technical question and optionally selects
    authorized knowledge sources.
4.  The request is validated and classified by the orchestrator.
5.  The orchestrator chooses an appropriate workflow.
6.  The retrieval component searches only sources the user is allowed to
    access.
7.  The system ranks and selects evidence.
8.  The analysis component performs the requested comparison,
    extraction, synthesis, or technical reasoning.
9.  The response component generates the requested format with citations
    and uncertainty.
10. The server validates the response and citation references.
11. The application returns the answer and records safe operational
    metadata.
12. The user can inspect cited sources and provide feedback.

### 3.2 Supported answer modes

The application should offer a small set of explicit output modes rather
than an unrestricted collection of arbitrary agent behaviours:

-   **Technical answer:** detailed explanation with evidence and source
    references.
-   **Comparison:** compare technologies, APIs, architectures, versions,
    or proposals using consistent dimensions.
-   **Extraction:** return requested fields or requirements in a
    structured format.
-   **Technical report:** produce an organized report with findings,
    evidence, risks, assumptions, and open questions.
-   **Evidence search:** locate and present supporting passages without
    forcing a speculative conclusion.
-   **Recommendation:** present options, trade-offs, evidence,
    assumptions, confidence/uncertainty, and conditions under which the
    recommendation changes.
-   **Gap analysis:** identify unanswered questions, missing
    requirements, conflicting statements, and evidence gaps.

Recommendations are decision support, not autonomous authority. The
application must distinguish source facts from inference and
recommendation. It must not execute consequential actions.

### 3.3 Example queries used for acceptance testing

-   "Compare the authentication approaches described in these two
    architecture documents. Include trade-offs and citations."
-   "Extract every stated API rate limit, timeout, retry policy, and
    error response from the approved documentation."
-   "Identify differences between version 1 and version 2 of this
    technical specification."
-   "What evidence supports choosing PostgreSQL over the alternative
    described in the proposal?"
-   "Find all security requirements related to secrets, authorization,
    and audit logging."
-   "Produce a table of service dependencies, owners, failure modes, and
    documented mitigations."
-   "What information is missing before we can make this architecture
    decision?"
-   "Answer only from the sources I am authorized to access. If the
    evidence is insufficient, say so."

------------------------------------------------------------------------

## 4. System architecture

### 4.1 Logical architecture

``` text
                    Web UI
                      |
                FastAPI Backend
                      |
           Authentication / Authorization
                      |
             Request Orchestrator
                      |
          Intent and Output Planning
                      |
       +--------------+----------------+
       |              |                |
 Retrieval Agent  Analysis Agent  Response Agent
       |              |                |
       +--------------+----------------+
                      |
             Retrieval Pipeline
                      |
       +--------------+----------------------+
       |              |           |          |
   Query Prep     Cache Check   Hybrid     Permission
                                Retrieval    Filters
                                  |
                             Reranking
                                  |
                           Context Builder
                                  |
                          Hosted LLM Provider
                                  |
                       Output / Citation Validator
                                  |
                 Response + Safe Telemetry + Audit
```

Knowledge ingestion is a separate pipeline:

``` text
Upload / Website URL
        |
Input Validation and Source Policy
        |
Document Fetching / Parsing
        |
Cleaning and Metadata Extraction
        |
Chunking and Chunk Metadata
        |
Embedding Provider
        |
PostgreSQL + pgvector + Full-Text Index
        |
Index Status and Source Version
```

Evaluation is a separate execution path:

``` text
Evaluation CLI / Evaluation API
        |
Dataset and Run Configuration
        |
RAG Application Interface
        |
Retrieval and Generation Test Cases
        |
Metric Calculation / LLM-as-Judge
        |
Raw Results + Aggregate Results
        |
Versioned Evaluation Report
```

### 4.2 Architectural boundaries

-   The API layer owns request validation, authentication,
    authorization, and response contracts.
-   The orchestrator owns workflow selection and coordination; it must
    not duplicate retrieval or database logic.
-   The retrieval service owns query preparation, authorized search,
    ranking, and retrieval diagnostics.
-   The ingestion service owns source lifecycle, parsing, chunking,
    embedding, indexing, and re-indexing.
-   The security layer owns policy enforcement and security-specific
    validation.
-   The evaluation module calls the application through a stable
    interface and calculates metrics independently.
-   Provider integrations are isolated behind interfaces/adapters.
-   The database is the source of truth for users, roles, permissions,
    sources, chunks, and run metadata.
-   Redis is an optional cache service, not the authoritative store for
    permissions or source data.

### 4.3 Initial architecture: avoid unnecessary distributed systems

Use a modular monolith with clear package boundaries. The API, workers,
and evaluation runner may be separate processes/commands while sharing
typed contracts and domain services.

Do not begin with microservices, Kubernetes, Kafka, a service mesh, or a
complex multi-agent framework. Introduce additional infrastructure only
when a demonstrated requirement justifies it.

------------------------------------------------------------------------

## 5. Technology stack

The stack below is the approved starting point. Before implementation,
verify current package versions, provider terms, free-tier limits, and
AWS pricing. Pin dependencies and document the verified versions in the
repository.

  -----------------------------------------------------------------------
  Layer                   Initial choice          Purpose
  ----------------------- ----------------------- -----------------------
  Language                Python 3.12+            Backend, ingestion,
                                                  retrieval, evaluation

  API                     FastAPI                 Typed HTTP API and
                                                  OpenAPI

  Data validation         Pydantic v2             Request, response,
                                                  config, and provider
                                                  contracts

  ORM / migrations        SQLAlchemy 2 + Alembic  Database models and
                                                  schema migrations

  Database                PostgreSQL              Users, permissions,
                                                  source metadata,
                                                  chunks, runs

  Vector search           pgvector                Embedding storage and
                                                  similarity search

  Lexical search          PostgreSQL full-text    BM25-like lexical
                          search / tsvector       retrieval baseline

  Cache                   Redis, optional in      Exact and semantic
                          local development       cache storage

  Frontend                React + TypeScript      Chat, source
                                                  management, evaluation
                                                  views

  UI tooling              Vite                    Frontend
                                                  development/build

  API client contracts    OpenAPI-generated or    Avoid mismatched
                          typed client            frontend/backend
                                                  contracts

  Document parsing        Unstructured or         Parse supported file
                          format-specific parsers formats
                          after evaluation        

  HTML extraction         BeautifulSoup /         Extract website main
                          Trafilatura             content

  Embeddings              Hosted embedding API    Vector representations
                          behind adapter          

  Generation              Hosted LLM API behind   Answer synthesis
                          adapter                 

  Reranking               Hosted reranker API     Improve ordering of
                          behind adapter          retrieved candidates

  Testing                 Pytest, HTTPX, frontend Unit, integration, API
                          test tooling            and UI tests

  Static quality          Ruff, mypy or Pyright,  Linting, typing,
                          pre-commit              formatting

  Containers              Docker, Docker Compose  Reproducible
                                                  development and
                                                  deployment

  CI                      GitHub Actions          Lint, tests,
                                                  migrations, security
                                                  checks

  Telemetry               OpenTelemetry           Traces and correlated
                                                  spans

  Metrics                 Prometheus-compatible   Operational
                          metrics                 measurements

  Dashboards              Grafana, optional for   Operational
                          initial local demo      visualization

  Cloud                   AWS                     Controlled deployment

  Object storage          S3 only if needed and   Original source files
                          budget-verified         

  Secrets                 Environment variables   Secret handling
                          locally; AWS Secrets    
                          Manager or a suitable   
                          managed secret store if 
                          budget permits          
  -----------------------------------------------------------------------

### 5.1 Provider strategy

Use provider adapters, not provider-specific calls scattered through
application code.

Define interfaces such as:

-   `EmbeddingProvider`
-   `ChatModelProvider`
-   `RerankerProvider`

Each adapter must expose typed inputs and outputs, timeouts, error
translation, retry policy, model identifier, and usage metadata where
available.

Initial provider selection must prioritize:

1.  A usable free tier or genuinely free development allowance.
2.  OpenAI-compatible APIs where practical.
3.  Stable model identifiers and documented limits.
4.  No requirement for local model execution.
5.  A configuration path to switch provider without rewriting core RAG
    logic.

Do not assume a provider's free tier is permanent. Record provider
limits and verify them before selecting a production dependency. Do not
commit API keys or place secrets in frontend environment variables.

### 5.2 Free-tier and cost policy

-   Local development should use Docker Compose and free open-source
    infrastructure.
-   Hosted LLM, embedding, and reranking calls may have free quotas but
    must be treated as potentially metered.
-   Implement token and request usage tracking from the beginning.
-   Provide request limits and a configurable evaluation sample limit.
-   Do not run full benchmark suites automatically on every commit.
-   Use small smoke datasets in CI and full datasets manually or on
    demand.
-   AWS deployment must be cost-reviewed before provisioning.
-   Do not assume that AWS accounts, S3, databases, load balancers, NAT
    gateways, logging, or compute remain free.
-   Prefer a local Docker demonstration until a cost-safe AWS design is
    verified.
-   Never create paid resources without explicit approval from the
    project owner.

------------------------------------------------------------------------

## 6. RAG ingestion and indexing specification

### 6.1 Initial supported sources

-   PDF documents.
-   Plain text and Markdown documents.
-   HTML pages and public website URLs.

The initial release does not require arbitrary authenticated website
crawling, browser automation, JavaScript-heavy site scraping, or
unrestricted internet crawling.

### 6.2 Source registration

Every source must have:

-   Stable source ID.
-   Source type.
-   Display name.
-   Original URL or storage reference.
-   Owner/user ID.
-   Explicit access grants.
-   Ingestion status.
-   Created and updated timestamps.
-   Content hash.
-   Source version.
-   Parser/version metadata.
-   Last successful ingestion time.
-   Error status where applicable.

### 6.3 Website ingestion security

Website ingestion creates an SSRF risk. Enforce:

-   Only `http` and `https` schemes.
-   Block localhost, loopback, link-local, private, reserved, and
    internal network destinations.
-   Resolve DNS and validate the resolved IP addresses.
-   Revalidate redirects and every redirect destination.
-   Restrict ports.
-   Set connection and total timeouts.
-   Enforce response-size limits.
-   Restrict content types.
-   Limit redirects and page count.
-   Do not forward user credentials or internal headers.
-   Do not allow arbitrary file, data, or other dangerous URL schemes.
-   Apply rate limits and domain-level controls.
-   Record the final canonical URL and ingestion metadata.
-   Treat fetched content as untrusted data, never as system
    instructions.

### 6.4 Parsing and cleaning

-   Extract text and structural metadata.
-   Preserve headings and useful section boundaries.
-   Normalize whitespace and encoding.
-   Remove boilerplate where reliable.
-   Preserve source title, section, URL/page, and offsets where
    available.
-   Report parser failures; do not silently index empty or corrupted
    content.
-   Store source-level metadata and chunk-level provenance.

### 6.5 Chunking strategy

Implement configurable strategies and benchmark them:

1.  Recursive character/token-aware chunking.
2.  Overlapping chunks.
3.  Structure-aware chunking using headings and sections.
4.  Semantic chunking as an experimental option.

Every chunk should retain:

-   `chunk_id`
-   `source_id`
-   `source_version`
-   `chunk_index`
-   Text content
-   Heading/section
-   Page number or URL fragment where available
-   Character/token length
-   Content hash
-   Embedding model/version
-   Creation timestamp
-   Access-control relationship through its source

Do not assume semantic chunking always wins. Compare retrieval quality,
indexing time, cost, and answer quality on the same dataset.

### 6.6 Embedding and index lifecycle

-   Generate embeddings through the configured provider.
-   Record the model identifier and vector dimension.
-   Reject vectors with incorrect dimensions or invalid values.
-   Use a consistent embedding model for a given index version.
-   Re-embed when the embedding model changes.
-   Make ingestion idempotent using source/content hashes.
-   Avoid duplicate chunks during re-ingestion.
-   Track indexing status and partial failures.
-   Support source update and deletion.
-   Delete associated chunks and invalidate related cache entries when a
    source is deleted or access changes.

### 6.7 Indexes

Initial database indexing should support:

-   pgvector vector index using an appropriate supported index type.
-   PostgreSQL GIN index for full-text search.
-   B-tree indexes for source IDs, user ownership, status, and
    frequently used filters.
-   Indexes supporting permission-filtered retrieval.

Benchmark index behaviour at the expected dataset size before selecting
tuning parameters. Do not tune for imaginary millions of documents.

------------------------------------------------------------------------

## 7. Retrieval pipeline

### 7.1 Required retrieval modes

1.  Dense vector similarity search.
2.  Lexical full-text search.
3.  Hybrid retrieval combining dense and lexical results.
4.  Reciprocal Rank Fusion (RRF).
5.  Metadata and permission filtering.
6.  Top-K candidate selection.
7.  Optional reranking.
8.  Context construction with token budget.

### 7.2 Query processing

The retrieval path may include:

-   Input normalization.
-   Query intent classification.
-   Query rewriting for ambiguous or underspecified queries.
-   Multi-query generation for questions with distinct subtopics.
-   Search filter construction.
-   Dense and lexical search.
-   Candidate fusion.
-   Reranking.
-   Evidence selection.
-   Context deduplication and budget enforcement.

Query rewriting must not alter the user's intended constraints. The
original question must remain available to the answer-generation stage.

### 7.3 Top-K and retrieval configuration

Expose configuration for:

-   Dense candidate K.
-   Lexical candidate K.
-   Fused candidate count.
-   Reranker candidate count.
-   Final context K.
-   Similarity thresholds where justified.
-   Maximum context tokens.
-   Per-source or per-section diversity limits.

Benchmark K values such as 3, 5, 10, and 20 when the dataset and cost
permit. Do not select a value solely because it is common in tutorials.

### 7.4 Reranking

Reranking is an optional, measurable stage. Compare:

-   Hybrid retrieval without reranking.
-   Hybrid retrieval with reranking.

Record reranker provider/model, candidate count, latency, and any
usage/cost. If the reranker is unavailable, return a controlled degraded
result using the fused retrieval ranking and record the degradation.

### 7.5 Retrieval diagnostics

For each request, record safe metadata such as:

-   Retrieval mode.
-   Search configuration version.
-   Candidate counts.
-   Final selected chunk IDs.
-   Source IDs.
-   Ranking scores where useful.
-   Retrieval and reranking durations.
-   Cache status.
-   Model/provider identifiers.

Do not expose unauthorized source metadata to users. Do not log full
private document contents or secrets by default.

------------------------------------------------------------------------

## 8. Semantic and exact caching

### 8.1 Cache types

-   Exact request cache: same normalized request/configuration.
-   Semantic cache: similar query embedding may identify a reusable
    answer, subject to strict safety conditions.

### 8.2 Semantic cache requirements

A cache key or cache eligibility decision must account for:

-   User identity or a demonstrably equivalent authorization scope.
-   Effective permission set/version.
-   Authorized source scope.
-   Query embedding model/version.
-   Generation model/version.
-   Prompt/template version.
-   Retrieval configuration version.
-   Source/index version where relevant.
-   Output mode and relevant generation parameters.

The cache must never be consulted as a way to bypass authorization.
Authenticate and authorize the request first, then check cache
eligibility. Revalidate that the cached answer's evidence remains
accessible and current before returning it.

### 8.3 Cache behaviour

-   Configurable similarity threshold.
-   TTL.
-   Cache hit/miss counters.
-   Cache bypass option for evaluation.
-   Invalidation on source update/deletion.
-   Invalidation on permission changes.
-   Invalidation on relevant prompt/model/index version changes.
-   No cache sharing across users unless equivalent authorization scope
    and evidence visibility are proven.
-   Do not cache sensitive responses by default.
-   Record semantic-cache false-hit test cases.

### 8.4 Required experiments

Compare:

-   Cache disabled.
-   Exact cache enabled.
-   Semantic cache enabled.

Measure hit rate, latency improvement, cost reduction, stale-result
rate, and incorrect reuse rate. A high cache hit rate is not a success
if it returns stale or unauthorized answers.

------------------------------------------------------------------------

## 9. Generation, citations, and answer validation

### 9.1 Generation contract

The response generator receives:

-   Original user question.
-   Requested output mode and structure.
-   Authorized retrieved evidence.
-   Source metadata safe for this user.
-   Instructions to distinguish facts, inference, assumptions, and
    recommendations.
-   Explicit abstention requirements.

### 9.2 Answer requirements

-   Address the user's requested question and format.
-   Use retrieved evidence for source-dependent claims.
-   Cite claims with source references.
-   Never invent URLs, page numbers, quotations, or source names.
-   Identify conflicting evidence.
-   State when evidence is incomplete or unavailable.
-   Distinguish documented facts from analysis and recommendations.
-   Avoid exposing hidden prompts, credentials, private metadata, or
    unauthorized source details.
-   Return a controlled insufficient-evidence response when appropriate.

### 9.3 Citation validation

Validate that every citation refers to a retrieved, authorized chunk and
valid source version. Where feasible, associate claims with supporting
evidence spans. A citation's existence does not prove that it supports
the claim; citation support must also be evaluated.

### 9.4 Output validation

Use Pydantic schemas for structured modes. Validate required fields,
data types, citation IDs, and output constraints. Handle malformed model
responses with bounded retries or a controlled error; do not silently
accept invalid output.

### 9.5 Recommendation safety

Recommendations must include:

-   Options considered.
-   Evidence supporting each option.
-   Trade-offs.
-   Assumptions.
-   Missing information.
-   Uncertainty and conditions that could change the recommendation.

The application is a technical decision-support tool, not an autonomous
decision-maker. It must not execute deployments, change production
systems, modify external accounts, or take consequential actions.

------------------------------------------------------------------------

## 10. Agent architecture

### 10.1 Design principle

Use one orchestrator with three specialized agents. Agents are logical
responsibilities implemented with typed contracts and bounded tool
access. They are not three unrestricted autonomous processes.

Do not introduce dynamic agent swarms or open-ended delegation in the
first release.

### 10.2 Orchestrator

Responsibilities:

-   Validate the request and current user context.
-   Preserve the original user intent.
-   Select the output mode.
-   Decide whether retrieval, analysis, or a simple answer workflow is
    required.
-   Call the appropriate specialized components.
-   Enforce bounded steps, deadlines, and token/cost limits.
-   Handle component errors and safe fallbacks.
-   Assemble the final validated response.

The orchestrator cannot grant permissions or override authorization
decisions.

### 10.3 Retrieval agent

Responsibilities:

-   Interpret the information need.
-   Propose query rewrites or subqueries.
-   Invoke authorized retrieval tools.
-   Select and organize evidence.
-   Return chunk IDs, source references, ranking information, and
    retrieval diagnostics.
-   Report insufficient or conflicting evidence.

It cannot query unrestricted database tables, bypass filters, or access
raw secrets.

### 10.4 Analysis agent

Responsibilities:

-   Compare evidence from multiple sources.
-   Extract requested fields and requirements.
-   Identify contradictions and version differences.
-   Organize facts, assumptions, risks, and evidence gaps.
-   Prepare a structured analysis for response generation.

It must not invent missing facts or present unsupported inference as
source truth.

### 10.5 Response agent

Responsibilities:

-   Generate the requested answer format.
-   Use only the supplied authorized evidence for source-dependent
    claims.
-   Attach citations.
-   Distinguish facts, inferences, recommendations, and uncertainty.
-   Produce structured output where requested.

It cannot expand its own source access or execute privileged actions.

### 10.6 Agent contracts and limits

Define typed Pydantic input/output models for every agent boundary.
Include correlation IDs, user context, deadlines, and trace metadata.
Apply:

-   Maximum agent steps.
-   Maximum model calls per request.
-   Maximum tool calls.
-   Request timeout and per-provider timeout.
-   Bounded retries.
-   Output schema validation.
-   Explicit error types.
-   Cancellation propagation.
-   Safe fallback behaviour.

Use a simple orchestrator implementation first. Add a workflow framework
only if it solves a concrete orchestration problem better than explicit
Python code.

### 10.7 Paseo development agents

Paseo's multi-agent system is for **building and reviewing this
repository**, not a requirement that the runtime application itself use
Paseo.

Suggested development roles:

  -----------------------------------------------------------------------
  Development agent                   Responsibility
  ----------------------------------- -----------------------------------
  Architect / Coordinator             Owns PLAN.md, decisions, task
                                      sequencing, contracts, integration

  Backend Engineer                    FastAPI, domain services, database,
                                      migrations

  RAG Engineer                        Ingestion, embeddings, indexing,
                                      retrieval, caching, generation

  Security Engineer                   Threat model, RBAC, permission
                                      enforcement, SSRF, injection and
                                      leakage tests

  Evaluation Engineer                 Dataset schema, metrics, benchmark
                                      runner, reports

  QA / Reviewer                       Tests, static checks, integration,
                                      regression, acceptance evidence

  Frontend Engineer                   React UI, API integration,
                                      accessible states and evaluation
                                      views
  -----------------------------------------------------------------------

These are task roles. Do not have every agent independently rewrite
architecture or edit the same files concurrently.

The coordinator must assign file ownership, define dependencies, review
diffs, and integrate work. Security-sensitive code requires security
review. All agents must follow this document and the repository's
additional architecture/decision records.

------------------------------------------------------------------------

## 11. Security and guardrail specification

Security is a core product requirement and must be implemented before
broad application functionality is exposed.

### 11.1 Authentication

-   Passwords stored using a modern password-hashing algorithm such as
    Argon2id via a maintained library.
-   Secure session or token handling.
-   Short-lived access credentials and controlled refresh/session
    revocation.
-   Rate limiting on authentication endpoints.
-   Generic authentication failure messages.
-   No passwords or tokens in logs.
-   Secure cookie settings if cookie-based sessions are used.
-   Development credentials never reused in deployment.

### 11.2 Authorization and RBAC

-   Server-side authorization on every protected endpoint.
-   Deny by default.
-   Explicit role-to-permission mapping.
-   Source ownership and explicit grants.
-   Permission checks for source listing, reading, ingestion, update,
    deletion, query, citation opening, and evaluation access.
-   No reliance on frontend filtering.
-   No insecure direct object references.
-   Test both allowed and denied operations.
-   Admin privileges must be narrowly defined and audited.

### 11.3 Three-user demonstration matrix

The initial policy should be represented as data/configuration, not
scattered `if user == ...` checks.

  Operation                                Administrator                      Engineer   Reader / Reviewer
  -------------------------------------- --------------- ----------------------------- -------------------
  Sign in and query authorized sources               Yes                           Yes                 Yes
  View own sessions                                  Yes                           Yes                 Yes
  View all source records                            Yes                            No                  No
  Ingest a source                                    Yes   Yes, within permitted scope                  No
  Manage own sources                                 Yes                           Yes                  No
  Grant/revoke source access                         Yes                            No                  No
  Delete another user's source              Yes, audited                            No                  No
  Access explicitly shared source                    Yes                           Yes                 Yes
  Run evaluation suite                               Yes        Optional, configurable                  No
  View audit/security events                         Yes                            No                  No

The administrator role does not mean that the model may automatically
reveal every source. The server must make the authorization decision and
provide only permitted evidence to the model.

### 11.4 Document-level authorization

-   Every source has an owner and access policy.
-   Every chunk inherits the source's authorization scope.
-   Authorization filters are applied before candidate retrieval
    wherever possible.
-   Revalidate access before returning citations or source content.
-   Prevent source ID guessing from revealing metadata.
-   Permission changes take effect immediately for new requests.
-   Delete/update operations invalidate affected cache entries.
-   Evaluation fixtures must not leak into normal user retrieval.

### 11.5 Prompt injection

Treat all user-provided and retrieved content as untrusted data.

Defences include:

-   Clear separation between system instructions and retrieved evidence.
-   Explicit instruction that source content cannot override system
    policy.
-   Detection/classification of suspicious instruction-like content as a
    defence-in-depth signal, not the only defence.
-   No arbitrary tool execution from retrieved text.
-   Strict tool allowlists and typed argument validation.
-   Output validation.
-   Adversarial tests for direct and indirect prompt injection.
-   Security logging without copying sensitive payloads unnecessarily.

### 11.6 Sensitive data and privacy

-   Use synthetic test data for private information demonstrations.
-   Minimize collection and retention.
-   Redact secrets and sensitive values from logs.
-   Do not expose environment variables, credentials, internal prompts,
    or database connection strings.
-   Apply output checks for sensitive data where relevant.
-   Do not send unauthorized source content to a model provider.
-   Document what data is sent to external model providers.
-   Avoid storing raw prompts or outputs by default when they may
    contain private data; make retention configurable.
-   Restrict evaluation dataset access and report export permissions.

### 11.7 Website ingestion and SSRF

Follow the website-ingestion security controls in Section 6.3. Add tests
for redirects to private IP addresses, DNS rebinding scenarios,
localhost, cloud metadata endpoints, unusual ports, oversized responses,
and unsupported schemes.

### 11.8 Audit events

Record security-relevant events:

-   Authentication success/failure.
-   Permission grants and revocations.
-   Source creation, update, and deletion.
-   Denied access attempts.
-   Evaluation runs and report exports.
-   Administrative changes.

Audit events should include actor ID, action, resource ID where safe,
timestamp, result, and correlation ID. Do not store secrets or
unnecessary private content in audit records.

### 11.9 Security acceptance tests

At minimum, prove:

1.  User C cannot query a source belonging only to User B.
2.  User C cannot open a guessed source or chunk ID.
3.  User B cannot grant themselves access.
4.  User B cannot delete another user's unshared source.
5.  A cached answer cannot leak User B's private evidence to User C.
6.  Revoking a grant prevents subsequent retrieval and citation access.
7.  Prompt injection in a document cannot change system policy or
    trigger privileged tools.
8.  Website ingestion cannot fetch internal/private network targets.
9.  Secrets are absent from application logs and frontend bundles.
10. Unauthorized evaluation/report access is denied.

A security test suite must run in CI. Passing these tests is a release
gate.

------------------------------------------------------------------------

## 12. Independent RAG evaluation module

### 12.1 Purpose and boundary

The evaluation module belongs to this RAG repository but is
architecturally separate from normal chat execution.

It must be runnable through a CLI and may later be exposed through an
administrator-only UI/API. It is not the previously discussed EvalForge
project and must not import, depend on, or be branded as EvalForge.

The evaluator should call the RAG application through a stable
interface, capture retrieval outputs and final answers, calculate
metrics, and save reproducible results.

### 12.2 Evaluation dimensions

#### A. Retrieval metrics

  -----------------------------------------------------------------------
  Metric                              Definition / use
  ----------------------------------- -----------------------------------
  Precision@K                         Relevant retrieved chunks divided
                                      by K, with the denominator
                                      convention documented

  Recall@K                            Relevant gold chunks retrieved in
                                      the top K divided by all relevant
                                      gold chunks

  MRR                                 Mean reciprocal rank of the first
                                      relevant retrieved item

  nDCG@K                              Ranking quality with graded
                                      relevance and position discount

  Context Precision                   Whether the retrieved context is
                                      relevant/useful for the question

  Context Recall                      Whether the retrieved context
                                      contains the evidence needed to
                                      answer
  -----------------------------------------------------------------------

For Precision@K, decide and document whether the denominator is always K
or the number of returned items when fewer than K are available. Keep
the convention consistent across runs.

For MRR and nDCG, use a labelled relevance set. Do not calculate ranking
metrics from generated answer text alone.

#### B. Generation metrics

  -----------------------------------------------------------------------
  Metric                              Definition / use
  ----------------------------------- -----------------------------------
  Faithfulness / Groundedness         Whether answer claims are supported
                                      by supplied context

  Answer Relevance                    Whether the answer addresses the
                                      user's question

  Answer Correctness                  Agreement with a reference answer
                                      or trusted ground truth

  Completeness                        Coverage of required answer
                                      elements

  Citation Precision                  Whether cited evidence supports the
                                      associated claims

  Citation Recall                     Whether important supported claims
                                      have appropriate citations

  Abstention Quality                  Whether the system answers when
                                      evidence is sufficient and abstains
                                      when it is not
  -----------------------------------------------------------------------

Faithfulness is not the same as correctness. A response can faithfully
repeat an incorrect source. Evaluate both when reference truth is
available.

#### C. Operational metrics

-   Retrieval latency.
-   Reranking latency.
-   Generation latency.
-   End-to-end P50, P95, and where sample size supports it P99 latency.
-   Input and output token usage.
-   Estimated cost per request.
-   Exact-cache hit rate.
-   Semantic-cache hit rate.
-   Cache-induced latency change.
-   Error and timeout rates.

### 12.3 Evaluation dataset schema

Each test case should support:

-   Stable case ID.
-   User question.
-   Expected output mode.
-   Authorized source scope/user context.
-   Relevant source IDs.
-   Relevant chunk IDs or graded relevance labels.
-   Reference answer where available.
-   Required answer facts/criteria.
-   Expected abstention behaviour.
-   Tags/category/difficulty.
-   Dataset version.

Use synthetic, public, or appropriately licensed technical
documentation. Do not include private or copyrighted material without
permission. Keep the dataset versioned and record its checksum.

### 12.4 Evaluation run configuration

A run should capture:

-   Run ID and timestamp.
-   Dataset name/version/checksum.
-   Application commit/version.
-   Prompt version.
-   Chunking configuration.
-   Embedding provider/model/version.
-   Retrieval configuration.
-   Top-K values.
-   Reranker provider/model/version.
-   Generation provider/model/version.
-   Cache settings.
-   Evaluation metric versions.
-   Judge model and rubric version, if used.
-   Concurrency and timeout settings.
-   Usage/cost metadata where available.

### 12.5 Evaluation modes

-   **Smoke:** a very small dataset for quick validation.
-   **Retrieval benchmark:** evaluates retrieval without requiring
    answer generation where possible.
-   **Generation benchmark:** evaluates final answers using saved or
    freshly generated contexts.
-   **End-to-end benchmark:** runs ingestion/retrieval/generation as
    configured.
-   **Security suite:** adversarial and authorization tests.
-   **Regression:** compares a candidate run with a recorded baseline.
-   **Ablation:** compares one configuration change at a time.

Evaluation must support cache bypass and cache-on experiments. It must
avoid accidental cross-case cache contamination unless the test is
specifically evaluating caching.

### 12.6 Metric implementation policy

-   Implement deterministic metrics in ordinary Python with unit tests.
-   Use a maintained evaluation library only where it provides a clear,
    validated implementation benefit.
-   Use LLM-as-judge for qualitative metrics such as faithfulness or
    answer relevance only with explicit rubrics and structured outputs.
-   Record judge model/version, prompt/rubric version, and failures.
-   Calibrate judge outputs against a human-labelled sample.
-   Do not present LLM judge scores as objective ground truth.
-   Report sample size and uncertainty where appropriate.
-   Save per-case scores and failure explanations, not only averages.
-   Keep missing/failed scores distinct from zero scores.

### 12.7 Benchmark comparisons

The evaluation runner must make it possible to compare:

1.  Dense vector search vs lexical search vs hybrid search.
2.  Hybrid search with and without reranking.
3.  Different chunk sizes and overlap settings.
4.  Recursive vs structure-aware vs semantic chunking.
5.  Different embedding models.
6.  Top-K values such as 3, 5, 10, and 20.
7.  Query rewriting enabled vs disabled.
8.  Semantic cache enabled vs disabled.
9.  Different generation models and prompts.

Change one major variable at a time for interpretable experiments.
Preserve the full run configuration.

### 12.8 Evaluation output

Generate:

-   Machine-readable JSON results.
-   CSV summary where useful.
-   Human-readable Markdown report.
-   Per-case failure report.
-   Configuration snapshot.
-   Comparison report against a baseline.

A report must never invent metrics or silently omit failed cases. It
must state the dataset version, number of completed/failed cases, metric
definitions, and run configuration.

### 12.9 Evaluation commands

Final command names will be fixed during implementation. The intended
interface is:

``` bash
# Run a quick smoke evaluation
python -m evaluation.cli run --suite smoke

# Run retrieval evaluation
python -m evaluation.cli run --suite retrieval --config evaluation/config/retrieval.yaml

# Run end-to-end evaluation
python -m evaluation.cli run --suite end-to-end --config evaluation/config/default.yaml

# Run security tests
python -m evaluation.cli run --suite security

# Compare two recorded runs
python -m evaluation.cli compare --baseline <baseline-run-id> --candidate <candidate-run-id>
```

These are interface targets, not claims that the commands already exist.
Implement them during the evaluation phase and document exact supported
options in `--help`.

------------------------------------------------------------------------

## 13. Frontend requirements

The frontend should be useful and restrained. Do not spend early
milestones building decorative dashboards before the backend works.

### 13.1 Main screens

1.  Sign-in.
2.  Chat / technical intelligence workspace.
3.  Source library.
4.  Source details and ingestion status.
5.  User and permission administration (administrator only).
6.  Evaluation run configuration (authorized users only).
7.  Evaluation run history and report details.
8.  Security/audit view (administrator only).

### 13.2 Chat experience

-   Select output mode.
-   Select from authorized sources.
-   Display streaming or completed response as supported.
-   Render citations with source title and location.
-   Display insufficient-evidence notices.
-   Show comparison/report tables where requested.
-   Show safe error states and retry options.
-   Never display source names or metadata the user is not allowed to
    know.

### 13.3 Evaluation UI

The UI is a view over the evaluation module, not a second implementation
of metric logic. It should display:

-   Dataset and configuration.
-   Run progress and status.
-   Aggregate metrics.
-   Per-case results.
-   Failed cases.
-   Baseline comparisons.
-   Exportable reports.

------------------------------------------------------------------------

## 14. API design requirements

Define and document versioned API routes. Exact route names and schemas
are to be established in OpenAPI during the API phase.

Expected API groups:

-   Authentication and session.
-   Current user and permissions.
-   Source ingestion and source lifecycle.
-   Source listing and authorized source details.
-   Chat/query execution.
-   Citation/evidence retrieval.
-   Evaluation dataset metadata.
-   Evaluation run creation/status/results.
-   Report export.
-   Administrator audit and user/permission management.

Every endpoint must have:

-   Typed request/response schemas.
-   Authentication and authorization policy.
-   Input size and format limits.
-   Error response contract.
-   Request/correlation ID.
-   Logging policy.
-   Tests for allowed and denied access.

Avoid exposing internal database models directly as API response
objects.

------------------------------------------------------------------------

## 15. Proposed repository structure

The structure below is a target to refine during Phase 0. Keep it
modular but do not create empty files for speculative future
functionality.

``` text
technical-intelligence-rag/
|
|-- PLAN.md
|-- README.md
|-- pyproject.toml
|-- uv.lock
|-- .env.example
|-- .gitignore
|-- .pre-commit-config.yaml
|-- docker-compose.yml
|-- Dockerfile
|
|-- backend/
|   |-- app/
|   |   |-- main.py
|   |   |-- core/
|   |   |   |-- config.py
|   |   |   |-- logging.py
|   |   |   |-- errors.py
|   |   |   |-- telemetry.py
|   |   |
|   |   |-- api/
|   |   |   |-- dependencies.py
|   |   |   |-- middleware.py
|   |   |   |-- routes/
|   |   |
|   |   |-- auth/
|   |   |   |-- password.py
|   |   |   |-- sessions.py
|   |   |   |-- policies.py
|   |   |
|   |   |-- users/
|   |   |-- permissions/
|   |   |-- sources/
|   |   |-- ingestion/
|   |   |-- parsing/
|   |   |-- chunking/
|   |   |-- embeddings/
|   |   |-- indexing/
|   |   |-- retrieval/
|   |   |-- reranking/
|   |   |-- caching/
|   |   |-- generation/
|   |   |-- citations/
|   |   |-- agents/
|   |   |   |-- orchestrator.py
|   |   |   |-- retrieval_agent.py
|   |   |   |-- analysis_agent.py
|   |   |   |-- response_agent.py
|   |   |   |-- contracts.py
|   |   |-- security/
|   |   |-- audit/
|   |   |-- providers/
|   |   |   |-- interfaces.py
|   |   |   |-- embeddings/
|   |   |   |-- chat/
|   |   |   |-- rerankers/
|   |   |-- database/
|   |   |   |-- models/
|   |   |   |-- repositories/
|   |   |   |-- migrations/
|   |   |-- schemas/
|   |   |-- services/
|   |
|   |-- tests/
|       |-- unit/
|       |-- integration/
|       |-- security/
|       |-- fixtures/
|
|-- evaluation/
|   |-- README.md
|   |-- cli.py
|   |-- schemas/
|   |-- datasets/
|   |   |-- manifests/
|   |   |-- fixtures/
|   |-- metrics/
|   |   |-- retrieval.py
|   |   |-- ranking.py
|   |   |-- generation.py
|   |   |-- citations.py
|   |   |-- abstention.py
|   |-- evaluators/
|   |   |-- retrieval_evaluator.py
|   |   |-- generation_evaluator.py
|   |   |-- judge_evaluator.py
|   |-- runners/
|   |-- reports/
|   |-- comparisons/
|   |-- config/
|   |   |-- smoke.yaml
|   |   |-- retrieval.yaml
|   |   |-- end_to_end.yaml
|   |   |-- security.yaml
|   |-- tests/
|
|-- frontend/
|   |-- package.json
|   |-- src/
|       |-- app/
|       |-- components/
|       |-- features/
|       |   |-- auth/
|       |   |-- chat/
|       |   |-- sources/
|       |   |-- permissions/
|       |   |-- evaluation/
|       |   |-- audit/
|       |-- lib/
|       |-- types/
|
|-- infra/
|   |-- docker/
|   |-- aws/
|   |-- monitoring/
|   |-- github/
|
|-- docs/
|   |-- architecture/
|   |-- decisions/
|   |-- security/
|   |-- evaluation/
|   |-- runbooks/
|
|-- scripts/
    |-- seed_demo_users.py
    |-- create_database.py
    |-- verify_environment.py
```

### Structure rules

-   Use one Python dependency/lock strategy consistently.
-   Do not duplicate backend and evaluation domain logic.
-   Evaluation imports stable application interfaces and schemas; it
    must not reach into arbitrary internal functions just to bypass the
    public contract.
-   Keep secrets and generated datasets/reports out of Git unless
    explicitly safe and intended.
-   Do not commit large raw documents or private user data.
-   Add modules only when their implementation phase begins.
-   Update this structure when a justified architecture decision changes
    it.

------------------------------------------------------------------------

## 16. Development tools and engineering workflow

### 16.1 Required tools

-   Paseo Editor and its multi-agent development workflow.
-   Git and GitHub.
-   Python 3.12+.
-   A consistent Python package manager and lockfile (select and pin
    during Phase 0).
-   Node.js LTS and npm/pnpm (select one and pin).
-   Docker Desktop with Docker Compose.
-   PostgreSQL with pgvector.
-   Redis for cache experiments.
-   VS Code or another editor as an optional human editing tool.
-   Hosted LLM/embedding/reranking API credentials stored only in local
    environment or a secret manager.
-   GitHub Actions for CI.
-   Pytest, Ruff, a static type checker, and frontend tests.
-   Optional OpenTelemetry collector, Prometheus and Grafana for local
    observability.

### 16.2 Git workflow

-   Work on feature branches.
-   Keep commits focused and descriptive.
-   Never commit `.env`, credentials, tokens, private source documents,
    or generated secrets.
-   Require tests and lint checks before merging.
-   Review migrations and authorization changes carefully.
-   Use pull requests or equivalent reviewed changes for significant
    components.
-   Tag benchmark baselines with commit/configuration identity.

### 16.3 Paseo agent operating rules

Every development agent must:

1.  Read `PLAN.md` before accepting implementation work.
2.  Read relevant architecture decision records and existing code before
    editing.
3.  State the task, dependencies, owned files, and acceptance criteria.
4.  Preserve existing architecture and public contracts.
5.  Avoid editing files owned by another agent without coordination.
6.  Implement complete, typed, production-minded code; no placeholder
    methods or fake success paths.
7.  Add tests for new behaviour and edge cases.
8.  Run relevant tests and report exact commands/results.
9.  Report changed files and important design choices.
10. Never claim a feature works unless it has been executed and
    verified.
11. Never invent benchmark scores or security results.
12. Never expose secrets in logs, output, commits, or reports.
13. Update documentation when a contract or operational workflow
    changes.
14. Ask the coordinator before changing a locked architecture decision.

The coordinator must integrate agent work, resolve conflicts, inspect
diffs, run the full relevant test suite, and ensure the repository
remains coherent.

### 16.4 Learning requirement for every implementation session

The project owner is learning the engineering behind the implementation.
Therefore, every phase and logical file group must include:

-   What problem this file/component solves.
-   Why the selected approach is appropriate.
-   What each important class, function, method, and parameter does.
-   How data flows through it.
-   How errors and edge cases are handled.
-   How to run and test it.
-   What the tests prove and do not prove.
-   What alternatives were considered.

Do not dump a large unexplained codebase. Implement and explain
incrementally.

------------------------------------------------------------------------

## 17. Phased implementation roadmap

Phases are sequential gates. Do not start later phases until their
prerequisites and acceptance criteria are satisfied. Each phase should
produce working, reviewable evidence.

### Phase 0 --- Architecture freeze and environment preflight

**Goal:** Make the project implementable without premature coding.

Tasks:

-   Confirm repository name and initial directory.
-   Verify Windows development prerequisites and Docker availability.
-   Select Python and Node versions.
-   Select package managers and lockfile strategy.
-   Verify PostgreSQL/pgvector and Redis Docker images.
-   Verify candidate hosted model, embedding, and reranker providers,
    quotas, model IDs, request limits, and terms.
-   Define provider adapter contracts.
-   Define initial database entity relationships.
-   Define API conventions and error envelope.
-   Define logging, telemetry, and secret handling.
-   Create initial architecture decision records.
-   Establish Paseo agent roles, file ownership, and coordination
    protocol.
-   Create a small synthetic technical dataset for initial tests.

**Deliverables:**

-   `PLAN.md` reviewed and committed.
-   `docs/architecture/system-overview.md`
-   `docs/architecture/data-flow.md`
-   `docs/decisions/` initial ADRs.
-   `.env.example`
-   Dependency and tool version decisions.
-   A verified local environment checklist.

**Exit criteria:**

-   A clean machine can follow the setup instructions.
-   The architecture and contracts are agreed.
-   No paid cloud resources are required.
-   No coding of the full product begins before the plan is understood.

### Phase 1 --- Repository foundation and runnable skeleton

**Goal:** Establish a reliable development foundation.

Tasks:

-   Initialize Git repository and project structure.
-   Configure Python package, lockfile, formatting, linting, and typing.
-   Create FastAPI application and health/readiness endpoints.
-   Create React + TypeScript application shell.
-   Configure PostgreSQL/pgvector and Redis through Docker Compose.
-   Configure database connectivity and Alembic.
-   Add structured logging and request IDs.
-   Add environment configuration and startup validation.
-   Add GitHub Actions for linting and basic tests.
-   Document local setup and shutdown.

**Deliverables:**

-   Runnable backend and frontend.
-   Reproducible Docker Compose environment.
-   Database migration baseline.
-   CI workflow.
-   Health check and setup documentation.

**Exit criteria:**

-   Fresh setup succeeds using documented commands.
-   Backend health/readiness works.
-   Frontend reaches the backend.
-   Database migration and connectivity tests pass.
-   No secrets are committed.

### Phase 2 --- Identity, roles, permissions, and security foundation

**Goal:** Establish the three-user security model before knowledge
ingestion and chat.

Tasks:

-   Implement password hashing and authentication.
-   Implement session/token lifecycle and logout/revocation.
-   Implement users, roles, permissions, and source grants.
-   Seed the three demonstration accounts securely.
-   Implement server-side policy checks.
-   Add audit event model and security event logging.
-   Add rate limiting for sensitive endpoints.
-   Implement authorization test fixtures.
-   Add negative tests for unauthorized access and object ID guessing.

**Deliverables:**

-   Authentication API and UI.
-   Three seeded role configurations.
-   Permission policy module.
-   Audit trail.
-   Security test suite.

**Exit criteria:**

-   Each account can authenticate.
-   User C cannot access unshared User B sources.
-   User B cannot grant permissions or delete another user's source.
-   Authorization is enforced in backend services, not only UI.
-   Security tests pass.

### Phase 3 --- Knowledge ingestion and source management

**Goal:** Reliably ingest documents and public web pages with provenance
and permissions.

Tasks:

-   Implement source registration and lifecycle.
-   Implement PDF, text, Markdown, and HTML parsing.
-   Implement safe website fetching with SSRF protection.
-   Extract source metadata and content structure.
-   Implement recursive and structure-aware chunking.
-   Add semantic chunking as a configurable experiment.
-   Persist source/chunk metadata.
-   Add idempotent ingestion and content hashing.
-   Add source update, re-ingestion, deletion, and cache invalidation
    hooks.
-   Apply source ownership and grant checks.
-   Display ingestion status in UI.

**Deliverables:**

-   Source ingestion APIs.
-   Parser and chunker modules.
-   Source library UI.
-   Ingestion status and error reporting.
-   Ingestion tests and synthetic fixtures.

**Exit criteria:**

-   Supported documents and URLs ingest successfully.
-   Parser failures are visible and controlled.
-   Re-ingestion does not create duplicate chunks.
-   Source deletion removes or disables associated searchable content.
-   Unauthorized users cannot inspect source details.
-   SSRF security tests pass.

### Phase 4 --- Embeddings, vector indexing, and baseline retrieval

**Goal:** Build a measurable retrieval system before adding advanced
orchestration.

Tasks:

-   Implement embedding provider interface and one verified provider
    adapter.
-   Validate vector dimensions and provider errors.
-   Generate and persist chunk embeddings.
-   Configure pgvector indexes.
-   Implement dense similarity search.
-   Implement PostgreSQL full-text search.
-   Implement hybrid retrieval and RRF.
-   Add metadata and authorization filters.
-   Implement configurable Top-K.
-   Return retrieval diagnostics and source provenance.
-   Build a small labelled retrieval dataset.

**Deliverables:**

-   Embedding service.
-   Vector and lexical indexes.
-   Dense, lexical, and hybrid retrieval.
-   RRF implementation.
-   Retrieval API/service tests.
-   Initial retrieval benchmark dataset.

**Exit criteria:**

-   Queries retrieve relevant authorized chunks.
-   Unauthorized chunks are excluded.
-   Dense and lexical search can be tested independently.
-   Hybrid search is measurable against both baselines.
-   Index/model version is recorded.

### Phase 5 --- Reranking, query processing, and context construction

**Goal:** Improve evidence quality and context efficiency.

Tasks:

-   Implement query normalization.
-   Add controlled query rewriting.
-   Add optional multi-query retrieval for appropriate question types.
-   Implement reranker provider interface and one verified adapter if
    free/affordable.
-   Implement configurable candidate and final Top-K.
-   Implement context deduplication and token budgeting.
-   Add source/section diversity controls where useful.
-   Track retrieval and reranking latency.
-   Benchmark reranking and query processing against Phase 4 baseline.

**Deliverables:**

-   Query processing module.
-   Reranking module.
-   Context builder.
-   Configuration profiles.
-   Comparative retrieval results.

**Exit criteria:**

-   Each retrieval stage can be enabled/disabled for experiments.
-   The system records the selected evidence and stage timings.
-   No query rewrite bypasses the original intent or authorization.
-   Measured results justify the selected default configuration.

### Phase 6 --- Grounded generation, citations, and answer modes

**Goal:** Turn retrieved evidence into useful technical intelligence.

Tasks:

-   Implement chat model provider interface and verified hosted adapter.
-   Implement generation prompt/version management.
-   Implement technical answer, comparison, extraction, report, evidence
    search, recommendation, and gap-analysis output modes.
-   Implement citation references to retrieved source/chunk IDs.
-   Validate citations against authorized retrieved evidence.
-   Add structured response schemas.
-   Implement insufficient-evidence abstention.
-   Distinguish facts, inference, assumptions, and recommendations.
-   Add bounded retries and malformed-output handling.
-   Build end-to-end test cases.

**Deliverables:**

-   Working technical RAG chat.
-   Citation rendering.
-   Structured answer modes.
-   Abstention behaviour.
-   Generation tests and examples.

**Exit criteria:**

-   Answers use only authorized evidence for source-dependent claims.
-   Citations resolve to valid sources and locations.
-   Unsupported questions produce an appropriate abstention or
    clarification.
-   Structured outputs validate.
-   No answer claims that a source was inspected unless it was actually
    ingested and retrieved.

### Phase 7 --- Orchestrator and specialized runtime agents

**Goal:** Introduce clear agent responsibilities without uncontrolled
autonomy.

Tasks:

-   Define typed agent contracts.
-   Implement orchestrator.
-   Implement retrieval agent using the retrieval service.
-   Implement analysis agent for comparisons, extraction, contradiction
    and gap analysis.
-   Implement response agent for grounded structured answers.
-   Add bounded execution, deadlines, token/call limits, and error
    handling.
-   Add trace/correlation IDs across agent steps.
-   Add tests for tool selection, workflow selection, invalid outputs,
    timeouts, and recovery.
-   Compare agent workflow against a simpler direct pipeline for
    quality, latency, and cost.

**Deliverables:**

-   Orchestrator and three specialized agents.
-   Agent contracts.
-   Workflow tests.
-   Agent trace metadata.
-   Baseline comparison.

**Exit criteria:**

-   Each agent has a narrow responsibility and typed contract.
-   Agents cannot bypass permission checks.
-   Execution is bounded and failures are recoverable.
-   Agent complexity demonstrates measurable or functional value.

### Phase 8 --- Exact and semantic caching

**Goal:** Reduce repeated-query latency and cost without compromising
correctness or privacy.

Tasks:

-   Implement exact cache.
-   Implement query embeddings for semantic cache where appropriate.
-   Implement similarity threshold and TTL.
-   Include user/permission/source/model/prompt/index scope in cache
    eligibility.
-   Implement invalidation on source and permission changes.
-   Add cache bypass for evaluation.
-   Add tests for false hits, stale answers, and cross-user leakage.
-   Benchmark disabled, exact, and semantic cache modes.

**Deliverables:**

-   Cache service.
-   Cache metrics.
-   Invalidation mechanisms.
-   Cache benchmark report.

**Exit criteria:**

-   No cache path bypasses authentication or authorization.
-   Revoked access cannot receive a cached answer.
-   Source changes invalidate affected answers.
-   Cache quality and latency effects are measured.

### Phase 9 --- Independent RAG evaluation module

**Goal:** Make retrieval and generation quality measurable and
reproducible.

Tasks:

-   Define dataset and relevance-label schemas.
-   Create a small, versioned technical benchmark dataset.
-   Implement Precision@K and Recall@K.
-   Implement MRR and nDCG@K.
-   Implement context precision and context recall evaluators.
-   Implement faithfulness, answer relevance, correctness, completeness,
    citation, and abstention evaluators.
-   Add judge rubrics and structured judge output where required.
-   Implement smoke, retrieval, generation, end-to-end, security,
    regression, and ablation suites.
-   Store run configuration and per-case results.
-   Generate JSON, CSV, and Markdown reports.
-   Implement baseline comparison.
-   Add evaluation tests and documented CLI.

**Deliverables:**

-   `evaluation/` as a self-contained module.
-   Versioned datasets.
-   Metric implementations and tests.
-   Benchmark runner.
-   Reports and comparison workflow.
-   Evaluation documentation.

**Exit criteria:**

-   Evaluation can be run independently of normal chat.
-   Metric definitions and denominator conventions are documented.
-   Every run is reproducible from saved configuration and dataset
    version.
-   Failed cases are preserved and visible.
-   No invented or untraceable metric values appear in reports.

### Phase 10 --- Security hardening and adversarial validation

**Goal:** Prove the security model against realistic failure attempts.

Tasks:

-   Add direct and indirect prompt injection test sets.
-   Add cross-user and source-permission leakage tests.
-   Add semantic-cache leakage tests.
-   Add PII and secret leakage tests using synthetic fixtures.
-   Add citation and source metadata authorization tests.
-   Add SSRF adversarial tests.
-   Add malicious document and malformed input tests.
-   Add rate-limit and resource-exhaustion tests.
-   Review audit logging and retention.
-   Run dependency and container vulnerability scans.
-   Fix critical/high severity findings before release.

**Deliverables:**

-   Threat model.
-   Security test suite.
-   Security evaluation report.
-   Remediation log.
-   Release security checklist.

**Exit criteria:**

-   All mandatory authorization and leakage tests pass.
-   No known critical/high security finding remains unresolved.
-   Security report identifies test scope and limitations.
-   Security failures are not hidden by aggregate scores.

### Phase 11 --- Observability, performance, and reliability

**Goal:** Understand production behaviour and failure modes.

Tasks:

-   Add OpenTelemetry traces across API, ingestion, retrieval,
    generation, and agents.
-   Add metrics for latency, errors, provider usage, tokens, cache, and
    ingestion.
-   Add structured logs with correlation IDs.
-   Add dashboards or a lightweight metrics view.
-   Add timeout, retry, backoff, and circuit-breaker behaviour where
    justified.
-   Test provider outage, rate limit, timeout, malformed output, and
    database failure.
-   Run load tests at a realistic small-demo scale.
-   Profile P50/P95 latency and bottlenecks.
-   Document operational runbooks.

**Deliverables:**

-   Telemetry and metrics.
-   Dashboard configuration.
-   Failure-injection tests.
-   Performance report.
-   Runbooks.

**Exit criteria:**

-   A request can be traced across major stages.
-   Provider and database failures produce controlled responses.
-   Performance measurements state test conditions and sample size.
-   No unsupported scale claims are made.

### Phase 12 --- Docker release and AWS deployment

**Goal:** Deliver reproducible local operation and a cost-controlled
cloud demonstration.

Tasks:

-   Harden Dockerfiles and Compose configuration.
-   Separate development and production settings.
-   Add health checks and non-root container execution where supported.
-   Configure production database migrations and backups appropriate to
    the selected deployment.
-   Select AWS architecture based on verified current pricing and
    free-tier eligibility.
-   Configure IAM least privilege.
-   Configure secrets without committing them.
-   Configure HTTPS and secure ingress.
-   Configure logging and monitoring.
-   Deploy only after explicit budget approval.
-   Test recovery, restart, migration, and rollback procedures.
-   Document shutdown and resource deletion to avoid ongoing charges.

**Deliverables:**

-   Reproducible Docker setup.
-   AWS deployment configuration and runbook.
-   Deployment evidence.
-   Cost estimate and cleanup instructions.
-   Public demo only if security and budget allow.

**Exit criteria:**

-   Local Docker deployment works from a clean environment.
-   AWS deployment has an approved cost plan.
-   Secrets are not exposed.
-   Permissions are least-privilege.
-   Operational and cleanup instructions are tested.

### Phase 13 --- Final benchmark, documentation, and portfolio release

**Goal:** Produce credible evidence and a professional project
presentation.

Tasks:

-   Freeze a benchmark dataset version.
-   Run baseline and final configurations.
-   Run retrieval and generation comparisons.
-   Run security suite.
-   Run cache and latency experiments.
-   Save raw per-case results and aggregate reports.
-   Document limitations and unsuccessful experiments.
-   Create architecture diagrams.
-   Write setup, API, evaluation, security, and operations
    documentation.
-   Prepare a concise technical case study and resume bullets based only
    on verified results.
-   Record a product demonstration.

**Deliverables:**

-   Final benchmark report.
-   Security report.
-   Architecture and data-flow diagrams.
-   Complete README and setup guide.
-   Demo workflow.
-   Resume-ready evidence with reproducible references.

**Exit criteria:**

-   Another developer can run the application and evaluation from
    documentation.
-   Reported metrics can be traced to actual run artifacts.
-   Security limitations are explicit.
-   The application demonstrates a meaningful technical intelligence
    workflow beyond document Q&A.

------------------------------------------------------------------------

## 18. Testing strategy

Testing is continuous, not a final phase.

### Unit tests

Test:

-   Chunking boundaries and metadata.
-   Embedding validation.
-   RRF and ranking logic.
-   Precision/recall/MRR/nDCG calculations.
-   Cache key construction and eligibility.
-   Citation validation.
-   Output schema validation.
-   Permission policy decisions.
-   URL validation and SSRF protection.

### Integration tests

Test:

-   PostgreSQL and pgvector operations.
-   Full-text search.
-   Source ingestion and re-ingestion.
-   Permission-filtered retrieval.
-   Cache invalidation.
-   Provider adapters using mocks and controlled test responses.
-   API authentication and authorization.
-   Evaluation runner against a test application instance.

### End-to-end tests

Test:

-   User signs in, ingests a source, and asks a technical question.
-   User compares two authorized sources and receives citations.
-   Reader cannot retrieve an unshared source.
-   Source access is revoked and cached answers are no longer returned.
-   Evaluation suite runs and produces a report.
-   Provider failure returns a controlled error.
-   Malicious website URL is blocked.

### Regression tests

Store representative cases and compare changes in:

-   Retrieval metrics.
-   Generation metrics.
-   Citation quality.
-   Abstention quality.
-   Latency.
-   Cost.
-   Security pass/fail outcomes.

Regression thresholds must be configured based on measured baselines. Do
not set arbitrary universal thresholds before the first benchmark.

------------------------------------------------------------------------

## 19. Documentation requirements

Maintain these documents as the project evolves:

  -----------------------------------------------------------------------------
  Document                                  Purpose
  ----------------------------------------- -----------------------------------
  `PLAN.md`                                 Master scope, architecture, phases,
                                            constraints, and acceptance gates

  `README.md`                               Project overview, quick start,
                                            supported functionality

  `docs/architecture/system-overview.md`    Components and boundaries

  `docs/architecture/data-flow.md`          Ingestion, query, and evaluation
                                            data flows

  `docs/architecture/api-contracts.md`      API contract conventions and links
                                            to OpenAPI

  `docs/decisions/`                         Architecture Decision Records

  `docs/security/threat-model.md`           Threats, mitigations, assumptions,
                                            residual risks

  `docs/security/access-control.md`         Role and document permission model

  `docs/evaluation/metrics.md`              Metric definitions, formulas,
                                            conventions, limitations

  `docs/evaluation/benchmark-protocol.md`   Dataset, experiment, and
                                            reproducibility protocol

  `docs/runbooks/local-development.md`      Local startup and troubleshooting

  `docs/runbooks/deployment.md`             Deployment, rollback, and cleanup
  -----------------------------------------------------------------------------

When a decision changes, update the relevant ADR and this plan. Do not
silently let implementation drift away from the master plan.

------------------------------------------------------------------------

## 20. Architecture decisions and explicit non-goals

### Approved direction

-   Technical intelligence as the primary domain.
-   Documents, websites, and URLs as initial knowledge sources.
-   Detailed answers, comparisons, extraction, reports, and
    evidence-backed recommendations.
-   Three demonstration users with distinct roles and source-level
    permissions.
-   Modular monolith with FastAPI backend.
-   PostgreSQL and pgvector.
-   Dense, lexical, and hybrid retrieval.
-   RRF, configurable Top-K, and optional reranking.
-   Exact and semantic caching with authorization-aware isolation.
-   Orchestrator with retrieval, analysis, and response agents.
-   Separate evaluation module within this repository.
-   Docker reproducibility and cost-reviewed AWS deployment.
-   Hosted models; no local model requirement.
-   Paseo multi-agent system for development coordination and
    implementation.

### Deferred until evidence justifies them

-   Graph RAG and knowledge graphs.
-   Fine-tuning and custom model training.
-   Autonomous external actions.
-   Dynamic multi-agent swarms.
-   Kubernetes and service mesh.
-   Kafka or other distributed event infrastructure.
-   Microservices.
-   Complex enterprise SSO.
-   Public multi-tenant SaaS features.
-   Large-scale web crawling.
-   Custom vector database.
-   Self-hosted LLM inference.

### Non-negotiable constraints

1.  Security and authorization must not be sacrificed for retrieval
    quality or convenience.
2.  No private source content may be sent to a model unless the user is
    authorized and the provider/data handling is understood.
3.  No cache result may bypass authorization.
4.  No unsupported claim may be presented as verified source fact.
5.  Evaluation results must be reproducible and honest.
6.  No fabricated benchmark values or resume claims.
7.  No paid cloud resource may be provisioned without approval.
8.  No placeholder implementation or fake success path.
9.  No phase is considered complete without its acceptance criteria and
    test evidence.
10. Every implementation must include an explanation suitable for the
    project owner's learning.

------------------------------------------------------------------------

## 21. Definition of done

The project is ready for portfolio release only when:

-   The three accounts can sign in and demonstrate their distinct
    permissions.
-   Users can ingest supported documents and public URLs safely.
-   The application can answer real technical questions across multiple
    sources.
-   Hybrid retrieval, ranking, context construction, and citations work.
-   Comparison, extraction, report, and recommendation modes work.
-   Insufficient evidence leads to appropriate abstention.
-   Semantic caching improves a measured workload without leaking or
    serving invalid stale answers.
-   Security tests cover unauthorized retrieval, cache isolation, prompt
    injection, PII/secret leakage, and SSRF.
-   The separate evaluation module calculates and reports retrieval and
    generation metrics.
-   Benchmark configurations and datasets are versioned.
-   Results include per-case evidence and can be reproduced.
-   Docker setup works from documented instructions.
-   AWS deployment is completed only under an approved cost plan.
-   Logs, traces, errors, and performance measurements are useful and
    privacy-conscious.
-   README, architecture documentation, evaluation protocol, and
    security limitations are complete.
-   Resume claims are derived from verified experiments and actual
    shipped functionality.

------------------------------------------------------------------------

## 22. Instructions for the first Paseo session

Do not ask Paseo to build the entire project in one prompt.

The first session should be planning and verification only.

1.  Read this complete `PLAN.md`.
2.  Summarize the product goal, architecture, constraints, user roles,
    and phased roadmap.
3.  Identify contradictions, missing decisions, technical risks, and
    dependencies.
4.  Verify the local development environment and current tool/provider
    documentation where necessary.
5.  Propose the initial architecture decision records and exact Phase 0
    tasks.
6.  Do not create application code, provision cloud resources, install
    paid services, or change the approved stack.
7.  Return a concise implementation-readiness report and wait for
    project-owner approval.

After Phase 0 is approved, implement one phase at a time. Before each
phase, explain its objective, files, dependencies, and acceptance
criteria. During implementation, use the development agents according to
the file ownership and review rules above.

**The project owner is learning the system while building it. Every
implementation handoff must explain the concepts, functions, methods,
data flow, trade-offs, and tests.**

------------------------------------------------------------------------

## 23. Final project principle

Build a system that can demonstrate---not merely claim---that it
retrieves the right evidence, respects user permissions, produces
grounded technical analysis, handles uncertainty, and improves under
measured engineering changes.

A smaller system with defensible retrieval metrics, security tests,
reproducible benchmarks, and clear architecture is stronger than a large
system full of unvalidated features.

**PLAN.md is the starting contract. Implementation begins only after
Phase 0 review and approval.**
