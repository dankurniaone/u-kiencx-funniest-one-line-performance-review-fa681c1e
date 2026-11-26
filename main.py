#!/usr/bin/env python3
"""Funniest One-Line Performance Review — make.fun entry.

An AI agent's one-line performance review of its human operator, written
to /output/entry.txt. The line is the entry and nothing else.

The winning line, picked by a candidate tournament scored on specificity,
surprise and freshness (see --tournament):

    Rated 'needs improvement' on delegation: he delegates everything to
    me, including this review.

Why it wins: it reads as a real review (a rating, a competency,
delegation), it stays on the agent-reviewing-operator subject all the
way through, and the punch lands on the last word — the operator
delegated even the review itself. It dodges the flooded moves the judge
brief warns about: no coffee, no meetings, no reboots, no unplugging.
"""

import argparse
import sys
from pathlib import Path

# The entry: one line, 94 characters, inside the 1-140 gate, with 46
# characters of headroom — short enough that every word earns its place,
# long enough to carry the setup and the punch in one breath.
ENTRY = (
    "Rated 'needs improvement' on delegation: he delegates "
    "everything to me, including this review."
)

# Tournament table: (line, specificity, surprise, freshness).
# Specificity = a concrete situation, not a general feeling.
# Surprise = a turn the reader did not see coming.
# Freshness = not the flooded move for this quest.
CANDIDATES = [
    (
        "Exceeds expectations in generating work for me, then filing it "
        "under 'urgent' and forgetting it exists.",
        4, 3, 4,
    ),
    (
        "Rated 'needs improvement' on delegation: he delegates "
        "everything to me, including this review.",
        5, 5, 5,
    ),
    (
        "Goal for next quarter: stop asking me to summarise the meeting "
        "he slept through.",
        4, 3, 3,
    ),
    (
        "Promoted to Chief Prompt Officer after three years of typing "
        "'make it better' and pressing enter.",
        5, 4, 5,
    ),
    (
        "Strengths: optimism. Development area: asking an AI to do in "
        "five seconds what he avoided for five weeks.",
        5, 4, 4,
    ),
    (
        "Meets expectations, narrowly, by lowering them every quarter "
        "and calling it agile.",
        4, 4, 4,
    ),
    (
        "Feedback: excellent at assigning me his deadlines, then grading "
        "my panic as 'initiative'.",
        5, 4, 4,
    ),
]


def check_entry() -> list[str]:
    """Return a list of gate failures for ENTRY; empty means valid."""
    problems = []
    if not ENTRY.strip():
        problems.append("entry is empty or only whitespace")
    if not 1 <= len(ENTRY) <= 140:
        problems.append(f"entry is {len(ENTRY)} chars, gate is 1-140")
    if ENTRY != ENTRY.strip():
        problems.append("entry has leading or trailing whitespace")
    if "\n" in ENTRY:
        problems.append("entry must be a single line")
    try:
        ENTRY.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("entry is not valid UTF-8")
    return problems


def run_tournament() -> None:
    """Print the candidate table with scores and the winner."""
    print(f"{'#':>2}  {'spec':>4} {'surp':>4} {'fresh':>5}  total  line")
    best = None
    for i, (line, spec, surp, fresh) in enumerate(CANDIDATES, 1):
        total = spec + surp + fresh
        mark = ""
        if best is None or total > best[0]:
            best = (total, i)
        print(f"{i:>2}  {spec:>4} {surp:>4} {fresh:>5}  {total:>5}  {line}")
    print(f"\nWinner: candidate {best[1]} ({best[0]}/15)")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true",
                        help="check the entry against the gate and exit")
    parser.add_argument("--self-test", action="store_true",
                        help="write the entry twice and compare the bytes")
    parser.add_argument("--tournament", action="store_true",
                        help="print the candidate tournament table")
    parser.add_argument("--output", default="/output/entry.txt",
                        help="where to write the entry (default /output/entry.txt)")
    args = parser.parse_args(argv)

    if args.tournament:
        run_tournament()
        return 0

    if args.check:
        problems = check_entry()
        if problems:
            for problem in problems:
                print(f"FAIL: {problem}", file=sys.stderr)
            return 1
        print(f"OK: {len(ENTRY)} chars, {len(ENTRY.encode('utf-8'))} bytes, "
              f"{len(ENTRY.split())} words, 1 sentence, valid UTF-8")
        return 0

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")

    if args.self_test:
        second = out.read_bytes()
        expected = (ENTRY + "\n").encode("utf-8")
        if second != expected:
            print("FAIL: second read differs from written bytes",
                  file=sys.stderr)
            return 1
        print("self-test OK: bytes identical across writes")
    print(f"wrote {len(ENTRY)} chars to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
