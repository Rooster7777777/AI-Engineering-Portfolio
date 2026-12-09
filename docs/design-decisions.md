# Engineering design decisions

These are public-safe summaries of design choices documented in the underlying projects.

| Decision | Rationale | Trade-off |
|---|---|---|
| Deterministic checks around AI outputs | Bound authority and verify facts independently | More schema design and explicit rules |
| Separate research and control planes | Prevent a persuasive model response from becoming unrestricted execution | More interfaces and governance |
| Read-only Mission Control | Observation should not confer order or risk authority | Operators need a distinct control interface |
| Synthetic scenarios before real data | Reproducible failure cases and lower risk | Limited external validity |
| Local-first media processing | Cost control, direct access to render assets, privacy | Workstation capacity and availability constraints |
| Version-specific editorial approval | Avoid publishing unreviewed edits | Review must be repeated for material changes |
| Manifest-based ingestion | Decouple render engines from production library | Schema compatibility and incomplete-file handling |
| Persistent publication queue | Recover from restart and distinguish failure states | Requires state reconciliation and duplicate protection |
| Official APIs and OAuth | Scoped authorization and supported integration paths | Platform review, token expiry and API limits |
| Static website separate from application | Minimal public attack surface and maintainable deployment | No server-side application features |

## Lessons

A model's fluency is not an acceptance test. A successful mocked integration is not a successful production integration. A retry is not automatically safe: the previous operation might already have succeeded externally. Strong systems make these distinctions explicit.

The most useful design finding in the MSATS experiment was a policy ambiguity, not a higher model score. In the studio, cache reuse made iteration faster without requiring a new rendering engine. Both projects illustrate the value of measuring the actual bottleneck before expanding scope.
