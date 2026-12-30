r"""SS1 The ecosystem and population studies questions (Modern Biology, Chapter 5, pages 88-102).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss1-ecosystem-and-population-studies.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Basic Ecological Concepts")
calc, idea = paper.calc, paper.idea

CE, PS = "Components of the ecosystem", "Population studies"

# ======================= EASY =======================
idea("easy", CE, "What is **ecology**?", "The study of living things and their surroundings",
     "Ecology looks at how organisms affect **one another** and how they are affected by their environment.",
     {"The study of plants only": "is botany", "The study of cells": "is cytology", "The study of inheritance": "is genetics"}, "Page 88")
idea("easy", CE, "The place where an organism naturally **lives** is its", "habitat",
     "For example, a pond is the **habitat** of a tilapia fish.",
     {"niche": "is the part the organism plays in its surroundings", "population": "is a group of organisms of the same kind", "biome": "is a very large natural area with one main type of vegetation"}, "Page 88")
idea("easy", CE, "All the **tilapia** living in one pond make up a", "population",
     "A **population** is made up of organisms of the same species living in one place.",
     {"community": "includes all the different species in the pond", "biosphere": "is every part of the Earth where life is found", "ecosystem": "includes the non-living parts of the pond too"}, "Page 89")
idea("easy", CE, "Which of these is a **non-living** (abiotic) part of an ecosystem?", "Light",
     "**Abiotic** parts include light, water, air, temperature and soil minerals.",
     {"Grass": "is living", "Bacteria": "are living", "Earthworm": "is living"}, "Page 91")
idea("easy", CE, "Which organisms are the **producers** in an ecosystem?", "Green plants",
     "**Producers** make food from simple substances, using the energy of sunlight.",
     {"Lions": "are consumers", "Mushrooms": "are decomposers", "Vultures": "are consumers that feed on dead animals"}, "Page 91")
idea("easy", PS, "Which piece of equipment is a **square frame** thrown on the ground to sample plants?", "Quadrat",
     "The plants inside the **quadrat** are identified and counted.",
     {"Pooter": "is used to suck up small insects", "Plankton net": "is used to collect tiny organisms from water", "Rain gauge": "measures rainfall"}, "Page 97")
idea("easy", PS, "Which instrument is used to catch **small insects** from tree bark or leaf litter?", "Pooter",
     "You suck through one tube, and the insect is drawn into the bottle of the **pooter** through the other.",
     {"Quadrat": "is used to sample plants", "Secchi disc": "is used to compare how cloudy water is", "Barometer": "measures air pressure"}, "Page 98")
idea("easy", PS, "What is a collection of **dried, pressed and labelled plants** called?", "Herbarium",
     "The plants are pressed between sheets of absorbent paper and mounted on **stiff paper**.",
     {"Aquarium": "is a tank for keeping water animals and plants", "Vivarium": "is a container for keeping land animals", "Wormery": "is a container for keeping earthworms"}, "Page 99")

# ======================= MEDIUM =======================
idea("medium", CE, "What is the order of these levels from the **smallest to the largest**?", "Population, community, ecosystem, biosphere",
     "Populations form a **community**. A community and its non-living surroundings form an ecosystem. All ecosystems form the biosphere.",
     {"Community, population, biosphere, ecosystem": "is wrong because a community is made of populations", "Ecosystem, community, population, biosphere": "is wrong because an ecosystem is larger than a community", "Biosphere, ecosystem, community, population": "runs from the largest to the smallest"}, "Page 88")
idea("medium", CE, "Two insects live on the same plant. One eats the leaves and the other sucks sap from the stem. They have", "the same habitat but different niches",
     "A **niche** includes where an organism lives, what it eats and how it behaves.",
     {"the same niche but different habitats": "is wrong because they live on the same plant", "the same habitat and the same niche": "is wrong because they feed in different ways", "different habitats and different niches": "is wrong because they share one habitat"}, "Page 89")
idea("medium", CE, "Which is a complete **ecosystem**?", "A pond with its plants, animals, water and mud",
     "An ecosystem has both **living and non-living** parts.",
     {"All the frogs in a pond": "is a population", "All the plants and animals in a pond": "is a community, with no non-living part", "The water and mud of a pond": "is only the non-living part"}, "Page 91")
idea("medium", CE, "What do **decomposers** do in an ecosystem?", "Return minerals to the soil from dead matter",
     "Bacteria and fungi break down dead matter, so the **nutrients** can be used again by plants.",
     {"Make food using sunlight": "is done by producers", "Hunt and eat herbivores": "is done by predators", "Release oxygen into the air": "is done by green plants"}, "Page 91")
idea("medium", CE, "Which parts of the Earth make up the **biosphere**?", "All the parts of land, water and air where life exists",
     "Life is found in parts of the **lithosphere**, the hydrosphere and the atmosphere.",
     {"The oceans and seas only": "is wrong because life is also found on land and in air", "The air around the Earth only": "is the atmosphere", "The rocks deep inside the Earth": "is wrong because there is little or no life there"}, "Pages 89-90")
calc("medium", PS, "A quadrat was thrown 20 times. Guinea grass was found in **8** of the throws. What is the **percentage frequency** of guinea grass?", "40%",
     "Percentage frequency = $\\dfrac{8}{20} \\times 100 = 40\\%$.",
     {"8%": (Q(8, "%"), "gives the number of throws, not a percentage"), "250%": (Q(F(20, 8) * 100, "%"), "divides 20 by 8"), "60%": (Q(F(12, 20) * 100, "%"), "uses the throws that had no guinea grass")}, Q(F(8, 20) * 100, "%"))
calc("medium", PS, "In 10 throws of a 1 m² quadrat, a student counted 45 plants of one kind. What is the **density** of the plant, in plants per m²?", "4.5",
     "Average per quadrat = $45 \\div 10 = 4.5$. Each quadrat is 1 m², so the density is 4.5 plants per m².",
     {"45": (45, "forgets to divide by the number of throws"), "450": (45 * 10, "multiplies instead of dividing"), "35": (45 - 10, "subtracts the number of throws")}, F(45, 10))
idea("medium", PS, "Why should a quadrat be thrown **at random**?", "So that the sample is fair",
     "If you **choose** the spots, you may pick places with too many or too few plants.",
     {"So that the plants are not damaged": "is wrong because throwing does not protect the plants", "So that the work is finished quickly": "is not the reason", "So that every plant in the area is counted": "is wrong because a sample covers only part of the area"}, "Page 97")
idea("medium", PS, "Which method is best for studying how plant types **change from a river bank to dry land**?", "Line transect",
     "A tape is stretched across the area, and the plants touching it are recorded at **regular points**.",
     {"Sweep net": "is used to catch insects", "Capture and recapture": "is used for animals that move about", "Tullgren funnel": "is used to collect small soil animals"}, "Pages 97 and 99")
idea("medium", PS, "In a **Tullgren funnel**, soil is placed under a lighted bulb. Why do the small animals fall into the bottle below?", "They move away from the heat and light",
     "They crawl down through the wire gauze to escape the **heat, dryness and light**.",
     {"They are attracted by the bulb": "is wrong because they move the other way", "They are pulled down by the alcohol": "is wrong because the alcohol only kills and preserves them", "They are washed down by water": "is wrong because no water is poured in"}, "Pages 99-100")
idea("medium", PS, "Which change would make a population of rats in a village **increase**?", "More births and less death",
     "A population also grows when more animals **move in** than move out.",
     {"More cats and snakes": "would increase the number of deaths", "Less food in the houses": "would cause deaths or make rats leave", "Rats moving to another village": "would lower the number"}, "Page 96")

# ======================= HARD =======================
calc("hard", PS, "Students caught, marked and released **40** grasshoppers. Next day they caught **50**, and **10** of these were marked. What is the best estimate of the population?", "200",
     "Population = $\\dfrac{\\text{first catch} \\times \\text{second catch}}{\\text{marked in second catch}} = \\dfrac{40 \\times 50}{10} = 200$.",
     {"90": (40 + 50, "adds the two catches"), "80": (40 + 50 - 10, "adds the catches and takes away the marked ones"), "2,000": (40 * 50, "forgets to divide by the number of marked ones")}, 40 * 50 // 10)
calc("hard", PS, "The density of tridax on a field is **3 plants per m²**. The field measures 20 m by 50 m. About how many tridax plants are there?", "3,000",
     "Area = $20 \\times 50 = 1000$ m². Population = density × area = $3 \\times 1000 = 3000$.",
     {"1,000": (1000, "gives the area, not the number of plants"), "210": (3 * 70, "adds the length and width instead of multiplying"), "333": (1000 // 3, "divides the area by the density")}, 3 * 20 * 50)
idea("hard", PS, "In the capture-recapture method, which event would make the estimate **too high**?", "The marks rub off some of the animals",
     "Fewer marked animals are then counted in the second catch. Dividing by a **smaller** number gives a larger answer.",
     {"The marked animals are easier to catch again": "would make the estimate too low", "The marked animals mix well with the others": "is what the method needs", "No animals enter or leave the area": "is what the method needs"}, "Page 99")
idea("hard", PS, "Plants of one species are found in **thick groups** with bare spaces between them. Which reason best explains this pattern?", "They spread by runners or suckers",
     "New plants stay near the parent. This is a **clumped** distribution, which is very common in nature.",
     {"Each plant makes chemicals that stop others from growing near it": "would space the plants evenly", "The soil is the same everywhere and seeds fall by chance": "would give a random pattern", "The plants were set in rows by a farmer": "would space the plants evenly"}, "Page 96")
idea("hard", CE, "A sealed glass jar with water plants, snails and bacteria can stay alive for months in the light. What must **enter** the jar for this to continue?", "Energy",
     "Substances are **used again and again** inside the jar, but energy is lost as heat and must be replaced by light.",
     {"Oxygen": "is made by the plants in the jar", "Carbon dioxide": "is made by the snails and bacteria", "Minerals": "are set free again by the bacteria"}, "Page 91")
idea("hard", CE, "Why can many species live together in **one habitat** without driving each other out?", "They occupy different niches",
     "They use different **food, space or feeding times**, so there is less competition.",
     {"They all eat the same food": "would increase competition", "They never meet each other": "is wrong because they share the habitat", "They all belong to one population": "is wrong because a population has only one species"}, "Page 89")
idea("hard", PS, "A student wants to compare the number of **snails** in two gardens. Which plan is the fairest?", "Use the same quadrat, the same number of throws and the same time of day",
     "Only the **garden** should differ. Snails are more active when it is damp and cool, so the time matters.",
     {"Use a larger quadrat in the bigger garden": "is wrong because the counts could not be compared directly", "Search one garden in the morning and one at noon": "is wrong because the snails may be hiding at noon", "Search only the wettest part of each garden": "is wrong because the sample would not show the whole garden"}, "Pages 97-100")

paper.write(sys.argv[1])
