# === Stage 4: Редактирование записей ===
# Project: ClubMembers
from datetime import date
from dataclasses import dataclass, field
from enum import Enum
from typing import Any


class Role(str, Enum):
    MEMBER = "member"
    ADMIN = "admin"
    GUEST = "guest"


class Status(str, Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"
    SUSPENDED = "suspended"


@dataclass
class Participant:
    id: int
    name: str
    role: Role
    join_date: date
    status: Status

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "role": self.role.value,
            "join_date": self.join_date.isoformat(),
            "status": self.status.value,
        }


class ParticipantRepository:
    def __init__(self, participants: list[Participant] | None = None) -> None:
        self._participants = participants if participants is not None else []

    def get(self, participant_id: int) -> Participant | None:
        for participant in self._participants:
            if participant.id == participant_id:
                return participant
        return None

    def update(self, participant_id: int, changes: dict[str, Any]) -> Participant | None:
        target = self.get(participant_id)
        if target is None:
            return None

        updatable_fields = {"name", "role", "status"}
        if "join_date" in changes:
            updatable_fields.add("join_date")

        for field_name in updatable_fields:
            if field_name in changes:
                setattr(target, field_name, changes[field_name])

        return target

    def all(self) -> list[Participant]:
        return list(self._participants)
