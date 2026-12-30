# === Stage 6: Генерация идентификаторов ===
# Project: ClubMembers
"""ClubMembers id utilities: prefixed, collision-checked identifiers."""

from __future__ import annotations

import secrets
from collections.abc import Callable, Iterable

PROJECT_PREFIX = "club"


def generate_unique_id(
    *,
    prefix: str = PROJECT_PREFIX,
    counter: Callable[[str], int] = secrets.randbelow,
    available: Iterable[str] | None = None,
    on_conflict: Callable[[str, str], str] = str,
) -> str:
    """Return a unique identifier with the given prefix.

    The counter picks a random suffix. If the produced id already exists in
    ``available`` the counter is retried until a free id is found.
    ``on_conflict`` can be used to transform a generated id into another form.
    """
    available = set(available or ())
    while True:
        candidate = f"{prefix}-{counter()}"
        if candidate not in available:
            return on_conflict(candidate)


def assign_id(
    *,
    prefix: str = PROJECT_PREFIX,
    existing: Iterable[str] | None = None,
    counter: Callable[[str], int] = secrets.randbelow,
    on_conflict: Callable[[str, str], str] = str,
) -> str:
    """Generate an id guaranteed to be absent from ``existing``."""
    return generate_unique_id(
        prefix=prefix,
        available=existing or (),
        counter=counter,
        on_conflict=on_conflict,
    )


def validate_id(identifier: str, *, prefix: str = PROJECT_PREFIX) -> bool:
    """Return True if identifier matches the ``prefix-<digits>`` pattern."""
    return identifier.startswith(f"{prefix}-") and identifier[len(prefix) + 1 :].isdigit()


__all__ = [
    "PROJECT_PREFIX",
    "generate_unique_id",
    "assign_id",
    "validate_id",
]
