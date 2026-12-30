r"""SS1 Terrestrial habitats and the biomes of Nigeria questions (Modern Biology, Chapters 5 and 17, pages 91-95 and 352-363).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss1-terrestrial-habitats-and-biomes.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Habitats")
calc, idea = paper.calc, paper.idea

TH, BN = "Terrestrial habitats", "Biomes of Nigeria"

# ======================= EASY =======================
idea("easy", TH, "Which of these is a **terrestrial** habitat?", "Grassland",
     "**Terrestrial** means on land.",
     {"Lagoon": "is a water habitat", "River": "is a water habitat", "Ocean": "is a water habitat"}, "Page 352")
idea("easy", TH, "Which habitat has very **little rain** and few plants?", "Desert",
     "A **desert** usually gets less than 250 mm of rain in a year.",
     {"Rain forest": "gets heavy rain", "Mangrove swamp": "is wet all year", "Guinea savanna": "gets a fair amount of rain and has many plants"}, "Page 361")
idea("easy", BN, "Which vegetation is found where rainfall is **heavy all through the year**?", "Tropical rain forest",
     "The trees are tall, and most are **evergreen**.",
     {"Sahel savanna": "is found in a very dry area", "Sudan savanna": "is found in a dry area", "Desert": "has very little rain"}, "Page 92")
idea("easy", BN, "Which biome covers the **largest** part of Nigeria?", "Savanna",
     "**Savanna** is tropical grassland with scattered trees.",
     {"Mangrove swamp": "is a narrow strip along the coast", "Rain forest": "covers only part of the south", "Mountain forest": "is found only in a few high places"}, "Page 93")
idea("easy", TH, "Plants that grow on the branches of trees without **taking food** from them are called", "epiphytes",
     "Many ferns and orchids are **epiphytes**. They use the tree only to get nearer the light.",
     {"parasites": "take food from the tree", "saprophytes": "feed on dead matter", "decomposers": "break down dead matter"}, "Page 353")
idea("easy", TH, "What does **arboreal** mean?", "Living in trees",
     "Monkeys and tree frogs are **arboreal** animals.",
     {"Living in water": "is the meaning of aquatic", "Living in burrows": "is the meaning of fossorial", "Active at night": "is the meaning of nocturnal"}, "Page 354")
idea("easy", TH, "Which plant stores **water** in its stem in the desert?", "Cactus",
     "The stem is thick and green, and the leaves are reduced to **spines**.",
     {"Water lily": "grows in ponds", "Banana": "grows in wet places", "Oil palm": "grows in wet, warm areas"}, "Page 362")
idea("easy", BN, "In which part of Nigeria is the **Sahel** savanna found?", "The far north-east",
     "It lies around **Lake Chad**, near the desert.",
     {"The Niger Delta": "has mangrove swamps", "The south-west coast": "has swamps and rain forest", "The Jos Plateau": "is high land in the middle of the country"}, "Page 93")

# ======================= MEDIUM =======================
idea("medium", BN, "Going from the **coast to the far north** of Nigeria, what is the order of the biomes?", "Mangrove swamp, rain forest, Guinea savanna, Sudan savanna, Sahel savanna",
     "**Rainfall** becomes less and less towards the north.",
     {"Rain forest, mangrove swamp, Sahel savanna, Sudan savanna, Guinea savanna": "is wrong because mangroves are at the coast and Guinea savanna comes next to the forest", "Mangrove swamp, Guinea savanna, rain forest, Sahel savanna, Sudan savanna": "is wrong because the rain forest comes before the savannas", "Sahel savanna, Sudan savanna, Guinea savanna, rain forest, mangrove swamp": "runs from north to south"}, "Pages 92-93")
idea("medium", BN, "Which statement describes the **Guinea savanna**?", "Tall grasses with many scattered trees",
     "It is the **wettest** of the three savanna belts.",
     {"Short grass in clumps with bare sand": "describes the Sahel", "Dense, tall trees with climbers": "describes the rain forest", "Trees with prop roots in salty mud": "describes the mangrove swamp"}, "Pages 93-94")
idea("medium", TH, "Why is there little **undergrowth** on the floor of a thick rain forest?", "Little light reaches the ground",
     "The leaves at the top form a closed **canopy**.",
     {"There is too little rain": "is wrong because the forest is very wet", "The ground is frozen": "is wrong because the forest is warm", "The soil has no water": "is wrong because the soil is moist"}, "Page 353")
idea("medium", TH, "What do **buttress roots** do for tall forest trees?", "Support the trunk",
     "They spread out like walls at the base of the tree, because many forest roots are **shallow**.",
     {"Store water for the dry season": "is not their work", "Absorb light": "is the work of the leaves", "Make seeds": "is the work of flowers"}, "Pages 353-354")
idea("medium", TH, "How do savanna **grasses** survive the bush fires of the dry season?", "They grow again from underground stems",
     "Others survive as **seeds** in the soil.",
     {"Their leaves do not burn": "is wrong because dry leaves burn easily", "They move to wetter places": "is wrong because plants cannot move away", "They store water in thick trunks": "is what the baobab does"}, "Page 358")
idea("medium", TH, "Which feature of many savanna **trees** protects them from fire?", "Thick bark",
     "The **bark** insulates the living tissues inside.",
     {"Large, thin leaves": "burn easily and lose much water", "Buttress roots": "support forest trees", "Bright flowers": "attract insects"}, "Page 358")
idea("medium", TH, "Why do many **desert animals** come out only at night?", "To avoid heat and save water",
     "In the day they stay in **burrows**, which are cooler and more humid.",
     {"To find more light": "is wrong because nights are dark", "Because plants grow only at night": "is not true", "To swim in the pools": "is wrong because deserts have few pools"}, "Page 363")
idea("medium", TH, "Which feature helps a **chameleon** to live in trees?", "Toes and a tail that can grip branches",
     "A tail that grips is called a **prehensile** tail.",
     {"Webbed feet": "help animals to swim or, in some frogs, to glide", "Heavy hooves": "are found in grassland animals", "A thick layer of fat": "is found in animals of cold places"}, "Pages 355-356")
idea("medium", TH, "Large herbivores of the savanna, such as zebras, live in **herds**. What is the main advantage?", "Protection from predators",
     "Many eyes and ears notice **danger** sooner, and it is harder for a lion to pick out one animal.",
     {"Less food for each animal": "would be a disadvantage", "Easier spread of disease": "is a disadvantage", "More heat from the sun": "is not an advantage"}, "Page 359")
idea("medium", TH, "What is the **main adaptation** of most land animals that water animals do not need?", "A covering that reduces water loss",
     "Examples are **scales, hair, feathers** and a hard cuticle.",
     {"Gills that take in dissolved oxygen": "are found in water animals", "A swim bladder for floating": "is found in bony fishes", "Fins for steering": "are found in fishes"}, "Pages 352 and 363")
idea("medium", BN, "Mountain vegetation in Nigeria, for example on the **Obudu and Mambilla plateaus**, differs from that of the lowlands nearby. Why?", "It is cooler at greater heights",
     "Low temperature favours **grasses** and small trees.",
     {"There is no rain on mountains": "is wrong because mountains often get much rain", "There is no soil at all": "is wrong because there is soil, though it may be thin", "The air has no carbon dioxide": "is wrong because carbon dioxide is still present"}, "Pages 91-92")

# ======================= HARD =======================
idea("hard", BN, "A town has **650 mm** of rain a year, all between June and September, short grass and scattered acacia trees. Which biome is it in?", "Sudan savanna",
     "**Kano** is an example. The dry season lasts seven to eight months.",
     {"Tropical rain forest": "needs heavy rain for most of the year", "Mangrove swamp": "is found on the wet coast", "Montane forest": "is found on high mountains"}, "Pages 92-93 and 106")
idea("hard", TH, "Many small desert plants flower and make seeds within **a few weeks** of rain. How does this help?", "They finish their life before the soil dries",
     "They pass the long dry time as **dormant seeds**, so they escape drought.",
     {"They store enough water for ten years": "is wrong because they have no water stores", "They grow roots that reach the sea": "is not possible", "They need no water to make seeds": "is wrong because all plants need water"}, "Page 362")
idea("hard", TH, "Some desert plants open their **stomata only at night**. What do they gain?", "They take in carbon dioxide and lose little water",
     "The gas is **stored** and used for photosynthesis by day, when the stomata are shut.",
     {"They photosynthesise in the dark": "is wrong because light is still needed", "They absorb oxygen for making starch": "is wrong because starch is made from carbon dioxide and water", "They take in water vapour through open roots": "makes no sense because stomata are on the green parts"}, "Page 362")
idea("hard", TH, "The **kangaroo rat and jerboa** can live on dry seeds without drinking. Where does their water come from?", "Mostly from respiration of the food they eat",
     "This is **metabolic water**. They also produce very little, very concentrated urine.",
     {"From sweat that they drink": "is wrong because they hardly sweat", "From the sand under their feet": "is wrong because the sand is dry", "From blood stored in the hump": "is wrong because these animals have no hump"}, "Page 363")
idea("hard", TH, "Many grazers, such as giraffe, zebra and warthog, share one area of savanna **without starving one another**. How?", "They eat different parts of the vegetation",
     "Giraffes take leaves high on trees, zebras take grass, and warthogs dig up **roots and bulbs**.",
     {"They feed only on different days of the year": "is wrong because they all feed every day", "They eat only animals in the dry season": "is wrong because they are herbivores", "They all move to the forest": "is wrong because they stay in the savanna"}, "Page 359")
idea("hard", BN, "Parts of the rain forest in southern Nigeria have turned to **grassland**. What is the most likely cause?", "Repeated clearing and burning for farms",
     "Young trees are killed by the **fires**, but grasses grow again. This is called derived savanna.",
     {"Too much rain in the area": "would favour forest, not grass", "Sea water covering the land": "would kill grass as well", "Natural death of all old trees": "is wrong because young trees normally replace them"}, "Pages 66 and 92; WAEC syllabus, Section A")
idea("hard", TH, "Leaves of many rain forest trees end in a long, pointed **drip tip**. What is it for?", "To let rainwater run off quickly",
     "A dry leaf surface is less likely to be covered by **mosses and fungi**, and it lets in more light.",
     {"To store water for the dry season": "is wrong because the tip holds no water", "To catch insects for food": "is wrong because these are not insect-eating plants", "To hold on to other trees": "is the work of tendrils in climbers"}, "Page 352")

paper.write(sys.argv[1])
