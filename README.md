# Thomas Alderman | Applied AI & Automation

**Independent AI systems builder · U.S. Navy veteran · UT Austin government and economics background**

[![Portfolio checks](https://github.com/Rooster7777777/AI-Engineering-Portfolio/actions/workflows/portfolio-tests.yml/badge.svg)](https://github.com/Rooster7777777/AI-Engineering-Portfolio/actions/workflows/portfolio-tests.yml)

**For technical reviewers:** [Start here](docs/technical-review-guide.md) · [MSATS system design](docs/msats-system-design.md) · [Studio system design](docs/studio-system-design.md) · [Experiment and incident analysis](docs/msats-experiment-review.md)

I design and develop AI-assisted software systems that connect research, decision-making, automation and business operations. My work emphasizes structured outputs, deterministic controls, reproducible experiments, and human approval for consequential actions.

[Public website](https://tomgoldmedia.com) | [Technical case studies](#selected-projects) | [Engineering evidence](docs/engineering-evidence.md) | [Runnable demonstrations](examples/README.md)

## Selected projects

| Project | Engineering focus | Evidence |
|---|---|---|
| [MSATS](projects/msats.md) | Multi-agent research, evidence lineage, governance, model gateway | 15-agent synthetic workflow; five model-backed research seats evaluated |
| [Tom Gold Media Studio](projects/tom-gold-media.md) | Full-stack application, render orchestration, OAuth, publishing state | Local Windows workflows; documented benchmarks and mocked API testing |
| [Trading automation](projects/trading-automation.md) | Broker APIs, strategy experiments, risk controls | Practice-account research and independent tooling |
| [Tom Gold Media website](projects/website.md) | Static site generation, deployment, privacy and integration support | [Live website](https://tomgoldmedia.com) |
| [Intelligent Care Alliance](projects/business-operations.md) | Financial administration and AI business operations | Professional experience; no employer code or data |

## Engineering evidence at a glance

| Measurement | Documented result |
|---|---|
| Structured AI experiment | 39/41 valid model attempts across 5 synthetic scenarios |
| Evidence integrity | All 5 decision-record hash chains verified in that run |
| Local media workflow | 10-video browser smoke test, no console errors reported |
| Incremental render | 10.4 seconds versus 186 seconds for a full benchmark render |
| Local speech recognition | 10–17× real-time GPU transcription on synthetic speech |

These are historical, project-reported measurements, not independent certifications. See [measurement context and limitations](docs/engineering-evidence.md). No investment performance claims are made.

## Architecture philosophy

```mermaid
flowchart LR
    A[Inputs and requirements] --> B[AI-assisted analysis or production]
    B --> C[Structured outputs]
    C --> D[Deterministic validation]
    D --> E{Acceptance gate}
    E -->|Reject or revise| B
    E -->|Pass| F[Human approval or bounded decision]
    F --> G[Audit record and feedback]
```

Across both flagship projects, the recurring pattern is to separate probabilistic AI outputs from deterministic validation, restrict authority, record decisions and make failure visible.

## Technical capabilities

| Area | Technologies and patterns used in my projects |
|---|---|
| AI systems | Multi-agent orchestration, mock providers, structured JSON, adversarial review, model budgets |
| Application development | Python, FastAPI, React, TypeScript, Vite, Tailwind, SQLite |
| Integrations | REST APIs, OAuth 2.0, PKCE, platform-specific adapters, broker practice APIs |
| Reliability | State machines, idempotency, persistent queues, retries, fail-closed checks, audit trails |
| Media | FFmpeg, Faster-Whisper, Pillow, Kokoro, local Ollama models, scene caching |
| Delivery | Git branches, test suites, browser smoke tests, Cloudflare static hosting |

## Explore the engineering work

- [MSATS: detailed system design and model governance](docs/msats-system-design.md)
- [MSATS: experimental evaluation and incident analysis](docs/msats-experiment-review.md)
- [Studio: full-stack design and failure handling](docs/studio-system-design.md)
- [Engineering evidence and limitations](docs/engineering-evidence.md)
- [Design decisions and trade-offs](docs/design-decisions.md)
- [Safety and reliability patterns](docs/safety-and-reliability.md)
- [Runnable Python examples and tests](examples/README.md)

## About my contribution

I lead the project direction, architecture requirements, acceptance criteria, iteration and evaluation, using AI coding tools extensively to assist implementation. My professional background includes aviation electronics in the Navy and financial/administrative work at Intelligent Care Alliance. I am pursuing roles in applied AI, automation, implementation, technical operations and solutions-oriented work.

This public portfolio is a deliberately sanitized companion to private development repositories. The code samples are newly written educational reconstructions, not production source. I welcome technical walkthroughs of my actual projects during interviews.
