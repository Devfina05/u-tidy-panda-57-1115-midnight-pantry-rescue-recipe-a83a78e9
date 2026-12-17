"""Midnight Miso-Corn Butter Rice — a pantry rescue recipe card.

Writes the card to entry.txt in the output directory the harness
provides (MAKEFUN_OUTPUT_DIR, falling back to /output).
"""

import os

CARD_LINES = [
    "Midnight Miso-Corn Butter Rice (serves 1, 12 minutes)",
    "You need: 180g cooked rice (1 packed cup), 120g drained canned",
    "sweetcorn, 1 egg, 15g butter, 1 tbsp miso, 2 tsp soy sauce,",
    "1 tsp sugar, 1/2 tsp chilli flakes, 1 tbsp water, black pepper.",
    "Sauce ratio: 3:2:1 miso : soy : sugar, loosened with the water",
    "so it coats instead of clumping.",
    "1. Whisk miso, soy, sugar and water into a pourable sauce.",
    "2. Melt butter on medium-high; fry corn 2 minutes until a few",
    "kernels catch golden, toasty edges.",
    "3. Add rice, break up clumps, leave untouched 90 seconds so the",
    "bottom crisps. Toss once, repeat 60 seconds.",
    "4. Push rice aside, crack in the egg, scramble 30 seconds, fold",
    "the soft ribbons through with the chilli.",
    "5. Off the heat, add sauce and toss 20 seconds; residual warmth",
    "glazes every grain without splitting the butter.",
    "Pro tip: cold leftover rice crisps best; fresh rice should sit",
    "spread on a plate 5 minutes first. Finish with lots of pepper.",
]


def main() -> None:
    card = "\n".join(CARD_LINES)
    # The brief asks for 600-950 characters with a hard cap of 1000.
    assert 600 <= len(card) <= 950, len(card)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(card)


if __name__ == "__main__":
    main()
