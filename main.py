#!/usr/bin/env python3
"""Write the Midnight Pantry Rescue recipe card to /output/entry.txt."""

import os

LINES = [
    "SMOKY CHICKPEA & EGG SKILLET ON TOAST (serves 1, 12 min, one pan)",
    "Needs: 1 tbsp olive oil; 1 small onion, sliced; 2 garlic cloves, sliced; 1 tsp smoked paprika; 1/2 tsp cumin; pinch chilli flakes; 240 g chickpeas, drained (1 tin); 200 g canned tomatoes (half a tin); 1/2 tsp salt; 1/4 tsp black pepper; 1 egg; 1 thick bread slice; 1 tsp red-wine vinegar.",
    "1. Medium heat: onion in oil, 3 min, soft, golden edges. Garlic and spices in; stir 30 sec, fragrant, not brown.",
    "2. Chickpeas in; fry 3 min (still first minute) till edges crisp. Tomatoes, salt, pepper in; simmer 4 min till a spoon leaves a trail.",
    "3. Well in the middle, egg in, lid on, low heat, 3-4 min: white set, yolk wobbling. Toast bread meanwhile.",
    "4. Off heat, stir in vinegar (wakes the tomatoes up). Spoon over toast, egg on top.",
    "Pro tip: mash a third of the chickpeas with a fork before tomatoes - the sauce thickens and clings to toast, no soggy slice.",
    "Toast is your spoon.",
]


def render() -> str:
    # One card, one trailing newline: exactly what the brief asks for.
    return "\n".join(LINES) + "\n"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    target = os.path.join("/output", "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(render())
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
