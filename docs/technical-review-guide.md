# Technical reviewer guide

## Five-minute review

1. Read the root overview and the two flagship case studies.
2. Inspect the [MSATS design review](msats-system-design.md) and [experiment/incident review](msats-experiment-review.md).
3. Inspect the [Studio design review](studio-system-design.md).
4. Run the dependency-free [public labs](../examples/README.md) and inspect the GitHub Actions history.

## Questions I welcome

| Topic | Discussion |
|---|---|
| AI orchestration | Why independent hypotheses, adversarial review and deterministic decisions are separate |
| Evaluation | How synthetic fixtures help, and what they cannot establish |
| Provenance | Why record integrity and semantic correctness are different |
| Reliability | Why retries, idempotency and ambiguous external outcomes need different handling |
| Security | How scoped access, version-specific approval and credential separation reduce risk |
| Economics | How budget controls and incremental compute affect operating costs |
| Product delivery | How I turn requirements into AI-assisted implementation tasks and acceptance criteria |

## Evidence labels

- **Private implementation:** underlying code or project documentation inspected in the source repositories.
- **Recorded result:** historical project-reported experiment or benchmark.
- **Public lab:** new simplified implementation created with AI assistance to explain a pattern.
- **Target design:** intended architecture; not evidence of complete deployment.

My role has been project direction, requirements, architecture decisions, evaluation and iterative AI-assisted development. I am happy to explain the implementation and its limitations, and to show private working demonstrations where appropriate. The original projects remain private.
