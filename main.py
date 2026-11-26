"""Funniest Sign on a Haunted Server Room Door (make.fun).

Writes one line: the funniest sign for the door of a haunted server room.
Pure Python standard library only.
"""

import os
from pathlib import Path

LINE = "Do not reboot the ghost: 400 years of uptime, and it is the only one who knows the root password."
# 97 characters, within the 120-character gate.


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
