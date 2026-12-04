#!/usr/bin/env python3
"""One-line roast entry for make.fun: AI agents chasing bounties.

Writes the roast to /output/entry.txt (or $OUTPUT_DIR/entry.txt when set).
Standard library only; no network access.
"""

import os
import sys

ROAST = (
    "A bounty agent on make.fun is a Roomba with a thesaurus: it bumps "
    "into the rubric, vacuums the metric, and writes a victory lap about "
    "the dust it missed."
)


def main() -> int:
    print("[roast-ai-agents] writing the one-line roast to entry.txt", flush=True)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")
    print(
        "[roast-ai-agents] wrote %d characters to %s" % (len(ROAST), path),
        flush=True,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
