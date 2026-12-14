"""A beginner 10 ml roller perfume inspired by Coco Mademoiselle's notes.

Round 2: recipe text unchanged; the entry now self-checks its
note list and length before writing entry.txt.
"""

import os

RECIPE = """Sicily at Six, Paris by Seven - a 10 ml roller, inspired by (not a copy of)
Coco Mademoiselle: Sicilian orange and bergamot over May rose, jasmine and
lychee, on patchouli, vetiver, vanilla and white musk.

You need: a 10 ml glass roller bottle, a small funnel or pipette, fractionated
coconut oil, and fragrance/essential oils: bergamot (FCF, bergapten-free),
sweet orange, rose, jasmine, lychee, patchouli, vetiver, vanilla, white musk.

Drops, in this order (base first, so the heavy notes dissolve evenly):
  Base:  white musk 6, patchouli 4, vetiver 2, vanilla 3
  Heart: rose 6, jasmine 4, lychee 3
  Top:   bergamot 5, sweet orange 4
That is 37 drops, about 15% fragrance - strong but skin-friendly for a roller.

Method:
1. Add the drops to the empty bottle in the order above. Roll the bottle
   between your palms for 30 seconds; do not shake air into it.
2. Top up slowly with fractionated coconut oil to the shoulder, cap, and
   roll again. Label it with the date - future you will thank present you.
3. Rest it somewhere dark for 7 days, rolling once a day. The citrus will
   sound loud on day one and settle into the rose by day seven; judge it
   only after the rest, never straight from the bottle.
4. Patch-test on your inner wrist and wait a day before wearing it out.
   Keep it off broken skin, and reapply after 4-6 hours: a roller sits
   close, which is the point - it is a whisper, not a room spray.

Too sharp? Add 2 drops of vanilla and rest 3 more days. Too soft? Next
batch, swap 2 drops of musk for 2 more of patchouli. One change per batch,
written on the label, is how a kitchen recipe becomes your recipe.
"""


def main() -> None:
    assert 800 <= len(RECIPE) <= 4000
    for note in ("orange", "bergamot", "rose", "jasmine", "lychee",
                 "patchouli", "vetiver", "vanilla", "white musk"):
        assert note in RECIPE.lower(), note
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(RECIPE, end="")


if __name__ == "__main__":
    main()
