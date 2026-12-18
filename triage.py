"""Read-only triage. Compare a behavioral signal with actual access policy."""
from engine import evaluate
from run import ROOT, parse_input

SIGNALS = ("routine", "unusual", "unknown")


def triage(snapshot, signals):
    rows = evaluate(snapshot)
    if not isinstance(signals, dict) or signals.keys() - {r["subject"] for r in rows}:
        raise ValueError("Reconcile out-of-scope identities before prioritizing")
    result = []
    for row in rows:
        actor = row["subject"]
        signal = signals.get(actor, "unknown")
        if signal not in SIGNALS:
            raise ValueError("Expected an explicit behavior category")
        # Policy is authoritative. A signal can add a review but cannot clear a hold.
        decision = row["status"]
        if decision == "clear" and signal != "routine":
            decision = "review"
        result.append(dict(subject=actor, policy=row["status"], reason=row["evidence"],
                           signal=signal, outcome=decision, owner=row["owner"]))
    return result


def matrix():
    data = parse_input((ROOT / "examples/input.json").read_bytes())
    for level in ("absent", "eligible", "active"):
        variant = data.copy()
        if level != "absent":
            grant = dict(principalId="jules", roleDefinitionId="approve")
            variant[level] = data[level] + [grant]
        outcomes = []
        for signal in SIGNALS:
            row = next(r for r in triage(variant, {"jules": signal}) if r["subject"] == "jules")
            outcomes.append(row["outcome"].upper())
        yield level, *outcomes


def table():
    rows = ["| Approval | Routine | Unusual | Unknown |", "|---|---|---|---|"]
    return "\n".join(rows + ["| " + " | ".join(row) + " |" for row in matrix()])


if __name__ == "__main__":
    print(table())
