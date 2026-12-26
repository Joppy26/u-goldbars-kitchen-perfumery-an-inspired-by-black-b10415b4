import os

ENTRY = """Black Opium-inspired perfume, 30 g (original, not proprietary)
Weigh: perfumer's alcohol 25.75 g; black coffee CO2 1.20 g; vanilla absolute 1.00 g; jasmine absolute 0.45 g; orange blossom absolute 0.35 g; pear accord 0.30 g; pink pepper oil 0.15 g; patchouli oil 0.45 g; cedarwood oil 0.35 g.
Coffee stays ahead of vanilla: dark, roasted, bitter first; vanilla warms it like skin, never frosting. Jasmine/orange blossom glow white-floral, pear lifts briefly, pink pepper sparks. Patchouli/cedar dry the base: deep gourmand, not a cafe drink.
Method: tare an amber glass bottle on a 0.01 g scale; patchouli, cedar, vanilla, coffee + half the alcohol; swirl to dissolve. Add florals, pear, pepper, remaining alcohol. Cap, shake 30 sec.
Macerate 14 days cool/dark, shake daily week one; cure 7 days undisturbed. Chill 2 h, coffee-filter into spray bottle.
Safety: cosmetic grade; obey IFRA limits. Patch-test inner elbow 24-48 h; stop if sore. Avoid eyes/broken skin. Flammable. Rest 24h, then judge.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
