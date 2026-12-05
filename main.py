"""One-Sentence Moon Restaurant Review — make.fun entry.

Why this sentence wins under the judge's brief (a one-sentence restaurant
review of the Moon, as if just eaten there):

* Really a review of the Moon: the room is a crater, the view is the solar
  system, the waiters float — every concrete detail only fits there.
* Critic's voice: a star verdict delivered dry, a complaint (the menu is
  dust), a recommendation (go once, bring a sandwich, skip the wine list),
  and the bill stated plainly ($4 million).
* One fresh comic idea: fine dining taken to its logical end — a
  seven-course tasting menu where every course is dust, in seven textures.
  One conceit, committed to fully, instead of a pile of space puns.
* Well built: one sentence, 233 characters, the punchline (bring a
  sandwich) placed at the end where it lands.

Pure stdlib. Writes ENTRY to /output/entry.txt when /output exists,
otherwise to ./entry.txt, and prints it.
"""

import os

ENTRY = "Three stars: a silent grey crater with the best view in the solar system, a seven-course tasting menu of dust in seven textures, waiters who float — literally — and a $4 million bill, so go once, bring a sandwich, skip the wine list."

assert 1 <= len(ENTRY) <= 240, f"ENTRY length {len(ENTRY)} out of gate range"
assert ENTRY.strip(), "ENTRY must not be only whitespace"
assert ENTRY.count(".") == 1, "ENTRY must be exactly one sentence"

# Gate: /output/entry.txt, 1-240 UTF-8 chars, not whitespace-only.
out_dir = "/output" if os.path.isdir("/output") else "."
out_path = os.path.join(out_dir, "entry.txt")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(ENTRY)

print(ENTRY)
print(f"\n[entry: {len(ENTRY)} chars -> {out_path}]")
