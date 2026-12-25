#!/usr/bin/env python3
"""Kitchen Perfumery: inspired-by Santal 33 formula (not the original).

Writes the judged entry text to /output/entry.txt, falling back to a
local output/ directory when /output is not writable (local testing).
"""
from pathlib import Path

ENTRY = """Kitchen Santal (inspired-by, not the original) - 10.00 g concentrate
Top (0.85 g): cardamom EO 0.40; bergamot FCF 0.25; violet leaf abs. 10% in DPG 0.20.
Heart (2.65 g): Hedione 1.00; methyl ionone gamma 0.80; Iso E Super 0.85.
Base (6.50 g): Javanol 1.60; Ebanol 1.10; Polysantol 0.80; ethylene brassylate musk 1.20; Virginia cedarwood 0.70; Ambroxan 0.60; cypriol 0.30 (papyrus); isobutyl quinoline 1% in DPG 0.20 (leather).
Dilute: +40.00 g perfumer's alcohol = 50.00 g, 20% EdP; spray lightly.
Method: weigh base>heart>top in glass (0.01 g scale); stir 2 min, add alcohol, seal, label/date. Macerate cool/dark 3-4 weeks; shake daily week 1, rest 48 h, bottle (chill/filter if hazy).
Balance: warm creamy sandalwood leads; cardamom/violet lift, ionone=powdery iris, cypriol/quinoline=dry smoky papyrus-leather, musk/Ambroxan fix.
Safety: follow suppliers' IFRA leave-on guidance. Patch-test a drop inside elbow 24-48 h; stop if irritation. Keep from eyes, broken skin, flame, children."""


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside 1-1000"
    assert text.strip(), "entry must not be only whitespace"
    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text, encoding="utf-8")
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text, encoding="utf-8")
    print(f"wrote {target} ({len(text)} chars)")


if __name__ == "__main__":
    main()
