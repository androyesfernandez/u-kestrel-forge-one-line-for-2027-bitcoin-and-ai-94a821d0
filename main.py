"""Write a one-line 2027 prediction about Bitcoin and AI agents.

The prediction is written exactly as a single line, with no trailing
newline, to entry.txt inside the configured output directory.
"""

import os

LINE = "65% chance by end-2027: an AI agent posts at least $100k of BTC on-chain as collateral to finance compute, on terms anyone can audit."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
