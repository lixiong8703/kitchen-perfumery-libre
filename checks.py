"""Self-checks: gate limits, gram arithmetic, and brief coverage.

Raises AssertionError on any failure so a bad entry is never written.
Character count includes the trailing newline (the strictest reading
of the 1-800 character gate).
"""

from recipe_data import ALCOHOL_G, LAYERS, build_entry, lavender_total_g, oils_total_g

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

    # Every amount is a weighable 0.5 g step, smallest at least 0.5 g;
    # strong materials stay small.
    for _, layer in LAYERS:
        for note, grams in layer:
            assert grams >= 0.5, (note, grams)
            assert abs(grams * 2 - round(grams * 2)) < 1e-9, (note, grams)
            if note in STRONG_NOTES:
                assert grams <= 1.5, (note, grams)

    # Arithmetic printed in the entry: oils + alcohol = 100.0 g,
    # concentration inside 15-20%, lavender combined total stated.
    oils = oils_total_g()
    total = oils + ALCOHOL_G
    assert abs(total - 100.0) < 1e-9, total
    assert 15.0 <= oils / total * 100 <= 20.0, oils
    assert abs(lavender_total_g() - 4.0) < 1e-9
    for printed in ("Lavender total 4.0g", "oils total 18.0g",
                    "perfumer's alcohol 82.0g", "100.0g total (18%)"):
        assert printed in text, printed

    # Brief wording: inspired-by, fragrance oils, tare, maceration,
    # and the patch-test note as the very last line. No IFRA numbers.
    for phrase in ("inspired-by", "not the proprietary Libre formula",
                   "fragrance oils, not essential oils", "press tare",
                   "Macerate 14 days"):
        assert phrase in text, phrase
    assert "IFRA" not in text
    last_line = text.rstrip("\n").splitlines()[-1]
    assert last_line.startswith("Safety: patch-test"), last_line
    return text


if __name__ == "__main__":
    entry = check_entry()
    print(f"OK: {len(entry)} chars (incl. trailing newline), "
          f"oils {oils_total_g():.1f}g + alcohol {ALCOHOL_G:.1f}g = 100.0g")
