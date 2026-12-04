#!/usr/bin/env python3
"""Add a question entry to the QUESTIONS-TO-ASK section of ssot-workref.txt.

Each entry in the section is 3 lines followed by a blank line:

    Q: <question>
    A:
    -----

If an empty entry (a bare "Q:" line) exists, the question is written into the
first one. Otherwise a new entry is appended after the last entry.

Usage:
    python add_question_to_workref_questions_section.py "Question text"
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


SECTION_START_TOKEN = ",.QUESTIONS-TO-ASK"
SECTION_END_TOKEN = ",.durMeetings"
# SECTION_END_TOCKEN = ",.durMeetings"
# SECTION_END_TOKEN = ",.DEF MAPPINGS"

ENTRY_SEPARATOR = "-----"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Add a new question entry to the QUESTIONS-TO-ASK section of ssot-workref.txt"
    )
    parser.add_argument(
        "question",
        nargs="+",
        help='Question text, e.g. "How long until freeze changes show up in APC?"',
    )
    return parser.parse_args()


def read_text_with_fallback(path: Path) -> tuple[str, str]:
    # Read bytes so original newlines are preserved (read_text would normalize them).
    raw = path.read_bytes()
    try:
        return raw.decode("utf-8"), "utf-8"
    except UnicodeDecodeError:
        return raw.decode("cp1252"), "cp1252"


def detect_newline(text: str) -> str:
    if "\r\n" in text:
        return "\r\n"
    return "\n"


def find_section_bounds(lines: list[str]) -> tuple[int, int]:
    start = next((i for i, line in enumerate(lines) if SECTION_START_TOKEN in line), -1)
    if start == -1:
        raise ValueError(f"Could not find section start token: {SECTION_START_TOKEN}")

    end = next(
        (i for i in range(start + 1, len(lines)) if SECTION_END_TOKEN in lines[i]), -1
    )
    if end == -1:
        raise ValueError(f"Could not find section end token: {SECTION_END_TOKEN}")

    return start, end


def main() -> int:
    args = parse_args()
    # Collapse whitespace/newlines so the question always stays on a single "Q:" line.
    question = " ".join(" ".join(args.question).split())

    if not question:
        print("Error: question cannot be empty.", file=sys.stderr)
        return 1

    workref_path = Path(__file__).resolve().parent / "ssot-workref.txt"
    if not workref_path.exists():
        print(f"Error: file not found: {workref_path}", file=sys.stderr)
        return 1

    text, encoding_used = read_text_with_fallback(workref_path)
    newline = detect_newline(text)
    lines = text.splitlines()

    try:
        section_start, section_end = find_section_bounds(lines)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    new_line = f"Q: {question}"
    empty_q_idx = None
    last_separator_idx = None

    for idx in range(section_start + 1, section_end):
        stripped = lines[idx].strip()
        if stripped.lower() == new_line.lower():
            print(f"Skipped: question already exists at line {idx + 1} in {workref_path.name}.")
            return 0
        if stripped == "Q:" and empty_q_idx is None:
            empty_q_idx = idx
        elif stripped == ENTRY_SEPARATOR:
            last_separator_idx = idx

    if empty_q_idx is not None:
        lines[empty_q_idx] = new_line
        print(f"Added (used empty entry at line {empty_q_idx + 1}): {new_line}")
    else:
        if last_separator_idx is None:
            print("Error: no entries were found in the QUESTIONS-TO-ASK section.", file=sys.stderr)
            return 1
        lines[last_separator_idx + 1 : last_separator_idx + 1] = [
            "",
            new_line,
            "A:",
            ENTRY_SEPARATOR,
        ]
        print(f"Added (new entry after line {last_separator_idx + 1}): {new_line}")

    updated_text = newline.join(lines)
    if text.endswith(("\n", "\r\n")):
        updated_text += newline

    workref_path.write_bytes(updated_text.encode(encoding_used))
    print(f"Updated file: {workref_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
