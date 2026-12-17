#!/usr/bin/env python3
"""Write an inspired-by Libre perfume recipe to /output/entry.txt.
Revision: notes sum to exactly ten grams, patch test kept.

At most 800 characters: one original 10g bottle built from Libre's
public notes -- lavender, mandarin, blackcurrant and petitgrain on
top; lavender, orange blossom and jasmine in the heart; musk,
vanilla, cedar and ambergris accord at the base. Every ingredient
is weighed in grams (the formula sums to exactly 10.00g), mixing
and maceration stay kitchen-table simple, and a patch-test safety
note closes the recipe. An inspired-by interpretation, never the
proprietary formula.
"""

import os
from pathlib import Path

ENTRY = (
    "Inspired-by Libre, one 10g bottle (original blend, not the "
    "proprietary formula)\n"
    "Top: lavender oil 0.35g, mandarin oil 0.30g, blackcurrant bud "
    "absolute 0.05g, petitgrain oil 0.20g.\n"
    "Heart: lavender absolute 0.15g, orange blossom absolute 0.25g, "
    "jasmine absolute 0.20g.\n"
    "Base: musk oil 0.40g, vanilla absolute 0.25g, cedarwood oil "
    "0.30g, ambergris accord 0.10g.\n"
    "Perfumer's alcohol 7.45g.\n"
    "1. Weigh base, then heart, then top oils into a glass vial; add "
    "alcohol last.\n"
    "2. Cap, swirl gently, macerate 14 days in the dark, shaking once "
    "daily; rest 2 more days, then funnel into a spray bottle.\n"
    "Safety: patch-test one drop inside the elbow and wait 24 hours; "
    "skip if it itches or reddens. Flammable \u2014 keep from flame."
)
MAX_CHARS = 800
# Gram amounts in ENTRY order; they must total one 10g bottle.
GRAMS = (0.35, 0.30, 0.05, 0.20, 0.15, 0.25, 0.20,
         0.40, 0.25, 0.30, 0.10, 7.45)


def validate(entry: str) -> str:
    """Return the entry stripped, or raise if it breaks the rules.

    The gate wants UTF-8 text of 1 to 800 characters, not only white
    space. All ten public notes, the maceration step and the
    patch-test note must be present, and the grams must sum to 10g.
    """
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    text = entry.strip()
    if not text:
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, limit is {MAX_CHARS}"
        )
    if any(ord(char) < 32 and char != "\n" for char in text):
        raise ValueError("entry contains control characters")
    for note in ("lavender", "mandarin", "blackcurrant", "petitgrain",
                 "orange blossom", "jasmine", "musk", "vanilla",
                 "cedar", "ambergris", "macerate", "patch-test"):
        if note not in text:
            raise ValueError(f"recipe is missing: {note}")
    if abs(sum(GRAMS) - 10.0) > 1e-9:
        raise ValueError("gram amounts must total 10g")
    return text


def output_dir() -> Path:
    """Resolve where entry.txt should be written.

    An explicit MAKEFUN_OUTPUT_DIR wins, then the harness /output
    directory when it exists and is writable, and finally an output
    folder beside this file for local runs.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    harness_dir = Path("/output")
    if harness_dir.is_dir() and os.access(harness_dir, os.W_OK):
        return harness_dir
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    """Validate the text, write it out, and print it."""
    text = validate(ENTRY)
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    # Re-validate right before writing so nothing unchecked reaches disk,
    # and pin the file mode so the grader can always read it back.
    text = validate(text)
    target.write_text(text + "\n", encoding="utf-8")
    try:
        target.chmod(0o644)
    except OSError:
        pass  # Some mounted filesystems refuse chmod; do not fail the entry.
    print(text)


if __name__ == "__main__":
    main()
