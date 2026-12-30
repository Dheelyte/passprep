r"""SS2 Conservation of natural resources questions (Modern Biology, Chapter 7, pages 156-161).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss2-conservation-of-natural-resources.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Ecological Management")
calc, idea = paper.calc, paper.idea

CN = "Conservation of natural resources"

# ======================= EASY =======================
idea("easy", CN, "What does **conservation** mean?", "The wise use and protection of natural resources",
     "It makes sure that something is left for **future** generations.",
     {"The using up of all resources quickly": "is the opposite", "The adding of waste to the air": "is pollution", "The study of living things": "is biology"}, "Page 156")
idea("easy", CN, "Which of these is a **renewable** resource?", "Forest",
     "New trees can be **planted** and will grow again.",
     {"Coal": "takes millions of years to form", "Crude oil": "takes millions of years to form", "Natural gas": "takes millions of years to form"}, "Pages 158-159")
idea("easy", CN, "Which is a well-known **game reserve** (national park) in Nigeria?", "Yankari",
     "**Yankari** is in Bauchi State. Elephants, baboons and antelopes live there.",
     {"Serengeti": "is in Tanzania", "Kruger": "is in South Africa", "Ngorongoro": "is in Tanzania"}, "Pages 157 and 161")
idea("easy", CN, "The planting of new trees where a forest has been **cut down** is called", "reafforestation",
     "It protects the soil and gives a new supply of **timber**.",
     {"deforestation": "is the cutting down of forests", "overgrazing": "is the feeding of too many animals on one area", "irrigation": "is the supply of water to crops"}, "Page 159")
idea("easy", CN, "Hunting animals **against the law** is called", "poaching",
     "**Poachers** kill elephants for ivory and other animals for meat or skins.",
     {"cropping": "is the growing or harvesting of crops", "culling": "is the controlled killing of extra animals by the authorities", "grazing": "is the eating of grass by animals"}, "Page 161")
idea("easy", CN, "A species that is in **danger of dying out** is said to be", "endangered",
     "If the last ones die, the species becomes **extinct**.",
     {"dominant": "means most common or most powerful in a community", "extinct": "means that none are left alive", "domesticated": "means kept and bred by people"}, "Page 161")
idea("easy", CN, "Which is a good way to conserve **water** at home?", "Turning off taps after use",
     "Leaking pipes should also be **repaired** quickly.",
     {"Washing cars with a running hose": "wastes water", "Pouring oil into the drain": "pollutes water", "Leaving taps dripping": "wastes water"}, "Pages 157 and 161")
idea("easy", CN, "Using old bottles, tins and paper to make **new products** is called", "recycling",
     "**Recycling** saves raw materials and energy, and reduces waste.",
     {"incineration": "is the burning of waste", "erosion": "is the wearing away of soil", "dumping": "is throwing waste away"}, "Pages 158-159")

# ======================= MEDIUM =======================
idea("medium", CN, "Why must **fossil fuels** be used carefully?", "They cannot be replaced once they are used up",
     "They are **non-renewable**: they take millions of years to form.",
     {"They are made fresh every rainy season": "is not true", "They are needed by plants to make food": "is not true", "They become stronger when stored longer": "is not the reason"}, "Page 158")
idea("medium", CN, "Which source of energy is **renewable** and causes little pollution?", "Sunlight",
     "**Solar panels** change it to electricity.",
     {"Diesel": "is a fossil fuel and gives off fumes", "Coal": "is a fossil fuel and gives off smoke", "Petrol": "is a fossil fuel and gives off fumes"}, "Page 158")
idea("medium", CN, "How do **forests** protect the soil?", "Leaves break the force of rain and roots hold the soil",
     "When the trees are removed, the **topsoil** is soon washed away.",
     {"Trees use up all the minerals": "would harm the soil", "Trees stop rain from ever reaching the soil": "is wrong because rain still drips and flows down", "Leaves make the soil harder than rock": "is not true"}, "Page 159")
idea("medium", CN, "Which practice helps to conserve **fish** in a lake?", "Using nets with large holes",
     "Young fish can **escape** through the holes and grow up to breed.",
     {"Using nets with very small holes": "catches the young fish too", "Using dynamite": "kills everything around", "Pouring in poison": "kills all water life"}, "Pages 157 and 161; WAEC syllabus, Section A")
idea("medium", CN, "What is the main purpose of a **forest reserve**?", "To protect trees and the animals living there",
     "Cutting and hunting are controlled by **law**.",
     {"To provide land for new factories": "is the opposite of its purpose", "To allow farmers to burn bush freely": "is the opposite of its purpose", "To store cut timber for sale": "is the use of a timber yard"}, "Page 159")
idea("medium", CN, "Which human activity most often leads to the **loss of wild animals**?", "Destroying their habitats",
     "Without **food and shelter**, the animals die or move away.",
     {"Building zoos": "protects some animals", "Creating game reserves": "protects animals", "Making laws against poaching": "protects animals"}, "Page 161")
idea("medium", CN, "Why are the seeds of rare plants kept in a **seed bank**?", "So that the species can be grown again if it is lost",
     "The seeds may also carry useful **genes** for breeding new crops.",
     {"So that they can be sold as food": "is not the purpose", "So that they turn into new species": "is not the purpose", "So that birds can feed on them": "is not the purpose"}, "Page 161")
idea("medium", CN, "Which farming method helps to **conserve soil** on a slope?", "Making terraces",
     "**Terraces** slow down the flow of water, so less soil is carried away.",
     {"Ploughing straight down the slope": "makes channels for the water", "Burning the grass each year": "leaves the soil bare", "Keeping many goats on it": "removes the plant cover"}, "Page 160")
idea("medium", CN, "Which body in Nigeria is **not** run by the government but works for conservation?", "Nigerian Conservation Foundation (NCF)",
     "It is a **voluntary** organisation. It runs the Lekki Conservation Centre in Lagos.",
     {"Federal Ministry of Environment": "is part of the government", "State environmental protection agencies": "are set up by state governments", "National Park Service": "is a government body"}, "Page 157")
idea("medium", CN, "What is a likely effect of cutting down a large **forest**?", "Less rainfall and more floods",
     "Trees return **water vapour** to the air and let rainwater sink slowly into the soil.",
     {"More rainfall and deeper soil": "is the opposite", "More wild animals and birds": "is the opposite", "Cleaner air and cooler weather": "is the opposite"}, "Pages 159-160")
idea("medium", CN, "Which resource can be renewed only if it is **not used too fast**?", "Fish stocks",
     "Fish **breed** to replace those that are caught, but overfishing leaves too few to breed.",
     {"Tin ore": "cannot be renewed", "Petroleum": "cannot be renewed", "Limestone": "cannot be renewed in a useful time"}, "Pages 158 and 161")

# ======================= HARD =======================
idea("hard", CN, "A game reserve sometimes allows a **controlled number** of antelopes to be killed. How can this help conservation?", "It stops them from overgrazing their own habitat",
     "Without enough **predators**, the herd may eat all the plants and then starve.",
     {"It teaches the antelopes to run faster": "is not the reason", "It makes the antelopes extinct sooner": "would not be conservation", "It leaves more food for the poachers": "is not the reason"}, "Page 161")
calc("hard", CN, "A forest has 12,000 mature trees. **900** are cut each year and **600** new trees reach maturity each year. After how many years will the mature trees be finished?", "40",
     "Net loss = $900 - 600 = 300$ trees a year. Time = $12000 \\div 300 = 40$ years.",
     {"13": (F(12000, 900), "forgets the new trees"), "20": (F(12000, 600), "divides by the number of new trees"), "8": (F(12000, 1500), "adds the new trees to those cut")}, F(12000, 900 - 600), rounded=True)
idea("hard", CN, "Which plan makes the best **long-term** use of a forest?", "Cut only mature trees and replant each year",
     "The number of trees stays about the **same**, so timber can be taken for ever.",
     {"Cut all the trees now and replant in 50 years": "leaves the soil bare to be eroded", "Never enter the forest again": "protects it but gives people no use of it", "Cut the young trees and leave the old ones": "leaves nothing to replace the old trees"}, "Page 159")
idea("hard", CN, "Why is it often better to protect a whole **habitat** than to keep a few rare animals in a zoo?", "It protects all the species that depend on one another",
     "The animals also keep their **natural behaviour** and a wide variety of genes.",
     {"Zoo animals cannot breed at all": "is wrong because many do", "Habitats need no laws or guards": "is wrong because they must be protected", "Rare animals are not worth showing to people": "is not the reason"}, "Page 161")
idea("hard", CN, "Hydroelectric dams give **clean energy** but may still harm the environment. In what way?", "They flood land and block the movement of fish",
     "People and wildlife must also **move** when the lake fills.",
     {"They give off smoke and soot": "is wrong because no fuel is burnt", "They use up all the water in the river": "is wrong because the water flows on", "They make the rain acidic": "is wrong because they give off no sulphur (IV) oxide"}, "Page 158")
idea("hard", CN, "People living near a national park are given **jobs as guides** and a share of the money from visitors. How does this help wildlife?", "They gain more from living animals than from poaching",
     "Conservation works best when **local people** benefit from it.",
     {"They will move away from the park": "is wrong because the jobs keep them there", "They can now hunt without permission": "is not part of the plan", "The animals become used to being farmed": "is not the reason"}, "Page 161")
idea("hard", CN, "Why does making new cans from **scrap aluminium** help the environment in more than one way?", "It saves ore, uses less energy and reduces waste",
     "Getting aluminium from its **ore** needs a very large amount of electricity.",
     {"It uses more ore but gives stronger cans": "is wrong because no new ore is needed", "It adds aluminium to the soil for plants": "is not a benefit", "It makes aluminium a living resource": "is not possible"}, "Pages 158-159")

paper.write(sys.argv[1])
