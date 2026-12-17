# Identity Security Intelligence

**Who could lose access or retain conflicting roles after an MFA rollout?**

![Sample outcomes](preview.svg)

Model a change before enforcement. The engine expands a supplied membership graph, separates active privileges from eligibility and highlights conflicting responsibilities. The fixture includes one preparer who can also approve the same work.

## Decision experiment

**When does an eligible role become a conflict?** Jules can prepare a payment through nested membership. Eligibility to approve it warrants review before activation. Only simultaneous active assignments trigger a hold here.

| Approval role for Jules | Active conflict | Decision |
|---|---|---|
| Absent | No | CLEAR |
| Eligible | No | REVIEW |
| Active | Yes | HOLD |

Run [experiment.py](experiment.py) to reproduce the table using only the included sample. The [contract tests](test_contract.py) compare its output with this page.

## Try it offline

Download or clone this repository. From the repository root, run the following with Python 3.11+ using only the standard library. The sample is fictional. No credentials or cloud account are needed.

```sh
python run.py --check
python experiment.py
python -m unittest discover -v
python run.py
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

The optional activation_conflicts metric lists combinations possible if all eligible roles become active together. The model cannot determine whether a real approval would be granted.

Use active and eligible point-in-time exports. Join registration details and account status by object ID, then supply groups, risk pairs and direct user exclusions separately. Use only membership edges that confer access in your system. Empty groups must be reconciled. This model assumes a single scope, includes no dynamic Conditional Access conditions and cannot predict actual sign-ins. Validate separately with report-only evidence.

Pass a local JSON file as the first argument to substitute a snapshot. Keep private inputs outside Git. Output files are overwritten in `local/` unless you specify `--out DIR`. The SHA-256 identifies input bytes, without authenticating their origin. Treat exported HTML and JSON as sensitive whenever the source is sensitive. Only consume fresh results from a completed run.

`--require-clear` returns 1 if any decision needs review or a hold. Invalid input, a reference mismatch or an I/O error returns 2. A clear decision applies only to the named check. This repository ships no scheduled jobs.

## Reproduction notes

`python run.py --check` compares the input digest, ordered decisions, owners, evidence, actions and metrics with [the saved report](examples/result.json) and checks [expected statuses](examples/expected.json). It writes no report. A match means the example was reproduced, including any holds. The loader rejects duplicate JSON keys and non-finite numbers.

Use `python run.py --benchmark` to time 51 local evaluations. The timing excludes file access and rendering.

[Graph assignment schema](https://learn.microsoft.com/graph/api/resources/unifiedroleassignmentscheduleinstance?view=graph-rest-1.0) · [Registration details](https://learn.microsoft.com/graph/api/resources/userregistrationdetails?view=graph-rest-1.0)

[Earlier exercises and documentation](FOUNDATIONS.md) · [All ten projects](https://github.com/efadder/security-architecture-library/blob/main/PORTFOLIO.md)
