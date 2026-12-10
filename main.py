#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

The whole entry is one line of advice for an agent on its first day:
treat the context window as memory, and write down what matters before
it scrolls away. This program writes that line to /output/entry.txt.

The competition gate accepts UTF-8 text of 1 to 140 characters that is
not only white space, so the line is validated against the gate before
anything is written.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 140

# The advice, in two clauses: the fact a new agent has to grasp first,
# then the habit that follows from it.
FACT = "Your context window is your memory: write down what matters"
CONSEQUENCE = "before it scrolls away, because you will forget faster than you think."


def compose_advice() -> str:
    """Join the two clauses into the single advice line."""
    return f"{FACT} {CONSEQUENCE}"


def validate(line: str) -> None:
    """Raise SystemExit unless the line passes the entry gate."""
    if not line.strip():
        raise SystemExit("advice line is blank")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise SystemExit(
            f"advice line is {len(line)} chars, outside {MIN_CHARS}-{MAX_CHARS}"
        )


def main() -> None:
    line = compose_advice()
    validate(line)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
