"""Baccarat Rouge 540: Write the Home Recipe - make.fun entry.

Writes the DIY inspired-by recipe to entry.txt in MAKEFUN_OUTPUT_DIR
(fallback /output). Deterministic, stdlib only, no network, no clock.
"""

# Determinism guarantee: no network, no clock, no randomness, no env
# input beyond the output directory. The same ENTRY string is written
# every run, so entry.txt is byte-identical across runs and machines.

import os

ENTRY = (
    "Baccarat Rouge 540, at home \u2014 an inspired-by eau de parfum "
    "(5 ml, 20%).\n"
    "\n"
    "YOU NEED (perfumery suppliers online \u2014 Perfumer's Apprentice, "
    "Creating Perfumes, Etsy): saffron CO2, jasmine absolute, ambroxan, "
    "amberwood accord, ambergris accord (vegan, ambrette-based), "
    "cedarwood oil, fir balsam, oakmoss absolute at 10% dilution, "
    "perfumer's alcohol. 1 drop = 0.05 ml.\n"
    "\n"
    "BLEND, base first, in a 10 ml dark-glass bottle: ambroxan 4, "
    "cedarwood 3, fir balsam 2, oakmoss 1. Heart: amberwood 4, ambergris 2. "
    "Top last: jasmine 2, saffron 2 \u2014 a little goes far; it stains "
    "and dominates.\n"
    "\n"
    "DILUTE: add 4 ml perfumer's alcohol (20% concentrate, wearable "
    "strength). Shake hard 30 seconds.\n"
    "\n"
    "MACERATE: cap, keep cool and dark 4 weeks, shaking weekly. The "
    "saffron softens, the amberwood rounds out, the sugar-sweet amber "
    "drydown appears.\n"
    "\n"
    "WEAR + STORE: 1\u20132 sprays on warm skin (wrists, neck) \u2014 "
    "lasts 8\u201312 hours. Patch-test first; oakmoss only ever diluted. "
    "Store dark and cool; keeps 12 months."
)

# Name of the output file written by main().
ENTRY_FILENAME = "entry.txt"


def main():
    text = ENTRY
    if not text or text != text.strip():
        raise SystemExit("entry must be non-blank with no leading/trailing whitespace")
    if not 1 <= len(text) <= 1000:
        raise SystemExit("entry must be 1-1000 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        raise SystemExit("written entry.txt does not match the gated text")


if __name__ == "__main__":
    main()
