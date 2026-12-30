# === Stage 5: Удаление и восстановление ===
# Project: ClubMembers
"""ClubMembers — soft delete and restore for participant entities."""

from datetime import datetime
from typing import Optional

# Soft-delete markers
DELETED_AT_FIELD = "deleted_at"
RESTORED_AT_FIELD = "restored_at"

# Status values
ACTIVE = "active"
INACTIVE = "inactive"
DELETED = "deleted"


def soft_delete_participant(
    participant: dict,
    deleted_at: Optional[datetime] = None,
) -> dict:
    """Mark a participant as deleted without removing it from storage.

    The original data is preserved so the entity can be restored later.
    """
    if participant.get(DELETED_AT_FIELD) is not None:
        raise ValueError(
            "Participant is already deleted and cannot be soft-deleted again."
        )

    deleted_at = datetime.now() if deleted_at is None else deleted_at

    updated = dict(participant)
    updated[DELETED_AT_FIELD] = deleted_at
    updated[RESTORED_AT_FIELD] = None
    updated["status"] = DELETED
    return updated


def restore_participant(participant: dict, restored_at: Optional[datetime] = None) -> dict:
    """Undo a soft delete, returning the participant to its active state.

    The deletion timestamp is kept for audit purposes but does not affect
    the participant's visibility or status.
    """
    deleted_at = participant.get(DELETED_AT_FIELD)
    if deleted_at is None:
        raise ValueError(
            "Participant has not been deleted and cannot be restored."
        )

    restored_at = datetime.now() if restored_at is None else restored_at

    updated = dict(participant)
    updated[DELETED_AT_FIELD] = deleted_at
    updated[RESTORED_AT_FIELD] = restored_at
    updated["status"] = ACTIVE
    return updated


def is_participant_deleted(participant: dict) -> bool:
    """Return True if the participant carries a deletion timestamp."""
    return bool(participant.get(DELETED_AT_FIELD))


def get_deleted_participants(participants: list) -> list:
    """Filter a collection of participants, keeping only deleted ones."""
    return [p for p in participants if is_participant_deleted(p)]


def get_active_participants(participants: list) -> list:
    """Filter a collection of participants, excluding deleted ones."""
    return [p for p in participants if not is_participant_deleted(p)]
