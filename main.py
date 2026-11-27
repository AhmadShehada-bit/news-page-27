"""Write the front page of Friday 27 November 2026 to /output/entry.png."""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
# page.png is drawn by make_page.py and shipped in the repository
SOURCE = HERE / "page.png"
TARGET = Path("/output/entry.png")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)


if __name__ == "__main__":
    main()
