r"""SS3 Trade restrictions and Nigeria's external trade questions (Essential Economics, Chapter 44, pages 432-447).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss3-trade-restrictions-and-nigerias-trade.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("International Trade")
calc, idea = paper.calc, paper.idea

TR, NT = "Trade restrictions", "Nigeria's external trade"

# ======================= EASY =======================
idea("easy", TR, "A **tax on imported goods** is called", "a tariff",
     "It is also called an **import duty**.",
     {"a quota": "is a limit on quantity", "an embargo": "is a complete ban", "a subsidy": "is a payment to producers"}, "Page 436")
idea("easy", TR, "A limit on the **quantity** of a good that may be imported is", "an import quota",
     "Once the limit is reached, **no more** may come in.",
     {"an import duty": "is a tax", "an embargo": "is a complete ban", "a bank draft": "is a means of payment"}, "Page 437")
idea("easy", TR, "A **complete ban** on trade in a good or with a country is", "an embargo",
     "It may be used for **political** reasons or for safety.",
     {"a tariff": "is a tax", "a quota": "allows a limited amount", "a rebate": "is the return of part of a payment"}, "Page 437")
idea("easy", TR, "Trade between countries **without tariffs or quotas** is called", "free trade",
     "It allows countries to **specialise** fully.",
     {"protectionism": "is the use of trade barriers", "dumping": "is selling abroad below cost or below the home price", "smuggling": "is illegal trade"}, "Page 442")
idea("easy", TR, "A **newly started** industry that needs protection from strong foreign rivals is called", "an infant industry",
     "Protection gives it time to **grow** and lower its costs.",
     {"a heavy industry": "makes bulky goods", "a primary industry": "extracts raw materials", "a cottage industry": "is craft work done at home"}, "Page 442")
idea("easy", NT, "Which product has been Nigeria's **main export** since the 1970s?", "Crude oil",
     "Before then, **cocoa, groundnuts and palm oil** led.",
     {"Rice": "is an import", "Cars": "are an import", "Computers": "are an import"}, "Page 445")
idea("easy", NT, "Which of these is mostly an **import** of Nigeria?", "Machinery",
     "Nigeria buys many **manufactured** goods from abroad.",
     {"Cocoa beans": "are an export", "Sesame seeds": "are an export", "Crude oil": "is an export"}, "Page 445")
idea("easy", NT, "Before independence, Nigeria's **main trading partner** was", "Britain",
     "Britain was the **colonial** ruler.",
     {"China": "became a leading partner much later", "Brazil": "was not the main partner", "India": "became a leading partner much later"}, "Page 445")

# ======================= MEDIUM =======================
idea("medium", TR, "Which is a reason for placing a **tariff** on imported textiles?", "To help local textile mills to sell more",
     "Imported cloth becomes **dearer** than before.",
     {"To make imported textiles cheaper": "is the opposite", "To close down local textile mills": "is the opposite", "To increase the quantity imported": "is the opposite"}, "Pages 436-437")
idea("medium", TR, "Who usually **loses** most when a tariff is placed on imported rice?", "People who buy rice",
     "They pay a **higher** price.",
     {"Local rice farmers": "gain, because rivals' rice is dearer", "The government": "gains revenue", "Owners of local rice mills": "gain, because more local rice is sold"}, "Page 437")
idea("medium", TR, "How does a **quota** differ from a **tariff**?", "A quota limits the quantity, and a tariff raises the price",
     "A tariff also brings **revenue** to the government.",
     {"A quota raises tax revenue, and a tariff does not": "reverses the two", "A quota is for exports, and a tariff is for services": "is false", "A quota bans all imports, and a tariff allows a fixed number": "is false"}, "Page 437")
idea("medium", TR, "The government reduces the amount of **foreign currency** that importers may buy. This is", "foreign exchange control",
     "Without dollars, importers **cannot pay** foreign suppliers.",
     {"an export subsidy": "helps exporters with their costs", "a protective tariff": "is a tax on imports", "free trade": "is trade without barriers"}, "Page 437")
idea("medium", TR, "Which measure **encourages exports**?", "Tax relief for firms that sell abroad",
     "It is one form of **export promotion**.",
     {"A high export duty": "makes exports dearer", "A ban on selling food abroad": "reduces exports", "A shortage of port facilities": "delays exports"}, "Pages 440-441")
idea("medium", TR, "Country A raises its tariff on goods from country B. Country B then does the same to country A. This is", "retaliation",
     "It can grow into a **trade war**, in which both sides lose.",
     {"specialisation": "is concentrating on some products", "integration": "is the joining of markets", "devaluation": "is a cut in the value of a currency"}, "Pages 436-437")
idea("medium", TR, "Why may a government **ban the import of some drugs**, even in a country that favours free trade?", "To protect people's health",
     "In Nigeria, **NAFDAC** controls the import of drugs.",
     {"To raise revenue from duties": "is wrong because a ban brings no duty", "To give buyers a wider choice": "is wrong because a ban reduces choice", "To help foreign drug makers": "is the opposite"}, "Page 437")
idea("medium", NT, "Why do West African countries trade **little with one another**?", "Many of them produce similar goods",
     "Poor **roads and railways** between them also make trade costly.",
     {"They all speak the same language": "is false", "They all use the same currency": "is false", "They have no borders with one another": "is false"}, "Page 441")
idea("medium", NT, "Nigeria exports raw cocoa beans and imports **chocolate**. How could it earn more from cocoa?", "By processing the beans at home",
     "Processing **adds value** and creates jobs.",
     {"By burning part of the crop each year": "is waste", "By exporting beans at a lower price": "brings less for each tonne", "By buying more chocolate from abroad": "spends foreign exchange"}, "Pages 440-442")
idea("medium", NT, "What is **smuggling**?", "Moving goods across a border illegally",
     "The government loses **duties**, and local industries suffer.",
     {"Selling goods below cost abroad": "is dumping", "Sending imported goods on to another country": "is entrepôt trade", "Storing goods until prices rise": "is hoarding"}, "Pages 432-437")
calc("medium", TR, "A trader imports goods worth **₦2,400,000** and pays import duty at **20%** of the value. What is the total cost of the goods **with duty**?", "₦2,880,000",
     "Duty = ₦480,000, and 2,400,000 + 480,000 = **₦2,880,000**.",
     {"₦480,000": (480000, "is the duty alone"), "₦1,920,000": (1920000, "subtracts the duty"), "₦2,420,000": (2420000, "adds ₦20,000 instead of 20%")}, 2400000 * F(120, 100))

# ======================= HARD =======================
calc("hard", TR, "At the world price, a country buys **500,000** pairs of shoes a year, of which **200,000** are made at home. After a tariff of **₦1,500** a pair, it buys **420,000** pairs, of which **280,000** are made at home. How much **revenue** does the tariff bring in?", "₦210 million",
     "Imports = 420,000 − 280,000 = 140,000 pairs, and 140,000 × 1,500 = **₦210 million**.",
     {"₦630 million": (630, "taxes all the shoes bought, including those made at home"), "₦450 million": (450, "uses the imports before the tariff"), "₦420 million": (420, "taxes the shoes made at home")}, F((420000 - 280000) * 1500, 10 ** 6))
calc("hard", TR, "An imported radio costs **₦12,000** before duty, and a local one costs **₦15,000**. What is the lowest **rate of import duty** that makes the imported radio as dear as the local one?", "25%",
     "The gap is ₦3,000, and $\\dfrac{3\\,000}{12\\,000} \\times 100 =$ **25%**.",
     {"20%": (20, "divides by the price of the local radio"), "30%": (30, "treats ₦3,000 as 30%"), "80%": (80, "divides one price by the other")}, F(15000 - 12000, 12000) * 100)
idea("hard", TR, "Why do many economists say that protection for an infant industry should be **temporary**?", "Without a time limit, the industry may never become efficient",
     "Consumers would then keep paying high prices for **poor goods**.",
     {"Without protection, foreign goods would never be sold": "is false", "The industry becomes too efficient after a short time": "is not a problem", "Tariffs bring in no revenue in the first year": "is false"}, "Page 437")
idea("hard", TR, "Local car makers use **imported steel**. What is the likely effect on them of a high tariff on steel?", "Their costs rise and they sell fewer cars",
     "Protection for one industry can **harm** another that uses its product.",
     {"Their costs fall and they sell more cars": "is the opposite", "They are not affected, because the tariff is on steel": "ignores the fact that steel is their raw material", "They gain, because foreign cars also become dearer": "is wrong because the tariff is not on cars"}, "Page 437")
idea("hard", TR, "Demand for imported wheat is **very inelastic**. A tariff on wheat would mainly", "raise revenue and bread prices",
     "Imports would **hardly fall**, because buyers have few substitutes.",
     {"stop wheat imports completely": "is wrong because buyers respond little", "lower the price of bread": "is the opposite", "bring in no revenue at all": "is wrong because imports continue"}, "Pages 436-437")
idea("hard", NT, "The world price of oil falls by 40%. Which is the most likely effect on **Nigeria's trade**?", "Lower export earnings and less foreign exchange for imports",
     "This is the danger of depending on **one** main export.",
     {"Higher export earnings and more foreign exchange for imports": "is the opposite", "No change, because oil is an invisible export": "is wrong because oil is a visible export", "Higher demand for the naira on the foreign exchange market": "is wrong because buyers of oil need less"}, "Pages 442 and 445")
idea("hard", NT, "The **African Continental Free Trade Area** opens a market of over a billion people to Nigerian firms. Which firms will gain most?", "Those with low costs and goods of good quality",
     "Open markets bring new buyers but also **new competitors**.",
     {"Those that can survive only with high tariffs": "will face stronger competition", "Those that refuse to sell outside Nigeria": "will miss the new buyers", "Those that produce nothing but sell licences": "is not what the area is for"}, "Pages 442-444")

paper.write(sys.argv[1])
