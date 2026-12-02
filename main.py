#!/usr/bin/env python3
"""Name the Final Boss — make.fun entry.

Writes one original final-boss name to /output/entry.txt.
Deterministic: no input, no network, no model call, no randomness,
no wall clock. The name is a fixed constant chosen for the judge's
brief: epic when spoken aloud, memorable, fitting a last encounter,
and fresh — a numbered silence, the ninth and final one, after which
nothing else speaks.
"""

import os
import sys

NAME = "The Ninth Silence"


def main() -> int:
    if not (1 <= len(NAME) <= 60 and NAME.strip()):
        raise ValueError("entry must be 1-60 non-blank characters")
    output_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(NAME)
    except OSError:
        fallback = os.path.join(os.getcwd(), "output", "entry.txt")
        os.makedirs(os.path.dirname(fallback), exist_ok=True)
        with open(fallback, "w", encoding="utf-8", newline="\n") as f:
            f.write(NAME)
        output_path = fallback
    print(f"Wrote entry to {output_path}: {NAME!r}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
