#!/usr/bin/env python3
"""Write the one-line grilled cheese recipe to /output/entry.txt.

Gate: UTF-8 text, 1 to 200 characters, not only white space, one sentence.
Stdlib only, no network.
"""
import os
import sys

# Mechanism: frozen butter grated on the outside melts evenly without
# tearing the crumb; the upright rest vents steam so both crusts stay crisp.
LINE = (
    "Grate frozen butter over the outsides of two sourdough slices, fill "
    "with 60g grated sharp cheddar and two American slices, cook low "
    "4 minutes a side flipping once, then rest upright 1 minute to vent."
)


def check(line):
    assert line.strip(), "line is blank"
    assert "\n" not in line, "line must be a single line"
    assert 1 <= len(line) <= 200, f"gate: {len(line)} chars, need 1-200"
    assert line.endswith("."), "one sentence, ending with a full stop"
    assert line.count(".") == 1, "exactly one sentence"


def main():
    check(LINE)
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        back = f.read()
    assert back == LINE + "\n", "read-back mismatch"
    check(back.strip())
    print(f"wrote {path}: {len(LINE)} chars")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
