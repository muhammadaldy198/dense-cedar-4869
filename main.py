"""Dense-wood Santal 33-inspired recipe, extrait strength first.

A denser 20% dilution makes the dry woods last through the day;
sandalwood leads, suede leather and papyrus smoke stay underneath.
"""

import os

LINES = [
    "Dense-Wood Santal: inspired-by Santal 33, 30.0g",
    "Cosmetic-grade only. Weigh 0.1g steps, tare each time.",
    "BASE, scale 4.3g: sandalwood oil 1.7g, Iso E Super 0.9g,",
    "leather accord 0.5g, cedarwood 0.5g, musk 0.4g, cashmeran 0.3g.",
    "HEART, scale 5.4g: iris accord 0.4g, cypriol (papyrus) 0.4g,",
    "ambroxan 10% in DPG 0.3g. Swirl 30 seconds, rest 5 minutes.",
    "TOP, scale 6.0g: cardamom 0.4g, violet accord 0.2g.",
    "Add perfumer's alcohol 24.0g, swirl. Total 30.0g, 20% EdP.",
    "Cap, shake 1 minute. Macerate cool/dark 28 days, shake daily week 1,",
    "then twice weekly. Test day 14/28: dense dry sandalwood leads,",
    "suede leather, papery cedar, iris powder, cardamom spark.",
    "Fix: if too dense, sandalwood -0.1g next batch, alcohol +0.1g.",
    "If harsh, rest 7 days. If cloudy, chill 24h, filter once.",
    "IFRA: if a supplier limit is lower, cut it, add alcohol instead.",
    "WARNING patch test: one drop, inner elbow, wait 24h before wider use.",
    "Stop if red/itchy. Keep from eyes, flame, children. Never use neat.",
]
TEXT = "\n".join(LINES)


def main():
    base = [1.7, 0.9, 0.5, 0.5, 0.4, 0.3]
    heart = [0.4, 0.4, 0.3]
    top = [0.4, 0.2]
    assert round(sum(base), 1) == 4.3
    assert round(sum(base + heart), 1) == 5.4
    assert round(sum(base + heart + top), 1) == 6.0
    assert round(6.0 + 24.0, 1) == 30.0
    assert round(6.0 / 30.0 * 100) == 20
    for note in ("sandalwood", "cardamom", "iris", "violet", "ambroxan",
                 "leather", "papyrus", "cedar", "musk", "cashmeran"):
        assert note in TEXT.lower(), note
    assert 960 <= len(TEXT) <= 1000, len(TEXT)
    assert "patch test" in TEXT and "28 days" in TEXT and "IFRA" in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
