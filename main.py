#!/usr/bin/env python3
"""Entry point: draw the 28 November 2026 world-news image.

Writes one PNG to /output/entry.png when that directory exists (the
harness layout), otherwise to entry.png next to this file. The drawing
is fully deterministic, so two runs write identical bytes.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from generate_news_image import build


def main():
    if os.path.isdir("/output"):
        target = "/output/entry.png"
    elif len(sys.argv) > 1:
        target = sys.argv[1]
    else:
        target = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              "entry.png")
    build(target)


if __name__ == "__main__":
    main()
