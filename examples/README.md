# Runnable engineering demonstrations

These small Python 3.10+ examples were developed specifically for this public portfolio with AI assistance. They illustrate patterns used in the private projects; they are not extracted production code.

| Example | Demonstrates |
|---|---|
| [approval_gate.py](approval_gate.py) | Exact-version approval and duplicate reservation |
| [evidence_chain.py](evidence_chain.py) | Canonical JSON hashing, linked records and trusted-seal verification |
| [test_examples.py](test_examples.py) | Seven unit tests for approval boundaries, duplicate prevention and evidence integrity |

From the repository root:

```sh
python -m unittest discover -s examples -v
python examples/approval_gate.py
python examples/evidence_chain.py
```

No dependencies, credentials, network or paid services are required.

## Limitations

The approval example is single-process and in-memory. Production publication requires persistent transactional reservations, concurrency control and reconciliation with the external platform. The evidence example relies on a separately trusted seal; an attacker able to replace both the chain and seal is outside this example's threat model. Neither is a production service.
