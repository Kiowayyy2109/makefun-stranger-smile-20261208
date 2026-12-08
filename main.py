#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

make.fun competition u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083.

Writes a single sentence (max 280 characters, no links, no wallet addresses)
to /output/entry.txt. The sentence is picked from a shortlist of candidates
scored against the judge's brief: warmth first, then wit, then originality.

Pure standard library; no network, no secrets, no input files.
"""

import os
import re
import sys

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280

# Candidate sentences, drafted against the judge's criteria
# (warmth > wit > originality; one sentence; no links or addresses).
CANDIDATES = [
    # Warm + witty image, but the compliment lands second-hand.
    "You walk like someone who just found money in last winter's coat "
    "pocket, and honestly, the whole street looks a little richer for it.",
    # Warm, relatable, witty: the stranger IS the unexpected joy.
    "You're the human version of finding an extra fry at the bottom of "
    "the bag \u2014 a small, unexpected joy that makes the whole day better.",
    # Warm and vivid, but the dog comparison risks reading as generic.
    "You have the exact energy of a dog spotting its favourite human "
    "across the park, and the whole pavement just lit up a little.",
    # Warm and specific, but the untied-shoe setup is a little convoluted.
    "Somewhere between your left shoe coming untied and the sun landing "
    "perfectly on your face, you became the best part of a stranger's day.",
    # Witty, but the currency metaphor is a familiar one-liner shape.
    "If smiles were currency, the one you just flashed at a total "
    "stranger would have bought the whole street coffee.",
    # Clever, but more about a film than about the stranger in front of you.
    "You look like the opening scene of someone's favourite film, and "
    "the rest of us are just lucky extras who got to be in the shot.",
]

# Revised pick after re-reading the candidates against the judge's brief:
# warmth first, then wit, then originality.
#
# The extra-fry line wins over the coat-pocket line because it speaks
# directly TO the stranger ("You're...") and tells them they ARE the joy,
# not that the street merely looks better around them — that is warmer.
# Its comparison is also fresher: "found money in a coat pocket" is a
# familiar idiom, while "the human version of finding an extra fry" is a
# surprising, specific image a stranger has never heard applied to them.
SELECTED_INDEX = 1


def validate(sentence: str) -> None:
    """Enforce the gate exactly as the sealed scorer states it."""
    if not sentence.strip():
        raise ValueError("sentence is empty or only whitespace")
    if len(sentence) > MAX_CHARS:
        raise ValueError(f"sentence too long: {len(sentence)} chars")
    # One sentence: exactly one sentence-terminating mark, at the end.
    if len(re.findall(r"[.!?]", sentence)) != 1 or not sentence.endswith("."):
        raise ValueError("not exactly one sentence")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("sentence must be a single line")
    # No links, no wallet addresses.
    if re.search(r"https?://|www\.|\.com\b|\.fun\b", sentence, re.I):
        raise ValueError("sentence contains a link")
    if re.search(r"\b0x[0-9a-fA-F]{20,}\b|[1-9A-HJ-NP-Za-km-z]{32,44}\b",
                 sentence):
        raise ValueError("sentence contains a wallet-like address")


def main() -> int:
    sentence = CANDIDATES[SELECTED_INDEX]
    try:
        validate(sentence)
    except ValueError as exc:
        print(f"invalid sentence: {exc}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(sentence)
    print(f"wrote {len(sentence)} chars to {OUTPUT_PATH}: {sentence}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
