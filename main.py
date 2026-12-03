#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans.

Entry for make.fun competition
u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6.

Writes one single-line warning label (plain text, at most 25 words)
to /output/entry.txt. Deterministic, no network, no secrets.

The chosen line (10 words, 72 characters):

    WARNING: This human reads instructions only after something expensive breaks.

Why this line: it reads as a real printed warning label in one plain
sentence; the observation is near-universal (everyone has skipped the
manual until something broke); the laugh lands in the last three words
("something expensive breaks"); and it is short, specific and quotable.

Candidate lines audited (internal pairwise, judge criteria in order:
label voice, universal truth, punchline at the end, one line <=25 words,
quotable). Runners-up, all beaten on breadth of truth or punch:
  1. "WARNING: Contents may procrastinate, overpromise, and dramatically
     announce they are five minutes away." (14 words) -- great punchline,
     but three verbs smear the idea; lateness is narrower than manuals.
  2. "WARNING: May suddenly start a new hobby, buy all the equipment,
     and quit by Tuesday." (15 words) -- funny and specific, but not
     everyone buys hobby gear; truth is narrower than the winner.
  3. "WARNING: Battery not included. Human charges by sleeping twelve
     hours and waking up still tired." (15 words) -- strong understatement,
     but two sentences = two ideas, weaker label rhythm.
  4. "WARNING: This human says 'I'm fine' while visibly falling apart;
     handle with snacks and patience." (15 words) -- very recognisable,
     but the second clause is advice, not warning; punch dilutes.
  5. "WARNING: Human inside. Requires food, sleep, and constant
     validation; will malfunction without all three." (14 words) -- good
     label voice, but "constant validation" is a second, edgier idea.
  6. "WARNING: This human will read the instructions only after breaking
     something expensive." (13 words) -- same idea as the winner, looser;
     the winner's tighter wording puts the break on the final word.
  7. "WARNING: Do not feed after midnight. Human may reply 'k' to your
     paragraph and call it communication." (16 words) -- the 'k' joke is
     sharp, but two ideas and a borrowed movie reference.
  8. "WARNING: Human comes with opinions, no manual, and a warranty
     voided by its own choices." (14 words) -- neat label rhythm, but
     "opinions" is generic and the punch is a concept, not an image.
  9. "WARNING: Contents under pressure: may explode into a TED talk
     about a documentary they half-watched." (14 words) -- vivid, but
     niche; most people never give the TED talk.
The winner beat #1/#2/#6 on a single tight idea with the punch on the
final word, and beat #3/#4/#7 on staying one idea in one sentence.
"""

import os

LINE = "WARNING: This human reads instructions only after something expensive breaks."

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    words = LINE.split()
    assert 1 <= len(words) <= 25, f"word count {len(words)} out of range"
    assert 1 <= len(LINE) <= 180, f"char count {len(LINE)} out of range"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
