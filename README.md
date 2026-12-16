# Identity Security Intelligence

**Who could lose access or retain conflicting roles after an MFA rollout?**

![Sample outcomes](preview.svg)

Model a change before enforcement. The engine expands a supplied membership graph, separates active privileges from eligibility and highlights conflicting responsibilities. The fixture includes one preparer who can also approve the same work.

## Try it offline

Download or clone this repository. From the repository root, run the following with Python 3.11+ using only the standard library. The sample is fictional. No credentials or cloud account are needed.

```sh
python run.py
python -m unittest discover -v
python run.py --benchmark
```

Open `local/index.html` in a browser. Filter by outcome, search the evidence and expand a decision to see its owner and next action. 

[Example input](examples/input.json) · [Machine-readable output](examples/result.json) · [Decision logic](engine.py) · [Edge cases](test_engine.py)

## What the sample shows

| Subject | Decision | Evidence |
|---|---|---|
| casey | HOLD | Conflicting active roles |
| devon | HOLD | Proposed MFA requirement may interrupt access |
| jules | CLEAR | No modeled conflict |
| riley | REVIEW | Exception, eligibility only or incomplete evidence |

**Change one assumption.** Exclude devon from the proposed policy. The outcome moves to review and still requires a documented exception. Add an eligible approver role to jules and verify that it stays inactive.

## Review boundaries

Use active and eligible point-in-time exports. Join registration details and account status by object ID, then supply groups, risk pairs and direct user exclusions separately. Use only membership edges that confer access in your system. Empty groups must be reconciled. This model assumes a single scope, includes no dynamic Conditional Access conditions and cannot predict actual sign-ins. Validate separately with report-only evidence.

Pass a local JSON file as the first argument to substitute a snapshot. Keep private inputs outside Git. Output files are overwritten in `local/` unless you specify `--out DIR`. The SHA-256 identifies input bytes, without authenticating their origin. Treat exported HTML and JSON as sensitive whenever the source is sensitive. Only consume fresh results from a completed run.

`--require-clear` returns 1 if any decision needs review or a hold. Invalid input exits nonzero. A clear decision applies only to the named check. This repository ships no scheduled jobs.

## Reproduction notes

The submitted fixture produced 4 decisions. The local run passed 10 Python tests on Python 3.12.16. The benchmark measured median 0.0092 ms | p95 0.0274 ms across 51 warm evaluations of this small fixture on one shared Linux worker. Timing excludes I/O, rendering and setup. This is a reproducibility check, not a throughput or production claim.

[Graph assignment schema](https://learn.microsoft.com/graph/api/resources/unifiedroleassignmentscheduleinstance?view=graph-rest-1.0) · [Registration details](https://learn.microsoft.com/graph/api/resources/userregistrationdetails?view=graph-rest-1.0)

[Earlier exercises and documentation](FOUNDATIONS.md) · [All ten projects](https://github.com/efadder/security-architecture-library/blob/main/PORTFOLIO.md)
