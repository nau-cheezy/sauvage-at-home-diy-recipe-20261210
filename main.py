"""Sauvage at Home entry: one DIY recipe, printed and saved.

Running ``python3 main.py`` writes the recipe to ``entry.txt`` inside
``MAKEFUN_OUTPUT_DIR`` (when that variable is set) and prints a short
confirmation. Standard library only, no network, no randomness:
two runs produce byte-identical output.

The entry text is embedded below exactly as finalised (2761 bytes,
no trailing newline, sha256
8fb56c1f40e38c67e94aa4138fdece9cde0c181bdbb9b5a49ff17e5bcbc0f204).
``main()`` verifies byte length and sha256 before writing anything
and exits 1 without writing if the check fails.
"""

import hashlib
import os
import sys

# Self-checks (10/12/2026, on paper only -- the blend has not been
# mixed in a real lab yet):
# - Materials list adds to 4.80 + 1.55 + 0.22 + 0.30 + 4.65 + 0.25
#   + 88.23 = 100.00 g exactly.
# - Aromatic materials count the oil inside the stock, not the whole
#   stock: 4.80 + 1.55 + 0.22 + 0.03 + 4.65 + 0.25 = 11.50 g.
# - Alcoholic carrier is 88.23 g batch ethanol plus the 0.27 g of
#   ethanol inside the 0.30 g of stock = 88.50 g, so 11.50 g in
#   100.00 g is an 11.50% EDT by weight.
# - The stock itself is 0.50 g oil + 4.50 g ethanol = 5.00 g at 10%,
#   so 0.30 g of stock carries 0.03 g of star anise oil.
# - Batch ethanol is split 80.00 g in step 1 + 8.23 g in step 3 =
#   88.23 g, matching the materials list.

ENTRY = """Bergamot and Dry Amber EDT

An original Dior Sauvage-inspired formula. Calabrian bergamot leads, lavender and Sichuan pepper give it a cool, dry heart, and a trace of star anise bridges into a long ambroxan drydown. Vanilla rounds the base and stays in the background.

Materials for 100.00 g
- 4.80 g Calabrian bergamot essential oil, FCF (furocoumarin-free)
- 1.55 g lavender essential oil (Lavandula angustifolia)
- 0.22 g steam-distilled Sichuan pepper essential oil
- 0.30 g of the 10% star anise stock below (0.03 g star anise oil)
- 4.65 g ambroxan crystals
- 0.25 g undiluted, ethanol-soluble vanilla absolute
- 88.23 g food-grade ethanol, 95-96% ABV, for the batch, plus 4.50 g for the stock

Use a 0.01 g scale, a clean, dry glass mixing bottle with a tight cap, and separate transfer pipettes. Use perfumery-grade oils and weigh by mass. To make the stock, weigh 0.50 g steam-distilled star anise essential oil (Illicium verum) and 4.50 g of the same ethanol into a small glass vial. Cap, swirl, and label it as 10% star anise oil by weight. Use only the 0.30 g called for in this batch.

1. Weigh 80.00 g of the batch ethanol into the mixing bottle. Add the ambroxan, cap, and swirl. Let it stand at room temperature, swirling occasionally, until the crystals dissolve. Allow up to 24 hours. Add the vanilla absolute and swirl until evenly dispersed.
2. Add the lavender, Sichuan pepper, and star anise stock in that order. Add the bergamot last. Cap and swirl gently.
3. Add the remaining 8.23 g of batch ethanol. The finished 100.00 g contains 11.50 g of aromatic materials and 88.50 g of alcoholic carrier, including the alcohol from the stock. This is an 11.50% EDT by weight. Cap and gently invert several times.
4. Macerate for 21 days at cool room temperature in a dark cupboard. Check clarity before bottling. If haze or crystals persist at room temperature, set the batch aside. Test on a blotter at the opening, after 30 minutes, and after 4 hours to check the citrus, spice, and amber balance.

Safety
Before blending for skin use, check supplier documentation for IFRA Category 4 fine fragrance limits at the stated finished percentages, including any limits on constituents shared by the oils. If any limit is unclear, evaluate the blend on blotters only. Confirm that the Calabrian bergamot is FCF. Work with good ventilation and keep the alcohol and blend away from flames, sparks, and heat. Keep bottles capped between additions. Patch test a small amount of the finished EDT on intact inner forearm skin and wait 48 hours. Wash it off if irritation occurs and discontinue use. Keep away from eyes and broken skin. Store the labeled stock and perfume tightly capped in glass, away from sunlight and out of reach of children and pets."""

EXPECTED_BYTES = 2761
EXPECTED_SHA256 = (
    "8fb56c1f40e38c67e94aa4138fdece9cde0c181bdbb9b5a49ff17e5bcbc0f204"
)


def main():
    data = ENTRY.encode("utf-8")
    digest = hashlib.sha256(data).hexdigest()
    if len(data) != EXPECTED_BYTES or digest != EXPECTED_SHA256:
        print(
            "entry check failed: got %d bytes sha256 %s"
            % (len(data), digest),
            file=sys.stderr,
        )
        sys.exit(1)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(
            os.path.join(out_dir, "entry.txt"),
            "w",
            encoding="utf-8",
            newline="\n",
        ) as handle:
            handle.write(ENTRY)
        print("Wrote entry.txt (%d bytes, sha256 %s)" % (len(data), digest))
    else:
        sys.stdout.write(ENTRY)


if __name__ == "__main__":
    main()
