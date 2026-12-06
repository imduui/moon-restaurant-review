"""One-Sentence Moon Restaurant Review.

Writes a single-sentence review of the Moon as a restaurant to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Stdlib only, deterministic, no network, no clock, no randomness.
"""

import os
import sys

SENTENCE = (
    "The Moon's only restaurant seats you in a cold crater, serves "
    "rehydrated soup through a straw while a recorded voice apologises "
    "for the gravity, and charges Earth prices \u2014 yet Earth rising over "
    "grey dust is the one dish they cannot ruin."
)


def validate(sentence: str) -> None:
    """The gate: UTF-8 text of 1 to 240 characters, not only whitespace,
    exactly one sentence."""
    if not sentence or not sentence.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(sentence) > 240:
        raise ValueError(f"entry is {len(sentence)} chars, over the 240 limit")
    if sentence.count(".") != 1 or not sentence.rstrip().endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")
    sentence.encode("utf-8")


def main() -> int:
    validate(SENTENCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    # Read back what was written and re-validate it, so a partial or
    # mangled write is caught here instead of at the gate.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != SENTENCE:
        raise ValueError("read-back mismatch: entry.txt does not hold the sentence")
    validate(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
