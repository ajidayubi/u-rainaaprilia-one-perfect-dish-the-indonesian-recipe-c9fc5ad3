#!/usr/bin/env python3
"""One Perfect Dish: The Indonesian Recipe Bounty — entry program.

Writes one concrete Indonesian recipe to /output/entry.txt: Rawon
Surabaya, East Java's black beef soup — the dish, its ingredients with
amounts, and clear steps a home cook can follow. No network, no
dependencies, deterministic.
"""

import os
import sys

TEXT = (
    "Rawon Surabaya \u2014 East Java's black beef soup, black from keluak "
    "nuts, fragrant with lemongrass and galangal, the beef falling "
    "apart on the spoon.\n"
    "\n"
    "For 4: 500 g beef shin in 4 cm cubes; 4 keluak nuts, flesh scooped "
    "and mashed; 6 shallots, 4 garlic cloves, 3 candlenuts, 1 tsp "
    "coriander, 1/2 tsp turmeric; 2 lemongrass stalks, 3 cm galangal, "
    "2 bay leaves, 2 kaffir lime leaves; 1.5 L water; salt and palm sugar.\n"
    "\n"
    "Simmer the beef 45 minutes, until a fork slides in easily; skim "
    "the foam. Grind the "
    "shallots, garlic, candlenuts, coriander, turmeric and keluak to a "
    "smooth paste; fry in 2 tbsp oil over medium heat for 5 minutes, "
    "until dark and fragrant. Stir the paste into the pot with the "
    "lemongrass, galangal and leaves; simmer 20 minutes more, until the "
    "broth turns deep black and glossy. Season with salt and a pinch of "
    "palm sugar.\n"
    "\n"
    "Serve steaming over rice with bean sprouts, salted egg and sambal. "
    "The first spoonful is earthy, nutty, faintly smoky \u2014 a bowl that "
    "warms you from the inside out."
)


def main() -> int:
    # The gate rejects anything outside 1-1000 code points or blank-only,
    # so refuse to write an invalid entry instead of shipping one.
    if not (1 <= len(TEXT) <= 1000) or not TEXT.strip():
        print("error: entry text must be 1-1000 non-blank characters", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")
    # Read it back and refuse a corrupt write instead of shipping one:
    # the file on disk must be exactly the text we meant to enter.
    with open(path, "r", encoding="utf-8", newline="\n") as f:
        written = f.read()
    if written != TEXT + "\n":
        print("error: entry.txt on disk does not match the entry text", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
