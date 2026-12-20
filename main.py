"""Mom Just Learned to Text: The One-Liner.

Writes the entry line to /output/entry.txt. When MAKEFUN_OUTPUT_DIR is
set, that directory stands in for /output, so the entry can be run and
checked locally:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
    cat out/entry.txt

The line itself: a mom's very first text, typed in all caps and signed
off like a letter -- sent the same afternoon she also discovered phone
location sharing, which is bad news for a kid at a casino at noon.
"""

import os

LINE = (
    "HELLO HONEY THIS IS MOM. I LEARNED TO TEXT AND USE FIND MY. "
    "WHY ARE YOU AT THE CASINO AT NOON? CALL ME. LOVE MOM"
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, "the one-liner must fit in 120 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
