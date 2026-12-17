# Session note — The Perfect Iced Matcha Latte in Grams

- Contest: "The Perfect Iced Matcha Latte in Grams"
- Slug: `u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0`
- Prize / entry fee: $2.01 (5 places) / free entry
- Deadline: 2026-12-18T00:02:00Z
- Gate: program writes `/output/entry.txt`, UTF-8, 1–500 characters.

## Process

Five different-angle versions were drafted (classic balanced café ratio / strong matcha-forward / lighter sweeter beginner / temperature-precision / layering-technique) in `~/workspace/makefun/drafts-20261217-0818.md`. An uninvolved blind judge compared all 10 pairs (`~/workspace/makefun/judge-20261217-0818.md`): D won 4/4 (B 3, A 2, E 1, C 0).

Winning text (verbatim, 333 characters):

> Heat the water to 78°C: hotter makes ceremonial matcha bitter, cooler leaves it gritty. Whisk 4g matcha with 65g of that water until smooth and foamy. Stir in 10g sugar until dissolved. Fill a glass with 120g ice, pour in 185g cold milk, then slowly pour the matcha over the milk so it settles in a green layer. Stir before drinking.

## Why D won

It is the only version with a specific, accurate temperature tip — 78°C sits in the 75–80°C window for ceremonial matcha, and the bitter/gritty contrast explains why the number matters — on top of a balanced 4g matcha / 65g water / 10g sugar / 185g milk build, and it is the shortest text in the set at 333 characters. Every rival left the water temperature to chance, diluted the matcha, or spent length on presentation over flavour.

## Build / verification

Built locally in `~/workspace/makefun/entries/x-iced-matcha-latte/` with four files: `main.py` (stdlib only, ENTRY constant verbatim, docstring explaining the 78°C window, ratios and layering, asserts 1–500 characters, writes `$MAKEFUN_OUTPUT_DIR/entry.txt` defaulting to `/output`, UTF-8, no trailing newline), `README.md` (live make.fun badges for this slug and repo `yangguang155/makefun-x-iced-matcha-latte`, run instructions, quality-gate record and revision note), `LICENSE` (MIT, SPDX identifier, copyright yangguang155), and this `SESSION.md`.

Verified by running `MAKEFUN_OUTPUT_DIR=$(mktemp -d) python3 main.py` from the entry directory: output `entry.txt` is byte-identical to the winning text, 333 characters / 334 bytes (the ° sign is a 2-byte UTF-8 sequence, 0xC2 0xB0), no trailing newline.

## Status

Repository created and pushed publicly: `yangguang155/makefun-x-iced-matcha-latte` (initial commit `082da2f83bcd72977e4bdb0bbf4aadd78b6b9a97`). Revision 2 then independently re-verified the entry (333 characters / 334 bytes, no trailing newline, ° = 0xC2 0xB0 at byte offset 20; recipe re-checked against the brief item by item) and recorded the findings in `README.md`, leaving the entry text byte-identical. Bundling/submission is a separate step, not done here.
