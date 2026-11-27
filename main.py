"""Copy the day's front page to the grader's output directory."""
import os
import shutil
from pathlib import Path


def main():
    source = Path(__file__).resolve().parent / "page.png"
    out_dir = Path("/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, out_dir / "entry.png")


if __name__ == "__main__":
    main()
