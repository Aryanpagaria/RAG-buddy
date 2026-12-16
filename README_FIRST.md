# Add these files to the Technical Intelligence RAG repository

1. Copy `agents/` into the repository root.
2. Copy `docs/project/` into the repository's `docs/project/` directory.
3. Merge the supplied `.gitignore` into the repository root `.gitignore`. If a `.gitignore` already exists, preserve its entries and add these rules rather than overwriting it.
4. Keep `PLAN.md` at the repository root. It remains the authoritative product specification.
5. Configure Paseo with one Main Agent and four specialist agents. Use each Markdown file as the corresponding agent's instruction source. The exact clicks and configuration fields depend on the installed Paseo version; do not create guessed JSON/YAML settings files.

## First instruction to Main Agent

Read `PLAN.md`, `agents/MAIN_AGENT.md`, all four specialist agent files, `docs/project/AGENT_WORKFLOW.md`, `docs/project/PHASE_ROADMAP.md`, and inspect the repository. Do not write application code yet. Return the architecture understanding, agent responsibilities, file ownership map, Phase 0 checklist, dependencies, risks, and decisions requiring human approval. Wait for approval.

## Important

The agent instruction Markdown files are project source and should be committed to Git. Only machine-local Paseo runtime state is ignored. Do not ignore the `agents/` directory or these Markdown files.
