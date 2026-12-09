"""Standalone portfolio demonstration: exact-version approval and duplicate prevention.

This is an original, simplified educational example, not production code.
No external APIs, credentials or network access are required.
Run: python examples/approval_gate.py
"""
from dataclasses import dataclass, field


@dataclass
class ApprovalGate:
    approved: dict[str, str] = field(default_factory=dict)
    submitted: set[tuple[str, str, str]] = field(default_factory=set)

    def approve(self, production: str, version: str) -> None:
        self.approved[production] = version

    def reserve(self, production: str, version: str, platform: str) -> bool:
        """Reserve a submission only for an approved version, once per platform."""
        key = (production, version, platform)
        if self.approved.get(production) != version or key in self.submitted:
            return False
        self.submitted.add(key)
        return True


if __name__ == "__main__":
    gate = ApprovalGate()
    assert not gate.reserve("episode-1", "v1", "youtube")
    gate.approve("episode-1", "v1")
    assert gate.reserve("episode-1", "v1", "youtube")
    assert not gate.reserve("episode-1", "v1", "youtube")
    assert not gate.reserve("episode-1", "v2", "youtube")
    gate.approve("episode-1", "v2")
    assert not gate.reserve("episode-1", "v1", "instagram")
    assert gate.reserve("episode-1", "v2", "youtube")
    print("All approval gate demonstration checks passed.")
