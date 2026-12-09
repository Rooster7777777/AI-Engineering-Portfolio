"""Illustrative hash-linked audit records; not private MSATS source."""
import hashlib
import json


def digest(record):
    return hashlib.sha256(json.dumps(record, sort_keys=True,
        separators=(",", ":"), allow_nan=False).encode()).hexdigest()


def append(chain, payload):
    record = {"index": len(chain), "previous": chain[-1]["hash"] if chain else "GENESIS",
              "payload": payload}
    # Round-trip to isolate the stored payload from caller mutation.
    record = json.loads(json.dumps(record, allow_nan=False))
    chain.append({**record, "hash": digest(record)})
    return chain[-1]["hash"]


def verify(chain, trusted_seal):
    previous = "GENESIS"
    for index, entry in enumerate(chain):
        record = {k: v for k, v in entry.items() if k != "hash"}
        if record.get("index") != index or record.get("previous") != previous:
            return False
        if digest(record) != entry.get("hash"):
            return False
        previous = entry["hash"]
    return previous == trusted_seal


if __name__ == "__main__":
    events = []
    append(events, {"event": "snapshot_locked"})
    seal = append(events, {"event": "decision", "outcome": "abstain"})
    assert verify(events, seal)
    events[0]["payload"]["event"] = "changed"
    assert not verify(events, seal)
    print("Integrity and tamper-detection checks passed.")
