"""Kitchen Perfumery: an inspired-by Santal 33 formula (not the original).

Writes the entry text to /output/entry.txt. The formula is data first:
every material and its gram weight is listed below, the weights are
checked to sum to exactly 10.00 g of concentrate, and the rendered
recipe card is checked against the 1-1000 character gate before writing.
"""

import os

# (section, material, grams) -- all weights are multiples of 0.05 g so a
# home perfumer can weigh them on an ordinary 0.01 g scale. Potent
# materials are specified pre-diluted 10% in DPG, as they are sold and
# as they can actually be weighed.
FORMULA = [
    ("TOP", "cardamom EO", 0.35),
    ("TOP", "violet leaf absolute 10% in DPG", 0.25),
    ("TOP", "Hedione", 0.70),
    ("HEART", "isomethyl ionone", 0.90),
    ("HEART", "cypriol EO", 0.35),
    ("BASE", "Polysantol", 2.00),
    ("BASE", "Australian sandalwood EO", 1.40),
    ("BASE", "Ebanol", 0.70),
    ("BASE", "Javanol", 0.20),
    ("BASE", "Virginia cedarwood EO", 1.00),
    ("BASE", "Iso E Super", 1.45),
    ("BASE", "ambroxan", 0.35),
    ("BASE", "isobutyl quinoline 10% in DPG", 0.25),
    ("BASE", "rectified birch tar 10% in DPG", 0.10),
]

CONCENTRATE_G = 10.00
ALCOHOL_G = 40.00  # 10 g in 50 g total = 20% w/w


def section_total(section):
    return round(sum(g for s, _, g in FORMULA if s == section), 2)


def render():
    lines = [
        "Inspired-by Santal 33 (not original): 10.00g concentrate, "
        "0.01g scale, amber glass."
    ]
    for section in ("TOP", "HEART", "BASE"):
        items = ", ".join(
            f"{name} {grams:.2f}g" for s, name, grams in FORMULA if s == section
        )
        lines.append(f"{section} ({section_total(section):.2f}g): {items}.")
    lines.append(
        "Sandalwood-led, creamy; dry cedar/papyrus, violet-iris powder, "
        "faint smoky leather."
    )
    lines.append(
        "Mix base, heart, top; rest sealed/dark 48h. Dilute 20% w/w: "
        "10.00g concentrate + 40.00g perfumer's alcohol. Lukewarm water "
        "bath (no flame), shake till ambroxan dissolves. Macerate 3-4 "
        "weeks cool/dark, shake often; filter if hazy, rest 1 week."
    )
    lines.append(
        "Safety: pre-dilutions as shown; check SDS/IFRA limits. Patch-test "
        "finished spray on inner forearm 24-48h; wash off/stop if red, "
        "itchy or burning. Avoid eyes/broken skin; flammable, keep from "
        "flame/children."
    )
    return "\n".join(lines)


def main():
    total = round(sum(g for _, _, g in FORMULA), 2)
    assert total == CONCENTRATE_G, f"formula sums to {total}g, not 10.00g"
    assert CONCENTRATE_G / (CONCENTRATE_G + ALCOHOL_G) == 0.20
    text = render()
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} characters"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    print(f"wrote {path}: {len(text)} characters, formula total {total:.2f}g")


if __name__ == "__main__":
    main()
