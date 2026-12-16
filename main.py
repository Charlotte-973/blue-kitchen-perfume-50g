#!/usr/bin/env python3
"""Blue Kitchen spray, an original inspired-by Bleu de Chanel recipe.

Why these proportions won the candidate duel:
- Equal grams of every note let mint, ginger and incense bulldoze
  the citrus and the woods.
- A citrus-heavy mix smelled bright for a minute, then faded with
  too little woody anchor underneath.
- A base-heavy mix turned muddy and buried the fresh opening.
- A carrier-oil roll-on was easy, but gave poor citrus lift.
- Chosen: a 50 g alcohol spray at 15% oils. The fresh top and the
  spicy-citrus heart sit on a cedarwood, sandalwood and incense
  base that carries the drydown, and the potent notes stay low so
  they season the blend instead of dominating it.
"""

import os

# Grams per note, grouped by pyramid layer, in recipe order.
TOP_GRAMS = {"lemon": 1.2, "mint": 0.4}
HEART_GRAMS = {"grapefruit": 1.4, "ginger": 0.7}
BASE_GRAMS = {"cedarwood": 1.6, "sandalwood": 1.5, "incense": 0.7}
ALCOHOL_GRAMS = 42.5

# Self-check: the printed grams must always match the strength claim.
OIL_TOTAL = sum(TOP_GRAMS.values()) + sum(HEART_GRAMS.values())
OIL_TOTAL += sum(BASE_GRAMS.values())
assert round(OIL_TOTAL, 1) == 7.5, OIL_TOTAL
assert round(OIL_TOTAL + ALCOHOL_GRAMS, 1) == 50.0
assert round(OIL_TOTAL / 50.0 * 100) == 15

RECIPE_LINES = [
    "Blue Kitchen, inspired by Bleu de Chanel (50 g spray)",
    "Top: lemon 1.2 g, mint 0.4 g",
    "Heart: grapefruit 1.4 g, ginger 0.7 g",
    "Base: cedarwood 1.6 g, sandalwood 1.5 g, incense 0.7 g",
    "Perfumer's alcohol 42.5 g (oils total 7.5 g, so 15% strength)",
    "Small mint, ginger and incense doses season the citrus and woods;",
    "the woody base carries the drydown.",
    "",
    "Weigh on a 0.1 g scale into a dark-glass spray bottle: alcohol first,",
    "then base, heart and top oils. Cap, label with the date, shake",
    "30 seconds. Macerate 14 days in a cool, dark cupboard, shaking gently",
    "every 2 days; rest 2 more days, then test on paper. Store away from",
    "heat and sunlight.",
    "Patch test: dab a little inside one elbow, wait 24 hours, keep off",
    "eyes and broken skin, and do not use it if redness, itching or",
    "burning appears.",
]

RECIPE = "\n".join(RECIPE_LINES) + "\n"


def write_entry() -> str:
    """Write the recipe to entry.txt under MAKEFUN_OUTPUT_DIR."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE)
    os.chmod(target, 0o644)
    return target


if __name__ == "__main__":
    # Revision pass: formula and printed recipe unchanged; the entry
    # only writes its file, so it runs the same in any sandbox.
    write_entry()
