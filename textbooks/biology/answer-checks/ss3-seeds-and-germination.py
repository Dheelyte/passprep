r"""SS3 Seeds and germination questions (Modern Biology, Chapter 23, pages 492-495 and 503-507).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss3-seeds-and-germination.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Growth and Development")
calc, idea = paper.calc, paper.idea

SG = "Seeds and germination"

# ======================= EASY =======================
idea("easy", SG, "What is **germination**?", "The growth of a seed into a seedling",
     "The young root, or **radicle**, usually comes out first.",
     {"The scattering of seeds": "is dispersal", "The transfer of pollen": "is pollination", "The falling of leaves": "is abscission"}, "Page 503")
idea("easy", SG, "Which set of conditions does a seed need to **germinate**?", "Water, oxygen and warmth",
     "Most seeds do **not** need light or soil to germinate.",
     {"Light, soil and manure": "are not needed for germination", "Water, light and salt": "is wrong because oxygen and warmth are missing", "Soil, wind and warmth": "is wrong because water and oxygen are missing"}, "Page 503")
idea("easy", SG, "The young **root** of a seed is called the", "radicle",
     "It grows **downwards** and takes in water.",
     {"plumule": "is the young shoot", "testa": "is the seed coat", "hilum": "is the scar on the seed"}, "Page 493")
idea("easy", SG, "The young **shoot** of a seed is called the", "plumule",
     "It grows **upwards** and forms the stem and leaves.",
     {"radicle": "is the young root", "cotyledon": "is the seed leaf", "micropyle": "is the tiny hole in the seed coat"}, "Page 493")
idea("easy", SG, "Which part of a **bean** seed stores food?", "Cotyledons",
     "A bean has two thick **cotyledons** (seed leaves).",
     {"Testa": "protects the seed", "Micropyle": "lets water in", "Radicle": "becomes the root"}, "Pages 493-494")
idea("easy", SG, "Which of these is a **monocotyledon**?", "Maize",
     "Its grain has only **one** seed leaf.",
     {"Bean": "has two seed leaves", "Groundnut": "has two seed leaves", "Mango": "has two seed leaves"}, "Pages 493 and 504")
idea("easy", SG, "What is the function of the **testa**?", "It protects the seed",
     "The **testa** is the tough outer coat.",
     {"It makes food for the seed": "is wrong because it is not green", "It grows into the root": "is what the radicle does", "It grows into the leaves": "is what the plumule does"}, "Page 494")
idea("easy", SG, "Which part of a flower develops into a **seed**?", "Ovule",
     "The **ovary** around it becomes the fruit.",
     {"Petal": "withers and falls off", "Sepal": "usually withers", "Style": "withers and leaves a scar"}, "Pages 493-494")

# ======================= MEDIUM =======================
idea("medium", SG, "In which type of germination are the cotyledons carried **above the soil**?", "Epigeal",
     "The **hypocotyl** grows fast and pushes them up, as in cowpea.",
     {"Hypogeal": "leaves the cotyledons below the soil, as in maize", "Dormant": "describes a seed that is resting", "Vegetative": "describes reproduction without seeds"}, "Pages 503-504")
idea("medium", SG, "Which seed shows **hypogeal** germination?", "Maize",
     "Its cotyledon stays **under** the soil.",
     {"Cowpea": "shows epigeal germination", "Castor oil": "shows epigeal germination", "Groundnut": "lifts its cotyledons to the soil surface or above"}, "Pages 503-504")
idea("medium", SG, "What is the role of **water** in germination?", "It softens the seed coat and starts the enzymes",
     "The enzymes then break stored food down to **soluble** substances.",
     {"It supplies the seed with energy": "is wrong because water contains no energy", "It keeps oxygen out of the seed": "would stop germination", "It provides the seed with protein": "is wrong because water contains no protein"}, "Page 503")
idea("medium", SG, "A living seed that does **not germinate** even when conditions are right is said to be", "dormant",
     "**Dormancy** helps seeds to survive dry or cold seasons.",
     {"dead": "is wrong because a dormant seed is alive", "epigeal": "is a type of germination", "etiolated": "describes a pale seedling grown in the dark"}, "Page 503")
idea("medium", SG, "What sheath protects the **plumule** of a maize seedling as it pushes through the soil?", "Coleoptile",
     "The **coleorhiza** protects the radicle in the same way.",
     {"Testa": "is the coat of the seed", "Scutellum": "is the single cotyledon", "Epidermis": "is the outer layer of cells of a plant"}, "Pages 493 and 504")
idea("medium", SG, "What happens to the **dry mass** of a bean seedling in the first few days in the dark?", "It falls, because food is used in respiration",
     "It rises only when green leaves start **photosynthesis**.",
     {"It rises, because it takes in water": "is wrong because dry mass leaves out water", "It rises, because it makes food": "is wrong because there is no light", "It stays the same, because it is resting": "is wrong because a germinating seed is very active"}, "Page 503")
idea("medium", SG, "In flowering plants, one male nucleus joins the egg. What does the **other** male nucleus join?", "The polar nuclei",
     "This forms the **endosperm**, a food store. The process is called double fertilisation.",
     {"Another egg": "is wrong because each embryo sac has one egg", "The tube nucleus": "breaks down when its work is done", "The testa": "is the seed coat"}, "Page 492")
idea("medium", SG, "Through which **opening** does the pollen tube usually enter the ovule?", "Micropyle",
     "Later the **micropyle** lets water into the seed.",
     {"Stoma": "is an opening in a leaf", "Lenticel": "is an opening in a woody stem", "Hilum": "is the scar where the seed was joined to the fruit"}, "Pages 492-494")
idea("medium", SG, "How can a **hard-coated** seed be made to germinate faster?", "By scratching the coat and soaking the seed",
     "**Water** can then enter easily.",
     {"By painting the coat with oil": "would keep water out", "By boiling the seed for an hour": "would kill it", "By keeping the seed in a dry tin": "would keep it dormant"}, "Page 503")
idea("medium", SG, "In which seed is the food stored mainly in the **endosperm**?", "Maize",
     "In beans, the food has moved into the **cotyledons**.",
     {"Cowpea": "stores food in its cotyledons", "Groundnut": "stores food in its cotyledons", "Mango": "stores food in its cotyledons"}, "Pages 493-494")
calc("medium", SG, "A farmer plants **250** maize grains and **215** germinate. What is the percentage germination?", "86%",
     "$\\dfrac{215}{250} \\times 100 = 86\\%$.",
     {"14%": (Q(F(35, 250) * 100, "%"), "gives the percentage that failed"), "35%": (Q(35, "%"), "uses the number that failed as a percentage"), "116%": (Q(F(250, 215) * 100, "%"), "divides the wrong way round")}, Q(F(215, 250) * 100, "%"), rounded=True)

# ======================= HARD =======================
idea("hard", SG, """Bean seeds were placed on cotton wool in four tubes.

| Tube | Cotton wool | Other condition |
|---|---|---|
| A | Dry | Warm, air present |
| B | Wet | Warm, air present |
| C | Wet | Kept in ice |
| D | Covered with boiled water and oil | Warm |

Which condition is missing in the **fourth** tube (D)?""", "Oxygen",
     "**Boiling** drives out the dissolved air, and the oil keeps fresh air from entering.",
     {"Water": "is wrong because the seeds are covered with it", "Warmth": "is wrong because the tube is kept warm", "Light": "is wrong because most seeds do not need it"}, "Page 507")
idea("hard", SG, "Germinating seeds in one flask and **boiled** seeds in another are left for two days. The first flask becomes warmer. What does this show?", "Living seeds release heat when they respire",
     "**Boiled** seeds are dead and do not respire.",
     {"Living seeds take heat from the air": "would make the flask cooler", "Boiled seeds make their own food": "is wrong because they are dead", "Boiled seeds need more oxygen": "is wrong because dead seeds use none"}, "Page 503; WAEC syllabus, Section B")
idea("hard", SG, "The seedlings of a bean grow through the soil with a **hooked** stem. What is the advantage?", "The delicate tip is not damaged by the soil",
     "The hook **straightens** when it reaches the light.",
     {"The roots can take in more water": "is not the effect of the hook", "The leaves can make food in the dark": "is not possible", "The seed coat is carried deeper": "is not the advantage"}, "Page 504")
idea("hard", SG, "Seeds planted **too deep** often fail to come up. Which is the best reason?", "Their food store runs out before they reach light",
     "They cannot make food until their **leaves** are in the light.",
     {"Deep soil contains no minerals": "is not the reason", "Deep soil is always too hot": "is not true", "Their roots grow upwards": "is wrong because roots grow down"}, "Pages 503-504")
idea("hard", SG, "Why is it useful to the species that some of its seeds are **dormant** for different lengths of time?", "A sudden dry spell does not kill all the seedlings",
     "Some seeds are still in the **soil** to try again later.",
     {"All the seeds then germinate on one day": "is the opposite", "The seeds grow larger while they wait": "is not true", "The parent plant can eat the seeds": "is not possible"}, "Page 503")
idea("hard", SG, "**Barley** grains with their embryos removed do not break down their starch when soaked, but whole grains do. What does this suggest?", "The embryo sends a signal that starts the enzymes",
     "The signal is a hormone, **gibberellin**.",
     {"The starch is all inside the embryo": "is wrong because it is in the endosperm", "The embryo changes water to starch": "is not possible", "Starch breaks down without enzymes": "is wrong because the grains without embryos did not break it down"}, "Pages 401 and 503")
idea("hard", SG, "The body cells of a plant have **20** chromosomes. How many are in the endosperm nucleus just after double fertilisation?", "30",
     "One male nucleus (10) joins two polar nuclei (10 + 10). The endosperm is **triploid**.",
     {"10": "is the number in the egg", "20": "is the number in the zygote", "40": "would need four sets"}, "Page 492")

paper.write(sys.argv[1])
