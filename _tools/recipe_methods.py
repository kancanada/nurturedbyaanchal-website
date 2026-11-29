"""Staged, step-by-step methods for recipes (set 2026-11-28 by Anuj).

Each recipe's method is a list of stages, each with numbered sub-steps (rendered as 1, 1.1, 1.2 ...).
Wrap any amount in a step in {braces}, e.g. "{2 tbsp ghee}", so it rescales with the 2 / 4 servings switch.
Every sub-step says what to do, how much, on what heat, for how long, and what "done" looks like.
Brand rules: ghee (or cold-pressed coconut/olive oil where it suits the dish) instead of seed oils;
fresh tomatoes and whole ingredients, never canned tomatoes or packaged shortcuts; organic free-run eggs.

Entries here override the same keys on the recipe in content.py (ingredients, method, prep, cook ...).
"""

METHODS = {
    "egg-curry-recipe-indian-weeknight": {
        "ingredients": [
            "6 organic free-run eggs",
            "4 cups water, for boiling the eggs",
            "1 tsp white vinegar (optional)",
            "2 tbsp ghee",
            "1 tsp cumin seeds",
            "1 bay leaf (optional)",
            "2 medium onions, finely chopped",
            "1 tbsp ginger-garlic paste",
            "1 to 2 green chillies, slit (optional)",
            "2 medium tomatoes, finely chopped",
            "½ tsp turmeric",
            "1½ tsp coriander powder",
            "1 tsp Kashmiri chilli powder",
            "1 tsp salt (adjust)",
            "1 cup hot water, for the gravy",
            "½ tsp garam masala",
            "½ tsp kasuri methi (optional)",
            "2 tbsp chopped coriander",
        ],
        "method": [
            ("Boil the eggs", [
                "Bring {4 cups water} to a rolling boil in a medium pot. Add {1 tsp white vinegar} if you like: if a shell cracks, the white sets quickly instead of leaking out. Salt in the water doesn't make much difference, so skip it.",
                "Lower {6 organic free-run eggs} into the water one at a time with a spoon, so they don't crack on the bottom.",
                "Turn the heat down to medium so the water bubbles gently, and cook for 10 minutes for firm yolks.",
                "Move the eggs into a bowl of cold water and leave them for 5 minutes. They peel much more easily once cooled.",
                "Peel the eggs and make 2 or 3 shallow slits on each one with a knife, so the masala gets inside. Set aside.",
            ]),
            ("Make the masala", [
                "Heat {2 tbsp ghee} in a wide pan on medium heat. Add {1 tsp cumin seeds} and the bay leaf, and let the cumin sizzle for about 30 seconds.",
                "Add {2 medium onions} and cook for 8 to 10 minutes, stirring every minute or so, until they are deep golden. Don't rush this: browned onions are where the flavour comes from.",
                "Add {1 tbsp ginger-garlic paste} and the green chillies. Stir for 1 minute, until the raw garlic smell is gone.",
                "Add {2 medium tomatoes}, cover the pan and cook for 4 to 5 minutes until soft. Remove the lid and mash them into the onions with the back of the spoon.",
                "Add {½ tsp turmeric}, {1½ tsp coriander powder}, {1 tsp Kashmiri chilli powder} and {1 tsp salt}. Cook for 4 to 5 minutes, stirring, until the masala thickens and the ghee shines at the edges. Add a splash of water if it starts to stick.",
            ]),
            ("Simmer the eggs", [
                "Pour in {1 cup hot water}, stir and bring to a gentle simmer. Cook for 3 minutes.",
                "For kids, spoon out their portion of gravy now, before it gets any spicier, and add a chopped egg to it.",
                "Add the eggs and simmer for 5 minutes on low heat, spooning the gravy over them so they soak it up.",
            ]),
            ("Finish and serve", [
                "Stir in {½ tsp garam masala} and {½ tsp kasuri methi}, crushed between your palms.",
                "Turn off the heat and top with {2 tbsp chopped coriander}. Serve hot with rice or roti.",
            ]),
        ],
    },
}
