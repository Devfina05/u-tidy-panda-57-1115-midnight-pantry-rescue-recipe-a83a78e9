#!/usr/bin/env python3
"""Midnight Crispy Chickpea Aglio e Olio — a pantry rescue recipe card.

Writes one recipe card to /output/entry.txt (OUTPUT_PATH overrides the
destination for local testing only; the gate default is unchanged).
The card is validated before writing: length, structure and the exact
quantities a sleepy cook needs must all be present.
"""

import os
import sys
from pathlib import Path

CARD = """\
MIDNIGHT CRISPY CHICKPEA AGLIO E OLIO
Silky, spicy, crunchy · 1 cook · 12 min
Ratio 100g pasta:120g chickpeas:45ml oil:60ml pasta water

YOU NEED
100g spaghetti; 120g canned chickpeas, drained
3 tbsp olive oil (1+2); 3 sliced garlic cloves
1/2 tsp each chilli flakes, smoked paprika
1 tsp lemon/vinegar; salt; black pepper

METHOD
1. Pasta in 1L water + 10g salt, 1 min shy of packet (~8 min).
2. Meanwhile pat chickpeas dry. Medium-high skillet, 1 tbsp oil: one layer, untouched 3 min; toss, 2 min till crisp-edged. Paprika + pinch salt, last 30 sec. Plate.
3. Pan low: 2 tbsp oil, garlic, chilli, 60-90 sec to pale gold, never brown. Off heat.
4. Keep 120ml pasta water. Pasta into pan + 60ml water + lemon/vinegar; toss 30-45 sec on low till glossy, clinging. Splash more if dry.
5. Fold in chickpeas, 10 grinds pepper, taste salt. Eat from pan.

PRO TIP
Garlic browning fast? Splash 1 tbsp pasta water: halts cooking, starts emulsion.
"""

REQUIRED_MARKERS = (
    "YOU NEED",
    "METHOD",
    "PRO TIP",
    "Ratio 100g pasta:120g chickpeas",
    "100g spaghetti",
    "120g canned chickpeas",
    "3 tbsp olive oil",
    "60ml",
    "12 min",
)


def validate(card: str) -> None:
    """Fail loudly rather than hand the gate a card that cannot win."""
    if not 600 <= len(card) <= 950:
        raise ValueError(f"card is {len(card)} chars; target is 600-950")
    if len(card) > 1000:  # the gate's hard cap, checked separately
        raise ValueError("card exceeds the 1000-character gate cap")
    if not card.strip():
        raise ValueError("card is only whitespace")
    lines = [line for line in card.splitlines() if line.strip()]
    if len(lines) < 12:
        raise ValueError("card must be laid out across several lines")
    for marker in REQUIRED_MARKERS:
        if marker not in card:
            raise ValueError(f"card is missing required detail: {marker!r}")
    steps = [line for line in lines if line[:2] in {"1.", "2.", "3.", "4.", "5."}]
    if len(steps) != 5:
        raise ValueError(f"expected 5 numbered steps, found {len(steps)}")
    card.encode("utf-8")  # gate requires UTF-8 text


def main() -> int:
    validate(CARD)
    destination = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(CARD, encoding="utf-8")
    print(f"wrote {len(CARD)} chars to {destination}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
