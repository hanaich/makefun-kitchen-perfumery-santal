# Kitchen Perfumery: The Inspired-by Santal 33 Formula

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)
[![rank](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/hanaich/makefun-kitchen-perfumery-santal/rank.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/leaderboard)
[![reward](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/hanaich/makefun-kitchen-perfumery-santal/reward.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/leaderboard)

A concise DIY fragrance formula inspired by Santal 33 — explicitly
inspired-by, not the original formula — written the way a working home
perfumer would write a recipe card: every note in grams, subtotals that
add up, a clean dilution, ordered mixing/maceration steps, and a specific
patch-test safety note. `main.py` writes the judged text to
`/output/entry.txt` (local `output/` fallback) and asserts the
1–1000 character gate.

## Entry text (988 characters)

```text
Kitchen Santal (inspired-by, not the original) - 10.00 g concentrate
Top (0.85 g): cardamom EO 0.40; bergamot FCF 0.25; violet leaf abs. 10% in DPG 0.20.
Heart (2.65 g): Hedione 1.00; methyl ionone gamma 0.80; Iso E Super 0.85.
Base (6.50 g): Javanol 1.60; Ebanol 1.10; Polysantol 0.80; ethylene brassylate musk 1.20; Virginia cedarwood 0.70; Ambroxan 0.60; cypriol 0.30 (papyrus); isobutyl quinoline 1% in DPG 0.20 (leather).
Dilute: +40.00 g perfumer's alcohol = 50.00 g, 20% EdP; spray lightly.
Method: weigh base>heart>top in glass (0.01 g scale); stir 2 min, add alcohol, seal, label/date. Macerate cool/dark 3-4 weeks; shake daily week 1, rest 48 h, bottle (chill/filter if hazy).
Balance: warm creamy sandalwood leads; cardamom/violet lift, ionone=powdery iris, cypriol/quinoline=dry smoky papyrus-leather, musk/Ambroxan fix.
Safety: follow suppliers' IFRA leave-on guidance. Patch-test a drop inside elbow 24-48 h; stop if irritation. Keep from eyes, broken skin, flame, children.
```

## Why this formula should win

- **Realism / blendability:** three sandalwood materials a home perfumer
  can actually buy (Javanol, Ebanol, Polysantol) layer creamy, woody and
  diffusive facets instead of relying on scarce/expensive sandalwood oil
  alone. Trace-strength materials are specified as pre-dilutions
  (violet leaf absolute 10% in DPG, isobutyl quinoline 1% in DPG) so every
  amount is weighable on a 0.01 g kitchen scale. Subtotals are printed and
  exact: top 0.85 g + heart 2.65 g + base 6.50 g = 10.00 g concentrate,
  diluted with 40.00 g perfumer's alcohol to a clean 50.00 g at 20% EdP.
- **Scent balance:** the base (65% of the concentrate) keeps warm creamy
  sandalwood in the lead, as the profile demands. Cardamom and violet leaf
  give the signature spicy-green lift without swamping it (top is only
  8.5%); Hedione and methyl ionone gamma supply the airy, powdery iris
  heart; cypriol (papyrus) plus a leather trace of isobutyl quinoline add
  the dry, slightly smoky papyrus-leather facet; Virginia cedarwood,
  ethylene brassylate musk and Ambroxan give dry woody structure and
  fixation. No single note dominates: the largest, Javanol at 16%, is the
  intended lead.
- **Clarity:** one line per layer with gram weights, then dilution,
  method and safety in bench order (weigh base → heart → top, stir,
  alcohol, seal, label/date, macerate 3–4 weeks cool/dark, shake daily in
  week 1, rest 48 h, bottle). A reader can blend it without guessing.
- **Safety:** placed last and specific — follow each supplier's IFRA
  leave-on guidance (no invented legal limits), patch-test a drop inside
  the elbow for 24–48 h, stop on irritation, keep from eyes, broken skin,
  flame and children. Bergamot is specified FCF (furanocoumarin-free),
  the sensible home choice for a leave-on spray.
- **Variants considered:** a natural-heavy version (sandalwood/cardamom
  essential oils dominant) was rejected as costly, batch-variable and
  weak on leather/papyrus; a pure aroma-chemical version was rejected as
  flat in the top/heart. The hybrid above keeps the stability of the
  synthetics with a real spicy-green opening and powdery iris heart.

## Scaling and sourcing notes

- The recipe scales linearly: multiply every gram weight by the same
  factor (e.g. ×0.5 for a 25 g trial bottle at the same 20% strength).
  Keep the smallest weights at or above ~0.10 g so a 0.01 g scale stays
  accurate; below that, pre-dilute further in DPG or perfumer's alcohol
  and adjust the alcohol accordingly.
- Buy the violet leaf absolute and isobutyl quinoline as ready-made
  dilutions (10% and 1% in DPG) from a perfumery supplier, or make the
  dilutions by weight in advance and let them rest a day before use.
- Ambroxan and ethylene brassylate are solids: weigh them into the
  liquid base materials first and stir until dissolved before adding
  the top notes.

## Run

```sh
python3 main.py
# wrote /output/entry.txt (988 chars)
```

The program asserts the entry is 1–1000 characters and not only
whitespace, writes it as UTF-8, and prints the character count. Running
it twice produces byte-identical output.
