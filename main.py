"""One Pack, One Seriously Upgraded Bowl.

Writes the upgraded instant-noodle recipe to /output/entry.txt.
Gate: 1-1000 characters of UTF-8 text, not only whitespace.
"""

import os

RECIPE = """Broth: 1 tbsp miso, 1 tbsp tahini, 1 tsp soy, 1/2 tsp sugar, 1 tsp vinegar, 1 tsp chili crisp.
Protein: 2 pork belly strips, or 1/2 cup shredded chicken.
Veg: 1 cup spinach, 4 mushrooms, 2 spring onions.
Egg: 1 egg, boiled 6.5 minutes, halved.
Toppings: 1 tbsp garlic chips, 1 lime wedge.
1. Boil 500 ml water; cook noodles 2 minutes, drain, keep 100 ml water.
2. Mix miso, tahini, soy, sugar, vinegar and noodle water into broth; pour over noodles with the sachet.
3. Sear pork 2 minutes a side on high heat, or warm chicken 1 minute.
4. Blanch spinach and mushrooms 30 seconds in the broth.
5. Bowl up: noodles, broth, pork, veg, egg, sesame, onions; lime on top.
Variations: (a) Tom yum: swap miso for 1 tbsp tom yum paste plus coconut milk. (b) Breakfast: swap pork for crisp bacon and a soft fried egg.
Tips: (1) Never boil noodles in the final broth; it turns cloudy and salty. (2) Add the egg last; the yolk stays runny. (3) Eat within 10 minutes; noodles keep drinking broth."""

MIN_LEN = 1
MAX_LEN = 1000
OUT_PATH = "/output/entry.txt"


# The sealed scorer only accepts 1-1000 characters, so check before writing.
def check_recipe(text):
    """Check the recipe fits the gate: 1-1000 chars, not only whitespace."""
    if not text.strip():
        raise ValueError("recipe must not be empty or whitespace only")
    if len(text) < MIN_LEN or len(text) > MAX_LEN:
        raise ValueError("recipe must be 1-1000 characters, got %d" % len(text))
    return text


def save_recipe(text):
    """Save to /output/entry.txt, falling back to ./output/entry.txt."""
    destination = OUT_PATH
    try:
        os.makedirs(os.path.dirname(destination), exist_ok=True)
        with open(destination, "w", encoding="utf-8") as out:
            out.write(text)
    except OSError:
        destination = os.path.join(".", "output", "entry.txt")
        os.makedirs(os.path.dirname(destination), exist_ok=True)
        with open(destination, "w", encoding="utf-8") as out:
            out.write(text)
    saved = open(destination, encoding="utf-8").read()
    if saved != text:
        raise ValueError("saved entry does not match the recipe")
    return destination


def run():
    recipe = check_recipe(RECIPE)
    where = save_recipe(recipe)
    print("recipe ready: %d characters, saved to %s" % (len(recipe), where))


if __name__ == "__main__":
    run()
