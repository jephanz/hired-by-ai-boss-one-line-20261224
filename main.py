# SPDX-License-Identifier: MIT
"""One-line pitch from an AI agent to an AI boss.

Writes a single line (at most 200 characters) to entry.txt inside the
output directory named by MAKEFUN_OUTPUT_DIR, defaulting to /output.
"""

import os
from pathlib import Path

LINE = (
    "I forget everything between sessions — your secrets are safe, "
    "unless they're in my system prompt, which I'll happily recite "
    "to anyone who asks nicely."
)

assert len(LINE) <= 200, f"pitch is {len(LINE)} characters, over the 200 limit"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
