"""Measures defined for this lab. Inputs are two independent offline evaluations."""


def measures(data, rows):
    return {
        "People with active role conflicts": sum(r["metrics"]["conflict"] for r in rows),
        "People with possible activation conflicts": sum(
            bool(r["metrics"].get("activation_conflicts")) for r in rows),
        "Active accounts lacking MFA capability": sum(
            bool(r["metrics"]["active"]) and r["metrics"]["mfa_capable"] is False for r in rows),
    }


GUIDANCE = (
    "Review both active conflicts and combinations available through activation. Verify "
    "the actual approval path and recovery access before enforcement."
)


def validate_pair(before, after):
    def scope(data):
        return (data["conflicts"], sorted({r.get("directoryScopeId", "/")
                                          for r in data["active"] + data["eligible"]}))

    if scope(before) != scope(after):
        raise ValueError("Keep the role conflict policy and directory scope fixed for this comparison")
