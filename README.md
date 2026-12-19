# Kitchen Perfumery: An Inspired-By Black Opium Recipe

[![make.fun · u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![rank](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/nguyenhuong74/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/rank.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![reward](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/nguyenhuong74/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/reward.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)

An original beginner DIY perfume recipe inspired by the publicly known
Black Opium notes — black coffee, vanilla, jasmine, orange blossom, pear,
pink pepper, patchouli and cedar. It is not the proprietary formula.

## The recipe (959 characters, as written to `/output/entry.txt`)

> Kitchen Perfumery: Inspired-by Black Opium
> An original inspired-by recipe, not the proprietary formula.
>
> Small 100g batch (weigh everything on a 0.1g scale):
> Top: pear 2g, pink pepper 1g
> Heart: jasmine 4g, orange blossom 3g, black coffee 5g
> Base: vanilla 6g, patchouli 2g, cedar 2g
> Carrier: perfumer's alcohol 75g
> Total: 100g (25g fragrance oils/absolutes + 75g alcohol)
>
> Steps:
> 1. Add base, then heart, then top oils to a clean, dry glass bottle;
>    swirl after each addition.
> 2. Pour in alcohol slowly, cap tightly, label with the date, shake
>    gently 1 minute.
> 3. Macerate in a cool dark place 14 days, shaking daily; then cure
>    7 more days untouched. Optional: chill 24h and paper-filter.
> 4. Decant into a spray bottle. Use within 12 months.
>
> Safety: patch-test first - spray a little on the inner elbow, wait
> 24h, and stop if redness or itching appears. Never use on broken
> skin. Keep away from eyes, flames, children and pets. For external
> use only.

## Why it works

- **Accuracy to the public notes first:** all eight publicly listed notes
  appear, organised top / heart / base the way the fragrance is described —
  pear and pink pepper sparkle on top, jasmine and orange blossom form the
  white-flower heart around the signature black coffee, and vanilla,
  patchouli and cedar anchor the warm base.
- **Sensible, weighable grams:** a round 100g batch (25g fragrance blend +
  75g perfumer's alcohol, a standard ~25% parfum strength) with every
  ingredient in whole grams a beginner can weigh on a 0.1g kitchen scale.
  Vanilla and coffee lead, as they do in the original character; patchouli
  and pink pepper stay small so they season rather than dominate.
- **Safe beginner steps:** base-to-top layering, slow alcohol addition,
  14 days maceration plus 7 days curing, optional chill-filtering, and an
  explicit 24h patch-test before skin use.

## Run

```sh
python3 main.py
# writes $MAKEFUN_OUTPUT_DIR/entry.txt, or /output/entry.txt if unset
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

`main.py` validates before writing: 1–1000 characters, all eight notes
present, top/heart/base/carrier sections, patch-test note, inspired-by
disclaimer, maceration/cure wording, and the gram amounts parsed from the
printed recipe itself summing to the stated 100g total. It prints the
recipe, the character count, and the output path.

## License

MIT — see [LICENSE](LICENSE).
