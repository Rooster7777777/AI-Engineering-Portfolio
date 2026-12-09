# MSATS — Multi-agent investment research system

**Purpose:** Explore whether structured, adversarial AI research can improve the transparency and consistency of investment reasoning compared with a single model producing an unchallenged opinion.

## Design

```mermaid
flowchart TD
 A[Research inputs] --> B[Macro and market analysis]
 B --> C[Bull case]
 B --> D[Bear case]
 C --> E[Independent challenge and falsification]
 D --> E
 E --> F[Decision committee]
 F --> G[Risk and evidence gates]
 G --> H[Documented decision or no action]
```

The design separates research, competing interpretations, adversarial review and decision governance. A decision record captures assumptions, evidence, objections and the rationale for an outcome. A no-action result is a valid decision rather than a system failure.

## My contribution and approach

- Developed the organizational architecture, agent responsibilities and decision boundaries.
- Designed a staged development process with validation gates before expanding functionality.
- Worked on a multi-agent committee and mechanisms for challenging unsupported conclusions.
- Designed the Decision DNA concept to preserve the reasoning behind decisions for later review.
- Explored how simulation and risk controls could be used to evaluate the system before any broader deployment.

## Status

Experimental research and staged development, not a commercial investment product. Architecture, governance, agent-framework and red-team development are maintained in private branches. No claims are made about validated investment returns or production readiness.

The proprietary research, prompts, strategy details and source code are intentionally not published here.
