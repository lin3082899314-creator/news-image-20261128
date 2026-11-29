#!/usr/bin/env python3
"""Entry point: draw the 28 November 2026 world-news image.

Writes one PNG to the first writable of:
  1. argv[1], if an explicit output path was given,
  2. $MAKEFUN_OUTPUT_DIR/entry.png, if that variable is set,
  3. /output/entry.png (the harness layout),
  4. /tmp/entry.png.
The drawing is fully deterministic, so two runs write identical bytes.

Exit codes are stage-specific, so the grader's reported exit code says
which stage failed. No uncaught exception is ever allowed to escape
and produce the generic exit 1:
    0  success
   10  PIL import failed
   11  importing generate_news_image failed
   12  font loading failed inside build()
   13  build() failed for a non-font reason
   14  saving failed on every candidate output location
   15  unexpected failure outside the stages above
"""

import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)


def _fail(code, msg):
    sys.stderr.write("main.py: %s\n" % msg)
    sys.exit(code)


def _candidates():
    cands = []
    if len(sys.argv) > 1:
        cands.append(sys.argv[1])
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        cands.append(os.path.join(env_dir, "entry.png"))
    cands.append("/output/entry.png")
    cands.append("/tmp/entry.png")
    return cands


def _looks_like_font_error(exc):
    text = ("%s: %s" % (type(exc).__name__, exc)).lower()
    if ".ttf" in text or "truetype" in text or "font" in text:
        return True
    filename = getattr(exc, "filename", None)
    return bool(filename) and str(filename).lower().endswith(".ttf")


def main():
    # Stage 1: PIL must import.
    try:
        import PIL  # noqa: F401
    except Exception as exc:  # noqa: BLE001 - diagnostic exit code
        _fail(10, "PIL import failed: %r" % (exc,))

    # Stage 2: the generator module must import.
    try:
        from generate_news_image import build
    except Exception as exc:  # noqa: BLE001 - diagnostic exit code
        _fail(11, "import generate_news_image failed: %r" % (exc,))

    # Stage 3: build (and save), retrying the save across candidates.
    last_exc = None
    for target in _candidates():
        try:
            build(target)
        except Exception as exc:  # noqa: BLE001 - diagnostic exit code
            if _looks_like_font_error(exc):
                _fail(12, "font loading failed: %r" % (exc,))
            filename = getattr(exc, "filename", None)
            if (isinstance(exc, OSError) and filename
                    and os.path.abspath(str(filename))
                    == os.path.abspath(target)):
                # Save to this location failed; try the next candidate.
                sys.stderr.write(
                    "main.py: cannot write %s (%r); trying next location\n"
                    % (target, exc))
                last_exc = exc
                continue
            _fail(13, "build failed: %r" % (exc,))
        else:
            sys.stderr.write("main.py: wrote %s\n" % target)
            return 0
    _fail(14, "could not save to any output location; last error: %r"
               % (last_exc,))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except SystemExit:
        raise
    except Exception as exc:  # noqa: BLE001 - never leak a bare exit 1
        sys.stderr.write("main.py: unexpected failure: %r\n" % (exc,))
        sys.exit(15)
