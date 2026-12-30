# === Stage 7: Фильтрация записей ===
# Project: ClubMembers
from datetime import date


def filter_members_by_role(members, role):
    """Return members whose role matches the given value."""
    return [member for member in members if member["role"] == role]


def filter_members_by_date_range(members, start_date, end_date):
    """Return members whose join date falls within the inclusive range.

    start_date and end_date are date objects. An empty range returns no
    members.
    """
    if start_date > end_date:
        start_date, end_date = end_date, start_date
    return [
        member for member in members
        if start_date <= member["join_date"] <= end_date
    ]


def filter_members(members, role=None, start_date=None, end_date=None):
    """Filter members by role and/or join-date range.

    Each argument is optional. When a role is supplied only members with
    that role are kept; when a date range is supplied only members joining
    within the range are kept. Both conditions can be combined.
    """
    filtered = members
    if role is not None:
        filtered = filter_members_by_role(filtered, role)
    if start_date is not None or end_date is not None:
        filtered = filter_members_by_date_range(
            filtered, start_date, end_date
        )
    return filtered
