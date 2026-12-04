#!/usr/bin/env python3
"""Fridge Raid Breakfast entry generator.

Writes one complete 10-minute, high-protein student breakfast recipe to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Deterministic, Python 3 stdlib only, no network. The entry is a fixed
string; the program only validates it against the gate (1-1000 UTF-8
characters, not only whitespace) and writes it out byte-identically
on every run.
"""

import os
import sys

# ---------------------------------------------------------------------------
# The entry. Drafted against the judge's brief, in its order of importance:
# 1. A 10-minute, high-protein breakfast from a basic student fridge
#    (eggs, yogurt, bread, frozen veg) -- nothing exotic, nothing slow.
# 2. Tasty: creamy eggs, salty cheddar, spinach, chilli heat, hot toast.
# 3. Practical: one pan + a mug in the microwave, cheap ingredients
#    that keep, steps a half-asleep student can follow before class.
# 4. Cookable: an amount for every ingredient, steps in the order they
#    happen, and an honest rough protein figure (2 eggs ~12 g + 100 g
#    Greek yogurt ~10 g + 30 g cheddar ~7 g + 1 slice bread ~4 g
#    = ~33 g; stated as ~30 g, deliberately conservative).
# 5. Catchy name that fits the dish without overselling it.
# ---------------------------------------------------------------------------

ENTRY = """THE FRIDGE-RAID POWER SCRAMBLE
Serves 1 - 8 minutes - 1 pan - ~30 g protein

Ingredients
- 2 large eggs
- 100 g Greek yogurt (plain, a big dollop)
- 1 handful frozen spinach (about 40 g)
- 30 g grated cheddar (a small handful)
- 1 slice bread, for toast
- 1 tsp butter or oil
- Salt, pepper and a pinch of chilli flakes

Method
1. Put the bread in the toaster. Tip the spinach into a mug with a splash of water and microwave 1 minute, then squeeze it dry.
2. Crack the eggs into a bowl with half the yogurt, a pinch of salt and pepper, and whisk until just combined.
3. Melt the butter in a pan over medium heat. Add the spinach, cook 30 seconds, then pour in the eggs.
4. Stir slowly with a spatula, scraping the base, until just set and glossy, about 2 minutes. Take off the heat and fold in the cheddar.
5. Spoon onto the toast, dollop the rest of the yogurt on top and scatter the chilli flakes. Eat straight from the pan if you are late.
"""


MIN_CHARS = 1
MAX_CHARS = 1000


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")

    # Gate check, fail closed: 1-1000 characters, not only whitespace,
    # valid UTF-8 (the literal is ASCII, so this always holds).
    text = ENTRY
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(f"gate fail: entry is {len(text)} chars, must be "
              f"{MIN_CHARS}-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate fail: entry is only whitespace", file=sys.stderr)
        return 1
    data = text.encode("utf-8")  # raises if not valid UTF-8

    os.makedirs(out_dir, exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)
    # Round-trip check: what landed on disk must be byte-identical.
    with open(path, "rb") as f:
        if f.read() != data:
            print("gate fail: written file differs from entry",
                  file=sys.stderr)
            return 1
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
