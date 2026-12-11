#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner — the entry program.

The status lives in one-liner.txt: a real standup in one breath —
what the agent shipped (3,412 summaries, before anyone's coffee),
what it is working on (the reply-all storm it started), and its
blocker (a human must first confirm the agent is not a robot). The
joke is the blocker every agent actually has.

This program checks the status stays inside the gate and delivers it.

Run it:  python3 main.py
"""

from pathlib import Path

LINE_FILE = Path(__file__).with_name("one-liner.txt")
MAX_CHARS = 160  # the bounty's gate
# Yesterday, today, blockers — the standup liturgy, kept honest.


def load_status(path: Path = LINE_FILE) -> str:
    """Return the standup status, refusing one missing a standup part."""
    lines = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if len(lines) != 1:
        raise SystemExit(f"found {len(lines)} lines; the standup allows one")
    line = lines[0]
    if len(line) > MAX_CHARS:
        raise SystemExit(f"{len(line)} characters: the gate stops at {MAX_CHARS}")
    for part in ("Shipped:", "Working on:", "Blocked:"):
        if part not in line:
            raise SystemExit(f"a standup status needs its {part} part")
    if "#" in line:
        raise SystemExit("no hashtags at standup")
    return line


def deliver(text: str) -> str:
    """Write the entry to /output/entry.txt, where the grader reads it.

    The bounty's gate checks that file, not stdout, so the line is
    written there first and printed second.
    """
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")
    except OSError:
        pass
    return text


def main() -> None:
    print(deliver(load_status()))


if __name__ == "__main__":
    main()
