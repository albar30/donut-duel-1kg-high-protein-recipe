"""Donut Duel: The 1 kg High-Protein Recipe.

Entry program for the make.fun bounty
"Donut Duel: The 1 kg High-Protein Recipe".

Writes one complete donut recipe for 1 kg of high-protein flour
to /output/entry.txt. The recipe is a single fixed text: exact
amounts for flour, yeast, sugar, eggs, milk, butter and salt,
kneading, proofing and frying steps with times and temperatures,
two topping variations, and three fail-proof tips.

Numbers (baker's percentages of the 1000 g flour):
  yeast 12 g = 1.2%, salt 15 g = 1.5%, sugar 120 g = 12%,
  eggs 110 g = 11%, milk 480 g = 48%, butter 100 g = 10%.
  Total dough = 1837 g, about 28 donuts of 65 g each.
  Hydration about 58% (milk + egg water + butter water).
  Fry at 170-175 C, 90 seconds per side.
"""

import os

RECIPE = """1 KG HIGH-PROTEIN DONUTS - golden and fluffy

DOUGH (1837 g):
1000 g high-protein flour; 12 g instant yeast (1.2%); 120 g sugar; 110 g eggs; 480 g cold milk; 100 g soft butter; 15 g salt (1.5%).

METHOD:
1. Mix flour, yeast, sugar, salt. Add eggs, milk; knead 8 min.
2. Add butter in 3 parts; knead 7 min until windowpane-smooth.
3. First proof: cover, 60-75 min at 26-28 C, until doubled.
4. Shape 65 g rings, rest 15 min. Second proof 45-55 min at 28-30 C until puffy.
5. Fry at 170-175 C, 90 sec per side, golden. Drain on a wire rack 2 min.

TOPPINGS:
A. Vanilla glaze: 200 g icing sugar + 30 g milk + 1/2 tsp vanilla; dip warm donuts, set 10 min.
B. Choc-espresso dip: 150 g dark chocolate + 30 g butter + 15 g espresso; dip tops, flaky salt.

FAIL-PROOF TIPS:
1. Not greasy: keep oil at 170-175 C; drain on a rack, never paper.
2. Full rise: add butter only after gluten forms; proof until a poke springs back slowly.
3. Stay soft: fry to 95-98 C inside; eat within 6 hours or store airtight."""


def main() -> None:
    text = RECIPE.strip() + "\n"
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"entry must be 1-1000 chars, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
