import os

# Classic five-pound banana cake: one pound each of the five core ingredients.

ENTRY = """One-Pound Banana Cake
1 lb (454g) each: flour, butter, sugar, eggs (8-9 shelled), very ripe bananas (peeled, black-speckled); plus 2 tsp baking powder, 1 tsp salt, 2 tsp vanilla.
1. Heat oven 325°F/165°C; grease/line a 10-inch (25cm) tube/Bundt pan.
2. Whisk flour, baking powder, salt; mash bananas.
3. Beat butter+sugar 4-5 min till pale/fluffy; beat in eggs one by one, then vanilla, scraping bowl.
4. Fold flour in 3 goes, alternating with banana, just till no dry streaks. Fill pan, smooth top.
5. Bake 70-80 min till golden, springy; skewer bears moist crumbs, not wet batter. Cool 15 min, turn out, slice barely warm: tender buttery crumb, caramel edges, deep banana perfume.
Variations: 1) Brown butter, cool, fold in 1 cup toasted walnuts. 2) Fold in 1 cup coconut + zest of 2 limes; glaze lime/icing sugar.
Tips: Moist: pull at moist crumbs—carryover heat finishes it. Even rise: room-temp butter/eggs; don't open oven before 60 min. Flavour: black-ripe bananas only; pale ones bake flat."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
