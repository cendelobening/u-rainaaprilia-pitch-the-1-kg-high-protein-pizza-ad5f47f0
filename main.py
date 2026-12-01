"""Write one short pitch for the 1 kg high-protein pizza to /output/entry.txt.

Pure Python stdlib. The output directory is taken from the first command-line
argument, the OUTPUT_DIR environment variable, or /output by default.
"""

import os
import sys

PITCH = (
    "A whole kilo of pizza. 150 g of protein. No protein powder, no cardboard crust. "
    "The dough is 250 g flour kneaded with 250 g Greek yogurt and a pinch of salt, "
    "rolled thin and blasted at 250°C until it puffs and crisps. "
    "Then 300 g shredded chicken breast, 150 g low-fat mozzarella, "
    "and tomato sauce with garlic and oregano. "
    "Golden crust, bubbling cheese, juicy chicken in every bite - "
    "it tastes like a cheat meal and eats like a training plan. "
    "One pan, 25 minutes, dinner for two or fuel for one very hungry lifter. "
    "Bake it tonight."
)


def main():
    output_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    text = PITCH.strip()
    if not text:
        raise SystemExit("pitch is empty")
    if not (1 <= len(text) <= 600):
        raise SystemExit("pitch must be 1-600 characters, got %d" % len(text))
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)
    print("wrote %s (%d chars)" % (path, len(text)))


if __name__ == "__main__":
    main()
