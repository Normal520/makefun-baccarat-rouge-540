import os

RECIPE = """Original inspired-by blend (not the commercial formula): 10g at 20% = 2.00g concentrate + 8.00g perfumer's alcohol.
Buy 10% stocks in perfumer's alcohol from aroma-chemical suppliers; weigh on 0.01g scale.
Concentrate: Iso E Super (amberwood) 0.72g; Hedione 0.40g; ambroxan 10% (ambergris) 0.30g; jasmine sambac absolute 10% 0.18g; fir balsam absolute 10% 0.16g; Atlas cedarwood 0.10g; ethyl maltol 10% (sugar cane) 0.08g; safraleine (saffron) 10% 0.04g; IFRA-safe oakmoss replacer 10% 0.02g. Sum=2.00g.
Blend base (Iso E, ambroxan, cedar, oakmoss, ethyl maltol), heart (fir, Hedione), top last (jasmine, saffron); stir, add alcohol, bottle.
Macerate sealed dark/cool 2-4 weeks, shake daily week 1; blotter-test weekly, stop when saffron is leathery-sweet, not sharp.
Patch-test 24h; wear 1-2 sprays on pulse points, never broken skin. Store sealed away from heat/light. Too sweet: next batch -0.02g ethyl maltol, +0.02g Iso E. Too sharp: -0.01g saffron, +0.01g Hedione.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
