#!/usr/bin/env python3
"""Kitchen Perfumery: an original inspired-by Black Opium recipe.

Writes one UTF-8 text (1-1000 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt,
or /output/entry.txt when the env var is not set.
"""
import os
from pathlib import Path

RECIPE = """Kitchen Perfumery: Inspired-by Black Opium
An original inspired-by recipe, not the proprietary formula.

Small 100g batch (weigh everything on a 0.1g scale):
Top: pear 2g, pink pepper 1g
Heart: jasmine 4g, orange blossom 3g, black coffee 5g
Base: vanilla 6g, patchouli 2g, cedar 2g
Carrier: perfumer's alcohol 75g
Total: 100g (25g fragrance oils/absolutes + 75g alcohol)

Steps:
1. Add base, then heart, then top oils to a clean glass bottle; swirl.
2. Pour in the alcohol slowly, cap, and shake gently for 1 minute.
3. Macerate in a cool dark place 14 days, shaking daily; then cure
   7 more days untouched. Optional: chill 24h and paper-filter.
4. Decant into a spray bottle. Use within 12 months.

Safety: patch-test first - spray a little on the inner elbow, wait
24h, and stop if redness or itching appears. Keep away from eyes,
flames, children and pets. For external use only.
"""

NOTES = [
    "black coffee", "vanilla", "jasmine", "orange blossom",
    "pear", "pink pepper", "patchouli", "cedar",
]
GRAMS = [2, 1, 4, 3, 5, 6, 2, 2, 75]  # top+heart+base+carrier


def validate(text: str) -> None:
    assert text.strip(), "text must not be only whitespace"
    assert 1 <= len(text) <= 1000, f"char limit violated: {len(text)}"
    low = text.lower()
    for note in NOTES:
        assert note in low, f"missing note: {note}"
    assert "patch-test" in low, "missing patch-test safety note"
    assert "not the proprietary formula" in low, "missing inspired-by disclaimer"
    assert sum(GRAMS) == 100, f"gram total must be 100g, got {sum(GRAMS)}"
    assert "total: 100g" in low, "gram total not stated in text"
    for section in ("top:", "heart:", "base:"):
        assert section in low, f"missing section: {section}"


def main() -> None:
    validate(RECIPE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(RECIPE, encoding="utf-8")
    print(RECIPE)
    print(f"[validate] OK - {len(RECIPE)} characters, gram total {sum(GRAMS)}g")
    print(f"[written] {out_file}")


if __name__ == "__main__":
    main()
