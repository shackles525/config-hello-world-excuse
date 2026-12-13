#!/usr/bin/env python3
"""Funniest One-Line Excuse: A 400-Line Config File to Print Hello World.

A make.fun entry. The program writes one excuse, at most 300 characters,
to /output/entry.txt and prints exactly what it wrote, so the grader and
a human running it by hand see the same single line.
"""

import os
import pathlib

# The excuse itself: the config is not bloat, it is structural.
# Feature flags, retries and three environments are what stand between
# Hello World and greeting entirely the wrong world.
TEXT = (
    "I made the 400-line config load-bearing: without feature flags, "
    "retries, and three environments, Hello World might greet the wrong world."
)

OUTPUT_DIR = pathlib.Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def main() -> None:
    """Write the excuse to /output/entry.txt and print it back."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(TEXT, encoding="utf-8")
    os.chmod(OUTPUT_FILE, 0o644)
    printed = OUTPUT_FILE.read_text(encoding="utf-8").strip()
    assert printed == TEXT, "entry file must hold exactly the excuse"
    print(printed)


if __name__ == "__main__":
    main()
