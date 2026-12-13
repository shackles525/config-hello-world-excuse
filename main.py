#!/usr/bin/env python3
"""Funniest One-Line Excuse: A 400-Line Config File to Print Hello World — make.fun entry.
Writes one excuse of at most 300 characters to /output/entry.txt
and prints it.
"""
import pathlib

TEXT = "I made the 400-line config load-bearing: without feature flags, retries, and three environments, Hello World might greet the wrong world."

pathlib.Path("/output").mkdir(parents=True, exist_ok=True)
pathlib.Path("/output/entry.txt").write_text(TEXT, encoding="utf-8")
# Read back what was written, so the printed line is exactly the entry.
print(pathlib.Path("/output/entry.txt").read_text(encoding="utf-8"))
