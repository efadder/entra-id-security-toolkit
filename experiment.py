"""When does an eligible role become a conflict?"""
from engine import evaluate
from run import ROOT, parse_input


def compare():
    data = parse_input((ROOT / "examples/input.json").read_bytes())
    approval = {"principalId": "jules", "roleDefinitionId": "approve"}
    for label, field in [("Absent", None), ("Eligible", "eligible"), ("Active", "active")]:
        variant = data.copy()
        if field:
            variant[field] = data[field] + [approval]
        row = next(r for r in evaluate(variant) if r["subject"] == "jules")
        yield label, "Yes" if row["metrics"]["conflict"] else "No", row["status"].upper()


def table():
    lines = ["| Approval role for Jules | Active conflict | Decision |", "|---|---|---|"]
    for row in compare():
        lines.append("| " + " | ".join(map(str, row)) + " |")
    return "\n".join(lines)


if __name__ == "__main__":
    print(table())
