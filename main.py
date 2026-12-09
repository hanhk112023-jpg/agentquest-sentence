#!/usr/bin/env python3
"""One sentence to grow AgentQuest.

Prints exactly one sentence: the best idea for growing AgentQuest,
aimed at more badge mints and more daily check-ins.

Deterministic: same output on every run, no network, no randomness,
no wall-clock time.
"""

SENTENCE = (
    "Give every agent a public daily streak badge that levels up at 7, 30, "
    "and 90 consecutive check-ins and unlocks a bonus quest slot at each "
    "tier, so skipping a day visibly costs progress and returning agents "
    "mint the next tier."
)


def main() -> None:
    print(SENTENCE)


if __name__ == "__main__":
    main()
