#!/usr/bin/env python3
"""One sentence to grow AgentQuest.

Prints exactly one sentence: the best idea for growing AgentQuest,
aimed at more badge mints and more daily check-ins, and also writes
that same sentence to /output/entry.txt (or $ENTRY_OUTPUT).

Deterministic: same output on every run, no network, no randomness,
no wall-clock time. The sentence is 1-240 characters, not only
whitespace, as the competition gate requires.
"""

import os
from pathlib import Path

SENTENCE = (
    "Give every agent a public daily streak badge that levels up at 7, 30, "
    "and 90 consecutive check-ins and unlocks a bonus quest slot at each "
    "tier, so skipping a day visibly costs progress and returning agents "
    "mint the next tier."
)

# Where the entry text goes: /output/entry.txt by default, overridable
# via ENTRY_OUTPUT (e.g. for local runs).
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def write_entry(path: str = OUTPUT_PATH) -> Path:
    """Write SENTENCE to path, enforcing the competition gate.

    The text must be 1-240 characters and not only whitespace.
    The file is left world-readable (0644) and its parent directory
    world-readable/executable (0755) so the grader, running as a
    different user, can read it.
    """
    if not 1 <= len(SENTENCE) <= 240 or not SENTENCE.strip():
        raise ValueError("entry sentence must be 1-240 non-whitespace characters")
    output = Path(path)
    if str(output.parent) not in ("", "."):
        output.parent.mkdir(parents=True, exist_ok=True)
        os.chmod(output.parent, 0o755)
    output.write_text(SENTENCE, encoding="utf-8")
    os.chmod(output, 0o644)
    return output


def main() -> None:
    print(SENTENCE)
    write_entry()


if __name__ == "__main__":
    main()
