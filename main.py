"""Write a luxury vanilla-coffee room scent recipe."""

import os

ENTRY = """Velvet Espresso Room Scent (room only, never on skin)
Ingredients: 750 ml water; 3 tbsp whole coffee beans, lightly cracked; 1 vanilla pod, split and scraped (or 2 tsp vanilla sugar); 1 tbsp brown sugar; 1 tsp cocoa powder; 2 strips orange peel; 1 small cinnamon stick; 3 cardamom pods, cracked; pinch of salt.
1. Put everything in a saucepan and bring just to a simmer over medium heat.
2. Lower heat to the gentlest simmer, uncovered, for 20 minutes; top up with hot water if it drops below half.
3. Off the heat, leave the pan in the room or pour into a heatproof bowl. Never simmer unattended or let it boil dry; discard after use.
Scent: espresso crema softened by vanilla-bean custard and toasted sugar, deepened with cocoa and lifted by orange and cardamom—cozy, balanced, never cloying."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
