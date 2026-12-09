# Engineering evidence and measurement context

These figures are selected from the private project development records. They are project-reported historical observations, not independent audits or a new execution of the private test suites.

## MSATS: model-backed synthetic committee, October 16, 2026

| Metric | Result | Interpretation |
|---|---|---|
| Valid model outputs | 39/41 attempts (95.1%) | Includes retries; small synthetic sample |
| Claim checks | 109 claims, 24 unverified | Verification can catch or withdraw unsupported outputs |
| Decision record integrity | 5/5 hash chains verified | Integrity of stored records, not truth of content |
| Permission violations | 0 reported | Limited to exercised scenarios |
| Invented references | 0 reported | Limited to the run's checks |
| Acceptance criteria | Not all met | Policy gap and scenario criterion issue identified |

A separate provenance issue in memorandum wording was identified during verification. This is a research experiment, not a broker-connected live trading trial. No return, Sharpe ratio or profitability claim is supported by these measurements.

## Tom Gold Media Studio: development records, December 7–8, 2026

| Measurement | Reported observation | Context |
|---|---|---|
| UI smoke test | 10 videos, no console errors | Local browser workflow |
| Full animation render | 186 seconds | 62.9-second benchmark, CPU rendering |
| Incremental scene edit | 10.4 seconds | 2 scenes redrawn, 9 reused |
| GPU speech recognition | 10–17× real time | Synthetic speech, local GPU |
| CPU speech recognition | 3.3× real time | Synthetic speech |
| GPU word error rate | 2.6–2.7% | Synthetic speech with known ground truth |
| Publishing queue | Tested using mocked platform APIs | Not evidence of live upload success |

The incremental workload took roughly 94% less elapsed time than the full benchmark, but it performs substantially less work. It demonstrates the value of cache reuse, not a universal optimization factor.

## Evidence maturity

- **Documented implementation:** private code/module structure and development records exist.
- **Recorded test:** a historical run or test result is documented.
- **Synthetic or mocked validation:** controlled inputs or simulated external services; not live-world validation.
- **Public demonstration:** the website and released media can be viewed independently.
- **Planned:** intended architecture or future work, not a completed capability.

Public example code in this repository is an independent educational reconstruction. It is not a production source extract and does not establish that the private implementation has the same internals.
