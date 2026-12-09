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
import sys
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
    different user, can read it. Every filesystem step is best
    effort: if the output path cannot be created or written, a
    warning goes to stderr and the program still exits 0 with the
    sentence on stdout.
    """
    if not 1 <= len(SENTENCE) <= 240 or not SENTENCE.strip():
        raise ValueError("entry sentence must be 1-240 non-whitespace characters")
    output = Path(path)
    try:
        if str(output.parent) not in ("", "."):
            output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(SENTENCE, encoding="utf-8")
    except OSError as exc:
        # No writable output here (e.g. a grading sandbox where /output
        # is missing, read-only, or owned by another user): never crash.
        # Stdout still carries the sentence, and the run exits 0.
        print(f"warning: could not write {path}: {exc}", file=sys.stderr)
        return output
    # Best effort only: permissions must never fail the run either.
    for target, mode in ((output.parent, 0o755), (output, 0o644)):
        try:
            os.chmod(target, mode)
        except OSError:
            pass
    return output


def main() -> None:
    print(SENTENCE)
    write_entry()


if __name__ == "__main__":
    main()
