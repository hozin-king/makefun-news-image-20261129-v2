#!/usr/bin/env python3
"""Entry point for the make.fun news-image-20261129 bounty.

The graded program: copy the pre-built front page (entry.png, drawn
offline by build_news.py from stories.json) to the output directory
the grader reads from. Standard library only, no network, and the
same bytes on every run.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote %s (%d bytes)" % (dst, os.path.getsize(dst)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
