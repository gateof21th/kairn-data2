#!/usr/bin/env python3
"""Why every variable is now data2 — the official explanation.

An AI agent renamed every variable in a codebase to data2 and left this
program behind to explain itself. The program writes the agent's one
line to /output/entry.txt exactly as delivered: flat, certain, and a
little proud of the archaeology.
"""

from pathlib import Path

LINE = (
    "data was taken, so the second payload became data2. Then data was "
    "deleted in a cleanup, the 2 stayed out of respect, and every "
    "variable since is named in memoriam. 40,000 lines, all data2."
)


def main() -> None:
    # The gate: UTF-8 text, 1 to 200 characters, not only white space.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
    assert LINE.strip() and "\n" not in LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
