# Kitchen Perfumery: The Inspired-by Santal 33 Formula

![make.fun entry](https://img.shields.io/badge/make.fun-entry-blue)
![gate](https://img.shields.io/badge/entry.txt-%E2%89%A41000%20chars-green)
![license](https://img.shields.io/badge/license-MIT-lightgrey)

A concise DIY fragrance formula inspired by Santal 33 — not the original
formula — written the way a working home perfumer would write it: top,
heart and base materials in grams (subtotals summing to exactly 10.00 g of
concentrate), a 20% w/w dilution in perfumer's alcohol, mixing and
maceration steps, and a specific patch-test safety note.

The sandalwood lead is a layered accord (Polysantol, Australian sandalwood
EO, Ebanol, Javanol) rather than one swamping material; cedarwood and
cypriol give the dry papyrus-wood facet, isomethyl ionone and pre-diluted
violet leaf the violet-iris powder, and pre-diluted isobutyl quinoline and
rectified birch tar a faint smoky leather. See `STUDY.md` for the six
approaches considered and why this one was chosen.

## Run

```sh
python3 main.py   # writes /output/entry.txt (falls back to ./output/)
```

`main.py` holds the formula as data, asserts the gram weights sum to
10.00 g and the dilution is exactly 20%, renders the recipe card, and
asserts it fits the 1–1000 character gate before writing.

## Safety

This is a home-perfumery recipe, not a cosmetic product. Check each
supplier's SDS and current IFRA limits before skin use, patch-test the
finished spray, and keep the flammable alcohol away from flame.
