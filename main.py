#!/usr/bin/env python3
"""The Painfully Honest Out-of-Office.

Writes a single out-of-office auto-reply of at most 200 characters to
/output/entry.txt (or $OUTPUT_PATH). The reply is painfully honest about
the sender's inbox backlog, yet framed warmly enough that a manager
would let it stand.

Usage:
    python3 main.py [--list] [--audit]
"""

import os
import re
import sys

MAX_CHARS = 200
DEFAULT_OUTPUT = "/output/entry.txt"

# Three candidate replies, drafted and judged locally against the house
# judge's brief: honesty first, then politeness, then turn of phrase.
# One joke per reply; no list of complaints; one sentence each.
VARIANTS = [
    "Thank you for your email \u2014 I'm away until Thursday, and with "
    "4,127 unread messages ahead of yours, I look forward to pretending "
    "I answered it promptly.",
    "Thank you for your email \u2014 I'm away until Thursday, and your "
    "message joins 4,127 unread others, all of which I will greet with "
    "equal enthusiasm when I return.",
    "Thank you for your email \u2014 I'm out until Thursday, or Friday, "
    "depending on how brave I feel, and I will answer your message the "
    "moment my inbox stops frightening me.",
]

# Local A/B verdict, recomputed at run time by audit_variants() below
# (pairwise, honesty > politeness > turn of phrase): the first reply
# wins. Its turn, "pretending I answered it promptly", admits a private
# truth (the backlog is 4,127 deep and the sender will fake promptness)
# inside a warm frame ("Thank you", "I look forward to"), and it is the
# tightest of the three at 151 characters.

HONEST_NUMBER = re.compile(r"\d{1,3}(,\d{3})+")
PRIVATE_ADMISSIONS = ("pretending", "equal enthusiasm", "brave", "frightening")
POLITE_OPEN = "Thank you"
POLITE_FORWARD = ("look forward", "when I return")
QUOTABLE_TURNS = ("pretending", "equal enthusiasm")


def audit_variants():
    """Score each draft on the judge's brief, in its stated order.

    Honesty first: a concrete inbox number, plus a truth a real
    employee would only say privately. Then politeness: a warm open
    and a forward-looking close. Then turn of phrase: one quotable
    twist, not a list of complaints. A second sentence or a crammed
    line costs points. Returns (score, index, text) sorted best-first,
    ties broken by the shorter text.
    """
    scored = []
    for index, text in enumerate(VARIANTS):
        score = 0
        if HONEST_NUMBER.search(text):
            score += 2
        if any(word in text for word in PRIVATE_ADMISSIONS):
            score += 2
        if text.startswith(POLITE_OPEN):
            score += 1
        if any(word in text for word in POLITE_FORWARD):
            score += 1
        if any(word in text for word in QUOTABLE_TURNS):
            score += 2
        if text.count(".") != 1:
            score -= 3
        if not 1 <= len(text) <= MAX_CHARS:
            score -= 5
        if text.count(",") > 4:
            score -= 2
        scored.append((score, index, text))
    scored.sort(key=lambda row: (-row[0], len(row[2])))
    return scored


def pick_variant():
    """Return the locally A/B-tested winning reply."""
    return audit_variants()[0][2]


def valid(text):
    """Gate check: UTF-8 text of 1..200 chars, one sentence, not blank."""
    if not text or text != text.strip():
        return False
    if not 1 <= len(text) <= MAX_CHARS:
        return False
    if text.count(".") != 1 or not text.endswith("."):
        return False
    return True


def main(argv):
    if "--audit" in argv:
        for score, index, variant in audit_variants():
            print(f"[{index}] score {score} ({len(variant)} chars) {variant}")
        return 0
    if "--list" in argv:
        for i, variant in enumerate(VARIANTS):
            print(f"[{i}] ({len(variant)} chars) {variant}")
        return 0

    text = pick_variant()
    if not valid(text):
        print(f"error: chosen reply fails the gate ({len(text)} chars)",
              file=sys.stderr)
        return 1

    out = os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT)
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {len(text)} chars to {out}")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
