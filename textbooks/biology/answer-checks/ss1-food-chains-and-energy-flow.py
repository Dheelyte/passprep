r"""SS1 Food chains, food webs and energy flow questions (Modern Biology, Chapter 6, pages 117-125).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss1-food-chains-and-energy-flow.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Basic Ecological Concepts")
calc, idea = paper.calc, paper.idea

FC, EN = "Food chains and food webs", "Energy flow in the ecosystem"

# ======================= EASY =======================
idea("easy", FC, "Which organism is always at the **start** of a food chain?", "A green plant",
     "**Producers** make the food that all the others depend on.",
     {"A herbivore": "comes second", "A carnivore": "comes after the herbivore", "A decomposer": "acts on dead matter from every level"}, "Page 118")
idea("easy", FC, "In the food chain **grass → goat → lion**, what is the goat?", "A primary consumer",
     "It feeds directly on the **producer**.",
     {"A producer": "is the grass", "A secondary consumer": "is the lion", "A decomposer": "is not shown in this chain"}, "Page 118")
idea("easy", FC, "What do the **arrows** in a food chain show?", "The direction in which energy flows",
     "The arrow points from the organism that is **eaten** to the one that eats it.",
     {"The size of each organism": "is not shown by arrows", "The number of each organism": "is shown by a pyramid of numbers", "The time taken to feed": "is not shown at all"}, "Page 118")
idea("easy", FC, "Many food chains joined together in one habitat make a", "food web",
     "A **food web** is closer to real life because most animals eat more than one kind of food.",
     {"food pyramid": "shows amounts at each level", "food chain": "is a single line of feeding", "food vacuole": "is found in *Amoeba*"}, "Page 119")
idea("easy", EN, "What is the main **source of energy** for almost all ecosystems?", "The sun",
     "Green plants change **light energy** into chemical energy in food.",
     {"The soil": "supplies minerals, not energy", "The wind": "does not supply energy for making food", "Water": "is a raw material for photosynthesis, not a source of energy"}, "Page 120")
idea("easy", EN, "In what form is most energy **lost** from a food chain?", "Heat",
     "**Heat** is released during respiration at every level.",
     {"Light": "is taken in by plants, not lost by the chain", "Sound": "is a very small part of the energy", "Electricity": "is made by only a few animals"}, "Page 120")
idea("easy", FC, "Which animal is a **scavenger**?", "Vulture",
     "**Scavengers** feed on animals that are already dead.",
     {"Goat": "is a herbivore", "Tick": "is a parasite", "Grasshopper": "is a herbivore"}, "Page 118")
idea("easy", FC, "Each feeding step in a food chain is called a", "trophic level",
     "Producers are at **trophic level** 1.",
     {"niche": "is the role of an organism in its habitat", "biome": "is a very large natural area", "succession": "is the gradual change of a community"}, "Page 118")

# ======================= MEDIUM =======================
idea("medium", FC, "Which is a correct food chain in a **pond**?", "Algae → tadpole → small fish → kingfisher",
     "It starts with a **producer**, and each organism is eaten by the next.",
     {"Tadpole → algae → small fish → kingfisher": "is wrong because algae do not eat tadpoles", "Kingfisher → small fish → tadpole → algae": "has the arrows the wrong way round", "Algae → kingfisher → tadpole → small fish": "is wrong because tadpoles do not eat kingfishers"}, "Pages 118-119")
idea("medium", FC, "In the food chain **maize → grasshopper → toad → snake**, what will probably happen first if all the toads die?", "The grasshoppers will increase",
     "Nothing in this chain is left to eat them. The **snakes** will then have less food, and the maize will be damaged more.",
     {"The maize will increase": "is wrong because more grasshoppers eat more maize", "The snakes will increase": "is wrong because they lose their food", "The grasshoppers will die out": "is wrong because their enemy has gone"}, "Pages 118-119")
idea("medium", FC, "Why does a **food web** describe feeding better than a food chain?", "Most animals eat more than one kind of food",
     "A **food chain** shows only one of the possible paths of energy.",
     {"A food web has no producers": "is wrong because every food web begins with producers", "A food web leaves out the carnivores": "is wrong because it includes them", "A food chain shows too many animals": "is wrong because it shows fewer animals"}, "Page 119")
idea("medium", EN, "Why are there usually only **three to five** links in a food chain?", "Too little energy is left for another level",
     "Energy is lost as **heat**, in faeces and in urine at each step.",
     {"The animals at the top are too small to be eaten": "is wrong because they are often large", "There are not enough species in the habitat": "is not the main reason", "Plants make food only by day": "does not limit the number of links"}, "Pages 120 and 125")
idea("medium", EN, "What does a **pyramid of numbers** show?", "The number of organisms at each level of a food chain",
     "It is usually **widest at the bottom**, where the producers are.",
     {"The mass of organisms at each level": "is shown by a pyramid of biomass", "The energy at each level": "is shown by a pyramid of energy", "The height of each organism": "is not shown by any ecological pyramid"}, "Page 120")
idea("medium", EN, "One **iroko tree** feeds thousands of caterpillars, which feed 20 birds. What is the shape of the pyramid of numbers?", "Narrow at the bottom, wide in the middle, narrow at the top",
     "A **single tree** counts as one, however large it is.",
     {"Wide at the bottom and narrow at the top": "is the usual shape, but here there is only one producer", "Narrow at the bottom and wide at the top": "is wrong because there are only 20 birds", "The same width at all levels": "is wrong because the numbers differ"}, "Pages 120-121")
idea("medium", EN, "Which ecological pyramid can **never** be upside down?", "Pyramid of energy",
     "Some **energy** is always lost between one level and the next.",
     {"Pyramid of numbers": "can be inverted, for example when one tree feeds many insects", "Pyramid of biomass": "can be inverted, for example in some lakes and seas", "Pyramid of parasites": "is not one of the standard pyramids, and parasites often give an inverted shape"}, "Pages 121-122")
idea("medium", EN, "How does the **flow of energy** differ from the movement of nutrients in an ecosystem?", "Energy flows one way but nutrients are used again",
     "**Heat** that is lost cannot be used by plants to make food. Minerals go back to the soil and are taken up again.",
     {"Nutrients flow one way but energy is used again": "is the wrong way round", "Both are used again and again": "is wrong because energy is lost as heat", "Neither returns to the producers": "is wrong because nutrients do return"}, "Pages 120 and 126")
calc("medium", EN, "Grass in a field stores **20,000 kJ** of energy. If only 10% passes to each next level, how much reaches the animals that **eat the grass**?", "2,000 kJ",
     "$10\\%$ of $20000 = \\dfrac{10}{100} \\times 20000 = 2000$ kJ.",
     {"200 kJ": (Q(200, "kJ"), "is the amount that reaches the second consumers"), "18,000 kJ": (Q(18000, "kJ"), "is the amount that is lost"), "10,000 kJ": (Q(10000, "kJ"), "takes half instead of one-tenth")}, Q(20000 // 10, "kJ"))
idea("medium", FC, "A person eats **beans** at noon and **chicken** in the evening. At which trophic levels does this person feed?", "Levels 2 and 3",
     "Eating a plant puts the person at level **2**. Eating a hen that fed on grain puts the person at level **3**.",
     {"Levels 1 and 2": "is wrong because level 1 is for producers", "Level 3 only": "leaves out the beans", "Level 1 only": "is wrong because humans do not make their own food"}, "Pages 118 and 125")
idea("medium", FC, "What part do **decomposers** play in food chains?", "They act on dead matter from every trophic level",
     "Bacteria and fungi **break down** dead plants and animals, and also faeces.",
     {"They feed only on the top consumers": "is wrong because they act on all dead matter", "They trap light energy for the chain": "is done by producers", "They are eaten first by herbivores": "is wrong because herbivores eat plants"}, "Page 118")

# ======================= HARD =======================
calc("hard", EN, "Of **3,000 kJ** eaten by a cow, 2,000 kJ is lost in faeces and urine and 800 kJ is lost as heat. What percentage is **stored** in new tissue?", "6.7%",
     "Stored = $3000 - 2000 - 800 = 200$ kJ. Percentage = $\\dfrac{200}{3000} \\times 100 \\approx 6.7\\%$.",
     {"33.3%": (Q(F(1000, 3000) * 100, "%"), "forgets the energy lost as heat"), "20%": (Q(F(200, 1000) * 100, "%"), "divides by the energy absorbed instead of the energy eaten"), "93.3%": (Q(F(2800, 3000) * 100, "%"), "gives the percentage that is lost")}, Q(F(3000 - 2000 - 800, 3000) * 100, "%"), rounded=True)
idea("hard", EN, "Why can the same farmland feed **more people** on maize than on beef from cattle fed with the maize?", "Less energy is lost when the food chain is shorter",
     "When cattle eat the maize first, most of its energy is lost as **heat, faeces and urine**.",
     {"Maize has more protein than beef": "is wrong because beef has more protein", "Cattle cannot digest maize": "is wrong because they can", "Beef has no energy in it": "is wrong because beef contains energy"}, "Page 125")
calc("hard", EN, "In the chain **grass → antelope → lion**, the grass holds 500,000 kJ. If 10% passes on at each step, how much energy reaches the **lions**?", "5,000 kJ",
     "Antelopes get $10\\%$ of 500,000 = 50,000 kJ. Lions get $10\\%$ of that = 5,000 kJ.",
     {"50,000 kJ": (Q(50000, "kJ"), "is the amount that reaches the antelopes"), "500 kJ": (Q(500, "kJ"), "takes one step too many"), "100,000 kJ": (Q(100000, "kJ"), "takes 20% once instead of 10% twice")}, Q(500000 // 100, "kJ"))
idea("hard", FC, """Study the food web.

- Grass is eaten by grasshoppers, mice and zebras.
- Grasshoppers are eaten by lizards.
- Lizards and mice are eaten by snakes.
- Snakes are eaten by hawks.

At which trophic levels do the **snakes** feed?""", "3 and 4",
     "Grass → mouse → **snake** puts the snake at level 3. Grass → grasshopper → lizard → **snake** puts it at level 4.",
     {"2 and 3": "is wrong because snakes do not eat grass-eaters at level 1", "4 only": "leaves out the path through the mice", "3 only": "leaves out the path through the lizards"}, "Pages 118-119")
idea("hard", FC, "In the food web of grass, zebras, mice, snakes and lions, **zebras and mice both eat grass**. If a disease kills most of the zebras, what is likely to happen to the mice?", "They increase because there is more grass",
     "The mice have less **competition** for food.",
     {"They decrease because there is less grass": "is wrong because fewer zebras leave more grass", "They die of the same disease at once": "is wrong because diseases do not always spread between species", "Nothing, because they are not in the same chain": "is wrong because both chains share the grass"}, "Page 119")
idea("hard", EN, "A **pyramid of biomass** for a lake in winter is wider at the top than at the bottom. How can few algae support a greater mass of animals?", "The algae reproduce very fast and are quickly replaced",
     "The pyramid shows the mass at **one moment**, not how much is made in a year.",
     {"The animals make their own food in winter": "is wrong because animals cannot make food", "The algae are larger than the animals": "is wrong because algae in lakes are tiny", "The animals give energy to the algae": "is wrong because energy flows from producers to consumers"}, "Page 122")
idea("hard", EN, "Why is a pyramid of **biomass** often more useful than a pyramid of numbers?", "It takes the size of the organisms into account",
     "In a pyramid of numbers, a grass plant and a mango tree each count as **one**.",
     {"It is easier to measure": "is wrong because the organisms must be weighed or dried", "It shows the energy lost at each level": "is shown by a pyramid of energy", "It leaves out the producers": "is wrong because producers form the first level"}, "Pages 120-122")

paper.write(sys.argv[1])
