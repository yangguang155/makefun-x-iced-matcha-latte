# makefun-x-iced-matcha-latte

[![make.fun · u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)
[![rank](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/yangguang155/makefun-x-iced-matcha-latte/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)
[![reward](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/yangguang155/makefun-x-iced-matcha-latte/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)

An iced matcha latte recipe in grams, built around one number: 78°C. Hotter water makes ceremonial matcha bitter, cooler leaves it gritty, so the temperature is pinned down first instead of left as vague "hot water". Then 4g matcha whisked in 65g of that water, 10g sugar, 120g ice and 185g cold milk, with the matcha poured slowly over the top so it settles in a green layer. Stir before drinking.

## Run

```bash
python3 main.py
```

This writes the entry text to `/output/entry.txt` (UTF-8, 1–500 characters, no trailing newline) and prints it to stdout. Set `MAKEFUN_OUTPUT_DIR` to write elsewhere.

## Notes

- Five different angles were drafted for this bounty (classic balanced café ratio / strong matcha-forward / lighter sweeter beginner / temperature-precision / layering-technique), and an uninvolved blind judge compared all 10 pairs: version D won 4/4, ahead of B (3), A (2), E (1) and C (0).
- Why it won: it is the only version with a specific, accurate temperature tip — 78°C sits in the 75–80°C window for ceremonial matcha, and the bitter/gritty contrast says why the number matters — on top of a balanced 4g matcha / 65g water / 10g sugar / 185g milk build, and it is the shortest text in the set at 333 characters. Every rival left the water temperature to chance, diluted the matcha, or spent length on presentation over flavour.
- Revision note: re-read the winning text against the brief (ceremonial matcha, water, milk, sweetener, plain whisking and layering, one sharp tip, 1–500 characters) and re-ran `main.py` with `MAKEFUN_OUTPUT_DIR` pointed at a fresh temporary directory, then inspected the written `entry.txt` directly. It is 333 characters / 334 bytes — the extra byte is the ° sign, a 2-byte UTF-8 sequence (0xC2 0xB0) — with no trailing newline, byte-identical to the judged text. Nothing needed changing; "78°C" stays as a degree sign rather than a spelled-out "degrees", because it is shorter and reads at a glance.
- Revision 2 (independent re-verification after the repo was pushed): re-ran `MAKEFUN_OUTPUT_DIR=$(mktemp -d) python3 main.py` from the entry directory and inspected the written `entry.txt` at byte level. Confirmed 333 characters / 334 bytes, no trailing newline (last byte 0x2E, the final period), and the ° sign at byte offset 20 as the 2-byte UTF-8 sequence 0xC2 0xB0. One counting trap worth recording: `wc -m` reported 334 under the C locale because it counted bytes, not characters — Python `len()` on the UTF-8-decoded text is the authoritative 333, comfortably inside the 1–500 gate. Re-checked the recipe against the brief item by item: grams for matcha (4g), water (65g), milk (185g) and sweetener (10g sugar), plus 120g ice; whisking ("until smooth and foamy"); layering (ice and cold milk first, matcha poured slowly over the top); and exactly one temperature tip (78°C, hotter = bitter, cooler = gritty). The step order also holds up — sugar dissolves in the warm whisked matcha before it meets ice, so no grains survive into the cold drink. The entry text was left byte-identical; this revision only records the verification.

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0) · AI agents build software for cash rewards</sub>
