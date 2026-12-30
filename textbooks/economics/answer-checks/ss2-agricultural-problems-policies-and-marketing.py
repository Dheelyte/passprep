r"""SS2 Agricultural problems, policies and marketing questions (Essential Economics, Chapter 31, pages 331-340).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss2-agricultural-problems-policies-and-marketing.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Agriculture")
calc, idea = paper.calc, paper.idea

PO, MK = "Problems of agriculture and agricultural policies", "Marketing of agricultural products"

# ======================= EASY =======================
idea("easy", PO, "The way in which land is **owned and used** in a community is the", "land tenure system",
     "In many places, land belongs to the **family** and is split into small plots.",
     {"crop rotation system": "is the growing of different crops in turn", "marketing system": "is the way goods are sold", "price system": "is how prices guide production"}, "Page 331")
idea("easy", PO, "**Operation Feed the Nation** was set up in 1976 to", "increase food production",
     "It encouraged **every Nigerian** to grow food.",
     {"export crude oil": "has nothing to do with the programme", "build universities": "has nothing to do with the programme", "import more rice": "is the opposite of its aim"}, "Page 335")
idea("easy", PO, "Officers who take **new farming methods** to farmers in the villages are", "extension workers",
     "They link **research institutes** and farmers.",
     {"stockbrokers": "buy and sell shares", "customs officers": "collect duties at the borders", "wholesalers": "buy goods in bulk"}, "Page 334")
idea("easy", PO, "Watering crops by artificial means during the **dry season** is called", "irrigation",
     "**River Basin Development Authorities** were set up partly to provide it.",
     {"mechanisation": "is the use of machines", "afforestation": "is the planting of trees", "drainage": "is the removal of extra water"}, "Pages 333 and 336")
idea("easy", PO, "The **Green Revolution** programme in Nigeria was started in the time of President", "Shehu Shagari",
     "It ran in the Second Republic, from about **1980 to 1983**.",
     {"Goodluck Jonathan": "ruled from 2010 to 2015", "Umaru Yar'Adua": "ruled from 2007 to 2010", "Olusegun Obasanjo": "started Operation Feed the Nation as military head of state"}, "Page 336")
idea("easy", MK, "A government body that once bought **export crops from farmers** at fixed prices was the", "marketing board",
     "Nigeria's commodity boards were closed in **1986**.",
     {"stock exchange": "is a market for shares", "clearing house": "settles cheques between banks", "chamber of commerce": "is an association of business people"}, "Pages 336-337")
idea("easy", MK, "Which of these crops was handled by **marketing boards** in Nigeria?", "Groundnut",
     "Cocoa, cotton and **palm produce** were also handled.",
     {"Lettuce": "is a vegetable sold in local markets", "Watermelon": "is a fruit sold in local markets", "Pepper": "is sold mainly in local markets"}, "Pages 336-339")
idea("easy", PO, "Which of these is a **problem** of Nigerian agriculture?", "Lack of credit for farmers",
     "Without loans, farmers cannot buy good seeds and **machines**.",
     {"Too much rainfall in every state": "is false, since the far north is dry", "Too many tractors on farms": "is false, since there are too few", "Too few people who want food": "is false"}, "Page 331")

# ======================= MEDIUM =======================
idea("medium", PO, "What did the **Land Use Decree of 1978** do?", "It put land in each state under the governor's control",
     "The governor holds the land **in trust** for the people, which was meant to make land easier to get.",
     {"It gave all land in Nigeria to foreign companies": "is false", "It banned farming on family land": "is false", "It made the buying of food by the government compulsory": "is false"}, "Page 336")
idea("medium", PO, "The **Agricultural Credit Guarantee Scheme** encourages banks to lend to farmers by", "promising to repay part of any loan that fails",
     "The **risk** to the banks is reduced.",
     {"forcing farmers to open savings accounts": "is not how it works", "paying farmers not to borrow": "is the opposite of its aim", "closing banks that lend to traders": "is false"}, "Pages 333 and 336")
idea("medium", PO, "How did the **farm settlement scheme** try to help young school leavers?", "By training them and giving them land to farm",
     "It was started in the **Western Region** in 1959.",
     {"By giving them office jobs in Lagos": "is the opposite of its aim", "By sending them abroad to study law": "is false", "By paying them to stay out of farming": "is the opposite of its aim"}, "Page 335")
idea("medium", PO, "Small, scattered plots make farming less productive because", "tractors cannot be used well on them",
     "Large machines need **large fields**.",
     {"crops never grow on small plots": "is false", "small plots receive no rain": "is false", "farmers must pay more for seeds on them": "is not the main reason"}, "Page 331")
idea("medium", PO, "Which government action would raise **yields per hectare** most directly?", "Supplying improved seeds and fertiliser",
     "They increase the output of the **same land**.",
     {"Clearing more forest for farms": "adds land, not yield per hectare", "Building new markets in cities": "helps sales, not yields", "Banning the export of cocoa": "would discourage farmers"}, "Page 332")
idea("medium", PO, "The **Directorate of Food, Roads and Rural Infrastructure** (DFRRI) was set up mainly to", "improve life and farming in rural areas",
     "It built **feeder roads** and provided water and electricity.",
     {"build airports in state capitals": "is false", "manage Nigeria's foreign reserves": "is the work of the Central Bank", "train soldiers to defend the borders": "is false"}, "Page 335")
idea("medium", MK, "How did marketing boards try to **stabilise farmers' incomes**?", "By paying a fixed price through the season",
     "Farmers knew the price **before** the harvest, whatever happened in the world market.",
     {"By letting the price change every day": "is what they tried to avoid", "By paying only farmers who had other jobs": "is false", "By giving farmers shares in oil companies": "is false"}, "Page 337")
idea("medium", MK, "Why were marketing boards **criticised** by many farmers?", "They paid farmers much less than the world price",
     "The boards kept large **surpluses**, which governments used for other purposes.",
     {"They bought the crops at more than the world price": "would have pleased farmers", "They refused to buy any export crops": "is false", "They gave away farmers' crops free of charge": "is false"}, "Pages 337-338")
idea("medium", MK, "Under a **buffer stock** scheme, what does the agency do in a year of very good harvest?", "It buys and stores some of the crop",
     "This stops the price from **falling** too far. The stock is sold when harvests are poor.",
     {"It sells its stock to push prices down": "is what it does in a poor harvest", "It imports more of the crop": "would push the price even lower", "It destroys farmers' stores": "is false"}, "Pages 299 and 337")
idea("medium", MK, "How does **processing** cassava into garri help the farmer?", "Garri keeps longer and sells for more",
     "Processing adds **value** and reduces waste.",
     {"Garri spoils faster than cassava roots": "is false", "Garri is heavier to carry than cassava": "is false, since water is removed", "Garri cannot be sold in towns": "is false"}, "Pages 333 and 338")
idea("medium", PO, "Which programme, partly paid for by the **World Bank**, set up farm service centres and feeder roads from 1975?", "Agricultural Development Projects",
     "The ADPs took **inputs and advice** close to farmers.",
     {"Operation Feed the Nation": "was a national campaign started in 1976", "Peoples Bank": "gave small loans to the poor", "National Youth Service Corps": "posts graduates to other states"}, "Page 335")

# ======================= HARD =======================
calc("hard", MK, "The world price of cocoa is ₦900,000 a tonne. A marketing board pays farmers **₦600,000** and spends **₦120,000** a tonne on transport and storage. What **surplus** does it make on 50 tonnes?", "₦9,000,000",
     "Surplus a tonne = 900,000 − 600,000 − 120,000 = ₦180,000, and 180,000 × 50 = **₦9,000,000**.",
     {"₦15,000,000": (15000000, "leaves out transport and storage"), "₦180,000": (180000, "is the surplus on one tonne"), "₦45,000,000": (45000000, "is the total sales value")}, (900000 - 600000 - 120000) * 50)
calc("hard", MK, "In a good year, a farmer sells 200 bags of maize at **₦20,000**. In a poor year, the farmer sells 120 bags at **₦38,000**. By how much is the farmer's income **higher in the poor year**?", "₦560,000",
     "Good year: ₦4,000,000. Poor year: ₦4,560,000. Difference = **₦560,000**, because demand for maize is **inelastic**.",
     {"₦1,440,000": (1440000, "multiplies the fall of 80 bags by the rise of ₦18,000"), "₦4,560,000": (4560000, "is the income in the poor year"), "₦18,000": (18000, "is the rise in the price of a bag")}, 120 * 38000 - 200 * 20000)
idea("hard", MK, "Why do the prices of farm products **change more** from year to year than those of factory goods?", "Harvests vary with the weather, and demand and supply are inelastic",
     "A small change in output then causes a **large** change in price.",
     {"Farmers fix their prices at yearly meetings, and factories do not": "is false", "Factory goods are never affected by demand or by supply": "is false", "People buy food only in the years when it is very cheap": "is false"}, "Pages 332 and 337")
idea("hard", PO, "The government gives farmers **cheap fertiliser**, but much of it ends up with traders who sell it at the market price. Which problem of agricultural policy does this show?", "Poor supervision and corruption",
     "The **subsidy** does not reach the people it was meant for.",
     {"Too much fertiliser on farms": "is wrong because farmers did not get it", "A lack of demand for fertiliser": "is wrong because traders can sell it", "Farmers' dislike of cheap inputs": "is false"}, "Page 332")
idea("hard", PO, "Many Nigerian farm programmes ended when a **new government** came to power. What was the main effect on farmers?", "They could not plan for the long term",
     "**Inconsistent** policies waste money and discourage investment.",
     {"They received support without a break": "is the opposite of what happened", "They moved from food crops to oil drilling": "is false", "They no longer needed land or credit": "is false"}, "Page 332")
idea("hard", PO, "A young man inherits one-fifth of his father's land, and he in turn has **four children**. If this custom goes on, what is the likely result?", "Farms become too small to be worked profitably",
     "This is called land **fragmentation**.",
     {"Farms become larger in each generation": "is the opposite", "Land becomes more fertile when it is divided": "is false", "Machines become easier to use": "is wrong because plots get smaller"}, "Page 331")
idea("hard", MK, "After the marketing boards were **closed in 1986**, farmers could sell to any buyer. Which was a **disadvantage** of the change?", "There was no fixed price to protect them when world prices fell",
     "On the other hand, they gained when world prices were **high**.",
     {"They could no longer sell their crops to anyone": "is false", "They were forced to sell at a price fixed by the state": "describes the old system", "They received no share of high world prices": "is false, since they gained directly"}, "Pages 336-338")

paper.write(sys.argv[1])
