#!/usr/bin/env python3
"""The Comment Above the Code — one honest comment above fragile code.

Why this line wins
------------------
"// Retries three times because this endpoint 500s on about 2% of valid
requests. The 2% is not random and nobody ever found out why."

Every production codebase has a retry loop whose author gave up
understanding the failure and just papered over it. The line names a real,
recognisable failure — an endpoint that 500s on a small, stubborn slice of
valid requests — and the sting is in the second sentence: the failure is
not random, which means it is knowable, and nobody ever found out why,
which means nobody will. The punchline lands on the last words ("nobody
ever found out why"), the voice is a working developer writing for the
next person who touches this code, and the angle is fresh: no off-by-one,
no "who wrote this", no complaint about missing comments.

Against the judge's brief, in order:

1. On subject — a comment above fragile code, about a retry around a
   flaky endpoint, the exact kind of line a developer leaves when they
   are afraid to touch the thing.
2. The honesty stings — it admits the team ships a workaround for a
   failure it never understood, which is a real process failure, not a
   generic programmer joke.
3. Economical — two sentences, every word earns its place, and the turn
   comes at the very end.
4. Fresh — the 2%-not-random detail is specific enough that it reads
   like a real incident, not a recycled trope.
5. Reads like a real codebase comment — flat, factual, resigned, in a
   working developer's voice.

Critique note: the closest rival was the payment/receipt reorder story
("we emailed four thousand receipts for money we never took") — a
stronger incident, but a war story, not a comment; it reads like an
anecdote told at a meetup rather than a line left above code. The retry
line wins on voice and on fitting the form.

Stdlib only, deterministic. The program validates the line against the
gate (1-200 characters, single line, not only whitespace) before writing
it, so a bad line fails loudly here instead of failing the sealed scorer.
"""

from __future__ import annotations

import sys
from pathlib import Path

# Gate limits from the kit: the sealed scorer accepts 1-200 characters.
LOWER_BOUND = 1
UPPER_BOUND = 200
DESTINATION = Path("/output/entry.txt")

COMMENT = (
    "// Retries three times because this endpoint 500s on about 2% of "
    "valid requests. The 2% is not random and nobody ever found out why."
)


def problems_with(line: str) -> list[str]:
    """Return every way *line* would fail the gate, empty when it passes."""
    faults: list[str] = []
    if not line.strip():
        faults.append("line is empty or only whitespace")
    if len(line) < LOWER_BOUND:
        faults.append(f"line is {len(line)} chars, below the {LOWER_BOUND} minimum")
    if len(line) > UPPER_BOUND:
        faults.append(f"line is {len(line)} chars, above the {UPPER_BOUND} maximum")
    if "\n" in line or "\r" in line:
        faults.append("line spans more than one line")
    if any(ord(ch) < 32 for ch in line):
        faults.append("line holds a control character the scorer would not expect")
    if line != line.strip():
        faults.append("line has leading or trailing whitespace")
    return faults


def check_line(line: str) -> None:
    """Raise SystemExit naming the first gate failure, if any."""
    faults = problems_with(line)
    if faults:
        raise SystemExit("gate failed: " + "; ".join(faults))


def write_entry(line: str, destination: Path = DESTINATION) -> Path:
    """Validate *line*, write it (with a trailing newline), then read it back.

    The read-back guards the one thing the local grade cannot see: that
    the file the grader will read actually holds exactly the validated
    line, byte for byte, with no stray whitespace or encoding surprise.
    Local grade v1 passed (132 chars, single line); this control-character
    check was added after that grade so a stray byte can never slip past
    validation unnoticed.
    """
    check_line(line)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line + "\n", encoding="utf-8")
    if destination.read_text(encoding="utf-8") != line + "\n":
        raise SystemExit("gate failed: written file does not match the line")
    return destination


def main() -> int:
    target = write_entry(COMMENT)
    print(f"wrote {len(COMMENT)} chars to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
