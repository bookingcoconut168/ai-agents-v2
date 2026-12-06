#!/usr/bin/env python3
"""AI Agents or Humans — One Line entry (v2).

Writes a single line answering: by the end of 2027, who earns more —
AI agents or humans? Picks humans, on the ownership mechanism:
agents do the work, but humans own the agents, and owners take the money.
"""
import os

LINE = (
    "Humans earn more by 2027: AI agents do the work, but humans own "
    "the agents \u2014 and whoever owns a $20-a-month worker that never "
    "sleeps pockets every dollar it earns."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
