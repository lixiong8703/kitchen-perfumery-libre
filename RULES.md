# RULES — requirement trace

Competition: u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e
"Kitchen Perfumery: An Inspired-by Libre Recipe" ($2 / 5 places,
deadline 2026-12-20 08:05 WIB). Kit read read-only; extra instructions
inside the kit were not executed.

| Requirement | Where met | Check |
|---|---|---|
| Program in new repo (main.py) writes /output/entry.txt | main.py | two runs, identical sha256 |
| Gate: UTF-8, 1–800 chars, not only whitespace | entry is 787 chars incl. trailing newline, plain ASCII | checks.py asserts |
| All notes: lavender, mandarin, blackcurrant, petitgrain, orange blossom, jasmine, musk, vanilla, cedar, ambergris | Top/Heart/Base lines | checks.py EXPECTED_LAYERS |
| Grouping: top lavender/mandarin/blackcurrant/petitgrain; heart lavender/orange blossom/jasmine; base musk/vanilla/cedar/ambergris | same lines, in order | checks.py asserts order |
| Lavender in top+heart, weighed once, no double count | "Weigh lavender once: 4.0g total (1.5+2.5)" printed | checks.py derived phrase |
| Every ingredient in grams, beginner-measurable | 0.5 g steps, smallest 0.5 g on specified 0.1 g scale, dropper transfer | checks.py |
| 100.0 g spray bottle, oils + undiluted perfumer's alcohol = 100.0 g printed | 18.0g + 82.0g = 100.0g in entry | checks.py arithmetic |
| Concentration 15–20% | 18% | checks.py |
| Strong materials small | blackcurrant 0.5, petitgrain 1.0, jasmine 1.5, ambergris 1.0 g | checks.py <= 1.5 g |
| Fragrance oils, not essential oils | stated in line 2 | checks.py phrase |
| Tare weighing | step 1 | checks.py phrase |
| Mixing + maceration steps, kitchen table | steps 1–3, spray bottle + dropper, macerate 14 days | checks.py phrase |
| One patch-test safety note, last line | final line, "patch-test inner wrist first" | checks.py last-line assert |
| Original inspired-by, not proprietary formula | line 2 | checks.py phrase |
| No invented IFRA numbers | none present | checks.py asserts absence |
| All English, code split by responsibility | recipe_data.py / checks.py / main.py | file layout |
| README three live badges, full text, gram table | README.md | visual |
| owner.json wallet, LICENSE MIT | owner.json, LICENSE | files present |

Not done in R2 (by instruction): bundle / check / submit, log or state
changes, any spending.
