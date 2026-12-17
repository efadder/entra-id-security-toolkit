"""Compare current and proposed privileged access across nested group membership."""
from collections import defaultdict
from report import decision


def population(principal, groups):
    queue, seen = [principal], set()
    while queue:
        item = queue.pop()
        if item in seen:
            continue
        seen.add(item)
        if item in groups:
            if not groups[item]:
                raise ValueError("Empty or unresolved group")
            queue.extend(groups[item])
        else:
            yield item


def index(assignments, groups):
    roles = defaultdict(set)
    for assignment in assignments:
        role = assignment["roleDefinitionId"]
        if not role:
            raise ValueError("Missing role")
        members = list(population(assignment["principalId"], groups))
        if not members:
            raise ValueError("No resolved group members")
        for uid in members:
            roles[uid].add(role)
    return roles


def evaluate(data):
    groups = data["groups"]
    for collection in ("users", "active", "eligible", "proposed_exclusions", "conflicts"):
        if not isinstance(data[collection], list):
            raise ValueError(f"Expected a list for {collection}")
    for members in groups.values():
        if not isinstance(members, list) or not all(isinstance(m, str) and m.strip() for m in members):
            raise ValueError("Each group needs an explicit member list")
    for u in data["users"]:
        if not isinstance(u["id"], str) or not u["id"].strip():
            raise ValueError("Missing user ID")
    users = {u["id"]: u for u in data["users"]}
    if len(users) != len(data["users"]) or set(groups).intersection(users):
        raise ValueError("Ambiguous principal")
    scopes = set()
    for role in data["active"] + data["eligible"]:
        scope = role.get("directoryScopeId", "/")
        if not isinstance(scope, str) or not scope.strip() or role.get("appScopeId") is not None:
            raise ValueError("Use a single explicit directory scope")
        scopes.add(scope)
    if len(scopes) > 1:
        raise ValueError("Review directory scopes separately")
    current = index(data["active"], groups)
    eligible = index(data["eligible"], groups)
    deny = set(data["proposed_exclusions"])
    conflicts = []
    for pair in data["conflicts"]:
        if (not isinstance(pair, list) or len(pair) != 2 or pair[0] == pair[1]
                or not all(isinstance(role, str) and role.strip() for role in pair)):
            raise ValueError("Expected two distinct roles per conflict")
        conflicts.append(set(pair))
    rows = []
    for uid in sorted(current.keys() | eligible.keys()):
        user = users.get(uid, {})
        active = current[uid]
        blocked = any(pair <= active for pair in conflicts)
        possible = active | eligible[uid]
        activation = sorted(sorted(pair) for pair in conflicts
                            if pair <= possible and not pair <= active)
        excluded = uid in deny
        status, reason = "clear", "No modeled conflict"
        if not user:
            status, reason = "review", "Unresolved identity"
        elif active and (blocked or user.get("accountEnabled") is False):
            status, reason = "hold", "Conflicting active roles" if blocked else "Disabled account retains assignments"
        elif active and user.get("isMfaCapable") is False and not excluded:
            status, reason = "hold", "Proposed MFA requirement may interrupt access"
        elif activation:
            status, reason = "review", "Role activation could create a conflict"
        elif excluded or not active or user.get("isMfaCapable") is not True or user.get("accountEnabled") is not True:
            status, reason = "review", "Exception, eligibility only or incomplete evidence"
        action = ("Review removal, exception expiry and recovery access before rollout."
                  if status != "clear" else "Validate effective access with scoped sign-in evidence.")
        if activation and user and status == "review":
            action = "Review role combinations and approval conditions before activation."
        extra = {"activation_conflicts": activation} if activation else {}
        rows.append(decision(status, uid, reason, action, "Identity governance",
                             active=sorted(active), eligible=sorted(eligible[uid]),
                             excluded=excluded, conflict=blocked, mfa_capable=user.get("isMfaCapable"), **extra))
    return rows
