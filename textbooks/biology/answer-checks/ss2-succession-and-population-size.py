r"""SS2 Ecological succession and population size questions (Modern Biology, Chapter 18, pages 366-373).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss2-succession-and-population-size.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Ecology of Populations")
calc, idea = paper.calc, paper.idea

SU, PS = "Ecological succession", "Population size and overcrowding"

# ======================= EASY =======================
idea("easy", SU, "What is **ecological succession**?", "The orderly change of one community to another over time",
     "It goes on until a **stable** community is formed.",
     {"The movement of animals from one country to another each year": "is migration", "The feeding of one animal on another": "is predation", "The passing of features from parents to their young": "is heredity"}, "Pages 366-367")
idea("easy", SU, "The first organisms to live in a **bare** place are called", "pioneers",
     "**Lichens** are often the pioneers on bare rock.",
     {"parasites": "live on or in other organisms", "predators": "hunt other animals", "consumers": "need other organisms as food and come later"}, "Page 366")
idea("easy", SU, "The final, stable community in a succession is the", "climax community",
     "It stays about the **same** unless something disturbs it.",
     {"pioneer community": "is the first community", "food chain": "shows what eats what", "ecological niche": "is the role of a species in its habitat"}, "Page 366")
idea("easy", PS, "What is **overcrowding**?", "Having too many organisms for the space and food",
     "It leads to **competition**, disease and death.",
     {"Having too few organisms to breed": "is the opposite situation", "Having many kinds of species in one place": "is high biodiversity", "Having too many plants in a garden shop": "is not the biological meaning"}, "Pages 368-370")
idea("easy", PS, "The movement of animals **into** an area to live there is called", "immigration",
     "**Im**migration means moving **in**.",
     {"emigration": "means moving out", "mortality": "is the death rate", "natality": "is the birth rate"}, "Page 369")
idea("easy", PS, "What does **natality** mean?", "Birth rate",
     "A high **natality** makes a population grow.",
     {"Death rate": "is mortality", "Growth rate of one plant": "is not about a population", "Rate of breathing": "is the ventilation rate"}, "Page 369")
idea("easy", PS, "Which of these can **reduce** the size of a population?", "Disease",
     "**Disease** spreads quickly where animals are crowded.",
     {"Plenty of food": "helps a population to grow", "Immigration": "adds to a population", "A high birth rate": "adds to a population"}, "Pages 369-370")
idea("easy", PS, "How do many **plants** avoid overcrowding?", "By spreading their seeds far away",
     "Wind, water and **animals** carry the seeds.",
     {"By walking to a new place": "is wrong because plants cannot walk", "By eating their seedlings": "is not possible", "By closing their stomata": "saves water but does not prevent crowding"}, "Page 370")

# ======================= MEDIUM =======================
idea("medium", SU, "Which is an example of **primary** succession?", "Lichens growing on newly cooled volcanic rock",
     "**Primary** succession starts where no community and no soil existed before.",
     {"Weeds growing on an abandoned farm": "is secondary succession, because soil is already there", "Grass growing again after a bush fire": "is secondary succession", "Shrubs growing where trees were felled": "is secondary succession"}, "Pages 367-368")
idea("medium", SU, "Why is **secondary** succession faster than primary succession?", "Soil and some seeds are already present",
     "It may take tens of years, while **primary** succession may take thousands.",
     {"There is always more rain": "is not the reason", "No animals can enter the area": "is not true", "Pioneer plants never die": "is not true"}, "Page 368")
idea("medium", SU, "A farm in southern Nigeria is **abandoned**. In what order will the plants appear?", "Annual weeds, perennial herbs, shrubs, trees",
     "Small, **fast-growing** plants come first. Trees take the longest.",
     {"Trees, shrubs, perennial herbs, annual weeds": "is the reverse order", "Shrubs, annual weeds, trees, perennial herbs": "is wrong because weeds come first", "Perennial herbs, trees, annual weeds, shrubs": "is wrong because weeds come first and trees last"}, "Page 368")
idea("medium", SU, "How do **lichens** prepare bare rock for other plants?", "They break up the rock and add humus",
     "In this way a thin layer of **soil** slowly forms.",
     {"They shade the rock from the rain": "is not how they help", "They bring seeds from the forest": "is done by wind and animals", "They cover the rock with salt": "is not true"}, "Page 366")
idea("medium", SU, "Which plant is the **pioneer** on the mud banks of a river mouth in the Niger Delta?", "Red mangrove",
     "Its **stilt roots** hold it in soft mud, and breathing roots take in air.",
     {"Oil palm": "needs firm soil without salt", "Cactus": "lives in dry places", "Guinea corn": "is a crop of the savanna"}, "Page 367")
idea("medium", PS, "The largest number of a species that a habitat can **support** is its", "carrying capacity",
     "Food, space and water set this **limit**.",
     {"population density": "is the number per unit area", "birth rate": "is the number of births per 1,000 in a year", "tolerance range": "is the range of conditions a species can stand"}, "Page 369")
idea("medium", PS, "Rats kept in a very **crowded** cage often", "fight and rear fewer young",
     "Crowding causes stress, which changes their **hormones** and behaviour.",
     {"grow larger and live longer": "is the opposite of what happens", "become quieter and share food": "is the opposite of what happens", "produce more young than before": "is wrong because the birth rate falls"}, "Page 370")
idea("medium", PS, "How does **territorial behaviour** in the male agama lizard prevent overcrowding?", "It keeps other males out of his area",
     "Each territory has enough **food** for those that live in it.",
     {"It makes him leave the area for ever": "is emigration", "It makes him eat his own young": "is not territorial behaviour", "It makes the females lay fewer eggs each day": "is not how it works"}, "Page 372")
idea("medium", PS, "Birds fly from Europe to Africa for the winter and **return** in spring. This is called", "migration",
     "**Migration** is a regular journey there and back.",
     {"emigration": "is a one-way movement out", "dispersal": "is the scattering of seeds or young", "hibernation": "is a long winter sleep"}, "Pages 370-371")
idea("medium", PS, "What is likely to happen first when **food runs short** in a population?", "Competition among members increases",
     "The weaker ones then **starve** or move away.",
     {"The birth rate rises quickly": "is wrong because it falls", "Every member gets less but none dies": "is wrong because the weak ones die", "The carrying capacity rises": "is wrong because it falls"}, "Page 372")
calc("medium", PS, "In a year, a village of **2,000** people had 60 births and 20 deaths. 15 people moved in and 5 moved out. What is the population at the **end** of the year?", "2,050",
     "Added: $60 + 15 = 75$. Lost: $20 + 5 = 25$. New population = $2000 + 75 - 25 = 2050$.",
     {"2,040": (2000 + 60 - 20, "forgets the people who moved"), "2,100": (2000 + 60 + 20 + 15 + 5, "adds the deaths and those who moved out"), "1,950": (2000 - 75 + 25, "takes away the gains and adds the losses")}, 2000 + 60 + 15 - 20 - 5)

# ======================= HARD =======================
idea("hard", SU, "A shallow pond slowly becomes dry land. Which order is correct?", "Plankton, pondweeds, reeds, shrubs, trees",
     "Dead remains and mud build up, so the water gets **shallower** at each stage.",
     {"Reeds, plankton, trees, pondweeds, shrubs": "is wrong because plankton comes first", "Trees, shrubs, reeds, pondweeds, plankton": "is the reverse order", "Pondweeds, trees, plankton, shrubs, reeds": "is wrong because trees come last"}, "Page 368")
idea("hard", SU, "Which change is seen as a succession moves towards its **climax**?", "The number of species and the depth of soil increase",
     "Food webs also become more **complex** and stable.",
     {"The number of species and the depth of soil decrease": "is the opposite", "The soil deepens but only one species is left": "is wrong because more species come in", "The soil disappears and only lichens remain": "describes a bare rock at the start"}, "Pages 366-368")
idea("hard", PS, """The table shows the number of yeast cells in a sugar solution.

| Time (h) | 0 | 4 | 8 | 12 | 16 | 20 |
|---|---|---|---|---|---|---|
| Cells (millions) | 1 | 5 | 40 | 90 | 100 | 100 |

What does the last part of the table show?""", "Growth has stopped because food is limited",
     "Wastes such as **alcohol** also build up. The population has reached its carrying capacity.",
     {"The cells are dividing at their fastest": "is wrong because this is between 8 and 12 hours", "Every cell has died": "is wrong because there are still 100 million", "New sugar has been added": "would make the number rise again"}, "Page 369")
idea("hard", PS, "Two species of ***Paramecium*** that eat the same food were kept in one tube. After some days only one was left. What does this show?", "Two species with the same needs cannot live together for long",
     "The one that uses the food **better** and breeds faster wins.",
     {"One species always eats the other": "is wrong because both fed on the same bacteria", "Both species need different foods": "is wrong because then both could live", "*Paramecium* cannot live in a test tube": "is wrong because one species did"}, "Pages 372-373")
idea("hard", PS, "In which species would you expect **most of the young to die** early?", "Toad",
     "It lays thousands of eggs and gives them no **parental care**.",
     {"Elephant": "has one calf at a time and guards it", "Human": "cares for the young for many years", "Goat": "has few young and feeds them milk"}, "Page 373")
calc("hard", PS, "A state has **7,000,000** people and an area of **43,000 km²**. About how many people live on each square kilometre?", "163",
     "Density = $7\\,000\\,000 \\div 43\\,000 \\approx 163$ people per km².",
     {"16": (F(700000, 43000), "drops a zero from the number of people"), "1,628": (F(70000000, 43000), "adds a zero to the number of people"), "301": (F(7 * 43), "multiplies 7 by 43")}, F(7000000, 43000), rounded=True)
idea("hard", PS, "Desert **locusts** normally live alone. When food runs short they crowd on the few green patches. What follows?", "Winged swarms form and fly off to new areas",
     "Crowding changes their **hormones**, colour and behaviour. The journey is one-way, so it is emigration.",
     {"They stop feeding and turn into pupae": "is wrong because locusts have no pupa", "They bury their food for later": "is not locust behaviour", "They begin to feed on other insects only": "is wrong because they feed on plants"}, "Page 371")

paper.write(sys.argv[1])
