# SPDX-License-Identifier: MIT
"""The Pillow's Alibi: One Funny Line.

Writes one deterministic English line (<=160 characters) spoken by a
pillow defending itself for making its owner late, to
``$OUTPUT_DIR/entry.txt`` (default ``/output/entry.txt``).
"""

import os
from pathlib import Path

LINE = (
    "He spooned me, drooled, 'Save me from work,' then blamed me "
    "for making him late. I'm stuffed with loyalty, not alarms."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160 and LINE.strip()
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
