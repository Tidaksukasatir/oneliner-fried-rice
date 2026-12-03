#!/usr/bin/env python3
"""One-line entry (recipe): the seriously upgraded fried rice recipe.

Writes one complete recipe that turns a plain bowl of cooked rice into a
seriously upgraded fried rice, to /output/entry.txt. Exact amounts for the
sauce, protein, vegetables, egg and aromatics, step by step, within the
1-1000 character gate. The program is deterministic: the recipe is the
entry, judged on completeness, exactness and how seriously upgraded it is.
"""

import os

LINE = (
    "Seriously Upgraded Fried Rice (2 servings): sauce \u2014 2 tbsp soy, "
    "1 tbsp oyster sauce, 1 tsp sesame oil, 1 tsp sugar, pinch of white "
    "pepper; protein \u2014 150 g chicken thigh, diced, marinated 10 min in "
    "1 tsp soy + 1 tsp cornstarch; veg \u2014 80 g peas and carrots, 3 "
    "spring onions; egg \u2014 2, beaten; aromatics \u2014 3 garlic cloves, "
    "1 cm ginger. Fry chicken in 1 tbsp oil till golden, set aside. "
    "Scramble eggs, set aside. Fry garlic and ginger 30 s, add 400 g "
    "day-old rice, toss 2 min, pour sauce around the wok edge, add veg, "
    "chicken and egg, toss 2 min on high heat, finish with spring onions. "
    "Serve hot, with chilli crisp on the side."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, gate is 1-1000"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
