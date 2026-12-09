# Tom Gold Media Studio

**Purpose:** Bring independent media creation, review, publishing and analytics into a single workflow instead of managing separate tools and files manually.

## Architecture

```mermaid
flowchart TD
 A[Script and media production] --> B[Render and asset manifest]
 B --> C[Production library]
 C --> D[Version-specific review]
 D -->|Revision| A
 D -->|Approved| E[Publishing queue]
 E --> F[Official platform API or manual posting]
 F --> G[Analytics and feedback]
```

The application uses a React/TypeScript frontend, FastAPI backend, SQLite database and FFmpeg rendering. Local transcription and optional local AI provide additional assistance. The studio architecture supports importing independently rendered videos through manifests, tracking assets and revisions, and recording approval before publishing.

## My contribution and approach

- Defined the product goal and coordinated AI-assisted development around it.
- Established a unified production library and a review workflow that distinguishes render versions.
- Worked on platform integrations and authentication for YouTube, TikTok, Instagram and X.
- Prioritized safe dry runs, explicit human approval, duplicate prevention and recovery from failures.
- Established the brand and began producing and publishing original short-form educational and curiosity-driven content.

## Status and limitations

The local studio and media rendering workflows exist. Platform publishing integrations are at different stages of configuration, approval and live validation; I do not claim fully autonomous production or verified live posting across every platform. The project intentionally keeps editorial approval with a human.

**Public work:** [Tom Gold Media](https://tomgoldmedia.com).

The production source and internal business workflows are private. This document is a high-level architectural overview.
