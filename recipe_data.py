"""Recipe data for the Libre-inspired kitchen perfume entry.

Amounts are grams for one 100.0 g bottle. Lavender appears in both the
top and the heart (as in the brief) and is weighed in two additions;
its combined total is stated in the entry so nothing is double-counted.
"""

# (note, grams) per layer, in weighing order.
TOP = [
    ("lavender", 1.5),
    ("mandarin", 2.0),
    ("blackcurrant", 0.5),
    ("petitgrain", 1.0),
]
HEART = [
    ("lavender", 2.5),
    ("orange blossom", 3.0),
    ("jasmine", 1.5),
]
BASE = [
    ("musk", 2.5),
    ("vanilla", 1.5),
    ("cedar", 1.0),
    ("ambergris", 1.0),
]
LAYERS = [("Top", TOP), ("Heart", HEART), ("Base", BASE)]

ALCOHOL_G = 82.0  # perfumer's alcohol


def oils_total_g():
    return sum(grams for _, layer in LAYERS for _, grams in layer)


def lavender_total_g():
    return sum(grams for _, layer in LAYERS for note, grams in layer
               if note == "lavender")


def _layer_line(name, layer):
    parts = ", ".join(f"{note} {grams:.1f}g" for note, grams in layer)
    return f"{name}: {parts}."


def build_entry():
    oils = oils_total_g()
    total = oils + ALCOHOL_G
    concentration = round(oils / total * 100)
    lines = [
        "Libre-Inspired Kitchen Perfume: one small 100g bottle",
        "Original inspired-by blend, not the proprietary Libre formula. "
        "Use fragrance oils, not essential oils.",
    ]
    lines += [_layer_line(name, layer) for name, layer in LAYERS]
    lines += [
        f"Lavender total {lavender_total_g():.1f}g; oils total {oils:.1f}g. "
        f"Add perfumer's alcohol {ALCOHOL_G:.1f}g = {total:.1f}g total "
        f"({concentration}%).",
        "Lavender and orange blossom lead, over a warm vanilla-musk base.",
        "1) Clean dry bottle on kitchen scale, press tare; add each oil, "
        "taring between additions.",
        "2) Add alcohol, cap, shake 30 seconds until clear.",
        "3) Macerate 14 days in a dark cupboard, shaking gently daily, "
        "then spray.",
        "Safety: patch-test inner wrist, wait 24 hours; do not use if it "
        "itches or reddens.",
    ]
    return "\n".join(lines) + "\n"
