# Content for the site. Add a recipe or post here, then run: python3 _tools/build.py
# Recipe fields: slug, title, summary, prep (min), cook (min), servings, ingredients [..], steps [..],
#   story [paragraphs], reel (Instagram URL), image (/images/x.jpg), date (YYYY-MM-DD), affiliate (bool)
# Post fields: slug, title, summary, date (YYYY-MM-DD), date_label, read, image, blocks [(kind, value, ...)]
#   kinds: ("p", html) ("h", text) ("quote", text) ("yt", video_id, credit_html) ("img", src, alt) ("ask", title, html)
# Only Aanchal's own, approved content goes here.
RECIPES = [
    {
        "slug": "weeknight-moong-dal-tadka", "title": "30-minute moong dal tadka", "cat": "Weeknight dinners",
        "summary": "The dal I make when it's 6pm, everyone is hungry and I have nothing planned. Yellow moong cooks fast and needs no soaking.",
        "prep": 5, "cook": 25, "servings": 4, "date": "2026-11-24", "colour": "#E8B23A",
        "story": ["If there's one recipe every working mom should have memorised, it's a fast dal. Yellow moong is the hero here: it cooks in about 20 minutes on the stove (or 3 whistles in a pressure cooker), and it's gentle enough for little ones too.",
                  "I take a small bowl out for my toddler before the tadka goes in, then add the chilli for the grown-ups."],
        "ingredients": ["1 cup yellow moong dal, rinsed well", "3½ cups water", "½ tsp turmeric", "1 tsp salt (adjust)", "1 tbsp ghee or oil", "1 tsp cumin seeds", "Pinch of hing (asafoetida)", "4 garlic cloves, sliced", "1 small onion, finely chopped", "1 tomato, chopped", "1–2 dried red chillies (optional)", "½ tsp Kashmiri chilli powder", "Handful of chopped coriander", "Squeeze of lemon"],
        "steps": ["Add the rinsed dal, water, turmeric and salt to a pot. Bring to a boil, skim the foam, then simmer partly covered for 20–25 minutes until soft (or pressure cook for 3 whistles).", "Whisk the cooked dal lightly so it turns creamy. Add a splash of hot water if it's too thick.", "For the tadka, heat ghee in a small pan. Add cumin and hing, and let the cumin sizzle.", "Add garlic and fry until just golden, then the onion until soft. Add tomato and cook for 3–4 minutes until it breaks down.", "Turn off the heat, stir in the red chillies and chilli powder, and pour the tadka over the dal.", "Finish with coriander and lemon. Serve with rice or roti."],
    },
    {
        "slug": "one-pot-vegetable-khichdi-toddler", "title": "One-pot vegetable khichdi (toddler-approved)", "cat": "Toddler meals",
        "summary": "Rice, dal and whatever vegetables are in the fridge, all in one pot. Soft enough for toddlers, cosy enough for the whole family.",
        "prep": 10, "cook": 25, "servings": 4, "date": "2026-11-24", "colour": "#C9A227",
        "story": ["Khichdi is the original comfort food in so many Indian homes, and it's one of the easiest ways to get vegetables into a toddler. Everything goes in one pot, so there's only one pot to wash.",
                  "Keep the spices mild for little ones and add pickle or a spicier tadka on the side for adults."],
        "ingredients": ["½ cup rice (any short or basmati)", "½ cup yellow moong dal", "1 tbsp ghee", "1 tsp cumin seeds", "Pinch of hing", "1 tsp grated ginger", "1½ cups chopped vegetables (carrot, peas, beans, pumpkin, spinach)", "½ tsp turmeric", "1 tsp salt (less for toddlers)", "4–5 cups water"],
        "steps": ["Rinse the rice and dal together until the water runs clear. Soak for 10 minutes if you have time.", "Heat ghee in a pressure cooker or heavy pot. Add cumin, hing and ginger and stir for 30 seconds.", "Add the vegetables and stir for 2 minutes.", "Add the drained rice and dal, turmeric, salt and water.", "Pressure cook for 4 whistles, or simmer covered for 25–30 minutes, stirring now and then, until very soft.", "Mash lightly with the back of a spoon. Add hot water for a looser texture. Top with a little ghee before serving."],
    },
    {
        "slug": "easy-chana-masala-instant-pot", "title": "Easy chana masala (stovetop or Instant Pot)", "cat": "Weeknight dinners",
        "summary": "A make-ahead favourite that tastes even better the next day. Canned chickpeas make it a true weeknight dinner.",
        "prep": 10, "cook": 30, "servings": 4, "date": "2026-11-24", "colour": "#B5651D",
        "story": ["Chana masala is my favourite kind of recipe for a busy week: make a big pot on Sunday and you've got lunches sorted. Using canned chickpeas cuts the time right down.",
                  "Pack leftovers with rice or a roti for an easy work lunch."],
        "ingredients": ["2 cans (540 ml each) chickpeas, drained and rinsed", "2 tbsp oil", "1 tsp cumin seeds", "1 large onion, finely chopped", "1 tbsp ginger-garlic paste", "2 tomatoes, puréed", "1 tsp coriander powder", "½ tsp turmeric", "1 tsp Kashmiri chilli powder", "1½ tsp chana masala or garam masala", "1 tsp salt", "1 cup water", "1 tsp amchur (dry mango powder) or lemon juice", "Coriander and sliced onion to serve"],
        "steps": ["Heat oil in a pot (or Instant Pot on Sauté). Add cumin and let it sizzle.", "Add onion and cook for 8–10 minutes until golden. This is where the flavour comes from, so don't rush it.", "Add ginger-garlic paste and cook for 1 minute, then the tomato purée and dry spices. Cook until the oil separates, about 5 minutes.", "Add chickpeas, salt and water. Simmer for 15 minutes, mashing a few chickpeas to thicken the gravy (or pressure cook for 5 minutes).", "Stir in amchur or lemon. Serve topped with coriander and onion."],
    },
    {
        "slug": "dry-aloo-gobi-sabzi", "image": 'https://commons.wikimedia.org/wiki/Special:FilePath/Aloo_gobi.jpg?width=1200', "credit": 'Photo: <a href="https://commons.wikimedia.org/wiki/File:Aloo_gobi.jpg" rel="noopener">Paul Goyette</a>, <a href="https://creativecommons.org/licenses/by-sa/2.0/" rel="noopener license">CC BY-SA 2.0</a>, via Wikimedia Commons', "title": "Dry aloo gobi sabzi", "cat": "Weeknight dinners",
        "summary": "Potato and cauliflower with simple spices. Goes with roti, dal-rice, or straight into a lunchbox.",
        "prep": 10, "cook": 25, "servings": 4, "date": "2026-11-24", "colour": "#D4A017",
        "story": ["Aloo gobi is one of those sabzis that works with everything. The trick is to let the cauliflower get a little colour before covering the pan, so it doesn't go mushy.",
                  "Cut the pieces small and it doubles as finger food for toddlers."],
        "ingredients": ["1 medium cauliflower, cut into small florets", "2 medium potatoes, cubed", "2 tbsp oil", "1 tsp cumin seeds", "1 green chilli, slit (optional)", "1 tsp grated ginger", "½ tsp turmeric", "1 tsp coriander powder", "½ tsp chilli powder", "1 tsp salt", "½ tsp garam masala", "Coriander to finish"],
        "steps": ["Heat oil in a wide pan. Add cumin, green chilli and ginger.", "Add potatoes and cook for 5 minutes, stirring.", "Add cauliflower, turmeric, coriander powder, chilli powder and salt. Toss well.", "Cook uncovered on medium-high for 5 minutes for a little colour, then cover and cook on low for 12–15 minutes, stirring once or twice, until tender.", "Sprinkle garam masala and coriander. Serve hot."],
    },
    {
        "slug": "paneer-bhurji-lunchbox-wrap", "image": 'https://commons.wikimedia.org/wiki/Special:FilePath/Homemade_Paneer_Bhurji.jpg?width=1200', "credit": 'Photo: <a href="https://commons.wikimedia.org/wiki/File:Homemade_Paneer_Bhurji.jpg" rel="noopener">Maskaravivek</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/" rel="noopener license">CC BY-SA 4.0</a>, via Wikimedia Commons', "title": "Paneer bhurji lunchbox wraps", "cat": "Lunchbox",
        "summary": "Scrambled spiced paneer rolled into a roti. Ready in 15 minutes and travels well in a lunchbox.",
        "prep": 5, "cook": 10, "servings": 3, "date": "2026-11-24", "colour": "#E07A5F",
        "story": ["This is a protein-packed lunch that comes together faster than you can find the car keys. Leftover rotis work perfectly.",
                  "For toddlers, skip the green chilli and cut the wrap into small pinwheels."],
        "ingredients": ["200 g paneer, crumbled", "1 tbsp oil or butter", "½ tsp cumin seeds", "1 small onion, finely chopped", "1 small tomato, finely chopped", "¼ cup finely chopped capsicum (bell pepper)", "¼ tsp turmeric", "½ tsp chilli powder", "½ tsp salt", "¼ tsp garam masala", "Coriander, chopped", "3 rotis or tortillas", "Green chutney or ketchup (optional)"],
        "steps": ["Heat oil in a pan. Add cumin, then onion, and cook for 3 minutes.", "Add tomato and capsicum and cook until soft.", "Add turmeric, chilli powder and salt, then the crumbled paneer. Stir for 2–3 minutes. Don't overcook or the paneer gets rubbery.", "Finish with garam masala and coriander.", "Warm the rotis, spread a little chutney, add the bhurji and roll up tightly. Wrap in foil for the lunchbox."],
    },
    {'slug': 'vegetable-upma-breakfast',
     'title': 'Vegetable upma recipe (sooji upma) for toddlers and busy mornings',
     'cat': 'Breakfast',
     'summary': 'How to make soft vegetable upma from semolina (sooji or rava) in about 25 minutes: roast the rava, add it slowly to boiling water, and keep it mild and soft for toddlers.',
     'prep': 10,
     'cook': 15,
     'servings': 4,
     'date': '2026-11-24',
     'colour': '#81B29A',
     'story': ['Upma is a savoury South Indian breakfast of roasted semolina (sooji or rava) cooked in water with a tempering of mustard seeds, curry leaves, onion and vegetables. The two '
               'things that make it soft and lump-free are roasting the rava first and pouring it slowly into water that is already boiling.',
               'It is also an easy, soft food to share with a toddler: there is no chilli in this version, the texture is like a thick porridge, and their portion can be loosened with a little '
               'hot water. Semolina is made from wheat, so it is not suitable for anyone with a wheat allergy or celiac disease.'],
     'ingredients': ['1½ cups fine semolina (sooji / rava)',
                     '2 tbsp ghee, for the tempering',
                     '1 tsp mustard seeds',
                     '1 tsp urad dal',
                     '10 to 12 curry leaves',
                     '1 medium onion, finely chopped',
                     '1 tsp ginger, finely grated',
                     '¾ cup mixed vegetables (peas, carrot, beans), finely chopped',
                     '4 cups water',
                     '1 tsp salt',
                     '1 tbsp ghee, to finish',
                     '1 tbsp lemon juice',
                     '2 tbsp chopped coriander'],
     'steps': ['Dry-roast the semolina on medium-low until it smells nutty but is still pale, then set it aside.',
               'Fry mustard seeds, urad dal and curry leaves in ghee, then cook the onion, ginger and vegetables.',
               'Add boiling water and salt, then pour in the roasted rava slowly while stirring.',
               'Cover and cook on low for 2 to 3 minutes, then finish with ghee, lemon and coriander.',
               "Spoon out the kids' portion, pick out the curry leaves and loosen it with a little hot water."],
     'updated': '2026-12-06T06:30:00-07:00',
     'updated_label': 'December 6, 2026'},
    {
        "slug": "mini-besan-chilla-toddler-finger-food", "image": 'https://commons.wikimedia.org/wiki/Special:FilePath/Besan_chilla.jpg?width=1200', "credit": 'Photo: <a href="https://commons.wikimedia.org/wiki/File:Besan_chilla.jpg" rel="noopener">Patelaahil</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/" rel="noopener license">CC BY-SA 4.0</a>, via Wikimedia Commons', "title": "Mini besan chillas (toddler finger food)", "cat": "Toddler meals",
        "summary": "Small savoury chickpea-flour pancakes with grated veg. Soft, easy to hold, and great for little hands.",
        "prep": 5, "cook": 15, "servings": 3, "date": "2026-11-24", "colour": "#F2CC8F",
        "story": ["Besan chillas are a breakfast staple in many North Indian homes. Make them small and they become the perfect finger food for toddlers learning to feed themselves.",
                  "Grate in whatever vegetables you have: carrot, zucchini and spinach all work."],
        "ingredients": ["1 cup besan (chickpea flour)", "¾ cup water (approx.)", "¼ cup grated carrot", "¼ cup finely chopped spinach", "2 tbsp finely chopped onion (optional)", "¼ tsp turmeric", "¼ tsp ajwain (carom seeds)", "Pinch of salt", "Oil or ghee for the pan"],
        "steps": ["Whisk the besan with water to a smooth pouring batter, like pancake batter.", "Stir in the vegetables, turmeric, ajwain and salt. Rest for 5 minutes.", "Heat a non-stick pan and brush with a little oil.", "Pour small spoonfuls of batter (about 3 inches across) and cook for 2 minutes until the edges lift.", "Flip and cook another 1–2 minutes until golden. Serve warm with yogurt."],
    },
    {'slug': 'sunday-rajma-chawal',
     'title': 'Sunday rajma chawal: rajma recipe for toddlers and the whole family',
     'cat': 'Weekend',
     'summary': "Soft kidney beans slow-simmered in a ghee, onion and fresh tomato gravy, served over rice. The Sunday comfort meal, with the chilli added after the kids' bowl is served.",
     'prep': 15,
     'cook': 60,
     'servings': 4,
     'date': '2026-11-24',
     'colour': '#9B2226',
     'source': 'researched',
     'image': 'https://commons.wikimedia.org/wiki/Special:FilePath/Rajma,_kidney_beans,_served_with_chawal,_rice.jpg?width=1200',
     'credit': 'Photo: <a href="https://commons.wikimedia.org/wiki/File:Rajma,_kidney_beans,_served_with_chawal,_rice.jpg" rel="noopener">rovingI</a>, <a '
               'href="https://creativecommons.org/licenses/by/2.0/" rel="noopener license">CC BY 2.0</a>, via Wikimedia Commons',
     'story': ['Sunday rajma chawal is red kidney beans (rajma) soaked overnight, cooked until they melt in the mouth, then simmered in a thick onion and tomato gravy and served over rice (chawal). '
               'It is the Sunday lunch of many Punjabi and North Indian homes because most of the cooking time is hands-off, and it tastes even better the next day.',
               'What we learned from the top versions: <a href="https://www.vegrecipesofindia.com/rajma-masala-recipe-restaurant-style/" rel="noopener">Veg Recipes of India</a> (Dassana) soaks the '
               'beans for 8 to 9 hours, pressure cooks them until completely soft, and thickens the gravy by mashing a few beans. Her answer to the most common problem, beans that will not soften, '
               'is that old beans or a short soak are usually to blame, and that beans cooked with tomato from the start can stay firm, so cook them in plain water first. '
               '<a href="https://www.cookwithmanali.com/rajma-masala/" rel="noopener">Cook With Manali</a> soaks overnight, cooks the onion for 7 to 8 minutes so the gravy has no raw onion taste, '
               'cooks the tomatoes for about 15 minutes before the beans go in, and simmers for 20 to 30 minutes. Both say rajma freezes well.',
               'Kidney beans need proper cooking. <a href="https://www.canada.ca/en/health-canada/services/food-nutrition/food-safety/chemical-contaminants/natural-toxins/lectins-legumes.html" '
               'rel="noopener">Health Canada</a> advises soaking dry red kidney beans for at least 5 hours, throwing out the soaking water, and cooking them at a vigorous boil for at least 10 minutes. '
               'It also says not to use a slow cooker for dry red kidney beans, because it does not get hot enough. The method below follows that.',
               "For a toddler, rajma is soft, mild and easy to share from the family pot. The chilli goes into the grown-ups' rajma only, after the kids' bowl is spooned out. "
               '<a href="https://www.healthlinkbc.ca/healthlinkbc-files/preventing-choking-babies-and-young-children-child-care-providers" rel="noopener">HealthLinkBC</a> advises offering young '
               "children food in textures that are safe for them and always supervising them while they eat, so the kids' beans are cooked very soft and mashed lightly with a fork. "
               'HealthLinkBC also suggests giving children ages 1 to 3 '
               '<a href="https://www.healthlinkbc.ca/healthlinkbc-files/meal-and-snack-ideas-your-1-3-year-old-child" rel="noopener">the same foods the family eats</a>, with little or no added salt, '
               'so the salt is kept modest. It is one of the dinners in our <a href="/blog/vegetarian-indian-dinners-kids-enjoy-week-plan/">vegetarian Indian dinners kids enjoy</a> week plan.'],
     'ingredients': ['1 cup dried rajma (red kidney beans)',
                     '4 cups water, for cooking the beans',
                     '3 tbsp ghee',
                     '1 bay leaf',
                     '1 tsp cumin seeds',
                     '2 medium onions, finely chopped',
                     '1 tsp ginger, finely grated',
                     '4 cloves garlic, finely grated',
                     '3 medium tomatoes, puréed',
                     '½ tsp turmeric',
                     '1½ tsp coriander powder',
                     '1 tsp salt',
                     '1½ cups hot water, for the gravy',
                     '½ tsp garam masala',
                     '1 tsp kasuri methi (dried fenugreek leaves), crushed (optional)',
                     '½ tsp Kashmiri chilli powder, for the grown-ups',
                     '1 green chilli, slit, for the grown-ups (optional)',
                     '2 tbsp chopped coriander',
                     'Steamed basmati rice, to serve'],
     'steps': ['Soak the rajma for at least 8 hours, then drain and throw out the soaking water.',
               'Pressure cook the beans in fresh water until they mash easily between your fingers.',
               'Cook the onions in ghee until deep golden, then ginger, garlic, tomato and ground spices until thick.',
               'Simmer the beans in the masala for 20 minutes, mashing a few to thicken the gravy.',
               "Spoon out the kids' portion, then add chilli to the grown-ups' rajma and serve over rice."],
     'updated': '2026-12-14T09:30:00-07:00',
     'updated_label': 'December 14, 2026'},
    {'slug': 'kanda-poha-15-minute-breakfast',
     'title': '15-minute kanda poha',
     'cat': 'Breakfast',
     'summary': "Flattened rice with onion, peanuts, turmeric and lemon. A light Maharashtrian breakfast that's soft enough for toddlers and fast enough for a workday.",
     'prep': 5,
     'cook': 10,
     'servings': 3,
     'date': '2026-11-25',
     'colour': '#E9C46A',
     'story': ["Poha is the breakfast I reach for when I want something warm but don't have time for anything that needs a pressure cooker. The flattened rice only needs a quick rinse, and the whole "
               'thing is done in one pan.',
               'For my toddler I skip the green chilli and keep the peanuts out of his bowl, then add extra lemon and sev to mine.'],
     'ingredients': ['2 cups thick poha (flattened rice)',
                     '1 tbsp oil',
                     '½ tsp mustard seeds',
                     '½ tsp cumin seeds',
                     '8 to 10 curry leaves',
                     '2 tbsp raw peanuts',
                     '1 medium onion, finely chopped',
                     '1 green chilli, finely chopped (optional)',
                     '¼ tsp turmeric',
                     '¾ tsp salt (adjust)',
                     '1 tsp sugar (optional)',
                     '¼ cup green peas (frozen is fine)',
                     '1 tbsp lemon juice',
                     '2 tbsp chopped coriander',
                     'Sev or grated coconut to serve (optional)'],
     'steps': ['Put the poha in a strainer and rinse under running water for 15 to 20 seconds, tossing with your fingers, until just soft. Drain well and let it sit for 5 minutes.',
               'Sprinkle the turmeric, salt and sugar over the damp poha and toss gently so every flake is coated.',
               'Heat oil in a wide pan. Add the peanuts and fry for 2 minutes until they crackle and darken slightly. Lift them out and set aside.',
               'In the same oil, add mustard seeds. When they pop, add cumin, curry leaves and green chilli.',
               'Add the onion and cook for 3 to 4 minutes until soft and translucent. Add the peas and cook for 1 minute.',
               'Add the seasoned poha and the peanuts. Toss gently on low heat for 2 to 3 minutes, then cover for 1 minute to steam.',
               'Turn off the heat, squeeze in the lemon and add coriander. Serve warm with sev or coconut on top.']},
    {'slug': 'south-indian-lemon-rice-lunchbox',
     'title': 'South Indian lemon rice (lunchbox favourite)',
     'cat': 'Lunchbox',
     'summary': "Leftover rice tossed with a mustard, curry leaf and peanut tempering and plenty of lemon. Tastes great at room temperature, so it's perfect for lunchboxes.",
     'prep': 5,
     'cook': 10,
     'servings': 3,
     'date': '2026-11-25',
     'colour': '#F4D35E',
     'story': ["Lemon rice is my answer to the bowl of leftover rice sitting in the fridge. Ten minutes, one pan, and it's a lunch that doesn't need a microwave at work.",
               'Cold, day-old rice works better than freshly cooked rice here, because the grains stay separate instead of turning mushy.'],
     'ingredients': ['3 cups cooked rice, cooled (day-old is best)',
                     '2 tbsp oil (sesame or any neutral oil)',
                     '1 tsp mustard seeds',
                     '1 tsp chana dal (optional)',
                     '1 tsp urad dal (optional)',
                     '2 tbsp raw peanuts or cashews',
                     '1 to 2 dried red chillies, broken',
                     '10 curry leaves',
                     'Pinch of hing (asafoetida)',
                     '1 tsp grated ginger',
                     '½ tsp turmeric',
                     '1 tsp salt (adjust)',
                     '3 tbsp lemon juice (about 1 large lemon)',
                     '2 tbsp chopped coriander'],
     'steps': ['Fluff the cooled rice with a fork so the grains separate. Sprinkle the salt over it.',
               'Heat oil in a wide pan. Add peanuts and fry for 2 minutes until golden, then add mustard seeds and let them pop.',
               'Add chana dal and urad dal and stir until light golden. Add red chillies, curry leaves, hing and ginger and stir for 20 seconds.',
               'Turn the heat to low and add the turmeric, then immediately add the rice.',
               'Toss gently for 2 to 3 minutes until the rice is evenly yellow and heated through.',
               'Turn off the heat, then add the lemon juice and coriander and toss again. Taste and add more salt or lemon if needed.']},
 {'slug': 'south-indian-curd-rice-toddler-lunchbox',
  'title': 'South Indian curd rice (thayir sadam)',
  'cat': 'Lunchbox',
  'summary': 'Soft rice mixed with yogurt and finished with a mustard seed and curry leaf tempering. Cooling, mild and ready in 15 minutes, for toddlers and grown-ups alike.',
  'prep': 5,
  'cook': 10,
  'servings': 3,
  'date': '2026-11-26',
  'colour': '#EDE6D6',
  'story': ["Curd rice is the comfort food of so many South Indian homes, and it's one of the easiest meals I know to make from leftover rice. It's mild, it's soft, and it doesn't need reheating, "
            'which makes it a good lunchbox option.',
            'For a toddler, I mash the rice a little more and keep the tempering very simple. The grown-up bowls get green chilli, ginger and a spoon of pickle on the side.'],
  'ingredients': ['2 cups cooked rice (leftover is fine)',
                  '¼ cup milk, warm',
                  '1 cup plain yogurt (curd), not sour',
                  '½ tsp salt (adjust)',
                  '1 tbsp oil or ghee',
                  '½ tsp mustard seeds',
                  '½ tsp urad dal (optional)',
                  '8 to 10 curry leaves',
                  'Pinch of hing (asafoetida)',
                  '½ tsp grated ginger',
                  '1 green chilli, finely chopped (optional)',
                  '1 dried red chilli (optional)',
                  '2 tbsp grated carrot or cucumber (optional)',
                  '2 tbsp pomegranate seeds (optional)',
                  '1 tbsp chopped coriander'],
  'steps': ['If the rice is cold from the fridge, sprinkle 2 tbsp water over it and warm it for a minute so it softens. Mash it lightly with the back of a spoon.',
            'Let the rice cool to room temperature, then mix in the warm milk. This keeps it creamy and stops it turning sour later.',
            'Add the yogurt and salt and mix well. It should be soft and loose. Add a little more milk or yogurt if it looks dry.',
            'Heat oil or ghee in a small pan. Add mustard seeds and let them pop, then add urad dal and stir until light golden.',
            'Add curry leaves, hing, ginger, green chilli and red chilli. Stir for 20 seconds and turn off the heat.',
            'Pour the tempering over the rice and mix. Stir in the carrot or cucumber, top with pomegranate and coriander, and serve at room temperature or slightly chilled.']},
 {'slug': 'one-pot-vegetable-pulao-weeknight',
  'title': 'One-pot vegetable pulao (30 minutes)',
  'cat': 'Weeknight dinners',
  'summary': 'Basmati rice cooked with whole spices, carrots, peas and beans in one pot. Mild enough for kids, and lovely with raita or a bowl of dal.',
  'prep': 10,
  'cook': 20,
  'servings': 4,
  'date': '2026-11-26',
  'colour': '#C8A96E',
  'story': ['Vegetable pulao is what I make when I want rice that feels a little special without much extra work. Everything goes into one pot, the whole spices do most of the flavouring, and frozen '
            'vegetables are completely fine.',
            'Serve it with plain yogurt or raita for the kids, and with dal or a quick curry if you want a bigger meal. Cubes of paneer stirred in at the end make it more filling.'],
  'ingredients': ['1½ cups basmati rice',
                  '2 tbsp ghee or oil',
                  '1 tsp cumin seeds',
                  '1 bay leaf',
                  '4 cloves',
                  '3 green cardamom pods',
                  '1 small cinnamon stick',
                  '1 medium onion, thinly sliced',
                  '1 tsp ginger-garlic paste',
                  '1 green chilli, slit (optional)',
                  '1½ cups mixed vegetables (carrot, peas, green beans, corn)',
                  '½ tsp garam masala',
                  '1¼ tsp salt (adjust)',
                  '2¼ cups water',
                  '100 g paneer, cubed (optional)',
                  '2 tbsp chopped coriander and mint'],
  'steps': ['Rinse the rice 3 or 4 times until the water runs mostly clear. Soak it in fresh water for 15 to 20 minutes, then drain.',
            'Heat ghee in a heavy pot. Add cumin, bay leaf, cloves, cardamom and cinnamon and stir for 30 seconds until fragrant.',
            'Add the onion and cook for 5 to 6 minutes until light golden. Add ginger-garlic paste and green chilli and stir for 1 minute.',
            'Add the vegetables, garam masala and salt and stir for 2 minutes.',
            'Add the drained rice and stir gently for 1 minute so the grains are coated. Pour in the water and bring to a boil.',
            'Cover tightly, turn the heat to low and cook for 12 to 15 minutes until the water is absorbed and the rice is tender. Turn off the heat and rest, covered, for 5 minutes.',
            'Fluff with a fork, fold in the paneer if using, and finish with coriander and mint. Remove the whole spices before serving to little ones.']},
 {'slug': 'egg-curry-recipe-indian-weeknight',
  'title': 'Easy Indian egg curry (anda curry)',
  'cat': 'Weeknight dinners',
  'summary': 'Boiled eggs simmered in a simple onion-tomato masala. A 35-minute Indian egg curry recipe that goes with rice or roti, with a milder version for kids.',
  'prep': 10,
  'cook': 25,
  'servings': 4,
  'date': '2026-11-26',
  'colour': '#C1440E',
  'story': ["Egg curry is the dinner for nights when the fridge looks empty but there's a carton of eggs. The masala is the same onion-tomato base used in a lot of North Indian curries, and the eggs "
            'only need boiling.',
            'For kids, take out a portion of the masala before adding the chilli, and chop their egg into small pieces. Grown-ups get the slit green chillies and a squeeze of lemon.'],
  'ingredients': ['6 eggs',
                  '2 tbsp oil',
                  '1 tsp cumin seeds',
                  '1 bay leaf (optional)',
                  '2 medium onions, finely chopped',
                  '1 tbsp ginger-garlic paste',
                  '1 to 2 green chillies, slit (optional)',
                  '2 medium tomatoes, puréed',
                  '½ tsp turmeric',
                  '1½ tsp coriander powder',
                  '1 tsp Kashmiri chilli powder',
                  '½ tsp garam masala',
                  '1 tsp salt (adjust)',
                  '1 cup hot water',
                  '½ tsp kasuri methi (optional)',
                  '2 tbsp chopped coriander'],
  'steps': ['Put the eggs in a pot, cover with cold water and bring to a boil. Boil for 10 minutes, then move them to cold water. Peel and make 2 or 3 shallow slits on each egg so the masala soaks '
            'in.',
            'Heat oil in a pan. Add cumin and the bay leaf and let the cumin sizzle.',
            'Add the onions and cook for 8 to 10 minutes on medium heat until golden. Add ginger-garlic paste and green chilli and stir for 1 minute.',
            'Add the tomato purée, turmeric, coriander powder, chilli powder and salt. Cook for 5 to 6 minutes, stirring, until the oil starts to separate.',
            'Pour in the hot water and simmer for 3 minutes. Add the eggs and simmer for 5 more minutes, spooning the gravy over them.',
            'Stir in the garam masala and crushed kasuri methi. Finish with coriander and serve with rice or roti.']},
 {'slug': 'south-indian-sambar-recipe-vegetable',
  'title': 'South Indian vegetable sambar',
  'cat': 'Weeknight dinners',
  'summary': 'An easy South Indian sambar recipe: toor dal, vegetables, tamarind and sambar powder with a curry leaf tempering. For rice, idli or dosa.',
  'prep': 10,
  'cook': 30,
  'servings': 4,
  'date': '2026-11-26',
  'colour': '#D98E04',
  'story': ['Sambar is the everyday lentil and vegetable stew of South Indian homes. It looks like a long recipe, but most of the work is the pressure cooker cooking the dal while you chop the '
            'vegetables.',
            'A store-bought sambar powder keeps this weeknight-friendly. For little ones, keep the red chillies out of the tempering and serve the sambar mixed with rice and a little ghee.'],
  'ingredients': ['¾ cup toor dal (split pigeon peas), rinsed',
                  '2½ cups water for the dal',
                  '½ tsp turmeric',
                  'Small lemon-sized ball of tamarind, or 1 tsp tamarind paste',
                  '2 cups mixed vegetables (drumstick, carrot, pumpkin, okra, brinjal, pearl onions)',
                  '1 tomato, chopped',
                  '2 tbsp sambar powder',
                  '1¼ tsp salt (adjust)',
                  '1 tsp jaggery or sugar (optional)',
                  '1½ cups water for the vegetables',
                  '1 tbsp oil or ghee',
                  '1 tsp mustard seeds',
                  '¼ tsp fenugreek seeds (methi)',
                  '1 to 2 dried red chillies',
                  '10 curry leaves',
                  'Pinch of hing (asafoetida)',
                  '2 tbsp chopped coriander'],
  'steps': ['Pressure cook the toor dal with 2½ cups water and the turmeric for 4 to 5 whistles until completely soft (or simmer for 40 minutes). Mash it until smooth.',
            'Soak the tamarind in ½ cup hot water for 10 minutes, squeeze and strain the juice. Skip this if using tamarind paste.',
            'In a pot, cook the vegetables and tomato with 1½ cups water and the salt for 8 to 10 minutes until just tender.',
            'Add the tamarind water and sambar powder and simmer for 5 minutes, until the raw smell of the tamarind goes.',
            'Stir in the mashed dal and jaggery. Add hot water if it is too thick. Simmer for 5 minutes.',
            'For the tempering, heat oil in a small pan. Add mustard seeds and let them pop, then fenugreek, red chillies, curry leaves and hing. Pour over the sambar, add coriander and serve.'],
  'image': 'https://commons.wikimedia.org/wiki/Special:FilePath/Vegetable_Sambar.jpg?width=1200',
  'credit': 'Photo: <a href="https://commons.wikimedia.org/wiki/File:Vegetable_Sambar.jpg" rel="noopener">Sannidhishetty</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/" rel="noopener '
            'license">CC BY-SA 4.0</a>, via Wikimedia Commons'},
 {'slug': 'matar-paneer-recipe-punjabi-style',
 'image': 'https://commons.wikimedia.org/wiki/Special:FilePath/Matar_Panir_mit_Chapati_-_Mutter_Paneer_with_chapati.jpg?width=1200',
 'credit': 'Photo: <a href="https://commons.wikimedia.org/wiki/File:Matar_Panir_mit_Chapati_-_Mutter_Paneer_with_chapati.jpg" rel="noopener">Sonja Pauen (Stanhopea)</a>, <a '
           'href="https://creativecommons.org/licenses/by-sa/3.0/" rel="noopener license">CC BY-SA 3.0</a>, via Wikimedia Commons',
 'title': 'Matar paneer recipe, Punjabi style: mild for toddlers',
 'cat': 'Weeknight dinners',
 'summary': "Soft paneer and green peas in a smooth ghee, onion, tomato and cashew gravy. Punjabi-style matar paneer in 45 minutes, with the kids' bowl served before the chilli goes in.",
 'prep': 15,
 'cook': 30,
 'servings': 4,
 'date': '2026-11-27',
 'colour': '#D2691E',
 'source': 'researched',
 'story': ['Matar paneer is soft paneer cubes and green peas simmered in a spiced onion and tomato gravy. To make it Punjabi style, cook the onion, tomato and a few cashews in ghee, blend them '
           'smooth, fry that paste with the spices until the ghee shines at the edges, then simmer the peas in it and add the paneer for the last 2 minutes only.',
           'What we learned from the top versions: the three popular recipes we read all blend the gravy. <a href="https://www.vegrecipesofindia.com/matar-paneer/" rel="noopener">Veg Recipes of '
           'India</a> (Dassana Amit) grinds raw onion, tomato, cashews and whole spices into a paste and fries it for 10 to 12 minutes until it looks glossy. <a '
           'href="https://www.indianhealthyrecipes.com/matar-paneer-mutter-masala/" rel="noopener">Indian Healthy Recipes</a> (Swasthi) cooks the onion, tomato and cashews first, then blends them, '
           'and simmers the peas in the gravy for 10 to 12 minutes. <a href="https://www.cookwithmanali.com/matar-paneer/" rel="noopener">Cook With Manali</a> also cooks then blends, and soaks '
           'store-bought paneer in warm water for 20 minutes. All three agree on one thing: paneer goes in at the end and only simmers for a minute or two, because longer cooking makes it rubbery. '
           'This version uses fresh tomatoes only.',
           'In the reader comments on those pages (more than 100 on Veg Recipes of India alone), the same questions came up again and again: how to make it without cashews, without onion and garlic, '
           'or ahead of time for a party, and why the gravy can taste sour or the cream can split. The answers are in the FAQs below. On Cook With Manali, one reader wrote that the mild version was '
           'a hit with her child.',
           "For a toddler, matar paneer is soft and easy to share from the family pot. The chilli goes into the grown-ups' curry only, after the kids' bowl is spooned out. <a "
           'href="https://www.healthlinkbc.ca/healthlinkbc-files/preventing-choking-babies-and-young-children-child-care-providers" rel="noopener">HealthLinkBC</a> advises offering young children '
           "food in textures that are safe for them and always supervising them while they eat, so the kids' paneer is cut small and the peas can be squashed lightly with a fork. HealthLinkBC also "
           'suggests giving children ages 1 to 3 <a href="https://www.healthlinkbc.ca/healthlinkbc-files/meal-and-snack-ideas-your-1-3-year-old-child" rel="noopener">the same foods the family '
           'eats</a>, with little or no added salt, so the salt is kept modest. Serve it with <a href="/recipes/soft-roti-recipe-whole-wheat-chapati/">soft roti</a>, or try our <a '
           'href="/recipes/homemade-paneer-recipe-soft-paneer-toddlers/">homemade paneer</a> for the softest cubes.'],
 'ingredients': ['250 g paneer, cut into ¾-inch cubes',
                 '2 cups hot water, for soaking the paneer',
                 '1 tbsp ghee, for the base',
                 '1 medium onion, roughly chopped',
                 '1 tsp ginger, finely grated',
                 '3 cloves garlic, finely grated',
                 '3 medium tomatoes, roughly chopped',
                 '10 cashews',
                 '2 green cardamom pods (optional)',
                 '2 tbsp ghee, for the curry',
                 '1 bay leaf',
                 '1 tsp cumin seeds',
                 '½ tsp turmeric',
                 '1½ tsp coriander powder',
                 '1 cup green peas (frozen is fine)',
                 '1¼ cups hot water, for the gravy',
                 '¾ tsp salt',
                 '1 tsp kasuri methi (dried fenugreek leaves), crushed',
                 '½ tsp garam masala',
                 '2 tbsp heavy cream (optional)',
                 '½ tsp Kashmiri chilli powder, for the grown-ups',
                 '1 green chilli, slit, for the grown-ups (optional)',
                 '2 tbsp chopped coriander'],
 'steps': ['Soak the paneer cubes in hot water for 15 to 20 minutes so they stay soft.',
           'Cook onion, ginger, garlic, tomato and cashews in ghee until soft, cool, then blend smooth.',
           'Fry the paste with cumin, bay leaf and ground spices in ghee until thick and glossy.',
           'Simmer the peas in the gravy, then add the paneer, kasuri methi and garam masala for 2 minutes.',
           "Spoon out the kids' portion, then add chilli to the grown-ups' matar paneer and serve."],
 'updated': '2026-12-15T22:30:00-07:00',
 'updated_label': 'December 15, 2026'},
 {'slug': 'dal-palak-recipe-spinach-dal',
  'image': 'https://commons.wikimedia.org/wiki/Special:FilePath/Dal_Palak_Spinach_and_lentil_curry_(15914333462).jpg?width=1200',
  'credit': 'Photo: <a href="https://commons.wikimedia.org/wiki/File:Dal_Palak_Spinach_and_lentil_curry_(15914333462).jpg" rel="noopener">Yummy O Yummy</a>, <a '
            'href="https://creativecommons.org/licenses/by/2.0/" rel="noopener license">CC BY 2.0</a>, via Wikimedia Commons',
  'title': 'Dal palak (spinach dal)',
  'cat': 'Weeknight dinners',
  'summary': 'Toor dal cooked with fresh spinach and finished with a garlic and cumin tadka. An easy dal palak recipe for rice or roti, and a simple way to add greens.',
  'prep': 10,
  'cook': 25,
  'servings': 4,
  'date': '2026-11-27',
  'colour': '#6B8E23',
  'story': ["Dal palak is everyday dal with a big handful of spinach stirred in. It's a quiet, comforting dinner, and it's one of the easiest ways I know to get greens onto the table without anyone "
            'making a fuss.',
            "For little ones, chop the spinach finely or blend part of the dal so the leaves disappear. Keep the dried chillies for the grown-ups' tadka."],
  'ingredients': ['¾ cup toor dal (or moong dal), rinsed',
                  '3 cups water',
                  '½ tsp turmeric',
                  '3 packed cups spinach, washed and chopped',
                  '1 tsp salt (adjust)',
                  '1 tbsp ghee or oil',
                  '1 tsp cumin seeds',
                  'Pinch of hing (asafoetida)',
                  '5 garlic cloves, sliced',
                  '1 small onion, finely chopped',
                  '1 tomato, chopped',
                  '1 tsp grated ginger',
                  '1 green chilli, slit (optional)',
                  '½ tsp Kashmiri chilli powder',
                  '1 to 2 dried red chillies (optional)',
                  'Squeeze of lemon'],
  'steps': ['Pressure cook the dal with the water and turmeric for 3 to 4 whistles (or simmer for 30 to 35 minutes) until soft. Whisk it lightly.',
            'Heat ghee in a pot. Add cumin and hing, then half the garlic, and fry until the garlic is light golden.',
            'Add the onion, ginger and green chilli and cook for 3 to 4 minutes. Add the tomato and cook until soft.',
            'Add the spinach and cook for 2 to 3 minutes until it wilts.',
            'Pour in the cooked dal and salt. Add hot water if it is too thick and simmer for 5 minutes.',
            'For the tadka, heat a little ghee in a small pan, fry the rest of the garlic until golden, turn off the heat, add the red chillies and chilli powder and pour over the dal. Finish with '
            'lemon.']},
 {'slug': 'soft-roti-recipe-whole-wheat-chapati',
 'title': 'Soft roti recipe: how to make soft roti with atta (toddler-friendly)',
 'cat': 'Weeknight dinners',
 'summary': 'How to make soft roti with atta: a soft dough, a 20 minute rest, thin even rolling and a hot tawa. Whole wheat chapati with ghee, plus how to serve it to toddlers.',
 'prep': 25,
 'cook': 15,
 'servings': 4,
 'date': '2026-11-28',
 'colour': '#C8913A',
 'story': ["Roti is the thing that turns a pot of dal or sabzi into dinner. It's also one of those recipes that sounds intimidating until you've made it a few times, and then you can make it half "
           'asleep.',
           "This is a plain whole wheat chapati: atta, warm water, a pinch of salt and a little ghee. Small, soft rotis torn into pieces are great for toddlers learning to feed themselves, and they're "
           'easy to roll up with a little dal or ghee for a lunchbox.'],
 'ingredients': ['2 cups whole wheat flour (atta)', '¾ to 1 cup warm water', '½ tsp salt', '1 tsp ghee, for the dough', '¼ cup atta, for dusting', '2 tbsp ghee, for brushing (optional)'],
 'steps': ['Mix the atta and salt in a wide bowl. Add the warm water a little at a time, mixing with your fingers, until it comes together into a soft dough.',
           'Add the oil and knead for 5 to 7 minutes until the dough is smooth and soft, and springs back slowly when pressed.',
           'Cover and rest the dough for at least 15 to 20 minutes. This makes the rotis softer and easier to roll.',
           'Divide the dough into 10 to 12 lemon-sized balls. Dust one ball in flour and roll it into a thin, even circle about 6 to 7 inches wide.',
           'Heat a tawa or flat pan on medium-high. Place the roti on it and cook until small bubbles appear, about 20 to 30 seconds. Flip and cook the other side until light brown spots appear.',
           'Flip again and press the edges gently with a folded cloth, or lift it with tongs over an open flame for a few seconds, until it puffs up. Brush with ghee if you like, and stack in a '
           'cloth-lined container to keep warm.']},
 {'slug': 'moong-dal-chilla-recipe-lunchbox',
 'image': 'https://commons.wikimedia.org/wiki/Special:FilePath/Moonglet_chilla_with_curd_and_hot_tea.jpg?width=1200',
 'credit': 'Photo: <a href="https://commons.wikimedia.org/wiki/File:Moonglet_chilla_with_curd_and_hot_tea.jpg" rel="noopener">RekhaY07</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/" '
           'rel="noopener license">CC BY-SA 4.0</a>, via Wikimedia Commons',
 'title': 'Moong dal chilla recipe (lunchbox-friendly)',
 'cat': 'Lunchbox',
 'summary': 'Savoury moong dal chilla made from soaked yellow lentils, ginger and veggies. A high-protein Indian breakfast that packs well in a lunchbox.',
 'prep': 15,
 'cook': 20,
 'servings': 4,
 'date': '2026-11-28',
 'colour': '#D4A017',
 'story': ['Moong dal chilla is a savoury pancake made from soaked yellow lentils blended into a batter. No flour, no eggs, and it cooks in a couple of minutes per side once the batter is ready.',
           'Soak the dal the night before and you can make these on a busy morning. For little ones, make them small and thick, skip the green chilli, and serve with yogurt. Leftovers roll up nicely '
           'for a lunchbox.'],
 'ingredients': ['1 cup split yellow moong dal, rinsed',
                 '1 inch ginger, roughly chopped',
                 '1 green chilli (optional)',
                 '½ tsp cumin seeds',
                 '¼ tsp turmeric',
                 '¾ tsp salt (adjust)',
                 '¼ to ½ cup water, for blending',
                 '1 small onion, finely chopped',
                 '1 small tomato, finely chopped (optional)',
                 '2 tbsp grated carrot or finely chopped spinach',
                 '2 tbsp chopped coriander',
                 'Pinch of hing (asafoetida)',
                 'Oil or ghee for cooking'],
 'steps': ['Soak the moong dal in plenty of water for 3 to 4 hours, or overnight in the fridge. Drain well.',
           'Blend the dal with ginger, green chilli, cumin, turmeric, salt and just enough water to make a smooth, thick batter, a little thicker than pancake batter.',
           'Stir in the onion, tomato, carrot or spinach, coriander and hing.',
           'Heat a non-stick pan or tawa on medium and brush it with a little oil. Pour a ladle of batter in the centre and spread it gently in circles.',
           'Drizzle a few drops of oil around the edges. Cook for 2 to 3 minutes until the bottom is golden and the top looks set.',
           'Flip and cook the other side for 1 to 2 minutes. Serve hot with green chutney, ketchup or yogurt, or cool and roll up for lunchboxes.']},
 {'slug': 'palak-paneer-recipe-punjabi-style',
 'image': 'https://commons.wikimedia.org/wiki/Special:FilePath/Palak_Paneer_(Cottage_cheese_in_spinach_gravy).jpg?width=1200',
 'credit': 'Photo: <a href="https://commons.wikimedia.org/wiki/File:Palak_Paneer_(Cottage_cheese_in_spinach_gravy).jpg" rel="noopener">DreamyFlutura11</a>, <a '
           'href="https://creativecommons.org/licenses/by-sa/4.0/" rel="noopener license">CC BY-SA 4.0</a>, via Wikimedia Commons',
 'title': 'Palak paneer recipe (Punjabi style)',
 'cat': 'Weeknight dinners',
 'summary': 'Punjabi-style palak paneer: soft paneer cubes in a smooth, garlicky spinach gravy. Ready in about 35 minutes and mild enough to tone down for kids.',
 'prep': 10,
 'cook': 25,
 'servings': 4,
 'date': '2026-11-28',
 'colour': '#4F7A3A',
 'story': ['Palak paneer is one of those restaurant favourites that is so much easier at home than people think. Blanch the spinach, blend it, cook a quick onion-tomato masala and fold in the '
           "paneer. That's it.",
           'This is the Punjabi style: plenty of garlic and ginger, a little kasuri methi and a spoon of cream or butter at the end. For little ones, skip the green chilli and serve it with rice or '
           'soft roti. Leftovers make a great lunchbox wrap.'],
 'ingredients': ['1 large bunch spinach (about 300 g), washed, thick stems removed',
                 '200 g paneer, cut into cubes',
                 '2 tbsp oil or ghee',
                 '1 tsp cumin seeds',
                 '1 medium onion, finely chopped',
                 '4 garlic cloves, finely chopped',
                 '1 inch ginger, grated',
                 '1 green chilli, slit (optional)',
                 '1 medium tomato, finely chopped',
                 '½ tsp turmeric',
                 '1 tsp coriander powder',
                 '½ tsp Kashmiri red chilli powder',
                 '½ tsp garam masala',
                 '1 tsp kasuri methi (dried fenugreek leaves), crushed',
                 '¾ tsp salt (adjust)',
                 '2 tbsp cream or 1 tbsp butter (optional)',
                 '½ cup water, as needed'],
 'steps': ['Bring a pot of water to a boil. Add the spinach and cook for 2 minutes, just until wilted. Drain and plunge into cold water to keep the colour bright.',
           'Squeeze out a little water and blend the spinach (with the green chilli, if using) to a smooth purée.',
           'Heat the oil or ghee in a pan. Add the cumin seeds and let them sizzle, then add the onion and cook until golden, about 6 minutes.',
           'Add the garlic and ginger and cook for 1 minute. Add the tomato, turmeric, coriander powder and chilli powder and cook until the tomato is soft and the oil starts to separate.',
           'Pour in the spinach purée and about ½ cup water. Add the salt and simmer for 4 to 5 minutes, stirring now and then.',
           'Add the paneer, garam masala and kasuri methi. Simmer for 2 to 3 minutes, then stir in the cream or butter. Serve hot with roti, naan or rice.']},
 {'slug': 'indian-rice-pudding-recipe-kheer',
 'image': 'https://commons.wikimedia.org/wiki/Special:FilePath/Rice_Kheer_or_Rice_Pudding.JPG?width=1200',
 'credit': 'Photo: <a href="https://commons.wikimedia.org/wiki/File:Rice_Kheer_or_Rice_Pudding.JPG" rel="noopener">Mdsmds0</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/" '
           'rel="noopener license">CC BY-SA 4.0</a>, via Wikimedia Commons',
 'title': 'Indian rice pudding recipe (easy rice kheer)',
 'cat': 'Weekend',
 'summary': 'Easy Indian rice pudding (rice kheer) made with basmati rice, milk, sugar and cardamom on the stovetop. Creamy, comforting and ready in about 45 minutes.',
 'prep': 5,
 'cook': 40,
 'servings': 6,
 'date': '2026-11-28',
 'colour': '#E8D9B5',
 'story': ['Kheer is the dessert of every Diwali, every puja and every "guests are coming" evening in a lot of South Asian homes. It\'s just rice slowly simmered in milk with sugar and cardamom, but '
           'it tastes like a hug.',
           "You don't need a special occasion. With a heavy pot and a little stirring, it comes together while you clean up after dinner. Serve it warm on a cold evening, or chilled the next day. "
           'For toddlers, go easy on the sugar and skip the whole nuts.'],
 'ingredients': ['¼ cup basmati rice (or any short-grain rice)',
                 '4 cups whole milk',
                 '⅓ to ½ cup sugar (adjust)',
                 '4 green cardamom pods, crushed, or ½ tsp cardamom powder',
                 'Pinch of saffron (optional)',
                 '1 tbsp ghee (optional)',
                 '2 tbsp sliced almonds or pistachios',
                 '1 tbsp raisins (optional)'],
 'steps': ['Rinse the rice 2 or 3 times and soak it in water for 15 minutes while the milk heats. Drain.',
           'Bring the milk to a boil in a heavy-bottomed pot, stirring so it does not catch at the bottom.',
           'Add the drained rice and lower the heat to medium-low. Simmer, stirring every few minutes and scraping the bottom, for 25 to 30 minutes until the rice is very soft and the milk has '
           'thickened.',
           'Stir in the sugar, cardamom and saffron and cook for another 5 minutes. The kheer will thicken more as it cools.',
           'If you like, warm the ghee in a small pan and lightly toast the nuts and raisins, then stir them in, keeping some for the top.',
           'Serve warm, or chill for a few hours. Loosen with a splash of milk if it gets too thick in the fridge.']},
{'slug': 'vegetable-pakora-recipe-crispy',
 'image': 'https://commons.wikimedia.org/wiki/Special:FilePath/Vegetable_Pakora_-_Kolkata_2014-01-27_7527.JPG?width=1200',
 'credit': 'Photo: <a href="https://commons.wikimedia.org/wiki/File:Vegetable_Pakora_-_Kolkata_2014-01-27_7527.JPG" rel="noopener">Biswarup Ganguly</a>, <a '
           'href="https://creativecommons.org/licenses/by/3.0" rel="noopener license">CC BY 3.0</a>, via Wikimedia Commons',
 'title': 'Vegetable pakora recipe (crispy mixed veg pakoras)',
 'cat': 'Weekend',
 'source': 'researched',
 'summary': 'Crispy vegetable pakora with onion, potato, spinach and carrot in a thick besan batter. A researched mixed veg pakora recipe with the fixes for soggy or oily pakoras.',
 'prep': 15,
 'cook': 20,
 'servings': 4,
 'date': '2026-11-29',
 'colour': '#C8892B',
 'story': ['Pakoras are the rainy-evening snack of so many South Asian homes: thin-cut vegetables held together with a spiced gram flour (besan) batter and fried until crisp. With "pakora" rising in '
           'Canadian recipe searches this week, we compared seven of the top-ranking recipes and about 130 reader comments to see what actually makes them crisp.',
           "What we learned from the top versions: Indian Healthy Recipes (Swasthi) and Hebbar's Kitchen add almost no water and let the salted vegetables make the batter. Veg Recipes of India "
           "(Dassana) and Tarla Dalal add a little water, while Manjula's Kitchen and RecipeTin Eats use a pourable batter. Four of the seven add rice flour for crunch. The ratio here sits in the "
           'middle: about 1 part besan to 4 parts vegetables, a little rice flour, and water only a spoon at a time.',
           'The most common complaints in the comments were pakoras that came out oily, soft or raw in the middle. Almost every time, the fix was the oil temperature and how thinly the vegetables '
           'were cut.'],
 'ingredients': ['1 large onion, thinly sliced',
                 '1 medium potato, peeled and grated',
                 '1 cup spinach leaves, finely chopped',
                 '1 small carrot, cut into thin matchsticks',
                 '¾ cup besan (gram flour)',
                 '3 tbsp rice flour',
                 '1 inch ginger, grated',
                 '1 green chilli, finely chopped (optional)',
                 '2 tbsp chopped coriander',
                 '½ tsp ajwain (carom seeds)',
                 '½ tsp Kashmiri chilli powder',
                 '¼ tsp turmeric',
                 '¼ tsp garam masala',
                 'Pinch of hing',
                 '¾ tsp salt',
                 '2 to 4 tbsp water, as needed',
                 '2 cups ghee, for frying'],
 'steps': ['Toss the sliced onion, grated potato, spinach and carrot with the salt and leave for 10 minutes so they release some water.',
           'Add the besan, rice flour, ginger, green chilli, coriander, ajwain, chilli powder, turmeric, garam masala and hing. Mix with your hand until the vegetables are coated in a thick batter, '
           'adding water a spoon at a time only if it stays dry.',
           'Heat the ghee in a deep pan to about 180°C (350 to 360°F). Drop in a small piece of batter: it should sizzle and rise to the top within a few seconds.',
           'Drop small, loose spoonfuls of the mix into the ghee, without crowding the pan. Leave them alone for 1 to 2 minutes, then turn and fry for 3 to 4 minutes in total, until deep golden and '
           'crisp.',
           'Lift out with a slotted spoon and drain on a rack. Serve hot with green chutney or ketchup.']},
{'slug': 'butternut-squash-sabzi-kaddu-ki-sabzi',
 'image': 'https://commons.wikimedia.org/wiki/Special:FilePath/Pumpkin_Curry_(Kaddu_Ki_Sabzi).JPG?width=1200',
 'credit': 'Photo: <a href="https://commons.wikimedia.org/wiki/File:Pumpkin_Curry_(Kaddu_Ki_Sabzi).JPG" rel="noopener">Mdsmds0</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/" '
           'rel="noopener license">CC BY-SA 4.0</a>, via Wikimedia Commons (shown made with pumpkin)',
 'title': 'Butternut squash sabzi (kaddu ki sabzi)',
 'cat': 'Weeknight dinners',
 'source': 'researched',
 'summary': 'Indian butternut squash sabzi, the sweet and tangy kaddu ki sabzi made with butternut squash. A dry stir-fry ready in about 30 minutes, with roti or dal and rice.',
 'prep': 10,
 'cook': 20,
 'servings': 4,
 'date': '2026-11-29',
 'colour': '#D9822B',
 'story': ['Kaddu ki sabzi is a North Indian dry curry of pumpkin, cooked with a handful of whole spices until soft, then balanced with something tangy and a little sweetness. Butternut squash, '
           'which is easy to find in Canadian grocery stores all winter, works the same way. "Butternut squash" was a breakout search in Indian recipes in Canada this week.',
           "What we learned from the top versions: Manjula's Kitchen and Dishoom cook it dry with whole spices and no tomato. My Cooking Journey adds onion and tomato, Anjum Anand's Bengali version "
           'uses panch phoron, and Indian Healthy Recipes and Holy Cow Vegan turn it into a coconut-milk gravy. This version follows the dry style: cumin, methi and fennel in ghee, a little ginger '
           'and onion, then amchur and an optional pinch of jaggery at the end.',
           'Across about 165 comments we read, the two big problems were squash that turned to mush and squash that was too sweet. Even cubes, gentle stirring and a sour finish fix both.'],
 'ingredients': ['700 g butternut squash, peeled and cut into 1 inch cubes',
                 '2 tbsp ghee',
                 'Pinch of hing',
                 '1 tsp cumin seeds',
                 '½ tsp methi seeds (fenugreek seeds)',
                 '1 tsp fennel seeds, coarsely crushed',
                 '1 small onion, finely chopped',
                 '1 tbsp grated ginger',
                 '1 to 2 green chillies, slit (optional)',
                 '½ tsp turmeric',
                 '1 tsp coriander powder',
                 '½ tsp Kashmiri chilli powder',
                 '¾ tsp salt',
                 '¼ cup water',
                 '1 tsp amchur (dry mango powder)',
                 '½ tsp grated jaggery (optional)',
                 '2 tbsp chopped coriander'],
 'steps': ['Heat the ghee in a wide pan on medium heat. Add the hing, cumin, methi and fennel and let them sizzle for about 30 seconds.',
           'Add the onion and cook for 4 to 5 minutes until soft and light golden. Stir in the ginger and green chillies for 30 seconds.',
           'Add the squash, turmeric, coriander powder, chilli powder and salt and stir gently to coat.',
           'Sprinkle in the water, cover and cook on low-medium for 10 to 12 minutes, stirring gently every 3 to 4 minutes, until a knife slides in but the cubes still hold their shape.',
           'Uncover, sprinkle in the amchur and jaggery, and cook for 1 more minute. Finish with coriander and serve with roti, or with dal and rice.']},
{'slug': 'veg-fried-rice-indian-style-lunchbox',
 'title': 'Indian style veg fried rice (lunchbox friendly)',
 'cat': 'Lunchbox',
 'source': 'researched',
 'summary': 'Indian style veg fried rice with carrots, beans, peas and corn, tossed in ghee, garlic, soy sauce and black pepper. Ready in 30 minutes and great in a lunchbox.',
 'prep': 15,
 'cook': 15,
 'servings': 4,
 'date': '2026-11-30',
 'colour': '#D9A441',
 'story': ['Veg fried rice is the Indo-Chinese restaurant favourite that so many South Asian families also make at home: grainy rice tossed on high heat with garlic, crunchy vegetables, a little soy '
           'sauce and plenty of black pepper. "Indian fried rice" was a breakout search in Indian recipes in Canada this week.',
           'What we learned from the top versions: Indian Healthy Recipes (Swasthi) boils the rice like pasta until just al dente, cools it completely, then stir-fries it with soy sauce, a splash of '
           'vinegar and crushed pepper. Raks Kitchen skips the sauces and relies on black pepper, spring onion and a pinch of sugar. Tarla Dalal steams the rice first, then tosses it in a wok with '
           'the vegetables and sauces. All three agree on the two things that matter most: rice that is cooked separately and fully cooled, and vegetables that stay crunchy.',
           'We also read the 79 reader comments on the Raks Kitchen recipe. The most common notes were about the sauce: a few cooks added soy sauce or other sauces to the pepper-only version, and '
           'one made it with no soy sauce at all and was happy with it. Several readers make it to use up leftover rice. So this version keeps the soy sauce light and lets the pepper and garlic do '
           'the work.'],
 'ingredients': ['1½ cups basmati rice',
                 '8 cups water, for boiling the rice',
                 '1 tsp salt, for the rice water',
                 '¼ tsp salt',
                 '3 tbsp ghee',
                 '1 tbsp garlic, finely chopped',
                 '4 spring onions, whites and greens chopped separately',
                 '1 medium carrot, finely diced',
                 '12 green beans, finely chopped',
                 '1 small green bell pepper (capsicum), finely diced',
                 '1 cup finely shredded cabbage',
                 '½ cup frozen peas',
                 '½ cup sweet corn kernels',
                 '1 green chilli, slit (optional)',
                 '1½ tbsp soy sauce',
                 '1 tsp rice vinegar or apple cider vinegar',
                 '¾ tsp freshly crushed black pepper',
                 '½ tsp sugar (optional)'],
 'steps': ['Rinse the rice until the water runs clear, soak for 15 minutes, then boil it in plenty of salted water until just cooked with a little bite. Drain, spread out and cool completely.',
           'Heat the ghee in a wok or wide pan on high heat and fry the garlic and spring onion whites for 30 seconds.',
           'Add the carrot and beans and stir-fry for 2 minutes, then the bell pepper, cabbage, peas and corn for 2 more minutes, so they stay crunchy.',
           'Add the cooled rice, soy sauce, vinegar, black pepper and sugar, and toss on high heat for 2 to 3 minutes until hot and evenly coloured.',
           'Finish with the spring onion greens and serve hot, or cool and pack for lunch.']},
{'slug': 'paneer-butter-masala-recipe-fresh-tomatoes',
 'title': 'Paneer butter masala recipe with fresh tomatoes',
 'summary': 'A paneer butter masala recipe made with fresh tomatoes, cashews and a little cream. Smooth, mild and kid-friendly, with fixes for the most common mistakes.',
 'date': '2026-12-01',
 'cat': 'Weeknight dinners',
 'colour': '#D2691E',
 'source': 'researched',
 'prep': 25,
 'cook': 30,
 'servings': 4,
 'ingredients': ['15 raw cashews',
                 '½ cup hot water, for soaking the cashews',
                 '250 g paneer',
                 '4 cups warm water, for soaking the paneer',
                 'Pinch of salt, for the paneer water',
                 '1 tbsp ghee',
                 '1 bay leaf',
                 '2 green cardamom pods',
                 '3 cloves',
                 '1 inch cinnamon stick',
                 '1 small onion, roughly chopped (optional)',
                 '1 inch ginger, roughly chopped',
                 '4 garlic cloves',
                 '5 medium ripe red tomatoes, roughly chopped',
                 '1 cup water, for cooking the tomatoes',
                 '2 tbsp butter',
                 '¾ tsp Kashmiri chilli powder',
                 '¾ tsp salt',
                 '½ cup water, to loosen the gravy',
                 '½ tsp sugar or grated jaggery (optional)',
                 '½ tsp garam masala',
                 '1 tsp kasuri methi',
                 '3 tbsp heavy cream',
                 '2 tbsp chopped coriander'],
 'steps': ['Soak the cashews in hot water and the paneer cubes in warm salted water for 20 minutes.',
           'Sizzle the whole spices in ghee, soften the onion, then add ginger and garlic for a minute.',
           'Add the tomatoes, drained cashews and water, cover and cook for 10 to 12 minutes until soft. Remove the bay leaf and cinnamon, cool and blend until completely smooth.',
           'Melt the butter, stir in the chilli powder, then add the purée and salt. Cook for 8 to 10 minutes until glossy, loosening with water as needed.',
           'Add the paneer and garam masala and simmer for 2 minutes. Stir in crushed kasuri methi, turn off the heat, stir in the cream and finish with coriander.'],
 'story': ['Paneer butter masala is soft paneer in a smooth, buttery tomato and cashew gravy, mild enough for most kids and rich enough for a weekend dinner. "Paneer butter masala recipe" rose about '
           '90% in Google searches in Canada this week, so we went through the most popular versions to see what actually makes it work.',
           'What we learned from the top versions: <a href="https://www.vegrecipesofindia.com/paneer-butter-masala/" rel="noopener">Veg Recipes of India</a> makes an onion-free makhani style and '
           'blends the tomatoes and cashews separately. <a href="https://www.indianhealthyrecipes.com/paneer-butter-masala/" rel="noopener">Swasthi at Indian Healthy Recipes</a>, <a '
           'href="https://cookwithmanali.com/paneer-butter-masala-recipe/" rel="noopener">Cook with Manali</a>, <a href="https://hebbarskitchen.com/paneer-butter-masala-recipe/" '
           'rel="noopener">Hebbar\'s Kitchen</a> and <a href="https://ranveerbrar.com/recipes/paneer-butter-masala/" rel="noopener">Ranveer Brar</a> all cook a little onion with the tomatoes, and '
           'most add a few whole spices. Every version adds the paneer last and finishes with kasuri methi. This page follows the most common path, with fresh tomatoes only, ghee for the base and '
           'the onion optional.',
           'We read 347 reader comments across those pages. Most were happy reviews, and 14 readers said their kids loved it. The most common questions were about replacing cashews (12 comments), '
           'making it without cream (9) and whether to use onion and garlic (9). The FAQs below answer those.']},
{'slug': 'gulab-jamun-recipe-milk-powder',
 'title': 'Gulab jamun recipe with milk powder',
 'summary': 'Soft gulab jamun made with milk powder and fried in ghee, then soaked in cardamom and rose syrup. How to stop them cracking, going hard or breaking.',
 'date': '2026-12-01',
 'cat': 'Weekend',
 'colour': '#8B3A1A',
 'source': 'researched',
 'prep': 20,
 'cook': 40,
 'servings': 4,
 'ingredients': ['1½ cups sugar',
                 '1½ cups water, for the syrup',
                 '4 green cardamom pods, lightly crushed',
                 'Pinch of saffron strands (optional)',
                 '1 tsp lemon juice',
                 '1 tsp rose water',
                 '1 cup full-fat milk powder',
                 '4 tbsp maida (all-purpose flour)',
                 '⅛ tsp baking soda',
                 '1 tsp ghee, softened, for the dough',
                 '1 tbsp plain yogurt',
                 '2 to 4 tbsp milk',
                 'Ghee, for greasing your palms and for frying',
                 '1 tsp chopped pistachios (optional)'],
 'steps': ['Boil the sugar, water and cardamom, add saffron and lemon juice and simmer 5 to 6 minutes until slightly sticky. Stir in rose water and keep warm.',
           'Mix the milk powder, maida and baking soda, rub in the ghee, then add yogurt and milk a spoon at a time to make a soft dough without kneading. Rest 10 minutes.',
           'Roll into smooth, crack-free marble-sized balls with greased palms, keeping them covered.',
           'Fry in ghee on low heat, a few at a time, for 6 to 7 minutes until deep golden brown.',
           'Drain for a minute, drop into the warm syrup and soak for 2 to 3 hours before serving.'],
 'story': ['Gulab jamun are soft milk dumplings, fried until deep brown and soaked in a cardamom and rose syrup. They are on every Diwali and wedding table, and this week "gulab jamun" was a '
           'breakout search in Indian recipes in Canada, right as holiday baking season starts. Milk powder is the easy route, since you can find it in any Canadian grocery store, unlike fresh '
           'khoya.',
           'What we learned from the top versions: <a href="https://www.vegrecipesofindia.com/?p=385025" rel="noopener">Veg Recipes of India</a>, <a '
           'href="https://indianhealthyrecipes.com/gulab-jamun-recipe-using-milk-powder/" rel="noopener">Indian Healthy Recipes</a> and <a '
           'href="https://www.yummytummyaarthi.com/gulab-jamun-recipe-gulab-jamun-with/" rel="noopener">Yummy Tummy Aarthi</a> bind the dough with a spoon of yogurt and a pinch of baking soda, while '
           '<a href="https://hebbarskitchen.com/milk-powder-gulab-jamun-recipe/" rel="noopener">Hebbar\'s Kitchen</a> uses baking powder and more flour. Most use 3 to 5 tbsp of flour per cup of milk '
           'powder, and all of them cook the syrup only until it is sticky, never to a thread. This version sits in the middle of those ratios and fries in ghee.',
           'We read 254 reader comments across six of the top recipes. The problems that came up most were jamuns that turned out hard or dense (16 comments) and jamuns that broke or dissolved in '
           'the frying pan (14). Gentle mixing, smooth balls and low, steady heat fix most of it, and the tips below show how.']},
{'slug': 'puri-recipe-soft-puffy-whole-wheat-poori',
 'title': 'Puri recipe: soft, puffy whole wheat poori',
 'summary': 'Whole wheat puri that puffs up every time, fried in ghee. The stiff dough, rolling and oil-temperature tricks from the top recipes, plus why pooris go flat or oily.',
 'date': '2026-12-02',
 'cat': 'Weekend',
 'colour': '#C8862F',
 'source': 'researched',
 'prep': 20,
 'cook': 20,
 'servings': 4,
 'ingredients': ['2 cups whole wheat flour (atta)',
                 '2 tsp fine semolina (rava), optional',
                 '½ tsp salt',
                 '2 tsp ghee, melted, for the dough',
                 '¾ cup water, plus 1 to 2 tbsp if needed',
                 'Ghee, for greasing and deep frying'],
 'steps': ['Mix the atta, semolina, salt and melted ghee, then add water a little at a time and knead a stiff, smooth dough, firmer than roti dough.',
           'Cover and rest for 5 to 10 minutes, then divide into 16 small balls and keep them covered.',
           'Grease each ball with a little ghee and roll into an even 4 inch circle, not too thin.',
           'Heat the ghee for frying on medium-high until a small piece of dough rises at once without browning.',
           'Slide in one puri, press gently with a slotted spoon until it puffs, flip, fry until light golden and drain. Serve hot.'],
 'story': ['Puri (also spelled poori) is the golden, puffed-up whole wheat bread that turns any meal into a celebration: aloo sabzi on a Sunday morning, chole at a party, or halwa on a festival '
           'day. This week "puri" was a breakout topic under Indian recipe searches in Canada on Google Trends, so we looked at how the most popular recipes get them to puff every time.',
           'What we learned from the top versions: <a href="https://www.vegrecipesofindia.com/poori-a-kind-of-fried-indian-bread/" rel="noopener">Veg Recipes of India</a> (Dassana) makes a stiff, '
           'tight dough and greases the dough balls instead of dusting them with flour, so the frying fat stays clean. <a href="https://www.indianhealthyrecipes.com/poori-recipe-puri-recipe/" '
           'rel="noopener">Indian Healthy Recipes</a> (Swasthi) adds a little fine rava for crispness and warns against resting the dough for more than a few minutes, so the puris stay puffed and '
           'don\'t turn oily. <a href="https://www.whiskaffair.com/poori/" rel="noopener">Whisk Affair</a> also uses semolina, adds a pinch of sugar for colour, and rests the dough for 15 minutes. '
           'All three agree on the one thing that matters most: a firm dough, rolled evenly, fried in fat that is hot enough.',
           'We read the 46 reader comments on the Veg Recipes of India page. 13 of them were about puffing, from puris that stayed flat or turned hard to questions about how to get them to rise. '
           'The fixes that came up again and again were the same three: a drier dough, even rolling, and hot fat. This version uses a short 5 to 10 minute rest, in between the two approaches, and '
           'fries in ghee.']},
{'slug': 'tomato-shorba-recipe-indian-tomato-soup',
 'title': 'Tomato shorba: Indian tomato soup with fresh tomatoes',
 'summary': 'Tomato shorba is a thin, peppery Indian tomato soup made with fresh tomatoes, ginger, garlic and whole spices, finished with a cumin and curry leaf tadka in ghee.',
 'date': '2026-12-02',
 'cat': 'Weeknight dinners',
 'colour': '#B83A26',
 'source': 'researched',
 'prep': 10,
 'cook': 35,
 'servings': 4,
 'image': 'https://commons.wikimedia.org/wiki/Special:FilePath/Tomato_Shorba.jpg?width=1200',
 'credit': 'Photo: <a href="https://commons.wikimedia.org/wiki/File:Tomato_Shorba.jpg" rel="noopener">Kabirsabri</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/" rel="noopener license">CC BY-SA 4.0</a>, via Wikimedia Commons',
 'ingredients': ['6 medium tomatoes, roughly chopped',
                 '2 tbsp ghee, divided',
                 '1½ tsp cumin seeds, divided',
                 '1 bay leaf',
                 '1 small cinnamon stick',
                 '1 tsp ginger, finely chopped',
                 '2 cloves garlic, finely chopped',
                 '1 green chilli, slit (optional)',
                 '3 cups water, divided',
                 '¾ tsp salt',
                 '½ tsp freshly crushed black pepper',
                 '1 tsp jaggery or sugar (optional)',
                 'Pinch of hing (asafoetida)',
                 '8 curry leaves',
                 '2 tbsp chopped coriander'],
 'steps': ['Fry cumin, bay leaf and cinnamon in ghee, then add ginger, garlic, chilli and the tomatoes and cook for 3 minutes.',
           'Add 1 cup water with the salt and pepper, cover and simmer on low for 20 minutes until the tomatoes collapse.',
           'Cool for 10 minutes, remove the whole spices, blend until smooth and strain back into the pot.',
           'Add the remaining water, bring to a boil, taste and balance with jaggery if it is too sour.',
           'Make a tadka of ghee, cumin, hing and curry leaves, pour it over the shorba and finish with coriander.'],
 'story': ['Tamatar shorba is the thin, spiced Indian cousin of tomato soup: no cream, no flour, just fresh tomatoes simmered with ginger, garlic and whole spices, strained until silky and finished '
           'with a sizzling tadka. It is a staple starter in Indian restaurants and an easy, warming weeknight soup at home. "Tomato soup" was a breakout topic under Indian recipe searches in '
           'Canada on Google Trends this week, right as the cold, rainy season sets in.',
           'What we learned from the top versions: <a href="https://www.vegrecipesofindia.com/tomato-shorba-recipe-tomato-soup/" rel="noopener">Veg Recipes of India</a> blends the raw tomatoes '
           'first, then simmers the purée with cumin, ginger-garlic and ground spices, and does not strain it. <a href="https://www.whiskaffair.com/tomato-shorba-recipe/" rel="noopener">Whisk '
           'Affair</a> does the opposite: it cooks chopped tomatoes with whole spices for 20 to 25 minutes, blends, strains, then pours a ghee tadka of cumin, hing and curry leaves on top. Both '
           'thin the soup with water rather than cream, and both suggest a little sugar or jaggery if the tomatoes are very sour.',
           'We read the 18 comments and replies on the Veg Recipes of India page. Most were simple thank-yous; the questions that did come up were about sourness and how thick or thin it should '
           'be. This version follows the cook-then-strain method for the smoothest texture, uses ghee, and keeps the jaggery optional.']}
,
{'slug': 'aloo-paratha-recipe-toddlers-lunchbox',
 'title': 'Aloo paratha for toddlers and the lunchbox',
 'summary': 'Soft, potato-stuffed whole wheat paratha cooked in ghee, with a mild toddler version and the tricks from the top recipes for stuffing that never bursts out.',
 'date': '2026-12-03',
 'cat': 'Toddler meals',
 'colour': '#C8862F',
 'source': 'researched',
 'prep': 30,
 'cook': 30,
 'servings': 4,
 'image': 'https://commons.wikimedia.org/wiki/Special:FilePath/Aloo_paratha_served_with_daal,_curd_and_achar.jpg?width=1200',
 'credit': 'Photo: <a href="https://commons.wikimedia.org/wiki/File:Aloo_paratha_served_with_daal,_curd_and_achar.jpg" rel="noopener">AjayDas</a>, <a '
           'href="https://creativecommons.org/licenses/by-sa/4.0/" rel="noopener license">CC BY-SA 4.0</a>, via Wikimedia Commons',
 'ingredients': ['2 cups whole wheat flour (atta)',
                 '½ tsp salt, for the dough',
                 '2 tsp ghee, melted, for the dough',
                 '¾ cup water, plus 1 to 2 tbsp if needed',
                 '4 medium potatoes',
                 '1 tsp ginger, finely grated',
                 '2 tbsp coriander leaves, very finely chopped',
                 '½ tsp salt, for the filling',
                 '½ tsp cumin powder',
                 '½ tsp coriander powder',
                 '¼ tsp garam masala',
                 '½ tsp amchur (dry mango powder)',
                 '¼ tsp ajwain (carom seeds), optional',
                 '1 green chilli, very finely chopped (optional)',
                 '¼ tsp Kashmiri red chilli powder (optional)',
                 '4 tbsp ghee, for cooking',
                 'Plain yogurt, to serve'],
 'steps': ['Knead a soft atta dough with salt, ghee and water, cover and rest for 20 minutes.',
           'Boil the potatoes until just tender, peel, then grate or mash until there are no lumps at all.',
           'Mix in ginger, coriander, salt and the ground spices, set aside a plain portion for toddlers, then add chilli for the grown-ups.',
           'Roll a dough ball into a small circle, fill with potato, pinch it closed, flatten and roll out gently.',
           'Cook on a hot tawa, flipping once, then brush with ghee on both sides and press until golden spots appear.'],
 'story': ['Aloo paratha is the potato-stuffed flatbread that North Indian families make for weekend breakfasts and pack in tiffins. A soft whole wheat dough wraps a spiced potato filling, and the '
           'whole thing is cooked on a hot tawa with ghee until it has golden spots on both sides. For toddlers it is one of the easiest ways to get a filling, hand-held meal: cut into strips, it is '
           'soft, mild and easy to hold.',
           'What we learned from the top versions: <a href="https://www.indianhealthyrecipes.com/aloo-paratha/" rel="noopener">Indian Healthy Recipes</a> (Swasthi) boils the potatoes only until fork '
           'tender, not mushy, and insists on grating or mashing until no lumps are left, because hard bits of potato tear the paratha. It also warns against over-mashing, which turns the filling '
           'pasty and sticky, and says the tawa must be hot or the parathas turn hard. <a href="https://www.cookwithmanali.com/aloo-paratha/" rel="noopener">Cook With Manali</a> rests the dough for '
           '15 to 20 minutes and flavours the filling with amchur, cumin and ajwain. Both agree that a soft dough and a dry, smooth filling are what keep the stuffing inside.',
           'This version cooks in ghee, keeps the chilli optional, and has you scoop out a plain, mild portion of filling for little ones before any heat goes in.']},
{'slug': 'rava-idli-recipe-toddlers-instant',
 'title': 'Rava idli for toddlers: soft, quick, no fermenting',
 'summary': 'Instant rava idli made with roasted semolina and yogurt, steamed soft in about 40 minutes with no grinding or fermenting. Includes a mild toddler version for small hands.',
 'date': '2026-12-03',
 'cat': 'Toddler meals',
 'colour': '#D9B44A',
 'source': 'researched',
 'prep': 30,
 'cook': 15,
 'servings': 4,
 'image': 'https://commons.wikimedia.org/wiki/Special:FilePath/Rava_Idli_(6005561226).jpg?width=1200',
 'credit': 'Photo: <a href="https://commons.wikimedia.org/wiki/File:Rava_Idli_(6005561226).jpg" rel="noopener">Upendra Kanda</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener '
           'license">CC BY 2.0</a>, via Wikimedia Commons',
 'ingredients': ['1 cup fine rava (semolina, sooji)',
                 '2 tbsp ghee, plus a little for greasing',
                 '½ tsp mustard seeds',
                 '½ tsp cumin seeds',
                 '1 tsp chana dal',
                 '10 curry leaves, finely chopped',
                 'Pinch of hing (asafoetida)',
                 '1 tsp ginger, finely chopped',
                 '1 green chilli, finely chopped (optional)',
                 '2 tbsp carrot, finely grated',
                 '2 tbsp coriander leaves, finely chopped',
                 '½ tsp salt',
                 '¾ cup plain yogurt',
                 '½ cup water, plus 2 to 4 tbsp',
                 '¼ tsp baking soda',
                 '8 cashews, halved (optional, for the grown-ups)'],
 'steps': ['Temper mustard, cumin, chana dal, curry leaves, hing and ginger in ghee, then roast the rava on low heat until fragrant.',
           'Cool the rava, then stir in carrot, coriander, salt, yogurt and water to a thick pouring batter. Rest for 20 minutes.',
           'Grease the idli moulds and bring water to a boil in a steamer or large pot.',
           'Loosen the batter with a little water if needed, mix in the baking soda and fill the moulds.',
           'Steam for 10 to 12 minutes until a skewer comes out clean, rest 3 minutes, then unmould.'],
 'story': ['Rava idli is the quick cousin of the classic rice and lentil idli. Instead of soaking, grinding and fermenting overnight, roasted semolina is mixed with yogurt, rested for 20 minutes and '
           'steamed. The idlis come out soft and a little crumbly, flecked with carrot and curry leaves. It is a famous breakfast in Karnataka, and a handy weeknight or lunchbox option when you '
           'forgot to soak anything.',
           'For toddlers, steamed idli is a popular finger food because it is soft, mild and easy to hold. This version keeps the chilli optional and leaves the cashews off the toddler idlis.',
           'What we learned from the top versions: <a href="https://www.vegrecipesofindia.com/rava-idli-recipe/" rel="noopener">Veg Recipes of India</a> (Dassana) roasts the rava in ghee with the '
           'tempering for 5 to 7 minutes until aromatic but not browned, rests the batter for 20 minutes, adds a little more water if it thickens, and steams for 10 to 12 minutes. It notes that '
           'thick yogurt needs more water and runny yogurt less. <a href="https://www.cookwithmanali.com/rava-idli/" rel="noopener">Cook With Manali</a> uses a little more yogurt for the same amount '
           'of rava and fries the cashews first to press into each idli. Both use a quick leavening agent at the end; this version uses a small amount of baking soda, mixed in just before steaming.']}
,
{'slug': 'butter-chicken-recipe-mild-toddlers-fresh-tomatoes',
 'title': 'Butter chicken for toddlers: mild, with fresh tomatoes',
 'summary': 'A mild butter chicken recipe made with fresh tomatoes, cashews and ghee, with no chilli in the base so toddlers can share it. Plus the fix for a thin, watery sauce.',
 'date': '2026-12-04',
 'cat': 'Toddler meals',
 'colour': '#C8552B',
 'source': 'researched',
 'prep': 40,
 'cook': 40,
 'servings': 4,
 'image': 'https://commons.wikimedia.org/wiki/Special:FilePath/Chicken_makhani.jpg?width=1200',
 'credit': 'Photo: <a href="https://commons.wikimedia.org/wiki/File:Chicken_makhani.jpg" rel="noopener">stu_spivack</a>, <a href="https://creativecommons.org/licenses/by-sa/2.0/" rel="noopener '
           'license">CC BY-SA 2.0</a>, via Wikimedia Commons',
 'ingredients': ['600 g boneless chicken thighs, cut into 1 inch pieces',
                 '½ cup thick plain yogurt',
                 '1 tbsp lemon juice',
                 '1 tbsp ginger, finely grated',
                 '4 garlic cloves, finely grated',
                 '½ tsp salt, for the marinade',
                 '1 tsp garam masala, for the marinade',
                 '¼ tsp turmeric',
                 '20 raw cashews',
                 '½ cup hot water, for soaking the cashews',
                 '2 tbsp ghee, for searing the chicken',
                 '1 tbsp ghee, for the sauce',
                 '3 green cardamom pods',
                 '3 cloves',
                 '1 inch cinnamon stick',
                 '1 medium onion, roughly chopped',
                 '6 medium ripe red tomatoes, roughly chopped',
                 '1 cup water, for cooking the tomatoes',
                 '2 tbsp butter',
                 '½ tsp salt, for the sauce',
                 '½ cup water, to loosen the sauce',
                 '½ tsp sugar or grated jaggery (optional)',
                 '½ tsp garam masala, to finish',
                 '1 tsp kasuri methi',
                 '4 tbsp heavy cream',
                 '1 tbsp butter, for the chilli butter',
                 '1 tsp Kashmiri chilli powder, for the grown-ups',
                 '2 tbsp chopped coriander'],
 'steps': ['Marinate the chicken in yogurt, lemon, ginger, garlic and mild spices for at least 30 minutes.',
           'Cook onion, tomatoes and soaked cashews with whole spices until soft, then blend until smooth.',
           'Sear the chicken in ghee in batches, so it browns instead of stewing.',
           'Cook the purée down in butter until thick and glossy, add the chicken and simmer until cooked through.',
           "Finish with kasuri methi and cream, spoon out the kids' portion, then stir chilli butter into the rest."],
 'story': ['Butter chicken, or murgh makhani, is chicken in a smooth, buttery tomato and cashew gravy. It comes from Delhi, and this week it is one of the rising searches for Indian recipes in '
           'Canada on Google Trends. Because the gravy is creamy and only gently spiced, it is also one of the easiest curries to share with a toddler, as long as the heat stays out of the base.',
           'What we learned from the top versions: <a href="https://www.indianhealthyrecipes.com/butter-chicken/" rel="noopener">Indian Healthy Recipes</a> (Swasthi) blends fresh tomatoes with '
           'cashews and a little sautéed onion, which she says cuts the acidity of the tomatoes, marinates the chicken for at least 30 minutes or overnight, and notes to reduce the chilli for kids. '
           '<a href="https://www.recipetineats.com/butter-chicken/" rel="noopener">RecipeTin Eats</a> keeps it very simple with a yogurt marinade and a sauce of passata and cream. <a '
           'href="https://cafedelites.com/butter-chicken/" rel="noopener">Cafe Delites</a> sears the chicken in batches first, then cooks it through in the blended sauce.',
           'We read the 21 comments shown under the RecipeTin Eats recipe and the 4 under Cafe Delites. The most common topic, in 7 of the 21 RecipeTin Eats comments, was a thin or watery sauce, or '
           'how to fix one. The fixes other readers shared: use thick, full-fat yogurt, sear the chicken in batches so it does not release water into the pan, and simmer the sauce uncovered a little '
           'longer. One reader also found that leaving chicken in yogurt for a long time made it grainy. Families with little ones came up too: one Cafe Delites reader said her 1 and 5 year olds '
           'love it.',
           'This version uses fresh tomatoes instead of passata, ghee and butter instead of oil, sears the chicken in batches and keeps all the chilli out of the base. The grown-ups get theirs as a '
           "quick chilli butter stirred in at the end, after the kids' portion is out. Cook the chicken until there is no pink inside, or to 74°C (165°F), which is "
           '<a href="https://www.canada.ca/en/health-canada/services/general-food-safety-tips/safe-internal-cooking-temperatures.html" rel="noopener">Health Canada\'s safe cooking temperature</a> for chicken pieces.']}
,
{'slug': 'paneer-tikka-recipe-toddlers-stovetop-mild',
 'title': 'Paneer tikka for toddlers: mild, soft and made on the stovetop',
 'summary': 'A mild paneer tikka recipe for toddlers and grown-ups, cooked in ghee on the stovetop with no oven or skewers. How to keep paneer soft and stop the marinade sliding off.',
 'date': '2026-12-06',
 'cat': 'Toddler meals',
 'colour': '#C2532D',
 'source': 'researched',
 'prep': 25,
 'cook': 20,
 'servings': 4,
 'image': 'https://commons.wikimedia.org/wiki/Special:FilePath/Paneer_Tikka_(2172840954).jpg?width=1200',
 'credit': 'Photo: <a href="https://commons.wikimedia.org/wiki/File:Paneer_Tikka_(2172840954).jpg" rel="noopener">Jamie from Toronto</a>, <a href="https://creativecommons.org/licenses/by/2.0/" '
           'rel="noopener license">CC BY 2.0</a>, via Wikimedia Commons',
 'ingredients': ['400 g paneer, cut into 1 inch cubes',
                 '3 cups warm water, for soaking the paneer',
                 '1 tbsp ghee, for roasting the besan',
                 '2 tbsp besan (gram flour)',
                 '¾ cup thick plain yogurt (hung curd or Greek yogurt)',
                 '2 tsp ginger, finely grated',
                 '2 garlic cloves, finely grated',
                 '1 tsp coriander powder',
                 '½ tsp cumin powder',
                 '½ tsp garam masala',
                 '¼ tsp turmeric',
                 '½ tsp salt',
                 '1 tbsp lemon juice',
                 '1 tsp kasuri methi',
                 '1 medium red onion, cut into 1 inch pieces',
                 '1 medium red bell pepper, cut into 1 inch pieces',
                 '1 tbsp ghee, for the first batch',
                 '1 tbsp ghee, for the second batch',
                 '1 tbsp ghee, for the chilli ghee',
                 '1 tsp Kashmiri chilli powder, for the grown-ups',
                 '½ tsp chaat masala, for the grown-ups (optional)',
                 '2 tbsp chopped coriander'],
 'steps': ['Soak the paneer cubes in warm water for 15 minutes, then pat dry.',
           'Roast the besan in ghee until nutty, then mix it into thick yogurt with ginger, garlic, mild spices, salt, lemon and kasuri methi.',
           'Coat the paneer, onion and pepper in the marinade and chill for 1 to 2 hours.',
           'Cook in two batches in ghee on medium heat until golden on all sides, without overcooking.',
           "Spoon out the kids' portion and cut it into small pieces, then toss the rest in chilli ghee and chaat masala."],
 'story': ['Paneer tikka is cubes of paneer (fresh Indian cheese) marinated in spiced yogurt and cooked over high heat until charred at the edges, usually with onion and peppers. This week it is a '
           '"breakout" rising topic on Google Trends in Canada for searches around chaat and Indian starters. With the chilli kept out of the marinade, it also makes a soft, protein-rich finger food '
           'that toddlers can share with the rest of the family.',
           'What we learned from the top versions: <a href="https://www.indianhealthyrecipes.com/paneer-tikka-on-stove-top/" rel="noopener">Indian Healthy Recipes</a> (Swasthi) uses about 3 '
           'tablespoons of thick yogurt for every 100 g of paneer, fries a spoon of besan in the oil for the marinade, marinates for 1 to 2 hours and warns that overnight can break the paneer. <a '
           'href="https://www.cookwithmanali.com/paneer-tikka/" rel="noopener">Cook With Manali</a> soaks store-bought paneer in warm water for 15 to 20 minutes before marinating, and both she and '
           '<a href="https://www.vegrecipesofindia.com/paneer-tikka-recipe-paneer-tikka/" rel="noopener">Veg Recipes of India</a> (Dassana) say that thick, hung yogurt is what stops the marinade '
           'from running off. All three say the same thing about texture: overcooked paneer turns rubbery.',
           'We read the 21 reader comments shown under the Indian Healthy Recipes page and the 22 under Cook With Manali. The biggest theme was how to cook it without a tandoor or oven: 4 of the 21 '
           'Indian Healthy Recipes readers used an air fryer, and 5 of the 22 Cook With Manali readers asked about a grill, barbecue or air fryer. On Cook With Manali, 3 of the 22 comments were '
           'about texture, such as paneer breaking or getting hard while it waits. One Indian Healthy Recipes reader swapped the mustard oil for ghee and said the flavour was different but great, '
           'and one said their children love it.',
           "This version is made in a pan, so no oven, grill or skewers are needed. It uses ghee instead of mustard oil, keeps all the chilli out of the marinade and adds it to the grown-ups' "
           'portion at the end. For little ones, cut the cooked paneer into small pieces or thin strips: <a '
           'href="https://www.healthlinkbc.ca/healthlinkbc-files/preventing-choking-babies-and-young-children-child-care-providers" rel="noopener">HealthLinkBC</a> advises not serving food on '
           'toothpicks or skewers to children under 4.']}
,
{'slug': 'keema-matar-recipe-toddlers-mild-ground-meat-peas',
 'title': 'Keema matar for toddlers: mild ground meat and peas in one pan',
 'cat': 'Toddler meals',
 'summary': "A mild keema matar (spiced ground meat with peas) cooked in ghee with fresh tomatoes, with the chilli added only to the grown-ups' portion. One pan, about 40 minutes.",
 'prep': 10,
 'cook': 30,
 'servings': 4,
 'date': '2026-12-07',
 'colour': '#8C4A2F',
 'source': 'researched',
 'image': 'https://commons.wikimedia.org/wiki/Special:FilePath/Keema_Matar_(a_dish_from_India).jpg?width=1200',
 'credit': 'Photo: <a href="https://commons.wikimedia.org/wiki/File:Keema_Matar_(a_dish_from_India).jpg" rel="noopener">Cabeza2000</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/" '
           'rel="noopener license">CC BY-SA 4.0</a>, via Wikimedia Commons',
 'story': ['Keema matar is ground meat (keema) cooked with onion, ginger, garlic, tomato and spices, with green peas (matar) stirred in at the end. It is a weeknight staple in many North Indian and '
           'Pakistani homes, eaten with roti or rice. This week, "ground meat" is a breakout rising topic on Google Trends in Canada for searches around Indian recipes. Made without chilli, it is '
           'also a soft, easy dinner to share with a toddler: the meat is already in small pieces, and the peas are easy to squash.',
           'What we learned from the top versions: <a href="https://www.teaforturmeric.com/keema-matar/" rel="noopener">Tea for Turmeric</a> (Izzah) browns the onion for about 8 minutes before the '
           'meat goes in, adds a spoon of yogurt with the tomato, then simmers the keema covered for 15 minutes before the peas. <a href="https://pipingpotcurry.com/keema-recipe/" '
           'rel="noopener">Piping Pot Curry</a> cooks the tomato and spices down until the fat separates before adding the meat, and stresses mixing the meat in well so it does not form lumps. <a '
           'href="https://www.indianhealthyrecipes.com/keema-recipe/" rel="noopener">Indian Healthy Recipes</a> (Swasthi) adds the meat right after the ginger garlic paste and the tomato later, and '
           'cooks off the extra liquid at the end for a semi-dry keema. All three break up the meat as it browns, and Tea for Turmeric and Piping Pot Curry both add the garam masala near the end.',
           'We read the 12 reader comments on the most recent comment page of the Tea for Turmeric recipe and the 5 reader comments under Piping Pot Curry. On Tea for Turmeric, 3 of the 12 readers '
           'made it, or asked about making it, with a different meat or protein (2 with chicken, 1 with plant-based meat), 3 asked about or did large batches for meal prep, and 2 found the black '
           'pepper too strong when scaling up. One Piping Pot Curry reader left out the pepper because of young kids and said it was still good, and another could not find ground goat and asked what '
           'else to use.',
           'This version uses ghee instead of seed oil, fresh tomatoes instead of canned, and leaves the chilli, green chilli and black pepper out of the pot. The grown-ups get theirs as a quick '
           "chilli ghee poured over their portion at the end, after the kids' portion is out. Cook ground beef or lamb until no pink remains, or to 71°C (160°F), which is <a "
           'href="https://www.canada.ca/en/health-canada/services/general-food-safety-tips/safe-internal-cooking-temperatures.html" rel="noopener">Health Canada\'s safe cooking temperature</a> for '
           'ground meat. If you make it with ground chicken or turkey, cook it to 74°C (165°F). For another mild dinner from the same pan, see our <a '
           'href="/recipes/butter-chicken-recipe-mild-toddlers-fresh-tomatoes/">butter chicken for toddlers</a>.'],
 'ingredients': ['500 g lean ground beef or lamb',
                 '2 tbsp ghee',
                 '1 tsp cumin seeds',
                 '1 bay leaf',
                 '1 large onion, finely chopped',
                 '1 tbsp ginger, finely grated',
                 '4 garlic cloves, finely grated',
                 '2 medium tomatoes, finely chopped',
                 '1 tsp coriander powder',
                 '½ tsp cumin powder',
                 '¼ tsp turmeric',
                 '¾ tsp salt',
                 '2 tbsp plain whole-milk yogurt',
                 '¾ cup water',
                 '1 cup frozen green peas',
                 '½ tsp garam masala',
                 '2 tbsp chopped coriander',
                 '1 tsp lemon juice',
                 '1 tbsp ghee, for the chilli ghee',
                 '½ tsp Kashmiri chilli powder, for the grown-ups',
                 '¼ tsp black pepper, for the grown-ups',
                 '1 green chilli, finely chopped, for the grown-ups (optional)'],
 'steps': ['Brown the onion in ghee with cumin seeds and a bay leaf, then add ginger and garlic.',
           'Add the ground meat and break it up until no pink remains.',
           'Cook down the tomatoes, mild spices, salt and yogurt, then simmer covered with water for 12 to 15 minutes.',
           'Add the peas and cook for 5 minutes, then finish with garam masala, coriander and lemon.',
           "Spoon out the kids' portion, then pour chilli ghee with black pepper over the grown-ups' keema."]}
,
{'slug': 'semiya-upma-recipe-toddlers-soft-vermicelli-upma',
 'title': 'Semiya upma for toddlers: soft vermicelli upma with vegetables',
 'cat': 'Toddler meals',
 'summary': "A soft, mild semiya (vermicelli) upma cooked in ghee with carrot, beans and peas, ready in about 25 minutes. The nuts and chilli go on the grown-ups' plates only.",
 'prep': 10,
 'cook': 15,
 'servings': 4,
 'date': '2026-12-08',
 'colour': '#B8863B',
 'source': 'researched',
 'image': 'https://commons.wikimedia.org/wiki/Special:FilePath/Traditional_Vermicelli_Upma_(Semiya_Upma)_with_Fresh_Vegetables.jpg?width=1200',
 'credit': 'Photo: <a href="https://commons.wikimedia.org/wiki/File:Traditional_Vermicelli_Upma_(Semiya_Upma)_with_Fresh_Vegetables.jpg" rel="noopener">Srujanabotcha</a>, <a '
           'href="https://creativecommons.org/licenses/by-sa/4.0/" rel="noopener license">CC BY-SA 4.0</a>, via Wikimedia Commons',
 'story': ['Semiya upma is a South Indian breakfast of thin wheat vermicelli (semiya) cooked in a tempering of mustard seeds, urad dal and curry leaves with onion and vegetables. It is quick, it is '
           'soft, and the strands are easy for small hands to pick up, which is why many families make it for toddlers and the lunchbox. This week, "vermicelli" is a rising topic on Google Trends in '
           'Canada for searches around Indian recipes (up 350% in the past 7 days when we checked on December 8).',
           'What we learned from the top versions: <a href="https://www.indianhealthyrecipes.com/semiya-upma-vermicelli-upma-recipe/" rel="noopener">Indian Healthy Recipes</a> (Swasthi) uses 1.5 '
           'cups of water for every cup of thick wheat semiya, a little less for thin semiya, adds the semiya all at once to rapidly boiling water and then rests the upma covered for 5 to 6 minutes, '
           'which she calls important for a fluffy result. <a href="https://www.vegrecipesofindia.com/vermicelli-upma-seviyan-upma" rel="noopener">Dassana\'s Veg Recipes</a> roasts the vermicelli on '
           'low heat until golden even when the pack says it is pre-roasted, and warns that too much water makes it mushy. <a href="https://hebbarskitchen.com/semiya-upma-recipe-vermicelli-upma/" '
           'rel="noopener">Hebbars Kitchen</a> also uses 1.5 cups of water per cup and adds carrot, beans, peas and capsicum, and <a href="https://www.tarladalal.com/semiya-upma-2873r" '
           'rel="noopener">Tarla Dalal</a> makes it with rice vermicelli and hot water instead. The water ratio is where the versions disagree most: from about 1.3 to 2 cups of water per cup of '
           'semiya, because thickness and brand change how much it drinks.',
           "We read the reader comments we could see on the first two pages: 23 on Indian Healthy Recipes and 24 on Dassana's Veg Recipes. Water was the main question. On Indian Healthy Recipes, 5 "
           "of the 23 comments were about the water amount, including the one reader whose upma came out sticky because she used too much water, and on Dassana's page 2 of the 24 asked how much "
           "water to use. Only 1 comment across both pages mentioned kids (they loved it). One reader on Dassana's page avoids sticky upma by boiling the vermicelli separately, draining it and "
           'mixing it into the tempering.',
           'This version is built for a family with a toddler: ghee instead of seed oil, fresh vegetables chopped small so they cook soft, and no chilli or nuts in the pot. The grown-ups get a quick '
           'ghee topping with fried cashews or peanuts and green chilli at the end. <a '
           'href="https://www.healthlinkbc.ca/healthlinkbc-files/preventing-choking-babies-and-young-children-child-care-providers" rel="noopener">HealthLinkBC</a> advises not offering whole '
           'peanuts, nuts and seeds to children until they are at least 4 years old, which is why the nuts stay on the adult plates. For another quick South Indian breakfast, see our <a '
           'href="/recipes/vegetable-upma-breakfast/">vegetable upma for toddlers</a> and <a href="/recipes/rava-idli-recipe-toddlers-instant/">rava idli</a>.'],
 'ingredients': ['2 cups thin wheat vermicelli (semiya), broken into 2-inch pieces',
                 '3 cups water',
                 '2 tbsp ghee',
                 '½ tsp mustard seeds',
                 '½ tsp cumin seeds',
                 '1 tsp urad dal',
                 '10 to 12 curry leaves',
                 '1 medium onion, finely chopped',
                 '1 tsp ginger, finely grated',
                 '1 small carrot, finely chopped',
                 '8 to 10 green beans, finely chopped',
                 '¼ cup frozen green peas',
                 '¾ tsp salt',
                 '1 tbsp lemon juice',
                 '2 tbsp chopped coriander',
                 "1 tbsp ghee, for the grown-ups' topping",
                 '2 tbsp cashews or peanuts, for the grown-ups',
                 '1 green chilli, finely chopped, for the grown-ups (optional)'],
 'steps': ['Roast the vermicelli in a dry pan until light golden, then set aside.',
           'Temper mustard seeds, cumin and urad dal in ghee, then add curry leaves, onion and ginger.',
           'Cook the carrot, beans and peas until soft, then add water and salt and bring to a rolling boil.',
           'Add the vermicelli, cook until the water is absorbed, then cover and rest for 5 minutes.',
           "Finish with lemon and coriander, spoon out the kids' portion, then top the grown-ups' plates with nuts and chilli fried in ghee."]}
,
{'slug': 'homemade-paneer-recipe-soft-paneer-toddlers',
 'title': 'Homemade paneer recipe: soft paneer for toddlers, with 2 ingredients',
 'cat': 'Toddler meals',
 'summary': 'How to make paneer at home with whole milk and lemon juice: soft enough to crumble for a toddler, or pressed longer into firm cubes for curry. About 400 g, plus an hour to press.',
 'prep': 10,
 'cook': 20,
 'servings': 4,
 'date': '2026-12-09',
 'colour': '#C9A86A',
 'source': 'researched',
 'image': 'https://commons.wikimedia.org/wiki/Special:FilePath/Panir_Paneer_Indian_cheese_fresh.jpg?width=1200',
 'credit': 'Photo: <a href="https://commons.wikimedia.org/wiki/File:Panir_Paneer_Indian_cheese_fresh.jpg" rel="noopener">Sonja Pauen (Stanhopea)</a>, <a '
           'href="https://creativecommons.org/licenses/by/2.0/de/deed.en" rel="noopener license">CC BY 2.0 DE</a>, via Wikimedia Commons',
 'story': ['Paneer is a fresh Indian cheese made by curdling hot milk with an acid such as lemon juice, then draining and pressing the curds. It needs no rennet and no ageing, and '
           'it takes about 30 minutes of hands-on time. Homemade paneer is softer than most store-bought blocks, which makes it easy to crumble or cut small for a toddler. This '
           'week, "homemade paneer recipe" is a Breakout search (the biggest jump Google shows) among rising paneer searches on Google Trends in Canada, when we checked on December 9.',
           'What we learned from the top versions: <a href="https://www.indianhealthyrecipes.com/how-to-make-paneer/" rel="noopener">Indian Healthy Recipes</a> (Swasthi) brings 2 '
           'litres of full-fat milk to a gentle boil, turns off the heat before adding the acid, and stops heating as soon as it curdles, because overcooking makes paneer hard and '
           'grainy. <a href="https://www.vegrecipesofindia.com/how-to-make-paneer-homemade-paneer/" rel="noopener">Dassana\'s Veg Recipes</a> gets about 200 g from each litre and '
           'shows the trade-off most clearly: hanging the curds for about an hour gives softer paneer, while pressing under 500 to 600 g for 30 to 40 minutes gives a firmer block. '
           '<a href="https://www.cookwithmanali.com/how-to-make-paneer-at-home-homemade-paneer-recipe/" rel="noopener">Cook with Manali</a>, written for North American kitchens, '
           'uses 1 to 1.5 tbsp of vinegar or lemon per litre, added a little at a time, and rinses the curds in cold water to take away the sour taste. <a '
           'href="https://www.tarladalal.com/paneer-recipe--how-to-make-paneer-424r" rel="noopener">Tarla Dalal</a> waits a minute after the boil before adding lemon and warns '
           'that a heavy weight makes paneer dense and rubbery. Everyone agrees on whole milk, not low-fat or UHT milk.',
           'We read the reader comments visible on the first three pages: 67 reader comments on Dassana\'s page, 99 on Cook with Manali and 35 on Indian Healthy Recipes, 201 in '
           'all. The most common theme was the milk itself: 12 comments (7 on Cook with Manali, 3 on Dassana\'s page and 2 on Indian Healthy Recipes) were about milk that would '
           'not curdle, needed far more acid than the recipe said, or was low-fat or ultra-pasteurized. Next came texture: 7 comments were about paneer that fell apart in curry '
           'or came out hard and chewy, and the recipes themselves name the usual causes: too much acid, too much heat after curdling, or too much weight. 8 comments asked about '
           'or reported yield. '
           'Only 1 of the 201 mentioned kids.',
           'This version is built for a family with a toddler: plain whole milk and fresh lemon, nothing else, and a shorter press so the paneer stays soft. Spoon out the '
           'toddler\'s share as soft crumbles or thin strips, which follows <a '
           'href="https://www.healthlinkbc.ca/healthlinkbc-files/preventing-choking-babies-and-young-children-child-care-providers" rel="noopener">HealthLinkBC\'s</a> advice to '
           'cut food for young children into small pieces. Then press the rest longer for grown-up curries like our <a href="/recipes/palak-paneer-recipe-punjabi-style/">palak '
           'paneer</a>, <a href="/recipes/matar-paneer-recipe-punjabi-style/">matar paneer</a> or <a href="/recipes/paneer-tikka-recipe-toddlers-stovetop-mild/">mild paneer '
           'tikka</a>, or crumble it into <a href="/recipes/paneer-bhurji-lunchbox-wrap/">paneer bhurji wraps</a>.'],
 'ingredients': ['2 litres whole milk (3.25%), not UHT or ultra-filtered',
                 '3 tbsp fresh lemon juice, plus a little more if needed',
                 '4 cups cold water, for rinsing'],
 'steps': ['Bring the whole milk to a full boil in a heavy pot, stirring so it does not catch.',
           'Turn off the heat, wait a minute, then stir in the lemon juice a spoon at a time until the curds separate from clear, greenish whey.',
           'Drain through a muslin-lined colander, then rinse the curds with cold water and squeeze gently.',
           'Hang for 30 minutes, then press under a light weight for 45 minutes to 1 hour for soft paneer, or longer for firm cubes.',
           "Crumble or cut the kids' portion small, chill the rest and cut into cubes."]}
,
{'slug': 'naan-bread-recipe-no-yeast-no-oven-tawa-naan-toddlers',
 'title': 'Naan bread recipe without oven or yeast (tawa naan): soft for toddlers',
 'cat': 'Weeknight dinners',
 'summary': "A naan bread recipe with no oven and no yeast: a yogurt dough rested for 30 minutes and cooked on a hot tawa or skillet. The kids' naans stay plain, soft and easy to tear.",
 'prep': 45,
 'cook': 20,
 'servings': 4,
 'date': '2026-12-18',
 'colour': '#B7791F',
 'source': 'researched',
 'image': 'https://commons.wikimedia.org/wiki/Special:FilePath/Naan_bread_(3170160310).jpg?width=1200',
 'credit': 'Photo: <a href="https://commons.wikimedia.org/wiki/File:Naan_bread_(3170160310).jpg" rel="noopener">Geoff Peters from Vancouver, BC, Canada</a>, <a '
           'href="https://creativecommons.org/licenses/by/2.0/" rel="noopener license">CC BY 2.0</a>, via Wikimedia Commons',
 'ingredients': ['2½ cups all-purpose flour, plus extra for dusting', '1 tsp sugar', '1 tsp baking powder', '¼ tsp baking soda', '¾ tsp salt', '½ cup plain yogurt, at room temperature', '2 tbsp ghee, melted', '⅓ cup lukewarm water, plus more as needed', '3 tbsp ghee or butter, melted, for brushing', '1 tsp kalonji (nigella seeds), for the grown-ups (optional)', '2 cloves garlic, finely chopped, for the grown-ups (optional)', '2 tbsp chopped coriander (optional)'],
 'steps': ['Mix flour, sugar, baking powder, baking soda and salt, then knead in yogurt, ghee and just enough lukewarm water for a soft dough.',
           'Cover and rest the dough for 30 minutes in a warm spot.',
           'Divide into 8 balls and roll each into an oval about ¼ inch thick.',
           'Cook on a very hot tawa or cast iron skillet until bubbles rise, then flip and cook until golden spots appear.',
           "Brush with ghee. Keep the kids' naans plain; top the grown-ups' with kalonji and garlic."],
 'story': ['To make naan bread without an oven or yeast, knead all-purpose flour with yogurt, a little baking powder and baking soda, sugar, salt, ghee and lukewarm water into a soft dough, rest it '
           'for 30 minutes, then cook each rolled naan on a very hot tawa or cast iron skillet until it bubbles and gets golden spots on both sides. The yogurt and leavening do the job of the yeast, '
           'and the hot pan stands in for the tandoor. "Naan bread recipe" is a breakout search on Google Trends in Canada this week, under searches for Indian recipes (when we checked on December '
           '18).',
           'What we learned from the top versions: <a href="https://www.vegrecipesofindia.com/naan-recipe/" rel="noopener">Veg Recipes of India</a> (Dassana Amit) mixes the yogurt with the sugar, '
           'baking powder and baking soda first, rests the dough for 2 hours, cooks the naan on a hot tawa until air pockets show, then finishes it over the flame. <a '
           'href="https://myfoodstory.com/instant-naan-in-under-30-minutes-recipe/" rel="noopener">My Food Story</a> (Richa) rests the dough for just 25 to 30 minutes in a warm place (1.5 to 2 hours '
           'in a cold kitchen), brushes the naan with water so it grips the pan, and covers it with a lid for 45 seconds to help it puff. <a href="https://www.indianhealthyrecipes.com/naan-recipe/" '
           'rel="noopener">Indian Healthy Recipes</a> (Swasthi) uses lukewarm milk instead of water and says you can cook the naan right away or rest the dough for 1 to 2 hours. <a '
           'href="https://www.cookwithkushi.com/tava-naan/" rel="noopener">Cook with Kushi</a> uses yeast, and says that on a non-stick pan you can simply flip the naan instead of turning the pan '
           'over the flame. This page follows the no-yeast route and the 30-minute rest, with ghee in the dough.',
           'We read all 152 reader comments and replies on the Veg Recipes of India naan page. The questions that came up most were about yeast (18 comments), whole wheat flour (10), keeping the '
           'dough or the naan for later (7), baking in the oven (6) and cooking on an electric or induction stove (4). A few readers said their dough was too sticky to roll, or that their naans '
           'puffed up like phulkas. The method below cooks the naan entirely in the pan, so it works on any stove, and the FAQs cover the rest.',
           "For a toddler, a plain naan torn into soft strips is an easy side to share with the family curry. The kids' naans skip the garlic and kalonji and are taken off the pan before they char. "
           '<a href="https://www.healthlinkbc.ca/healthlinkbc-files/preventing-choking-babies-and-young-children-child-care-providers" rel="noopener">HealthLinkBC</a> advises offering young children '
           'food in textures that are safe for them and always supervising them while they eat. Serve it with <a href="/recipes/butter-chicken-recipe-mild-toddlers-fresh-tomatoes/">mild butter '
           'chicken</a>, <a href="/recipes/paneer-butter-masala-recipe-fresh-tomatoes/">paneer butter masala</a> or <a href="/recipes/potato-curry-indian-style-aloo-tamatar-toddlers/">potato '
           'curry</a>.']}
,
{'slug': 'potato-curry-indian-style-aloo-tamatar-toddlers',
 'title': 'Potato curry, Indian style (aloo tamatar): mild for toddlers',
 'cat': 'Toddler meals',
 'summary': "A homestyle Indian potato curry: soft potatoes simmered in a ghee, onion and fresh tomato gravy, thin enough for puri or rice. The kids' bowl comes out before the chilli goes in.",
 'prep': 15,
 'cook': 35,
 'servings': 4,
 'date': '2026-12-16',
 'colour': '#C4561E',
 'source': 'researched',
 'image': 'https://images.unsplash.com/photo-1789990642036-e10c2df4fc81?w=1200&h=900&fit=crop&crop=focalpoint&fp-x=0.45&fp-y=0.68&q=80&auto=format',
 'credit': 'Photo: <a href="https://unsplash.com/photos/poori-and-potato-curry-breakfast-LBknd0DOoRk" rel="noopener">Zoshua Colah</a> via Unsplash',
 'ingredients': ['600 g potatoes, peeled and cut into ¾-inch cubes',
                 '3 tbsp ghee',
                 '1 tsp cumin seeds',
                 'Pinch of hing (asafoetida)',
                 '1 medium onion, finely chopped',
                 '1 tsp ginger, finely grated',
                 '3 cloves garlic, finely grated',
                 '4 medium ripe tomatoes, finely chopped',
                 '½ tsp turmeric',
                 '1½ tsp coriander powder',
                 '1 tsp salt',
                 '2½ cups hot water',
                 '½ cup green peas (frozen is fine, optional)',
                 '½ tsp garam masala',
                 '1 tsp kasuri methi (dried fenugreek leaves), crushed (optional)',
                 '½ tsp Kashmiri chilli powder, for the grown-ups',
                 '1 green chilli, slit, for the grown-ups (optional)',
                 '2 tbsp chopped coriander'],
 'steps': ['Peel and cube the potatoes and keep them in a bowl of water.',
           'Cook cumin, hing and onion in ghee until golden, then ginger, garlic and fresh tomatoes until soft and jammy.',
           'Stir in the ground spices, then the potatoes, salt and hot water.',
           'Simmer covered until the potatoes are fork-tender, then mash a few to thicken the gravy.',
           "Spoon out the kids' portion, then add chilli to the grown-ups' curry and finish with coriander."],
 'story': ['Indian potato curry, or aloo tamatar, is cubes of potato simmered in a thin, spiced onion and tomato gravy until they are soft enough to break with a spoon. To make it, cook onion, '
           'ginger, garlic and fresh tomatoes in ghee until jammy, stir in turmeric and coriander powder, then simmer raw potato cubes in hot water for about 20 minutes and mash a few to thicken the '
           'gravy. "Potato curry" is a breakout topic on Google Trends in Canada this week, under searches for Indian recipes (when we checked on December 16).',
           'What we learned from the top versions: <a href="https://www.vegrecipesofindia.com/potato-curry-recipe/" rel="noopener">Veg Recipes of India</a> (Dassana Amit) cooks the tomatoes covered '
           'until mushy, then simmers raw potato cubes in 2 cups of water for 15 to 20 minutes, and says to use less water for roti and more for rice. <a '
           'href="https://www.indianhealthyrecipes.com/potato-curry-aloo-sabzi/" rel="noopener">Indian Healthy Recipes</a> (Swasthi) keeps the cut potatoes in water until they go in, cooks them raw '
           'in the gravy for about 25 minutes, and only parboils them when the potatoes are old. <a href="https://www.whiskaffair.com/aloo-tamatar-ki-sabji-recipe/" rel="noopener">Whisk Affair</a> '
           '(Neha Mathur) does it the way it is served with puri at festivals: boiled potatoes crushed by hand into a thin tomato gravy with hing and mustard oil. All three thicken the gravy the '
           'same way, by mashing a few potatoes, with no cream or flour.',
           'We read the 29 reader comments visible on those three pages. Most were thanks, but the same questions came up: what to do when tomatoes are out of season, which spices you can skip if '
           'you are missing some, why the curry looked orange instead of red, and whether the potatoes need peeling (Veg Recipes of India says the skin can stay on). This version uses fresh tomatoes '
           'only; the FAQs below cover the rest.',
           "For a toddler, potato curry is one of the easiest family dinners to share: soft, mild and easy to mash. The chilli goes into the grown-ups' pot only, after the kids' bowl is spooned out. "
           '<a href="https://www.healthlinkbc.ca/healthlinkbc-files/preventing-choking-babies-and-young-children-child-care-providers" rel="noopener">HealthLinkBC</a> advises offering young children '
           "food in textures that are safe for them and always supervising them while they eat, so the kids' potatoes are cooked very soft and mashed lightly with a fork. HealthLinkBC also suggests "
           'giving children ages 1 to 3 <a href="https://www.healthlinkbc.ca/healthlinkbc-files/meal-and-snack-ideas-your-1-3-year-old-child" rel="noopener">the same foods the family eats</a>, with '
           'little or no added salt, so the salt is kept modest. Serve it with <a href="/recipes/puri-recipe-soft-puffy-whole-wheat-poori/">soft puri</a> for a weekend breakfast or with <a '
           'href="/recipes/soft-roti-recipe-whole-wheat-chapati/">soft roti</a> on a weeknight.']}
,
{'slug': 'bhindi-masala-recipe-toddlers-indian-okra-not-slimy',
 'title': 'Bhindi masala for toddlers: Indian okra recipe, not slimy',
 'cat': 'Toddler meals',
 'summary': "A dry bhindi masala (Indian okra stir-fry) cooked in ghee with onion and fresh tomato, with the chilli added only to the grown-ups' portion. How to keep it from going slimy.",
 'prep': 20,
 'cook': 30,
 'servings': 4,
 'date': '2026-12-11',
 'colour': '#5B7A2E',
 'source': 'researched',
 'image': 'https://commons.wikimedia.org/wiki/Special:FilePath/Bhindi_Masala.jpg?width=1200',
 'credit': 'Photo: <a href="https://commons.wikimedia.org/wiki/File:Bhindi_Masala.jpg" rel="noopener">Monali.mishra</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/" '
           'rel="noopener license">CC BY-SA 4.0</a>, via Wikimedia Commons',
 'ingredients': ['500 g okra (bhindi)',
 '3 tbsp ghee',
 '1 tsp cumin seeds',
 '2 medium onions, thinly sliced',
 '1 tsp ginger, finely grated',
 '3 cloves garlic, finely grated',
 '2 medium tomatoes, finely chopped',
 '¼ tsp turmeric',
 '1½ tsp coriander powder',
 '¾ tsp salt',
 '1 tsp amchur (dry mango powder)',
 '½ tsp garam masala',
 '½ tsp Kashmiri chilli powder, for the grown-ups',
 '1 green chilli, slit, for the grown-ups (optional)',
 '2 tbsp chopped coriander'],
 'steps': ['Wash the whole okra, then dry every pod completely before you cut it.',
           'Cut the okra into ¾-inch pieces and fry it in ghee, uncovered, until the sticky threads are gone.',
           'Make a quick masala with cumin, onion, ginger, garlic, tomato and ground spices.',
           'Fold the okra into the masala with salt, amchur and garam masala, uncovered.',
           "Spoon out the kids' portion, then add chilli to the grown-ups' bhindi and finish with coriander."],
 'story': ['Bhindi masala is okra (bhindi) cut into short pieces, fried until it loses its stickiness and then tossed in a dry onion and tomato masala. It is one of the most common everyday sabzis in North '
           'Indian homes, eaten with roti and dal. This week, "indian okra recipe" is a rising search on Google Trends in Canada (up 90% in the past 7 days under searches for Indian recipes when we '
           'checked on December 11).',
           'What we learned from the top versions: every popular recipe we read agrees on one thing, which is that okra goes slimy when it is wet when you cut it. <a '
           'href="https://www.indianhealthyrecipes.com/bhindi-masala-recipe/" rel="noopener">Indian Healthy Recipes</a> (Swasthi) wipes the okra fully dry, never washes it after cutting, cuts '
           '¾-inch pieces because smaller pieces get stickier, and fries it uncovered until the sticky residue is gone. <a href="https://www.vegrecipesofindia.com/bhindi-masala/" rel="noopener">Veg '
           'Recipes of India</a> (Dassana) sautés the okra separately in an open pan, uses tomato and amchur for acidity, and adds salt only once the okra joins the masala. <a '
           'href="https://www.cookwithmanali.com/bhindi-masala-okra-stir-fry/" rel="noopener">Cook With Manali</a> fries it on medium for 10 minutes and then on low for 5, because high heat browns '
           'the outside before the slime cooks off. <a href="https://hebbarskitchen.com/bhindi-masala-recipe-bhindi-ki-gravy/" rel="noopener">Hebbars Kitchen</a> makes a dhaba-style gravy '
           'version instead, with tomato purée and curd. The versions disagree on amchur (two of the four use it), cumin seeds and how big to cut the pieces.',
           'We read the 50 reader comments on the first comment page of the Cook With Manali recipe. The question that came up most was whether frozen okra works; her answer is to press it '
           'between paper towels for 1 to 2 hours first. Others asked what to use instead of amchur (lemon juice) and whether bhindi freezes well (she would not freeze it).',
           "This version is built for a family with a toddler: ghee instead of seed oil, fresh tomatoes, and the chilli stirred into the grown-ups' portion only. Okra pieces are round, and <a "
           'href="https://www.healthlinkbc.ca/healthlinkbc-files/preventing-choking-babies-and-young-children-child-care-providers" rel="noopener">HealthLinkBC</a> advises cutting round foods '
           "lengthwise into small pieces for young children, so the kids' portion is cut into thin strips. HealthLinkBC also suggests giving children ages 1 to 3 <a "
           'href="https://www.healthlinkbc.ca/healthlinkbc-files/meal-and-snack-ideas-your-1-3-year-old-child" rel="noopener">the same foods the family eats</a>, made with little or no added salt, '
           'so the salt here is kept modest. Serve it with <a href="/recipes/soft-roti-recipe-whole-wheat-chapati/">soft roti</a> and <a href="/recipes/weeknight-moong-dal-tadka/">moong dal tadka</a> '
           'for a full weeknight plate.']}
,
{'slug': 'chilli-chicken-recipe-indian-style-mild-toddlers',
 'title': 'Chilli chicken recipe, Indian style: mild for toddlers, pan-fried',
 'cat': 'Toddler meals',
 'summary': "Indo-Chinese chilli chicken, pan-fried in ghee with onion and capsicum in a light soy and garlic sauce. The kids' portion comes out before the chillies go in.",
 'prep': 25,
 'cook': 20,
 'servings': 4,
 'date': '2026-12-14',
 'colour': '#A23B2A',
 'source': 'researched',
 'image': 'https://commons.wikimedia.org/wiki/Special:FilePath/Chicken_Chilli_1.jpg?width=1200',
 'credit': 'Photo: <a href="https://commons.wikimedia.org/wiki/File:Chicken_Chilli_1.jpg" rel="noopener">Gaurav Dhwaj Khadka</a>, <a '
           'href="https://creativecommons.org/licenses/by-sa/4.0/" rel="noopener license">CC BY-SA 4.0</a>, via Wikimedia Commons',
 'ingredients': ['500 g boneless chicken thighs',
 '1 tsp low-sodium soy sauce, for the coating',
 '1 tsp ginger, finely grated',
 '2 cloves garlic, finely grated',
 '¼ tsp black pepper',
 '¼ tsp salt',
 '1 organic free-run egg white',
 '3 tbsp cornstarch, for the coating',
 '2 tbsp all-purpose flour',
 '3 tbsp ghee, for frying',
 '1 tbsp ghee, for the stir-fry',
 '4 cloves garlic, finely chopped',
 '1 tsp ginger, finely chopped',
 '2 medium onions, cut into 1-inch squares',
 '1 large green capsicum (bell pepper), cut into 1-inch squares',
 '1½ tbsp low-sodium soy sauce, for the sauce',
 '1 tsp rice vinegar',
 '1 tsp cornstarch, for the sauce',
 '¼ cup water',
 '½ tsp sugar (optional)',
 '2 green chillies, slit, for the grown-ups',
 '½ tsp Kashmiri chilli powder, for the grown-ups',
 '¼ tsp black pepper, for the grown-ups',
 '2 tbsp spring onion greens, chopped'],
 'steps': ['Cut the chicken into ¾-inch pieces and coat it in soy, ginger, garlic, egg white, cornstarch and flour.',
           'Pan-fry the chicken in ghee in one layer, in batches, until golden and cooked through.',
           'Stir-fry garlic, ginger, onion and capsicum on high heat until just tender.',
           'Pour in the soy and vinegar sauce, let it turn glossy, then toss the chicken back in.',
           "Spoon out the kids' portion, then add green chilli, Kashmiri chilli and pepper to the grown-ups' chilli chicken."],
 'story': ['Chilli chicken is the best-known dish of Indian Chinese cooking, the cuisine that grew out of the Chinese community in Kolkata: crisp-coated pieces of chicken tossed with onion, '
           'capsicum, garlic, soy sauce and plenty of chilli. It is a restaurant favourite in every Indian city, eaten as a starter or with fried rice and noodles. '
           '"Chilli chicken recipe indian style" is a breakout search on Google Trends in Canada this week (under rising searches for Indian recipes, when we checked on December 14).',
           'What we learned from the top versions: the three popular recipes we read all coat the chicken in cornstarch and flour, fry it, and toss it in a quick soy sauce with onion and capsicum '
           'at the end. <a href="https://www.indianhealthyrecipes.com/chilli-chicken-dry-recipe-indo-chinese-/" rel="noopener">Indian Healthy Recipes</a> (Swasthi) binds the coating with egg white '
           'or water, fries in about an inch of oil, and gives air-fryer and oven options. <a href="https://myfoodstory.com/easy-chinese-chilli-chicken-dry/" rel="noopener">My Food Story</a> '
           'uses a whole egg, deep-fries for 5 to 6 minutes, and stresses having everything chopped before the high-heat stir-fry starts. '
           '<a href="https://www.cookingandme.com/dry-indian-chilli-chicken-indo-chinese/" rel="noopener">Cooking and Me</a> makes a thick bajji-style batter and finishes the chicken covered on '
           'very low heat for a few minutes. Where they differ: two of the three use bottled chilli sauce and ketchup in the sauce, and the batter ranges from a light dusting to a thick coat.',
           'We read the 55 reader comments visible on those three pages. The questions that came up most were which chilli sauce to use, how to make it without egg, whether it can be shallow-fried '
           'instead of deep-fried (Cooking and Me says yes), and whether the marinated chicken can wait overnight (My Food Story says yes). Several readers wrote that their kids liked it.',
           "This version is made for a family table with a toddler. The chicken is pan-fried in a little ghee instead of deep-fried, the sauce is fresh garlic, ginger, low-sodium soy and vinegar "
           "with no bottled chilli sauce or ketchup, and all the heat goes into the grown-ups' portion after the kids' plate is served. Chicken pieces should reach "
           '<a href="https://www.canada.ca/en/health-canada/services/general-food-safety-tips/safe-internal-cooking-temperatures.html" rel="noopener">74°C (165°F)</a> inside, as Health Canada '
           'lists for poultry pieces. For little ones, <a href="https://www.healthlinkbc.ca/healthlinkbc-files/preventing-choking-babies-and-young-children-child-care-providers" rel="noopener">HealthLinkBC</a> '
           "advises offering food in small amounts and always supervising young children while they eat, so the kids' chicken is cut into thin strips. Serve it with "
           '<a href="/recipes/veg-fried-rice-indian-style-lunchbox/">Indian-style veg fried rice</a> for the full Indo-Chinese plate.']}
]

POSTS = [
{'slug': 'why-families-are-getting-smaller-we-have-seen-the-receipts',
 'title': 'Why families are getting smaller: we have seen the receipts',
 'summary': 'Four kinds of shoes for a two-year-old, and nobody has looked at college yet. What it really costs to raise a child in Canada, and why families are getting smaller.',
 'date': '2026-12-21',
 'date_label': 'December 21, 2026',
 'published': '2026-12-21T06:20:00-07:00',
 'read': '5 min read',
 'topic': 'working-mom-life',
 'image': '/images/album/cozy-sweater.jpg',
 'blocks': [('p',
             'The daycare list arrives by email. You read it on your phone in the parking lot, and then you read it again, because surely it can\'t mean all of this for one small person. Rain gear. '
             'Snow gear. Indoor shoes. Labels for the labels. And then someone at the next family dinner asks when you\'re having the second one.'),
            ('p',
             '<strong>My son needs four kinds of shoes for play school. He is two.</strong>'),
            ('yt', 'EVfKZtbs3J0', "4 kinds of shoes. 2 lunchboxes. Endless supplies. And he's two."),
            ('p',
             'A rain shoe, a snow shoe, an indoor shoe, an outdoor shoe. A change of clothes. A lunch box, and a second lunch box to hold the lunch box. A cooling pad for snacks that he will not '
             'even eat. And that\'s just a random Tuesday.'),
            ('h', 'It adds up before kindergarten'),
            ('p',
             'It\'s funny until you do the math. Statistics Canada worked out that a middle-income family with two parents and two children spends about <a '
             'href="https://www150.statcan.gc.ca/n1/pub/11-627-m/11-627-m2023054-eng.htm" rel="noopener">$293,000 on one child</a> from birth to age 17. That averages out to <a '
             'href="https://www.statcan.gc.ca/o1/en/plus/5111-how-much-do-canadian-families-spend-raising-child" rel="noopener">$17,235 a year</a>. And it is in 2017 dollars, so today\'s number '
             'is higher. Here is how the spending splits, with shares rounded:'),
            ('p', '• <strong>Housing:</strong> 29%<br>• <strong>Transportation:</strong> 20%<br>• <strong>Food:</strong> 17%<br>• <strong>Child care and education:</strong> 14%<br>• <strong>Clothing:</strong> 7%<br>• <strong>Health care:</strong> 4%<br>• <strong>Everything else:</strong> 10%'),
            ('p',
             'So the shoes are the part we laugh about. The roof, the car and the groceries are the part we don\'t. The small things just make you notice, because they show up in your bag every '
             'single morning.'),
            ('h', 'And I haven\'t even looked at college yet'),
            ('p',
             'After the supplies come the activities, the extracurricular classes, and whatever other random thing he needs to do. And then, one day, university. This year the average '
             'undergraduate tuition for a Canadian student in B.C. is <a href="https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=3710012001" rel="noopener">$7,117</a>, before rent, food or '
             'books. Have you seen what a renowned university costs on top of that?'),
            ('quote', 'You want to give them the best the world has to offer. And the world sends you an invoice, with a decimal point at a threatening location.'),
            ('p',
             'That is the squeeze so many parents feel. Nobody is asking for luxury. You want your child to be warm, dry, fed and curious, and to have the same chances as the kid at the next '
             'table. Each thing on the list is reasonable. It\'s the whole list that isn\'t.'),
            ('h', 'It\'s not that we love kids any less'),
            ('p',
             'People ask why families are getting smaller as if something went wrong with us. In 2025, Canada\'s fertility rate stayed at its lowest ever, <a '
             'href="https://www150.statcan.gc.ca/n1/daily-quotidien/260923/dq260923e-eng.pdf" rel="noopener">1.26 children per woman</a>. In B.C. it was <a '
             'href="https://infonews.ca/news/7881673/in-numbers-b-c-is-dragging-down-the-national-fertility-rate/" rel="noopener">1.04</a>. That is closer to one child than two.'),
            ('p',
             'But wanting children hasn\'t gone away. When Statistics Canada asked Canadians aged 15 to 49 about their plans, <a '
             'href="https://www150.statcan.gc.ca/n1/pub/75-006-x/2026002/article/00003-eng.htm" rel="noopener">46% said in 2024 that they want a child, or another child, some day</a>. In 2021 '
             'it was 41%. The wish went up while the births stayed at a record low.'),
            ('p',
             'So what sits in between? For a lot of young adults, money. In 2022, <a href="https://www150.statcan.gc.ca/n1/daily-quotidien/230920/dq230920a-eng.htm" rel="noopener">38% of '
             'Canadians in their twenties</a> did not believe they could afford to have a child in the next three years. It\'s not that we love kids any less. It\'s just that we have seen the '
             'receipts.'),
            ('h', 'The fair pushback'),
            ('p',
             'Our parents raised more of us with less, and they will tell you so. They\'re right that a two-year-old doesn\'t need every class and every gadget. Some of what we buy is '
             'pressure and not need, and it\'s fair to say no to that part.'),
            ('p',
             'Money isn\'t the whole story either. When the Angus Reid Institute asked Canadians who plan to stay childless why, <a '
             'href="https://www.ctvnews.ca/canada/article/two-in-three-who-plan-to-remain-childless-said-it-just-wasnt-for-them-survey-finds/" rel="noopener">two in three said it just wasn\'t for '
             'them</a>. That is a complete answer, and nobody owes the family dinner table a better one.'),
            ('p',
             'But "we managed" is not the same as "it costs the same." You can skip the extra class. You can\'t skip the roof, the groceries or the snow boots.'),
            ('h', 'If the list is on your fridge right now'),
            ('p',
             'A few things that put money back, if you live in B.C. The <a href="/news/bc-education-savings-grant-ending-2028/">B.C. education savings grant</a> puts $1,200 into a child\'s RESP '
             'without you adding a dollar, and it ends in 2028, so check your child\'s age now. The <a href="/news/canada-child-benefit-payment-dates-2027-bc/">2027 Canada Child Benefit '
             'dates</a> are out, which helps when you plan the big months. And ask your daycare which items on the list are really used before you buy the second set.'),
            ('p',
             'And the next time someone asks when the second one is coming, you\'re allowed to smile and hand them the shoe list.'),
            ('ask', 'How many shoes does your kid need?',
             'Tell me the most ridiculous thing on your daycare or play school list. And if someone keeps asking you about baby number two, send them this.')]},
{'slug': 'aurat-hi-aurat-ki-dushman-hai-women-supporting-women',
 'title': "Aurat hi aurat ki dushman hai? Different choices, same womanhood",
 'summary': "Back to work too soon, or quit your career? Every choice gets judged, often by other women. Is a woman really a woman's worst enemy? What the research says.",
 'date': '2026-12-12',
 'date_label': 'December 12, 2026',
 'read': '6 min read',
 'published': '2026-12-12T06:00:00-07:00',
 'image': '/images/album/eat-coconut.jpg',
 'blocks': [('p',
             'You go back to work a few months after the baby, and someone at the family dinner says, <em>"Itni jaldi kaam par wapas chali gayi?"</em> She went back to work so soon? '
             'Your cousin steps away from her career to raise her kids, and the same table says, <em>"Career chhod ke ghar par baith gayi."</em> She left her career to sit at home. '
             'Two opposite choices. One verdict: you are doing it wrong.'),
            ('p',
             'And very often, the voice saying it belongs to another woman. That is why so many of us grew up with the old line <em>aurat hi aurat ki dushman hai</em>: a woman is a woman\'s worst enemy.'),
            ('p', '<strong>So I asked one question: is that really true, even in 2026?</strong>'),
            ('yt', '9XZHQ0ij8iA', "Different choices. Same womanhood. We don't need to agree with every woman's choice to respect it."),
            ('h', 'Different women, same verdict'),
            ('p',
             'Look at those two comments again. One woman is judged for working. The other is judged for not working. There is no choice that escapes the comment, and that tells you the problem '
             'was never the choice.'),
            ('p',
             'The numbers say most moms hear it. In a U.S. national poll of 475 mothers of children up to age 5, the '
             '<a href="https://www.mottpoll.org/sites/default/files/documents/061917_criticizingmoms.pdf" rel="noopener">C.S. Mott Children\'s Hospital National Poll on Children\'s Health</a> '
             'found that 61% had been criticized about their parenting choices. Among those moms, the most common topics were discipline (70%), diet and nutrition (52%), sleep (46%), breast- or '
             'bottle-feeding (39%) and child care (16%). When six in ten moms of little kids are told they are doing it wrong, no single mom is the problem.'),
            ('h', "Is a woman really a woman's worst enemy?"),
            ('p',
             'Here is the surprising part. The same poll asked who the criticism came from. The top answers were the mom\'s own parents (37%), her spouse or the child\'s other parent (36%) and her '
             'in-laws (31%). Friends came in at 14%, other mothers in public at 12% and social media commenters at 7%. The judgment mostly comes from home, from men and women alike. Blaming it all on '
             '"aurat" leaves a lot of people out.'),
            ('p',
             'Researchers have also looked at the "queen bee", the woman at work who seems to pull the ladder up behind her. In a study of 63 senior policewomen in three Dutch cities, '
             '<a href="https://www.psychologicalscience.org/news/releases/the-myth-of-the-queen-bee-work-and-sexism.html" rel="noopener">reported by the Association for Psychological Science</a>, '
             'women who felt little connection to other women at work distanced themselves from them after recalling gender bias in their careers. Women who felt a strong connection did the opposite: '
             'they said they wanted to mentor other women.'),
            ('p',
             'A <a href="https://dspace.library.uu.nl/bitstream/handle/1874/334334/queen.pdf?sequence=1" rel="noopener">2016 review in <em>The Leadership Quarterly</em></a> by the same lead researcher, '
             'Belle Derks, goes further. It argues that queen bee behaviour is a result of the discrimination women face in male-dominated workplaces, not a typically feminine trait, and that the '
             'same distancing shows up in other groups that are treated unfairly. In other words, when women turn on women, it is often learned under pressure. And anything learned can be unlearned.'),
            ('h', 'Feminism was never about one right path'),
            ('p',
             'This is the heart of it. Feminism was never about one right path. It was about women getting to choose a path at all.'),
            ('p',
             'In Canada, both paths are common. <a href="https://www150.statcan.gc.ca/n1/pub/36-28-0001/2023011/article/00003-eng.htm" rel="noopener">Statistics Canada</a> reports that the '
             'employment rate of mothers aged 25 to 54 with children under 6 grew from 32% in 1976 to a peak of 72% in 2019 and 2021. So most moms of young kids work for pay, and plenty do not. '
             'Neither group is the exception, and neither one is doing womanhood wrong. I wrote more about this in '
             '<a href="/blog/real-freedom-let-women-choose-career-home-or-both/">real freedom is letting a woman choose her own life</a> and in '
             '<a href="/blog/working-mom-vs-stay-at-home-mom-guilt/">why the guilt is the same either way</a>.'),
            ('h', 'Imagine if we cheered instead of compared'),
            ('p',
             'Imagine if we cheered for each other instead of comparing. Imagine if the aunties, the cousins, and even all of us on Instagram said one thing to every woman: whatever you choose, '
             "I've got you."),
            ('p',
             'We do not need to agree with every woman\'s choice to respect it. Less comparison, less judgment, more solidarity. That is all.'),
            ('p',
             'And the cycle can break. In the Mott poll, 42% of criticized moms said the criticism made them feel unsure about their choices, and half said they avoid people who are too critical. '
             'But 56% said that after being criticized themselves, they stopped criticizing other mothers. The women who felt it are the ones who end it.'),
            ('h', 'The fair pushback'),
            ('p',
             'Not every comment is an attack. Sometimes the aunty who says "so soon?" is worried about you, and the elders who raised five kids do know things. Advice you ask for, from someone who '
             'loves you, is a gift.'),
            ('p',
             'The difference is between advice and a verdict. Even the Mott poll\'s authors suggest that family members accept that mothers may have more current information, and that "what we used '
             'to do" may not be the best advice today. Share what you know, kindly, and then let her choose. Supporting her does not mean you would make the same choice.'),
            ('p',
             'So here is my ask. Support the woman next to you, even when her path is not yours. Comment "support" if you are done judging.'),
            ('ask',
             'Which comment have you heard?',
             '"So soon?" or "why did you quit?" Tell me which one came your way and how you answered. And share this with a woman whose path looks different from yours.')]},
{'slug': '50-50-marriage-is-accounting-not-companionship',
 'title': 'A 50-50 marriage is accounting, not companionship',
 'summary': "Splitting every chore down the middle sounds fair, but real partnership is respect and flexibility: giving 70 when your partner only has 30. What Canadian data and research say.",
 'date': '2026-12-11',
 'date_label': 'December 11, 2026',
 'read': '6 min read',
 'published': '2026-12-11T08:00:00-07:00',
 'image': '/images/album/eat-pizza.jpg',
 'blocks': [('p',
             "It's 9 p.m. The kitchen is finally quiet, and you're standing at the sink doing a different kind of math. You did daycare drop-off. You booked the dentist. You did bath time. "
             "He did the groceries and took out the recycling. So who did more today? And if you're keeping that list in your head, what does it say about how the two of you are doing?"),
            ('p', 'A lot of couples are told the answer is a 50-50 marriage: split everything down the middle and nobody gets taken for granted. I see why it sounds fair. But I made a short video about this, and my line was simple.'),
            ('p', '<strong>A 50-50 marriage is accounting, not companionship.</strong>'),
            ('yt', 'dFJ5JEpL-BA', 'A 50-50 marriage is accounting, not companionship. Build a team, not a scoreboard.'),
            ('h', 'Some days you give 70. Next week it flips.'),
            ('p',
             'Real partnership is not about splitting every chore exactly in half or tracking who did more. Some days you give 70 and he gives 30. Next week it flips. That is not unfair. That is what '
             'it looks like when two people are actually carrying a family together, with all the sick days, work deadlines and sleepless nights that come with it.'),
            ('p',
             'Life with a baby or a toddler is the clearest example. When researchers at Ohio State followed 182 dual-earner couples having their first baby, '
             '<a href="https://news.osu.edu/when-the-baby-comes-working-couples-no-longer-share-housework-equally/" rel="noopener">they found</a> that after the birth, the mothers\' total daily '
             'workload went up by about 2 hours a day and the fathers\' by about 40 minutes. No couple planned that split. Life simply asked more of one person for a while. The question is what '
             'happens next: does the other person step up when it is their turn?'),
            ('h', 'Stop tracking. Start asking "what do we need right now?"'),
            ('p',
             "Real marriage isn't tracking who did more. It's asking what do we need right now. That one question changes the whole conversation, from \"I did the dishes, so you do the laundry\" to "
             '"this week is heavy for you, so I\'ve got bedtime."'),
            ('p',
             'There is research behind this. In a study summarised by the '
             '<a href="https://spsp.org/news-center/character-context-blog/keeping-score-relationship-recipe-conflict-and-dissatisfaction" rel="noopener">Society for Personality and Social '
             'Psychology</a>, 82 couples kept a daily diary for four weeks. On days with conflict, the partners who kept score felt a bigger drop in closeness. For the partners who did not keep score, '
             'a fight did not change how close they felt. The same research found that when both partners estimated their share of the chores, the two numbers added up to more than 100%. We all '
             'tend to remember our own work best.'),
            ('p',
             'The Gottman Institute, which has studied couples for decades, puts it bluntly in its list of '
             '<a href="https://www.gottman.com/blog/why-some-conventional-marriage-wisdom-is-wrong/" rel="noopener">marriage myths</a>: "Dealmaking, contracts and quid pro quo mostly operate in unhappy marriages." It also warns '
             'that tracking chores can make couples keep score, and that keeping score can lead to resentment.'),
            ('h', 'The roles don\'t matter. Respect does.'),
            ('p',
             'Maybe you lead the business while he leads bedtime. Maybe he provides while you nurture. Maybe you swap every year. Every family\'s version will look different, and none of them is the '
             'one right answer.'),
            ('p',
             'Canadian couples are already mixing things up. A <a href="https://www150.statcan.gc.ca/n1/pub/11f0019m/11f0019m2021003-eng.htm" rel="noopener">Statistics Canada study</a> of '
             '2016 and 2017 data found that children\'s bedtime activities were shared equally by 55.8% of couples, done mostly by the woman in 39.0%, and mostly by the man in 5.2%. Laundry was a '
             'different story: mostly done by the woman in 61.1% of couples.'),
            ('p',
             'And the bigger picture is still uneven. In the 2022 Time Use Survey, <a href="https://www.statcan.gc.ca/hub-carrefour/quality-life-qualite-vie/society-societe/time-use-emploi-temp-eng.htm" '
             'rel="noopener">Statistics Canada</a> found women spent an average of 3.7 hours a day on unpaid work and men 2.6. Mothers spent 7.5 hours a day caring for their children and fathers 4.9, '
             '<a href="https://www150.statcan.gc.ca/n1/pub/11-627-m/11-627-m2024041-eng.htm" rel="noopener">according to a 2024 StatCan release</a>. That is exactly why respect matters more than a '
             'fixed role. When one person keeps giving more, the other one has to see it.'),
            ('h', 'Build a team, not a scoreboard'),
            ('p',
             'A team does not ask who scored more points this week. A team asks who is open, who is tired, and who can take the next play.'),
            ('p',
             'It also seems to help with the stress. The same 2024 StatCan release found that parents who shared child care tasks equally were less likely to say they cut back on sleep (58% compared '
             'with 68%) or felt constantly stressed for lack of time (68% compared with 75%).'),
            ('h', 'The fair pushback: what about clear 50-50 boundaries?'),
            ('p',
             'The video is new, so there are no comments to draw on yet. But the pushback is easy to guess, because I asked it myself in the caption: some people prefer clear 50-50 boundaries, and '
             'that is a fair choice.'),
            ('p',
             'For a lot of moms, "be flexible" has quietly meant "you do more, forever." The numbers back that up. In the 2024 StatCan release, 64% of fathers said they shared at least half of the child '
             'care tasks equally, but only 46% of mothers said the same. If one partner is always giving 70, a clear split can feel like the only way to be seen.'),
            ('p',
             'I understand that. My point is that the flexibility only works when it actually flips. Seventy-thirty this week, thirty-seventy next week. If it never flips, the problem is not that '
             'you stopped counting. The problem is respect, and that is the conversation to have.'),
            ('p', 'So, do you agree with this mindset, or do you prefer clear 50-50 boundaries?'),
            ('ask',
             'How do you and your partner split things?',
             'Do you keep it 50-50, or does it flip week to week? Tell me what works in your home, and share this with your partner if it got you talking.')]},
{'slug': 'hana-baby-adventure-world-new-westminster-screen-free-play',
     'disclosure': 'Our visit was hosted by Hana Baby Adventure World. My opinions are my own.',
 'title': 'Hana Baby Adventure World: a screen-free weekend plan for toddlers in New Westminster',
 'summary': 'We took Azai to Hana Baby Adventure World, an indoor playground for kids 1 to 10 in New Westminster. What is there, where it is, and why screen-free play spaces help on busy weekends.',
 'date': '2026-12-10',
 'date_label': 'December 10, 2026',
 'read': '4 min read',
 'published': '2026-12-10T08:30:00-07:00',
 'image': '/images/album/swing.jpg',
 'blocks': [('p', '<em>Our visit was hosted by Hana Baby Adventure World.</em>'),
            ('p', 'If you have a toddler, you know the weekend question: what are we doing today? Kids get bored fast, and keeping them off screens can be a real challenge. That is why I like having a few places like this on our list.'),
            ('p', 'Screen-free does not have to be a struggle. What I look for is simple: a space where little ones can explore, learn and build some independence, all while having a fun time. So for one of our weekend plans, we took Azai to Hana Baby Adventure World in New Westminster.'),
            ('ig', 'https://www.instagram.com/reel/DgqBcfCMnnL/', 'Watch the Reel on Instagram'),
            ('p', 'In the Reel you can see Azai in the ball pit and around the slides and play structures. It is local, it is convenient, and it is made for curious kids.'),
            ('h', 'What is there'),
            ('p', 'According to <a href="https://www.hanababyworld.com/" target="_blank" rel="noopener">Hana Baby\'s website</a>, the playground is for children aged 1 to 10. It has an ocean ball pit, a ceramic sand pit (they say it was the first indoor playground in Vancouver to have one), scenario-based play areas, a parent-child hall and a party room for birthdays and other events.'),
            ('h', 'Where it is and planning your visit'),
            ('p', 'Hana Baby Adventure World is on the second floor of Royal City Centre, #251-610 6th St, New Westminster. <a href="https://yvrmama.com/hanababy-world-indoor-play-space-new-west/" target="_blank" rel="noopener">YVR Mama\'s review</a> notes four hours of free parking at the mall and a stroller-friendly elevator up to the play space.'),
            ('p', 'Hours and admission can change, so check <a href="https://www.hanababyworld.com/" target="_blank" rel="noopener">hanababyworld.com</a> before you go. Party room bookings are made through their site.'),
            ('h', 'Why screen-free play matters at this age'),
            ('p', 'The <a href="https://cps.ca/en/documents/position/screen-time-and-young-children" target="_blank" rel="noopener">Canadian Paediatric Society</a> recommends no screen time for children under 2, other than video chatting, and less than one hour a day for children aged 2 to 5. On a long weekend at home, that is easier said than done. Having a place to go where play is the whole point makes it a lot easier.'),
            ('faq', [('What ages is Hana Baby Adventure World for?', 'Children aged 1 to 10, according to Hana Baby\'s website.'),
                     ('Where is Hana Baby Adventure World?', 'On the second floor of Royal City Centre, #251-610 6th St, New Westminster, BC.'),
                     ('Is it good for toddlers?', 'YVR Mama\'s reviewer said it is best suited to toddlers and kids up to 5. Azai is 2, and you can see him in the ball pit and on the slides in the Reel.'),
                     ('Can you book a birthday party there?', 'Yes. Hana Baby has a party room, and bookings are made through their website.')]),
            ]},
{'slug': 'raise-your-girls-to-choose-raise-your-boys-to-respect-it',
 'title': 'Raise your girls to choose. Raise your boys to respect that choice.',
 'summary': 'What we teach our sons matters as much as what we tell our daughters. On raising a generation that supports her ambition and honours her softness, with what UBC research and Statistics '
            'Canada show about who kids watch at home.',
 'date': '2026-12-07',
 'date_label': 'December 7, 2026',
 'read': '6 min read',
 'published': '2026-12-07T06:20:00-07:00',
 'image': '/images/album/wedding-veil.jpg',
 'blocks': [('p',
             'Your little one is on the kitchen floor with a toy pot, stirring nothing, very seriously. Later they push a car across the rug and make the engine sound. They are not just playing. '
             'They are copying. Kids learn what grown-ups do by watching who does it.'),
            ('p',
             'We spend a lot of time talking about what we will tell our daughters. We talk much less about what we will teach our sons. And that is the half of the conversation I wanted to start '
             'with my latest short video.'),
            ('p', 'My line was simple: raise your girls to choose, and raise your boys to respect that choice.'),
            ('yt', 'slmV2qqOtxs', 'Raise your girls to choose and raise your boys to respect that choice'),
            ('h', 'What I would tell a daughter'),
            ('p', 'If I had a daughter, I would tell her that she can be the CEO, or a stay-at-home mom, or both. And she never has to owe anyone an explanation for it.'),
            ('p',
             'That last part matters. A lot of women do make their own choice, and then spend years defending it: to relatives, to colleagues, to other moms. I wrote more about that in <a '
             'href="/blog/real-freedom-let-women-choose-career-home-or-both/">real freedom is letting a woman choose her own life</a>. A choice you have to keep explaining does not feel like a free '
             'one.'),
            ('h', 'What I am teaching my son'),
            ('p', 'I have a son, and this is what I want him to learn: respect the choice the woman in his life makes. Whatever it is. Support her ambition. Honour her softness.'),
            ('p',
             "Both of those, together. Ambition and softness are not opposites, and a woman should not have to give up one to be taken seriously for the other. In my caption I put it this way: let's "
             'build a generation where her ambition is supported and her softness is honoured.'),
            ('p', 'Respect is not only something you say, though. It shows up in who stands up to clear the table, who remembers the daycare form, who gets up when the baby cries.'),
            ('h', 'Kids learn it from what they see at home'),
            ('p',
             'There is research on this from right here in Vancouver. A University of British Columbia team led by psychology researcher Alyssa Croft studied 326 children aged 7 to 13 and at least '
             'one parent in each family. <a href="https://www.psychologicalscience.org/news/releases/dads-who-share-the-load-bolster-daughters-aspirations.html" rel="noopener">As the Association for '
             "Psychological Science reported</a>, the strongest predictor of daughters' own career ambitions was how their fathers handled household chores."),
            ('p',
             'Even when fathers said they believed in gender equality, if the chores at home still followed the traditional split, their daughters were more likely to picture themselves in '
             "traditionally female jobs. The researchers' takeaway was that talking about equality is important, but fathers also have to live it at home, because their daughters are watching."),
            ('p',
             'The sons are watching too. A boy who grows up seeing his dad cook, fold laundry and do bedtime learns that this is simply what men do. He does not need a lecture about respect later. '
             'He has already seen it.'),
            ('h', 'Where Canadian homes are today'),
            ('p',
             'We are not starting from zero. In 2020, <a href="https://www.statcan.gc.ca/o1/en/plus/196-do-your-chores" rel="noopener">Statistics Canada</a> found that 68% of Canadians were '
             'satisfied with how household tasks were shared with their spouse or partner. Doing the dishes (45%) and housework (43%) were the tasks most likely to be shared equally.'),
            ('p',
             'But the same release found that women were nearly twice as likely as men to be dissatisfied with how chores were shared (16% compared with 9%), whether or not they were doing paid '
             'work. Early in the pandemic, women were more likely to be the ones preparing meals (48%) and doing the laundry (56%).'),
            ('p',
             'Care works the same way. In 2022, <a href="https://www150.statcan.gc.ca/n1/daily-quotidien/221108/dq221108b-eng.htm" rel="noopener">Statistics Canada</a> reported that 52% of women '
             'aged 15 and older provided some form of care to children or to adults who needed it, paid or unpaid, compared with 42% of men. Women were also more likely to report negative effects '
             'from caregiving, like feeling tired, worried or anxious.'),
            ('p',
             'So when I say the next generation should not have to fight for the choices we are fighting for today, this is what I mean. Our sons will be the partners, co-parents and managers of the '
             'next generation of women. What they see at home now is what they will think is normal then.'),
            ('h', 'The fair pushback'),
            ('p',
             'The video is new, so there is no comment section to draw on yet. But there is an obvious pushback, and it deserves a fair hearing: saying "raise your boys to respect her choice" is '
             'easy. Living it is harder, because most of us are still working out our own split at home, and the research above says kids copy what we do, not what we say.'),
            ('p',
             'There is a second one worth naming. In the UBC study, being a stay-at-home mom was listed among the traditionally female paths daughters were more likely to picture. Some people read '
             'findings like that as saying the career path is the "better" one. That is not my point. A daughter who chooses to stay home after seeing real options has made a choice. A daughter who '
             'never saw any other option did not get one. The difference is the choice.'),
            ('p', 'Raise your girls to choose. Raise your boys to respect that choice. And then let them watch us do it.'),
            ('ask',
             'What are you teaching your kids about this?',
             'Is it something you say out loud, or something they see at home? Tell me what you want your son or daughter to learn about choices, and what you are still working on.')]},

{'slug': 'mother-in-law-is-not-your-postpartum-plan',
 'title': 'Your mother-in-law is not your postpartum plan',
 'summary': 'In many desi homes the plan for a new baby is "his mom is coming to help". Why the husband has to be at the centre of postpartum support, with what Canadian parental leave data shows.',
 'date': '2026-12-06',
 'date_label': 'December 6, 2026',
 'read': '6 min read',
 'published': '2026-12-06T06:20:00-07:00',
 'image': '/images/album/pregnant-market.jpg',
 'blocks': [('p',
             'The due date is circled on the calendar. The crib is built. Someone asks how you are going to manage those first weeks with a newborn, and the answer comes out before you even think '
             'about it: "His mom is coming to help." Everyone nods. It sounds like a plan.'),
            ('p',
             'In a lot of South Asian families, that is simply how it goes. Saasu maa flies in or moves in, and the whole family relaxes, because the baby will be in experienced hands.'),
            ('p',
             'I made a short video about this, because I see it all the time, and my point was simple: your mother-in-law can be a bonus. She cannot be the plan.'),
            ('yt', 'xihYjMC7PNs', 'Your mother-in-law is not your postpartum plan'),
            ('h', '"Saasu maa is coming to help." But is that actually help?'),
            ('p',
             'I get why families do it. In Indian culture, that is just what happens when a baby is coming, and a lot of that comes from love. But look at what actually happens in many homes. '
             'Saasu maa comes, she takes over the kitchen, she holds the baby, and everyone assumes it is handled.'),
            ('p',
             'The question nobody asks is: handled for whom? The kitchen is running and the baby is being held, but the new mom is still the one who is healing. The plan was built around the '
             'baby and the house, not around her.'),
            ('h', 'When his mom steps in, he steps back'),
            ('p',
             'Here is the part nobody says out loud. When his mom is the primary support, he steps back. In his mind, the women have it covered.'),
            ('p',
             'And the numbers show how easy it still is for dads to stay on the sidelines, even in Canada. In its <a href="https://www150.statcan.gc.ca/n1/daily-quotidien/251029/dq251029a-eng.htm" '
             'rel="noopener">2024 Employment Insurance Coverage Survey</a>, Statistics Canada found that 51.9% of the spouses or partners of new parents (the vast majority of them fathers) had claimed '
             'or planned to claim paternity or parental benefits. That is up from 46.6% in 2022, which is real progress. But it also means close to half did not. And the ones who did took an average '
             'of 9.6 weeks, compared with an average parental leave of 12.1 months for the surveyed parents, who were mostly mothers.'),
            ('p',
             'So even when dads take leave, it is usually short. If his mom is also in the house doing everything, it becomes very easy for those weeks to turn into "she has got it" weeks.'),
            ('h', 'Healing, hormones and a second job'),
            ('p',
             'Now think about where the new mom is. You are postpartum. You are healing. You are hormonally all over the place. And on top of that, you are managing the relationship with your '
             'mother-in-law.'),
            ('p',
             'That means navigating her opinions about feeding. About how you are holding the baby. About what you should be eating. Every one of those conversations takes energy, and you have to '
             'keep the peace while you have it.'),
            ('p',
             'That is not rest. That is a second job. I wrote about the mental load moms carry in <a href="/blog/touched-out-moms-mental-load-at-night/">touched out</a>, and this is the same thing in '
             'its most intense form: one more person whose feelings you are managing, at the exact time you have the least left to give.'),
            ('h', 'Put your husband at the centre of the plan'),
            ('p',
             'Your postpartum plan needs your husband at the centre. Not outsourced. Not delegated to his mother. Him.'),
            ('p',
             'In Canada, the system is actually built to make room for that. Outside Quebec, <a href="https://www.canada.ca/en/services/benefits/ei/ei-maternity-parental.html" rel="noopener">EI '
             'parental benefits</a> can be shared between parents. Standard parental benefits go up to 40 weeks, but one parent cannot receive more than 35 of them, and extended benefits go up to 69 '
             'weeks, with a 61-week limit for one parent. In other words, some of those weeks only exist if the second parent takes them. Parents can take their weeks at the same time or one after '
             'the other.'),
            ('p',
             'Not every family can afford for both parents to be on a reduced income at once, and EI pays a portion of your earnings, not all of it. But it is worth sitting down together before the '
             'baby comes and asking honestly: what will he do, and when? Night feeds, diapers, cooking, the laundry, being the one who answers relatives at the door. Write it down. That is a plan.'),
            ('p',
             'If his mom comes too, wonderful. She can be the bonus that makes the hard weeks easier. She just cannot be the reason he does not have to show up.'),
            ('h', 'The fair pushback'),
            ('p',
             'Most of the comments on the video agreed, and a few were from moms describing their own experience. One mom said her first baby came with her mother-in-law in the house and it was very '
             'difficult, and her second, with just her partner, was calm and peaceful for both of them. Another said this is the reality in so many homes, and new mothers suffer in silence.'),
            ('p',
             'Not everyone agreed, and those views deserve a fair hearing. One viewer pointed out that many husbands only get a week or two off work, that not every family can afford a cook or a '
             'maid, and that a mother-in-law who comes to help should not be treated like a servant. Another said she comes with real experience of raising children, and that children should grow '
             'up close to their elders.'),
            ('p',
             'Both of those things are true. A mother-in-law who comes to help is giving something real, and she deserves respect and thanks for it. Grandparents matter. And a lot of fathers really '
             'do not get much time off. But none of that changes my point. Experience in the house is not the same as the husband stepping up. Respecting her help and expecting him to be at the '
             'centre are not opposites. The best postpartum homes probably have both.'),
            ('p', 'Your mother-in-law can be a bonus. She cannot be the plan.'),
            ('ask', 'Who was at the centre of your postpartum?', 'Your husband, your mom, your mother-in-law, or mostly you? Tell me how those first weeks really looked at your house, and what you would plan differently.')]},

{'slug': 'real-freedom-let-women-choose-career-home-or-both',
 'title': 'Real freedom is letting a woman choose her own life',
 'summary': 'Business owner, stay-at-home mom or a couple who flips the roles: why equality is not one mold for every woman, with what Statistics Canada says about how families really live.',
 'date': '2026-12-06',
 'date_label': 'December 6, 2026',
 'read': '6 min read',
 'published': '2026-12-06T06:30:00-07:00',
 'image': '/images/album/sunglasses-son.jpg',
 'blocks': [('p',
             'You tell someone you are going back to work after maternity leave, and you can see them decide what kind of mother you are. You tell someone else you are staying home with the '
             'kids for a few years, and you watch them decide what kind of woman you are. Either way, somebody has an opinion about the life you picked.'),
            ('p', 'We say women today are free. But a lot of the time, we have only swapped one checklist for another.'),
            ('p',
             'I said it in a short video, and I will say it again here: real freedom isn\'t forcing every woman into the same mold. It\'s letting her choose her own life.'),
            ('yt', 'yCUuHtDD-oo', 'Stop telling women what modern freedom should look like'),
            ('h', 'Equality does not mean identical lives'),
            ('p',
             'Here is my unpopular opinion. Equality doesn\'t mean men and women have to live identical lives. We are biologically different in important ways, including our reproductive '
             'biology. But that doesn\'t make one gender more valuable than the other.'),
            ('p',
             'Different is not less. A woman can carry a baby, take time off to recover and feed that baby, and still be every bit as capable, ambitious and valuable as any man in her office. '
             'Admitting that our lives look different is not the same as saying we are worth less.'),
            ('p',
             'And the numbers show how much women\'s lives in Canada have already changed. <a '
             'href="https://www.statcan.gc.ca/o1/en/plus/8654-women-own-one-five-canadian-businesses-and-are-seeing-faster-wage-growth-gaps-progress" rel="noopener">Statistics Canada</a> '
             'reports that the labour force participation rate for women aged 15 and older grew from 45.7% in 1976 to 61.2% in 2024. Women have more options today than our mothers did. The '
             'question is whether we are allowed to actually use them.'),
            ('h', 'If she wants to build a business, back her'),
            ('p',
             'A woman who wants to build a business should be supported. Not questioned about who will look after the kids, not told she is "doing too much", not made to feel selfish for '
             'wanting something of her own.'),
            ('p',
             'According to the same <a '
             'href="https://www.statcan.gc.ca/o1/en/plus/8654-women-own-one-five-canadian-businesses-and-are-seeing-faster-wage-growth-gaps-progress" rel="noopener">Statistics Canada '
             'release</a>, in the third quarter of 2025 there were just over 1 million private sector businesses in Canada, and 20.9% of them were majority-owned by women. That is about one in '
             'five. Most of those owners said they were optimistic about the year ahead. So the women building something are out there. They need fewer raised eyebrows and more people in '
             'their corner.'),
            ('h', 'If she wants to stay home, respect her'),
            ('p',
             'A woman who wants to stay home and raise her children should be respected too. Not pitied, not called "just a housewife", and not treated like she gave up on herself. I wrote '
             'about this in <a href="/blog/stop-saying-just-a-housewife-homemaker-worth/">stop saying "just a housewife"</a>, because running a home is real work, even when nobody pays for '
             'it.'),
            ('p',
             'Staying home is also a choice fewer families can make now. As <a '
             'href="https://globalnews.ca/news/2072836/modern-family-dual-incomes-the-norm-stay-at-home-dads-on-rise/" rel="noopener">Global News reported</a> from Statistics Canada data in '
             '2015, the number of single-earner families with a stay-at-home parent fell from 1.5 million in 1976 to 500,000 in 2014. Two incomes became the norm. That makes the women who do '
             'stay home a smaller group, and smaller groups are easier to judge. They deserve the same respect as the woman in the boardroom.'),
            ('h', 'Traditional roles or reversed roles: their call'),
            ('p',
             'If a couple chooses traditional roles, that should be their choice. If they reverse their roles, that should be their choice as well.'),
            ('p',
             'Reversed roles are not just an idea. The same <a href="https://globalnews.ca/news/2072836/modern-family-dual-incomes-the-norm-stay-at-home-dads-on-rise/" '
             'rel="noopener">Statistics Canada data</a> showed that more than one in ten stay-at-home parents were fathers, compared with just two per cent in 1976. Some families have the dad at '
             'home. Some have the mom at home. Many have both parents working. None of them owe the rest of us an explanation.'),
            ('p',
             'Which is really my whole point: in my caption I wrote that forcing every woman into the same mold isn\'t equality. It\'s just a new set of expectations to satisfy. Whether the '
             'expectation is "stay home" or "never stay home", it is still somebody else deciding for her.'),
            ('h', 'The fair pushback'),
            ('p',
             'Not everyone agrees with this view, and the other side deserves a fair hearing. In 2005, the American lawyer and writer Linda Hirshman published an essay called "Homeward Bound" in '
             'The American Prospect. As her <a href="https://en.wikipedia.org/wiki/Linda_Hirshman" rel="noopener">Wikipedia biography</a> summarises it, she was worried that highly educated women '
             'were leaving their careers after marriage to become homemakers, and she argued that this was a socially harmful choice because it meant fewer women in positions of influence.'),
            ('p',
             'I understand that worry. When fewer women are at the top, decisions get made without us. But I don\'t think the answer is to tell individual women which life is the "right" one. '
             'The answer is to make both paths possible and respected, so that a woman who steps back for a few years can step forward again, and a woman who never steps back isn\'t made to '
             'feel guilty for it. I talked about that guilt in <a href="/blog/working-mom-vs-stay-at-home-mom-guilt/">working mom vs stay-at-home mom</a>.'),
            ('p',
             'One viewer left a comment saying they had finally found a real definition of feminism. That is how I see it too. It was never about competing with men, as I said in <a '
             'href="/blog/real-empowerment-self-worth-not-competing-with-men/">real empowerment is owning your self-worth</a>. It is about choice.'),
            ('p',
             'Real freedom isn\'t forcing every woman into the same mold. It\'s letting her choose her own life. And then respecting what she chooses.'),
            ('ask', 'What did you choose?', 'Career, home, both, or roles flipped at your house? Tell me what you chose and the comment you hear most about it.')]},

{'slug': 'beauty-standards-marriageable-women-break-the-cycle',
 'title': 'Skin colour, weight, glasses: stop making girls "marriageable"',
 'summary': 'From a young age, girls are told to look fairer, thinner or more "marriageable". What the research says about colourism and body image, and how moms can break the cycle.',
 'date': '2026-12-04',
 'date_label': 'December 4, 2026',
 'read': '6 min read',
 'published': '2026-12-04T06:00:00-07:00',
 'image': '/images/album/sweater-portrait.jpg',
 'blocks': [('p',
             'A relative visits, looks at your daughter and says it kindly, almost like advice. "She should stay out of the sun." Or "She has such a pretty face, if only she lost a little weight." '
             'Or "Get her contact lenses before the rishta talks start." Nobody at the table means harm. Everyone nods. And a little girl learns that something about her needs fixing before she is '
             'good enough.'),
            ('p', 'Most of us heard some version of this growing up. The scary part is how easily we repeat it.'),
            ('p',
             "I shared a short video about this, and in the caption I put it as plainly as I could: a woman's skin colour, weight, acne, body hair, glasses, clothes, or the way she speaks should "
             'never determine her worth.'),
            ('yt', 'v93QfTJ6Tc8', "Maybe it's time we break that cycle: a woman's worth was never up for negotiation"),
            ('h', 'The list of things to "fix" starts early'),
            ('p',
             'As I wrote in the caption, from a young age women are made to feel that something about them needs to change: to look prettier, to be more acceptable, or to become more "marriageable". '
             'It is rarely one big comment. It is a hundred small ones about complexion, weight, hair, skin and the way she talks, collected over years.'),
            ('p',
             "This is not only a South Asian problem, but research shows how deep it runs. In 2017 Dove published a global report on girls' body image, based on interviews with more than 5,000 girls "
             'aged 10 to 17 in 14 countries. As <a '
             'href="https://www.huffingtonpost.co.uk/entry/more-than-half-of-girls-have-low-body-esteem-and-its-holding-them-back-from-key-opportunities_uk_59d399eae4b048a443254564" '
             'rel="noopener">HuffPost UK reported</a>, 54% of the girls did not have high body esteem, and almost 6 in 10 had avoided an activity because of the way they look. Girls with low body '
             'esteem also said they felt extra pressure to get good grades, to get married and to never make mistakes.'),
            ('p', 'Read that last part again. When a girl does not feel good about how she looks, the pressure to be "good enough" spills into everything else, including marriage.'),
            ('h', '"Fair, slim, homely": the matrimonial checklist'),
            ('p', 'In our community, the word "marriageable" carries a lot of weight. Anyone who has seen a matrimonial ad or a biodata knows the words that keep showing up next to a woman\'s name.'),
            ('p',
             'Researchers at Duke University, T. Jerome Utley and William Darity, studied the marriage ads in one Sunday edition of the Times of India from March 2013. Their paper, <a '
             'href="https://ideas.repec.org/a/spr/blkpoe/v43y2016i2d10.1007_s12114-016-9233-x.html" rel="noopener">"India\'s Color Complex: One Day\'s Worth of Matrimonials"</a>, found that skin '
             'shade was described far more often in ads placed by brides or their families than in ads placed by grooms or their families. And whenever complexion was mentioned, it was lighter skin '
             'being offered or asked for. The authors describe lighter skin as working like a form of capital for women in the marriage market.'),
            ('p',
             'Even big brands have had to face this. In 2020, Hindustan Unilever <a '
             'href="https://www.hul.co.in/news/press-releases/2020/huls-flagship-skin-care-brand-fair-lovely-to-be-known-as-glow-lovely/" rel="noopener">announced</a> that its Fair &amp; Lovely skin '
             'cream would be renamed Glow &amp; Lovely. A new name on a tube is a small step. The comments at family functions are a lot harder to rename.'),
            ('h', 'We pass it on without realising it'),
            ('p', 'This is the part of my caption I care about most: often, we pass these same insecurities and expectations to the next generation without even realising it.'),
            ('p',
             'Nobody sits down and decides to give their daughter a complex. It happens in passing. A mom who was told to stay out of the sun says the same thing at the park. An aunty who was teased '
             'about her weight jokes about a niece\'s second helping. A grandmother who was rejected over glasses suggests lenses "just for the photos". Each of them is repeating what was done to '
             'her.'),
            ('p',
             'The Dove report found a hopeful flip side too. Among girls with high body esteem, about 8 in 10 said they think they are beautiful even if they look different from what they see in the '
             'media. Among girls with low body esteem, it was about 1 in 10. How a girl feels about herself changes how much those outside messages can hurt her.'),
            ('h', 'What breaking the cycle can look like'),
            ('p', "In my caption I said it simply: maybe it's time we break that cycle. Here is what that can mean at home, in plain terms:"),
            ('p',
             '• <strong>Drop the "if only".</strong> "Such a pretty face, if only..." is never a compliment. Leave the sentence at the face, or better, talk about something she did.<br>• '
             '<strong>Stop rating complexion.</strong> No "fair", "dusky" or "dark" as a description of a child\'s value, not even as a joke.<br>• <strong>Watch how we talk about our own '
             'bodies.</strong> Kids hear us criticise ourselves in the mirror, and they learn the script.<br>• <strong>Step in at family gatherings.</strong> A calm "She\'s perfect as she is" '
             'changes the room more than we think.<br>• <strong>Praise what she can do.</strong> Her ideas, her kindness, her effort, her jokes.'),
            ('p',
             'None of this needs a big speech. It needs a lot of small moments that tell her the opposite of what we were told. If "log kya kahenge" is what keeps those comments going, I wrote about '
             'that too in <a href="/blog/log-kya-kahenge-stop-letting-it-decide-for-women/">stop letting "log kya kahenge" decide for women</a>. And the same thing happens at work, which I talked '
             'about in <a href="/blog/skills-over-looks-women-at-work/">stop judging women at work by how they look</a>.'),
            ('h', 'The fair pushback'),
            ('p',
             'Some people will say this is overthinking it, and that families comment on looks because they care and want their girls to have the best chances. The intention often is care. But when '
             'care keeps arriving as a list of things to change, what a girl hears is that she is not enough as she is.'),
            ('p',
             'Others will say looking after yourself is not a bad thing. Absolutely. Wanting to feel good in your skin, wear what you love or be strong and healthy is your choice. The problem starts '
             'when her worth, or her chances at marriage, depend on it.'),
            ('p',
             "As I wrote: let's raise women who feel confident in their own skin, who don't have to earn acceptance by changing themselves, and who know that their worth was never up for "
             "negotiation. Women don't need more pressure. They need more spaces where they can simply be themselves."),
            ('ask', 'What were you told to change?', 'Tell me one comment about your looks that stayed with you, and what you want your kids to hear instead.')]},

{'slug': 'stop-saying-just-a-housewife-homemaker-worth',
 'title': 'Stop saying "just a housewife." Her work runs the house.',
 'summary': 'A homemaker manages a budget, a schedule, a kitchen, emotions and homework, unpaid and unseen. What Statistics Canada says that work is worth, and why it deserves respect.',
 'date': '2026-12-03',
 'date_label': 'December 3, 2026',
 'read': '5 min read',
 'published': '2026-12-03T06:00:00-07:00',
 'image': '/images/aanchal-kitchen.jpg',
 'blocks': [('p',
             'Someone at a family dinner asks what she does. She says she stays home with the kids, and the reply comes back with a little shrug: "Oh, so you\'re just a housewife." Nobody at that '
             "table saw her morning. The lunch boxes, the doctor's appointment she booked, the bill she caught before it went overdue, the meltdown she calmed at the door, the homework she checked, "
             "the grocery list she planned around a budget that doesn't stretch as far as it used to."),
            ('p', 'All of that disappears inside one small word: <em>just</em>.'),
            ('p',
             'I made a short video about this because I wanted to say it plainly. Stop saying "just a housewife." She manages a budget, a schedule, a kitchen, emotions and homework. She is unpaid, '
             'unthanked and unseen.'),
            ('yt', 'S4-70ChYdOw', 'Stop saying "just a housewife": respect the woman who runs your home'),
            ('h', 'Running a home is not "doing nothing"'),
            ('p',
             "As I wrote in the caption, running a home isn't doing nothing. It's doing everything, every single day. Think about the jobs hidden inside it: crisis manager, financial planner, cook, "
             "nurse, tutor, driver, scheduler, and the person who remembers everyone's everything. Homemakers hold the whole family together, and they never clock out."),
            ('p',
             'The reason it gets called "nothing" is simple. There is no payslip. Our culture tends to measure work by what it pays, so work that pays nothing gets treated like it is worth nothing.'),
            ('h', 'What the numbers say it is worth'),
            ('p',
             'In my video I said that if this work had to be paid for, it would cost lakhs. In Canada we can actually put a number on it. Statistics Canada <a '
             'href="https://www150.statcan.gc.ca/n1/daily-quotidien/220317/dq220317b-eng.htm" rel="noopener">estimated the value of unpaid household work</a> such as cooking, cleaning and caring for '
             "children. If every household had to hire people at market rates to do that work, it would have cost $581.6 billion in 2019, or 25.2% of the country's GDP. That works out to about "
             '$23,240 for every person in Canada.'),
            ('p',
             'Using a second method, which counts what people could have earned in paid work instead, Statistics Canada put the value even higher: $860.2 billion, or 37.2% of GDP. By that measure, '
             'unpaid household work was worth more than the manufacturing, wholesale and retail industries put together.'),
            ('p', 'So when someone says a homemaker "doesn\'t contribute", the honest answer is that she contributes something the economy would struggle to pay for. '
             'I wrote about the guilt on both sides of this choice in <a href="/blog/working-mom-vs-stay-at-home-mom-guilt/">working mom or stay-at-home mom, the guilt is the same</a>.'),
            ('h', 'And most of it is done by women'),
            ('p',
             'The same Statistics Canada study found that once children arrive, the gap grows. In households with two partners, women without children did an average of 57.4% of the hours of unpaid '
             'household work. Women with children did 60.5%.'),
            ('p',
             'A later <a href="https://www150.statcan.gc.ca/n1/pub/36-28-0001/2023002/article/00001-eng.htm" rel="noopener">Statistics Canada report</a> on women\'s contribution to the economy noted '
             'that women do about 60.1% of the hours of unpaid household work. Their share of its dollar value comes out a little lower, between 56.7% and 57.9%, because the jobs women usually do at '
             'home, like cleaning and caregiving, are also the ones that are paid less in the market. Even when we try to value it, her work gets valued less.'),
            ('h', 'A paycheque is not the only measure of worth'),
            ('p', 'This is the line I keep coming back to. A paycheque is one way to measure work. It is not the only one, and it was never the right one for the work that keeps a family running.'),
            ('p',
             'Her work holds up the entire house. When she is sick for two days, everyone feels it. The fridge empties, the schedule falls apart, the kids feel unsettled. That is what it looks like '
             "when something essential stops. We just don't notice it while it is working."),
            ('p',
             'In a lot of South Asian families, this was the work of our mothers and grandmothers, usually done without anyone saying thank you. Respecting homemakers today is a small way of '
             'respecting them too.'),
            ('h', 'Respect her like the woman in the boardroom'),
            ('p',
             'I work full time and I run a home, and I am not saying one choice is better than the other. I am saying they deserve the same respect. Respect the woman who runs the house exactly like '
             'the one who runs the boardroom.'),
            ('p', 'What that can look like in real life:'),
            ('p',
             '• Drop the word "just". "She runs our home" is more accurate.<br>• Notice the invisible work out loud: the appointment booked, the form filled, the fight avoided.<br>• Share the load '
             'instead of "helping". In a home, everyone who lives there is part of the team.<br>• Say thank you, specifically. "Thank you for sorting out the school forms" lands better than a '
             'general one.'),
            ('h', 'The fair pushback'),
            ('p',
             "Some people will say that putting a dollar value on care makes it sound like a transaction, and that a mother's love can't be priced. That is true. The point of the numbers is not to "
             'turn family into a business. It is to show, in the language our society takes seriously, that this work is real and that it matters.'),
            ('p', 'Others will say plenty of men run homes too. Absolutely, and they deserve the same respect. The data just tells us that, in most homes, it is still women carrying more of it.'),
            ('p', 'So, as I said in the video: tag a homemaker who deserves some flowers today.'),
            ('ask', 'Who runs your home?', 'Tell me about the homemaker in your life, your mom, your mother-in-law, or you, and one thing she does that nobody sees.')]},

{'slug': 'stop-copying-men-in-the-gym-womens-fitness',
 'title': 'Ladies, stop copying men in the gym',
 'summary': "Your body isn't a smaller version of a man's. What the research says about women and training, protein and the menstrual cycle, and why one-size-fits-all fitness rules fall short.",
 'date': '2026-12-03',
 'date_label': 'December 3, 2026',
 'read': '5 min read',
 'published': '2026-12-03T06:05:00-07:00',
 'image': '/images/album/family-beach.jpg',
 'blocks': [('p',
             'You finally get an hour to yourself, so you head to the gym with a plan you found online. Same sets, same reps, same protein shake, same supplements as the guy who wrote it. A few '
             "weeks in, you're tired, sore in ways that don't feel right, and wondering why it isn't working for you the way it worked for him."),
            ('p', "Maybe it's because that plan was never written for your body."),
            ('p', "That's what I said in one of my videos: stop copying men in the gym. Ladies, your body is not a smaller version of a man's body. So why are you copying everything he does?"),
            ('yt', 'xrrJcc8Kv3c', 'Stop copying men in the gym: train smarter and stop following rules never designed around you'),
            ('p',
             "As I wrote in the caption, your body isn't a copy-paste project. Fitness is not a one-size-fits-all formula. Here is what I meant, point by point, and what the research says. I'm a mom "
             'who talks about postpartum fitness, not a doctor or a dietitian, so treat this as a starting point for your own questions, not medical advice.'),
            ('h', 'Many fitness "rules" were built on men'),
            ('p',
             'There is a real reason so much fitness advice feels like it was written for someone else. A study called <a '
             'href="https://researchportal.northumbria.ac.uk/en/publications/invisible-sportswomen-the-sex-data-gap-in-sport-and-exercise-scie/" rel="noopener">"Invisible Sportswomen"</a> looked at '
             '5,261 sport and exercise science papers published between 2014 and 2020. Only 6% studied women only, while 31% studied men only. Across all of those papers, 66% of the participants '
             'were men and 34% were women.'),
            ('p',
             'The authors concluded that many findings in sport and exercise science might only apply to one sex. So when I say "stop following rules that were never designed around you", that is '
             'not just a feeling. A lot of the rules really were tested mostly on men.'),
            ('h', "You don't automatically need what he needs"),
            ('p',
             "In the video I said you don't automatically need the same calories, the same supplements or the same training as a man. Your nutrition should reflect your body, your activity and your "
             'goals. Not his body, not his goals, and not whatever is trending this week.'),
            ('p',
             'For a busy mom, "your activity" is a big one. Your day might include a full-time job, carrying a toddler, a school run and a workout squeezed in before everyone wakes up. That is a '
             'very different day from the person who wrote the program. If finding the time is the hard part, I shared how moms <a href="/blog/moms-dont-find-time-to-work-out-we-steal-it/">steal '
             'time to work out</a>.'),
            ('h', "No, women don't universally need less protein"),
            ('p',
             'This one surprises a lot of women. Many of us grew up thinking protein is a "guy thing", or that women need much less of it. The official numbers tell a different story. In Health '
             'Canada\'s <a href="https://www.canada.ca/en/health-canada/services/food-nutrition/healthy-eating/dietary-reference-intakes/tables/reference-values-macronutrients.html" '
             'rel="noopener">Dietary Reference Intakes</a>, the recommended protein intake for adults aged 19 to 50 is the same for men and women: 0.80 grams per kilogram of body weight per day.'),
            ('p',
             'The table does list a lower total in grams for women, but that is because it uses a lighter reference body weight, not a different rule. Per kilo, it is the same. How much you '
             'personally need depends on your body, how active you are and your stage of life, which is exactly why a registered dietitian or your doctor is the right person to ask for your number.'),
            ('h', 'You may not have to change everything when your hormones change'),
            ('p',
             'The opposite mistake is also out there: the idea that you have to rebuild your whole workout every week of your cycle. In my video I said you may not have to change your workout every '
             'time your hormones change, and the research is closer to that than social media suggests.'),
            ('p',
             'A 2020 <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC7497427/" rel="noopener">review in Sports Medicine</a> looked at 78 studies on the menstrual cycle and exercise performance. It '
             'found that performance might be only trivially lower in the early part of the cycle. Because the effect was so small and the studies varied so much, the authors said general rules '
             "can't be made. Instead, they recommended a personal approach based on how each woman actually responds."),
            ('p',
             'That matches what I meant: your workouts need to account for recovery, any symptoms you have, and your lifestyle. If you feel flat on certain days, adjust. If you feel strong, train. '
             'Listen to your own body instead of a rigid calendar.'),
            ('h', 'Train smarter, fuel better'),
            ('p', 'Putting my points together, here is what "learn what works for your body" can look like:'),
            ('p',
             "• <strong>Pick goals that are yours.</strong> Strength to carry your toddler, energy for your workday, feeling good in your body. Not someone else's numbers.<br>• <strong>Plan around "
             'your real week.</strong> Recovery matters, and broken sleep is part of mom life.<br>• <strong>Notice your symptoms.</strong> Keep a simple note of how you feel in workouts, and adjust '
             'on the days you need to.<br>• <strong>Ask a professional for your numbers.</strong> Calories, protein and supplements are personal questions for a dietitian or doctor, not a forum.'),
            ('h', 'The fair pushback'),
            ('p',
             'Some people will say good training is good training, and the basics like lifting, walking and sleeping well work for everyone. That is fair. The basics are shared. My point is about '
             'the details: the calories, the supplements, the plans and the "rules" that get copied without asking whether they fit.'),
            ('p',
             'Others go the other way and say women need a completely different, cycle-synced program. The research above suggests it is more personal than that too. Neither extreme is the answer. '
             'You are.'),
            ('p', 'So stop following fitness rules blindly, and learn what actually works for your body.'),
            ('ask', 'Which fitness rule did you stop following?', 'Tell me one gym or diet "rule" you copied that didn\'t work for your body, and what you do now instead.')]},

{'slug': 'working-mom-vs-stay-at-home-mom-guilt',
 'title': "Working mom or stay-at-home mom, the guilt is the same",
 'summary': "A working mom feels guilty about time with her kids. A stay-at-home mom feels guilty about money. Is the problem the choice, or society's scorecard?",
 'date': '2026-12-02',
 'date_label': 'December 2, 2026',
 'read': '5 min read',
 'published': '2026-12-02T06:00:00-07:00',
 'image': '/images/album/seattle-baby.jpg',
 'blocks': [('p',
  "You drop your child at daycare, wave through the window, and walk to the car already doing the math. How many hours until pickup. How many of their awake hours you'll actually see today. "
  "Across town, another mom is home with her toddler, wiping the same counter for the fourth time, wondering when she last earned a paycheque and whether anyone thinks she's \"doing enough\"."),
 ('p', 'Two different mornings. The same knot in the stomach.'),
 ('p',
  'I made a short video about this, because I keep seeing it everywhere. A working mom feels guilty that she isn\'t giving time to her kids. A stay-at-home mom feels guilty that she isn\'t '
  'contributing anything. Both feel guilty. Both are exhausted.'),
 ('p', "So I asked the question that I think matters more than which path you pick: is the problem in the choice, or in society's scorecard?"),
 ('yt', 'hcxU1rE80CQ', 'Stop explaining. Start owning it. Mom guilt, working mom vs stay-at-home mom'),
 ('h', 'Two paths, one scorecard'),
 ('p',
  'Here is the strange part. The two choices are opposites, but the guilt sounds identical. That tells me the guilt is not really about what either mom is doing. It is about who is keeping score.'),
 ('p',
  'The working mom gets judged on time. The stay-at-home mom gets judged on money. Nobody hands out points for the other column. So whichever path you choose, there is always a box you '
  "didn't tick, and someone ready to point at it."),
 ('p',
  'As I wrote in the caption: no matter which path you choose, society will find a reason to question it.'),
 ('h', 'The working mom side'),
 ('p',
  'Working moms are not a small group anymore. In Canada, the <a href="https://www.statcan.gc.ca/o1/en/plus/5722-labour-profile-working-parents-young-children" rel="noopener">employment rate of '
  'mothers aged 25 to 54 with children under 6</a> went from 32% in 1976 to 72% in 2019 and 2021, according to Statistics Canada. In 2021, 61.3% of couple families with young children had two '
  'earners.'),
 ('p',
  'So most moms of little kids in this country are doing some version of what I do: a full-time job, then a second shift at home. And the pull between the two is real. In a 2026 <a '
  'href="https://www.pewresearch.org/social-trends/2026/06/16/for-working-parents-the-boundary-between-work-and-family-is-often-blurred/" rel="noopener">Pew Research Center survey</a> of U.S. '
  'parents, 52% of full-time working parents said their job makes it harder to be a good parent, and 62% of full-time working moms said balancing work and family is difficult, compared with 47% '
  'of dads.'),
 ('p',
  'Read that again. More than half of working parents feel their job makes them a worse parent. That is the guilt, measured.'),
 ('h', 'The stay-at-home mom side'),
 ('p',
  'Now flip it. If you are at home, nobody asks whether you see your kids enough. They ask what you <em>do</em> all day. The work is constant, but because it does not come with a salary, it is '
  'treated like it is not work at all. That is where the "I\'m not contributing anything" feeling comes from.'),
 ('p',
  'It is not true. Raising a child, running a home and holding a family together is contribution. It just does not show up on a payslip, and our scorecard only counts what shows up on a payslip.'),
 ('h', 'Where the scorecard comes from'),
 ('p',
  "Some of the judgment comes from strangers on the internet. A lot of it comes from much closer to home. In <a href=\"https://www.pewresearch.org/social-trends/2023/01/24/gender-and-parenting/\" "
  "rel=\"noopener\">Pew's 2023 survey on parenting</a>, 47% of mothers said they feel judged at least sometimes by their own parents for how they parent, and 45% said they feel judged by their "
  "partner's parents. Fathers reported less of both."),
 ('p',
  'In a lot of South Asian families, that hits hard. The aunty who asks why you went back to work so soon. The relative who asks when you will "start working again". Same family, same dinner, '
  'opposite questions. That is the scorecard in action, and it is why no answer ever feels like enough.'),
 ('h', "Stop explaining. Start owning it."),
 ('p',
  'This is the line I want every mom to keep. You do not owe anyone a long explanation for the path you chose. Not your relatives, not other moms, not the voice in your own head that '
  'sounds a lot like them.'),
 ('p',
  'Owning it looks different on each path. If you work, own it: you are building something, and your child is loved and cared for. If you are at home, own it: you are doing real, full-time work. '
  'If you are somewhere in between, part-time or on leave or figuring it out, own that too. The guilt shrinks when you stop trying to win points in the other column.'),
 ('h', 'The fair pushback'),
 ('p',
  'Some people would say a little guilt is useful, that it is how we notice when something needs to change. That can be true. If you feel a nudge that your family needs something different, '
  'listen to it. But that is a nudge about your own family. The guilt I am talking about is the kind that shows up no matter what you choose, because it was never about your choice. It was '
  'about the scorecard.'),
 ('p', "So I'll ask you what I asked in the video: is the problem in the choice, or in society's scorecard?"),
 ('ask', 'Which mom are you?', 'Working, at home, or somewhere in between: tell me which guilt you carry, and what helped you put it down.')]},

{'slug': 'pause-persist-pivot-3-ps-busy-moms',
 'title': "Pause, persist or pivot: the 3 P's of getting it right",
 'summary': "Really successful people know when to pause, when to persist and when to pivot. What each one looks like for a busy working mom, and how to tell them apart.",
 'date': '2026-12-02',
 'date_label': 'December 2, 2026',
 'read': '5 min read',
 'published': '2026-12-02T06:05:00-07:00',
 'image': '/images/album/brooklyn-bridge.jpg',
 'blocks': [('p',
  "It's 9 p.m. The kids are finally asleep, your laptop is open, and you're staring at a goal you set for yourself months ago. A course you started. A fitness plan. A side project. A promotion "
  "you've been chasing. And you honestly can't tell anymore: do you push through, take a break, or let it go and try something else?"),
 ('p', 'That question is what this post is about.'),
 ('p',
  "In one of my videos I said that really successful people, in my opinion, know how to master the three P's. The first is knowing when to pause. The second is knowing when to persist. And the "
  'third is knowing when to pivot.'),
 ('yt', 'bx8nZ4reUc4', "The 3 P's: pausing, persisting and pivoting"),
 ('p',
  "Notice the word I used: <em>knowing</em>. It's not about doing all three. It's about reading the moment and picking the right one. Most of us are good at one of them and struggle with the "
  'other two.'),
 ('h', "Why this matters so much for moms"),
 ('p',
  "When you're juggling a job, a home and little kids, every choice costs something. There is no spare energy to waste on the wrong move."),
 ('p',
  'The numbers back that up. In a 2023 <a href="https://www150.statcan.gc.ca/n1/daily-quotidien/230619/dq230619c-eng.htm" rel="noopener">Statistics Canada release</a>, 21.2% of employed '
  'people in Canada reported high or very high work-related stress, and women (22.7%) were more likely than men (19.7%) to say so. The most common causes were a heavy workload and balancing work '
  'with personal life.'),
 ('p',
  'And for parents, the two worlds overlap all day long. In a 2026 <a '
  'href="https://www.pewresearch.org/social-trends/2026/06/16/for-working-parents-the-boundary-between-work-and-family-is-often-blurred/" rel="noopener">Pew Research Center survey</a> of U.S. '
  'working parents, 70% said they handle parenting tasks while they are working, and 59% said they handle work tasks while they are with their kids.'),
 ('p',
  'When everything bleeds into everything else, it is very easy to just keep going on autopilot. That is exactly when the 3 P\'s help.'),
 ('h', 'P1: Knowing when to pause'),
 ('p',
  "Pausing is not quitting. It's stepping back long enough to see clearly. For a lot of women, this is the hardest P, because we were raised to believe that slowing down means falling behind."),
 ('p', 'Some signs a pause might be the right call:'),
 ('p',
  '• You are working harder on something but getting less out of it.<br>• You can\'t remember why you started.<br>• Everyone around you is getting your leftovers: short temper, '
  'half attention.<br>• You are making choices just to get through the day, not because they move you forward.'),
 ('p',
  'A pause can be small. A weekend without the side project. A week where the workout is a walk instead of the gym. A month where you say no to new commitments. The point is to come back '
  'with a clearer head, not to disappear.'),
 ('h', 'P2: Knowing when to persist'),
 ('p',
  "Persisting is the one we celebrate the most, and for good reason. Almost everything worth having gets boring or hard in the middle. The first few weeks of a new routine feel exciting. Week six "
  "feels like a chore. That's normal, and it's not a sign you're on the wrong path."),
 ('p', 'Some signs it\'s time to keep going:'),
 ('p',
  "• It's hard, but you're still moving, even slowly.<br>• You still want the result. You're just tired of the process.<br>• The doubt is coming from outside (\"why are you even doing this?\"), "
  "not from inside.<br>• You can point to small proof that it is working."),
 ('p',
  "If those are true, the answer usually isn't a break or a new plan. It's showing up again tomorrow."),
 ('h', 'P3: Knowing when to pivot'),
 ('p',
  "Pivoting means changing direction on purpose. Not giving up on the goal, but changing the route. Sometimes the plan made sense before you had a toddler, or before your job changed, and it "
  "just doesn't fit your life now."),
 ('p', 'Some signs a pivot might be smarter than pushing on:'),
 ('p',
  "• You've given it a real, honest try and the results aren't coming.<br>• The goal still matters, but the way you're chasing it doesn't fit your current life.<br>• You keep pausing and "
  "restarting the same thing, and you dread restarting it.<br>• Something new has shown up that fits who you are now."),
 ('p',
  'Pivoting takes courage, especially when people around you have opinions. But changing the plan is not failing. Staying stuck in a plan that no longer fits is the bigger cost.'),
 ('h', 'How to tell them apart'),
 ('p',
  "The tricky part is that all three can feel the same in the moment: tired, frustrated, unsure. One simple way to sort it out is to ask yourself three questions:"),
 ('p',
  '• <strong>Do I need rest, or do I need a new route?</strong> If rest would fix it, pause. If rest would just delay the same problem, think about pivoting.<br>• <strong>Is it hard, or is it '
  'wrong?</strong> Hard means persist. Wrong means pivot.<br>• <strong>Whose voice is this?</strong> If the urge to quit is coming from someone else\'s judgment, that\'s not a reason to stop.'),
 ('h', 'The fair pushback'),
 ('p',
  "Some people will say this is too simple, that real life doesn't come with neat labels. That's true. You will get it wrong sometimes. You'll pause when you should have pushed, or push when you "
  "should have changed course. That's part of it. The goal isn't to be perfect at the 3 P's. It's to stop running on autopilot and make the choice on purpose."),
 ('p', "So, which of the 3 P's do you struggle with the most: pausing, persisting or pivoting?"),
 ('ask', 'Which P is hardest for you?', 'Pausing, persisting or pivoting? Tell me which one you find hardest, and what you are working on right now.')]},

{'slug': 'is-marriage-patriarchal-name-change-after-wedding',
 'title': 'Is marriage patriarchal? Start with your last name',
 'summary': 'Did you change your name after your wedding? A podcast clip on names, Mr. and Mrs. and who eats first, what B.C. law says, and both sides of the debate.',
 'date': '2026-11-29',
 'date_label': 'November 29, 2026',
 'read': '6 min read',
 'published': '2026-11-29T17:30:00-07:00',
 'image': '/images/album/family-festive.jpg',
 'blocks': [('p',
             'You\'re filling in a form at the bank or the doctor\'s office, and you reach the line that says "last name." For a lot of married women, that one line has a whole story behind it. Did '
             'you change it? Did you keep it? Did you join both with a hyphen? Did anyone even ask you what you wanted, or was it just assumed?'),
            ('p', "It looks like a small admin question. It isn't, and that's why I wanted to talk about it."),
            ('p',
             'I opened one of my Reels with a simple question: did you change your name after your wedding? Then I shared a podcast clip where a husband explains why he started to feel that '
             'marriage, the way we usually do it, is pretty patriarchal.'),
            ('ig', 'https://www.instagram.com/reel/DfyLe-Rslii/', 'Watch the Reel on Instagram'),
            ('p', 'As I wrote in the caption, the clip got me thinking. Everyone has a different view, and both sides had points worth hearing.'),
            ('h', 'What the clip points out'),
            ('p', 'The husband in the clip goes through the everyday traditions that made him feel marriage is patriarchal. In my own words, his points were:'),
            ('p',
             '• <strong>The name.</strong> His wife didn\'t change her surname after marriage, and he sees that as her individuality.<br>• <strong>Mr. and Mrs.</strong> A man is "Mr." his whole '
             'life. A woman goes from "Miss" to "Mrs." the day she marries. Only one of the two titles changes.<br>• <strong>Waiting to eat.</strong> The idea, repeated by a priest at a ceremony, '
             "that a wife shouldn't eat until her husband has come home and eaten.<br>• <strong>Who sits first.</strong> At some family functions the men are served first and the women eat after. "
             'His answer: just sit down and eat together.'),
            ('p',
             "He also mentions that he and his wife wrote their own light-hearted promises to each other when they married. You don't have to agree with every point to see what he's getting at. A "
             'lot of what we call "tradition" quietly puts the man in the centre and asks the woman to adjust.'),
            ('h', 'The name question, in numbers'),
            ('p',
             'In the United States, the <a href="https://www.pewresearch.org/short-reads/2023/09/07/about-eight-in-ten-women-in-opposite-sex-marriages-say-they-took-their-husbands-last-name/" '
             'rel="noopener">Pew Research Center</a> asked married people what they did. Among women in opposite-sex marriages, 79 percent took their husband\'s last name, 14 percent kept their own '
             "and 5 percent hyphenated. Among men, 92 percent kept theirs. Only 5 percent took their wife's name."),
            ('p',
             'The picture is shifting with age. Pew found that 20 percent of married women aged 18 to 49 kept their name, compared with 9 percent of those 50 and older. Women with a postgraduate '
             "degree were the most likely to keep it, at 26 percent. And among women who have never married, only a third said they would take their spouse's name. The rest were split between "
             'keeping it, hyphenating and not being sure.'),
            ('p', 'So the "default" is still very strong. But for a lot of younger women it has turned into a real decision, not an automatic one.'),
            ('h', 'What B.C. law actually says'),
            ('p',
             "Here is something many couples in British Columbia don't know. According to the <a "
             'href="https://www2.gov.bc.ca/gov/content/life-events/legal-changes-of-name/change-your-name-after-marriage-or-divorce" rel="noopener">B.C. government</a>, after a marriage you don\'t '
             'need a legal change of name to use your spouse\'s surname. You can "assume" it, and update your ID to show it.'),
            ('p',
             "The options are wider than most people think. You can use your spouse's surname, keep your birth surname, or combine the two in any order, with a hyphen or a space. Assuming a name "
             "doesn't change the name on your birth record, and the province says you can switch back to your birth surname at any time. It also works both ways: either spouse can take the other's "
             'surname, or a combination of both.'),
            ('p', "In other words, the law in B.C. doesn't ask the woman to change anything. The expectation comes from family, culture and habit. Which is exactly the point the clip was making."),
            ('p',
             "If you're getting married soon, it's worth reading the province's page before you start updating your driver's licence, bank accounts and other ID, so you know every option you have."),
            ('h', 'The other side'),
            ('p', 'Now, the other side, because I meant it when I said both sides had points worth hearing.'),
            ('p',
             "For many women, taking their husband's name is a choice they make happily. It can feel like starting a new family together, or making life simpler when the kids come and everyone "
             'shares one surname at school and at the airport. Some traditions that look unfair from the outside are, for the people inside them, about love, faith and belonging, not about who '
             'matters more.'),
            ('p',
             "That's the honest tension. The same act can be a free choice for one woman and a quiet pressure for another. Changing your name doesn't make you less independent, and keeping it "
             "doesn't make you less committed. What matters is whether you actually got to choose."),
            ('quote', "Changing your name doesn't make you less independent, and keeping it doesn't make you less committed."),
            ('h', 'Why this conversation matters for our kids'),
            ('p',
             "Small things like names, titles and who eats first are what children see every day. They don't read articles about equality. They watch who gets served first at a family dinner, and "
             "they notice whose life changes after a wedding and whose doesn't."),
            ('p',
             'I don\'t think there\'s one right answer for every couple. But I do think every couple should have the conversation out loud, instead of letting "this is how it\'s done" decide for '
             'them.'),
            ('ask',
             'Agree or disagree?',
             "Is marriage patriarchal? Did you change your name, keep it, or combine both, and how did you decide? Tell me where you stand in the comments or by email. I'd love to hear both sides.")]},

{'slug': 'real-empowerment-self-worth-not-competing-with-men',
 'title': "Real empowerment isn't about competing with men",
 'summary': 'Homemaking is one of the toughest, most underrated jobs. Why real empowerment is about owning your self-worth, not competing with men.',
 'date': '2026-11-28',
 'date_label': 'November 28, 2026',
 'read': '4 min read',
 'published': '2026-11-28T22:00:00-07:00',
 'image': '/images/album/couple-mountains.jpg',
 'blocks': [('p',
  'Someone at a family function asks what you do. If you say "I work in a bank," the conversation keeps going. If you say "I\'m at home with my kids," you can watch it change. Sometimes you even say '
  'it yourself: "Oh, I\'m just a housewife."'),
 ('p', 'That word, <em>just</em>, is what this post is about.'),
 ('p',
  "I recently shared a clip with a message I called gold advice. Become financially independent. Focus on your work. If you're a homemaker, don't think of it as small, because it's a big job. Build "
  "your self-esteem, and don't make yourself small."),
 ('p', "For me, real empowerment isn't about competing with men. It's about owning your self-worth."),
 ('yt', '3g9X436Gblg', 'Real empowerment is about owning your self-worth'),
 ('h', 'The work nobody counts'),
 ('p', "Being a homemaker is one of the toughest, most underrated roles out there. And it's underrated for a simple reason: nobody puts a number on it."),
 ('p',
  '<a href="https://www150.statcan.gc.ca/n1/pub/13-605-x/2022001/article/00001-eng.htm" rel="noopener">Statistics Canada</a> did. It estimated that the unpaid work done in Canadian homes was worth '
  'between $516.9 billion and $860.2 billion in 2019, depending on how you measure it. Women did 60.1 percent of those hours. Even in homes without children, women averaged <a '
  'href="https://www.statcan.gc.ca/o1/en/plus/727-national-no-housework-day" rel="noopener">820 hours of housework a year</a>, compared with 540 for men.'),
 ('p',
  'In India the gap is wider. The latest <a href="https://www.orfonline.org/expert-speak/underlining-the-work-that-women-do-findings-from-time-use-survey-2024" rel="noopener">national time-use '
  'survey</a> found women spend 289 minutes a day on unpaid domestic work. Men spend 88.'),
 ('p', 'That\'s not "just" anything. That\'s a full-time job that doesn\'t show up on a payslip.'),
 ('h', 'Money is freedom, not a scoreboard'),
 ('p',
  "Financial independence matters. But I don't see it as a race with your husband or your brother over who earns more. It's about freedom: having your own money, your own choices, and not needing "
  'permission.'),
 ('p', "So whether you're building your own income or managing an entire household, stop letting society make you feel small. Both are real work. Both deserve respect, starting with your own."),
 ('h', 'Know your value'),
 ('p', 'This is the part I care about most. Know your value. Build your self-esteem. The way you describe what you do, to others and to yourself, is where that starts. Drop the "just."'),
 ('h', 'About the "equality" debate'),
 ('p',
  'Not everyone agreed with the clip, and I want to be fair about that. Some of you wrote that in many parts of India girls are still stopped from studying, and that feminism is what fights that. '
  "Others felt that unpaid work at home has never brought women equality. It's a fair debate."),
 ('p', "My view is simpler. I'd rather spend my energy on knowing my value than on endless debates about who is equal to whom."),
 ('ask', 'Do you agree?', 'Tell me honestly where you stand.')]},

    {'slug': 'touched-out-moms-mental-load-at-night',
 'title': 'Touched out: when you love them but need your body back',
 'summary': 'By evening, so many moms want connection but can\'t bear one more touch. On being "touched out", the mental load behind it, and how couples can talk about it.',
 'date': '2026-11-28',
 'date_label': 'November 28, 2026',
 'read': '6 min read',
 'image': '/images/album/newborn-forest.jpg',
 'blocks': [('p',
             "There's a feeling I don't think anyone warned me about before I became a mom. It's evening. The day is finally winding down. And the person you love most in the world, the one you've "
             'been waiting all day to sit with, reaches for your hand or puts an arm around you. And something in you quietly says: please, not one more touch.'),
            ('p', "It's not that you don't love them. It's not that you don't want closeness. You do, very much. It's just that your body has been on duty since the moment you woke up."),
            ('p',
             "I made a Reel about this, reacting to a podcast clip about the hidden emotional load every mother carries, and it reached far more moms than almost anything else I've posted. That told "
             'me something: a lot of us are feeling this and not saying it out loud.'),
            ('ig', 'https://www.instagram.com/reel/Dd7u_dvsmiN/', 'Watch the Reel on Instagram'),
            ('h', 'What "touched out" means'),
            ('p',
             '"Touched out" is the phrase a lot of moms use for that feeling of being completely full of touch by the end of the day. You\'ve spent hours giving physical attention: carrying, '
             "cuddling, feeding, holding a little hand, being climbed on, being pulled at. On top of that you've been giving emotional energy and managing a never-ending list of tasks."),
            ('p',
             'By evening you might crave real connection with your partner, and still find that the moment anyone touches you, everything inside you says "no more". The words people often pair with '
             'it, "touch starvation" and being "touched out", sound like opposites. For a lot of mothers they show up in the same evening.'),
            ('p',
             "I want to be clear that I'm not a doctor or a therapist. I'm a mom describing something many of us live with. It isn't a diagnosis, and if the feeling is heavy or isn't lifting, please "
             'talk to your doctor or a counsellor. You deserve support.'),
            ('quote', 'You can want closeness and still need your body to be your own for a minute.'),
            ('h', "It's not only the touch. It's the load."),
            ('p', "What the podcast clip in my Reel focused on, and what I keep thinking about, is that this isn't really about hugs. It's about the emotional labour around everything."),
            ('p',
             "When you're the one tracking the nap, the snack, the daycare form, the grocery list, the birthday gift for someone else's child, the laundry and the doctor's appointment, your brain "
             'never fully clocks out. Add a full-time job to that, and the day starts to feel like one long shift with no break in between.'),
            ('p',
             "I work full time in home insurance, and I come home to a two-year-old who, understandably, wants all of me. That's the best part of my day. It's also why, by 9 p.m., I sometimes have "
             'nothing left to give, not even a cuddle on the couch.'),
            ('h', 'Why so many moms go through it silently'),
            ('p', 'I wrote in my caption that this is a tough phase so many mothers go through silently, and I think there are a few reasons we stay quiet.'),
            ('p',
             '• <strong>Guilt.</strong> Saying "I don\'t want to be touched" can feel like rejecting your partner, or like you\'re failing at something you\'re supposed to want.<br>• <strong>It\'s '
             "hard to explain.</strong> It doesn't make logical sense to love someone and pull away at the same time, so we just don't bring it up.<br>• <strong>We think it's just us.</strong> When "
             "nobody around you talks about it, you assume something is wrong with you specifically.<br>• <strong>We're too tired to have the conversation.</strong> Honestly, sometimes that's the "
             'whole reason.'),
            ('p', "If any of that sounds like you, I want you to know it's a very common experience, and it doesn't mean your relationship is broken."),
            ('h', 'What partners can understand'),
            ('p',
             'This part is for the partners, and I say it with love. When a mom pulls away at night, it usually isn\'t about you. It\'s about a nervous system that has been "on" for twelve hours '
             'straight.'),
            ('p',
             "The most helpful thing isn't trying harder to be close in that moment. It's taking something off her plate earlier in the day, so she has something left by evening. Doing bedtime. "
             'Handling the dishes without being asked. Taking the toddler out for an hour on the weekend. Closeness often comes back when the load gets lighter.'),
            ('h', 'Small things that might help'),
            ('p', "I don't have a perfect fix, and I'm still figuring this out myself. But these are the kinds of things I think are worth trying:"),
            ('p',
             '• <strong>Name it.</strong> Just saying "I\'m touched out tonight, it\'s not about you" can save a lot of hurt feelings.<br>• <strong>Find a few minutes that are just yours.</strong> A '
             "shower with the door closed, a short walk, ten minutes with a cup of chai and no one on your lap.<br>• <strong>Share the mental load, not just the tasks.</strong> It's one thing to "
             "help when asked. It's another to own a whole job, like daycare forms or meal planning, from start to finish.<br>• <strong>Find other kinds of connection.</strong> Talking, laughing at "
             "something together, sitting side by side. Closeness doesn't only have to be physical.<br>• <strong>Move your body for yourself.</strong> Time that is only about you, not about anyone "
             'needing you, is a big part of why I make room for my workouts.'),
            ('p', 'And if you feel overwhelmed most days, not just tired at the end of a long one, please reach out to a professional. Asking for help is a strength.'),
            ('h', 'You are not a bad partner or a bad mom'),
            ('p',
             "If you've ever flinched at a hug at 9 p.m. and then felt terrible about it, I see you. You gave all day. Needing a little space doesn't take away from the love you have for your "
             "family. It's a sign of how much you've already given."),
            ('ask',
             'Have you ever felt touched out?',
             'Tell me what it looks like in your home, or what has helped you and your partner through it. Comment on my Instagram or email me at aanchal@nurturedbyaanchal.com. With your permission, '
             "I'll share a few stories (anonymously if you like) in a follow-up post."),
            ('p',
             '<small>This post expands on my own Reel, which reacts to a short podcast clip about the emotional load mothers carry. The ideas in the clip are paraphrased; watch the original for full '
             'context. These are my personal views and not medical advice.</small>')]},
    {'slug': 'year-end-reflection-how-far-youve-come',
 'title': "Another year is almost over. Look how far you've come.",
 'summary': "Before the year ends, a gentle reminder to look back: the things that felt impossible, the boundaries you set and the peace you chose. Growth isn't always loud.",
 'date': '2026-11-28',
 'date_label': 'November 28, 2026',
 'read': '5 min read',
 'image': '/images/aanchal-hero.jpg',
 'blocks': [('p',
             "Somehow it's the end of November. Holiday music is playing in every store, the calendar is filling up with year-end everything, and I keep having this moment where I stop and think: "
             'wait, where did this year go?'),
            ('p',
             'I posted a short Reel about that exact feeling, and I want to sit with it a little longer here, because I think most of us rush right past it. We go straight from "this year was a lot" '
             'to "next year I\'ll finally get it together", without ever looking back at what we actually did.'),
            ('ig', 'https://www.instagram.com/reel/DfLjo_Usslj/', 'Watch the Reel on Instagram'),
            ('h', 'You look back and realise how much has changed'),
            ('p',
             "That's the line I started with in my caption. Some things that felt impossible a year ago now feel manageable. Some situations that once broke you have taught you strength. And the "
             "version of you from last year would probably be proud of the person you're becoming."),
            ('p',
             "As a mom, I think we're especially bad at noticing this. Our days are so full of small, repeated tasks that it feels like nothing moves. Same breakfast, same commute, same bedtime "
             'routine. But zoom out to a whole year and the picture is different.'),
            ('p',
             "My son is two now, with opinions about everything. I've kept working full time, kept showing up for my workouts when I could, kept trying to be present for my family and for myself. "
             'None of it was perfect. All of it counts.'),
            ('quote', "Growth isn't always loud or visible."),
            ('h', 'Growth hides in quiet places'),
            ('p',
             'This is the part I care about most. We tend to measure a year by the big, visible things: a promotion, a move, a number on a scale, a trip. Those are great. But some of the most '
             "important growth doesn't look like anything from the outside."),
            ('p',
             'In my Reel I wrote that sometimes growth is in the peace you choose, the boundaries you set, the lessons you learn, and the way you no longer react to things that once hurt you. I '
             'really believe that.'),
            ('p',
             '• Maybe this year you said no to something you would have said yes to out of guilt.<br>• Maybe you stopped explaining yourself to people who were never going to understand.<br>• Maybe '
             'a comment that would have ruined your week last year barely registered this time.<br>• Maybe you finally asked for help, at home or at work, instead of doing it all and resenting '
             'it.<br>• Maybe you simply got through a hard season, and getting through was the achievement.'),
            ('p', 'None of those make it onto a highlight reel. All of them change your life.'),
            ('h', 'A small year-end exercise'),
            ('p', 'Before the year gets away from you, try this. It takes ten minutes, and you can do it in the notes app on your phone after the kids are asleep.'),
            ('p',
             '<strong>1. What felt impossible a year ago that feels manageable now?</strong> It can be tiny. Getting out the door on time. Cooking on a weeknight. Sleeping through the night '
             "again.<br><strong>2. What hurt you this year that also taught you something?</strong> You don't have to be grateful for it. Just notice what you learned.<br><strong>3. Where did you "
             "choose peace?</strong> A boundary, a conversation you didn't have, a habit you dropped.<br><strong>4. What would last year's you be proud of?</strong> Write it like you're telling a "
             'friend.'),
            ('p', 'Read it back. I think most of us will be surprised by how long that list gets.'),
            ('h', 'Be kind to the version of you who struggled'),
            ('p',
             "When we look back, it's tempting to only count the wins and quietly skip over the months that were hard. The weeks you were running on no sleep. The days you snapped at someone you "
             'love. The plans that fell apart. The workouts you missed, the meals that came from a box, the evenings you just sat on the couch and scrolled.'),
            ('p',
             "I'd gently push back on skipping those. That version of you was doing her best with what she had. She was carrying a lot, often without anyone noticing. The person you are today was "
             'built by her, not in spite of her.'),
            ('p',
             "So if part of your reflection makes you wince, try speaking to yourself the way you'd speak to a friend who told you the same story. You wouldn't tell her she failed. You'd tell her "
             'she was tired, she was stretched thin, and she still showed up. Give yourself that same grace.'),
            ('h', 'Celebrate in a way that feels like you'),
            ('p',
             "Celebrating doesn't have to mean a party or a big purchase. It can be small and private. Write yourself a short note and tuck it somewhere you'll find it next December. Take yourself "
             "out for a coffee alone. Tell your partner or a friend one thing you're proud of, out loud, and let them be happy for you without brushing it off."),
            ('p',
             "For moms especially, I think this matters. We spend so much of the year celebrating everyone else: birthdays, milestones, the first word, the first steps. It's okay to take one evening "
             'to notice your own.'),
            ('h', "Don't skip straight to resolutions"),
            ('p', 'January will come with its own pressure: new goals, new routines, the "new year, new you" messaging everywhere. There\'s nothing wrong with goals.'),
            ('p',
             "But I think it's worth pausing in December to celebrate where you are before you decide where you're going. You're not where you used to be, and that's something worth celebrating. Not "
             "because you've arrived, but because you kept going."),
            ('p', "So here's to healing, growing, and becoming a little more ourselves every day. And to all the quiet wins nobody else saw."),
            ('ask',
             "What's one quiet win from your year?",
             "I'd love to hear the thing you're proud of that nobody else noticed. Comment on my Instagram or email me at aanchal@nurturedbyaanchal.com. With your permission, I'll share a few "
             '(anonymously if you like) before the year is out.'),
            ('p', '<small>This post expands on my own Reel and caption. These are my personal reflections.</small>')]},
    {'slug': 'why-are-women-always-expected-to-serve',
 'title': 'Why are women always expected to serve?',
 'summary': 'Guests arrive and somehow the woman gets up to make the tea. On society\'s "default setting" for women, and why keeping the peace still costs us something.',
 'date': '2026-11-28',
 'date_label': 'November 28, 2026',
 'read': '6 min read',
 'image': '/images/album/statue-of-liberty.jpg',
 'blocks': [('p',
             "You know the moment. Guests come over, or an older relative asks for a glass of water, and before anyone has said a word, the room has already decided who's getting up. It's the woman. "
             "It's almost always the woman."),
            ('p', 'I made a Reel reacting to a short interview clip about exactly this, and the question I put on screen was simple: why are women always expected to serve?'),
            ('ig', 'https://www.instagram.com/reel/Dek7s7TsLY4/', 'Watch the Reel on Instagram'),
            ('h', 'The clip'),
            ('p',
             'In the clip, a woman describes a very ordinary scene. Some elderly people come over and ask for water, and in that second she realises she is the one expected to bring it, simply '
             'because she is the woman in the room. She calls it a "default setting" in our society, and she points out that even when you live a modern life, the setting can quietly switch back '
             'on.'),
            ('p', 'That phrase stayed with me. A default setting is the thing that happens when nobody actively chooses anything else. Nobody has to say "you serve". It just happens.'),
            ('h', 'It has nothing to do with how independent you are'),
            ('p', "Here's what I wrote in my caption, and what I keep coming back to: household host duties land on women no matter how independent or well-travelled they are."),
            ('p',
             "You can have a full-time job, your own money, your own opinions, a passport full of stamps. I work full time in home insurance. I'm raising a two-year-old with my husband. And still, "
             'the unspoken script in a lot of South Asian homes, and in plenty of others too, says that when guests walk in, the woman goes to the kitchen.'),
            ('p', "The independence is real. It just doesn't seem to count once the doorbell rings."),
            ('quote', "Serving the tea to keep the peace doesn't mean the expectation isn't there."),
            ('h', 'Why most of us just make the tea'),
            ('p', 'I want to be fair to every woman reading this, because I know exactly what most of us do in that moment. We make the tea. We bring the water. We put out the snacks.'),
            ('p',
             "Not because we've agreed with the rule, but because we're choosing our battles. A family gathering, a festival, a visit from elders: it rarely feels like the right time to start a "
             'conversation about gender roles. So we serve to keep the peace and avoid an argument nobody has the energy for.'),
            ('p', "I don't think that makes anyone weak or a hypocrite. Keeping the peace is a skill, and a lot of women are very, very good at it."),
            ('p',
             "But I also think we should be honest that keeping the peace isn't free. When you are the one who always gets up, you're also the one who misses half the conversation, eats last, and "
             "goes home more tired than everyone else. And the expectation doesn't shrink just because nobody fights about it. If anything, the quieter it is, the more permanent it gets."),
            ('h', "Hosting isn't the problem"),
            ('p',
             "I want to be clear about this part. I don't think serving guests is a bad thing. Hospitality is a beautiful part of our culture. Feeding people, making someone feel welcome, putting a "
             "hot cup of chai in an elder's hands: there's love in that."),
            ('p',
             "The problem isn't the tea. The problem is that it's automatic. When a job lands on one person because of her gender, not because she offered, not because it's her turn, not because "
             "she's the one who knows where things are, it stops being hospitality and starts being an assumption."),
            ('p', 'There is a big difference between "I\'d love to make everyone chai" and "of course she\'ll make the chai".'),
            ('h', "What I'd like our kids to see"),
            ('p', "This is where being a mom changes how I think about it. My son is two. He's watching everything right now, even when it doesn't look like he is."),
            ('p',
             "If he grows up seeing that the women in the room always get up and the men always stay seated, he'll learn that as normal before he's old enough to question it. Not because anyone sat "
             "him down and taught him, but because that's how default settings work. They get passed on by watching."),
            ('p', "I'd much rather he grows up seeing that whoever is closest to the kitchen gets up. That hosting is a team job. That offering someone water is just good manners, for everyone."),
            ('h', 'Small ways to change the setting'),
            ('p', "I don't think this changes with one big family argument. I think it changes with lots of small, ordinary moments. A few ideas that feel realistic to me:"),
            ('p',
             '• <strong>Talk about it before guests arrive, not during.</strong> Deciding together who does drinks, who does food and who clears up is so much easier at home than in front of '
             'relatives.<br>• <strong>Partners, get up first.</strong> The quickest way to break a default is for someone else to move before the woman does. Nobody needs to make a speech.<br>• '
             '<strong>Make it a family job.</strong> Kids can carry napkins, hand out plates and offer water. Boys and girls both.<br>• <strong>Notice it out loud, gently.</strong> Sometimes just '
             'saying "why don\'t you sit, I\'ve got this" to another woman in the room is enough.<br>• <strong>Let go of the guilt.</strong> If you choose to make the tea, make it because you want '
             "to, not because you think you'll be judged if you don't."),
            ('p', 'None of this means throwing out our traditions. It means keeping the warmth of them and dropping the part that says only one kind of person is responsible for it.'),
            ('h', 'The real question'),
            ('p',
             "I asked in my Reel whether you've ever felt this unspoken expectation, and I'll ask it again here, because I think nearly every woman has a story. Maybe it was at a wedding, maybe at "
             'Diwali, maybe the first time you visited your in-laws, maybe last weekend.'),
            ('p', "The expectation might be unspoken, but that doesn't mean we have to stay quiet about it."),
            ('ask',
             'Have you felt the "default setting"?',
             'Tell me about a time you were expected to serve just because you were the woman in the room, or a family that does it differently. Comment on my Instagram or email me at '
             "aanchal@nurturedbyaanchal.com. With your permission, I'll share a few stories (anonymously if you like) in a follow-up post."),
            ('p',
             "<small>This post expands on my own Reel, which reacts to a short interview clip (credited on screen to Pinkvilla). The speaker's words are paraphrased; watch the original for full "
             'context. These are my personal views.</small>')]},
    {'slug': 'raising-a-child-starts-with-working-on-yourself',
 'title': 'Raising a child starts with working on yourself',
 'summary': 'So much of what we carry as adults was handed down by parents who never looked in the mirror. Why I think breaking the cycle starts with us, not our kids.',
 'date': '2026-11-28',
 'date_label': 'November 28, 2026',
 'read': '6 min read',
 'image': '/images/album/swing.jpg',
 'blocks': [('p',
             'Before I became a mom, I thought parenting was mostly about the child. Feeding them, teaching them, keeping them safe, getting them to sleep. All of that is true. But two years in, I '
             'think the bigger job is something nobody really warns you about: parenting is also about you.'),
            ('p', 'I made a Reel reacting to a podcast clip with the caption "every couple needs to hear this", and the question on screen was: is wrong parenting hurting the next generation?'),
            ('ig', 'https://www.instagram.com/reel/DefyF2Zsts2/', 'Watch the Reel on Instagram'),
            ('h', 'What I said'),
            ('p',
             'My caption was blunt, and I still stand by it: most emotional baggage in adults is inherited damage from parents who refused to look in the mirror. Raising a child requires fixing '
             'yourself first.'),
            ('p',
             "The clip makes a similar point. If a parent never deals with what happened to them, it doesn't just disappear. It gets passed on to the child, and then that child passes it on again, "
             'until someone in the chain decides it has to end.'),
            ('quote', 'Raising a child requires fixing yourself first.'),
            ('h', 'Inherited, not chosen'),
            ('p',
             "I want to be careful here, because I'm not saying our parents were bad people. In my post about whether Indian parents are toxic or just scared, I wrote that a lot of our parents acted "
             'out of fear, and that they were doing their best with what they had. I still believe that.'),
            ('p',
             'But "doing their best" and "passing on their wounds" can both be true at the same time. A parent who was shouted at as a child might shout without even noticing. A parent who was never '
             'allowed to say no might struggle to let their child say no. A parent who grew up worrying about money might turn every small expense into a crisis. Nobody chose these patterns. They '
             'were handed down.'),
            ('p',
             "That's what I mean by inherited. Most of the things we carry, the anger that comes out too fast, the guilt, the need to please everyone, the fear of what people will say, didn't start "
             "with us. And they won't stop with us either, unless we do something about them."),
            ('h', 'The mirror part'),
            ('p', 'The hardest phrase in my caption is "refused to look in the mirror". Looking in the mirror is uncomfortable. It means asking questions like:'),
            ('p',
             '• Why does this particular thing my child does make me so angry?<br>• Whose voice is it when I hear myself say that?<br>• Am I reacting to my son right now, or to something that '
             'happened to me years ago?<br>• What do I want him to remember about how I spoke to him?'),
            ('p',
             "The answers aren't always comfortable. Every parent gets tired, and every parent reacts in ways they're not proud of sometimes. I don't think the goal is to never get it wrong. I think "
             'the goal is to notice, own it, and do a little better the next time.'),
            ('p', "And when I get it wrong, I want to be the kind of parent who can say sorry to her child. That's something a lot of us never heard growing up."),
            ('h', 'Why it matters for couples, too'),
            ('p',
             "The clip was framed as something every couple needs to hear, and I think that's exactly right. When two people raise a child together, they each bring their own family's patterns into "
             'the house. One of you might have grown up in a loud, expressive home and the other in a quiet one where nothing was ever discussed. One of you might think discipline means strictness, '
             'the other might think it means talking things through.'),
            ('p',
             'If you never talk about where those instincts come from, you end up fighting about the surface: bedtime, screen time, what to say when the toddler throws food. But the real '
             'conversation is underneath: what did each of us learn as kids, and which parts do we actually want to pass on?'),
            ('p', "Those are not easy conversations. But I'd much rather have them now, while our son is small, than discover the patterns when he's a teenager."),
            ('h', 'Working on yourself is not selfish'),
            ('p',
             'A lot of moms, especially in South Asian families, are taught that putting time into yourself is selfish. That a good mother gives everything to her child and keeps nothing for '
             'herself.'),
            ('p',
             'I see it the other way around. Working on yourself is one of the most unselfish things you can do for your child. Whether that looks like reading, journaling, talking honestly with '
             "your partner, setting boundaries with your own family, or speaking to a counsellor, it's all part of raising a child who doesn't have to carry your baggage on top of their own."),
            ('p', "Your child doesn't need a perfect parent. They need one who is willing to look in the mirror."),
            ('h', 'Breaking the cycle, one day at a time'),
            ('p',
             "I don't think anyone breaks a generational pattern in one dramatic moment. It happens in small choices: lowering your voice when you want to raise it, letting your child have big "
             'feelings without shaming them, apologising when you mess up, and refusing to say the hurtful thing that was said to you.'),
            ('p', "Every one of those small choices is a link in the chain that doesn't get passed on."),
            ('ask',
             'What pattern are you choosing not to pass on?',
             "Is there something from your own childhood that you've decided ends with you? Or something you've realised you want to keep? Tell me in the comments on Instagram or email me at "
             "aanchal@nurturedbyaanchal.com. With your permission, I'll share a few answers (anonymously if you like) in a follow-up post."),
            ('p',
             "<small>This post expands on my own Reel, which reacts to a short podcast clip. It's my personal opinion, not parenting or mental health advice. If old family patterns are weighing on "
             'you, a counsellor or therapist can really help.</small>')]},
    {'slug': 'our-mothers-fought-for-stability-we-fought-for-identity',
     'title': 'Our mothers fought for stability. We fought for identity.',
     'summary': "My most watched Reel ever is about why modern women feel like they're failing. You're not. The rules didn't get replaced, they piled up.",
     'date': '2026-11-27',
     'date_label': 'November 27, 2026',
     'read': '6 min read',
     'image': '/images/album/maternity-profile.jpg',
     'blocks': [('p', "I've posted a lot of Reels. None of them has travelled the way this one did. As I write this it has close to 800,000 views and more than 120 comments."),
                ('p', 'So I want to slow down and say properly what I was reacting to, and why I think it hit so many of us.'),
                ('ig', 'https://www.instagram.com/reel/DevO3AysJOF/', 'Watch the Reel on Instagram'),
                ('h', 'The line that started it'),
                ('p',
                 'The Reel is me reacting to a short podcast clip about what "having it all" meant for our mothers\' generation compared to ours. The line I put on screen sums up where I landed: our '
                 "mothers fought for stability, we fought for identity, and now we're drowning in both."),
                ('p',
                 'Our mothers, and their mothers, were often fighting for something very basic. A stable home. Peace behind closed doors. Enough money to get the kids through school. A lot of them '
                 "didn't get to choose their education or their work, and keeping the family steady was the whole job."),
                ('p', "Our generation fought for something different. A voice. An identity outside the home. A career that's ours. A seat at every table. And we got a lot of it, which matters."),
                ('quote', "The rules didn't get replaced. They just piled up."),
                ('h', 'Where it went wrong'),
                ('p', "Here's what I said in my caption, and what I think so many women recognised: somewhere along the way, the new rules didn't replace the old ones. They just got stacked on top."),
                ('p',
                 'So now the expectation is that you have a thriving career, and you keep fit, and you practise self-care, and you manage the household, and you work on your mental health, all at the '
                 'same time. And the final rule, the one nobody says out loud: make it look effortless.'),
                ('p',
                 "None of those things is bad on its own. I work full time in home insurance. I go to the gym when I can steal the time. I'm raising a two-year-old with my husband. I chose these things. "
                 'But when every one of them comes with its own standard of "doing it right", the total weight is more than any one person was built to carry.'),
                ('h', "You're not failing"),
                ('p', "This is the part I most wanted women to hear: you aren't failing, and you aren't falling behind. The blueprint just got impossibly heavy."),
                ('p',
                 "When you're carrying something that heavy, it's very easy to decide the problem is you. That if you were more organised, more disciplined, more grateful, you'd be able to do it all. I "
                 "don't think that's true. I think the list itself is the problem."),
                ('p', "Our mothers had one set of expectations. We were handed theirs and a whole new set, with the same 24 hours in a day. That's not a personal failure. That's maths."),
                ('h', 'So what do we do with that?'),
                ('p',
                 "I don't think the answer is to give up on what our generation fought for. I like having a career. I like having a life that's mine. I don't want my son to grow up thinking women have "
                 'to choose between a family and an identity.'),
                ('p', 'But I do think we get to put some things down. A few questions that help me look at the list honestly:'),
                ('p',
                 '• <strong>Whose rule is this?</strong> Is this something I actually value, or something I absorbed from social media, family or work culture?<br>• <strong>Does it need to be done well, '
                 'or just done?</strong> Not everything deserves my best. Some things deserve "good enough".<br>• <strong>Who else can carry this?</strong> A partner, a parent, a friend, a paid service, '
                 'a simpler version of the task.<br>• <strong>What would I tell my best friend?</strong> We are so much kinder to other women than we are to ourselves.'),
                ('p',
                 'When I run my own list through those questions, some things stay and some things shrink. Not everything on the list is a rule I chose. A lot of it is a rule I inherited, or one I '
                 'picked up from scrolling at 11pm.'),
                ('h', 'A note on "effortless"'),
                ('p',
                 'The hidden rule in all of this is that it should look easy. The perfect lunchbox, the glowing skin, the calm voice at bedtime, the promotion, the workout selfie. We show the result and '
                 'hide the scramble, and then every other woman compares her messy behind-the-scenes to our highlight reel.'),
                ('p',
                 "I share my life online, so I know I'm part of that too. That's one reason I like talking about the scramble out loud. Nothing about raising a toddler while working full time is "
                 "effortless, and I think more of us should say so. It doesn't make you less capable. It makes you honest."),
                ('h', 'Rewriting the blueprint together'),
                ('p',
                 "I also don't want this to become one more thing women have to fix alone. The heavy blueprint is held up by a lot of people: workplaces that expect you to work like you have no kids and "
                 "parent like you have no job, families who still expect the home to run on one person's effort, and a culture that celebrates the woman who does everything instead of asking why she has "
                 'to.'),
                ('p',
                 'Partners can take whole jobs off the list, not just "help". Workplaces can stop treating flexibility like a favour. And the rest of us can stop clapping for burnout dressed up as '
                 'productivity.'),
                ('p', "Our mothers fought so we could have choices. Maybe our fight is making sure those choices don't come with an impossible price."),
                ('ask',
                 "What's one rule you're putting down this year?",
                 'Something you were told a "good" woman, wife or mom should do that you\'ve decided isn\'t yours to carry. Tell me in the comments on Instagram or email me at '
                 "aanchal@nurturedbyaanchal.com. With your permission, I'll share a few answers (anonymously if you like) in a follow-up post."),
                ('p',
                 "<small>This post expands on my own Reel, which reacts to a short podcast clip. It's my personal opinion, not mental health advice. If you're feeling burnt out or overwhelmed, talking "
                 'to your doctor or a counsellor can really help.</small>')]},
    {'slug': 'your-peace-is-expensive-protect-it',
     'title': 'Your peace is expensive. Stop giving out free passes.',
     'summary': 'If emotional damage had an hourly rate, women would be rich. Why I think moms especially need to stop handing out free access to their peace.',
     'date': '2026-11-27',
     'date_label': 'November 27, 2026',
     'read': '6 min read',
     'image': '/images/album/cozy-sweater.jpg',
     'blocks': [('p', 'One of my Reels had a single line on screen: if emotional damage had an hourly rate, women would be rich.'),
                ('p',
                 'I meant it as a joke, but only half. In the caption I wrote: your peace is expensive. Stop giving free passes to people who constantly drain you. I want to talk about that second half '
                 'properly.'),
                ('ig', 'https://www.instagram.com/reel/DfYbkNXMj_l/', 'Watch the Reel on Instagram'),
                ('h', 'The invisible invoice'),
                ('p',
                 'Think about the hours that never show up on any timesheet. The phone call that leaves you tense for the rest of the evening. The family group chat that turns every decision you make '
                 'into a debate. The colleague who only comes to you with problems. The relative who always has a comment about your weight, your parenting, your job or your marriage.'),
                ('p', 'Each of those costs something. Energy. Patience. Sleep. The mood you bring home to your kids. If you added it all up and sent an invoice, a lot of women would be owed a fortune.'),
                ('quote', 'Your peace is not free. Stop acting like it is.'),
                ('h', 'Why women hand out free passes'),
                ('p',
                 "Most of us were raised to keep the peace, not to protect our own. Be nice. Adjust. Don't make a scene. Don't upset the elders. Smile through it and talk about it later, or better yet, "
                 'never.'),
                ('p',
                 "So we absorb things. We keep answering the calls that ruin our day. We keep explaining ourselves to people who've already decided they don't agree. We keep showing up for people who "
                 "don't show up for us. And then we wonder why we're so tired."),
                ('p',
                 "For moms, there's an extra layer. When you're responsible for small people, your energy isn't only yours. It's also the patience you have at bath time, the calm you bring to bedtime, "
                 'the attention you give to a toddler who wants to show you the same block tower for the fifth time. When someone drains you, your family often pays for it too.'),
                ('h', 'What a boundary actually is'),
                ('p',
                 '"Set boundaries" has become one of those phrases everyone says and nobody explains. Here\'s how I think about it. A boundary isn\'t a wall, and it isn\'t a punishment. It\'s simply a '
                 "decision about what you'll allow to take from you, and what you'll do when someone crosses that line."),
                ('p', 'It can be very small:'),
                ('p',
                 '• Not answering a call during dinner and calling back when you\'re ready.<br>• Leaving a group chat on mute.<br>• Saying "I\'ve already decided, but thank you" and then changing the '
                 'subject.<br>• Spending less time with someone who always leaves you feeling worse.<br>• Not explaining a decision that was yours to make in the first place.'),
                ('p', "You don't need a dramatic confrontation. Most boundaries are quiet. You just stop paying the invoice."),
                ('h', 'Signs your peace is being overdrawn'),
                ('p', "Sometimes we don't notice how much we're paying until the account is empty. A few signs worth paying attention to:"),
                ('p',
                 "• You feel your shoulders tighten when a certain name lights up your phone.<br>• You rehearse conversations in your head long after they're over.<br>• You're short with your kids or "
                 'partner after spending time with a particular person.<br>• You say yes, then spend the next week resenting it.<br>• You feel like you need to recover after a visit that was supposed to '
                 'be fun.'),
                ('p',
                 "None of these mean that person is a villain. They just mean the relationship, as it is right now, costs you more than it gives. That's useful information. You can decide what to do "
                 'with it.'),
                ('h', 'Start with one small boundary'),
                ('p',
                 "If this feels big, pick one thing. One call you'll let go to voicemail. One topic you'll stop discussing with one person. One evening a week where your phone goes on Do Not Disturb "
                 'after the kids are in bed. Small boundaries are easier to keep, and every one you keep makes the next one easier.'),
                ('p', "Expect some pushback. People who are used to unlimited access usually notice when it changes. That doesn't mean you're doing it wrong. It usually means it's working."),
                ('h', "But what if it's family?"),
                ('p',
                 'This is the hard part, especially in South Asian families, where so much is built on obligation and respect for elders. Protecting your peace can feel like disrespect, and the guilt '
                 'can be loud.'),
                ('p',
                 "I don't think protecting your peace means cutting everyone off. It can mean loving someone and still deciding how much access they get to you. You can respect your elders and still not "
                 'hand them a vote on every part of your life. You can pick up the phone and still end the call when it turns.'),
                ('p',
                 "And if you're married, this is something to talk about together. Partners can protect each other's peace, especially when the draining comments are coming from their side of the "
                 'family.'),
                ('h', "Your peace is part of your family's peace"),
                ('p',
                 "It's easy to feel that protecting your energy is selfish. I think it's one of the most practical things a mom can do. A calmer you shows up better for everything else that matters: "
                 'your work, your relationships, and the small, ordinary moments with your kids.'),
                ('p', "So this is your permission slip. You don't owe everyone unlimited access to you. Your peace is expensive. Charge accordingly."),
                ('ask',
                 "Who's getting your invoice today?",
                 "No names needed. Tell me what kind of drain you're done paying for, and one small boundary you're going to try this week. Comment on my Instagram or email me at "
                 "aanchal@nurturedbyaanchal.com. I'll share a few of your boundaries (anonymously, with permission) in a follow-up post."),
                ('p',
                 "<small>This post expands on my own Reel. It's my personal opinion, not mental health advice. If a relationship feels unsafe, or stress is affecting your health, please talk to a "
                 'doctor, a counsellor or someone you trust.</small>')]},
    {'slug': 'vegetarian-indian-dinners-kids-enjoy-week-plan',
     'title': 'A week of vegetarian Indian dinners kids can enjoy',
     'summary': 'Seven mild, family-friendly vegetarian Indian dinners for the week, with how to make each one work for kids and grown-ups from the same pot.',
     'date': '2026-11-26',
     'date_label': 'November 26, 2026',
     'read': '7 min read',
     'image': 'https://images.unsplash.com/photo-1630409351211-d62ab2d24da4?w=1200&h=800&fit=crop&crop=entropy&q=80&auto=format',
     'blocks': [('p', "One of the questions I get the most from other moms is some version of this: which vegetarian Indian meals will my kids actually eat, so I'm not cooking two dinners every night?"),
                ('p',
                 "I work full time and I'm raising a two-year-old, so I'm not cooking separate kids' meals on a Tuesday either. What works for me is choosing dishes that are mild at the base, then "
                 "adding the heat and the extras for the grown-ups at the end. Here's a full week of vegetarian Indian dinners built that way, all with recipes on this site."),
                ('h', 'Which vegetarian Indian meals do kids usually enjoy?'),
                ('p', "There's no single answer, because every child is different. But the dishes that tend to go down well with little ones have a few things in common:"),
                ('p',
                 '• <strong>Mild and soft.</strong> Dal, khichdi, rice dishes and paneer can all be made with almost no chilli.<br>• <strong>Familiar textures.</strong> Rice, roti and potato are easy '
                 'wins, and they carry the less familiar flavours.<br>• <strong>Something to hold.</strong> Wraps, small chillas and roti rolls make dinner feel like finger food.<br>• <strong>A cool '
                 'side.</strong> Plain yogurt or raita next to anything spiced makes it easier for kids to try.'),
                ('p', "With that in mind, here's the week."),
                ('h', 'Monday: moong dal tadka with rice'),
                ('p',
                 'Start the week with something gentle. <a href="/recipes/weeknight-moong-dal-tadka/">30-minute moong dal tadka</a> uses yellow moong, which needs no soaking and cooks in about 20 '
                 "minutes. Take the kids' portion out before the tadka goes in, or give them a tadka with just ghee and cumin. Serve with rice and a spoon of ghee on top."),
                ('h', 'Tuesday: one-pot vegetable pulao and raita'),
                ('p',
                 '<a href="/recipes/one-pot-vegetable-pulao-weeknight/">One-pot vegetable pulao</a> is rice with carrots, peas and beans, flavoured with whole spices instead of chilli powder. Fish out '
                 'the whole spices before serving little ones. Add cubes of paneer at the end if you want it more filling, and serve with plain yogurt or raita.'),
                ('h', 'Wednesday: paneer bhurji wraps'),
                ('p',
                 'Midweek is when I want dinner done fast. <a href="/recipes/paneer-bhurji-lunchbox-wrap/">Paneer bhurji wraps</a> take about 15 minutes, and rolling the filling into a roti or tortilla '
                 "turns it into something kids can hold. Leave out the green chilli, and cut the wraps into small pinwheels for younger children. Leftovers go into tomorrow's lunchbox."),
                ('h', 'Thursday: vegetable khichdi'),
                ('p',
                 '<a href="/recipes/one-pot-vegetable-khichdi-toddler/">One-pot vegetable khichdi</a> is rice, dal and whatever vegetables are left in the fridge by Thursday, all cooked soft in one pot. '
                 "It's the easiest way I know to get dal, rice and vegetables into one bowl. Adults can add pickle or a spicier tadka on top."),
                ('h', 'Friday: aloo gobi with roti and dal leftovers'),
                ('p',
                 '<a href="/recipes/dry-aloo-gobi-sabzi/">Dry aloo gobi</a> is potato and cauliflower with turmeric, cumin and ginger. Potato is usually an easy sell, and small cauliflower pieces double '
                 'as finger food. Roll some into a roti with a little yogurt for kids who like a wrap.'),
                ('h', 'Saturday: chana masala with rice'),
                ('p',
                 '<a href="/recipes/easy-chana-masala-instant-pot/">Easy chana masala</a> uses canned chickpeas, so it\'s a 40-minute dinner. For kids, skip the green chilli and chilli powder and stir a '
                 'spoon of yogurt into their bowl. For very young children, mash the chickpeas a little. Make extra, because it tastes even better the next day.'),
                ('h', 'Sunday: rajma chawal'),
                ('p',
                 '<a href="/recipes/sunday-rajma-chawal/">Sunday rajma chawal</a> is the slow one, with mostly hands-off simmering. Kidney beans in a mild onion-tomato gravy over rice is a combination a '
                 'lot of kids already know. Make a big pot and freeze half for a busy night next week. Kidney beans must always be cooked until completely soft.'),
                ('h', 'Easy swaps and extras'),
                ('p',
                 'If one of these doesn\'t suit your family, swap in <a href="/recipes/south-indian-curd-rice-toddler-lunchbox/">South Indian curd rice</a>, which is mild and cooling and needs no '
                 'reheating, <a href="/recipes/south-indian-lemon-rice-lunchbox/">lemon rice</a> made from leftover rice, or <a href="/recipes/mini-besan-chilla-toddler-finger-food/">mini besan '
                 'chillas</a>, small savoury pancakes that work as finger food for dinner or breakfast. For mornings, <a href="/recipes/kanda-poha-15-minute-breakfast/">kanda poha</a> and <a '
                 'href="/recipes/vegetable-upma-breakfast/">vegetable upma</a> are both ready in about 15 minutes.'),
                ('h', 'How I make one pot work for everyone'),
                ('p',
                 "• <strong>Spice at the end.</strong> Cook the base mild, pull out the kids' portion, then add chilli and garam masala for the adults.<br>• <strong>Serve it in parts.</strong> Some kids "
                 "prefer rice, dal and vegetables side by side rather than mixed. It's the same dinner, just plated differently.<br>• <strong>Keep a safe food on the plate.</strong> Rice, roti or yogurt "
                 'next to a new dish takes the pressure off.<br>• <strong>Let them help.</strong> Even a toddler can wash peas, tear coriander or stir the yogurt.<br>• <strong>Repeat without '
                 'guilt.</strong> Kids often need to see a food several times before they try it. Serving dal again next week is not a failure.'),
                ('h', 'Shopping basics for the week'),
                ('p',
                 'Most of this week runs on a short list: basmati rice, yellow moong dal, canned chickpeas, dried or canned kidney beans, a block of paneer, onions, tomatoes, ginger, garlic, potatoes, a '
                 'cauliflower, frozen mixed vegetables, plain yogurt and a basic spice box (cumin, turmeric, coriander powder, garam masala and a mild chilli powder). If you like a printed plan, my free '
                 '<a href="/guides/weeknight-dinner-plan.pdf">weeknight dinner plan</a> has a week at a glance and a shopping list.'),
                ('ask',
                 "What's the one Indian dinner your kids always ask for?",
                 "And which one do they refuse every time? Tell me in the comments on Instagram or email me at aanchal@nurturedbyaanchal.com. I'll use your answers to plan the next set of "
                 'family-friendly recipes.'),
                ('p',
                 "<small>Every child is different. Check with your doctor about your own child's diet and allergies, and cut food into safe sizes for little ones. Leave whole nuts and whole spices out "
                 "of small children's portions.</small>")]},
    {'slug': 'log-kya-kahenge-stop-letting-it-decide-for-women',
     'title': '"Log kya kahenge": the most expensive excuse we have',
     'summary': 'Why I think "what will people say" holds women back more than almost anything else, and what real support for a woman\'s ambition looks like.',
     'date': '2026-11-26',
     'date_label': 'November 26, 2026',
     'read': '6 min read',
     'image': '/images/album/eat-coconut.jpg',
     'blocks': [('p', "Four words. Every South Asian girl has heard them before she's old enough to understand them: <em>log kya kahenge</em>. What will people say?"),
                ('p',
                 'I reacted to a scene from a Zee5 show on my Reels where a family is wrestling with exactly this question, and the caption I wrote was simple: <em>log kya kahenge</em> is the most '
                 "expensive excuse we use to hold women back. It's one of my most watched Reels this month, so I want to say the rest of what I think here, with more room than a short video gives me."),
                ('ig', 'https://www.instagram.com/reel/Df552Dis-Bo/', 'Watch the Reel on Instagram'),
                ('h', 'Why I call it expensive'),
                ('p', "We usually talk about <em>log kya kahenge</em> like it's a small thing. A bit of gossip. A raised eyebrow at a family function. Something you roll your eyes at and move on from."),
                ('p',
                 'But think about what it actually costs. The degree a girl didn\'t choose because it wasn\'t "suitable". The job offer in another city, or another country, that she turned down because '
                 "a daughter-in-law shouldn't be that far away. The marriage she stayed in longer than she should have. The business idea that stayed an idea. The workout she skipped, the outfit she "
                 'changed, the opinion she swallowed at the dinner table.'),
                ('p',
                 "None of those things show up on a bill. But they add up to a whole life that was a little smaller than it needed to be. That's the price, and it's almost always the woman who pays it."),
                ('quote', "The neighbours won't pay your bills, build your career or live with your regrets."),
                ('h', 'Society will have an opinion either way'),
                ('p', "Here's the part that took me a long time to see. Society always has an opinion. Not sometimes. Always."),
                ('p',
                 "If you take the big opportunity abroad, people will talk about how you left your parents. If you stay inside the lines they drew for you, people will still talk, about why you aren't "
                 "married yet, why you're married but not pregnant yet, why you went back to work, why you didn't. There is no version of your life that the aunties will fully approve of."),
                ('p', "So if they're going to talk anyway, the only real question is: whose life are you living while they do it?"),
                ('p',
                 "I share my life online as a working mom. I work full time in home insurance, I'm raising a two-year-old, and I go to the gym when I can steal the time. Every one of those choices is "
                 "something someone, somewhere, has an opinion about. I've learned that I can listen to an opinion without handing it the steering wheel."),
                ('h', 'Who "log" actually are'),
                ('p',
                 "It's worth asking, honestly: who are these <em>log</em>? When you write the list down, it's usually a handful of relatives, a few neighbours and some people from the community WhatsApp "
                 "group. People who will not be there when the bills are due, when the career stalls, or when you're lying awake at 2am wondering what would have happened if you'd said yes."),
                ('p',
                 "Often they're not even bad people. A lot of the time it's fear talking. Our parents' generation grew up where reputation was protection, and anything unfamiliar felt risky. I "
                 "understand that. But understanding where a fear comes from doesn't mean you have to let it decide your future."),
                ('h', 'Women carry it the most'),
                ('p',
                 "Boys hear <em>log kya kahenge</em> too, but let's be honest about who carries more of it. A son who moves abroad for work is ambitious. A daughter who does the same is selfish. A man "
                 'who goes back to work after a baby is a provider. A woman who does it is asked how she can leave her child all day.'),
                ('p',
                 "And the pressure doesn't stop at marriage. It just changes address. Now it's the in-laws' neighbours, the in-laws' relatives, the new community. Every life stage comes with a new set "
                 "of people whose opinion you're supposed to manage."),
                ('p',
                 "That's why I framed my Reel the way I did. This isn't only about one family scene in a show. It's about how many women's futures quietly get decided by people who have no stake in how "
                 'those futures turn out.'),
                ('h', 'What real support looks like'),
                ('p',
                 'In my caption I wrote that real support means backing a woman\'s ambition even when the world questions it. I want to be specific about what that means, because "support" is easy to '
                 'say.'),
                ('p',
                 '• For parents: when your daughter tells you about an opportunity, let your first question be "how can we help?" and not "what will people think?" You can share your worries. Just '
                 "don't make them her ceiling.<br>• For partners: stand next to her in the room when the comments come. Don't leave her to defend her choices alone at family gatherings.<br>• For "
                 'in-laws: remember what it felt like when it was you being judged. You get to decide that it stops with you.<br>• For friends: cheer loudly. A woman who is going against the grain needs '
                 'at least a few people who are openly on her side.'),
                ('p',
                 'And for us, the women: notice when <em>log kya kahenge</em> is the real reason behind a "no". Sometimes there\'s a good, practical reason not to do something. But sometimes, if you\'re '
                 "honest, the only reason is what people will say. That's the one I want us to stop accepting."),
                ('h', 'Start with one decision'),
                ('p',
                 "You don't have to blow up your whole life to start. Pick one decision, big or small, that you've been holding back only because of other people's opinions. The class you want to take. "
                 'The job you want to apply for. The trip. The way you want to raise your child. The boundary you want to set.'),
                ('p',
                 'Make that one decision for yourself, and see what actually happens. Usually, people talk for a while, and then they find someone else to talk about. You, on the other hand, get to live '
                 "with the result. Make sure it's a result you chose."),
                ('p', 'I want my son to grow up in a home where the question is "is this right for us?" and not "what will people say?" That\'s a habit that starts with the grown-ups.'),
                ('ask',
                 "What's one decision you made despite log kya kahenge?",
                 "How did it turn out, and how long did the talking last? Tell me in the comments on Instagram or email me at aanchal@nurturedbyaanchal.com. With your permission, I'll share a few "
                 'stories (anonymously if you like) in a follow-up post, because I think a lot of women need to hear that it can be done.'),
                ('p',
                 "<small>This post expands on my own Reel, which reacts to a short clip from a show streaming on Zee5. It's my personal opinion. If family pressure is affecting your wellbeing, a "
                 'counsellor can really help.</small>')]},
    {'slug': 'win-your-next-choice-habits-for-busy-moms',
     'title': 'Forget changing your life. Just win your next choice.',
     'summary': 'Three of my Reels say the same thing in different ways: stop waiting for a big reset, believe you deserve more, and keep small promises to yourself.',
     'date': '2026-11-26',
     'date_label': 'November 26, 2026',
     'read': '6 min read',
     'image': '/images/album/lunch.jpg',
     'blocks': [('p', 'Every January, and honestly every Monday, a lot of us promise ourselves a whole new life. New routine, new body, new habits, new everything. And by Thursday, most of it is gone.'),
                ('p', "I've been posting a few short Reels about this lately, and when I put them side by side I realised they're all saying the same thing. So here's the longer version, in one place."),
                ('ig', 'https://www.instagram.com/reel/Df0wTrIsc07/', 'Watch the Reel on Instagram'),
                ('h', 'Win your next choice'),
                ('p', 'The first one says: forget "changing your life". Just win your next choice.'),
                ('p',
                 "I love this idea because it's the only version of change that fits into a mom's day. I work full time in home insurance and I'm raising a two-year-old. I don't have a spare week to "
                 'reinvent myself. What I do have is the next hour, the next meal and the next thought.'),
                ('p',
                 "Your body, your focus and your mindset aren't built by the promises you make about someday. They're built by what you do on repeat. That's good news, because it means you don't need a "
                 'perfect plan. You need the next small choice to go a little better than the last one.'),
                ('p', 'What does that look like in real life? It can be as small as:'),
                ('p',
                 "• Going to bed twenty minutes earlier instead of scrolling.<br>• Taking a ten-minute walk at lunch instead of eating at your desk.<br>• Packing tomorrow's lunch while dinner is "
                 "cooking.<br>• Putting the phone in another room for the first half hour with your child after work.<br>• Saying one kind thing to yourself when you'd normally say something harsh."),
                ('p', 'None of these will change your life on their own. Repeated for a few months, they quietly do.'),
                ('quote', "You don't need a new life. You need a better next hour."),
                ('h', 'Choose your hard'),
                ('p', 'Another Reel I posted had one line on it: choose your suffering, the pain of discipline today or the pain of regret tomorrow.'),
                ('p',
                 "That sounds dramatic, but it's really just honest. Everything has a cost. Getting up early for a workout is hard. Not doing it and feeling stuck six months later is also hard. Saying "
                 "no to something you don't have the energy for is uncomfortable. Saying yes and resenting it is uncomfortable too."),
                ('p',
                 "There's no easy option, only a choice about which kind of hard you'd rather carry. You're not choosing between hard and easy. You're choosing between two kinds of hard, and one of them "
                 'leaves you better off.'),
                ('p',
                 "To be clear, this isn't about pushing through when your body or your mind is telling you to stop. Rest is a choice too, and some weeks it's the right one. A missed week is not a "
                 'failure.'),
                ('ig', 'https://www.instagram.com/reel/Df8eot3MBj4/', 'Watch the Reel on Instagram'),
                ('h', 'Believe you deserve it'),
                ('p',
                 'The third Reel is the one that got the most views of the three. The words on screen say you really can have anything you want in this life if you have the audacity to believe you '
                 "deserve it. In the caption I wrote: your life only expands to the size of what you believe you're worthy of."),
                ('p',
                 "I think this is the piece that sits under the other two. A lot of women, and especially a lot of moms, don't fail at habits because they're lazy. They stop because, deep down, they "
                 "don't think they're allowed to want more. More time. More money. More energy. More of a life that's their own."),
                ('p',
                 "We're raised to put everyone else first, and then we become mothers and that instinct goes into overdrive. Wanting something for yourself starts to feel selfish. So you wait for "
                 'permission that never comes.'),
                ('p', "Stop asking for permission to want more. That doesn't mean ignoring your family. It means believing you are also part of the family whose needs count."),
                ('h', 'Keep the promises you make to yourself'),
                ('p', 'My caption ended with this: build the habits, keep the promises you make to yourself, and watch everything shift.'),
                ('p',
                 "We are so good at keeping promises to other people. We'd never stand up a friend or miss a work deadline without a reason. But the promise to ourselves, the workout, the early night, "
                 'the hour to read, is the first thing we cancel when the day gets busy.'),
                ('p',
                 "Every time you keep a small promise to yourself, you're proving that you can be trusted. Every time you break one, you're teaching yourself that your plans don't really count. That's "
                 "why I'd rather make a tiny promise and keep it than a big one I'll drop by Wednesday."),
                ('p',
                 'So make the promise small enough that you can keep it on your worst day. Ten minutes, not an hour. One glass of water before coffee, not a whole new diet. Then keep it. Then make the '
                 'next one.'),
                ('h', 'A simple way to start this week'),
                ('p',
                 "If you want to try this, here's what I'd suggest. Pick one area: your body, your money, your mornings, your mind. Choose one small daily action in that area that takes under fifteen "
                 "minutes. Write it down somewhere you'll see it. And each night, just mark whether you did it."),
                ('p', "That's it. No big reset. No perfect Monday. Just a lot of next choices, one after another, made by a woman who believes she's worth the effort."),
                ('ask',
                 "What's the one small promise you're going to keep this week?",
                 "Tell me in the comments on Instagram or email me at aanchal@nurturedbyaanchal.com. I'd love to share a few of your small promises (with your permission) in a follow-up post, so other "
                 'moms can borrow them.'),
                ('p',
                 "<small>This post expands on my own Reels. It's my personal opinion and experience, not medical, fitness or mental health advice. If you're newly postpartum or managing a health "
                 'condition, check with your doctor before changing your routine.</small>')]},
    {'slug': 'skills-over-looks-women-at-work',
     'title': 'Stop judging women at work by how they look',
     'summary': 'Hair colour, clothes, a mom bun: none of it tells you if a woman is good at her job. Why I want us to stop confusing appearance with capability.',
     'date': '2026-11-25',
     'date_label': 'November 25, 2026',
     'read': '6 min read',
     'image': '/images/album/eat-pizza.jpg',
     'blocks': [('p',
                 'A couple of weeks ago I posted a Reel with one simple line on it: stop judging women by their appearance at work. It became one of my most watched Reels this month, which tells me this '
                 'is not a small thing for a lot of you.'),
                ('p', 'So I want to say it properly here, with more room than a 30-second video gives me.'),
                ('ig', 'https://www.instagram.com/reel/Dfn4R9cs0yn/', 'Watch the Reel on Instagram'),
                ('h', 'Appearance is not a job skill'),
                ('p',
                 "Corporate culture still has a habit that nobody likes to admit. Before anyone looks at a woman's track record, they've already formed an opinion about her from how she looks. Her hair "
                 'colour. Her outfit. Whether she wears makeup or doesn\'t. Whether she looks "put together" or looks like she did a daycare drop-off at 7:45 and came straight in.'),
                ('p',
                 "None of that tells you whether she can lead a project, handle a difficult client or solve the problem nobody else wanted to touch. Expertise, leadership and drive don't have a dress "
                 'code. And yet, so often, the first impression gets decided long before her work has a chance to speak.'),
                ('quote', 'Looks are a first impression. Skills are the whole story.'),
                ('h', 'It shows up in quiet ways'),
                ('p',
                 'This kind of bias is rarely loud. Nobody says "we didn\'t give her the project because of her hair". It\'s quieter than that. It\'s who gets spoken over in a meeting. Who gets asked to '
                 'take notes. Who gets described as "too much" or "not serious enough" in a conversation she\'s not part of. Whose idea only sounds good when someone else repeats it.'),
                ('p',
                 "And for women, the rules move. Dress up, and you're trying too hard. Dress simply, and you don't care. Wear something from your own culture, and suddenly it's a talking point. There's "
                 "no outfit that wins that game, so I've stopped trying to play it."),
                ('h', 'Moms get a version of this too'),
                ('p',
                 "I work full time in home insurance and I'm raising a two-year-old. Some mornings, every working mom looks exactly like what she is: a woman who has already done a full shift at home "
                 'before she logs on.'),
                ('p',
                 "Motherhood adds its own layer. There's an assumption that if you look tired, you're less committed. That if you leave on time for pickup, you care less. That the mom who comes back "
                 'from leave is somehow less sharp than before she left.'),
                ('p',
                 "I don't believe any of that. If anything, the moms I know have become ruthless about getting things done, because the clock at the end of the day is not optional. You learn to "
                 "prioritise fast when there's a little person waiting for you."),
                ('h', 'Let your work be loud'),
                ('p',
                 'In my Reel I said: let your performance speak so loudly that their assumptions become completely irrelevant. I still believe that, and I want to be careful about what I mean by it.'),
                ('p',
                 "I don't mean that it's your job to fix other people's bias by working twice as hard. That's not fair, and it's exactly how so many women burn out. What I mean is: don't shrink yourself "
                 'to fit their idea of what a professional looks like. Show up as you are, do excellent work, and keep a record of it.'),
                ('p', 'A few things that can help:'),
                ('p',
                 "• Write down your wins. Not for anyone else, for you. When review time comes, you'll have the facts ready instead of trying to remember.<br>• Say your idea out loud, and if someone "
                 'repeats it later, calmly say "yes, that\'s what I suggested earlier".<br>• Find one person at work who will say your name in rooms you\'re not in. A good mentor or manager matters more '
                 "than any outfit.<br>• Stop apologising for things that don't need an apology, like a daycare call or leaving on time."),
                ('h', 'Why it matters more than it seems'),
                ('p',
                 "A snap judgement in a hallway doesn't stay in the hallway. It turns into who gets invited to the client meeting, who gets the stretch project, who gets considered for the promotion, "
                 'and whose raise gets a little smaller. Over a few years, those small calls add up to a very different career.'),
                ('p',
                 "And when women see that pattern, many of them change themselves to avoid it. They spend money and time they don't have on looking a certain way, or they tone down the parts of "
                 "themselves that don't fit the mould. That's energy that could have gone into the actual work, or into their families, or into themselves."),
                ('h', 'What I want my son to see'),
                ('p',
                 "My son is growing up watching his mom go to work every day. I want him to grow up thinking it's completely normal to judge people by what they do and how they treat others, not by what "
                 'they look like walking in the door.'),
                ('p',
                 "That lesson doesn't come from a speech. It comes from what he hears at the dinner table, how we talk about the people we work with, and what we admire out loud. Kids notice "
                 'everything.'),
                ('h', 'This is for the people doing the judging too'),
                ('p',
                 "Most of us have done this at some point, if we're honest. Made a snap judgement about a colleague, a new hire, another mom at daycare, based on nothing more than how she looked that "
                 'day.'),
                ('p',
                 "So here's a small challenge for anyone who manages people, hires people, or just sits in meetings: the next time you form an opinion about a woman before she's said a word, notice it. "
                 'Then wait for her work. Judge that instead.'),
                ('p',
                 "And to the women reading this: your hair colour, your clothes, your skin, your accent, your mom bun, none of it is a measure of what you're capable of. Let them be surprised. That's "
                 'their problem, not yours.'),
                ('ask',
                 'Have you ever been underestimated at work because of your looks?',
                 "Or maybe you were the one who judged too fast and learned something. Tell me in the comments on Instagram or email me at aanchal@nurturedbyaanchal.com. With your permission, I'd love "
                 'to share a few stories (anonymously if you like) in a follow-up post.'),
                ('p',
                 "<small>This post expands on my own Reel. It's my personal opinion, not career or legal advice. If you're facing discrimination at work, your HR team or a lawyer can tell you what your "
                 'options are.</small>')]},
    {'slug': 'moms-dont-find-time-to-work-out-we-steal-it',
     'title': "Moms don't find time to work out. We steal it.",
     'summary': '"You\'re so lucky you have time to go to the gym." What that one hour actually costs a working mom, and why I still go.',
     'date': '2026-11-25',
     'date_label': 'November 25, 2026',
     'read': '6 min read',
     'image': '/images/album/sunglasses-son.jpg',
     'blocks': [('p', 'There\'s one comment I hear more than almost any other: "You\'re so lucky you have time to go work out as a mom."'),
                ('p', 'I know it\'s usually meant kindly. But I made a Reel about it, because the word "lucky" hides everything that happens around that one hour. Here\'s the longer version.'),
                ('ig', 'https://www.instagram.com/reel/DfqdLTHsmZX/', 'Watch the Reel on Instagram'),
                ('h', "It's not extra time"),
                ('p', 'Nobody handed me a spare hour. I work full time in home insurance. I have a two-year-old. The day already has more in it than it can hold.'),
                ('p',
                 "So when I go to the gym, the time doesn't come from nowhere. It comes from somewhere else. The second half of my Reel is me after the workout, basically sprinting through the rest of "
                 "the day to catch up on everything I put off so I could go. That's the honest picture. Moms don't find time to work out. We steal it, and we pay for it later."),
                ('quote', "Moms don't find time to work out. We steal it, and we pay for it later."),
                ('h', 'What "paying for it later" looks like'),
                ('p',
                 "It can be the laundry that waits until late at night. Emails answered faster than you'd like. A dinner that becomes a quick dal instead of something fancy. A shower in record time. "
                 'Everything that got pushed, now squeezed into the hours that are left.'),
                ('p',
                 "It's also the planning that nobody sees. Checking who's doing bedtime. Packing the gym bag the night before. Making sure the day still works for everyone else in the house before it "
                 'works for me.'),
                ('p', "None of this is a complaint. It's just the part that doesn't fit in a gym selfie."),
                ('h', 'So why do I still go?'),
                ('p',
                 "Because after my son was born, I wanted my health and my time back. So I started training again around my workday, and that's a big part of why I started sharing my life on Instagram "
                 'as Nurtured by Aanchal.'),
                ('p',
                 "I'm not a trainer and this isn't advice about what anyone else should do with their body. What I can say is that, for me, that hour is worth the scramble afterwards. It's time that "
                 'belongs to me in a day that mostly belongs to everyone else.'),
                ('p', "Some weeks I train, some weeks I just survive, and both are fine. A missed week is not a failure, it's a busy week."),
                ('h', 'Strict schedule or squeeze-it-in?'),
                ('p', "In my Reel I asked whether you're a strict-schedule mom or a squeeze-it-in-whenever mom. I asked because I don't think there's one right way."),
                ('p',
                 "The strict-schedule moms protect a fixed slot, early morning or right after work, and treat it like a meeting they can't cancel. The squeeze-it-in moms grab whatever window opens up: a "
                 'lunch break, a weekend nap time, 20 minutes at home with a dumbbell while dinner simmers.'),
                ('p',
                 "What works changes with the season of life. Right now, for me, it's whatever fits around work and a toddler. The only rule I try to keep is that something is better than nothing, and "
                 'that I don\'t have to earn it by being "done" with everything else first. I will never be done with everything else.'),
                ('h', 'If you live with a mom who wants that hour'),
                ('p',
                 "A lot of the time, whether a mom gets to work out has very little to do with motivation and everything to do with who else is holding the fort. If you're her partner, her parent or her "
                 'in-law, the most useful thing you can do is make the hour possible without making her ask for it every single time.'),
                ('p',
                 "Take bedtime on her gym night. Do the dinner dishes. Handle the morning so she can go early. And when she comes back, don't hand her the list of everything that happened while she was "
                 "gone. That's how the hour turns into a debt instead of a break."),
                ('h', 'Starting small counts'),
                ('p',
                 "If going to a gym feels impossible right now, that's completely okay. Movement doesn't have to look like my Reel. A walk with the stroller, a stretch after the kids are down, a short "
                 'home workout during nap time: it all counts, and it all starts the habit of putting yourself somewhere on the list.'),
                ('h', "What I'd love people to say instead"),
                ('p',
                 'If you see a mom who makes it to the gym, or the yoga class, or the walk around the block, maybe skip "you\'re so lucky". Try "good for you" or "how do you fit it in?" And then '
                 'actually listen to the answer, because the answer usually involves a partner who steps up, a grandparent who helps, a very early alarm, or a lot of things quietly moved around.'),
                ('p',
                 "And if you're a mom who wants to start but feels guilty taking the time: the guilt is normal, and it doesn't mean you're doing something wrong. Start small. Your family will be fine "
                 'for one hour. You might be surprised how much better you are for them when you come back.'),
                ('p', "If you're newly postpartum, please check with your doctor before starting or changing any exercise. Every body and every recovery is different."),
                ('ask',
                 'Are you a strict-schedule mom or a squeeze-it-in mom?',
                 "Where do you steal your time from, and what pays for it later? Tell me in the comments on Instagram or email me at aanchal@nurturedbyaanchal.com. I'll share a few of your routines "
                 '(with permission) in a follow-up post for moms trying to fit it in.'),
                ('p', "<small>This post expands on my own Reel. It's my personal experience, not medical or fitness advice.</small>")]},

    {
        "slug": "motherhood-trap-palki-sharma-working-moms",
        "title": "The motherhood trap: a working mom on why there's no \"right\" choice",
        "summary": "Palki Sharma told three stories of women judged for their motherhood choices. I've lived a version of every one of them.",
        "date": "2026-11-24", "date_label": "November 24, 2026", "read": "5 min read",
        "image": "/images/album/seattle-baby.jpg",
        "blocks": [
            ("p", "Palki Sharma did a short segment on her show about something every mom I know has felt and almost nobody says out loud: whatever you choose, someone will judge it."),
            ("yt", "U--v6SCU6KA", "\"The Motherhood Trap Women Can't Escape\", The Palki Sharma Show on India Global Review (YouTube)."),
            ("h", "What she said"),
            ("p", "She told three stories. A senior White House spokesperson stepped back from her job after having a baby, and was criticised for putting family first. A US congresswoman spoke openly about freezing her eggs, and was criticised for putting her career first. A young mayor in Japan announced maternity leave, and the country argued about whether she was allowed to take it."),
            ("p", "Her point: three different choices, the same backlash. She also shared a global figure: in 2020, far more mothers of young children than fathers were out of paid work. She called it the motherhood penalty."),
            ("h", "Why it hit me"),
            ("p", "I went back to my full-time job after my son was born. I've heard both versions. \"How do you leave him all day?\" And, from the other side, \"you're so lucky you have time to work out.\" Nobody says these things to dads."),
            ("p", "And I see my friends who chose to stay home get the opposite: \"what do you even do all day?\" Being a homemaker is one of the toughest, most underrated jobs there is. The judgement just changes shape."),
            ("quote", "There is no option that society doesn't have a comment on."),
            ("h", "Where I'd push it further"),
            ("p", "Palki ends by saying workplaces should stop making motherhood the price of admission. I agree. But I'd add home to that list. A flexible job means very little if, when you get home, the whole second shift is still yours."),
            ("p", "What helps, in my experience, is boring and practical: a partner who doesn't need to be asked, a manager who doesn't blink at a daycare call, and the confidence to stop explaining yourself to everyone else."),
            ("ask", "Did you go back to work, stay home, or do something in between?", "What's the comment you hear the most? Tell me on Instagram or email me. I'm collecting these for a follow-up post, and I'll only share yours with your permission."),
            ("p", "<small>My personal reaction to a publicly available video. Views from the show are paraphrased; watch the full segment for context.</small>"),
        ],
    },
    {
        "slug": "kiara-advani-postpartum-identity-shift",
        "title": "Kiara Advani said nobody talks about postpartum. She's right.",
        "summary": "On Raj Shamani's podcast, Kiara Advani spoke about the identity shift after having a baby and giving yourself grace. A working mom's take.",
        "date": "2026-11-24", "date_label": "November 24, 2026", "read": "5 min read",
        "image": "/images/album/maternity-white.jpg",
        "blocks": [
            ("p", "Kiara Advani talking about life six months after having her daughter has stayed with me all week."),
            ("yt", "DgIuV7rscMc", "\"Kiara Advani on the Emotional Reality of Motherhood\", Raj Shamani Clips (YouTube)."),
            ("h", "What she shared"),
            ("p", "She said she feels like a completely different person since becoming a mom, and that postpartum is something people don't talk about enough. It shows up differently for every woman, emotionally and physically."),
            ("p", "She spoke about the identity shift, about being harsh on herself in the early months, and about having to teach herself to give herself grace. She also said something I loved: that mothers and homemakers do more work than most of us can imagine, even though people assume they're \"not doing anything\" at home."),
            ("h", "Why it landed for me"),
            ("p", "Becoming a mom changed everything, including how much of me was left at the end of the day. Nobody prepares you for the part where you don't quite recognise yourself."),
            ("p", "That's a big reason I started sharing my postpartum fitness journey. Not to show a perfect \"bounce back\", but to show the slow, real version: some weeks I train, some weeks I just survive, and both are fine."),
            ("quote", "Grace isn't a reward for getting it right. It's what lets you keep going."),
            ("h", "What I'd tell a new mom"),
            ("p", "Your identity didn't disappear. It's being rebuilt. Talk about it, with your partner, your friends, your doctor if something feels off. And stop measuring yourself against a version of you that existed before the baby."),
            ("ask", "What changed in you after becoming a mom?", "The thing you didn't see coming. Share it on Instagram or email me, and I'll collect a few (with permission) in a follow-up post for new moms."),
            ("p", "<small>My personal reaction to a publicly available clip. Kiara Advani's words are paraphrased; watch the full conversation for context. Nothing here is medical advice. If you're struggling after birth, please speak to your doctor.</small>"),
        ],
    },
    {
        "slug": "indian-parents-we-gave-you-freedom",
        "title": "\"We gave you freedom\": are Indian parents toxic, or just scared?",
        "summary": "A psychiatrist on Raj Shamani's podcast explained why Indian parents interfere so much. My Short on this got 60K views, so let's go deeper.",
        "date": "2026-11-24", "date_label": "November 24, 2026", "read": "6 min read",
        "image": "/images/album/family-beach.jpg",
        "blocks": [
            ("p", "My YouTube Short asking whether Indian parents are toxic, or whether it's unintentional emotional guilt, crossed 60K views. Clearly a lot of you feel this. So when I found this clip, I had to write about it."),
            ("yt", "bTu1oVuyGX0", "\"Love, Control or Fear? Why Indian Parents Interfere\", a psychiatrist on Raj Shamani Clips (YouTube)."),
            ("h", "What the psychiatrist said"),
            ("p", "He starts with a line every Indian kid has heard: \"we gave you so much freedom.\" His point is that freedom isn't something parents hand out. It's already yours."),
            ("p", "Then he explains where the control comes from. Our parents' generation worked incredibly hard, often with very little money and no safety net. Their way of living kept the family safe, so anything different feels wrong to them, not because it is wrong, but because it's unfamiliar. A lot of it is fear: of society, of money, of their child getting hurt."),
            ("p", "He's also honest that emotional guilt is very strong in Indian families, and that trying to completely change a 60-year-old's belief system is close to impossible. His practical advice: decide what you actually want, accept that there may be consequences, and stop spending all your energy trying to convert your parents."),
            ("h", "Where I land"),
            ("p", "This is exactly what I was getting at in my Short. Most of our parents aren't villains. They're scared, and fear comes out as control. That doesn't make the guilt okay, but it makes it understandable."),
            ("p", "Now that I'm a parent, I see it from both sides. I already catch myself wanting to protect my son from every hard thing. The question I keep asking myself is: is this about his safety, or about my comfort?"),
            ("quote", "You can love your parents and still make your own choices."),
            ("p", "And on <em>log kya kahenge</em>: it's the most expensive excuse we use to hold ourselves, and especially women, back. The neighbours won't pay your bills or live with your regrets."),
            ("ask", "Toxic, scared, or somewhere in between?", "What's one decision you made even though your family didn't agree? How did it turn out? Comment on my Instagram or email me. I'll share a few stories (anonymously, with permission) in a follow-up."),
            ("p", "<small>My personal reaction to a publicly available clip. Views are paraphrased; watch the full conversation for context. This isn't mental health advice. If family stress is affecting you, a counsellor can really help.</small>"),
        ],
    },
    {
        "slug": "successful-women-marriage-sandeep-das",
        "title": "\"Nobody likes a successful woman\"? A working wife responds",
        "summary": "Sandeep Das told Raj Shamani that successful, independent women struggle to marry because of how we're 'wired'. Here's where I agree and where I don't.",
        "date": "2026-11-24", "date_label": "November 24, 2026", "read": "6 min read",
        "image": "/images/album/wedding-veil.jpg",
        "blocks": [
            ("p", "Sandeep Das is back in my feed, this time with another big claim on Raj Shamani's podcast: that in Indian society, nobody really likes a successful, independent woman, and that's why so many high-achieving women struggle to find a partner."),
            ("p", "You can find the conversation by searching \"Sandeep Das Raj Shamani successful women\" on YouTube."),
            ("h", "What he argued"),
            ("p", "His reasoning has two parts. First, he says some men feel a very independent woman doesn't need them and can't be \"controlled\", and some older women resent younger women living life on their own terms when they never could."),
            ("p", "Second, he argues that men and women are wired differently: men look for beauty and peace, women look for resources, so a woman earning well wants someone earning more, and that man may prefer a less independent partner. He shares a classroom experiment and says this pattern has existed for thousands of years and won't change."),
            ("h", "Where he has a point"),
            ("p", "The first part is real. I've seen strong, self-made women judged for drinking once at a party, for buying their own flat, for being \"too much\". The comments rarely come from strangers. They come from aunties, relatives, sometimes other women."),
            ("h", "Where I disagree"),
            ("p", "I don't accept that this is fixed wiring that will run for another thousand years. Preferences are shaped by what we grow up seeing. My son is growing up watching his mom go to work every day, and that will shape what normal looks like to him."),
            ("p", "And \"men want peace\" shouldn't mean \"men want a woman with no opinions\". Peace in a marriage comes from respect and sharing the load, not from one person shrinking."),
            ("quote", "Empowerment isn't about competing with men. It's about refusing to feel small."),
            ("p", "To the successful women reading this: you don't need to dim yourself to be loveable. The right partner is proud of your salary, not threatened by it."),
            ("ask", "Is he right, or is this changing?", "Have you seen this play out, as a woman or a man? Tell me on Instagram or email me. I'd love to hear especially from men who are genuinely happy their partner earns more."),
            ("p", "<small>My personal reaction to a publicly discussed podcast conversation. His views are paraphrased; watch the full episode for context.</small>"),
        ],
    },
    {
        "slug": "patriarchal-bargain-saloni-khanna-women-and-money",
        "title": "The patriarchal bargain: meaning, examples and how to break the cycle",
        "summary": "What is the patriarchal bargain? The sociology term, who coined it, the mother-in-law example, and what Saloni Khanna said about women and money on Raj Shamani's podcast.",
        "date": "2026-11-24", "date_label": "November 24, 2026", "read": "7 min read",
        "updated": "2026-12-11T08:20:00-07:00", "updated_label": "December 11, 2026",
        "image": "/images/aanchal-kitchen.jpg",
        "blocks": [
            ("p", "The <em>patriarchal bargain</em> is a term from sociology for the strategies women use to gain security and some power inside a male-dominated system, by working within its rules instead of challenging them. Sociologist Deniz Kandiyoti coined it in her 1988 article <a href=\"https://doi.org/10.1177/089124388002003004\" rel=\"noopener\">\"Bargaining with Patriarchy\"</a> in the journal <em>Gender &amp; Society</em>."),
            ("h", "What the patriarchal bargain means"),
            ("p", "Kandiyoti described what she called \"classic patriarchy\" in South Asia and the Middle East. A young bride enters her husband's household and is subordinate to everyone in it, including her mother-in-law. By staying obedient and raising sons whose loyalty she can count on, she earns security and, later in life, authority over her own daughters-in-law. That trade is the bargain, and it is why the cycle keeps going: the women who paid the price are the ones who enforce it next. You can read a short summary on <a href=\"https://en.wikipedia.org/wiki/Patriarchal_bargain\" rel=\"noopener\">Wikipedia</a>."),
            ("p", "I heard it explained on a podcast episode that is older, but the idea has stuck with me for days."),
            ("yt", "KvbLepJMnb8", "\"Cheating Culture, Modern Dating, Patriarchy & Feminism\", Saloni Khanna on Figuring Out with Raj Shamani (YouTube). The patriarchy section is near the end."),
            ("h", "What she explained"),
            ("p", "Saloni Khanna, an economist and educator, describes it as a concept from sociology. A woman who suffered under patriarchy as a young daughter-in-law later becomes the mother-in-law, and instead of ending the cycle, she passes it on. \"We went through worse, so you can handle this.\" She gets out of the prison, and lets the next woman in."),
            ("p", "She also gives an example many of us know: a woman tells her mother-in-law she's being verbally abused, and is told she's lucky it isn't worse."),
            ("p", "Before that, she and Raj discuss women and money. Many women still hand their salary or financial decisions to someone else. Raj pushes back that financial literacy is a problem for everyone in India, men included, and they land somewhere in the middle: it comes down to who around you is talking about money."),
            ("h", "Why this one is personal"),
            ("p", "I work in insurance. I can tell you that the conversations Saloni describes, about which policy to buy, what to do if something happens, where the money actually is, are exactly the ones women are too often left out of. Not because we can't understand them, but because nobody brings us into the room."),
            ("quote", "Financial independence isn't about comparison. It's about freedom."),
            ("p", "And the patriarchal bargain explains so much of <em>log kya kahenge</em>. A lot of the pressure on young wives doesn't come from husbands. It comes from women who were hurt and never got to heal."),
            ("h", "How we break it"),
            ("p", "Start small. Know your own accounts and policies. Talk about money with your girlfriends, not just recipes and kids. And if you're the elder in the house one day, decide that what you went through stops with you."),
            ("faq", [("What is the patriarchal bargain?", "A term from sociology for the strategies women use to gain security and some power inside a male-dominated system by following its rules. Deniz Kandiyoti introduced it in 1988."),
                     ("Who coined the term patriarchal bargain?", "Sociologist Deniz Kandiyoti, in her article \"Bargaining with Patriarchy\", published in <em>Gender &amp; Society</em> in September 1988."),
                     ("What is an example of the patriarchal bargain?", "The mother-in-law cycle: a woman who was controlled as a young daughter-in-law gains authority as she gets older, and then expects the same obedience from her own daughter-in-law instead of ending it. Saloni Khanna gives this example on Raj Shamani's podcast."),
                     ("How do you break the patriarchal bargain?", "By deciding the cycle stops with you: knowing your own money and policies, talking openly with other women, and, if you become the elder in the house, not passing on what you went through.")]),
            ("ask", "Who handles the money in your home?", "Is it shared, one person, or still the elders? And have you seen the patriarchal bargain in your family? Share on Instagram or email me. I'll pull together your answers (anonymously) in a follow-up."),
            ("p", "<small>My personal reaction to a publicly available episode. Views are paraphrased; watch the full conversation for context. This isn't financial advice.</small>"),
        ],
    },
    {
        "slug": "feminism-in-reverse-sandeep-das-raj-shamani",
        "title": "\"Feminism is ending\"? A working mom reacts to Raj Shamani's podcast",
        "summary": "Sandeep Das told Raj Shamani that women are walking away from feminism and back to traditional roles. I work full time and I'm raising a toddler. Here's where I agree, and where I don't.",
        "date": "2026-11-24",
        "date_label": "November 24, 2026",
        "read": "6 min read",
        "image": "/images/album/brooklyn-bridge.jpg",
        "blocks": [
            ("p", "A clip from Raj Shamani's <em>Figuring Out</em> podcast has been all over my feed. His guest, author and leadership coach Sandeep Das, says feminism may be coming to an end, and that a lot of women are quietly choosing the \"old\" life again: marriage, kids, a smaller job, home first."),
            ("p", "I'm a mom of a two-year-old. I work full time in home insurance. I go to the gym when I can squeeze it in. So this one hit close to home, and I had to sit down and write about it."),
            ("yt", "MD-IinQ1J3M", "Clip: \"End of Feminism Is Near\" with Sandeep Das, from <a href=\"https://www.figuringout.co/link/fo-525\" rel=\"noopener\">Figuring Out episode 525</a> (Raj Shamani Clips on YouTube)."),
            ("h", "What he actually said"),
            ("p", "In short, his argument goes like this:"),
            ("p", "• Feminism, as he describes it historically, meant a woman could study what she wanted, work where she wanted, and share the labour at home equally.<br>• Now there's a big \"tradwife\" trend in the US. He points to surveys and viral videos where women say they were sold a lie: work crazy hours, skip marriage, skip kids, and you'll be free and happy.<br>• Instead, a lot of them say they ended up lonely and burnt out. They look at their mom's life, a smaller job, a husband, a home to come back to, and think it wasn't so bad.<br>• He predicts the provider-and-nurturer roles will come back, because society moves in waves. And he doesn't think a full role reversal, where the woman provides and the man stays home, will really work, because our subconscious wiring is hard to change."),
            ("h", "Where I agree with him"),
            ("p", "The burnout is real. I see it in my friends and I feel it in myself. Nobody told us that \"having it all\" often means doing it all, at the same time, on four hours of sleep."),
            ("p", "And choosing home is not a failure. I've said this on my page before and I'll keep saying it: being a homemaker is one of the toughest, most underrated jobs out there. If a woman looks at her life and decides family comes first, that is her choice, and it deserves respect, not a lecture."),
            ("p", "Interestingly, Das says this himself in the clip. A woman choosing the traditional life is, in a way, also feminism, because she's the one making the choice."),
            ("h", "Where I don't"),
            ("p", "This is where he loses me. He says that's not really what feminism means, because feminism means becoming a CEO and doing everything alone."),
            ("quote", "That was never the deal. The deal was choice."),
            ("p", "Feminism didn't promise every woman a corner office. It promised that the woman who wants the corner office can go for it, and the woman who wants to be home with her kids can do that too, without anyone deciding for her. My mom's generation often didn't get to choose. That's the difference."),
            ("p", "I also don't buy that roles are fixed in our brains. I work full time. My husband Anuj and I figure out our week together, and it looks different from how our parents did it. It isn't perfect. Some weeks are messy. But it's ours, and it works because we talk about it, not because one of us was wired for it."),
            ("p", "And honestly? The answer to burnout isn't to take women's options away. It's to make the options better: workplaces that don't expect 16-hour days, partners who share the load at home, and families who stop asking <em>log kya kahenge</em> every time a woman makes a decision for herself."),
            ("h", "What I think is really happening"),
            ("p", "I don't think women are rejecting feminism. I think we're rejecting the idea that there is one right way to be a woman, whether that's \"boss babe\" or \"perfect housewife\". Both can turn into a box."),
            ("p", "Real empowerment isn't about competing with men. It's about knowing your worth, whether you're building your own income or running an entire household. No matter which path you choose, someone will question it. So stop explaining, and start owning it."),
            ("ask", "Now I want to hear from you", "Is feminism ending, or just changing? Did you choose career, home, or a messy mix of both? Comment on my latest Reel or email me your story. I'll share the best answers (with your permission) in a follow-up post."),
            ("p", "<small>This post is my personal opinion, reacting to a publicly available podcast clip. Quotes and views are paraphrased from the episode; watch the full conversation for context.</small>"),
        ],
    },
]

# SHOP entries: {"name": ..., "url": affiliate link, "why": one line in her words}. Only products she uses.
SHOP = []


# Researched recipes, batch 1 (added Dec 20, 2026 by Claude, website-designer channel; Anuj approved publishing).
# Labelled "researched": none claims Aanchal cooked or tested them. Her toddler notes and photos stay hidden until she adds them.
RECIPES += [{'slug': 'masoor-dal-recipe-red-lentil-dal-toddlers',
  'title': 'Masoor dal (red lentil dal) in 25 minutes: mild for toddlers',
  'cat': 'Weeknight dinners',
  'summary': "Red lentils cook soft in about 15 minutes with no soaking, then get a ghee, garlic and fresh tomato tadka. The kids' bowl comes out "
             'before the chilli goes in. Stovetop or Instant Pot.',
  'prep': 5,
  'cook': 20,
  'servings': 4,
  'date': '2026-12-20',
  'colour': '#D9822B',
  'source': 'researched',
  'pressure': True,
  'freezer': True,
  'story': ['Masoor dal is split red lentils (masoor) simmered with turmeric until they fall apart into a thick, golden soup, then finished with a '
            'tadka: spices, garlic and tomato fried in ghee and poured over the top. Split red lentils need no soaking and are soft in about 15 '
            'minutes on the stove, so it is one of the fastest dals there is.',
            'How we checked this recipe: we compared the water, times and tadka against <a href="https://indianhealthyrecipes.com/masoor-dal-recipe" '
            'rel="noopener">Indian Healthy Recipes</a> (Swasthi), which cooks ½ cup red lentils in 1¼ to 1½ cups water for about 15 minutes on the '
            "stove or 7 minutes in an Instant Pot with a natural release, and the U.S. Department of Agriculture's <a "
            'href="https://wicworks.fna.usda.gov/recipe/masoor-dal" rel="noopener">WIC masoor dal</a>, which uses 2 cups water for 1 cup lentils '
            'with tomatoes added. This version sits between them, at 3 cups water for 1 cup lentils, because fresh tomatoes go into the tadka rather '
            'than the pot.',
            "For toddlers: the dal is cooked with turmeric and only a little salt, and the kids' portion is spooned out before the chilli. <a "
            'href="https://www.healthlinkbc.ca/healthlinkbc-files/meal-and-snack-ideas-your-1-3-year-old-child" rel="noopener">HealthLinkBC</a> '
            'suggests giving children ages 1 to 3 the same foods the family eats, made with little or no added salt. Serve it with <a '
            'href="/recipes/soft-roti-recipe-whole-wheat-chapati/">soft roti</a> or plain rice.',
            'Where it comes from: red dal finished with fried garlic appears in <a href="https://gutenberg.net.au/ebooks05/0500071h.html" '
            'rel="noopener">The Indian Cookery Book</a> (Thacker, Spink and Co., Calcutta, late 1800s), an anonymous household cookbook that is now '
            'in the public domain. This is our own modern version, rewritten and updated, with cup and gram measures and an Instant Pot option.'],
  'ingredients': ['1 cup (190 g) masoor dal (split red lentils)',
                  '3 cups water, plus a little hot water to loosen',
                  '½ tsp turmeric',
                  '¾ tsp salt (adjust for the grown-ups at the table)',
                  '2 tbsp ghee',
                  '1 tsp cumin seeds',
                  'Pinch of hing (asafoetida), gluten-free if needed',
                  '4 cloves garlic, thinly sliced',
                  '1 small onion, finely chopped',
                  '2 medium ripe tomatoes, finely chopped',
                  '¼ tsp garam masala',
                  '½ tsp Kashmiri chilli powder, for the grown-ups',
                  '2 tbsp chopped coriander',
                  'Squeeze of lemon, to serve'],
  'steps': ['Rinse the red lentils until the water runs almost clear.',
            'Simmer them with water and turmeric for about 15 minutes until they fall apart (or pressure cook 7 minutes in an Instant Pot with a '
            'natural release), then whisk and add salt.',
            'Make the tadka: cumin, hing and garlic in ghee, then onion until golden and fresh tomatoes until soft.',
            "Pour the tadka into the dal and simmer for 2 minutes. Spoon out the kids' portion.",
            "Stir chilli into the grown-ups' dal, finish with coriander and lemon, and serve with rice or roti."]},
 {'slug': 'baingan-bharta-recipe-oven-or-stovetop-toddlers', 'seo_title': 'Baingan bharta: gas flame, oven or air fryer',
  'title': 'Baingan bharta (smoky mashed eggplant), on the gas flame or in the oven: mild for toddlers',
  'cat': 'Weeknight dinners',
  'summary': 'Eggplant roasted until it collapses, then mashed into a ghee, onion and fresh tomato masala. Works on a gas burner, under the oven '
             'broiler or in an air fryer, and the soft mash is easy for little ones.',
  'prep': 15,
  'cook': 35,
  'servings': 4,
  'date': '2026-12-20',
  'colour': '#6B3E5E',
  'source': 'researched',
  'story': ['Baingan bharta is eggplant (baingan) roasted whole until the skin chars and the inside goes soft and smoky, then peeled, mashed and '
            'cooked with onion, tomato, garlic and ginger. It is a Punjabi favourite with roti, and because the eggplant is mashed, it is one of the '
            'softest vegetable dishes to share with a toddler.',
            'How we checked this recipe: <a href="https://www.indianhealthyrecipes.com/baingan-bharta" rel="noopener">Indian Healthy Recipes</a> '
            'roasts a 500 g eggplant over a moderately high gas flame for 12 to 14 minutes, turning it often, or halves it and broils it skin side '
            'up for 20 to 25 minutes, or air fries it at 200°C (400°F) for about 22 minutes whole. <a '
            'href="https://www.vegrecipesofindia.com/baingan-bharta-recipe/" rel="noopener">Veg Recipes of India</a> (Dassana Amit) uses the same '
            'doneness test both sites agree on: a knife slides into the thickest part with no resistance. Both cook the onion until soft before the '
            'tomatoes, and add the mashed eggplant last. We used two eggplants to serve four, and ghee instead of mustard oil.',
            'For toddlers: take out their portion before the chilli goes in, check it for any hard bits of charred skin, and serve it warm with '
            'strips of soft roti for dipping. <a href="https://www.healthlinkbc.ca/healthlinkbc-files/meal-and-snack-ideas-your-1-3-year-old-child" '
            'rel="noopener">HealthLinkBC</a> advises preparing food for children ages 1 to 3 with little or no added salt and always staying with '
            'them while they eat.',
            'Where it comes from: <a href="https://gutenberg.net.au/ebooks05/0500071h.html" rel="noopener">The Indian Cookery Book</a> (Thacker, '
            'Spink and Co., Calcutta, late 1800s, now public domain) has a "brinjal burta": eggplant roasted in hot ashes, scooped from its skin and '
            'mashed with onion and lime. This is our own modern version, with a cooked masala and three ways to roast it in a Canadian kitchen.'],
  'ingredients': ['2 large eggplants (about 1 kg in total), glossy and firm',
                  '3 tbsp ghee, divided',
                  '1 tsp cumin seeds',
                  '1 tsp ginger, finely grated',
                  '4 cloves garlic, finely chopped',
                  '1 large onion, finely chopped',
                  '3 medium ripe tomatoes, finely chopped',
                  '¼ tsp turmeric',
                  '1 tsp coriander powder',
                  '¾ tsp salt',
                  '¼ tsp garam masala',
                  '½ tsp Kashmiri chilli powder, for the grown-ups',
                  '1 green chilli, finely chopped, for the grown-ups (optional)',
                  '2 tbsp chopped coriander',
                  'Squeeze of lemon, to serve'],
  'steps': ['Roast the eggplants over a gas flame (12 to 15 minutes, turning), under the broiler (halved, skin side up, 20 to 25 minutes) or in an '
            'air fryer, until a knife slides in with no resistance.',
            'Cover them for 5 minutes, peel off the skin, scoop out any large seed pockets and mash the flesh.',
            'Cook cumin, ginger and garlic in ghee, then the onion until soft and light golden, then the tomatoes, turmeric, coriander powder and '
            'salt until thick.',
            'Stir in the mashed eggplant and cook uncovered for 8 to 10 minutes until it is no longer watery. Add garam masala and spoon out the '
            "kids' portion.",
            "Add chilli to the grown-ups' bharta, finish with coriander and lemon, and serve with roti."]},
 {'slug': 'ven-pongal-recipe-instant-pot-pressure-cooker-toddlers', 'seo_title': 'Ven pongal recipe: Instant Pot or pressure cooker',
  'title': 'Ven pongal (savoury moong dal rice) in the Instant Pot or pressure cooker: soft for toddlers',
  'cat': 'Breakfast',
  'summary': 'Rice and roasted moong dal cooked soft and creamy, with a ghee, cumin, pepper and ginger tempering. The South Indian breakfast made '
             'for the Pongal harvest festival in mid-January, and gentle enough for little ones.',
  'prep': 10,
  'cook': 30,
  'servings': 4,
  'date': '2026-12-20',
  'colour': '#E3B448',
  'source': 'researched',
  'pressure': True,
  'story': ['Ven pongal, also called khara pongal, is a Tamil breakfast of short-grain rice and split yellow moong dal cooked together until soft '
            'and porridge-like, then tempered with ghee, cumin, black pepper, ginger and curry leaves. It is the savoury dish cooked for Pongal, the '
            'Tamil harvest festival in mid-January, and eaten all year with coconut chutney and sambar.',
            'How we checked this recipe: <a href="https://www.indianveggiedelight.com/instant-pot-ven-pongal/" rel="noopener">Indian Veggie '
            'Delight</a> uses equal parts rice and moong dal (½ cup each) with 4 cups water, pressure cooks it on high for 8 minutes with a '
            '10-minute natural release, or for 3 to 4 whistles in a stovetop pressure cooker, then loosens it with ½ to 1 cup hot water. <a '
            'href="https://ministryofcurry.com/ven-pongal" rel="noopener">Ministry of Curry</a> toasts the dal for about a minute first and fries '
            "the tempering separately so the spices stay fragrant. This version follows the first site's ratio and times and the second site's "
            'toasting and separate tempering.',
            "For toddlers: pongal is soft and needs no chewing, so it is easy to share. The kids' bowl is spooned out before the green chilli and "
            'cashews go in. Whole cashews and whole peppercorns are choking risks for children under 4, as <a '
            'href="https://www.healthlinkbc.ca/healthlinkbc-files/preventing-choking-babies-and-young-children-child-care-providers" '
            'rel="noopener">HealthLinkBC</a> explains, so this recipe uses crushed pepper and keeps the cashews for the grown-ups.',
            'Where it comes from: rice and moong dal toasted in ghee and cooked together is one of the oldest dishes in Indian home cooking. <a '
            'href="https://gutenberg.net.au/ebooks05/0500071h.html" rel="noopener">The Indian Cookery Book</a> (Thacker, Spink and Co., Calcutta, '
            'late 1800s, now public domain) has a moong dal kitcheeree made the same way, by frying the rice and dal in ghee before the water goes '
            'in. This ven pongal is our own modern version.'],
  'ingredients': ['½ cup short-grain rice (sona masoori or similar, not basmati)',
                  '½ cup split yellow moong dal',
                  '4 cups water, plus ½ to 1 cup hot water to loosen',
                  '1 tsp salt (adjust)',
                  '3 tbsp ghee, divided',
                  '1 tsp cumin seeds',
                  '½ tsp black pepper, coarsely crushed',
                  '1 tsp ginger, finely grated',
                  '1 sprig curry leaves (about 12 leaves)',
                  'Pinch of hing (asafoetida), gluten-free if needed',
                  '1 green chilli, slit, for the grown-ups (optional)',
                  '10 cashews, for the grown-ups (optional)'],
  'steps': ['Toast the moong dal in a dry pot for about a minute, then rinse it with the rice.',
            'Pressure cook the rice, dal, water, salt and 1 tbsp ghee on high for 8 minutes with a 10-minute natural release (or 3 to 4 whistles in '
            'a stovetop cooker).',
            'Stir well, mashing lightly, and loosen with hot water until it is soft and creamy.',
            "Fry cumin, crushed pepper, ginger, curry leaves and hing in the remaining ghee and stir it in. Spoon out the kids' portion.",
            "Fry the green chilli and cashews in a little ghee for the grown-ups' pongal and serve hot with coconut chutney or sambar."]},
 {'slug': 'chicken-pish-pash-soft-chicken-and-rice-toddlers', 'seo_title': 'Chicken pish pash for toddlers (1917 recipe)',
  'title': 'Chicken pish pash: soft chicken and rice for toddlers, from a 1917 recipe',
  'cat': 'Toddler meals',
  'summary': 'Rice simmered in chicken broth until every grain swells soft, with shredded chicken and carrot stirred back in. A mild, one-pot '
             'Anglo-Indian comfort food that has been fed to little ones for over a century.',
  'prep': 10,
  'cook': 45,
  'servings': 4,
  'date': '2026-12-20',
  'colour': '#C9A66B',
  'source': 'researched',
  'story': ['Pish pash (also written pesh-pash) is an Anglo-Indian dish of rice cooked in plenty of chicken or mutton broth until it is very soft '
            'and porridge-like, with the meat shredded through it. It is mildly spiced with whole pepper, cinnamon and ginger, and has long been the '
            'food Indian and Anglo-Indian families cook for small children and for anyone feeling unwell.',
            'Where it comes from: <a href="https://gutenberg.org/ebooks/25914" rel="noopener">The Khaki Kook Book</a> by Mary Kennedy Core (1917), a '
            'collection of recipes "mostly from Hindustan" that is now in the public domain in the United States, calls it "Baby\'s Pesh-Pash": meat '
            'simmered until very soft and shredded, with a little rice cooked slowly in the broth until the grains swell. This is our own modern '
            'version, with boneless chicken, a carrot for colour, a safe cooking temperature and a reheating guide.',
            'How we checked this recipe: Anglo-Indian cookbook author <a href="https://bridget-white.com/chicken-pish-pash-rice/" '
            'rel="noopener">Bridget White</a> cooks 1 cup rice in 6 to 8 cups water with chicken, whole pepper and cinnamon, ginger and garlic, '
            'until thick and porridge-like, then rests it for 15 minutes with a spoon of ghee. <a '
            'href="https://kitchenofdebjani.com/2018/05/pish-pash-recipe" rel="noopener">Kitchen of Debjani</a> adds potato and milk and finishes it '
            'in 10 to 15 minutes once the rice goes in. This version uses 6 cups water for 1 cup rice and cooks the chicken separately first, so it '
            'can be checked and shredded.',
            'Food safety for little ones: Health Canada says chicken pieces are safely cooked at an internal temperature of 74°C (165°F), and '
            'leftovers should be reheated to the same temperature (<a '
            'href="https://www.canada.ca/en/health-canada/services/general-food-safety-tips/safe-internal-cooking-temperatures.html" '
            'rel="noopener">safe cooking temperatures</a>). Small chicken bones and whole spices are choking risks, as <a '
            'href="https://www.healthlinkbc.ca/healthlinkbc-files/preventing-choking-babies-and-young-children-child-care-providers" '
            'rel="noopener">HealthLinkBC</a> notes, which is why this recipe uses boneless thighs and keeps the whole spices in a tea strainer or '
            'muslin bag that comes out before serving.'],
  'ingredients': ['500 g boneless, skinless chicken thighs, cut into 4 or 5 pieces',
                  '6 cups water',
                  '8 black peppercorns, 1 small cinnamon stick and 2 green cardamom pods, tied in muslin or a tea infuser',
                  '1 small onion, finely chopped',
                  '1 tsp ginger, finely grated',
                  '2 cloves garlic, finely grated',
                  '½ tsp salt (adjust for the grown-ups)',
                  '1 cup basmati or short-grain rice, rinsed until the water runs clear',
                  '1 medium carrot, finely diced',
                  '1 tbsp ghee',
                  'A few mint or coriander leaves, chopped (optional)'],
  'steps': ['Simmer the chicken with the water, the bag of whole spices, onion, ginger, garlic and salt for about 20 minutes, until the thickest '
            'piece reaches 74°C (165°F).',
            'Lift out the chicken and shred it finely with two forks. Take out the spice bag.',
            'Add the rice and carrot to the broth and simmer gently, partly covered, for 20 to 25 minutes, stirring often, until the rice is very '
            'soft and porridge-like.',
            'Stir the chicken back in with the ghee, cover and rest for 10 minutes off the heat.',
            "Loosen with a little hot water if needed, check the kids' portion has cooled to just warm, and serve with a soft omelette or plain "
            'yogurt.']},
 {'slug': 'gajar-halwa-recipe-carrot-halwa-instant-pot-stovetop',
  'title': 'Gajar halwa (carrot halwa) with less sugar: Instant Pot or stovetop',
  'cat': 'Weekend',
  'summary': 'Grated carrots cooked in whole milk, then roasted in ghee with a little sugar and cardamom until fudgy. The Indian winter dessert, '
             'with a plain milky carrot portion for babies and toddlers taken out before the sugar goes in.',
  'prep': 15,
  'cook': 35,
  'servings': 4,
  'date': '2026-12-20',
  'colour': '#D2552B',
  'source': 'researched',
  'pressure': True,
  'freezer': True,
  'story': ['Gajar halwa (gajar ka halwa) is grated carrots slow-cooked in milk until the milk is absorbed, then cooked with sugar and ghee until '
            'thick, glossy and fudgy, and scented with cardamom. In North India it is made in winter, when red carrots are in season, and it is one '
            'of the most popular Diwali, Lohri and holiday sweets.',
            'How we checked this recipe: <a href="https://www.cookwithmanali.com/instant-pot-gajar-halwa/" rel="noopener">Cook with Manali</a> '
            'pressure cooks 500 g hand-grated carrots in ¾ cup whole milk on high for 4 minutes, with a 2-minute natural release, then cooks off the '
            'liquid with sugar and milk powder for about 7 minutes and roasts it in ghee for 8 to 9 minutes more. <a '
            'href="https://www.vegrecipesofindia.com/gajar-halwa-recipe-gajar-ka-halwa/" rel="noopener">Veg Recipes of India</a> simmers the carrots '
            'in whole milk on the stove until about three quarters of the milk has gone, then adds ghee, sugar and cardamom and cooks until the '
            'halwa is fudgy and ghee shows at the sides. Most versions use about ½ cup sugar for 500 g carrots. This one uses ⅓ cup, about a third '
            'less, and adds no condensed milk or khoya.',
            'For babies and toddlers: <a href="https://www.healthlinkbc.ca/healthlinkbc-files/meal-and-snack-ideas-your-1-3-year-old-child" '
            'rel="noopener">HealthLinkBC</a> advises preparing food for children ages 1 to 3 with little or no added sugar, so the little ones\' '
            'portion is spooned out after the carrots are soft in the milk and before any sugar goes in. Their halwa is just carrots, milk and a '
            "pinch of cardamom. The chopped nuts go on the grown-ups' bowls only, because whole and chopped nuts are a choking risk for children "
            'under 4.',
            'This halwa is our own version, built from the methods above, and is not adapted from an old cookbook.'],
  'ingredients': ['500 g carrots (about 6 large), peeled and grated by hand',
                  '1 cup whole milk (3.25%) for the Instant Pot, or 3 cups for the stovetop',
                  '2½ tbsp ghee, divided',
                  '⅓ cup (65 g) sugar',
                  '¼ cup (25 g) milk powder (optional, makes it richer)',
                  '¼ tsp cardamom powder',
                  '2 tbsp chopped cashews or pistachios, for the grown-ups (optional)',
                  '1 tbsp golden raisins, for the grown-ups (optional)'],
  'steps': ['Cook the grated carrots in 1 tbsp ghee for 2 minutes.',
            'Instant Pot: add 1 cup milk and pressure cook on high for 4 minutes, with a 2-minute natural release. Stovetop: simmer in 3 cups milk, '
            'stirring often, until most of the milk is absorbed.',
            'Spoon out a plain portion for babies and toddlers, with a pinch of cardamom.',
            'Stir in the sugar (and milk powder) and cook, stirring, until the liquid is gone. Add the rest of the ghee and roast for 8 to 10 '
            'minutes until glossy and deep orange.',
            "Stir in cardamom, top the grown-ups' halwa with nuts and raisins, and serve warm."]}]


# Creator-inspired recipes, batch 1 (Dec 20, 2026): our own write-ups of Canadian creators' Instagram videos, credited and embedded.
# Photos are freely licensed Wikimedia Commons photos of the same dish, credited on the page (not the creators' photos).
RECIPES += [{'slug': 'jeow-som-steak-salad-recipe-tiffy-cooks',
  'title': 'Jeow som steak salad: seared steak with a lime, garlic and chilli dressing',
  'seo_title': 'Jeow som steak salad (inspired by Tiffy Cooks)',
  'cat': 'Weeknight dinners',
  'summary': 'A quick sear on a steak, a bowl of tomatoes, cucumber and herbs, and jeow som, the sharp Lao dressing of '
             'lime, fish sauce, garlic and chilli. Inspired by Vancouver creator Tiffy Cooks.',
  'prep': 15,
  'cook': 10,
  'servings': 4,
  'date': '2026-12-20',
  'colour': '#B5452F',
  'source': 'researched',
  'cuisine': 'Lao',
  'reel': 'https://www.instagram.com/reel/DfZ99gEucK-/',
  'creator': {'name': 'Tiffy Cooks',
              'handle': 'tiffy.cooks',
              'profile': 'https://www.instagram.com/tiffy.cooks/',
              'reel_date': '2026-11-06',
              'views_note': 'more than 6 million views on Instagram (Dec 20, 2026)'},
  'story': ['Inspired by <a href="https://www.instagram.com/tiffy.cooks/" rel="noopener">Tiffy Cooks '
            '(@tiffy.cooks)</a>, a Vancouver home cook with 2.3 million Instagram followers. The November Reel of this '
            'salad passed 6 million views on Instagram, and it is easy to see why: it is a steak dinner that feels '
            "light, and the dressing does all the work. The video is below, and the full recipe is Tiffy's to share; "
            'this is our own write-up of the idea.',
            'Jeow som is a Lao dipping sauce: garlic and fresh chilli crushed or blitzed, then loosened with lime '
            'juice and fish sauce and balanced with a little sugar. In the video, Tiffy blitzes garlic, red chillies '
            'and a big handful of cilantro, stirs lime juice, fish sauce and sugar until the sugar dissolves, and '
            'spoons it over a bowl of tomatoes, cucumber, red onion and mint before the steak goes on top.',
            "How we wrote this recipe: we took the steps from Tiffy's video and checked the sauce against <a "
            'href="https://hungryinthailand.com/jeow-som-recipe/" rel="noopener">Hungry in Thailand\'s jeow som</a>, '
            'which uses equal parts lime juice and fish sauce (2 tablespoons each) with 1 tablespoon sugar and 4 '
            'cloves garlic. We doubled it so there is enough to dress a salad for four. Steak doneness follows <a '
            'href="https://www.canada.ca/en/health-canada/services/general-food-safety-tips/safe-internal-cooking-temperatures.html" '
            'rel="noopener">Health Canada</a>: 63°C (145°F) in the thickest part for medium-rare.',
            'For little ones: set aside plain steak strips, cucumber sticks and cherry tomatoes cut into quarters '
            'before the dressing goes on. Cut round foods like cherry tomatoes into quarters for young children so '
            "they are easier to chew. Serve the grown-ups' bowls with sticky rice or plain jasmine rice."],
  'ingredients': ['2 striploin or rib-eye steaks (about 700 g in total), 2.5 cm thick',
                  '1 tsp salt',
                  '½ tsp black pepper',
                  '1 tbsp neutral oil',
                  '8 cloves garlic',
                  '2 to 4 red Thai chillies (to taste)',
                  '1 cup cilantro, leaves and tender stems',
                  '¼ cup lime juice (2 to 3 limes)',
                  '¼ cup fish sauce',
                  '2 tbsp sugar',
                  '2 cups cherry tomatoes, halved',
                  '1 English cucumber, chopped',
                  '½ small red onion, thinly sliced',
                  '½ cup mint leaves'],
  'steps': ['Take the steaks out of the fridge 20 minutes before cooking, pat them dry and season both sides with salt '
            'and pepper.',
            'Make the jeow som: blitz the garlic, chillies and cilantro in a small chopper until finely chopped. Stir '
            'the lime juice, fish sauce and sugar in a bowl until the sugar dissolves, then stir in the garlic '
            'mixture.',
            'Heat the oil in a heavy pan over high heat. Sear the steaks about 3 minutes a side for medium-rare, until '
            'a thermometer in the thickest part reads 63°C. Rest them on a board for 5 minutes.',
            'Put the tomatoes, cucumber, red onion and mint in a large bowl. Take out any plain portions for the kids '
            'now.',
            'Cut the steak into bite-size cubes, add it to the bowl, spoon over the jeow som and toss. Serve right '
            'away with rice.'],
  'image': 'https://upload.wikimedia.org/wikipedia/commons/2/2c/Thai_Beef_Salad_%2828321669714%29.jpg',
  'credit': 'A Thai beef salad, close to this one. Photo: <a '
            'href="https://commons.wikimedia.org/wiki/File:Thai_Beef_Salad_(28321669714).jpg" rel="noopener">Sharon '
            'Chen</a>, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener license">CC BY 2.0</a>, '
            "via Wikimedia Commons. Not the creator's photo."},
 {'slug': 'mango-sago-recipe-4-ingredients-tiffy-cooks',
  'title': 'Mango sago: 4-ingredient mango coconut tapioca dessert',
  'seo_title': 'Mango sago in 4 ingredients (inspired by Tiffy Cooks)',
  'cat': 'Weekend',
  'summary': 'Ripe mango blended with coconut milk and a little condensed milk, stirred through chewy little tapioca '
             'pearls. A cool, creamy dessert inspired by Vancouver creator Tiffy Cooks.',
  'prep': 15,
  'cook': 25,
  'servings': 4,
  'date': '2026-12-20',
  'colour': '#E8A317',
  'source': 'researched',
  'cuisine': 'Hong Kong',
  'reel': 'https://www.instagram.com/reel/C87OgQEpzwG/',
  'creator': {'name': 'Tiffy Cooks',
              'handle': 'tiffy.cooks',
              'profile': 'https://www.instagram.com/tiffy.cooks/',
              'reel_date': '2024-07-02',
              'views_note': 'more than 3.5 million views on Instagram (Dec 20, 2026)'},
  'story': ['Inspired by <a href="https://www.instagram.com/tiffy.cooks/" rel="noopener">Tiffy Cooks '
            "(@tiffy.cooks)</a>, the Vancouver creator who made this one summer for Tiffy's dad, who wanted something "
            'cool and easy to eat. The Reel has more than 3.5 million views. Watch it below; this is our own write-up.',
            'Mango sago is a Hong Kong dessert-shop favourite: small tapioca pearls (sago) cooked until clear and '
            'chewy, then folded into a cold mango and coconut cream. In the video, Tiffy boils the pearls until '
            'see-through, blends mango with coconut milk, condensed milk and ice, and tops each glass with mango '
            'cubes. Tiffy notes you can swap the condensed milk for any sweetener you like.',
            'How we wrote this recipe: amounts and pearl cooking times are checked against <a '
            'href="https://thewoksoflife.com/mango-sago/" rel="noopener">The Woks of Life</a>, which simmers ½ cup '
            'small tapioca pearls in 4 cups of boiling water for about 20 minutes, rests them covered if the centres '
            'are still white, then rinses them in cold water. We use the same pearl amount for four glasses.',
            'For little ones: it is mango and coconut, so most kids love it. Make sure every pearl is fully clear and '
            'soft, use less condensed milk (or none, if the mangoes are sweet), and stay with your child while they '
            'eat. Alphonso or Ataulfo (honey) mangoes from the South Asian grocery give the brightest colour.'],
  'ingredients': ['½ cup small tapioca pearls (sago)',
                  '8 cups water, for boiling',
                  '3 ripe mangoes',
                  '1 cup coconut milk (about ½ a 400 mL can)',
                  '¼ cup sweetened condensed milk, or to taste',
                  '1 cup ice'],
  'steps': ["Bring a large pot of water to a full boil. Pour in the tapioca pearls while stirring so they don't stick.",
            'Simmer for about 20 minutes, stirring now and then, until the pearls are almost clear. If they still have '
            'white centres, turn off the heat, cover and let them sit 10 minutes more.',
            'Drain the pearls, rinse them under cold water and leave them in a bowl of cold water while you make the '
            'mango cream.',
            'Cut the mangoes. Set aside about 1 cup of small cubes for the top and put the rest in a blender with the '
            'coconut milk, condensed milk and ice. Blend until smooth and taste for sweetness.',
            'Drain the pearls well and stir them into the mango cream. Spoon into glasses, top with the mango cubes '
            'and serve cold. Eat it the same day, as the pearls firm up in the fridge.'],
  'image': 'https://upload.wikimedia.org/wikipedia/commons/thumb/2/25/Mango_Sago%2C_June_2025.jpg/1280px-Mango_Sago%2C_June_2025.jpg',
  'credit': 'Mango sago. Photo: <a href="https://commons.wikimedia.org/wiki/File:Mango_Sago,_June_2025.jpg" '
            'rel="noopener">Ralff Nestor Nacor</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/" '
            'rel="noopener license">CC BY-SA 4.0</a>, via Wikimedia Commons. Not the creator\'s photo.'},
 {'slug': 'japanese-egg-sando-recipe-fried-bread-eating-with-kirby',
  'title': 'Japanese egg sando with golden pan-fried bread',
  'seo_title': 'Japanese egg sando, crispy fried bread (inspired by Eating with Kirby)',
  'cat': 'Lunchbox',
  'summary': 'Creamy Japanese-style egg salad stuffed into thick white bread that has been pan-fried until crisp and '
             'golden. A viral Tokyo-style sando, inspired by Vancouver creator Kirby Ip.',
  'prep': 15,
  'cook': 20,
  'servings': 4,
  'date': '2026-12-20',
  'colour': '#D4A017',
  'source': 'researched',
  'cuisine': 'Japanese',
  'reel': 'https://www.instagram.com/reel/DgSxE7uPhm9/',
  'creator': {'name': 'Kirby Ip (Eating with Kirby)',
              'handle': 'eatingwithkirby',
              'profile': 'https://www.instagram.com/eatingwithkirby/',
              'reel_date': '2026-11-28',
              'views_note': 'about 258,000 views and 2,700 comments on Instagram (Dec 20, 2026)'},
  'story': ['Inspired by <a href="https://www.instagram.com/eatingwithkirby/" rel="noopener">Kirby Ip '
            '(@eatingwithkirby)</a>, a Vancouver food creator with more than 500,000 followers. Kirby says this one '
            'video brought 10,000 new followers. The Reel is below; this is our own write-up of the sandwich.',
            'In the video, Kirby recreates a Tokyo-style egg sando: eggs boiled and chilled in ice water, mashed into '
            'a creamy egg salad, and packed into a thick slice of white bread that has been fried in a pan until it is '
            'crisp and deep golden all over, then slit open into a pocket. The crunch of the bread against the soft '
            'filling is the whole point.',
            'How we wrote this recipe: the egg salad follows the classic Japanese ratio from <a '
            'href="https://www.justonecookbook.com/japanese-egg-sandwich/" rel="noopener">Just One Cookbook</a>, which '
            'boils eggs for 12 minutes, cools them in ice water and mixes 3 eggs with 2 tablespoons Kewpie mayonnaise, '
            '2 teaspoons milk and a pinch each of sugar, salt and pepper. We scaled it to 8 eggs for four sandwiches.',
            'For lunchboxes: pack the egg salad cold with an ice pack and eat it within a few hours, or fill the bread '
            'just before eating so it stays crisp. For toddlers, skip the frying, use soft bread with the crusts off '
            'and cut it into small strips.'],
  'ingredients': ['8 large eggs',
                  '⅓ cup Kewpie (Japanese) mayonnaise',
                  '2 tbsp milk',
                  '½ tsp sugar (optional)',
                  '½ tsp salt',
                  '¼ tsp black pepper',
                  '4 thick slices white bread or shokupan (about 3 cm thick)',
                  '3 tbsp neutral oil or butter, for frying',
                  '1 tbsp chopped chives or parsley, to finish'],
  'steps': ['Put the eggs in a pot, cover them with cold water by 2.5 cm and bring to a boil over medium heat. Boil '
            'for 12 minutes, then move them to a bowl of ice water until cold.',
            'Peel the eggs. Mash the yolks with the mayonnaise, milk, sugar, salt and pepper until smooth, then chop '
            'the whites and fold them in.',
            'Heat half the oil or butter in a frying pan over medium heat. Fry the bread slices until crisp and '
            'golden, about 2 to 3 minutes a side, adding the rest of the oil as you flip. Let them cool for a minute.',
            'Cut each slice in half on the diagonal and use a small knife to cut a pocket into the cut side of each '
            'half.',
            'Spoon the egg salad into the pockets, sprinkle with chives and eat while the bread is still crisp.'],
  'image': 'https://upload.wikimedia.org/wikipedia/commons/thumb/6/68/Egg_Sandwich_001.jpg/1280px-Egg_Sandwich_001.jpg',
  'credit': 'A classic Japanese egg sandwich (this recipe pan-fries the bread). Photo: <a '
            'href="https://commons.wikimedia.org/wiki/File:Egg_Sandwich_001.jpg" rel="noopener">Ocdp</a>, <a '
            'href="https://creativecommons.org/publicdomain/zero/1.0/" rel="noopener license">CC0</a>, via Wikimedia '
            "Commons. Not the creator's photo."},
 {'slug': 'magic-bars-recipe-6-ingredients-basics-with-bails',
  'title': '6-ingredient magic bars (Christmas magic cookie bars)',
  'seo_title': '6-ingredient magic bars (inspired by Basics with Bails)',
  'cat': 'Weekend',
  'summary': 'A buttery crumb base, walnuts, coconut and chocolate chips, all held together by a can of sweetened '
             "condensed milk. An old-fashioned holiday bar inspired by B.C. creator Bailey Campbell's grandmother's "
             'recipe.',
  'prep': 10,
  'cook': 30,
  'servings': 16,
  'yield': '16 bars',
  'date': '2026-12-20',
  'colour': '#5C3A21',
  'source': 'researched',
  'freezer': True,
  'cuisine': 'Canadian',
  'reel': 'https://www.instagram.com/reel/De3Ab5FzMNw/',
  'creator': {'name': 'Bailey Campbell (Basics with Bails)',
              'handle': 'basicswithbails',
              'profile': 'https://www.instagram.com/basicswithbails/',
              'reel_date': '2026-10-23',
              'views_note': 'more than 200,000 views on Instagram (Dec 20, 2026)'},
  'story': ['Inspired by <a href="https://www.instagram.com/basicswithbails/" rel="noopener">Bailey Campbell '
            '(@basicswithbails)</a>, a B.C. creator with more than 660,000 followers who shares simple, high-protein '
            "and holiday recipes. The video calls these bars one of Bailey's grandmother's famous holiday recipes. The "
            'Reel is below; this is our own write-up.',
            'Magic bars (also called magic cookie bars or seven-layer bars) have been a Canadian holiday-tray staple '
            'for decades. In the video, Bailey stirs crumbs with melted butter, presses them into a lined square pan, '
            'scatters walnuts, coconut and chocolate chips on top, pours over sweetened condensed milk and bakes it '
            'until golden. Bailey uses a gluten-free crumb; any graham or digestive crumb works.',
            'How we wrote this recipe: we checked the layers and baking against <a '
            'href="https://www.robinhood.ca/En/Recipes/Magic-Cookie-Bars" rel="noopener">Robin Hood\'s Magic Cookie '
            'Bars</a>, which uses 2 cups graham crumbs, ¾ cup melted butter, a can of condensed milk and 1⅓ cups each '
            'of nuts, chocolate chips and coconut in a 9 by 13 inch pan at 350°F (180°C) for 25 to 30 minutes. Ours is '
            'sized for a 9 inch square pan and stays at 6 ingredients.',
            'For little ones: whole nuts are a choking risk for children under 4, so leave out the walnuts (or chop '
            'them very finely) if small children will be eating them, and check for nut allergies before bringing a '
            'tray to school or daycare.'],
  'ingredients': ['1½ cups graham or digestive cookie crumbs (gluten-free if needed)',
                  '½ cup butter, melted',
                  '1 cup walnuts, chopped',
                  '1 cup sweetened shredded coconut',
                  '1 cup semi-sweet chocolate chips',
                  '1 can (300 mL) sweetened condensed milk'],
  'steps': ['Heat the oven to 350°F (180°C). Line a 9 inch square pan with parchment, leaving some hanging over the '
            'sides.',
            'Stir the crumbs and melted butter together and press firmly into the pan with the back of a spoon.',
            'Scatter the walnuts, then the coconut, then the chocolate chips evenly over the base.',
            'Pour the condensed milk evenly over the top, getting it right to the edges.',
            'Bake for 25 to 30 minutes, until the edges are golden. Cool completely in the pan (chill 1 hour for neat '
            'edges), lift out and cut into 16 bars.',
            'To freeze: wrap the cut bars well and freeze for up to 3 months. Thaw at room temperature.'],
  'image': 'https://upload.wikimedia.org/wikipedia/commons/thumb/d/d3/Layered_bar.jpg/1280px-Layered_bar.jpg',
  'credit': 'A magic cookie bar, similar to these. Photo: <a href="https://commons.wikimedia.org/wiki/File:Layered_bar.jpg" '
            'rel="noopener">ChildofMidnight</a>, <a href="https://creativecommons.org/licenses/by-sa/3.0/" '
            'rel="noopener license">CC BY-SA 3.0</a>, via Wikimedia Commons. Not the creator\'s photo.'},
 {'slug': 'mysore-masala-dosa-red-chutney-recipe-spiced-up-by-shikha',
  'title': 'Mysore masala dosa red chutney: no-cook garlic chilli chutney',
  'seo_title': 'Mysore masala dosa chutney (inspired by Spiced Up by Shikha)',
  'cat': 'Breakfast',
  'summary': 'The spicy, tangy, slightly sweet red chutney that gets spread inside a Mysore masala dosa. Soaked dried '
             'chillies, garlic and roasted chana dal, blended smooth in minutes. Inspired by Ontario creator Shikha.',
  'prep': 25,
  'cook': 2,
  'servings': 4,
  'date': '2026-12-20',
  'colour': '#C1381A',
  'source': 'researched',
  'cuisine': 'South Indian',
  'reel': 'https://www.instagram.com/reel/DCanEL5udDG/',
  'creator': {'name': 'Shikha (Spiced Up by Shikha)',
              'handle': 'spicedup_by_shikha',
              'profile': 'https://www.instagram.com/spicedup_by_shikha/',
              'reel_date': '2024-11-15',
              'views_note': 'more than 14 million views on Instagram (Dec 20, 2026)'},
  'story': ['Inspired by <a href="https://www.instagram.com/spicedup_by_shikha/" rel="noopener">Shikha '
            '(@spicedup_by_shikha)</a>, a Kitchener, Ontario home cook who shares Gujarati and South Indian recipes. '
            'The Reel of this chutney has more than 14 million views. Watch it below; this is our own write-up.',
            'Mysore masala dosa is a crisp dosa with a fiery red chutney spread on the inside before the potato '
            'filling goes in. In the video, Shikha blends soaked dried red chillies with garlic, coriander and cumin '
            'seeds, curry leaves, roasted chana dal, tamarind, a little jaggery and salt into a thick, smooth paste, '
            'then spreads it over a dosa on the tawa.',
            'How we wrote this recipe: amounts are checked against <a '
            'href="https://www.vegrecipesofindia.com/red-chutney-for-dosa/" rel="noopener">Veg Recipes of India\'s red '
            'dosa chutney</a> (Dassana Amit), which uses mild Kashmiri chillies for colour, soaks them 20 to 30 '
            'minutes in hot water, and keeps the chutney in the fridge for 1 to 2 days. We use a mix of Kashmiri and '
            'Byadgi chillies so it is red but not overpowering, and we toast the coriander and cumin seeds for a '
            'minute first (Shikha blends them straight in), which takes the raw edge off the spices.',
            'For little ones: this chutney is hot and raw-garlicky, so it is one for the grown-ups. Give the kids a '
            'plain dosa with coconut chutney or the potato filling.'],
  'ingredients': ['10 dried red chillies (Kashmiri or Byadgi, or a mix), stems and most seeds removed',
                  '1 cup hot water, for soaking',
                  '7 cloves garlic',
                  '1 tbsp coriander seeds',
                  '1 tsp cumin seeds',
                  '8 curry leaves',
                  '2 tbsp roasted chana dal (dalia)',
                  '1 tsp tamarind (seedless), or 1 tsp tamarind paste',
                  '1 tsp jaggery, grated',
                  '½ tsp salt, or to taste',
                  '3 to 4 tbsp water, for blending'],
  'steps': ['Soak the dried chillies in the hot water for 20 to 30 minutes, until soft. Drain, keeping a little of the '
            'soaking water.',
            'Toast the coriander and cumin seeds in a dry pan over medium heat for 1 to 2 minutes, until fragrant. Let '
            'them cool.',
            'Put the chillies, toasted seeds, garlic, curry leaves, roasted chana dal, tamarind, jaggery and salt in a '
            'small blender jar.',
            'Blend to a thick, smooth paste, adding water a spoon at a time (use the soaking water for a deeper '
            'colour). It should spread like soft butter.',
            'Taste and adjust the salt, jaggery or tamarind so it is spicy, tangy and a little sweet.',
            'Spread a thin layer inside a dosa on the hot pan before adding the potato filling. Keep leftovers covered '
            'in the fridge for up to 2 days.'],
  'image': 'https://upload.wikimedia.org/wikipedia/commons/thumb/d/d9/Mysore_masala_dosa_in_Mysuru%2C_July_2013.jpg/1280px-Mysore_masala_dosa_in_Mysuru%2C_July_2013.jpg',
  'credit': 'A Mysore masala dosa in Mysuru, India. Photo: <a '
            'href="https://commons.wikimedia.org/wiki/File:Mysore_masala_dosa_in_Mysuru,_July_2013.jpg" '
            'rel="noopener">Sunnya343</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/" rel="noopener '
            'license">CC BY-SA 4.0</a>, via Wikimedia Commons. Not the creator\'s photo.'}]
# Dec 21, 2026 (Content Bot): Google Trends "christmas plum cake recipe" +70% in Canada, past 7 days
RECIPES += [{'slug': 'eggless-plum-cake-no-rum-indian-christmas-cake-kids',
  'title': 'Eggless plum cake without rum: an Indian Christmas cake for kids',
  'seo_title': 'Christmas plum cake recipe, eggless and no rum (for kids)',
  'cat': 'Weekend',
  'summary': 'An Indian Christmas plum cake with no eggs, no rum and no overnight soak. The fruit is simmered in orange juice and mashed, so there are no whole raisins in a toddler\'s slice.',
  'prep': 25,
  'cook': 65,
  'servings': 10,
  'yield': '10 slices',
  'date': '2026-12-21',
  'colour': '#7A3B2E',
  'source': 'researched',
  'cuisine': 'Indian',
  'image': 'https://images.unsplash.com/photo-1702812528292-c7ac49f05092?w=1200&h=800&fit=crop&crop=entropy&q=80&auto=format',
  'credit': 'Photo via Unsplash (a Christmas fruit cake with whole raisins; in this recipe the fruit is mashed)',
  'ingredients': ['½ cup (75 g) raisins',
                  '½ cup (85 g) soft pitted prunes',
                  '¼ cup (40 g) dried apricots',
                  '¼ cup (30 g) dried cranberries',
                  '⅔ cup (160 mL) orange juice, from 2 to 3 oranges',
                  '1 tsp finely grated orange zest',
                  '1½ cups (190 g) all-purpose flour',
                  '1 tsp baking powder',
                  '½ tsp baking soda',
                  '½ tsp ground cinnamon',
                  '¼ tsp ground nutmeg',
                  '⅛ tsp ground cloves',
                  '¼ tsp salt',
                  '½ cup (110 g) ghee, melted and cooled, plus a little for the pan',
                  '½ cup (100 g) packed brown sugar',
                  '1 cup (250 g) plain full-fat yogurt, at room temperature',
                  '1 tsp vanilla extract (alcohol-free if you need it)',
                  '¼ cup finely chopped almonds or cashews, for the grown-ups\' half only (optional)'],
  'steps': ['Chop the dried fruit finely and simmer it in the orange juice for 8 to 10 minutes until the juice is gone. Mash to a rough, jammy paste, stir in the zest and cool.',
            'Heat the oven to 325°F (160°C). Grease an 8 inch round pan and line the base with parchment.',
            'Whisk the flour, baking powder, baking soda, spices and salt. In a second bowl, whisk the ghee and brown sugar, then the yogurt and vanilla.',
            'Fold the dry ingredients into the wet, then fold in the mashed fruit.',
            'Spread in the pan. Press the chopped nuts onto one half for the grown-ups, and leave the other half plain.',
            'Bake for 50 to 55 minutes, until a skewer in the centre comes out clean. Cool completely before slicing.'],
  'story': ['Plum cake is India\'s Christmas cake: a dark, spiced fruit cake that usually has no plums in it at all. The name is an old English one for cakes made with dried fruit. <a '
            'href="https://www.goya.in/blog/the-origin-of-the-great-indian-christmas-cake" rel="noopener">Goya</a> traces the Indian version to Thalassery, Kerala, in 1883, when a British planter '
            'asked a local baker, Mambally Bapu, to copy a plum cake he had brought from England. Most traditional recipes soak the fruit in rum and use eggs. This one uses neither.',
            'What we learned from the top versions: we compared five eggless recipes and read about 220 reader comments on three of them. <a href="https://bakewithshivesh.com/?p=4502" '
            'rel="noopener">Bake with Shivesh</a> skips the soak by simmering the fruit in orange juice, then bakes low, at 160°C for 50 to 55 minutes. <a '
            'href="https://myfoodstory.com/eggless-plum-cake/" rel="noopener">My Food Story</a> does the same with apple juice and also bakes at 160°C. <a '
            'href="https://www.indianhealthyrecipes.com/?p=35411" rel="noopener">Indian Healthy Recipes</a> softens the fruit in hot water. <a '
            'href="https://www.vegrecipesofindia.com/eggless-fruit-cake-recipe/" rel="noopener">Veg Recipes of India</a> soaks it overnight in apple juice and adds dark caramel, and <a '
            'href="https://www.egglesscooking.com/christmas-plum-cake-recipe/" rel="noopener">Eggless Cooking</a> soaks for 24 hours. We went with the simmer, because you can start today.',
            'Where home bakers get stuck: the comments keep coming back to the same few things. The middle is still wet when the top looks done, the fruit sinks, the crumb turns heavy with whole '
            'wheat flour, and people ask whether ghee or butter can replace the oil. The low oven, the mashed fruit and the tips below are there for those.',
            'For toddlers: <a href="https://www.healthlinkbc.ca/healthwise/preventing-choking-small-children" rel="noopener">HealthLinkBC</a> lists raisins and nuts among foods that can be choking '
            'hazards for small children. So here the fruit is chopped, simmered soft and mashed into the batter, and the nuts go on one half of the top only. It has ½ cup of sugar for the whole '
            'cake, less than the ¾ cup in the Shivesh recipe it is closest to, because the fruit is sweet already. It is still cake, so a small slice is plenty, eaten sitting down.',
            'This is our own version, built from the methods above. It is a researched recipe, not a family one.']}]


# Reaction catch-up, Dec 22, 2026 (added by Claude, website-designer channel, at Anuj's request).
# Posts 1-3 expand on Aanchal's own Reels: only her caption and on-screen line are quoted as hers.
# Posts 4-5 are the site's own commentary on podcast episodes (not Aanchal's personal reaction).
POSTS += [
    {
        "slug": "stop-making-it-men-vs-women-us-vs-the-problem",
        "title": "Stop making it men vs. women. Make it us vs. the problem",
        "summary": "Online, men vs. women is a daily fight. At home, couples win as a team. What 'us vs. the problem' looks like on a busy weeknight, and what research on 'we' says.",
        "date": "2026-12-22", "date_label": "December 22, 2026", "read": "6 min read",
        "published": "2026-12-22T01:50:00-07:00",
        "topic": "marriage",
        "image": "/images/album/couple-mountains.jpg",
        "blocks": [
            ("p", "Open any app and it's there. A clip of a man saying women want too much. A clip of a woman saying men are useless. And under both, a comment section turning it into a war. Men vs. women has become a daily debate online."),
            ("p", "On December 8 I posted a Reel reacting to a clip from that debate. The line I put on screen was simple:"),
            ("p", "<strong>Stop making it men vs. women. Start making it us vs. the problem.</strong>"),
            ("ig", "https://www.instagram.com/reel/DgtZygLsUP1/", "Watch the Reel on Instagram"),
            ("p", "As I wrote in the caption, social media has turned men vs. women into a daily debate, but real life works on partnership, not rivalry. That clearly hit a nerve. By December 22 the Reel had more than 15,000 likes, 650 comments and 7,000 shares, far more than anything else I've posted this month. One of the most-liked comments says it in four words: \"Finally someone said it.\""),
            ("h", "The fight online isn't the life at home"),
            ("p", "Arguments about \"what men are like\" and \"what women want\" get views because they make people angry. But nobody's real week is a debate. Real weeks look like this: the baby wakes at 3 a.m., daycare calls at 11 because of a fever, the mortgage renews in March, and your parents want to visit for two months."),
            ("p", "None of those problems gets solved by one of you winning an argument against the other. They get solved when two people sit on the same side of the table and look at the problem together."),
            ("img", "/images/album/family-beach.jpg", "Aanchal, Anuj and their son by the water in Vancouver"),
            ("h", "What \"us vs. the problem\" looks like on a weeknight"),
            ("p", "It sounds like a nice quote. Here is what it looks like in practice:"),
            ("p", "• <strong>Name the problem, not the person.</strong> \"Mornings are chaos\" starts a plan. \"You never help in the mornings\" starts a fight.<br>• <strong>Put the week on paper together.</strong> Ten minutes on Sunday night: who does drop-off, who does pickup, who's late on Thursday, what's for dinner on the busy nights.<br>• <strong>Ask \"how do we\" questions.</strong> \"How do we get the daycare forms done by Friday?\" is a team question. \"Can you finally do the forms?\" is a scorecard question.<br>• <strong>Trade, don't keep score.</strong> Some weeks one of you carries more, then it flips. I wrote about that in <a href=\"/blog/50-50-marriage-is-accounting-not-companionship/\">why a 50-50 marriage is accounting, not companionship</a>.<br>• <strong>Fight about one thing at a time.</strong> The dishes are not the place to settle what your mother said at Diwali."),
            ("h", "There's research behind the word \"we\""),
            ("p", "Psychologists at the University of California, Riverside pooled 30 studies with nearly 5,300 people and found that couples who say \"we\" and \"us\" more often report <a href=\"https://news.ucr.edu/articles/2018/10/04/research-affirms-power-we\" rel=\"noopener\">better relationships and better health</a>. The link held for men and women, younger and older couples, and even during arguments. Interestingly, a partner's \"we-talk\" was tied to the benefits even more than your own."),
            ("p", "The researchers are honest that they can't tell which comes first, the \"we\" or the happy relationship, and suspect it goes both ways. But it's a useful nudge. The words you use in a disagreement tell your partner which side you're on."),
            ("quote", "Nobody wins an argument against their own team."),
            ("h", "The fair pushback: what about real differences and real unfairness?"),
            ("p", "In the caption I asked whether embracing our differences makes relationships stronger, and plenty of people said yes. Men and women don't have to be the same to be a team. A good team is built from people who bring different things."),
            ("p", "The harder pushback is this: \"us vs. the problem\" can be used to brush off something that really is unfair. If one person does most of the unpaid work, calling it \"the problem\" without saying who does what doesn't fix anything. In Canada, women still spend more time on unpaid work than men, 3.7 hours a day compared with 2.6, according to <a href=\"https://www.statcan.gc.ca/hub-carrefour/quality-life-qualite-vie/society-societe/time-use-emploi-temp-eng.htm\" rel=\"noopener\">Statistics Canada</a>. Being a team means looking at that honestly, together, not pretending it isn't there."),
            ("p", "And partnership never means staying on the same side as someone who makes you feel unsafe. If that's where you are, our post on <a href=\"/blog/red-flags-controlling-partner-gaurav-gill-raj-shamani/\">early signs of a controlling partner</a> lists where to get confidential help in B.C."),
            ("ask", "Team or tug of war?", "What's one problem you and your partner stopped fighting about once you tackled it together? Tell me in the comments on the Reel or by email. I'll share a few (with permission) in a follow-up."),
            ("p", "<small>This post expands on my own Reel and caption, which react to a short clip shared online. It's my personal opinion, not relationship or mental health advice.</small>"),
        ],
    },
    {
        "slug": "padukone-singh-should-kids-carry-both-parents-surnames",
        "title": "Padukone Singh: should kids carry both parents' surnames?",
        "summary": "Deepika Padukone and Ranveer Singh gave both daughters both surnames. Why it got people talking, what B.C. allows on a birth registration, and both sides.",
        "date": "2026-12-22", "date_label": "December 22, 2026", "read": "6 min read",
        "published": "2026-12-22T01:51:00-07:00",
        "topic": "desi-family-life",
        "image": "/images/album/family-festive.jpg",
        "blocks": [
            ("p", "A few days after the baby comes home, there's a form to fill in. Name. Date of birth. Parents. And the line for the baby's surname. In most desi families nobody even talks about that line. The baby gets the father's surname, because that's how it has always been done."),
            ("p", "Deepika Padukone and Ranveer Singh did it differently. Their elder daughter, born in September 2024, is Dua Padukone Singh. When they shared their second daughter's name on Dussehra, October 20, 2026, she was Devi Padukone Singh, as <a href=\"https://www.dnaindia.com/bollywood/report-deepika-padukone-ranveer-singh-share-first-glimpse-of-second-baby-girl-name-her-devi-padukone-singh-3222631\" rel=\"noopener\">DNA India reported</a>. Both girls carry both parents' surnames."),
            ("p", "I posted a Reel about it on December 21, with one question on screen: <strong>Why should a child carry only one parent's identity?</strong>"),
            ("ig", "https://www.instagram.com/reel/DhO4IrmMtPN/", "Watch the Reel on Instagram"),
            ("p", "In the caption I wrote that their naming choice is sparking a much-needed conversation about modern Indian parenting and equal partnerships. Sometimes the biggest cultural shifts don't need a loud debate. They need one simple decision that gives both parents equal space on paper."),
            ("h", "Why a surname is more than paperwork"),
            ("p", "In a lot of Indian families, the surname says which family a child \"belongs\" to. The mother carried the baby, gave birth, and often does most of the caring in the early years, but on the school form, the passport and the family tree, her side quietly disappears."),
            ("p", "That's why a small choice by a famous couple got so many people talking. It doesn't take anything away from the father. It just says the child comes from both of them."),
            ("img", "/images/album/family-beach.jpg", "Aanchal, Anuj and their son by the water in Vancouver"),
            ("h", "What B.C. lets you put on a birth registration"),
            ("p", "If your baby is born in British Columbia, you have more choice than many parents realise. According to <a href=\"https://ebr.vs.gov.bc.ca/ebr/OnLineHelp/faq.html\" rel=\"noopener\">B.C. Vital Statistics</a>, a child's surname can be one of the parents' surnames, a hyphenated surname or a combination of both parents' surnames, or a surname different from both. The one limit: it can't be more than two surnames combined."),
            ("p", "If you're thinking about it, a few practical things help:"),
            ("p", "• <strong>Decide before the birth.</strong> The weeks after a baby arrives are not the time for a family debate.<br>• <strong>Agree on the order, and hyphen or space.</strong> \"Padukone Singh\" and \"Singh-Padukone\" are both double surnames, but they read differently on every form your child fills in for life.<br>• <strong>Think about siblings.</strong> Most families give every child the same surname, so the choice you make for the first one usually becomes the family's.<br>• <strong>Tell the grandparents early.</strong> A calm conversation in month six goes better than a surprise on the registration day.<br>• <strong>It's separate from your own name.</strong> What you call yourself after marriage is a different decision, with its own options. We covered that in <a href=\"/blog/is-marriage-patriarchal-name-change-after-wedding/\">Is marriage patriarchal? Start with your last name</a>."),
            ("h", "The fair pushback"),
            ("p", "There are real reasons families keep one surname. It's simpler. One family name can feel like a team name, the same on every school form and airport booking. Double surnames get long, and the next generation can't keep adding names forever, which is exactly why B.C. caps it at two. And plenty of women happily choose their husband's surname for their children."),
            ("p", "None of that is wrong. The point isn't that every family should do what Deepika and Ranveer did. It's that this should be a decision two parents make together, not a default nobody questions."),
            ("quote", "A name is the first thing we give a child. It's worth choosing on purpose."),
            ("ask", "One surname or both?", "Would you give your child both parents' surnames, or keep the traditional route? Drop your honest take in the comments on the Reel or email me. I'll share a few answers (with permission) in a follow-up."),
            ("p", "<small>This post expands on my own Reel and caption. Details of the couple's daughters' names come from public news reports; we have no connection to them. Check B.C. Vital Statistics for the current rules before you register a birth.</small>"),
        ],
    },
    {
        "slug": "impossible-to-be-a-woman-letting-go-of-impossible-standards",
        "title": "\"Literally impossible to be a woman\": dropping the standards we never chose",
        "summary": "A line from the Barbie movie keeps coming back on social media. Why the double standards on moms land so hard, and small ways to stop chasing perfection.",
        "date": "2026-12-22", "date_label": "December 22, 2026", "read": "5 min read",
        "published": "2026-12-22T01:52:00-07:00",
        "topic": "women-and-choice",
        "image": "/images/album/sweater-portrait.jpg",
        "blocks": [
            ("p", "Be fit, but don't spend too much time at the gym. Go back to work, but don't miss bedtime. Be ambitious, but not \"too much\". Keep the house spotless, look put together, and never look tired. Every one of those rules makes sense on its own. Together, they can't all be met."),
            ("p", "That's why one line keeps coming back on social media: \"It is literally impossible to be a woman.\" It comes from Gloria's monologue in the 2023 film <a href=\"https://en.wikipedia.org/wiki/Barbie_(film)\" rel=\"noopener\"><em>Barbie</em></a>, played by America Ferrera."),
            ("p", "On December 18 I posted a Reel reacting to a clip built around that line."),
            ("ig", "https://www.instagram.com/reel/DhHJxphs32i/", "Watch the Reel on Instagram"),
            ("p", "In the caption I wrote that I'm tired of us tying ourselves into knots to meet impossible standards. We don't have to earn our worth through perfection. Unlearning the noise starts with taking up space as we are."),
            ("h", "Why it lands so hard on moms"),
            ("p", "The standards for mothers don't just ask a lot. They contradict each other. Go back to work and someone asks how you can leave your baby all day. Stay home and someone asks what you do all day. Whatever you choose, there's a comment waiting. We wrote about that in <a href=\"/blog/motherhood-trap-palki-sharma-working-moms/\">the motherhood trap</a> and in <a href=\"/blog/working-mom-vs-stay-at-home-mom-guilt/\">working mom vs. stay-at-home mom guilt</a>."),
            ("p", "And the load behind the standards is real. In Canada, women still spend more time on unpaid work every day than men, 3.7 hours compared with 2.6, according to <a href=\"https://www.statcan.gc.ca/hub-carrefour/quality-life-qualite-vie/society-societe/time-use-emploi-temp-eng.htm\" rel=\"noopener\">Statistics Canada</a>. Add a picture-perfect version of all that on your feed, and it's no wonder so many of us feel behind before the day starts."),
            ("quote", "You don't have to earn your worth through perfection."),
            ("img", "/images/album/maternity-teal.jpg", "Aanchal in a teal dress during her maternity shoot"),
            ("h", "Unlearning the noise, one small step at a time"),
            ("p", "You don't unlearn years of messages in a weekend. But small, deliberate steps add up:"),
            ("p", "• <strong>Ask whose standard it is.</strong> Yours, your mother-in-law's, your boss's, or a stranger's on Instagram? You only owe the first one anything.<br>• <strong>Choose \"good enough\" on purpose.</strong> Pick one area this week, like a store-bought birthday cake or a takeout night, and don't apologise for it.<br>• <strong>Spot the double standard out loud.</strong> If a dad would be praised for it, you don't need to feel guilty for it.<br>• <strong>Clean up your feed.</strong> Mute the accounts that leave you feeling behind. Keep the ones that leave you feeling capable.<br>• <strong>Say the kind thing to another woman.</strong> Many of the harshest comments come from other women. We can stop passing them on. More on that in <a href=\"/blog/aurat-hi-aurat-ki-dushman-hai-women-supporting-women/\">Aurat hi aurat ki dushman hai?</a>"),
            ("h", "The fair pushback"),
            ("p", "Not every standard is a trap. Wanting to be healthy, a good parent and good at your job is not the problem. The question is whether the standard works for you, or you work for it. A goal you chose gives you energy. A rule you never chose just takes it."),
            ("p", "And men carry pressure too, to provide, to never look weak. Saying that out loud doesn't take anything away from what women deal with. It's the same point I made in <a href=\"/blog/stop-making-it-men-vs-women-us-vs-the-problem/\">stop making it men vs. women</a>: the standards are the problem, not each other."),
            ("ask", "Which standard are you dropping in 2027?", "Name one rule you're done following, big or small. Tell me in the comments on the Reel or by email, and I'll share a few (with permission) in a follow-up."),
            ("p", "<small>This post expands on my own Reel and caption, which react to a clip quoting the film Barbie (2023). It's my personal opinion, not mental health advice. If you feel overwhelmed most days, talking to your doctor or a counsellor can really help.</small>"),
        ],
    },
    {
        "slug": "sandeep-das-raj-shamani-why-women-leave-work",
        "title": "\"We treat our women badly\": Sandeep Das on why women leave work",
        "summary": "On Raj Shamani's podcast, Sandeep Das blamed home and office for talented women quitting. What he said, what the data shows, and what it means for moms in Canada.",
        "date": "2026-12-22", "date_label": "December 22, 2026", "read": "7 min read",
        "published": "2026-12-22T01:53:00-07:00",
        "topic": "working-mom-life",
        "image": "/images/album/seattle-baby.jpg",
        "blocks": [
            ("p", "Sandeep Das is back on Raj Shamani's <em>Figuring Out</em>. Our <a href=\"/blog/feminism-in-reverse-sandeep-das-raj-shamani/\">reaction to his last appearance</a> was one of our best-read posts, and this time he says something just as blunt. About 52 minutes into episode 595, posted in early December 2026, Raj asks him about a line he has used before: that India treats its women badly. He doesn't soften it."),
            ("yt", "R3a6Ds5fjbw", "\"Corporate Is Becoming The Villain For The Youth\", Sandeep Das on Figuring Out with Raj Shamani, episode 595 (YouTube). The section on women starts at about 52 minutes."),
            ("h", "What he said"),
            ("p", "In short, his points were:"),
            ("p", "• <strong>Too few women at work, and fewer at the top.</strong> He puts women's workforce participation in India at about 40%, well below countries like Vietnam, and says women hold only 10 to 15% of senior executive roles, when it should be 30 to 40%.<br>• <strong>The home assumption.</strong> Even in educated couples where both work, he says the woman is expected to run the household, domestic help or not. If the couple has to move cities for a job, she is expected to make the sacrifice, even if she earns more.<br>• <strong>Judgement starts at home.</strong> If a child is crying, he says, nobody asks the father what he was doing. He retells Indra Nooyi's well-known story: on the day of her big promotion, her mother reminded her that at home she still had to run the house.<br>• <strong>Long-hours culture.</strong> He argues that 13 or 14 hours of \"face time\" at the office is not realistic for a mother of a young child, and often isn't needed for the work.<br>• <strong>Harassment.</strong> He cites a 2025 paper saying about 70% of women in India have faced some form of workplace harassment, and says most never complain.<br>• <strong>The result.</strong> He describes very capable women around 40, at the top of their game, deciding it isn't worth it and leaving, some for teaching jobs where they feel respected."),
            ("p", "His sharpest line:"),
            ("quote", "We worship female gods but we treat our women like appendages."),
            ("h", "What the numbers say"),
            ("p", "His 40% figure lines up with India's official data. The government's Periodic Labour Force Survey put the labour force participation rate for women aged 15 and over at <a href=\"https://pib.gov.in/PressReleasePage.aspx?PRID=2057970\" rel=\"noopener\">41.7% in 2023-24</a>. What he doesn't mention is how fast it has moved: the same survey had it at 23.3% in 2017-18. So more women are working than a few years ago. The question he's really asking is how many of them stay, and how many get to the top."),
            ("p", "We couldn't confirm which 2025 paper his 70% harassment figure comes from, so treat that number as his, not as settled data."),
            ("img", "/images/album/lunch.jpg", "Aanchal and her son at lunch"),
            ("h", "Why this matters for moms in Canada"),
            ("p", "Moving countries doesn't leave the assumptions behind. \"She'll manage the house\" and \"of course she'll be the one to adjust\" travel in the suitcase. And even here, women in Canada still do more unpaid work than men, 3.7 hours a day compared with 2.6, according to <a href=\"https://www.statcan.gc.ca/hub-carrefour/quality-life-qualite-vie/society-societe/time-use-emploi-temp-eng.htm\" rel=\"noopener\">Statistics Canada</a>."),
            ("p", "A few things that help, at home and at work:"),
            ("p", "• <strong>Talk about the next move before the job offer arrives.</strong> Whose career gets the next big step, and whose gets the one after? Deciding calmly beats deciding in a panic.<br>• <strong>Share the \"default parent\" role.</strong> Put both phone numbers on the daycare and school forms, and take turns being first call. More in <a href=\"/blog/50-50-marriage-is-accounting-not-companionship/\">why a 50-50 marriage is accounting, not companionship</a>.<br>• <strong>Know your rights at work.</strong> In B.C., <a href=\"https://www.worksafebc.com/en/health-safety/hazards-exposures/bullying-harassment\" rel=\"noopener\">WorkSafeBC</a> requires employers to have procedures for reporting and investigating bullying and harassment. If your employer doesn't act, you can contact WorkSafeBC.<br>• <strong>Bring the grandparents in.</strong> Often the loudest judgement comes from family, and often it comes from love and habit. A direct conversation about who does what can change more than you'd expect."),
            ("h", "The fair pushback"),
            ("p", "He paints with a very broad brush. Many Indian families are proud of their working daughters and daughters-in-law, and the survey numbers show real change. And in the same answer he says women are \"trained to be empathetic\" and connect the dots while men go from A to B. That's a compliment, but it's still a stereotype, a lot like the \"wiring\" argument we pushed back on in <a href=\"/blog/successful-women-marriage-sandeep-das/\">his earlier episode</a>."),
            ("p", "But his main point is hard to argue with. When a woman is expected to run the home, give up her career first, and put up with long hours and bad behaviour at work, leaving isn't a weakness. It's often the most rational choice on the table. Fixing that is a job for workplaces and families, not for her alone."),
            ("ask", "Did you step back, or push through?", "If you changed jobs, cut back or left after becoming a mom, what made the decision? Share it on Instagram or by email. We'll collect a few stories (anonymously, with permission) for a follow-up."),
            ("p", "<small>This is our commentary on a publicly available podcast episode, not a reaction video from Aanchal. Sandeep Das's views are paraphrased; watch the full conversation for context. This isn't legal advice.</small>"),
        ],
    },
    {
        "slug": "red-flags-controlling-partner-gaurav-gill-raj-shamani",
        "title": "Red flags before marriage: a criminal psychologist's checklist",
        "summary": "On Raj Shamani's podcast, psychologist Gaurav Gill shared early signs a partner may turn controlling or violent. His checklist, B.C.'s warning signs and where to get help.",
        "date": "2026-12-22", "date_label": "December 22, 2026", "read": "6 min read",
        "published": "2026-12-22T01:54:00-07:00",
        "topic": "marriage",
        "image": "/images/album/cozy-sweater.jpg",
        "blocks": [
            ("p", "In a lot of desi families, a match moves fast. Two families meet, there's a dinner or two, the couple talks on the phone for a few weeks, and suddenly there's a date for the engagement. Everyone is watching to see if he's \"settled\" and from a \"good family\". Far fewer people are watching how he treats people when he doesn't get his way."),
            ("p", "That's why one question in a recent episode of Raj Shamani's <em>Figuring Out</em> stood out. Raj asks criminal psychologist Gaurav Gill: if you had a daughter and one dinner with the man she's about to marry, what would you watch for before saying yes?"),
            ("yt", "Z5QqBvkm9fw", "\"Criminal Psychologist: Spot a Toxic or Violent Partner Early\", Gaurav Gill on Figuring Out with Raj Shamani, episode 599 (YouTube)."),
            ("h", "What he said to look for"),
            ("p", "Across the episode, the early signs he describes are:"),
            ("p", "• <strong>How he handles rejection and anger.</strong> Not whether he gets angry, but how he shows it.<br>• <strong>Whether he can name a time he hurt someone.</strong> Gill suggests asking when someone last told him he had hurt them. If the answer is \"no one\", he calls that a big red flag, because it points to a lack of self-awareness and empathy.<br>• <strong>Constant interrupting.</strong> He always cuts you off, and doesn't let you get a word in.<br>• <strong>Cruelty to animals.</strong> Gill lists it as a sign that can escalate.<br>• <strong>A history of stalking,</strong> in person or online.<br>• <strong>A controlling past.</strong> Ask how his last relationship went and listen to whether the story adds up. People with a problem rarely say they had one.<br>• <strong>Control dressed up as care.</strong> Early on, it can sound like \"be home by five\" and \"tell me who was there\"."),
            ("p", "His point is that these patterns usually repeat. Someone who controlled a past partner is likely to try it again."),
            ("quote", "Control often starts out sounding like care."),
            ("h", "B.C.'s own list of warning signs"),
            ("p", "<a href=\"https://www.healthlinkbc.ca/healthwise/domestic-abuse\" rel=\"noopener\">HealthLink BC</a>, the province's health information service, lists signs of an abusive or controlling partner that overlap closely with Gill's. They include controlling what you do, who you see or where you go; keeping you from friends or family; taking or controlling your money; making all the decisions; calling you a bad parent or threatening your children; stopping you from working or studying; and minimising the abuse or blaming you for it."),
            ("p", "Notice how many of these aren't physical. Control over money, friends and decisions often comes first, and it's easy to explain away."),
            ("h", "How to use this as a parent, sibling or friend"),
            ("p", "• <strong>Look for patterns, not one moment.</strong> Anyone can be nervous or rude once. Watch how he treats waiters, younger siblings and people who disagree with him, over months, not one dinner.<br>• <strong>Ask open questions and listen.</strong> \"How did your last relationship end?\" tells you more than \"Do you have a temper?\"<br>• <strong>Don't wave off small control.</strong> \"He just cares a lot\" is how many difficult marriages are first described.<br>• <strong>Keep the door open.</strong> Make sure your daughter, sister or friend knows she can always come home and will be believed. Fear of \"what people will say\" keeps too many women quiet. We wrote about that in <a href=\"/blog/log-kya-kahenge-stop-letting-it-decide-for-women/\">log kya kahenge</a>."),
            ("h", "If you're worried right now"),
            ("p", "If you or someone you know is in danger, call 911. In B.C. and Yukon, <a href=\"https://www2.gov.bc.ca/gov/content/justice/criminal-justice/victims-of-crime/victimlinkbc\" rel=\"noopener\">VictimLinkBC</a> is a free, confidential line for victims of family and sexual violence, open 24 hours a day. You can call or text 1-800-563-0808, and help is available in up to 150 languages. For health advice, you can also call 811."),
            ("h", "The fair pushback"),
            ("p", "One dinner can't diagnose anyone, and a checklist can turn into suspicion of every nervous young man. People do grow and change, and interrupting at a loud family dinner isn't proof of anything. Gill's points are reasons to look closer, not verdicts."),
            ("p", "But the opposite mistake is far more common in our communities: seeing a sign and deciding not to ask, because the families get along and the wedding hall is booked. Asking a hard question before the wedding costs a little awkwardness. Not asking can cost much more."),
            ("ask", "What would you look for?", "Parents, siblings and friends: what's the one thing you'd watch for before saying yes to a match? Share it on Instagram or by email. We'll collect answers (anonymously) for a follow-up."),
            ("p", "<small>This is our commentary on a publicly available podcast episode, not a reaction video from Aanchal. Gaurav Gill's views are paraphrased; watch the full conversation for context. This isn't professional advice. If you're in danger, call 911.</small>"),
        ],
    },
]


# Recipe, Wednesday Dec 23, 2026 (Content Bot). Google Trends Canada, past 7 days: "indian cookies recipe" rising (+50%) under "indian recipe".
RECIPES += [{'slug': 'nankhatai-recipe-eggless-indian-cookies-ghee-kids',
  'title': 'Nankhatai recipe: eggless Indian cookies with ghee (toddler-friendly)',
  'seo_title': 'Nankhatai recipe: eggless Indian cookies with ghee, for kids',
  'cat': 'Weekend',
  'summary': 'Nankhatai are crumbly, cardamom-scented Indian cookies made with ghee and no eggs. Chilled dough stops them spreading, and smaller plain cookies for toddlers.',
  'prep': 45,
  'cook': 16,
  'servings': 16,
  'yield': '16 cookies',
  'date': '2026-12-23',
  'colour': '#C98A3E',
  'source': 'researched',
  'cuisine': 'Indian',
  'image': 'https://commons.wikimedia.org/wiki/Special:FilePath/Nankhatai.jpg?width=1200',
  'credit': 'Photo: <a href="https://commons.wikimedia.org/wiki/File:Nankhatai.jpg" rel="noopener">S.M. Samee</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/" rel="noopener '
            'license">CC BY-SA 4.0</a>, via Wikimedia Commons',
  'ingredients': ['1 cup (125 g) all-purpose flour',
                  '⅓ cup (40 g) besan (gram flour)',
                  '2 tbsp (20 g) fine semolina (sooji)',
                  '½ tsp baking powder',
                  '½ tsp cardamom powder',
                  'Pinch of salt',
                  '½ cup (100 g) ghee, soft and semi-solid, not melted',
                  '½ cup (65 g) powdered sugar',
                  '1 to 2 tbsp extra ghee, only if the dough is crumbly',
                  '1 tbsp finely chopped pistachios, for the grown-ups\' cookies only (optional)'],
  'steps': ['Sift the flour, besan, semolina, baking powder, cardamom and salt together.',
            'Whisk the soft ghee and powdered sugar for 3 to 4 minutes until pale and fluffy.',
            'Mix in the dry ingredients with your fingertips until the dough holds together. Do not knead. Chill for 30 minutes.',
            'Heat the oven to 350°F (175°C). Roll 1 tablespoon balls, flatten them a little and set them 5 cm apart on a lined tray. Make a few smaller plain ones for toddlers.',
            'Bake for 14 to 16 minutes, until the bottoms are light golden and the tops crack. Take the small ones out a few minutes earlier.',
            'Cool on the tray for 10 minutes, then on a rack until completely cool.'],
  'story': ['Nankhatai are Indian shortbread cookies: flour, ghee, sugar and cardamom, with no eggs. They are a bakery staple across India and a festive bake, and they keep for weeks in a jar, '
            'which makes them an easy cookie for a holiday tin. "Indian cookies recipe" was one of the rising searches in Canada on Google Trends this week.',
            'What we learned from the top versions: we compared four popular recipes and read the reader comments shown on each page (the four pages list more than 700 comments between them). <a '
            'href="https://www.indianhealthyrecipes.com/nankhatai-recipe" rel="noopener">Indian Healthy Recipes</a> makes a small batch with a little besan and baking powder, and bakes it hot and '
            'fast, at 180°C for about 10 minutes. <a href="https://vegrecipesofindia.com/nankhatai-recipe/" rel="noopener">Veg Recipes of India</a> uses besan and sooji, insists the ghee be '
            'semi-solid, never melted, and bakes for 20 to 25 minutes. <a href="https://cookwithmanali.com/nankhatai" rel="noopener">Cook with Manali</a> uses no baking powder at all and calls '
            'chilling the dough mandatory. <a href="https://www.ruchiskitchen.com/nankhatai-recipe/" rel="noopener">Ruchi\'s Kitchen</a> also chills the dough, adds no liquid, and bakes at 350°F '
            'for 14 to 16 minutes. We kept the besan and sooji, the semi-solid ghee, the chill and the moderate oven.',
            'Where home bakers get stuck: the comments keep coming back to cookies that spread flat, cookies that come out hard like a store biscuit instead of melting in the mouth, dark bottoms, and '
            'dough too crumbly to roll. Overbaking is the usual cause of hard cookies, and warm dough or melted ghee the usual cause of spreading. Two readers of one recipe found supermarket besan '
            'made the cookies taste bitter, so taste a pinch of yours first.',
            'For toddlers: one reader of the Indian Healthy Recipes version said the cookies were hard for her toddler to chew. So the kids\' cookies here are smaller, plain, and come out of the oven a '
            'few minutes early, while they are still pale and crumbly. <a href="https://www.healthlinkbc.ca/healthwise/preventing-choking-small-children" rel="noopener">HealthLinkBC</a> lists nuts '
            'among foods that can be choking hazards for small children, so the pistachios go on the grown-ups\' cookies only. The whole batch has ½ cup of powdered sugar, less than the ¾ cup Veg '
            'Recipes of India uses for the same amount of flour. They are still cookies, so one small one, eaten sitting down, is plenty. They contain wheat, dairy (ghee) and chickpea flour.',
            'This is our own version, built from the methods above. It is a researched recipe, not a family one.']}]


# Recipe, Friday Dec 25, 2026 (Content Bot). Google Trends Canada, past 7 days, "indian recipe": rising query "chana masala recipe" (Breakout).
RECIPES += [{'slug': 'chana-masala-recipe-mild-toddlers-instant-pot-stovetop',
  'title': 'Chana masala recipe: mild chickpea curry for toddlers, Instant Pot or stovetop',
  'seo_title': 'Chana masala recipe, mild for toddlers (Instant Pot or stovetop)',
  'cat': 'Weeknight dinners',
  'summary': 'A chana masala recipe with dried chickpeas, fresh tomatoes and ghee. The kids\' bowl comes out before the chilli goes in, with the chickpeas mashed for little ones.',
  'prep': 10,
  'cook': 45,
  'servings': 4,
  'date': '2026-12-25',
  'colour': '#B5541C',
  'source': 'researched',
  'cuisine': 'Indian',
  'pressure': True,
  'freezer': True,
  'image': 'https://images.unsplash.com/photo-1736680056470-948527554276?w=1200&h=900&fit=crop&crop=entropy&q=80&auto=format',
  'credit': 'Photo via <a href="https://unsplash.com/" rel="noopener">Unsplash</a>, <a href="https://unsplash.com/license" rel="noopener license">Unsplash License</a>',
  'ingredients': ['1 cup (200 g) dried chickpeas (kabuli chana)',
                  '4 cups water, for soaking',
                  '2½ cups water, for cooking the chickpeas',
                  '½ tsp salt, for the chickpeas',
                  '1 black tea bag (optional, for a darker colour)',
                  '2 tbsp ghee',
                  '1 bay leaf',
                  '1 tsp cumin seeds',
                  '1 large onion, finely chopped',
                  '1 tbsp ginger-garlic paste',
                  '3 medium ripe tomatoes, puréed',
                  '½ tsp salt, for the masala (adjust for the grown-ups at the table)',
                  '¼ tsp turmeric',
                  '2 tsp coriander powder',
                  '½ tsp cumin powder',
                  '½ tsp garam masala',
                  '1 tsp Kashmiri chilli powder, for the grown-ups',
                  '½ tsp amchur (dry mango powder), or 1 tsp lemon juice',
                  '1 tsp kasuri methi (dried fenugreek leaves)',
                  '2 tbsp chopped coriander'],
  'steps': ['Soak the chickpeas in plenty of water overnight, or for at least 8 hours, then drain.',
            'Pressure cook them with fresh water and a little salt (20 minutes on high in an Instant Pot, or 5 to 6 whistles on the stove) until one squashes easily. Keep the cooking water.',
            'Fry cumin and a bay leaf in ghee, then the onion until golden, the ginger-garlic paste, and the puréed fresh tomatoes until the ghee shines at the edges.',
            'Stir in the ground spices, then the chickpeas and their cooking water, mash a few, and simmer for 15 minutes until thick.',
            "Add amchur and kasuri methi, then spoon out the kids' portion and mash it for little ones.",
            "Stir Kashmiri chilli into the grown-ups' pot, simmer 2 minutes, and finish with coriander."],
  'story': ['Chana masala is white chickpeas (kabuli chana) simmered in a spiced onion and tomato masala until the gravy turns thick and glossy. It is a North Indian everyday dish, cooked at '
            'home, sold at street stalls and served at almost every Indian restaurant, and it is one of the easiest vegetarian dinners to make ahead. "Chana masala recipe" was a breakout '
            'search in Canada on Google Trends this week.',
            'What we learned from the top versions: we compared five popular recipes, and the four that show reader comments list more than 850 between them; we read the comments shown on '
            'each page. <a href="https://www.indianhealthyrecipes.com/chana-masala/" rel="noopener">Indian Healthy Recipes</a> (Swasthi) soaks 1 cup of dried chickpeas for at least 8 hours, '
            'pressure cooks them 18 minutes in an Instant Pot or for 5 to 6 whistles on the stove, and simmers them in the masala for 15 minutes. <a href="https://cookwithmanali.com/chana-masala/" '
            'rel="noopener">Cook with Manali</a> cooks them longer, 25 minutes in an Instant Pot, and finishes with kasuri methi. <a href="https://ministryofcurry.com/instant-pot-chana-masala/" '
            'rel="noopener">Ministry of Curry</a> goes to 35 minutes and notes that older chickpeas can need 5 to 10 minutes more. <a href="https://www.vegrecipesofindia.com/chana-masala-recipe/" '
            'rel="noopener">Veg Recipes of India</a> adds a black tea bag or dried amla while the chickpeas cook, for the dark colour of restaurant chana, and <a '
            'href="https://hebbarskitchen.com/chana-masala-recipe-chole-masala/" rel="noopener">Hebbar\'s Kitchen</a> uses ghee and mashes some chickpeas to thicken the gravy. '
            'Times differ because chickpeas do: we start at 20 minutes and tell you how to check.',
            'Where home cooks get stuck: a watery, bland gravy (one Cook with Manali reader; the fix the author gave was a longer simmer and mashing some chickpeas), confusion over how much '
            'water goes in where, and how many cans replace 1 cup of dried chickpeas (two 15 oz cans, Swasthi and Ministry of Curry both say). Old chickpeas that never turn soft are the other '
            'common trap, which is why Swasthi suggests using chickpeas less than a year old.',
            'For toddlers: a Cook with Manali reader cooking for a toddler who wanted no heat asked how to add the chilli later, and the author suggested adding it at the end for the grown-ups. '
            'That is what this recipe does: the kids\' portion comes out before the Kashmiri chilli goes in. <a href="https://www.healthlinkbc.ca/healthwise/preventing-choking-small-children" '
            'rel="noopener">HealthLinkBC</a> says not to give round, firm foods to children under 4 unless they are chopped completely, and to mash beans, so mash or flatten each chickpea '
            'for little ones. <a href="https://www.healthlinkbc.ca/healthlinkbc-files/meal-and-snack-ideas-your-1-3-year-old-child" rel="noopener">HealthLinkBC</a> also suggests giving '
            'children ages 1 to 3 the family\'s food with little or no added salt. Serve it with <a href="/recipes/soft-roti-recipe-whole-wheat-chapati/">soft roti</a>, '
            '<a href="/recipes/puri-recipe-soft-puffy-whole-wheat-poori/">puri</a> or plain rice.',
            'This is our own version, built from the methods above. It is a researched recipe, not a family one.']}]

# School posts from parents' searches (Claude, Dec 24, 2026): written in blog_schools.py, tables built from our own data.
import blog_schools as _SCH
POSTS.extend(_SCH.ITEMS)

# Recipe, Dec 28, 2026 (Content Bot): Google Trends Canada, "sweet potato recipes indian" rising +130% (7 days).
RECIPES += [{'slug': 'indian-sweet-potato-sabzi-recipe-toddlers-south-indian-palya',
 'title': 'Indian sweet potato sabzi for toddlers: soft South Indian sweet potato palya',
 'seo_title': 'Indian sweet potato recipe for toddlers: soft sweet potato sabzi',
 'cat': 'Toddler meals',
 'summary': 'A soft, coarsely mashed South Indian sweet potato sabzi with a mustard seed and curry leaf tadka, ghee and fresh coconut. The kids\' bowl comes out before the green chilli goes in.',
 'prep': 10,
 'cook': 30,
 'servings': 4,
 'date': '2026-12-28',
 'colour': '#C8892E',
 'source': 'researched',
 'cuisine': 'Indian',
 'image': 'https://commons.wikimedia.org/wiki/Special:FilePath/Kereng_Bhaji(Spiced_Mashed_Sweet_Potato_Stir_Fry).jpg?width=1200',
 'credit': 'Photo: <a href="https://commons.wikimedia.org/wiki/File:Kereng_Bhaji(Spiced_Mashed_Sweet_Potato_Stir_Fry).jpg" rel="noopener">Sannidhishetty</a>, '
           '<a href="https://creativecommons.org/licenses/by-sa/4.0/" rel="noopener license">CC BY-SA 4.0</a>, via Wikimedia Commons (kereng bhaji, the mashed Tulu version this recipe follows)',
 'ingredients': ['600 g sweet potatoes (about 3 medium)',
                 '2 tbsp ghee',
                 '1 tsp mustard seeds',
                 '1 tsp urad dal',
                 '½ tsp cumin seeds',
                 '1 sprig curry leaves (about 10 leaves)',
                 'Pinch of hing',
                 '1 medium onion, finely chopped',
                 '¼ tsp turmeric',
                 '½ tsp salt (adjust for the grown-ups at the table)',
                 '1 green chilli, finely chopped, for the grown-ups (optional)',
                 '¼ cup grated coconut, fresh or frozen and thawed',
                 '2 tbsp chopped coriander',
                 '1 tsp lemon juice (optional)'],
 'steps': ['Cook the sweet potatoes whole or in big chunks until a knife slides through the centre, then peel them and mash coarsely with a fork.',
           'Fry mustard seeds, urad dal, cumin, curry leaves and hing in ghee until the mustard pops and the dal turns pale gold.',
           'Cook the onion until soft and translucent.',
           'Stir in the turmeric, salt and mashed sweet potato and cook until heated through.',
           "Spoon out the kids' portion and pick out the curry leaves.",
           "Stir green chilli into the grown-ups' pan, then finish with coconut, coriander and lemon."],
 'story': ['This is a South Indian sweet potato stir-fry. In Karnataka it is genasina palya (genasu is Kannada for sweet potato), in Tulu it is kereng bhaji, and in Tamil Nadu '
           'it is sakkaravalli kizhangu poriyal. The sweet potato is cooked soft, then tossed in a ghee tadka of mustard seeds, urad dal and curry leaves and finished with fresh '
           'coconut. "Sweet potato recipes indian" was a rising search in Canada on Google Trends this week, up 130 per cent.',
           'What we learned from the top versions: we compared five. <a href="https://organicmandya.com/blogs/recipes/genasina-palya" rel="noopener">Organic Mandya</a> cuts the '
           'sweet potato into 1.5 cm cubes and cooks them covered with ¼ cup of water on low for 8 to 10 minutes, until a fork goes in but the cubes hold their shape. '
           '<a href="https://udupi-recipes.com/2013/03/sweet-potato-recipe-sweet-potato-palya-genasina-oggarane.html" rel="noopener">Udupi Recipes</a> simmers the cubes with jaggery '
           'and green chilli until almost mushy. <a href="https://smithakalluraya.com/sweet-potato-stir-fry-recipe-genasina-palya-shakarkand-sabji/" rel="noopener">Cook with Smile</a> '
           '(Smitha Kalluraya) slices them thin, steams them in their own moisture for 3 to 5 minutes, then roasts them with chilli and coriander powder until golden in spots. '
           '<a href="https://southindianfoods.in/sakkaravalli-kizhangu-poriyal-sweet-potato-stir-fry.html" rel="noopener">South Indian Foods</a> steams them first, then peels and cubes them. '
           'And the Tulu cook who photographed the dish above <a href="https://commons.wikimedia.org/wiki/File:Kereng_Bhaji(Spiced_Mashed_Sweet_Potato_Stir_Fry).jpg" rel="noopener">describes '
           'kereng bhaji</a> as boiled, peeled and coarsely mashed sweet potato with onion, turmeric and coconut. We went with that mashed style, because it is the softest for little ones.',
           'Where cooks get stuck, going by the recipes\' own notes: cubes that turn mushy on the outside while the middle stays hard (uneven pieces, too much water or too much '
           'stirring), and cut sweet potato turning dark before it hits the pan. Mashing the sweet potato sidesteps the first problem, and cooking it with the skin on, then peeling, '
           'sidesteps the second. Organic Mandya says pale and orange sweet potatoes both work, so use whichever your store has, and judge it by the centre, not the clock.',
           'For toddlers: the mash is soft and easy to pick up with a spoon or fingers. The kids\' bowl comes out before the green chilli goes in, and we pick the curry leaves out of it, '
           'since they stay tough. <a href="https://www.healthlinkbc.ca/healthlinkbc-files/meal-and-snack-ideas-your-1-3-year-old-child" rel="noopener">HealthLinkBC</a> suggests giving '
           'children ages 1 to 3 the family\'s food with little or no added salt, so season the grown-ups\' portion at the table if you like. Serve it with rice and '
           '<a href="/recipes/masoor-dal-recipe-red-lentil-dal-toddlers/">masoor dal</a>, or next to <a href="/recipes/south-indian-curd-rice-toddler-lunchbox/">curd rice</a>.',
           'This is our own version, built from the methods above. It is a researched recipe, not a family one.']}]

RECIPES += [{'slug': 'leftover-turkey-curry-indian-style-mild-toddlers',
  'title': 'Leftover turkey curry, Indian style: a mild turkey curry for toddlers',
  'seo_title': 'Turkey curry recipe Indian style: mild leftover turkey curry',
  'cat': 'Weeknight dinners',
  'summary': "Leftover turkey simmered in a smooth onion, fresh tomato and ghee masala, finished with yogurt. The kids' bowl comes out before the green chilli goes in.",
  'prep': 15,
  'cook': 35,
  'servings': 4,
  'date': '2026-12-30',
  'published': '2026-12-30T07:10:00-07:00',
  'colour': '#B8642A',
  'source': 'researched',
  'cuisine': 'Indian',
  'image': 'https://commons.wikimedia.org/wiki/Special:FilePath/Turkey_Curry.JPG?width=1200',
  'credit': 'Photo: <a href="https://commons.wikimedia.org/wiki/File:Turkey_Curry.JPG" rel="noopener">manojkumar chidambaram</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/" rel="noopener license">CC BY-SA 4.0</a>, via Wikimedia Commons',
  'ingredients': ['450 g cooked turkey, skin and bones removed (about 3 cups shredded)',
                  '3 tbsp ghee',
                  '1 large onion, roughly chopped',
                  '4 cloves garlic',
                  '1 tbsp grated ginger',
                  '4 medium tomatoes, puréed',
                  '1 bay leaf',
                  '4 green cardamom pods, lightly crushed',
                  '½ tsp turmeric',
                  '1 tsp ground cumin',
                  '1 tsp ground coriander',
                  '¾ tsp salt (adjust for the grown-ups at the table)',
                  '1 cup water, or turkey or chicken stock',
                  '½ cup plain whole-milk yogurt, at room temperature',
                  '1 tsp garam masala',
                  '1 to 2 green chillies, slit, for the grown-ups (optional)',
                  '2 tbsp chopped coriander'],
  'steps': ['Shred the turkey into bite-size pieces, removing skin and bones.',
            'Blend the onion, garlic and ginger to a smooth paste, and purée the tomatoes.',
            'Fry the bay leaf and cardamom in ghee, then cook the onion paste until golden and dry.',
            'Add the ground spices, then the tomatoes and salt, and cook until thick and the ghee shines at the edges.',
            'Add the water and turkey and simmer gently until the turkey is steaming hot.',
            "Stir in the yogurt on low heat without boiling, add garam masala, then serve the kids before the chilli goes in."],
  'story': ['Indian-style turkey curry is what a lot of families make in the days after a holiday roast: the cooked turkey goes into a spiced onion and tomato masala for the last few minutes, so it soaks up the sauce without drying out. "Turkey curry recipe indian style" was one of two breakout searches related to "indian recipe" in Canada on Google Trends in the past week.',
            'What we learned from the top versions: we read four popular recipes in full. <a href="https://www.kitchensanctuary.com/leftover-turkey-curry/" rel="noopener">Kitchen Sanctuary</a> blends the onion and garlic to a smooth paste, cooks it in butter, simmers the sauce for 5 minutes, then adds 450 g of shredded turkey and cream for the last 5, which is why its readers compare it to butter chicken. <a href="https://www.rockrecipes.com/wprm_print/25145" rel="noopener">Rock Recipes</a> also purées the onions, prefers dark meat, and simmers the sauce for about 20 minutes before the turkey goes in. <a href="https://kqed.org/bayareabites/122525/thanksgiving-leftovers-indian-style-turkey-tikka-masala" rel="noopener">KQED\'s Bay Area Bites</a> starts in ghee, simmers the tomato sauce covered for 30 minutes to build flavour, then adds yogurt and turkey and heats them very gently. <a href="https://greatbritishchefs.com/recipes/turkey-stir-fry-recipe" rel="noopener">Vivek Singh\'s version on Great British Chefs</a> goes South Indian instead, with curry leaves, roasted whole spices and coconut cooked down until it coats the meat. Our version takes the common thread: a long-cooked masala first, the turkey last, and yogurt stirred in off the boil. We use fresh tomatoes and ghee in place of the canned tomatoes and passata most of them call for.',
            'Where cooks get stuck, going by the 13 comments on Kitchen Sanctuary\'s recipe: one reader could not get the onion and garlic smooth until she added a splash of water to the blender, and another asked whether the curry freezes, a question the page leaves unanswered. Others added peppers and mushrooms or kept the onion chunky. The recipes themselves warn about the other two problems: turkey that turns dry and stringy when it boils too long, and yogurt that splits when the sauce is too hot.',
            'Use turkey that is still safe to eat. <a href="https://www.canada.ca/en/health-canada/services/general-food-safety-tips/food-safety-tips-leftovers.html" rel="noopener">Health Canada</a> says to refrigerate leftovers within 2 hours and use refrigerated leftovers within two to four days, or freeze them. Turkey from a Christmas Day dinner that has been in the fridge since is past that window by December 30, so use turkey you froze. Health Canada also says to reheat leftovers to 74°C.',
            'For toddlers: the sauce is smooth, with no chilli in the base, and the kids\' bowl comes out before the green chilli goes in. Shred their turkey extra small and pick out the bay leaf and cardamom. <a href="https://www.healthlinkbc.ca/healthlinkbc-files/meal-and-snack-ideas-your-1-3-year-old-child" rel="noopener">HealthLinkBC</a> suggests giving children ages 1 to 3 the family\'s food with little or no added salt, so salt the grown-ups\' portion at the table if you like. Serve it with rice or <a href="/recipes/soft-roti-recipe-whole-wheat-chapati/">soft roti</a>. If your family likes a creamier curry, our <a href="/recipes/butter-chicken-recipe-mild-toddlers-fresh-tomatoes/">mild butter chicken</a> uses the same fresh-tomato base.',
            'This is our own version, built from the methods above. It is a researched recipe, not a family one.']}]

RECIPES += [{'slug': 'punjabi-kadhi-pakora-recipe-mild-toddlers',
  'title': 'Punjabi kadhi pakora: a mild yogurt curry with soft onion pakoras for toddlers',
  'seo_title': 'Punjabi kadhi pakora recipe: mild kadhi chawal for toddlers',
  'cat': 'Weekend',
  'summary': "Yogurt and besan simmered slowly until creamy, with soft onion pakoras fried in ghee. The kids' bowls come out before the chilli tadka goes on.",
  'prep': 20,
  'cook': 50,
  'servings': 4,
  'date': '2026-12-30',
  'published': '2026-12-30T11:39:00-07:00',
  'colour': '#C9962B',
  'source': 'researched',
  'cuisine': 'Indian',
  'image': 'https://commons.wikimedia.org/wiki/Special:FilePath/Kadhi_Pakora.jpg?width=1600',
  'credit': 'Photo: <a href="https://commons.wikimedia.org/wiki/File:Kadhi_Pakora.jpg" rel="noopener">Ams4wiki</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/" rel="noopener license">CC BY-SA 4.0</a>, via Wikimedia Commons',
  'ingredients': ['1½ cups plain whole-milk yogurt (375 g), the more sour the better',
                  '½ cup besan (gram flour), sieved, for the kadhi',
                  '4½ cups water',
                  '¾ tsp turmeric',
                  '1½ tbsp ghee, for the kadhi',
                  '1 tsp cumin seeds',
                  '¼ tsp methi seeds (fenugreek seeds)',
                  'Pinch of hing',
                  '1 tbsp grated ginger',
                  '¾ tsp salt, for the kadhi',
                  '¾ cup besan (gram flour), sieved, for the pakoras',
                  '1 medium onion, thinly sliced',
                  '½ tsp ajwain (carom seeds)',
                  '¼ tsp salt, for the pakoras',
                  '3 to 4 tbsp water, for the pakoras',
                  '¾ cup ghee, for shallow frying',
                  '1½ tbsp ghee, for the tadka',
                  '2 dried red chillies, for the tadka',
                  '¼ tsp Kashmiri chilli powder, for the tadka',
                  '2 tbsp chopped coriander'],
  'steps': ['Whisk the yogurt, besan and turmeric until smooth, then whisk in the water.',
            'Sizzle cumin, methi seeds, hing and ginger in ghee, pour in the yogurt mix and stir until it boils.',
            'Simmer for about 30 minutes, until creamy with no raw besan taste, then stir in the salt.',
            'Mix the onion, besan and ajwain into a thick batter and shallow fry small pakoras in ghee until golden.',
            "Soak the kids' pakoras in warm water, then rest all the pakoras in the kadhi for 10 minutes.",
            "Serve the kids, then pour a chilli tadka over the grown-ups' kadhi."],
  'story': ['Kadhi pakora is a tangy Punjabi yogurt curry, thickened with chickpea flour and filled with onion pakoras that turn soft in the sauce. Spooned over plain rice it becomes kadhi chawal, a good slow lunch for the holiday week, made almost entirely from the cupboard and a tub of yogurt.',
            'What we learned from the top versions: we read four popular recipes. <a href="https://www.vegrecipesofindia.com/punjabi-kadhi-recipe-punjabi-kadhi-pakora/" rel="noopener">Dassana\'s Veg Recipes</a> uses full-fat yogurt so the kadhi doesn\'t split, and stirs it on medium heat until it boils. <a href="https://www.indianhealthyrecipes.com/kadhi-pakora-recipe/" rel="noopener">Swasthi\'s Recipes</a> sieves the besan, simmers the kadhi for about 30 minutes, and pours a hot ghee tadka over at the end. <a href="https://manjulaskitchen.com/kadhi-pakoras/" rel="noopener">Manjula\'s Kitchen</a> cooks hers for an hour and a half, fries the pakoras in shallow oil so they stay soft and fluffy, and soaks them in water for 10 minutes before they go in. <a href="https://hebbarskitchen.com/kadhi-pakora-recipe-punjabi-kadhi-recipe/" rel="noopener">Hebbar\'s Kitchen</a> adds its pakoras just before serving.',
            'Where cooks get stuck: the kadhi splits, or it tastes raw. Readers on Manjula\'s Kitchen say theirs separated, and the advice there is low heat. Dassana\'s Veg Recipes points to lumps of besan, too little besan, or low-fat yogurt. Swasthi\'s Recipes says kadhi tastes raw when it has too little liquid and time. So whisk it smooth, keep stirring until it boils, and give it the full 30 minutes.',
            'Tangy yogurt gives kadhi its flavour. A tub that has been open in the fridge for a few days, and is still within its date, is a good one to use. If the finished kadhi tastes flat or sweet, stir in a squeeze of lemon.',
            'For toddlers: there is no chilli in the kadhi or the pakoras, because all of it goes in the tadka at the end. Soak their pakoras until soft right through, tear them into small pieces, and mash them into the rice with plenty of sauce. <a href="https://www.canada.ca/en/health-canada/services/food-guide/eating-support/life-stages/parents-children.html" rel="noopener">Canada\'s food guide</a> tells parents to prepare meals with little to no added sodium, so you can scoop out their portion before the salt goes in. This dish contains dairy, and besan is made from chickpeas.',
            'Want the pakoras crisp, on their own? Use our <a href="/recipes/vegetable-pakora-recipe-crispy/">vegetable pakora recipe</a>. For another mild bowl to eat with rice, try <a href="/recipes/masoor-dal-recipe-red-lentil-dal-toddlers/">masoor dal</a>.',
            'This is our own version, built from the methods above. It is a researched recipe, not a family one.']}]

RECIPES += [{'slug': 'pav-bhaji-recipe-mild-toddlers-instant-pot-stovetop',
 'title': 'Pav bhaji: a mild, buttery vegetable mash with toasted buns for toddlers',
 'seo_title': 'Pav bhaji recipe: mild for toddlers, Instant Pot or stovetop',
 'cat': 'Weeknight dinners',
 'summary': "Mumbai's buttery vegetable mash with toasted buns. Potato, cauliflower, carrot and peas in one pot, and the kids' bowls come out before the chilli goes in.",
 'prep': 20,
 'cook': 40,
 'servings': 4,
 'date': '2027-01-01',
 'published': '2027-01-01T11:26:00-07:00',
 'colour': '#C4512D',
 'source': 'researched',
 'cuisine': 'Indian',
 'image': 'https://commons.wikimedia.org/wiki/Special:FilePath/Bhaji_pav.jpg?width=1600',
 'credit': 'Photo: <a href="https://commons.wikimedia.org/wiki/File:Bhaji_pav.jpg" rel="noopener">BHAAGIi</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/" '
           'rel="noopener license">CC BY-SA 4.0</a>, via Wikimedia Commons',
 'ingredients': ['2 medium potatoes (300 g), peeled and cubed',
                 '1 cup small cauliflower florets (100 g)',
                 '1 medium carrot, peeled and chopped',
                 '½ cup green peas, fresh or frozen',
                 '1½ cups water',
                 '3 tbsp butter, for the bhaji',
                 '1 medium onion, finely chopped',
                 '1 tbsp ginger garlic paste',
                 '½ cup finely chopped green bell pepper (about half a pepper)',
                 '2 medium fresh tomatoes, finely chopped',
                 '¼ tsp turmeric',
                 '1 tbsp pav bhaji masala, a mild one',
                 '¾ tsp salt',
                 '1 tsp kasuri methi, crushed',
                 '½ cup hot water, to loosen',
                 '1 tbsp lemon juice',
                 '2 tbsp chopped coriander',
                 '8 soft dinner rolls or pav buns',
                 '2 tbsp butter, for the buns',
                 '½ tsp Kashmiri chilli powder, for the grown-ups',
                 '1 green chilli, finely chopped, for the grown-ups'],
 'steps': ['Cook the potato, cauliflower, carrot and peas until very soft, then mash them.',
           'Cook the onion in butter until golden, then add the ginger garlic paste and bell pepper.',
           'Add the fresh tomatoes, turmeric, masala and salt and cook until thick and jammy.',
           'Stir in the mash and hot water and simmer for 10 minutes, mashing as it cooks.',
           "Finish with kasuri methi, lemon and coriander, and serve the kids' bowls.",
           'Stir the chilli into the rest and toast the buns in butter.'],
 'story': ['Pav bhaji is Mumbai street food made for sharing: a soft, buttery mash of vegetables (bhaji) scooped up with toasted buns (pav). It is a good one for a '
           'cold, wet weeknight. Potato, cauliflower, carrot and peas all go into the same pot, and nobody can pick them out.',
           'What we learned from the top versions: we read five popular recipes. <a href="https://www.indianhealthyrecipes.com/pav-bhaji-recipe-how-to-make-pav-bhaji-step-by-step-pictures/" '
           'rel="noopener">Swasthi’s Recipes</a> pressure cooks the vegetables for 5 minutes and sets aside her kids\' portion before adding more spice. <a '
           'href="https://www.vegrecipesofindia.com/pav-bhaji-recipe-mumbai-pav-bhaji-a-fastfood-recipe-from-mumbai/" rel="noopener">Dassana’s Veg Recipes</a> cooks the '
           'tomatoes until they are completely soft, then simmers the bhaji on low for 8 to 10 minutes. <a '
           'href="https://hebbarskitchen.com/easy-mumbai-style-pav-bhaji-recipe/" rel="noopener">Hebbar’s Kitchen</a> mashes by hand, not in a blender, so some texture '
           'stays. <a href="https://www.cookwithmanali.com/pav-bhaji/" rel="noopener">Cook with Manali</a> finishes with butter, coriander and lemon. <a '
           'href="https://ministryofcurry.com/pav-bhaji/" rel="noopener">Ministry of Curry</a> uses soft potato buns and keeps the lid on while it simmers, because '
           'bhaji splatters.',
           'Where cooks get stuck: the bhaji tastes flat, or it turns out watery. Flat usually means old masala, so open a fresh packet and finish with lemon. If it is '
           'watery, keep simmering with the lid half on until a spoon leaves a trail. If it is too thick, add hot water a splash at a time.',
           'For toddlers: pav bhaji masala is a spice mix and some brands contain chilli, so read the packet and choose a mild one. The chilli powder and green chilli '
           'go in only after the kids\' bowls are out. If you keep salt low for your toddler, take out their mash before the salt goes in. '
           'Tear the bun into small pieces. This dish contains dairy, and most buns contain wheat.',
           'Leftover bhaji makes a good filling for a <a href="/recipes/aloo-paratha-recipe-toddlers-lunchbox/">lunchbox paratha</a>. For another mild one-pot dinner, '
           'try <a href="/recipes/chana-masala-recipe-mild-toddlers-instant-pot-stovetop/">chana masala</a>.',
           'This is our own version, built from the methods above. It is a researched recipe, not a family one.'],
 'pressure': True,
 'freezer': True}]
