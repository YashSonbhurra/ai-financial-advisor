from __future__ import annotations

from typing import List, Tuple


def split_advice_sections(text: str) -> List[Tuple[str, str]]:
    sections: List[Tuple[str, str]] = []
    current_title = "Overview"
    current_lines: List[str] = []

    for line in text.splitlines():
        if line.strip().startswith("##"):
            if current_lines:
                sections.append((current_title, "\n".join(current_lines).strip()))
            current_title = line.replace("#", "").strip()
            current_lines = []
        else:
            current_lines.append(line)

    if current_lines:
        sections.append((current_title, "\n".join(current_lines).strip()))

    return sections


def split_goal_sections(text: str) -> List[Tuple[str, str]]:
    return split_advice_sections(text)
