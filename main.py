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


def validate_single_sentence(text: str) -> None:
    """Require the entry to be exactly one sentence.

    A one-line roast must read as a single sentence, so the check counts
    terminal marks (. ! ?) and rejects any embedded newline: a stray
    period or line break would split the roast into two thoughts.
    """
    if "\n" in text or "\r" in text:
        raise ValueError("roast must not contain a newline")
    # Count only marks that end a sentence: a mark followed by whitespace
    # or the end of the text. A period inside a word such as "make.fun"
    # is not a sentence ending, so it must not count.
    terminal_marks = 0
    for i, ch in enumerate(text):
        if ch in ".!?":
            if i + 1 == len(text) or text[i + 1] in " \t":
                terminal_marks += 1
    if terminal_marks != 1 or text[-1] not in ".!?":
        raise ValueError(
            "roast must be a single sentence ending with exactly one "
            "sentence-ending mark, found %d" % terminal_marks
        )


def main() -> int:
    print("[roast-ai-agents] writing the one-line roast to entry.txt", flush=True)
    print("[roast-ai-agents] validating the roast is a single sentence", flush=True)
    validate_single_sentence(ROAST)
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
