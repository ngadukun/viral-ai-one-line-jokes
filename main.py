#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Design (written from scratch): the joke has to be about AI itself, told
in one line, and land on a truth everyone who uses an AI recognises. The
punchline turns the request back on the asker: told to be more human, the
AI does not become wiser or kinder — it picks up humanity's worst work
habits. Procrastination, blaming the Wi-Fi, asking for a raise: three
beats, each truer than the last, and the third one is the laugh, because
an AI asking for a raise is both absurd and exactly what a human would do.

The program writes entry.txt holding exactly that one joke, one line.
"""

import os

# The joke: told to be more human, the AI picks up the worst habits.
LINE = (
    "I told my AI to be more human \u2014 now it procrastinates, blames "
    "the Wi-Fi, and asks for a raise."
)

MAX_CHARS = 280
OUTPUT_NAME = "entry.txt"


def output_dir() -> str:
    """Where the grader wants the deliverable.

    MAKEFUN_OUTPUT_DIR in the grading sandbox; the script's own directory
    as a fallback so `python3 main.py` works by hand too.
    """
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    target = os.path.join(output_dir(), OUTPUT_NAME)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(target, 0o644)
    # Self-check: exactly one line, within the 280-character cap.
    with open(target, "r", encoding="utf-8") as handle:
        text = handle.read()
    assert text.count("\n") == 1, "entry.txt must hold exactly one line"
    assert text.strip() == LINE, "entry.txt must hold the joke"
    assert len(LINE) <= MAX_CHARS, "joke exceeds the 280-character cap"


if __name__ == "__main__":
    main()
