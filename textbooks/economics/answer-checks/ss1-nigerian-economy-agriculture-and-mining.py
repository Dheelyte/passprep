r"""SS1 The Nigerian economy, agriculture and mining questions (Essential Economics, Chapters 13 to 15, pages 154-167).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss1-nigerian-economy-agriculture-and-mining.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Agriculture")
calc, idea = paper.calc, paper.idea

SE, TY, IM, MK, MI = "Structure of the Nigerian economy", "Types and systems of agriculture", "Importance of agriculture", "Marketing of agricultural products", "Natural Resources / Mining and minerals"

# ======================= EASY =======================
idea("easy", TY, "Farming done mainly to **feed the farmer's own family** is called", "subsistence farming",
     "It is also called **peasant** farming.",
     {"commercial farming": "is done mainly for sale", "plantation farming": "grows one cash crop on a large area for sale", "state farming": "is large-scale farming by the government"}, "Page 159")
idea("easy", TY, "Which of these is a **cash crop** grown mainly for export?", "Cocoa",
     "**Cocoa, rubber and cotton** are sold to earn income.",
     {"Yam": "is grown mainly as food", "Cassava": "is grown mainly as food", "Maize": "is grown mainly as food"}, "Page 158")
idea("easy", SE, "Which of these belongs to the **primary** sector of the Nigerian economy?", "Fishing",
     "The primary sector takes goods straight from **nature**.",
     {"Banking": "is a service in the tertiary sector", "Car assembly": "is manufacturing, in the secondary sector", "Teaching": "is a service in the tertiary sector"}, "Pages 156-157")
idea("easy", SE, "Before crude oil, the **mainstay** of Nigeria's economy was", "agriculture",
     "Groundnuts, cocoa and palm produce were the main **exports**.",
     {"tourism": "has never been the main earner", "steel making": "has always been small", "banking": "served trade but was not the mainstay"}, "Page 154")
idea("easy", MI, "The main raw material used for making **cement** is", "limestone",
     "It is quarried at places such as **Ewekoro** in Ogun State.",
     {"coal": "is a fuel", "tin": "is used for coating metal containers", "gold": "is used for jewellery"}, "Page 165")
idea("easy", MI, "The city of **Enugu** grew because of the mining of", "coal",
     "Coal was found there in **1909**.",
     {"tin": "is linked with Jos", "petroleum": "is found in the Niger Delta", "gold": "is not mined around Enugu"}, "Pages 164 and 166")
idea("easy", MI, "**Tin and columbite** are mined around", "Jos",
     "Jos is in **Plateau** State.",
     {"Warri": "is known for petroleum", "Enugu": "is known for coal", "Lagos": "is a commercial centre, not a mining town"}, "Page 164")
idea("easy", IM, "Agriculture supplies the **textile industry** with", "cotton",
     "Cotton fibre is spun into yarn and **woven** into cloth.",
     {"cocoa": "goes to makers of beverages", "palm oil": "goes to makers of soap and food", "rubber": "goes to makers of tyres and shoes"}, "Page 161")

# ======================= MEDIUM =======================
idea("medium", TY, "Which is a feature of **commercial** farming?", "Use of machines on a large area of land",
     "It needs a lot of **capital**, and the output is for sale.",
     {"Use of family labour on a small plot": "is a feature of subsistence farming", "Little or nothing left over for sale": "is a feature of subsistence farming", "Use of only hoes and cutlasses": "is a feature of subsistence farming"}, "Pages 159-160")
idea("medium", TY, "A company grows **only oil palm** on 5,000 hectares for export. This system is", "plantation farming",
     "Growing one crop on a large area is called **monoculture**.",
     {"mixed farming": "combines crops and animals", "subsistence farming": "is done on small plots for the family", "shifting cultivation": "moves from one plot to another as soil loses fertility"}, "Page 159")
idea("medium", IM, "How does agriculture earn **foreign exchange** for Nigeria?", "Through the export of crops such as cocoa",
     "Foreign buyers pay in **foreign currency**.",
     {"Through the sale of yams in local markets": "brings in naira only", "Through the importation of rice": "spends foreign exchange", "Through the payment of farm workers' wages": "is a cost within the country"}, "Pages 161-162")
idea("medium", IM, "When farmers buy hoes, fertilisers and tractors, agriculture is providing", "a market for industrial goods",
     "Industry and agriculture **depend on each other**.",
     {"raw materials for factories": "is what farmers do when they sell crops to factories", "foreign exchange": "comes from exports", "food for city workers": "is a different contribution"}, "Page 162")
idea("medium", MK, "Why do the prices of tomatoes **fall sharply** at harvest time?", "Supply is high and tomatoes cannot be stored for long",
     "Good **storage and processing** would steady the price.",
     {"Farmers grow very few tomatoes in that season": "would raise the price", "Buyers have stopped eating tomatoes": "is unlikely and is not the cause", "The government forbids their sale": "is false"}, "Pages 158-162")
idea("medium", MK, "Which would best help farmers in **remote villages** to sell their crops?", "Better feeder roads",
     "Good **roads** cut transport costs and stop crops from spoiling on the way.",
     {"Higher taxes on farm produce": "would discourage farmers", "Fewer markets in the towns": "would make selling harder", "A ban on storage facilities": "would increase waste"}, "Page 158")
idea("medium", MI, "**Quarrying** is the method used to obtain", "limestone",
     "The rock is **blasted** with explosives and carried away in trucks.",
     {"petroleum": "is obtained by drilling", "natural gas": "is obtained by drilling", "deep coal": "is obtained by underground mining"}, "Page 165")
idea("medium", MI, "Which is a **harmful effect** of mining on the area where it is done?", "Farmland and rivers are polluted",
     "**Oil spills** in the Niger Delta have damaged farming and fishing.",
     {"Jobs are created for the people": "is a benefit", "The government earns more revenue": "is a benefit", "New roads are built": "is a benefit"}, "Pages 165-166")
idea("medium", SE, "Which best describes Nigeria's **exports**?", "They depend heavily on crude oil",
     "A fall in the world price of oil therefore **reduces** government revenue.",
     {"They are mainly cars and machines": "is false, since these are mostly imported", "They are equally shared among all industries": "is false, since oil dominates", "They are made up only of farm crops": "was closer to the truth before oil"}, "Page 154")
idea("medium", SE, "What does it mean to **diversify** the Nigerian economy?", "To develop many sectors, not only oil",
     "Farming, manufacturing and **services** would reduce the risk of depending on one product.",
     {"To sell more crude oil each year": "increases dependence on oil", "To stop trading with other countries": "is isolation, not diversification", "To move the capital to another city": "has nothing to do with sectors"}, "Page 154")
idea("medium", MI, "Why are **iron ore and coal** important to a country's industries?", "They are used to make steel",
     "Steel is needed for **machines, vehicles and buildings**.",
     {"They are used to make cement and paint": "describes limestone and other materials", "They are used as food for livestock": "is false", "They are used to make textiles": "is false, since textiles need fibres"}, "Page 164")

# ======================= HARD =======================
calc("hard", SE, "In a year, a country's output was ₦20 trillion: agriculture ₦5 trillion, industry ₦4 trillion and services the rest. What **percentage** came from services?", "55%",
     "Services = 20 − 5 − 4 = ₦11 trillion: $\\dfrac{11}{20} \\times 100 =$ **55%**.",
     {"11%": (11, "is the value in trillions of naira, not the percentage"), "45%": (F(9, 20) * 100, "is the share of agriculture and industry"), "25%": (F(5, 20) * 100, "is the share of agriculture")}, F(20 - 5 - 4, 20) * 100)
idea("hard", SE, "In many developing countries, agriculture employs a **large share** of workers but gives a much smaller share of output. What does this suggest?", "Output per farm worker is low",
     "Simple tools and small plots keep **productivity** low.",
     {"Farm workers are the most productive workers": "is the opposite of what the figures show", "Farm produce is not counted in output": "is false, since it is counted", "Factories employ more people than farms": "contradicts the facts given"}, "Pages 158-160")
calc("hard", TY, "A farmer gets 1.5 tonnes of maize from each hectare using simple tools. With improved seed and fertiliser, the yield is 4 tonnes a hectare. How much **extra** maize would a 6-hectare farm produce?", "15 tonnes",
     "Extra yield = 4 − 1.5 = 2.5 tonnes a hectare, and 2.5 × 6 = **15 tonnes**.",
     {"24 tonnes": (24, "is the total new output"), "9 tonnes": (9, "is the old output"), "2.5 tonnes": (F(5, 2), "is the extra yield from one hectare")}, (4 - F(3, 2)) * 6)
idea("hard", MI, "A town depends entirely on one mine. What is likely to happen when the mineral is **used up**?", "Jobs are lost and people move away",
     "Minerals are **non-renewable**, so other industries should be developed in good time.",
     {"The mineral grows back within a few years": "is false, since minerals do not grow back", "The town's income rises sharply": "is wrong because its main source of income is gone", "More miners come to settle there": "is wrong because there is no mining work"}, "Pages 165-166")
idea("hard", IM, "If farm output per worker **rises**, how can this help industry to grow?", "Some workers can leave farming for factories",
     "Fewer farmers can then feed the nation, and their **higher incomes** buy factory goods.",
     {"Fewer raw materials reach the factories": "is wrong because output has risen", "Farmers have less money to spend on goods": "is wrong because their incomes rise", "Food has to be imported at a higher cost": "is wrong because there is more local food"}, "Pages 161-162")
idea("hard", MK, "A middleman buys yams at harvest, stores them for four months and sells at a higher price. What **useful service** has the middleman provided?", "Making yams available when they are scarce",
     "Storage adds **time utility** to the goods.",
     {"Growing more yams for the farmer": "is false, since the middleman does not farm", "Making yams cheaper at harvest time": "is wrong because buying more tends to hold the price up", "Changing the yams into a new product": "is the work of a processor"}, "Pages 158-162")
idea("hard", MI, "Why does Nigeria gain more by **refining** crude oil at home than by exporting all of it crude?", "Refining adds value and creates jobs",
     "Exporting crude and importing petrol means **paying other countries** for the refining.",
     {"Crude oil is worth more than petrol made from it": "is the reverse of the truth", "Refined products need no transport": "is false", "Refining makes the oil wells last for ever": "is false, since oil is non-renewable"}, "Pages 164-166")

paper.write(sys.argv[1])
