"""Independent public lab: evidence-gated AI decisions with no external services."""
from dataclasses import dataclass
from enum import Enum


class Outcome(str, Enum):
    ALLOW_REVIEW = "allow_review"
    ABSTAIN = "abstain"
    REJECT = "reject"


@dataclass(frozen=True)
class Claim:
    evidence_id: str
    asserted_value: str


@dataclass(frozen=True)
class Review:
    claims: tuple[Claim, ...]
    blocking_objection: bool = False
    conflicted: bool = False


@dataclass(frozen=True)
class Decision:
    outcome: Outcome
    reason: str


def evaluate(review: Review, evidence: dict[str, str], *, expired: bool = False) -> Decision:
    """Fail closed. Passing this lab's gate is not authorization to act."""
    if expired:
        return Decision(Outcome.REJECT, "expired")
    if review.blocking_objection:
        return Decision(Outcome.REJECT, "unresolved objection")
    if review.conflicted:
        return Decision(Outcome.ABSTAIN, "conflicting analysis requires review")
    if not review.claims:
        return Decision(Outcome.ABSTAIN, "missing claims")
    for claim in review.claims:
        if claim.evidence_id not in evidence:
            return Decision(Outcome.ABSTAIN, "unknown evidence")
        if evidence[claim.evidence_id] != claim.asserted_value:
            return Decision(Outcome.REJECT, "claim contradicts evidence")
    return Decision(Outcome.ALLOW_REVIEW, "claims verified; human review still required")


if __name__ == "__main__":
    facts = {"test-1": "available"}
    print(evaluate(Review((Claim("test-1", "available"),)), facts))
    print(evaluate(Review((Claim("unknown", "available"),)), facts))
