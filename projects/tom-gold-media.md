# Tom Gold Media Studio | AI-assisted media production platform

**Problem:** Short-form video production spans research, narration, rendering, files, review, publishing and analytics. Separate tools make it difficult to know which asset is current, what was approved and whether a post succeeded.

**Solution:** A local-first application that combines multiple production methods with a versioned library, quality assurance and a controlled publication workflow.

## Stack

| Layer | Technologies |
|---|---|
| Frontend | React, TypeScript, Tailwind |
| API | Python, FastAPI |
| Persistence | SQLite with WAL |
| Media processing | FFmpeg, FFprobe, Pillow |
| Local AI | Faster-Whisper, optional Ollama, Kokoro narration |
| Integration | REST, OAuth 2.0/PKCE, platform adapters |
| Storage | Local files and Google Drive workflows |
| Deployment | Windows workstation, GPU/CPU encoding paths |

## Component architecture

```mermaid
flowchart LR
 subgraph Production
 R[Render engines] --> M[Asset manifest]
 W[Watched folders] --> M
 end
 M --> I[Ingestion service]
 I --> DB[(Versioned library)]
 DB --> Q[Automated media QA]
 Q --> H[Human review]
 H -->|Revision| R
 H -->|Approved version| P[Persistent publishing queue]
 P --> Y[YouTube adapter]
 P --> T[TikTok adapter]
 P --> G[Instagram adapter]
 P --> X[X adapter]
 P --> L[Publication audit]
 Y --> A[Metrics snapshots]
 T --> A
 G --> A
 X --> A
```

A manifest links a production, version, assets and provenance. Discovery avoids ingesting a file while it is still being written. Ingestion references existing assets instead of moving them. The application separates production identity from immutable review versions, so a later edit requires a new review.

## Publication lifecycle

```mermaid
stateDiagram-v2
 [*] --> PendingReview
 PendingReview --> RevisionRequested
 RevisionRequested --> PendingReview: new version
 PendingReview --> Approved
 Approved --> Queued
 Queued --> DryRun
 Queued --> PrivateTest
 Queued --> LiveAttempt
 LiveAttempt --> Published
 LiveAttempt --> RetryableFailure
 RetryableFailure --> Queued
 LiveAttempt --> ReconnectRequired
 ReconnectRequired --> Queued: renewed authorization
```

This is a simplified conceptual lifecycle, not the exact database enum. The implementation documents a persistent queue, duplicate guards, restart recovery, per-platform retry, authentication-expiry handling and audit logs. Live publication requires explicit approval of the version; dry runs do not publish. Adapter behavior was tested against mocked official APIs. Real platform authorization and uploads need separate verification.

## Quality assurance and AI

- FFprobe and FFmpeg verify decodability, duration, aspect ratio, resolution and audio properties.
- Automated checks cover caption readability, loudness, black frames and platform compatibility.
- Human judgment remains necessary for editorial claims, creative quality, metadata accuracy and approval.
- Local transcription supports word-level timing, voice activity detection and GPU-to-CPU fallback.
- Clip ranking combines interpretable signals rather than representing a score as guaranteed engagement.
- Scene-level caching allows an edit to invalidate only affected content instead of always rendering everything.

## Recorded benchmarks

The private development status records the following on a local Windows workstation (GTX 1650 SUPER for applicable tasks):

| Experiment | Recorded result |
|---|---|
| Browser workflow | 10 videos produced through the UI; no console errors reported |
| Full animation render | 186 seconds for a 62.9-second benchmark |
| Re-render after scene edit | 10.4 seconds; 2 scenes redrawn, 9 reused |
| Local GPU transcription | 10–17× real time on synthetic speech |
| CPU transcription | 3.3× real time on synthetic speech |
| GPU transcription word error rate | 2.6–2.7% on synthetic speech with ground truth |

The full versus incremental render comparison is a workload-specific result, not a generalized speed guarantee. Synthetic speech tests are not representative of every speaker or recording environment.

## Security and operational boundaries

Credentials are separated from the repository and application database in the documented design; Windows-protected credential storage is used. Official platform APIs and scoped authorization are preferred over browser automation. Cleanup operations have verification and audit requirements. Manual posting and test modes remain available when platform approval is incomplete.

## My role

I established the product requirements, brand, production workflows, review gates and platform integration goals; directed AI-assisted implementation and iterative testing; and started publishing original content. The application is functioning locally, while live multi-platform integration and deployment validation remain ongoing.

[Public brand website](https://tomgoldmedia.com) · [Engineering evidence](../docs/engineering-evidence.md) · [Example approval gate](../examples/approval_gate.py)

## Further technical reading

- [Full-stack system design](../docs/studio-system-design.md)
- [Independent incremental scene cache demonstration](../examples/scene_cache.py)
