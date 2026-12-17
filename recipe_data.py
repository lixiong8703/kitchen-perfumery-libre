"""Recipe data for the Libre-inspired kitchen perfume entry.

Amounts are grams for one 100.0 g spray bottle. Lavender appears in
both the top and the heart (as in the brief) but is weighed once only:
the entry states its combined 4.0 g total with the 1.5 + 2.5 split, so
a beginner never adds it twice. The smallest amount is 0.5 g, so the
entry specifies a 0.1 g scale rather than a 1 g kitchen scale.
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

ALCOHOL_G = 82.0  # undiluted perfumer's alcohol


def oils_total_g():
    return sum(grams for _, layer in LAYERS for _, grams in layer)


def lavender_splits_g():
    return [grams for _, layer in LAYERS for note, grams in layer
            if note == "lavender"]


def lavender_total_g():
    return sum(lavender_splits_g())


def _layer_line(name, layer):
    parts = ", ".join(f"{note} {grams:.1f}g" for note, grams in layer)
    return f"{name}: {parts}."


def build_entry():
    oils = oils_total_g()
    total = oils + ALCOHOL_G
    concentration = round(oils / total * 100)
    split = "+".join(f"{grams:.1f}" for grams in lavender_splits_g())
    lines = [
        "Libre-Inspired Kitchen Perfume: one 100g spray bottle",
        "Inspired-by original, not Libre's proprietary formula; "
        "fragrance oils, not essential oils.",
    ]
    lines += [_layer_line(name, layer) for name, layer in LAYERS]
    lines += [
        f"Weigh lavender once: {lavender_total_g():.1f}g total "
        f"({split}). Oils {oils:.1f}g + undiluted perfumer's alcohol "
        f"{ALCOHOL_G:.1f}g = {total:.1f}g ({concentration}%).",
        "100g keeps 0.5g weighable; lavender-orange blossom, vanilla-musk.",
        "1) Clean dry spray bottle on 0.1g scale, press tare; dropper in "
        "each oil, taring between each.",
        "2) Add alcohol, cap, shake 30 seconds until clear.",
        "3) Macerate 14 days, dark cupboard; shake daily, then spray.",
        "Safety: patch-test inner wrist first; wait 24 hours, skip if "
        "itchy or red.",
    ]
    return "\n".join(lines) + "\n"
