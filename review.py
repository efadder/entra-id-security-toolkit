"""Summarize a point-in-time directory snapshot. No remote calls."""
import json
import argparse


def review(snapshot):
    for key in ("registration", "active", "eligible", "policies"):
        if not isinstance(snapshot.get(key), list):
            raise ValueError(f"Missing collection: {key}")
    users = {u["id"]: u for u in snapshot["registration"]}
    if len(users) != len(snapshot["registration"]):
        raise ValueError("Duplicate registration records")
    roles = []
    for source in ("active", "eligible"):
        for row in snapshot[source]:
            principal = row["principalId"]
            user = users.get(principal, {})
            state = "Eligible" if source == "eligible" else row.get("assignmentType")
            notes = []
            if "endDateTime" not in row:
                notes.append("Expiry unknown")
            elif row["endDateTime"] is None:
                notes.append("Review indefinite " + source + " access")
            for field in ("isMfaRegistered", "isMfaCapable"):
                if user.get(field) is not True:
                    notes.append(field + (" false" if user.get(field) is False else " unknown"))
            roles.append(dict(principal=principal, role=row["roleDefinitionId"],
                              scope=row.get("directoryScopeId"), source=source, origin=state,
                              end=row.get("endDateTime"), review=notes))
    policies = []
    for policy in snapshot["policies"]:
        grant = policy.get("grantControls") or {}
        controls = grant.get("builtInControls") or []
        conditions = policy.get("conditions") or {}
        policies.append(dict(name=policy["displayName"], state=policy.get("state"),
                             enabled=policy.get("state") == "enabled",
                             mfaListed="mfa" in controls,
                             strength=(grant.get("authenticationStrength") or {}).get("id"),
                             operator=grant.get("operator"), controls=controls,
                             users=conditions.get("users"), apps=conditions.get("applications")))
    return dict(counts={k: len(snapshot[k]) for k in ("active", "eligible", "registration", "policies")},
                assignments=roles, policies=policies)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=argparse.FileType())
    print(json.dumps(review(json.load(parser.parse_args().file)), indent=2))
