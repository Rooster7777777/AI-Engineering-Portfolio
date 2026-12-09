# MSATS | Multi-agent AI research and decision governance

**Problem:** A single model can generate a persuasive investment thesis without reliably checking facts, accounting for contrary evidence or respecting risk boundaries. MSATS explores an alternative: a governed research workflow where independent reasoning is evaluated by deterministic controls.

**Status:** Experimental. An offline 15-agent workflow and a five-seat model-backed experiment are documented in the private development branches. The broader organizational architecture is a design, not a claim of 63 live autonomous agents.

## System architecture

```mermaid
flowchart TD
 S[Locked evidence snapshot] --> C[Candidate construction]
 C --> P[Deterministic prefilter]
 P --> M[Macro research]
 P --> Q[Quant analysis]
 M --> B[Independent bull thesis]
 Q --> B
 M --> H[Independent bear thesis]
 Q --> H
 B --> R[Red team]
 H --> R
 R --> X[Bounded rebuttal]
 X --> F[Deterministic factual referee]
 F --> K[Committee rules]
 K --> I[CIO recommendation]
 I --> L[Portfolio review]
 L --> V[Independent risk gate]
 V --> A[Sealed decision and audit]
 A --> D[Read-only Mission Control]
 K -->|Insufficient evidence| A
 V -->|Veto| A
```

The organization design covers 11 departments and a role registry that evolved from 62 to 63 roles. The first functioning committee slice uses 15 agents; five reasoning seats are model-backed in the A2 experiment and other seats are deterministic. Role assignment, permitted inputs and outputs, communication scope, timeout and evaluation responsibilities are defined explicitly.

## Technical components

| Component | Responsibility |
|---|---|
| Evidence store | Append-only records with hash-chain integrity; locked input snapshots |
| Agent framework | Typed records, role registry, bounded communication and retries |
| Model gateway | Provider abstraction, policy enforcement and usage accounting |
| Referee | Checks claimed facts against stored evidence and identifies contradictions |
| Committee | Deterministic admissibility rules rather than a popularity vote |
| Risk | Independent hypothetical authorization/veto boundary |
| Mission Control | Read-only event visualization and replay; no order-control authority |
| Broker connector | Separate practice-data integration; outside synthetic experiment execution |

### Workflow and authority

Independent bull/bear work is completed before cross-examination to reduce anchoring. Red-team objections are targeted at specific claims; rebuttal is bounded. The referee verifies evidence before the committee evaluates admissible outcomes. Model recommendations cannot bypass the independent deterministic risk gate. Terminal outcomes include abstention, rejection and expiry, not only approval.

```mermaid
sequenceDiagram
 participant O as Orchestrator
 participant A as Research seats
 participant R as Red team
 participant F as Referee
 participant G as Rules and risk
 participant E as Evidence store
 O->>E: Lock snapshot
 O->>A: Assign scoped tasks
 A-->>O: Structured theses
 O->>R: Request critique
 R-->>O: Claim-level objections
 O->>A: Bounded rebuttal
 A-->>F: Revised claims
 F-->>G: Verification results
 G-->>E: Terminal decision and audit record
```

## Decision DNA and observability

The decision record is intended to make an outcome inspectable: evidence, agent outputs, objections, rule results and the final decision are linked. A verified hash chain provides tamper-evidence for the recorded sequence; it does not guarantee that the underlying evidence is true. Mission Control projects durable events into a read-only timeline, with ordering and replay semantics.

## Recorded experiment: October 16, 2026

Five synthetic scenarios exercised the five model-backed reasoning seats. Private experiment documentation records:

- 39 of 41 attempts produced valid output (approximately 95%); an outage and a malformed response were retried.
- 109 claims were reviewed; 24 were unverified and were withdrawn or caught.
- All five decision-record hash chains verified.
- No permission violations or invented references were reported under the experiment checks.
- A criterion was not met, and the run exposed a committee-policy gap in how conflicting analysis was treated. A separate memorandum-provenance issue was also identified in verification.

This is useful engineering evidence precisely because the run surfaced flaws. It is **not** proof of profitable trading or production readiness. All scenarios were synthetic; the underlying run was not a live execution system.

## My role

I directed the organizational architecture, decision governance, testing milestones and scope boundaries; used AI-assisted development to build the system in stages; reviewed experimental findings and prioritized further validation. The public diagrams simplify the actual implementation without exposing private strategy parameters, prompts or source code.

Related: [engineering evidence](../docs/engineering-evidence.md) · [illustrative evidence-chain code](../examples/evidence_chain.py)

## Further technical reading

- [System design and control boundaries](../docs/msats-system-design.md)
- [Experiment review and incident analysis](../docs/msats-experiment-review.md)
- [Independent policy gate demonstration](../examples/policy_gate.py)
