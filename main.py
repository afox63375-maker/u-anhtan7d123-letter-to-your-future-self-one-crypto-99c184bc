#!/usr/bin/env python3
"""Write a short letter to my future self about one crypto lesson."""

import os
from pathlib import Path

LETTER = """Dear future me,

Remember the screenshot? The night my balance hit its highest number, I showed my brother at dinner, like it was already savings. The market fell for weeks. The screenshot stayed perfect.

Lesson, learned the slow way: a screenshot is not money. Now, when a gain appears, I move part of it to a boring account that same day, before I can admire it.

If you're reading this rich, don't frame the number. Bank some of it.

— Past you
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LETTER, encoding="utf-8")


if __name__ == "__main__":
    main()
