r"""SS2 Price controls and market equations questions (Essential Economics, Chapter 28, pages 298-304).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss2-price-controls-and-market-equations.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Price Determination")
calc, idea = paper.calc, paper.idea

PC, DE = "Price controls and rationing", "Demand and supply equations"

# ======================= EASY =======================
idea("easy", PC, "The **highest price** that sellers are allowed by law to charge is a", "maximum price",
     "It is also called a **price ceiling**.",
     {"minimum price": "is the lowest price allowed by law", "cost price": "is what the seller paid", "market price": "is set by demand and supply"}, "Page 299")
idea("easy", PC, "The **lowest price** allowed by law for a good or service is a", "minimum price",
     "It is also called a **price floor**.",
     {"maximum price": "is the highest price allowed by law", "discount price": "is a price reduced by the seller", "wholesale price": "is charged to retailers"}, "Page 299")
idea("easy", PC, "The main reason for fixing a **maximum price** for food is to", "protect consumers",
     "It is meant to keep food within the reach of **poor families**.",
     {"protect producers": "is the aim of a minimum price", "raise exports": "is not its aim", "increase farmers' incomes": "is an aim of a minimum price"}, "Page 299")
idea("easy", PC, "Sharing out a scarce good so that each family gets a **fixed amount** is called", "rationing",
     "**Coupons** may be used to show how much each family can buy.",
     {"hoarding": "is keeping goods back in order to sell them later at a higher price", "advertising": "is making goods known to the public", "smuggling": "is moving goods across borders against the law"}, "Page 299")
idea("easy", PC, "Selling goods secretly **above the legal maximum price** creates a", "black market",
     "It is also called a **parallel** market.",
     {"capital market": "is a market for long-term funds", "perfect market": "has many buyers and sellers and one price", "stock market": "is a market for shares"}, "Page 299")
idea("easy", PC, "Which of these is an example of a **minimum price**?", "The national minimum wage",
     "It is the lowest **price of labour** that the law allows.",
     {"A limit on house rents": "is a maximum price", "A limit on the price of petrol": "is a maximum price", "A limit on bus fares": "is a maximum price"}, "Page 299")
calc("easy", DE, "Supply is $Q = 5P - 10$. How many units are supplied at a price of **8**?", "30",
     "Q = 40 − 10 = **30**.",
     {"50": (50, "adds 10 instead of subtracting it"), "40": (40, "forgets to subtract 10"), "3": (3, "ignores the 5 and subtracts 5 from 8")}, 5 * 8 - 10)
idea("easy", DE, "In the demand equation $Q = 50 - 2P$, the **minus sign** shows that", "quantity demanded falls as price rises",
     "This is the **law of demand**.",
     {"quantity demanded rises as price rises": "would need a plus sign", "price can never be positive": "is false", "the good is sold at a loss": "has nothing to do with the sign"}, "Pages 300-301")

# ======================= MEDIUM =======================
idea("medium", PC, "To have any effect, a **maximum price** must be fixed", "below the equilibrium price",
     "If it were above, the market price would already be **allowed**.",
     {"above the equilibrium price": "would change nothing", "at the equilibrium price": "would change nothing", "at the highest price anyone would pay": "would change nothing"}, "Page 299")
idea("medium", PC, "What is the usual result of an effective **maximum price**?", "A shortage of the good",
     "At the low price, more is **demanded** and less is supplied.",
     {"A surplus of the good": "is the result of an effective minimum price", "A rise in the quantity supplied": "is wrong because a low price discourages sellers", "An end to all queues": "is wrong because shortages cause queues"}, "Page 299")
idea("medium", PC, "The government sets a **minimum price** for cocoa above equilibrium. What must it be ready to do?", "Buy the surplus cocoa",
     "Farmers will offer **more** than buyers want at that price.",
     {"Import more cocoa": "would make the surplus larger", "Ration cocoa among buyers": "is used when there is a shortage", "Stop farmers from selling": "would defeat the purpose"}, "Page 299")
calc("medium", PC, "Use the table.\n\n| Price (₦) | 100 | 200 | 300 | 400 |\n|---|---|---|---|---|\n| Quantity demanded | 700 | 600 | 500 | 400 |\n| Quantity supplied | 300 | 400 | 500 | 600 |\n\nThe government fixes a **maximum price of ₦200**. What is the shortage?", "200 units",
     "At ₦200, 600 are demanded and 400 are supplied: **200** short.",
     {"400 units": (400, "is the shortage at ₦100, or the quantity supplied"), "1,000 units": (1000, "adds demand and supply"), "600 units": (600, "is the quantity demanded")}, 600 - 400)
calc("medium", PC, "Use the table.\n\n| Price (₦) | 10 | 15 | 20 | 25 |\n|---|---|---|---|---|\n| Quantity demanded | 90 | 75 | 60 | 45 |\n| Quantity supplied | 30 | 75 | 100 | 120 |\n\nA **minimum price of ₦25** is fixed. What is the surplus?", "75 units",
     "At ₦25, 120 are supplied and 45 are demanded: 120 − 45 = **75**.",
     {"40 units": (40, "is the surplus at ₦20"), "165 units": (165, "adds demand and supply"), "120 units": (120, "is the quantity supplied")}, 120 - 45)
idea("medium", PC, "Which is a way to make a **maximum price** work better?", "Increase the supply of the good",
     "More supply **closes the gap** between what is wanted and what is offered.",
     {"Advertise the good more": "would increase demand and the shortage", "Tax its producers more heavily": "would reduce supply", "Reduce the number of sellers": "would reduce supply"}, "Page 299")
idea("medium", PC, "\"You can buy the rice at the control price only if you **also buy this old bread**.\" What is this practice called?", "Conditional sale",
     "Sellers can do this because the controlled good is **scarce**.",
     {"Fair trading": "is honest selling", "Hire purchase": "is paying in instalments", "Price discrimination": "is charging different buyers different prices for the same good"}, "Page 299")
idea("medium", PC, "Why might a law that keeps **house rents very low** reduce the number of houses in the long run?", "Building houses becomes less profitable",
     "Landlords may also **stop repairing** the houses they have.",
     {"Tenants will no longer want houses": "is wrong because low rents increase demand", "Land will become free of charge": "is false", "Houses will become too cheap to build": "confuses rent with building costs"}, "Page 299")
calc("medium", DE, "Demand is $Q_d = 90 - 4P$ and supply is $Q_s = 6P$. What is the **equilibrium price**?", "9",
     "90 = 10P, so P = **9**.",
     {"45": (45, "subtracts 4P from 6P instead of adding"), "54": (54, "is the equilibrium quantity"), "15": (15, "divides 90 by 6")}, F(90, 10))
calc("medium", DE, "Demand for a good is $Q = 12 - 2P$. What is the **largest quantity** consumers would take if it were free?", "12",
     "At P = 0, Q = **12**.",
     {"6": (6, "is the price at which nothing is demanded"), "10": (10, "is the quantity at a price of 1"), "0": (0, "is the quantity at a price of 6")}, 12 - 0)
calc("medium", DE, "Demand is $P = 180 - 3Q$. What price will make consumers buy **40** units?", "60",
     "P = 180 − 120 = **60**.",
     {"120": (120, "is three times 40"), "46.7": (F(140, 3), "treats 40 as the price"), "300": (300, "adds 120 instead of subtracting it")}, 180 - 3 * 40, rounded=True)

# ======================= HARD =======================
calc("hard", PC, "Demand is $Q_d = 20 - 2P$ and supply is $Q_s = 6P - 12$. The government fixes the price at **6**. What is the **excess supply**?", "16",
     "$Q_d$ = 8 and $Q_s$ = 24: 24 − 8 = **16**.",
     {"24": (24, "is the quantity supplied"), "8": (8, "is the quantity demanded"), "4": (4, "is the equilibrium price")}, (6 * 6 - 12) - (20 - 2 * 6))
calc("hard", PC, "In a market, $Q_d = 200 - 10P$ and $Q_s = 10P$. The government sets a maximum price of **₦7**. What price would buyers pay on a **black market** for the quantity actually supplied?", "₦13",
     "At ₦7, 70 units are supplied. Buyers would take 70 units at 200 − 10P = 70, so P = **₦13**.",
     {"₦10": (10, "is the equilibrium price"), "₦7": (7, "is the legal price"), "₦20": (20, "is the price at which nobody would buy")}, F(200 - 10 * 7, 10))
calc("hard", PC, "At a minimum price of **₦500**, farmers supply 9,000 bags of beans, and buyers take only 6,500. How much must the government spend to **buy the surplus**?", "₦1,250,000",
     "Surplus = 2,500 bags: 2,500 × 500 = **₦1,250,000**.",
     {"₦4,500,000": (4500000, "buys all the beans supplied"), "₦3,250,000": (3250000, "is what the other buyers spend"), "₦2,500": (2500, "is the number of bags")}, (9000 - 6500) * 500)
idea("hard", PC, "The market price of bread is ₦900. The government announces a **maximum price of ₦1,000**. What is the effect on the market now?", "None, because the ceiling is above the market price",
     "The ceiling would matter only if the market price tried to rise **above ₦1,000**.",
     {"A shortage, because every price ceiling causes one": "is true only of a ceiling below equilibrium", "A surplus, because bakers will charge ₦1,000": "is wrong because buyers can still get bread at ₦900", "Bread will disappear from the shops": "is wrong because bakers can still sell at ₦900"}, "Page 299")
idea("hard", PC, "Two goods have maximum prices the same percentage below equilibrium. In which case will the **shortage be larger**?", "Where demand and supply are elastic",
     "Quantities then respond **strongly** to the lower price.",
     {"Where demand and supply are inelastic": "makes quantities change only a little", "Where supply is perfectly inelastic and demand is inelastic": "makes quantities change only a little", "The shortage is the same in every case": "ignores elasticity"}, "Pages 288 and 299")
calc("hard", DE, "Demand is $Q_d = 50 - P$ and supply is $Q_s = P - 10$. A **tax of ₦4** a unit is collected from sellers. What **price do buyers** now pay?", "₦32",
     "Sellers keep P − 4, so supply is P − 14. Then 50 − P = P − 14, and P = **₦32** (it was ₦30).",
     {"₦30": (30, "is the price before the tax"), "₦34": (34, "adds the whole tax to the old price"), "₦28": (28, "is what sellers keep")}, F(50 + 14, 2))
calc("hard", DE, "Demand is $Q = a - bP$. It is **80** at a price of 5 and **60** at a price of 10. What is the value of $a$?", "100",
     "b = 20 ÷ 5 = 4, so a = 80 + 4 × 5 = **100**.",
     {"4": (4, "is the value of b"), "140": (140, "adds the two quantities"), "85": (85, "adds 80 and 5")}, 80 + F(80 - 60, 5) * 5)

paper.write(sys.argv[1])
