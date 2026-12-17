"""The Perfect Iced Matcha Latte in Grams — make.fun entry.

Writes one short recipe (<=500 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt). Stdlib only.
"""
import os

ENTRY = (
    "Iced Matcha Latte (1 glass, ~350g): 4g ceremonial matcha, 60g water "
    "at 75C, 12g honey, 180g cold milk, 90g ice. Sift the matcha into a "
    "bowl, add the water, whisk in a fast W for 20 seconds until glossy "
    "foam forms with no clumps. Stir in the honey while warm. Fill a "
    "glass with ice, pour in the cold milk, then float the matcha over "
    "the back of a spoon for clean green layers. Tip: never use boiling "
    "water — 75C keeps it sweet, and 1g matcha to 45g milk stays green, "
    "not milky."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 500, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
