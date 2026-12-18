#!/usr/bin/env python3
"""Write the midnight pantry rescue recipe card to /output/entry.txt.

The card is a one-pot savoury oat congee: rolled oats simmered at a
1:8 ratio to water turn silky like rice congee, so a tired cook with
no cooked rice and no fresh shopping can still eat something hot,
savoury and filling from cupboard staples alone.
"""

import os

CARD = """2 A.M. SAVOURY OAT CONGEE WITH TUNA (1 bowl, 8 min, one pot)
No cooked rice? Loose-simmered oats turn silky like congee.

INGREDIENTS (oats:water = 1:8 by weight)
50 g rolled oats (1/2 cup) - 400 ml water - 1/2 tsp salt
80 g canned tuna, drained (half a 160 g tin)
1 tsp each soy sauce, sesame oil, rice/black vinegar
1/2 tsp sugar - 1-2 tsp chilli crisp - black pepper
Optional: 50 g frozen peas or 1 egg

METHOD
1. Oats, water, salt into a small pot cold; boil on medium-high, stirring
   twice.
2. Simmer 4 min, stirring each minute (peas in at minute 3): loose
   porridge, not paste.
3. Off heat, stir in tuna, soy, vinegar, sugar. Egg? Beat in, cover 1 min;
   residual heat sets soft ribbons.
4. Rest 2 min; it thickens standing. Top with sesame oil, chilli crisp,
   pepper.

PRO TIP
Never boil the tuna: off-heat it stays tender, not dry and fishy. Too thick?
Hot water 1 tbsp at a time, stopping one splash early - oats keep drinking.
"""


def validate(card: str) -> None:
    """The competition gate: 600-950 characters, several lines, cap 1000."""
    count = len(card)
    if not 600 <= count <= 950:
        raise ValueError(f"card is {count} characters, outside 600-950")
    if card.count("\n") < 8:
        raise ValueError("card must be laid out across several lines")
    for section in ("INGREDIENTS", "METHOD", "PRO TIP"):
        if section not in card:
            raise ValueError(f"card is missing its {section} section")


def main() -> None:
    validate(CARD)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(CARD)
    print(f"wrote {path}: {len(CARD)} characters")


if __name__ == "__main__":
    main()
