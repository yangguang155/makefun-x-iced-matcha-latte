"""make.fun entry: "The Perfect Iced Matcha Latte in Grams".

The recipe is built around one number: 78°C. Ceremonial matcha has a
narrow water-temperature window — hotter water scorches it bitter,
cooler water under-extracts and leaves it gritty — so the entry pins
that down first, with the reason attached, instead of leaving "hot
water" to guessing. The ratios keep the matcha in charge: 4g whisked
in just 65g of water makes a concentrated, foamy shot, 10g sugar
sweetens without masking it, and 185g cold milk (about 46 parts milk
to 1 part matcha) lands as a balanced café latte rather than a milky
one. The layering is plain physics, no spoon tricks: 120g ice and
cold milk go in first, then the matcha is poured slowly over the top
so it settles as a green layer instead of plunging through. Stir
before drinking, so the layer is presentation and the first sip is
still the whole drink.
"""

import os

ENTRY = (
    "Heat the water to 78°C: hotter makes ceremonial matcha bitter, "
    "cooler leaves it gritty. Whisk 4g matcha with 65g of that water "
    "until smooth and foamy. Stir in 10g sugar until dissolved. Fill "
    "a glass with 120g ice, pour in 185g cold milk, then slowly pour "
    "the matcha over the milk so it settles in a green layer. Stir "
    "before drinking."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 500, f"entry must be 1-500 characters, got {len(ENTRY)}"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    print(ENTRY)


if __name__ == "__main__":
    main()
