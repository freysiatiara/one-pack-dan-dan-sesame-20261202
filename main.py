"""One Pack, One Seriously Upgraded Bowl - v2 entry.

Dan Dan Sesame Crunch: a single pack of sesame ramen upgraded with a
tahini-chilli-crisp broth, browned minced pork, pickled mustard greens,
a fried egg with a runny yolk, and crushed peanuts for crunch.

Writes the recipe text to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when the grader sets it). Stdlib only.
"""

import os

ENTRY = """Dan Dan Sesame Crunch: 1 pack sesame ramen, chilli oil blooming red over nutty broth, peanuts cracking with every bite. Broth: seasoning sachet + 2 tbsp tahini + 1 tbsp chilli crisp + 1 tsp rice vinegar + 500 ml water. Protein: 100 g minced pork. Veg: 40 g pickled mustard greens, chopped + 30 g spring onion. Egg: 1 egg, fried, yolk runny. Top: 1 tbsp crushed peanuts + 1 tsp sesame seeds. Cook: fry pork in 1 tsp oil, high heat, 3 min until browned; boil 500 ml water, add noodles, cook 3 min; stir tahini, chilli crisp, vinegar, sachet into broth; top with pork, greens, egg, peanuts. Variations: swap pork for 100 g crumbled tofu; swap tahini for 2 tbsp peanut butter. Tips: whisk tahini with hot broth first so it never clumps; keep the fried egg yolk runny, it sauces the noodles; add greens last so they stay sharp."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
