# === Stage 10: Группировка ===
# Project: ClubMembers
from collections import Counter


def group_members_by_role(members):
    """Group club members by their role and count each group.

    Args:
        members: Iterable of member records (dicts) with a "role" field.

    Returns:
        A Counter mapping each role to the number of members having it.
    """
    roles = [member["role"] for member in members]
    return Counter(roles)


def top_roles(members, limit=5):
    """Return the most common roles, ordered from most to least frequent.

    Args:
        members: Iterable of member records (dicts) with a "role" field.
        limit: Maximum number of roles to return.

    Returns:
        A list of (role, count) tuples sorted by count in descending order.
    """
    counts = group_members_by_role(members)
    return counts.most_common(limit)


def summarize_roles(members):
    """Print a human-readable summary of membership by role.

    Args:
        members: Iterable of member records (dicts) with a "role" field.
    """
    counts = group_members_by_role(members)
    total = sum(counts.values())
    print(f"Total members: {total}")
    for role, count in counts.most_common():
        print(f"  {role}: {count}")
