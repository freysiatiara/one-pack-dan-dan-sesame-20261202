"""One Pack, One Seriously Upgraded Bowl - v2 entry.

Dan Dan Sesame Crunch: a single pack of sesame ramen upgraded with a
tahini-chilli-crisp broth, browned minced pork, pickled mustard greens,
a fried egg with a runny yolk, and crushed peanuts for crunch.

Writes the recipe text to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when the grader sets it). Stdlib only.
"""

import os

ENTRY_TEXT = """Dan Dan Sesame Crunch: 1 pack sesame ramen, chilli oil blooming red over nutty broth, peanuts cracking with every bite. Broth: seasoning sachet + 2 tbsp tahini + 1 tbsp chilli crisp + 1 tsp rice vinegar + 500 ml water. Protein: 100 g minced pork. Veg: 40 g pickled mustard greens, chopped + 30 g spring onion. Egg: 1 egg, fried, yolk runny. Top: 1 tbsp crushed peanuts + 1 tsp sesame seeds. Cook: fry pork in 1 tsp oil, high heat, 3 min until browned; boil 500 ml water, add noodles, cook 3 min; stir tahini, chilli crisp, vinegar, sachet into broth; top with pork, greens, egg, peanuts. Variations: swap pork for 100 g crumbled tofu; swap tahini for 2 tbsp peanut butter. Tips: whisk tahini with hot broth first so it never clumps; keep the fried egg yolk runny, it sauces the noodles; add greens last so they stay sharp."""


def write_entry(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    os.chmod(out, 0o644)
    # Read back and prove the written file is exactly the entry text.
    with open(out, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY_TEXT, "entry.txt does not match ENTRY_TEXT"
    return out


def main():
    """Resolve the output dir and write the C02 entry text."""
    # An env var that is set but empty counts as unset: fall back to ./output.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if out_dir == "":
        out_dir = os.path.join(os.getcwd(), "output")
    write_entry(out_dir)


if __name__ == "__main__":
    main()
