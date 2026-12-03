#!/usr/bin/env python3
"""One Pan, One Perfect Omelette.

Writes the complete omelette recipe as plain text to /output/entry.txt.
Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters,
not only white space. Deterministic: same bytes on every run.
"""
import os

RECIPE = """THE ONE-PAN OMELETTE (serves 1)

3 large eggs, room temperature; 1 tbsp unsalted butter; 30 g grated Gruyere; 2 tbsp chopped chives; pinch of flaky salt; pinch of black pepper; 1 tsp cold water.

1. Whisk eggs, salt, pepper and water 20 seconds, just until blended.
2. Heat a 20 cm non-stick pan over medium heat 1 minute. Melt butter until foaming, 30 seconds; swirl to coat.
3. Pour in eggs. Stir gently 20 seconds, then leave 30 seconds undisturbed.
4. While the top is still wet, scatter cheese and chives over one half, fold over, slide onto a warm plate after 15 seconds. Rest 30 seconds; serve.

Variations: (1) Mushroom & thyme: saute 50 g mushrooms in the butter 2 minutes before the eggs. (2) Smoked salmon & dill: fold in 30 g salmon and dill instead of cheese.

Tips: (1) Room-temperature eggs cook evenly and stay fluffy. (2) Pull the pan off the heat while the top is glossy; residual heat finishes it without turning rubbery. (3) Never over-beat: too much air makes it dry and tough."""

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs("/output", exist_ok=True)
    text = RECIPE.strip() + "\n"
    if not 1 <= len(text) <= 1000:
        raise SystemExit("entry length out of gate: %d chars" % len(text))
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
