r"""SS2 Elasticity of supply, income elasticity and cross elasticity questions (Essential Economics, Chapter 28, pages 291-298).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss2-elasticity-of-supply-income-and-cross-elasticity.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Supply")
calc, idea = paper.calc, paper.idea

ES, IC = "Elasticity of supply", "Demand / Income and cross elasticity of demand"

# ======================= EASY =======================
idea("easy", ES, "**Elasticity of supply** measures how much quantity supplied responds to a change in", "price",
     "It is the % change in **quantity supplied** divided by the % change in price.",
     {"consumers' income": "affects demand", "the number of buyers": "affects demand", "the taste of consumers": "affects demand"}, "Page 294")
idea("easy", ES, "If quantity supplied does **not change at all** when price changes, supply is", "perfectly inelastic",
     "The supply curve is a **vertical** line.",
     {"perfectly elastic": "has a horizontal supply curve", "unitary": "has equal percentage changes", "fairly elastic": "has an elasticity greater than 1"}, "Pages 295-296")
idea("easy", IC, "How demand for a good responds to a change in consumers' **earnings** is measured by", "income elasticity of demand",
     "It is the % change in quantity demanded divided by the % change in **income**.",
     {"price elasticity of demand": "is about the good's own price", "cross elasticity of demand": "is about the price of another good", "elasticity of supply": "is about sellers"}, "Page 291")
idea("easy", IC, "How demand for one good responds to a change in the **price of another good** is measured by", "cross elasticity of demand",
     "It shows whether two goods are **substitutes or complements**.",
     {"income elasticity of demand": "is about consumers' income", "price elasticity of demand": "is about the good's own price", "elasticity of supply": "is about sellers"}, "Page 292")
calc("easy", ES, "Price rises by **20%** and quantity supplied rises by **30%**. What is the elasticity of supply?", "1.5",
     "30 ÷ 20 = **1.5**.",
     {"0.67": (F(2, 3), "divides the wrong way round"), "10": (10, "subtracts the percentages"), "50": (50, "adds the percentages")}, F(30, 20), rounded=True)
idea("easy", ES, "Elasticity of supply of **0.4** means that supply is", "inelastic",
     "The value is **less than 1**.",
     {"elastic": "has a value greater than 1", "unitary": "has a value of exactly 1", "perfectly elastic": "has an infinite value"}, "Pages 295-296")
idea("easy", IC, "When income rises, people buy **less** of an inferior good. Its income elasticity is", "negative",
     "Income and demand move in **opposite** directions.",
     {"positive": "is true of normal goods", "zero": "would mean that income has no effect", "infinite": "is not true of inferior goods"}, "Pages 291-292")
idea("easy", ES, "Which product is likely to have the **most inelastic** supply in the short run?", "Cocoa",
     "New cocoa trees take several **years** to bear fruit.",
     {"Bread": "can be baked in a few hours", "Sachet water": "can be produced quickly", "Printed T-shirts": "can be produced quickly"}, "Page 298")

# ======================= MEDIUM =======================
calc("medium", ES, "At **₦100** a tuber, 240 tubers are supplied. At **₦120**, 300 are supplied. What is the elasticity of supply, using the old figures?", "1.25",
     "% change in quantity = 25%. % change in price = 20%. 25 ÷ 20 = **1.25**.",
     {"0.8": (F(4, 5), "divides the wrong way round"), "3": (3, "divides the change of 60 by the change of 20"), "1.2": (F(6, 5), "is the new price divided by the old")}, F(60, 240) / F(20, 100))
calc("medium", ES, "The elasticity of supply of eggs is **0.6**. If the price rises by **25%**, by what percentage will quantity supplied rise?", "15%",
     "0.6 × 25% = **15%**.",
     {"41.7%": (F(250, 6), "divides 25 by 0.6"), "25%": (25, "assumes unitary elasticity"), "24.4%": (F(244, 10), "subtracts 0.6 from 25")}, F(6, 10) * 25, rounded=True)
calc("medium", IC, "A clerk's income rises from **₦100,000 to ₦125,000**, and purchases of meat rise from **8 kg to 12 kg** a month. What is the income elasticity of demand for meat?", "2",
     "% change in quantity = 50%. % change in income = 25%. 50 ÷ 25 = **2**.",
     {"0.5": (F(1, 2), "divides the wrong way round"), "1.5": (F(3, 2), "is the new quantity divided by the old"), "4": (4, "is the rise in kilograms")}, F(4, 8) / F(25, 100))
calc("medium", IC, "The price of Brand X tea rises from **₦500 to ₦600**. Sales of Brand Y tea rise from **200 to 250** packets. What is the cross elasticity of demand for Y with respect to the price of X?", "1.25",
     "% change in quantity of Y = 25%. % change in price of X = 20%. 25 ÷ 20 = **1.25**.",
     {"0.8": (F(4, 5), "divides the wrong way round"), "0.5": (F(1, 2), "divides the change of 50 by the change of 100"), "1.2": (F(6, 5), "is the new price divided by the old")}, F(50, 200) / F(100, 500))
idea("medium", IC, "The cross elasticity of demand between two goods is **negative**. The goods are", "complements",
     "When one becomes dearer, people buy **less of both**.",
     {"substitutes": "have a positive cross elasticity", "unrelated": "have a cross elasticity of zero", "inferior": "is about income, not about another good's price"}, "Page 292")
idea("medium", IC, "Which pair of goods should have a **positive** cross elasticity of demand?", "Beef and fish",
     "If beef becomes dearer, people buy **more fish**.",
     {"Cars and petrol": "are complements", "Torches and batteries": "are complements", "Tea and sugar": "are complements"}, "Page 292")
idea("medium", ES, "Which would make the supply of a good **more elastic**?", "The good can be stored cheaply",
     "**Stocks** can be sold quickly when the price rises.",
     {"The firm is already using all its machines": "makes it hard to increase output", "The raw material is very scarce": "makes it hard to increase output", "Production takes many years": "makes it hard to increase output"}, "Pages 290 and 298")
idea("medium", ES, "Why is supply usually **more elastic in the long run** than in the short run?", "Firms have time to build and hire more",
     "In the **long run**, all factors of production can be changed.",
     {"Buyers have more time to shop": "is about demand", "Prices never change in the long run": "is false", "Firms forget about prices in the long run": "is false"}, "Pages 290 and 298")
idea("medium", IC, "A family's income doubles, and it buys **the same amount of salt** as before. Its income elasticity of demand for salt is", "zero",
     "Demand did not **respond** to income at all.",
     {"one": "would mean that demand doubled too", "two": "would mean that demand rose by twice the percentage", "negative": "would mean that demand fell"}, "Page 291")
idea("medium", ES, "The number of seats in a **stadium** is fixed at 60,000. The supply curve of seats is", "vertical",
     "A higher ticket price cannot bring **more seats** on the day.",
     {"horizontal": "shows perfectly elastic supply", "sloping gently upwards": "shows that more seats could be supplied", "sloping downwards": "shows that fewer seats would be supplied at a higher price"}, "Pages 295-296")
idea("medium", IC, "Goods such as cars and foreign holidays usually have an **income elasticity greater than 1**. They are", "luxury goods",
     "Spending on them grows **faster** than income.",
     {"inferior goods": "have a negative income elasticity", "necessities": "have an income elasticity between 0 and 1", "free goods": "have no price"}, "Pages 289 and 291")

# ======================= HARD =======================
calc("hard", ES, "Supply is $Q = 10P - 40$. What is the elasticity of supply when the price rises from **10 to 12**, using the first price and quantity?", "1.67",
     "Q rises from 60 to 80, which is 33.3%. Price rises by 20%. 33.3 ÷ 20 = **1.67**.",
     {"0.6": (F(3, 5), "divides the wrong way round"), "10": (10, "is the slope, not the elasticity"), "1.33": (F(80, 60), "is the new quantity divided by the old")}, F(20, 60) / F(2, 10), rounded=True)
calc("hard", ES, "Producers supply 500 tonnes of rice at the present price. The elasticity of supply is **0.8**, and the government wants **600 tonnes**. By what percentage must the **price rise**?", "25%",
     "Supply must rise by 20%: 20 ÷ 0.8 = **25%**.",
     {"16%": (16, "multiplies 20 by 0.8"), "20%": (20, "assumes unitary elasticity"), "12.5%": (F(125, 10), "divides 100 by 8")}, 20 / F(8, 10), rounded=True)
calc("hard", IC, "The cross elasticity of demand for bus rides with respect to the price of **train** rides is **0.5**. If the train fare rises by **30%**, what happens to a demand of 4,000 bus rides?", "It rises to 4,600",
     "0.5 × 30% = 15%, and 4,000 × 1.15 = **4,600**.",
     {"It rises to 5,200": (5200, "uses the whole 30%"), "It rises to 6,400": (6400, "divides 30 by 0.5 to get 60%"), "It rises to 4,150": (4150, "adds 150 rides instead of 15%")}, 4000 * (1 + F(5, 10) * F(30, 100)))
idea("hard", IC, "When incomes rose by 10%, sales of **second-hand clothes** fell by 5% and sales of new clothes rose by 15%. Which is correct?", "Second-hand clothes are inferior goods, and new clothes are normal goods",
     "Income elasticities are **−0.5** and **1.5**.",
     {"Second-hand clothes are normal goods, and new clothes are inferior goods": "reverses the two", "Both are inferior goods, since their sales changed with income": "is wrong because sales of new clothes rose", "Both are normal goods, since people buy both of them": "is wrong because sales of second-hand clothes fell"}, "Pages 291-292")
idea("hard", ES, "The demand for housing in a city **jumps**. Why do rents rise sharply at first and then rise more slowly over the years?", "Supply is inelastic at first, but new houses are built later",
     "With time, supply becomes more **elastic**.",
     {"Demand is inelastic at first, but people stop needing houses": "is false", "Supply is elastic at first, but houses then fall down": "is false", "Rents are fixed by law in every city": "is false"}, "Pages 290 and 298")
idea("hard", IC, "The owner of a **petrol station** learns that the cross elasticity between car prices and petrol sales is −0.6. If cars become **cheaper**, the owner should expect", "higher petrol sales",
     "Cars and petrol are **complements**, so cheaper cars mean more cars on the road.",
     {"lower petrol sales": "would follow from dearer cars", "no change in petrol sales": "would need a cross elasticity of zero", "free petrol for car owners": "has nothing to do with elasticity"}, "Page 292")
calc("hard", ES, "Use the table.\n\n| Price (₦) | 20 | 24 | 30 |\n|---|---|---|---|\n| Quantity supplied | 400 | 500 | 550 |\n\nWhat is the elasticity of supply when the price rises from **₦24 to ₦30**?", "0.4",
     "% change in quantity = 10%. % change in price = 25%. 10 ÷ 25 = **0.4**.",
     {"1.25": (F(5, 4), "is the elasticity between ₦20 and ₦24"), "2.5": (F(5, 2), "divides the wrong way round"), "8.3": (F(50, 6), "divides the change of 50 by the change of 6")}, F(50, 500) / F(6, 24), rounded=True)

paper.write(sys.argv[1])
