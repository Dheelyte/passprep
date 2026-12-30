r"""SS2 Location of industry and industrialisation questions (Essential Economics, Chapter 30, pages 318-330).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss2-industry-and-industrialisation.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Industrialisation")
calc, idea = paper.calc, paper.idea

LO, ST = "Location and localisation of industry", "Strategies and problems of industrialisation"

# ======================= EASY =======================
idea("easy", LO, "The **concentration** of many firms of the same industry in one area is called", "localisation of industry",
     "For example, many car parts dealers and makers are found in **Nnewi**.",
     {"nationalisation": "is the taking over of firms by the government", "privatisation": "is the sale of government firms to private owners", "specialisation": "is concentrating on one task or product"}, "Page 321")
idea("easy", LO, "The **choice of a place** in which to set up a factory is called", "location of industry",
     "Firms choose the place where costs are **lowest** or sales are highest.",
     {"division of labour": "is the splitting of work into stages", "scale of production": "is the size of output", "terms of trade": "compare export and import prices"}, "Page 319")
idea("easy", LO, "A cement factory is best sited near", "limestone deposits",
     "Limestone is **heavy** and loses weight when it is made into cement.",
     {"a cocoa farm": "supplies nothing used in cement", "a fishing port": "supplies nothing used in cement", "a university": "is not needed for making cement"}, "Page 319")
idea("easy", ST, "The change of an economy from one based on **farming to one based on manufacturing** is", "industrialisation",
     "It creates jobs and **adds value** to raw materials.",
     {"urban planning": "is the planning of towns", "population growth": "is an increase in the number of people", "deforestation": "is the clearing of forests"}, "Page 323")
idea("easy", ST, "A **newly set up** industry that cannot yet compete with foreign firms is", "an infant industry",
     "Governments often **protect** such industries for a time.",
     {"a declining industry": "is one whose sales are falling", "a primary industry": "takes goods from nature", "an extractive industry": "takes minerals from the ground"}, "Page 326")
idea("easy", LO, "A large area with roads, power and water, **set aside for factories**, is", "an industrial estate",
     "Examples are found in **Ikeja** and Trans-Amadi.",
     {"a residential estate": "is set aside for houses", "a farm settlement": "is set aside for farming", "a game reserve": "is set aside for wild animals"}, "Page 318")
idea("easy", ST, "Producing at home goods that were **formerly imported** is called", "import substitution",
     "It saves **foreign exchange**.",
     {"export promotion": "encourages sales to other countries", "trade liberalisation": "is the removal of trade barriers", "dumping": "is selling abroad below the home price or cost"}, "Page 327")
idea("easy", ST, "Which of these **slows** industrial growth in Nigeria?", "Unsteady power supply",
     "Factories spend heavily on **generators**.",
     {"A large population": "gives industries workers and customers", "Plentiful raw materials": "help industries to grow", "Long coastlines and ports": "help trade"}, "Page 325")

# ======================= MEDIUM =======================
idea("medium", LO, "Why is a **bakery** usually located close to its customers?", "Bread is perishable and bulky",
     "It is a **market-oriented** industry.",
     {"Flour is found only in towns": "is false", "Bakeries need a deep harbour": "is false", "Bread weighs less than the flour used": "is not the reason"}, "Page 319")
idea("medium", LO, "An industry whose raw material **loses much weight** in processing is best located near", "the source of the raw material",
     "This avoids paying to carry **waste**.",
     {"the largest city": "would mean carrying the waste over a long distance", "the national border": "has no special advantage", "the head office of a bank": "has little to do with transport costs"}, "Pages 319 and 321")
idea("medium", LO, "Firms in the same area share trained workers, repair shops and good roads. These benefits are", "external economies",
     "They come from **outside** the firm, from the growth of the industry.",
     {"internal economies": "come from the growth of the firm itself", "external diseconomies": "are extra costs, such as traffic jams", "fixed costs": "are costs that do not change with output"}, "Page 322")
idea("medium", LO, "Which is a **disadvantage** of localisation of industry?", "Many people lose jobs if the industry fails",
     "**Congestion and pollution** are other problems.",
     {"Skilled workers gather in the area": "is an advantage", "Firms can share research centres": "is an advantage", "Suppliers of parts set up nearby": "is an advantage"}, "Page 323")
idea("medium", LO, "Why might the government set up an industry in a **poor rural area**, even if costs are higher there?", "To spread development and jobs more evenly",
     "It can also slow down **rural-urban migration**.",
     {"To make the highest possible profit": "is wrong because costs are higher there", "To increase congestion in the cities": "is the opposite of the aim", "To keep raw materials from being used": "is not an aim"}, "Page 321")
idea("medium", ST, "How does a **tax holiday** encourage industrialisation?", "New firms keep their profits for some years",
     "They can **reinvest** the money and grow.",
     {"Workers do not go to work on some days": "misreads the word \"holiday\"", "Firms pay tax twice in the first year": "is the opposite", "Imports become free of duty for ever": "is not what the term means"}, "Pages 325-326")
idea("medium", ST, "Which policy would **protect** a young textile industry from cheap foreign cloth?", "A high import duty on cloth",
     "It makes foreign cloth **dearer** at home.",
     {"A subsidy on imported cloth": "would make foreign cloth cheaper", "A tax on local cloth": "would hurt the local industry", "The removal of import quotas": "would let in more foreign cloth"}, "Page 326")
idea("medium", ST, "How does industrialisation **help agriculture**?", "It supplies tools and buys farm produce",
     "Factories make **fertilisers and tractors** and use cotton, cocoa and grain.",
     {"It takes away the market for farm goods": "is the opposite of what happens", "It makes fertilisers impossible to obtain": "is false", "It forces all farmers to leave their land": "is false"}, "Page 324")
idea("medium", ST, "Which is an example of **export promotion**?", "Tax relief for firms that sell abroad",
     "**Trade fairs** and export loans also help.",
     {"A ban on the sale of goods to other countries": "would stop exports", "A high tax on exported goods": "would discourage exports", "A quota on imported cars": "limits imports, not exports"}, "Page 327")
idea("medium", ST, "Low incomes in West Africa hold back industry because they mean", "a small market for factory goods",
     "Firms then cannot enjoy **economies of scale**.",
     {"too many skilled managers": "is not a result of low incomes", "too much saving for investment": "is wrong because poor people save little", "high demand for costly goods": "is wrong because poor people cannot afford them"}, "Page 325")
idea("medium", ST, "The Nigerian Enterprises Promotion Decree of **1972** aimed to", "increase Nigerian ownership of businesses",
     "This policy was called **indigenisation**.",
     {"sell all Nigerian firms to foreigners": "is the opposite of its aim", "end private ownership of firms": "is false, since it favoured private Nigerians", "ban the export of crude oil": "is false"}, "Page 326")

# ======================= HARD =======================
calc("hard", LO, "A factory uses 10 tonnes of ore to make 4 tonnes of metal. Carrying **either** costs ₦2,000 a tonne for each 100 km. The mine is **300 km** from the market. How much is saved on each batch by siting the factory **at the mine** and not at the market?", "₦36,000",
     "Moving ore: 10 × 2,000 × 3 = ₦60,000. Moving metal: 4 × 2,000 × 3 = ₦24,000. Saving = **₦36,000**.",
     {"₦60,000": (60000, "is the cost of moving the ore"), "₦24,000": (24000, "is the cost of moving the metal"), "₦12,000": (12000, "is the saving for only 100 km")}, (10 - 4) * 2000 * 3)
idea("hard", LO, "A government persuades a car maker to build in a region with **no suppliers, bad roads and few skilled workers**. What is the greatest danger?", "High costs may make the firm fail without subsidies",
     "**Political** reasons for location can conflict with economic ones.",
     {"The region will become too rich": "is not a danger", "The cars will be sold too cheaply": "is unlikely when costs are high", "The firm will use up all the skilled workers in the country": "is unlikely"}, "Pages 320-321")
idea("hard", ST, "What is the strongest argument **against** protecting an industry for a very long time?", "Without competition, it may stay inefficient",
     "Consumers go on paying **high prices** for poor goods.",
     {"It will employ too many skilled workers": "is not a strong argument against protection", "It will become efficient too quickly": "is not a problem", "Imports will become too cheap": "is wrong because protection makes imports dearer"}, "Page 326")
idea("hard", ST, "An import-substitution factory assembles radios but **imports all the parts**. Why may the country save little foreign exchange?", "Money still leaves the country to pay for parts",
     "Using **local raw materials** would save more.",
     {"Radios can no longer be sold at home": "is false", "Workers in the factory are paid in naira": "does not use foreign exchange", "The factory exports all its radios": "would earn foreign exchange"}, "Pages 327-328")
idea("hard", LO, "Modern roads, phones and electricity grids have made many industries **\"footloose\"**. What does this mean?", "They can be sited in many different places",
     "They are no longer tied to a **coalfield** or a mine.",
     {"They make only shoes and sandals": "misreads the word", "They must move to a new site every year": "is false", "They can be sited only near a mine": "is the opposite"}, "Pages 319-321")
idea("hard", ST, "A country can use its savings to build either one **capital-intensive** steel plant or 500 small **labour-intensive** workshops. If unemployment is its main problem, which is better, and why?", "The workshops, since they need more workers for the same capital",
     "The choice of **technique** depends on which resource is plentiful.",
     {"The steel plant, since machines employ more people than workshops": "is false, since machines replace workers", "The steel plant, since it needs no capital": "is false", "Neither, since industry cannot provide jobs": "is false"}, "Pages 319-320 and 327")
idea("hard", LO, "An industrial town grows so large that traffic delays **raise every firm's costs**. This is an example of", "external diseconomies of scale",
     "The extra cost comes from the growth of the **area**, not of one firm.",
     {"internal economies of scale": "are savings from a firm's own growth", "external economies of scale": "are savings from the growth of an industry", "diminishing marginal utility": "is about consumers"}, "Page 323")

paper.write(sys.argv[1])
