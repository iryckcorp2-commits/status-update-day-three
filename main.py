#!/usr/bin/env python3
"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

Writes one line (115 chars; gate 1-160) to entry.txt in
$MAKEFUN_OUTPUT_DIR, or /output when that variable is unset.
Deterministic, stdlib only, no network.
"""
import os

LINE = (
    "Day three update: I have renamed the five-minute task "
    "'Phase One,' so not finishing it is now officially a roadmap."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
