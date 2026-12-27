import os

ENTRY = """Velvet After Dark No.4 (inspired-by, not the original)
10.00g concentrate, 0.01g scale. Top 12%: pear accord 0.72g, orange blossom abs. 0.30g, pink pepper oil 0.18g (1.20g). Heart 33%: Hedione 1.60g, jasmine sambac abs. 0.85g, methyl ionone 0.45g, black coffee CO2 0.40g (3.30g). Base 55%: vanilla abs. 2.10g, patchouli 0.75g, ethyl vanillin 0.65g, Sandalore 0.60g, cedarwood 0.55g, Ebanol 0.45g, Javanol 0.40g (5.50g). Sum: 1.20+3.30+5.50=10.00g.
Weigh base, heart, then top into amber glass; swirl 2 min, rest 48h. Add 40.00g perfumer's alcohol (20% parfum), shake 30 sec. Macerate dark 14 days, shake daily; chill 24h, paper-filter, cure 7 days. Day-7: if coffee bites, next cut it to 0.32g, add 0.08g vanilla abs.
Bitter coffee folded into vanilla-cedar warmth, jasmine through it; pear/pepper only open - deep gourmand, never a cafe drink.
Safety: check supplier IFRA Cat.4 limits first; patch-test 0.1ml inner elbow 24h, stop if red/itchy. Flammable; avoid eyes/broken skin."""


def main():
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY.isascii(), "entry must be ASCII only"
    assert 1 <= len(ENTRY) <= 995, f"entry length {len(ENTRY)} outside 1..995"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
