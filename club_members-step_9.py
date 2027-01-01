# === Stage 9: Поиск по нескольким словам ===
# Project: ClubMembers
import re
from collections.abc import Iterable


def _is_excluded(term, name):
    """Return True if term excludes the given name."""
    return name.startswith(term)


def search_members(name_filter: str, roles: Iterable[str],
                   join_date: str, status: str) -> list:
    """Search members by name words with exclusion support.

    The ``name_filter`` string may contain space-separated words.
    A word prefixed with ``-`` is treated as an exclusion: any
    member whose name starts with that prefix is skipped. All
    non-prefixed words are required to appear in the name.
    """
    tokens = re.split(r"\s+", name_filter.strip())

    def matches_name(name: str) -> bool:
        for token in tokens:
            if token.startswith("-"):
                if _is_excluded(token[1:], name):
                    return False
            elif token not in name:
                return False
        return True

    results = []
    for member in members:
        if member.name and matches_name(member.name):
            roles_ok = not roles or member.role in roles
            status_ok = not status or member.status == status
            if roles_ok and status_ok:
                results.append(member)
    return results
