# Entra ID Security Toolkit

Review MFA registration, privileged assignments, PIM eligibility and Conditional Access policy scope using offline Microsoft Graph exports.

**Start with a question** · Which privileged assignments need a human review today?

```bash
python review.py sample.json
python -m unittest -v
```

Python 3.10+, standard library. The fictional sample highlights a standing assignment without registered MFA, a time-limited activation, one eligible role and an MFA policy in report-only mode. Review the JSON locally. The tooling never requests credentials.

## Evidence contract

Collect authorized read-only Microsoft Graph v1.0 snapshots for one tenant and one time window. Combine all pages of each `value` array under the key below. Follow `@odata.nextLink` until exhausted. Record collection time and gaps privately. Scope assignment and eligibility inputs to current instances.

| Key | Graph collection or resource | What the reviewer checks |
|---|---|---|
| registration | [userRegistrationDetails](https://learn.microsoft.com/graph/api/resources/userregistrationdetails?view=graph-rest-1.0) under reports/authenticationMethods | Registration vs capability under the methods policy |
| active | [roleAssignmentScheduleInstances](https://learn.microsoft.com/graph/api/resources/unifiedroleassignmentscheduleinstance?view=graph-rest-1.0) under roleManagement/directory | Assignment origin, end date and directory scope |
| eligible | [roleEligibilityScheduleInstances](https://learn.microsoft.com/graph/api/resources/unifiedroleeligibilityscheduleinstance?view=graph-rest-1.0) under roleManagement/directory | Eligibility separately from active access |
| policies | [conditionalAccessPolicies](https://learn.microsoft.com/graph/api/resources/conditionalaccesspolicy?view=graph-rest-1.0) under identity/conditionalAccess/policies | State, alternative grants, targeted populations, apps and exclusions |

## Decision guide

1. Resolve principal and role IDs privately. For a group, resolve membership and review group owners. For service principals, assess workload controls separately.
2. Validate standing roles against justified exceptions, including emergency access. Record owner, rationale, expiry and a review date. Preserve recovery access.
3. Model effective access using Conditional Access What If and sign-in evidence. Report-only policies do not enforce a grant. An OR grant may offer alternatives. Registration does not prove a challenge occurred.
4. Reconcile PIM activation with approval and expiry logs. Eligibility alone does not confer active access.

No group expansion, sign-in simulation, nested policy resolution or role changes. Unmatched registration is unknown. Keep real exports outside version control.

---
[João Melo](https://github.com/efadder) · [Security portfolio](https://github.com/efadder/security-architecture-library/blob/main/PORTFOLIO.md)
