r"""SS2 Equilibrium price questions (Essential Economics, Chapter 28, pages 283-286 and 300-304).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss2-equilibrium-price.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Price Determination")
calc, idea = paper.calc, paper.idea

EP, CH, DE = "Equilibrium price and quantity", "Effects of changes in demand and supply", "Demand and supply equations"

# ======================= EASY =======================
idea("easy", EP, "The price at which quantity demanded **equals** quantity supplied is the", "equilibrium price",
     "At this price, there is neither a **shortage** nor a surplus.",
     {"maximum price": "is the highest price allowed by law", "minimum price": "is the lowest price allowed by law", "reserve price": "is the lowest price a seller will accept at an auction"}, "Page 283")
idea("easy", EP, "At a price **above** equilibrium, there is", "a surplus",
     "Sellers offer **more** than buyers want.",
     {"a shortage": "happens below the equilibrium price", "equilibrium": "happens only at one price", "no supply": "is false, since a high price attracts sellers"}, "Page 284")
idea("easy", EP, "At a price **below** equilibrium, there is", "excess demand",
     "Buyers want **more** than sellers offer, so the price tends to rise.",
     {"excess supply": "happens above the equilibrium price", "no demand": "is false, since a low price attracts buyers", "a fixed supply": "is not what the term describes"}, "Page 284")
calc("easy", EP, "Use the table.\n\n| Price (₦) | 10 | 20 | 30 | 40 |\n|---|---|---|---|---|\n| Quantity demanded | 80 | 60 | 40 | 20 |\n| Quantity supplied | 20 | 60 | 90 | 120 |\n\nWhat is the **equilibrium price**?", "₦20",
     "At **₦20**, 60 units are demanded and 60 are supplied.",
     {"₦10": (10, "gives a shortage of 60"), "₦30": (30, "gives a surplus of 50"), "₦60": (60, "is the equilibrium quantity, not the price")}, next(p for p, d, s in zip((10, 20, 30, 40), (80, 60, 40, 20), (20, 60, 90, 120)) if d == s))
idea("easy", CH, "Demand for a good **increases** and supply does not change. The equilibrium price will", "rise",
     "The demand curve shifts to the **right** along the supply curve.",
     {"fall": "is the effect of a decrease in demand", "stay the same": "ignores the change in demand", "become zero": "is false"}, "Page 285")
idea("easy", CH, "A good harvest **increases the supply** of tomatoes. Their price will usually", "fall",
     "More tomatoes are offered at **every price**.",
     {"rise": "is the effect of a decrease in supply", "stay the same": "ignores the change in supply", "double": "is wrong because more supply lowers the price"}, "Page 286")
idea("easy", EP, "On a graph, equilibrium is found where", "the demand and supply curves cross",
     "The point gives both the equilibrium **price and quantity**.",
     {"the demand curve meets the price axis": "is where nothing is demanded", "the supply curve meets the price axis": "is where nothing is supplied", "the two curves are furthest apart": "is where the shortage or surplus is large"}, "Page 283")
calc("easy", DE, "Demand is $Q = 60 - 3P$. How many units are demanded at a price of **10**?", "30",
     "Q = 60 − 30 = **30**.",
     {"570": (570, "subtracts 3 before multiplying by 10"), "90": (90, "adds instead of subtracting"), "57": (57, "ignores the price")}, 60 - 3 * 10)

# ======================= MEDIUM =======================
calc("medium", EP, "Use the table.\n\n| Price (₦) | 5 | 6 | 7 | 8 |\n|---|---|---|---|---|\n| Quantity demanded | 500 | 400 | 300 | 250 |\n| Quantity supplied | 100 | 200 | 300 | 400 |\n\nWhat is the **excess demand** at a price of **₦5**?", "400 units",
     "500 − 100 = **400**.",
     {"200 units": (200, "is the excess demand at ₦6"), "600 units": (600, "adds demand and supply"), "150 units": (150, "is the excess supply at ₦8")}, 500 - 100)
calc("medium", DE, "Demand is $Q_d = 40 - 2P$ and supply is $Q_s = 4P - 8$. What is the **equilibrium price**?", "8",
     "40 − 2P = 4P − 8, so 48 = 6P and P = **8**.",
     {"24": (24, "is the equilibrium quantity"), "16": (16, "works out (40 − 8) ÷ 2, with two wrong signs"), "6": (6, "is the number by which P is multiplied")}, F(48, 6))
calc("medium", DE, "Demand is $Q_d = 100 - 5P$ and supply is $Q_s = 20 + 3P$. What is the **equilibrium quantity**?", "50",
     "100 − 5P = 20 + 3P, so P = 10 and Q = 100 − 50 = **50**.",
     {"10": (10, "is the equilibrium price"), "80": (80, "is the difference between 100 and 20"), "60": (60, "adds 100 and 20 and halves the result")}, 100 - 5 * F(80, 8))
calc("medium", DE, "In the market $Q_d = 30 - P$ and $Q_s = 15 + 2P$, the price is fixed at **3**. What is the **excess demand**?", "6",
     "Q_d = 27 and Q_s = 21: 27 − 21 = **6**.".replace("Q_d", "$Q_d$").replace("Q_s", "$Q_s$"),
     {"27": (27, "is the quantity demanded"), "21": (21, "is the quantity supplied"), "5": (5, "is the equilibrium price")}, (30 - 3) - (15 + 2 * 3))
idea("medium", CH, "**Incomes rise** and more people can afford refrigerators. What happens in the market?", "Price and quantity both rise",
     "The **demand** curve shifts to the right.",
     {"Price rises and quantity falls": "is the effect of a decrease in supply", "Price and quantity both fall": "is the effect of a decrease in demand", "Price falls and quantity rises": "is the effect of an increase in supply"}, "Page 285")
idea("medium", CH, "**Drought** destroys much of the maize crop. What happens to the equilibrium price and quantity of maize?", "Price rises and quantity falls",
     "The **supply** curve shifts to the left.",
     {"Price and quantity both rise": "is the effect of an increase in demand", "Price falls and quantity rises": "is the effect of an increase in supply", "Price and quantity both fall": "is the effect of a decrease in demand"}, "Page 286")
idea("medium", EP, "How does the market **remove a surplus** without any government action?", "Sellers cut the price until the goods are bought",
     "As the price falls, buyers want more and sellers offer **less**.",
     {"Sellers raise the price until the goods are bought": "would make the surplus larger", "Buyers offer higher prices than before": "happens when there is a shortage", "Producers increase their output": "would make the surplus larger"}, "Page 284")
idea("medium", CH, "The government gives **fertiliser at half price** to rice farmers. What is the likely effect on the rice market?", "Price falls and quantity rises",
     "Lower costs shift the **supply** curve to the right.",
     {"Price rises and quantity falls": "is the effect of a decrease in supply", "Price and quantity both rise": "is the effect of an increase in demand", "Price and quantity both fall": "is the effect of a decrease in demand"}, "Page 286")
idea("medium", CH, "A report says that a brand of **noodles** may cause illness. What happens to its equilibrium price and quantity?", "Both fall",
     "People want less at every price, so **demand** shifts to the left.",
     {"Both rise": "is the effect of an increase in demand", "Price rises and quantity falls": "is the effect of a decrease in supply", "Price falls and quantity rises": "is the effect of an increase in supply"}, "Page 285")
calc("medium", DE, "Supply is $Q_s = 6P - 12$. Below what price will producers offer **nothing**?", "2",
     "0 = 6P − 12, so P = **2**.",
     {"12": (12, "is the number subtracted"), "6": (6, "is the number by which P is multiplied"), "72": (72, "multiplies 6 by 12")}, F(12, 6))
calc("medium", EP, "Use the table.\n\n| Price (₦) | 20 | 30 | 40 | 50 |\n|---|---|---|---|---|\n| Quantity demanded | 90 | 70 | 50 | 30 |\n| Quantity supplied | 10 | 30 | 50 | 70 |\n\nHow much do **sellers receive** in all at the equilibrium?", "₦2,000",
     "At ₦40, 50 units are sold: 40 × 50 = **₦2,000**.",
     {"₦50": (50, "is the equilibrium quantity"), "₦2,100": (2100, "uses the quantity demanded at ₦30"), "₦1,500": (1500, "uses the quantity demanded at ₦50")}, 40 * 50)

# ======================= HARD =======================
idea("hard", CH, "Demand for a good **increases** and its supply **increases** at the same time. What can we be sure of?", "Quantity rises, but the price may rise or fall",
     "Both changes raise quantity, but they push **price** in opposite directions.",
     {"Price rises, but the quantity may rise or fall": "is wrong because both changes raise quantity", "Price and quantity both rise": "is not certain, since supply may rise more than demand", "Price and quantity both stay the same": "is false, since quantity must rise"}, "Pages 285-286")
idea("hard", CH, "The price of petrol rises, and **fewer taxis** are run at each fare. At the same time, more people leave their cars at home and take taxis. What is certain to happen?", "Taxi fares rise",
     "**Less supply and more demand** both push the price up. The effect on quantity is uncertain.",
     {"Taxi fares fall": "is the opposite of the effect of both changes", "The number of rides rises": "is uncertain, since supply has fallen", "The number of rides falls": "is uncertain, since demand has risen"}, "Pages 285-286")
calc("hard", DE, "Demand is $Q_d = 120 - 4P$ and supply is $Q_s = 2P$. The government pays producers so that supply becomes $Q_s = 2P + 30$. By how much does the **equilibrium price fall**?", "5",
     "Before: 120 = 6P, so P = 20. After: 90 = 6P, so P = 15. The fall is **5**.",
     {"15": (15, "is the new price"), "20": (20, "is the old price"), "30": (30, "is the increase in supply at each price")}, F(120, 6) - F(90, 6))
calc("hard", DE, "Demand is $Q_d = 80 - 2P$. At the equilibrium price of **15**, supply is given by $Q_s = 5P - k$. What is the value of $k$?", "25",
     "At P = 15, demand is 50, so 75 − k = 50 and k = **25**.",
     {"50": (50, "is the equilibrium quantity"), "75": (75, "is five times the price"), "5": (5, "subtracts 75 from 80")}, 5 * 15 - (80 - 2 * 15))
calc("hard", DE, "Two points on a straight-line demand curve are **(price ₦10, quantity 70)** and **(price ₦20, quantity 40)**. How many units are demanded at **₦25**?", "25",
     "Quantity falls by 3 for each ₦1 rise: 40 − 3 × 5 = **25**.",
     {"10": (10, "takes away 30 for a rise of only ₦5"), "35": (35, "takes away 1 for each ₦1 rise"), "37": (37, "takes away 3 only once")}, 40 - F(70 - 40, 10) * 5)
calc("hard", DE, "Demand is $Q_d = 60 - 2P$ and supply is $Q_s = 3P - 15$. A tax makes sellers offer **10 fewer** units at every price. What is the **new equilibrium price**?", "17",
     "New supply: 3P − 25. Then 60 − 2P = 3P − 25, so 85 = 5P and P = **17**.",
     {"15": (15, "is the old equilibrium price"), "13": (13, "adds 10 units to supply instead of taking them away"), "26": (26, "is the new equilibrium quantity")}, F(60 + 25, 5))
idea("hard", EP, "Why is an equilibrium price said to be **stable**?", "A move away from it sets up forces that bring it back",
     "A shortage pushes the price **up**, and a surplus pushes it **down**.",
     {"The law does not allow it to change": "confuses equilibrium with price control", "Demand and supply can never change": "is false, since both can shift", "Sellers and buyers fix it at a meeting": "is false"}, "Pages 284-285")

paper.write(sys.argv[1])
