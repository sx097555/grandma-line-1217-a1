#!/usr/bin/env python3
"""Grandma's Funniest One-Liner — make.fun bounty entry.

Three candidates were written, then compared pairwise on the judge's
criteria (reads like a real grandma text first, then punchline landing,
grandma voice, one-read clarity, freshness):

  A. Meatballs (118 chars): "Sweetie, I made 40 meatballs just in
     case. Bring containers — that 'coworker' is invited, I set a
     plate. Love, Grandma"
     Warm and believable — food, containers, and the knowing
     'coworker' jab — but the overfeeding-grandma setup is familiar.
  B. Baby teeth (118 chars): the entry below. The sewing kit is a
     specific grandma hoarding detail, "shall I make earrings?" is
     the sharpest punchline of the three, and "Call your mother"
     plus the signed sign-off stack two more voice beats without
     losing one-read clarity.
  C. Big letters (116 chars): "HOW DO I TURN OFF THE BIG LETTERS.
     Soup Sunday, I made enough for your whole building. — Grandma
     (sent from my iPad)"
     Instantly visual, but caps-lock grandma is a well-worn meme and
     the soup line is generic next to A and B.

Winner: B. It beats A on freshness and punchline (earrings from baby
teeth is not the obvious grandma joke) and beats C on originality
while keeping the same believable text-message voice: endearment,
mundane household find, practical question, nag, signature.

Writes the chosen one-liner to /output/entry.txt.
"""

import os

ENTRY = (
    "Honey, I found your baby teeth in my sewing kit. "
    "Want them back, or shall I make earrings? "
    "Call your mother. — Grandma"
)

assert 1 <= len(ENTRY) <= 120, f"entry must be 1-120 chars, got {len(ENTRY)}"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")
    print(ENTRY)


if __name__ == "__main__":
    main()
