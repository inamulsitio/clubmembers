# === Stage 2: Проверка полей ===
# Project: ClubMembers
from datetime import date


def normalize_name(raw):
    parts = (raw or "").strip().split()
    cleaned = [p for p in parts if p]
    if not cleaned:
        return ""
    return " ".join(p.capitalize() for p in cleaned)


def normalize_role(raw):
    roles = ("member", "vip", "admin", "guest")
    key = (raw or "").strip().lower()
    if key in roles:
        return key
    return "member"


def normalize_status(raw):
    statuses = ("active", "inactive", "suspended", "pending")
    key = (raw or "").strip().lower()
    if key in statuses:
        return key
    return "active"


def normalize_join_date(raw):
    if raw is None or raw == "":
        return None
    value = str(raw).strip()
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d.%m.%Y", "%m/%d/%Y"):
        try:
            parsed = date.fromisoformat(value) if fmt == "%Y-%m-%d" else date(*map(int, value.split("/")))
            return parsed.isoformat()
        except (ValueError, TypeError):
            continue
    return None


def validate_participant(name, role, join_date, status):
    errors = []

    normalized_name = normalize_name(name)
    if not normalized_name:
        errors.append("participant name must not be empty")
    else:
        if len(normalized_name) > 100:
            errors.append("participant name is too long (max 100 characters)")

    normalized_role = normalize_role(role)
    if normalized_role != role.strip().lower():
        errors.append("role must be one of member, vip, admin, guest")

    normalized_status = normalize_status(status)
    if normalized_status != status.strip().lower():
        errors.append("status must be one of active, inactive, suspended, pending")

    normalized_join_date = normalize_join_date(join_date)
    if not normalized_join_date:
        errors.append("join date must be a valid date")
    else:
        if date.fromisoformat(normalized_join_date) > date.today():
            errors.append("join date cannot be in the future")

    return errors
