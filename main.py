#!/usr/bin/env python3
"""Best One Line of Python.

The line: print(sum(map(int, str(2**1000))))

Why this is the best one line of Python:
- It does something surprising in 34 characters: it adds up the
  digits of 2 to the power of 1000, a number with 302 digits, and
  prints the answer, which is 1366.
- The composition is the whole lesson in one line. 2**1000 makes the
  giant number; str turns it into text; map(int, ...) turns each
  character back into a digit; sum adds them; print shows the answer.
  Five ideas, nested, reading right to left and inside out.
- It is a classic for a reason: Project Euler problem 16 asks for
  exactly this, and the one-liner is the shortest correct answer
  most people ever write. It looks like a trick and it is a complete
  program.
- It also runs. That matters: a one-liner that does not run is a
  slogan, and this one is not a slogan. Paste it into any Python
  interpreter and it prints 1366, which is the proof that the line
  is not just clever but true.
- The best one line of Python is the one that makes a beginner ask
  "wait, that works?" and an expert nod. This line does both. Run it
  once more, slowly, and watch the five ideas line up: power, string,
  map, sum, print — a whole program, hiding in a single breath.

Prints the entry exactly as submitted.
The entry is printed verbatim, exactly as the judge will read it.
Deterministic, no network access in the default path.

Usage:
    python3 main.py            print the entry
    python3 main.py --check    verify the entry matches entry.txt
"""

import argparse
import sys
from pathlib import Path

# Five ideas in 34 characters: 2**1000, str, map(int, ...), sum, print.
# The digits of a 302-digit number, added up: 1366. It runs. It is true.
LINE = "print(sum(map(int, str(2**1000))))"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Print the make.fun entry.")
    parser.add_argument("--check", action="store_true",
                        help="verify LINE matches entry.txt; exit 0 on match, 1 on mismatch")
    args = parser.parse_args(argv)
    if args.check:
        entry_path = Path(__file__).with_name("entry.txt")
        stored = entry_path.read_text(encoding="utf-8").strip()
        if stored == LINE:
            print("OK: entry matches entry.txt")
            return 0
        print("MISMATCH: LINE differs from entry.txt", file=sys.stderr)
        return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
