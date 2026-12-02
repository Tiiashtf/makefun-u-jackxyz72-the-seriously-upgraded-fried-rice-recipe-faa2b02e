#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe — brown-butter miso fried rice.

Writes the complete recipe deterministically to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Stdlib only, no network, no secrets.
Recipe: 998 characters, inside the 1-1000 gate.
"""

import os
import sys

RECIPE = """BROWN-BUTTER MISO FRIED RICE
Serves 2, from 2 cups day-old rice.

SAUCE: 2 tbsp soy, 1 tbsp white miso, 1 tsp sesame oil, 1 tsp sugar, 1 tsp rice vinegar.
PROTEIN: 150 g chicken thigh, diced.
VEG: 100 g frozen peas, 1 carrot diced, 2 spring onions sliced.
EGG: 2 eggs, beaten.
AROMATICS: 4 garlic cloves + 1 tbsp ginger, minced.

1. Wok on HIGH 2 min till smoking; add 1 tbsp oil.
2. Chicken in, 3 min till golden; push aside.
3. Egg in, scramble 30 sec, scoop out.
4. 1 tbsp butter till brown and nutty, 1 min. Garlic + ginger, 20 sec.
5. Rice in, press flat, leave 2 min to char.
6. Sauce round the pan edge, toss 1 min. Peas + carrot, 1 min.
7. Egg back, spring onions, toss 30 sec. Serve.

VARIATIONS: 1) Kimchi + grated cheddar in place of chicken. 2) Veggie: 200 g mushrooms, double the miso.
TIPS: 1) Cold day-old rice only - warm rice steams and clumps. 2) Screaming-hot wok, small batches - crowding kills the smoke. 3) Sauce on the pan edge, not the rice, so it caramelises, never soaks.
"""


def _clear_contents(path):
    """Remove only the contents of path, never path itself."""
    import shutil

    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.islink(target) or not os.path.isdir(target):
            os.unlink(target)
        else:
            shutil.rmtree(target)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    _clear_contents(out_dir)
    out_path = os.path.join(out_dir, "entry.txt")
    data = RECIPE.encode("utf-8")
    with open(out_path, "wb") as handle:
        handle.write(data)
    # Read it back and verify byte for byte.
    with open(out_path, "rb") as handle:
        if handle.read() != data:
            print("verification failed: entry.txt differs", file=sys.stderr)
            return 1
    print(f"wrote {out_path}: {len(RECIPE)} chars")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
