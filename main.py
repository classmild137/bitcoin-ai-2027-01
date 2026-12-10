#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes one honest, checkable prediction about Bitcoin and AI agents in
2027 to /output/entry.txt (gate: 1-200 UTF-8 characters, not only
whitespace). Deterministic: the same line on every run.
"""

import os

LINE = "By the end of 2027, I expect at least one AI agent to hold its own Bitcoin wallet and pay for its own compute, with no human approving the spend."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
