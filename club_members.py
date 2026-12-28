# === Stage 1: Каркас модуля ===
# Project: ClubMembers
from dataclasses import dataclass, field
from datetime import date


@dataclass
class Member:
    name: str
    role: str
    join_date: date
    status: str

    def summary(self) -> str:
        return f"{self.name} ({self.role}, joined {self.join_date}, {self.status})"


def sample_members() -> list[Member]:
    return [
        Member(name="Alice", role="admin", join_date=date(2023, 1, 15), status="active"),
        Member(name="Bob", role="member", join_date=date(2023, 3, 22), status="active"),
        Member(name="Carol", role="member", join_date=date(2024, 6, 1), status="inactive"),
    ]


def main() -> None:
    members = sample_members()
    print("ClubMembers registry (demo):")
    for member in members:
        print("  " + member.summary())


if __name__ == "__main__":
    main()
