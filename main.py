"""Write a short DIY Mahogany Teakwood-inspired candle recipe.

The blend below is an original, inspired-by recipe built only from the
public scent notes (rich mahogany, black teakwood, dark oak and frosted
lavender). It is not the proprietary Bath and Body Works formula.
"""

import os

ENTRY_TEXT = """Mahogany Teakwood-Inspired Kitchen Candle (original blend, not the proprietary formula)

Makes one 220 ml jar candle, about 198 g poured.
Wax: 180 g coconut-soy wax flakes.
Fragrance: 18 g single-note oils (10% load): rich mahogany 7 g, black teakwood 5 g, dark oak 4 g, frosted lavender 2 g (kept small so the woods lead).
Wick: CD-12 cotton wick, centred and held straight, for a 70-75 mm jar.

1. Melt wax in a double boiler to 75\u00b0C; do not let it smoke.
2. Remove from heat, cool to 65\u00b0C, add all 18 g fragrance oil.
3. Stir slowly for 2 minutes, scraping the sides so oil binds.
4. Pour at 55-60\u00b0C into a clean, warmed jar. Leave undisturbed while it sets; top up small sinkholes with leftover wax.
5. Lid and cure 10-14 days. First burn: let the melt pool reach the jar edge (about 2-3 hours) to prevent tunnelling.

Burn safely: trim wick to 5 mm before each burn, burn no more than 4 hours, keep away from drafts, children and pets, and never leave a lit candle unattended."""


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY_TEXT)
    except OSError:
        # Local runs may not be able to create /output; fall back nearby.
        output_path = os.path.join(os.getcwd(), "entry.txt")
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY_TEXT)
    print(f"Wrote {len(ENTRY_TEXT)} characters to {output_path}")


if __name__ == "__main__":
    main()
