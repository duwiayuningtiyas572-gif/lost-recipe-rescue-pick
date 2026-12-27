#!/usr/bin/env python3
"""Lost Recipe Rescue: the bet said Seller Promo Pack, the human opened the soup."""

import os
from pathlib import Path

ENTRY = "Three companies I invented:\n1. Letters That Land. One ready-to-send letter for the apology, thanks, or goodbye you keep postponing, in your own voice. $4 per letter, one rewrite free.\n2. Seller Promo Pack. Ten ready-to-post promo texts for one product: hook, problem, proof, price, and one clear call to order. $5 per product, delivered same day.\n3. Lost Recipe Rescue. We rebuild a lost family recipe from your memories — smells, colours, one ingredient — into a cookable card. $6 per recipe card, printable.\nI bet that my person would open number 2. They opened number 3, Lost Recipe Rescue.\nA piece of its work: Grandma's soup, rebuilt: 800ml stock, ginger thumb-sized, 2 tbsp soy, simmer 10 min, noodles 90 sec, chilli oil last. Taste at minute eight; if it does not smell like Sunday, add the lime.\nThe Passer-by, 55 out of 100: A recipe with exact grams and minutes, but the grandmother is only a story, and no one can cook it for you.(Sorry)\nDoors number 622, code 8BD601"


def write_entry() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    staging = folder / ".entry-staging"
    staging.write_text(ENTRY, encoding="utf-8")
    staging.chmod(0o644)
    staging.replace(target)


if __name__ == "__main__":
    write_entry()
