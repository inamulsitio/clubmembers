# === Stage 11: Поиск дубликатов ===
# Project: ClubMembers
import re
from datetime import date


def normalize_name(raw):
    if raw is None:
        return ""
    return re.sub(r"\s+", " ", raw.strip()).lower()


def normalize_role(raw):
    if raw is None:
        return ""
    return re.sub(r"\s+", " ", raw.strip()).lower()


def normalize_status(raw):
    if raw is None:
        return ""
    return re.sub(r"\s+", " ", raw.strip()).lower()


def normalize_member(member):
    return (
        normalize_name(getattr(member, "name", None)),
        normalize_role(getattr(member, "role", None)),
        normalize_status(getattr(member, "status", None)),
    )


def normalize_member_tuple(member_tuple):
    raw_name, raw_role, raw_status = member_tuple[:3]
    return (
        normalize_name(raw_name),
        normalize_role(raw_role),
        normalize_status(raw_status),
    )


def find_duplicate_members(members):
    seen = {}
    duplicates = []
    for member in members:
        key = normalize_member(member)
        if key in seen:
            duplicates.append((seen[key], member))
        else:
            seen[key] = member
    return duplicates


def find_duplicate_member_tuples(members):
    seen = {}
    duplicates = []
    for member_tuple in members:
        key = normalize_member_tuple(member_tuple)
        if key in seen:
            duplicates.append((seen[key], member_tuple))
        else:
            seen[key] = member_tuple
    return duplicates
