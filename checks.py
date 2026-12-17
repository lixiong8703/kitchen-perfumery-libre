"""Self-checks: gate limits, gram arithmetic, and brief coverage.

Raises AssertionError on any failure so a bad entry is never written.
Character count includes the trailing newline (the strictest reading
of the 1-800 character gate). Printed totals are derived from the
recipe data, not hard-coded, so a formula change cannot leave stale
assertions behind.
"""

from recipe_data import (
    ALCOHOL_G,
    LAYERS,
    build_entry,
    lavender_splits_g,
    lavender_total_g,
    oils_total_g,
)

MAX_CHARS = 800
EXPECTED_LAYERS = {
    "Top": ["lavender", "mandarin", "blackcurrant", "petitgrain"],
    "Heart": ["lavender", "orange blossom", "jasmine"],
    "Base": ["musk", "vanilla", "cedar", "ambergris"],
}
STRONG_NOTES = {"blackcurrant", "petitgrain", "jasmine", "ambergris"}


def check_entry(text=None):
    if text is None:
        text = build_entry()

    # Gate: UTF-8 text, 1-800 characters, not only whitespace.
    assert text.strip(), "entry is only whitespace"
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars"
    text.encode("utf-8")
    assert text.isascii(), "entry must be plain ASCII English"

    # Grouping matches the brief exactly, lavender in top and heart.
    for name, layer in LAYERS:
        assert [note for note, _ in layer] == EXPECTED_LAYERS[name], name

    # Every amount is a 0.5 g step, smallest at least 0.5 g (weighed on
    # the 0.1 g scale the entry specifies); strong materials stay small.
    for _, layer in LAYERS:
        for note, grams in layer:
            assert grams >= 0.5, (note, grams)
            assert abs(grams * 2 - round(grams * 2)) < 1e-9, (note, grams)
            if note in STRONG_NOTES:
                assert grams <= 1.5, (note, grams)

    # Arithmetic printed in the entry, derived from the data: lavender
    # weighed once at its combined total, oils + alcohol = 100.0 g,
    # concentration inside 15-20%.
    oils = oils_total_g()
    total = oils + ALCOHOL_G
    assert abs(total - 100.0) < 1e-9, total
    assert 15.0 <= oils / total * 100 <= 20.0, oils
    assert abs(lavender_total_g() - 4.0) < 1e-9
    split = "+".join(f"{grams:.1f}" for grams in lavender_splits_g())
    printed = (
        f"Weigh lavender once: {lavender_total_g():.1f}g total ({split})",
        f"Oils {oils:.1f}g + undiluted perfumer's alcohol {ALCOHOL_G:.1f}g",
        f"= {total:.1f}g ({round(oils / total * 100)}%)",
    )
    for phrase in printed:
        assert phrase in text, phrase

    # Beginner follow-through: spray bottle, 0.1 g scale, dropper,
    # tare weighing, maceration, patch test last. No IFRA numbers, and
    # no "small bottle" claim fighting the 100 g batch.
    for phrase in ("Inspired-by", "not Libre's proprietary formula",
                   "fragrance oils, not essential oils", "spray bottle",
                   "0.1g scale", "dropper", "press tare",
                   "Macerate 14 days"):
        assert phrase in text, phrase
    assert "IFRA" not in text
    assert "small" not in text
    last_line = text.rstrip("\n").splitlines()[-1]
    assert last_line.startswith("Safety: patch-test inner wrist first"), last_line
    return text


if __name__ == "__main__":
    entry = check_entry()
    print(f"OK: {len(entry)} chars (incl. trailing newline), "
          f"oils {oils_total_g():.1f}g + alcohol {ALCOHOL_G:.1f}g = 100.0g")
