# MSATS — experiment review and incident analysis

## Question

Can a constrained five-seat model-backed committee participate in a synthetic research workflow while preserving structured output validity, claim verification, evidence integrity and authority boundaries?

## Method

The initial offline committee employed fixed mock responses. A subsequent phase activated only the red team; the next activated the CIO, macro, bull, bear and red team. The deterministic referee, policy, portfolio and risk functions remained separate. The recorded five-seat experiment on October 16, 2026 used five labelled synthetic scenarios.

## Results

| Check | Recorded outcome |
|---|---|
| Output validity | 39/41 attempts, about 95.1% |
| Claim verification | 109 checked; 24 unverified and caught or withdrawn |
| Evidence integrity | Five out of five decision chains verified |
| Permission or invented-reference violations | None reported in exercised checks |
| Expected scenario outcomes | Not all criteria met |

A provider outage and malformed response were retried. The sample is small, synthetic and insufficient to infer general model reliability.

## Finding A — policy ambiguity

A research stance classified as conflicted did not trigger the same rejection condition as a directional contradiction, despite verified adverse evidence. The model's classification was not necessarily wrong; the control policy had an uncovered case.

**Engineering response:** identify the policy gap explicitly; distinguish ambiguity from model failure; require review of rule changes and add regression scenarios before treating any correction as validated. This is a finding, not a claim that the policy has since been fixed.

## Finding B — provenance incident

A memorandum generator originally created for mock runs retained static language that incorrectly described real-model outputs as scripted. Underlying typed records and hash-chain checks remained correct.

| Incident dimension | Documented handling |
|---|---|
| Detection | Re-verification of stored experiment artifacts |
| Containment | Flag affected historical records; preserve the sealed originals |
| Root cause | Hard-coded provenance prose inherited from mock mode |
| Proposed correction | Derive provenance wording from actual record metadata |
| Regression | Test that model-generated text is not described as mock output |
| Change status | Fix documented as ready for review at the incident checkpoint |

The most important lesson is that a cryptographically intact record can still contain a semantic error. Integrity verification is necessary but not sufficient for factual or provenance correctness.

## Evaluation discipline

A reproducible workflow distinguishes input fixtures, model outputs, deterministic checks, policy outcomes and presentation. Replaying stored outputs can reveal errors without new model spending; it cannot reproduce the stochastic model-generation process itself. An unexpected outcome is not automatically a model defect, and a passed test is not a guarantee beyond the scenario it exercises.

Source basis: private A2 results, model-activation decision record and memorandum-provenance incident report. Public text is a sanitized summary. No source code, private signals or account data are reproduced.
