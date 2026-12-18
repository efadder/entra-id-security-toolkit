# Identity Security Intelligence

## Can normal behavior override conflicting access?

Jules prepares payments through nested membership. Cross the existing policy with three simulated behavioral observations. A quiet period can coexist with a dangerous combination of permissions.

| Approval | Routine | Unusual | Unknown |
|---|---|---|---|
| absent | CLEAR | REVIEW | REVIEW |
| eligible | REVIEW | REVIEW | REVIEW |
| active | HOLD | HOLD | HOLD |

Run [`python triage.py`](triage.py) and [`python -m unittest test_triage -v`](test_triage.py). A missing observation goes to review. An unknown subject stops reconciliation. The original policy reason stays visible. No account is disabled. CLEAR covers only this exercise.

A risk owner can ask for the effective approval path and independent sign-off before changing access. [See how a rollout distorts the behavioral signal](https://github.com/efadder/microsoft-sentinel-detection-library/blob/main/BEHAVIOR.md). The two simulations use separate fixtures.

## Access review

**Who could lose access or retain conflicting roles after an MFA rollout?**

![Sample outcomes](preview.svg)

Model a change before enforcement. The engine expands a supplied membership graph, separates active privileges from eligibility and highlights conflicting responsibilities. The fixture includes one preparer who can also approve the same work.

[Guia em português](GUIA.md) · [Before](examples/input.json) · [Retest](examples/retest.json) · [Measurement code](impact.py)

## Impact and retest

Casey loses standing approval rights but remains eligible. Devon gains MFA capability. An active conflict disappears while a potential conflict still needs a reviewer.

| Measure | Before | Retest |
|---|---|---|
| People with active role conflicts | 1 | 0 |
| People with possible activation conflicts | 0 | 1 |
| Active accounts lacking MFA capability | 1 | 0 |

**Decision rule.** Review both active conflicts and combinations available through activation. Verify the actual approval path and recovery access before enforcement.

Run the following from the repository root with Python 3.11 or later. The core demo uses the standard library and synthetic inputs. No sign-in or package installation is needed.

```sh
python run.py --check
python retest.py
python -m unittest discover -v
```

Open `local/retest/index.html` to inspect the differences, owners and next actions. The accompanying `comparison.json` contains both input hashes, the measures, the changed records and the complete second evaluation. Hold and review outcomes can be expected in a successful test.

### Repeat with your own scenario

Map users by object ID, supply group memberships as arrays and keep active and eligible assignments separate. Process one directory scope at a time. An omitted directory scope is treated as root. Application scopes are outside this model. Use only membership edges that confer the modeled permissions.

Copy both samples to a private working directory. Retain the same identifiers and scope, change one assumption and run the command below from this repository. The paths are examples for files in the ignored `local/` directory.

```sh
python retest.py --before local/before.json --after local/after.json --out local/review
```

Keep the role conflict policy and directory scope fixed. Rows match by exact decision subject. A renamed or missing subject requires reconciliation. A changed status alone cannot establish remediation. The command exits 0 after generating a comparison or 2 on an input or execution error. Only consume output from a successful run. Files are replaced individually, so an interrupted run may leave different generations in the folder.

## Decision experiment

**When does an eligible role become a conflict?** Jules can prepare a payment through nested membership. Eligibility to approve it warrants review before activation. Only simultaneous active assignments trigger a hold here.

| Approval role for Jules | Active conflict | Decision |
|---|---|---|
| Absent | No | CLEAR |
| Eligible | No | REVIEW |
| Active | Yes | HOLD |

Run [experiment.py](experiment.py) to reproduce the table using only the included sample. The [contract tests](test_contract.py) compare its output with this page.

## Inspect a single run

```sh
python experiment.py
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

The input limit is 16 MiB per JSON file. Pass a local JSON file as the first argument to substitute a snapshot. Keep private inputs outside Git. Output files are overwritten in `local/` unless you specify `--out DIR`. The SHA-256 identifies input bytes, without authenticating their origin. Treat exported HTML and JSON as sensitive whenever the source is sensitive. Only consume fresh results from a completed run.

`--require-clear` returns 1 if any decision needs review or a hold. Invalid input, a reference mismatch or an I/O error returns 2. A clear decision applies only to the named check. This repository ships no scheduled jobs.

## Reproduction notes

`python run.py --check` compares the input digest, ordered decisions, owners, evidence, actions and metrics with [the saved report](examples/result.json) and checks [expected statuses](examples/expected.json). It writes no report. A match means the example was reproduced, including any holds. The loader rejects duplicate JSON keys and non-finite numbers.

Use `python run.py --benchmark` to time 51 local evaluations. The timing excludes file access and rendering.

[Graph assignment schema](https://learn.microsoft.com/graph/api/resources/unifiedroleassignmentscheduleinstance?view=graph-rest-1.0) · [Registration details](https://learn.microsoft.com/graph/api/resources/userregistrationdetails?view=graph-rest-1.0)

[Earlier exercises and documentation](FOUNDATIONS.md) · [All ten projects](https://github.com/efadder/security-architecture-library/blob/main/PORTFOLIO.md)
