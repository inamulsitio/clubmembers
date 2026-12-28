# === Stage 3: Хранилище в памяти ===
# Project: ClubMembers
"""In-memory storage for ClubMembers participant entities."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple


@dataclass
class Participant:
    """A club participant with an identity, role, join date and status."""

    id: str
    name: str
    role: str = "member"
    join_date: str = ""
    status: str = "active"
    payments: List[str] = field(default_factory=list)


class ParticipantStorage:
    """A simple in-memory registry keyed by participant id."""

    def __init__(self) -> None:
        self._by_id: Dict[str, Participant] = {}

    def add(self, participant: Participant) -> None:
        """Insert or replace a participant and index it by id."""
        self._by_id[participant.id] = participant

    def get(self, participant_id: str) -> Optional[Participant]:
        """Return the participant with the given id or None."""
        return self._by_id.get(participant_id)

    def list_all(self) -> List[Participant]:
        """Return all participants in insertion order."""
        return list(self._by_id.values())

    def ids(self) -> List[str]:
        """Return all participant ids in insertion order."""
        return list(self._by_id.keys())

    def remove(self, participant_id: str) -> bool:
        """Delete a participant by id. Returns True if removed."""
        return self._by_id.pop(participant_id, None) is not None

    def __len__(self) -> int:
        return len(self._by_id)


def make_participant(
    id: str,
    name: str,
    role: str = "member",
    join_date: str = "",
    status: str = "active",
    payments: Optional[List[str]] = None,
) -> Participant:
    """Build a Participant instance from plain arguments."""
    return Participant(
        id=id,
        name=name,
        role=role,
        join_date=join_date,
        status=status,
        payments=list(payments) if payments else [],
    )


if __name__ == "__main__":
    store = ParticipantStorage()
    store.add(make_participant("p1", "Alice", "admin", "2024-01-05"))
    store.add(make_participant("p2", "Bob"))
    print(store.list_all())
    print(store.get("p2"))
    print(store.ids())
    print(len(store))
