# Tom Gold Media Studio — full-stack system design

## Problem and constraints

A local workstation must support multiple media production workflows without requiring every renderer to share the same internal implementation. The system must avoid ingesting incomplete assets, publishing unapproved revisions, repeating external side effects and confusing estimated engagement with measured outcomes.

## Component responsibilities

| Boundary | Responsibilities |
|---|---|
| React/TypeScript UI | Production library, version review, integration status, publishing and analytics |
| FastAPI service | Validate requests and coordinate local services |
| Manifest ingestion | Identify production, version, assets and provenance |
| SQLite | Persist records, publication state, logs and metrics |
| Render subsystem | FFmpeg encoding, animation and narration, scene-level cache |
| QA subsystem | Technical probes, platform-specific validation and human review checklist |
| Platform adapters | Translate approved work into official API operations |
| Credential storage | Separate OAuth material from source and normal data records |
| Storage manager | Discovery, local/cloud assets and verified cleanup |

## Manifest as a renderer-independent interface

A normalized production manifest carries production identity, version metadata, asset descriptions and relative paths. A renderer can notify the service after completion, or discovery can recover finished work from watched folders after restart.

Illustrative, non-production data:

```json
{
  "production": {"id": "demo-episode", "title": "Example"},
  "version": {"label": "v2", "status": "complete"},
  "assets": [
    {"kind": "video", "path": "demo.mp4"},
    {"kind": "captions", "path": "demo.srt"}
  ]
}
```

The real manifest has its own validation rules and additional fields; this snippet is not its wire format.

## Publication and failure handling

```mermaid
sequenceDiagram
 participant U as Reviewer
 participant S as Studio API
 participant Q as Persistent queue
 participant A as Platform adapter
 participant P as External API
 U->>S: Approve exact version
 U->>S: Confirm publication
 S->>Q: Persist intent and identity
 Q->>A: Execute permitted mode
 A->>P: Authorized API call
 alt Confirmed success
 P-->>A: External reference
 A-->>Q: Persist result
 else Authorization expired
 P-->>A: Authorization failure
 A-->>Q: Reconnect required
 else Ambiguous failure
 A-->>Q: Reconcile before retry
 end
```

The sequence summarizes desired robust behavior; not every ambiguous network failure has been independently tested live. The private documentation reports mock tests for retries, duplicates, authorization expiry and restart recovery.

## Performance architecture

Scene caching avoids redoing all animation work after a localized edit. For the recorded benchmark, a full 62.9-second video took 186 seconds to render, while a later incremental workload took 10.4 seconds with nine cached scenes reused. Cache keys in a robust design must account for dependencies and changed content; an example lab illustrates the concept, not the private cache format.

Local speech recognition uses GPU acceleration when available and CPU fallback when required. Word-level timing supports captions and cut alignment. Synthetic benchmark results are documented in [engineering evidence](engineering-evidence.md).

## Validation and release boundaries

- Automated media checks do not replace editorial review.
- A dry run is not a live publish.
- Mocked adapter tests do not establish external account authorization or API availability.
- Approval is bound to a version; materially changed content requires review.
- Real metrics are recorded as observed or explicitly manual, rather than fabricated.

The public website is deployed separately from the private workstation application. The source, OAuth secrets, client data and internal campaign details are excluded from this portfolio.

See [case study](../projects/tom-gold-media.md), [public examples](../examples/README.md) and [design trade-offs](design-decisions.md).
