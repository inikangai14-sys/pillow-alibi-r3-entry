"""The Pillow's Alibi: write the pillow's one-line defence to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Don't blame me: at 2 a.m. you begged me to ignore morning-you, "
    "and I only take orders from the you who actually holds me."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
