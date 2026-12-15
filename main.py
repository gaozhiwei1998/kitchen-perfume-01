"""Kitchen Perfumery: La Vie Est Belle Recipe — make.fun entry.

Writes the entry line to /output/entry.txt (gate: 800 characters).

La Vie Est Belle's public notes are blackcurrant, iris, jasmine, orange blossom, praline, vanilla, patchouli. The recipe keeps that architecture with kitchen-scale grams a beginner can weigh, dilutions stated so nothing is neat-strength by accident, maceration and filtering steps included, and a patch-test note because home perfume still goes on skin.
"""
import os

# Why this recipe is built the way it is:
# - It follows the public note pyramid: blackcurrant
#   sparkle, iris powder, jasmine and orange blossom
#   heart, praline and vanilla gourmand base.
# - Every amount is in grams a kitchen scale can weigh,
#   with dilutions stated so nothing goes in neat.
# - Maceration, chilling and coffee-filtering steps
#   turn a mix into something actually sprayable.
# - The patch-test note matters because homemade
#   perfume still ends up on somebody's skin.
# - One-spray longevity sets honest expectations for
#   an eighteen percent home blend.
LINE = "La Vie Est Belle, kitchen version (30 ml, ~18%): into 24.6 g perfumer's alcohol stir 1.6 g vanilla absolute (or 10% vanillin solution), 1.1 g praline/ethyl-maltol 10% for the sweet gourmand heart, 0.9 g iris butter 10% for powder, 0.7 g jasmine absolute 10%, 0.6 g orange blossom absolute 10%, 0.35 g blackcurrant bud 10% for the fruity sparkle, 0.15 g patchouli. Shake, rest dark 14 days, shake daily, chill overnight, coffee-filter into a spray bottle. Patch-test on inner elbow first; one spray lasts all day - sweet iris-vanilla with a fruity opening, unmistakably in that family."
# Gate from the competition rules: entry.txt, 1-800 characters, UTF-8.
GATE = 800


def write_entry(line, out_dir):
    """Validate the recipe against the gate, then write entry.txt."""
    text = line.strip()
    if not text:
        raise ValueError("line is empty")
    if len(text) > GATE:
        raise ValueError("line is over the 800-character gate")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as stream:
        stream.write(text)
    return path


def main():
    write_entry(LINE, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
