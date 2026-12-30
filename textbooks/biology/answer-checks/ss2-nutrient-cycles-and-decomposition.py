r"""SS2 Nutrient cycles and decomposition questions (Modern Biology, Chapter 3, pages 50-51 and Chapter 6, pages 126-131).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss2-nutrient-cycles-and-decomposition.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Ecological Management")
calc, idea = paper.calc, paper.idea

CW, NC, DC = "Carbon and water cycles", "Nitrogen cycle", "Decomposition"

# ======================= EASY =======================
idea("easy", CW, "Which process **removes** carbon dioxide from the air?", "Photosynthesis",
     "Green plants use **carbon dioxide** to make sugar.",
     {"Respiration": "adds carbon dioxide to the air", "Burning of wood": "adds carbon dioxide to the air", "Decay": "adds carbon dioxide to the air"}, "Page 126")
idea("easy", CW, "In the water cycle, water changes from liquid to **vapour** by", "evaporation",
     "The **sun** supplies the heat for this.",
     {"condensation": "changes vapour back to liquid", "precipitation": "is the falling of rain, hail or snow", "filtration": "separates solids from liquids"}, "Pages 127 and 129")
idea("easy", NC, "About what fraction of the air is **nitrogen**?", "Four-fifths",
     "**Nitrogen** makes up about 78% of the air, but most plants cannot use it as a gas.",
     {"One-fifth": "is about the fraction of oxygen", "One-half": "is too small", "One-tenth": "is far too small"}, "Page 50")
idea("easy", NC, "Which bacteria live in the **root nodules** of legumes?", "*Rhizobium*",
     "They change nitrogen gas into compounds the plant can use. This is **nitrogen fixation**.",
     {"*Nitrobacter*": "changes nitrites to nitrates in the soil", "*Nitrosomonas*": "changes ammonia to nitrites in the soil", "*Azotobacter*": "fixes nitrogen but lives free in the soil"}, "Page 50")
idea("easy", DC, "Which organisms bring about **decay**?", "Bacteria and fungi",
     "They feed on dead matter and return **minerals** to the soil.",
     {"Green plants": "make food by photosynthesis", "Lions and hyenas": "eat flesh but do not cause decay", "Grasshoppers": "eat green leaves"}, "Page 129")
idea("easy", NC, "In which form do most plants take up **nitrogen** from the soil?", "Nitrates",
     "**Nitrates** dissolve in soil water and enter the root hairs.",
     {"Nitrogen gas": "cannot be used directly by most plants", "Proteins": "are too large to be absorbed", "Urine": "must first be changed by bacteria"}, "Pages 50-51")
idea("easy", CW, "Which of these is a **fossil fuel**?", "Coal",
     "**Coal** was formed from plants that were buried millions of years ago.",
     {"Firewood": "comes from trees that lived recently", "Charcoal": "is made by heating wood", "Cow dung": "is animal waste"}, "Page 126")
idea("easy", DC, "Which gas with the smell of **rotten eggs** may come from decaying meat or eggs?", "Hydrogen sulphide",
     "It turns paper dipped in lead ethanoate solution **black**.",
     {"Oxygen": "has no smell", "Carbon dioxide": "has no smell", "Nitrogen": "has no smell"}, "Page 131")

# ======================= MEDIUM =======================
idea("medium", CW, "How does carbon in a **leaf** become part of a goat?", "The goat eats, digests and absorbs it",
     "The carbon is in the **food substances** of the leaf.",
     {"The goat breathes it in from the leaf": "is wrong because animals do not get their carbon by breathing in", "It moves through the soil to the goat": "is wrong because the goat gets it by eating", "Bacteria put it into the goat's blood": "is not how it gets in"}, "Page 126")
idea("medium", CW, "Which human activities have **raised** the level of carbon dioxide in the air?", "Burning fuels and cutting down forests",
     "Burning adds the gas, and fewer trees remove **less** of it.",
     {"Planting trees and cycling to work": "help to lower it", "Making compost and planting legumes": "are not the main causes", "Drilling wells and building dams": "are not the main causes"}, "Page 128")
idea("medium", CW, "What is the **greenhouse effect**?", "Gases in the air trap heat near the Earth",
     "**Carbon dioxide** and methane let sunlight in but slow down the loss of heat.",
     {"Green plants turn the air green": "is not true", "Glass houses take heat from the soil": "is not the meaning", "The ozone layer lets in more cold air": "is wrong because the ozone layer absorbs ultraviolet rays"}, "Page 128")
idea("medium", NC, "How does **lightning** add nitrogen compounds to the soil?", "It makes nitrogen and oxygen combine, and rain washes the product down",
     "The **oxides of nitrogen** dissolve in rain and form nitrates in the soil.",
     {"It kills bacteria so that proteins are set free": "is not how it works", "It changes nitrates into nitrogen gas in the soil": "is the work of denitrifying bacteria", "It burns the roots of legumes and opens the nodules": "is not how it works"}, "Page 50")
idea("medium", NC, "Which bacteria **reduce** soil fertility by changing nitrates to nitrogen gas?", "Denitrifying bacteria",
     "They are most active in **waterlogged** soil, where there is little oxygen.",
     {"Nitrifying bacteria": "make nitrates", "Nitrogen-fixing bacteria": "add nitrogen compounds", "Putrefying bacteria": "break proteins down to ammonia"}, "Page 51")
idea("medium", NC, "The change of **ammonia to nitrites and then to nitrates** is called", "nitrification",
     "***Nitrosomonas*** does the first step and ***Nitrobacter*** the second.",
     {"denitrification": "changes nitrates to nitrogen gas", "nitrogen fixation": "changes nitrogen gas to compounds", "putrefaction": "is the breakdown of dead matter to give ammonia"}, "Page 51")
idea("medium", CW, "By which process do **plants** return a large amount of water vapour to the air?", "Transpiration",
     "This is why the air over a **forest** is moist.",
     {"Photosynthesis": "uses water", "Translocation": "moves food inside the plant", "Germination": "uses water"}, "Page 129")
idea("medium", DC, "Which conditions make dead leaves decay **fastest**?", "Warm, moist and airy",
     "Decomposers need **warmth, water and oxygen** to work quickly.",
     {"Cold, moist and airless": "slows decay", "Hot, dry and airy": "is too dry", "Cold, dry and airless": "is the slowest"}, "Pages 129-131; WAEC syllabus, Section C")
idea("medium", DC, "Two vacuum flasks hold boiled beans. The beans in one were also rinsed in **bleach**. After four days, only the other flask is warm. Why?", "Decomposers in it respire and give out heat",
     "**Bleach** killed the microbes in the first flask.",
     {"Boiled beans go on respiring": "is wrong because boiling killed the beans", "Bleach absorbs heat from the air": "is not the reason", "The flask makes its own heat": "is wrong because a flask only keeps heat in"}, "Page 131")
idea("medium", NC, "Why does the nitrogen in **animal urine** become useful to plants?", "Soil bacteria change it to nitrates",
     "Urea is first changed to **ammonia** and then to nitrates.",
     {"Plants drink the urine directly": "is wrong because urea must first be broken down", "It turns to nitrogen gas in the leaves": "is wrong because plants cannot do this", "It is already a protein": "is wrong because urea is not a protein"}, "Page 51")
idea("medium", CW, "Where does most of the energy that drives the **water cycle** come from?", "The sun",
     "It heats seas, lakes and land so that water **evaporates**.",
     {"The wind": "is itself caused by the sun's heat", "The moon": "causes tides, not evaporation", "Plants": "release water vapour but do not supply the energy"}, "Page 129")

# ======================= HARD =======================
idea("hard", NC, """The steps show part of the nitrogen cycle.

**Plant protein → animal protein → P → nitrites → Q → plant protein**

What are P and Q?""", "P is ammonia, Q is nitrates",
     "Decay turns protein into **ammonia**. Nitrification then gives nitrites and finally **nitrates**, which plants absorb.",
     {"P is nitrates, Q is ammonia": "is the wrong way round", "P is nitrogen gas, Q is urea": "is wrong because nitrites are not made straight from nitrogen gas", "P is starch, Q is ammonia": "is wrong because starch has no nitrogen"}, "Pages 50-51")
idea("hard", NC, "A farmer finds that crops grow poorly in a field that is **often flooded**, even after adding nitrates. What is the best explanation?", "Denitrifying bacteria use up the nitrates where oxygen is lacking",
     "Draining the field lets **air** into the soil and slows these bacteria down.",
     {"*Rhizobium* removes the nitrates from the soil": "is wrong because it adds nitrogen compounds", "Nitrates cannot dissolve in water": "is wrong because they dissolve easily", "Flooding makes too much oxygen in the soil": "is wrong because water pushes the air out"}, "Page 51")
idea("hard", CW, "If all **decomposers** died, what would finally happen to green plants?", "They would run short of carbon dioxide and minerals",
     "Carbon and minerals would stay **locked up** in dead bodies.",
     {"They would grow faster with no decay": "is wrong because they need recycled minerals", "They would get energy from dead bodies": "is wrong because green plants do not feed this way", "They would have no light": "is wrong because light comes from the sun"}, "Pages 126 and 129-130")
idea("hard", CW, "Carbon in **coal** may stay out of the air for millions of years, but carbon in grass returns in a year or two. What makes the difference?", "The coal plants were buried before they could decay",
     "Burning coal quickly **releases** carbon that was stored slowly.",
     {"Coal contains no carbon": "is wrong because it is mostly carbon", "Grass does not contain any carbon": "is wrong because all living things do", "Coal plants did not photosynthesise": "is wrong because they were green plants"}, "Page 126")
idea("hard", DC, "Leaves in fine-mesh bags (which keep out animals) decay **more slowly** than leaves in coarse-mesh bags. What does this show?", "Small animals such as earthworms speed up decay",
     "They break the leaves into pieces, which gives microbes a **larger surface** to work on.",
     {"Microbes cannot enter fine mesh": "is wrong because microbes are far smaller than the holes", "Decay needs large animals only": "is wrong because the leaves in the fine mesh still decay", "Light is needed for decay": "is wrong because decay goes on in the dark"}, "Page 130")
idea("hard", NC, "Why does growing and **harvesting** maize every year lower the nitrogen in the soil, while a natural forest keeps its nitrogen?", "The nitrogen leaves the farm in the crop",
     "In a forest, dead leaves and animals **decay on the spot** and return it.",
     {"Forest trees do not need nitrogen": "is wrong because all plants need it", "Maize changes nitrogen into carbon": "is not possible", "Forest soil has no denitrifying bacteria": "is not the reason"}, "Pages 50-51, 66 and 128")
calc("hard", CW, "The level of carbon dioxide in the air rose from **280** to **420** parts per million. What is the percentage increase?", "50%",
     "Increase = $420 - 280 = 140$. Percentage = $\\dfrac{140}{280} \\times 100 = 50\\%$.",
     {"33.3%": (Q(F(140, 420) * 100, "%"), "divides by the new level"), "140%": (Q(140, "%"), "gives the increase in parts per million"), "150%": (Q(F(420, 280) * 100, "%"), "gives the new level as a percentage of the old")}, Q(F(420 - 280, 280) * 100, "%"), rounded=True)

paper.write(sys.argv[1])
