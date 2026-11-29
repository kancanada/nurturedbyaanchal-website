"""Staged, step-by-step methods for recipes (set 2026-11-28 by Anuj).

Each recipe's method is a list of stages, each with numbered sub-steps (rendered as 1, 1.1, 1.2 ...).
Wrap any amount in a step in {braces}, e.g. "{2 tbsp ghee}", so it rescales with the 2 / 4 servings switch.
Every sub-step says what to do, how much, on what heat, for how long, and what "done" looks like.
Brand rules: ghee (or cold-pressed coconut/olive oil where it suits the dish) instead of seed oils;
fresh tomatoes and whole ingredients, never canned tomatoes or packaged shortcuts; organic free-run eggs.

Entries here override the same keys on the recipe in content.py (ingredients, method, prep, cook ...).
"""

METHODS = {
    # Egg curry: follows a traditional egg do pyaza method (eggs in a fried-onion gravy, cooked in ghee).
    # Kept as written: amounts, order and method. Only changed what can't be followed today
    # (old weights to spoons, "ground" spices to pastes and powders, Indian-size onions).
    "egg-curry-recipe-indian-weeknight": {
        "title": "Indian egg curry with fried onions (egg do pyaza)",
        "summary": "Hard-boiled eggs in a rich gravy of browned onions, cooked in ghee. A traditional Indian egg curry with no tomatoes, ready in about 45 minutes. Goes with rice or roti.",
        "prep": 15,
        "cook": 30,
        "story": [
            "This is egg curry the old way: a do pyaza, where the onions go in twice. Some are ground into the spice paste, and a big pile is fried in ghee until brown, then chopped and stirred back into the gravy.",
            "There are no tomatoes in it. The colour comes from the browned onions and the turmeric and chilli fried in ghee, and the eggs only need to warm through at the end.",
        ],
        "ingredients": [
            "6 organic free-run eggs",
            "4 cups water, for boiling the eggs",
            "1 tbsp white vinegar (optional)",
            "6 tbsp ghee",
            "12 small onions, sliced lengthways",
            "4 tsp onion paste",
            "1 tsp turmeric",
            "1 tsp chilli powder",
            "½ tsp ginger paste",
            "¼ tsp garlic paste",
            "½ tsp coriander powder (optional)",
            "1½ tsp salt",
            "½ cup water, for the gravy",
        ],
        "method": [
            ("Boil the eggs", [
                "Bring {4 cups water} to a rolling boil in a medium pot.",
                "Tip: at this stage you can add {1 tbsp white vinegar} to the water, so if an egg cracks it won't leak.",
                "Lower {6 organic free-run eggs} into the water and boil them hard, about 10 minutes.",
                "Shell the eggs, cut them in halves and set them aside.",
            ]),
            ("Fry the onions", [
                "Warm a heavy pot on low heat first, then melt {6 tbsp ghee} in it.",
                "Fry {12 small onions} in the ghee until brown. Lift them out and set them aside, leaving the ghee in the pot.",
                "Chop the fried onions.",
            ]),
            ("Make the curry", [
                "In the same ghee, fry {4 tsp onion paste}, {1 tsp turmeric}, {1 tsp chilli powder}, {½ tsp ginger paste}, {¼ tsp garlic paste} and {½ tsp coriander powder}, stirring, until brown.",
                "Add {1½ tsp salt} and {½ cup water}, then stir in the chopped fried onions.",
                "Simmer on a slow fire for about 10 minutes, stirring or shaking the pot now and then so it doesn't burn, until the gravy thickens.",
                "Add the halved eggs and simmer for 2 to 3 minutes, until they are hot through.",
            ]),
        ],
    },
}
