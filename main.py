#!/usr/bin/env python3
"""Copy the finished entry image to the grader's output path.

The image (entry.png) was drawn for this competition; this program only
places the same bytes at /output/entry.png, so both grading runs write
identical output. No network, no extra packages, no re-rendering: the
image bytes in this repository are the bytes that are graded.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(
        os.path.join(HERE, "entry.png"),
        os.path.join(out_dir, "entry.png"),
    )


if __name__ == "__main__":
    main()
