# Safety, reliability and governance

## Common failure modes

| Failure | Control pattern |
|---|---|
| Unsupported AI assertion | Structured evidence references and independent validation |
| Malformed model response | Schema validation, bounded retries and fail-closed behavior |
| Missing input | Explicit abstention or rejection |
| Unauthorized action | Least privilege and separation of reasoning from execution |
| Stale approval | Bind approval to exact version |
| Duplicate publication | Stable idempotency identity, persistent state and reconciliation |
| Expired authorization | Reconnect workflow rather than silent repeated attempts |
| Incomplete render | Stable-file check and manifest validation |
| Process restart | Persistent queue and durable records |
| Misleading analytics | Record measured or explicitly manual numbers, not fabricated metrics |

## Verification strategy

1. Unit checks for invariants and state transitions.
2. Synthetic fixtures for expected success and failure paths.
3. Mocked external APIs for retry, authorization and error cases.
4. Browser smoke tests for end-to-end user workflows.
5. Separately scoped live validation before claiming production readiness.

## Boundaries

No public repository file contains production credentials, broker account identifiers, private client records or proprietary strategy parameters. The private applications and their histories have not been subject to a complete public security audit; this portfolio therefore does not claim they are free from vulnerabilities.

Hash chains are tamper-evident only relative to a trusted reference or seal. Local in-memory examples are not distributed transaction systems. External side effects require reconciliation, persistence and authorization checks beyond a simple demonstration.
