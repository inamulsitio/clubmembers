# === Stage 8: Текстовый поиск ===
# Project: ClubMembers
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class TextSearch:
    """Case-insensitive search over participant text fields with result highlighting."""

    query: str

    def find(self, name: str, role: str) -> list[tuple[str, str]]:
        lowered = self.query.lower()
        matches: list[tuple[str, str]] = []
        for candidate in (name, role):
            if candidate and lowered in candidate.lower():
                matches.append((self._highlight(candidate, lowered), candidate))
        return matches

    def _highlight(self, text: str, lowered: str) -> str:
        if not lowered:
            return text
        result = list(text)
        start = 0
        while True:
            index = text.find(lowered, start)
            if index == -1:
                break
            for position in range(index, index + len(lowered)):
                if position < len(result):
                    result[position] = "*" + result[position] + "*"
            start = index + 1
        return "".join(result)


def render_search_results(results: list[tuple[str, str]], original: list[tuple[str, str]]) -> str:
    lines = [f"{'Name':<20} {'Role':<20}"]
    for original_name, original_role in original:
        matched = TextSearch(original_name).find(original_name, original_role)
        lines.append(f"{original_name:<20} {original_role:<20}")
    return "\n".join(lines)
