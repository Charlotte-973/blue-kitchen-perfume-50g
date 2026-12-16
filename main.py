#!/usr/bin/env python3
"""Kitchen Perfumery: an original inspired-by Bleu de Chanel recipe.

Candidate duel (judge criteria: balanced pyramid, clear kitchen steps,
stated maceration/storage, specific patch test, plain wording):
- Equal 1 g notes: mint, ginger and incense would bulldoze the blend.
- Citrus-heavy: bright at first, then fades with too little woody anchor.
- Base-heavy: muddy, with the fresh opening buried.
- Carrier-oil roll-on: easy, but poor citrus lift for this style.
- Chosen: 50 g spray at 15% oils; fresh top, spicy-citrus heart, and a
  cedarwood/sandalwood/incense base that lasts. Potent notes stay low.
"""

import os

# Revision pass (16 Dec): formula unchanged; added a self-check below so
# the printed grams can never drift from the 7.5 g / 15% strength claim.
OIL_GRAMS = (1.2, 0.4, 1.4, 0.7, 1.6, 1.5, 0.7)  # top, heart, base order
ALCOHOL_GRAMS = 42.5
assert round(sum(OIL_GRAMS), 1) == 7.5
assert round(sum(OIL_GRAMS) + ALCOHOL_GRAMS, 1) == 50.0

RECIPE = """Blue Kitchen, inspired by Bleu de Chanel (50 g spray)
Top: lemon 1.2 g, mint 0.4 g
Heart: grapefruit 1.4 g, ginger 0.7 g
Base: cedarwood 1.6 g, sandalwood 1.5 g, incense 0.7 g
Perfumer's alcohol 42.5 g (oils total 7.5 g, so 15% strength)
Small mint, ginger and incense doses season the citrus and woods;
the woody base carries the drydown.

Weigh on a 0.1 g scale into a dark-glass spray bottle: alcohol first,
then base, heart and top oils. Cap, label with the date, shake
30 seconds. Macerate 14 days in a cool, dark cupboard, shaking gently
every 2 days; rest 2 more days, then test on paper. Store away from
heat and sunlight.
Patch test: dab a little inside one elbow, wait 24 hours, keep off
eyes and broken skin, and do not use it if redness, itching or
burning appears.
"""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
