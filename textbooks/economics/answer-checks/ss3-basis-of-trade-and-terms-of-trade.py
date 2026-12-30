r"""SS3 The basis of trade and the terms of trade questions (Essential Economics, Chapter 44, pages 430-440).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss3-basis-of-trade-and-terms-of-trade.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("International Trade")
calc, idea = paper.calc, paper.idea

DI, AC, TT = "Domestic and international trade", "Absolute and comparative advantage", "Terms of trade"

# ======================= EASY =======================
idea("easy", DI, "The exchange of goods and services **between countries** is called", "international trade",
     "It is also called **foreign** or external trade.",
     {"home trade": "takes place inside one country", "retail trade": "is selling in small quantities", "trade by barter": "is exchange without money"}, "Page 430")
idea("easy", DI, "Trade between only **two** countries is", "bilateral trade",
     "The prefix \"bi\" means **two**.",
     {"multilateral trade": "involves many countries", "domestic trade": "takes place inside one country", "wholesale trade": "is selling in large quantities"}, "Page 430")
idea("easy", DI, "Importing goods and then sending them on to **another country** is called", "entrepôt trade",
     "The goods are **re-exported**.",
     {"home trade": "takes place inside one country", "retail trade": "sells to final consumers", "barter trade": "is exchange without money"}, "Page 435")
idea("easy", DI, "Which of these is an **invisible** export of Nigeria?", "Banking services sold to foreigners",
     "Invisible items are **services**.",
     {"Crude oil": "is a visible good", "Cocoa beans": "are a visible good", "Rubber": "is a visible good"}, "Page 435")
idea("easy", AC, "The theory of **comparative advantage** was put forward by", "David Ricardo",
     "He published it in **1817**.",
     {"Adam Smith": "is known for absolute advantage", "Thomas Malthus": "is known for his theory of population", "J. M. Keynes": "is known for his theory of employment"}, "Page 438")
idea("easy", AC, "The theory of **absolute advantage** was put forward by", "Adam Smith",
     "It says that a country should make what it can produce with **fewer resources** than others.",
     {"David Ricardo": "is known for comparative advantage", "Karl Marx": "wrote about capitalism and socialism", "Alfred Marshall": "wrote on demand and supply"}, "Page 439")
idea("easy", TT, "The rate at which a country's **exports exchange for its imports** is its", "terms of trade",
     "They compare **export prices** with import prices.",
     {"balance of trade": "compares the values of visible exports and imports", "rate of interest": "is the price of borrowing", "standard of living": "is how well people live"}, "Page 439")
idea("easy", DI, "Which of these is found in **international** trade but not in home trade?", "Changing one currency into another",
     "Traders in one country normally use the **same** money.",
     {"Buying and selling of goods": "is found in both", "The use of middlemen": "is found in both", "The use of money": "is found in both"}, "Page 431")

# ======================= MEDIUM =======================
idea("medium", DI, "Why does Nigeria sell cocoa to countries in **Europe**, which cannot grow it?", "Climate and natural resources differ",
     "This difference is a main **reason** for international trade.",
     {"All countries have the same climate": "is false", "Europeans do not use cocoa": "is false", "Nigeria cannot use its own cocoa": "is false"}, "Page 431")
idea("medium", DI, "Which is an **advantage** of international trade to consumers?", "A wider choice of goods",
     "They can buy things that are **not made** at home.",
     {"Less competition among sellers": "is wrong because there is more competition", "Higher prices for all goods": "is wrong because competition tends to lower prices", "Fewer goods in the shops": "is the opposite"}, "Page 433")
idea("medium", DI, "Selling goods abroad at a price **below the price at home or below cost** is called", "dumping",
     "It can **ruin** new industries in the importing country.",
     {"hoarding": "is keeping goods to sell later at a higher price", "smuggling": "is moving goods illegally across borders", "hedging": "is protection against price changes"}, "Pages 433 and 442")
calc("medium", TT, "The index of export prices is **120** and the index of import prices is **150**. What are the **terms of trade**?", "80",
     "$\\dfrac{120}{150} \\times 100 =$ **80**. This is unfavourable, because it is below 100.",
     {"125": (125, "divides import prices by export prices"), "30": (30, "subtracts the two indices"), "270": (270, "adds the two indices")}, F(120, 150) * 100)
idea("medium", TT, "If a country's terms of trade **improve**, it can", "buy more imports with the same quantity of exports",
     "Export prices have **risen** compared with import prices.",
     {"buy fewer imports with the same quantity of exports": "is a worsening of the terms of trade", "stop using foreign currency": "does not follow", "produce more goods with the same workers": "is a rise in productivity"}, "Page 440")
idea("medium", TT, "Why have the terms of trade of many West African countries tended to be **unfavourable**?", "They export raw materials and import manufactured goods",
     "The prices of raw materials often **fall or change sharply**, while those of machines rise.",
     {"They export machines and import raw materials": "is the opposite", "They do not trade with other countries": "is false", "They sell more goods than they buy": "is about the balance of trade"}, "Page 440")
idea("medium", AC, "A country has a **comparative advantage** in the good that it produces at the", "lower opportunity cost",
     "It gives up **less** of other goods to make it than its trading partner does.",
     {"higher opportunity cost": "is the opposite", "higher selling price": "is not the test", "greater distance from markets": "is not the test"}, "Page 438")
calc("medium", AC, "With one day's work, Ghana can make **20 bags of cocoa or 5 rolls of cloth**. What is Ghana's opportunity cost of **one roll of cloth**?", "4 bags of cocoa",
     "20 ÷ 5 = **4 bags of cocoa** given up for each roll.",
     {"0.25 bags of cocoa": (F(1, 4), "divides the wrong way round"), "15 bags of cocoa": (15, "subtracts the two amounts"), "20 bags of cocoa": (20, "is the cost of all five rolls")}, F(20, 5))
idea("medium", AC, "Which is an **assumption** of the theory of comparative advantage?", "There are no transport costs",
     "In real life, the cost of transport may **cancel** the gains from trade.",
     {"There are more than a hundred countries": "is wrong because the simple theory uses two", "Technology changes every day": "is wrong because it is taken as constant", "Tariffs are placed on all goods": "is wrong because free trade is assumed"}, "Page 438")
idea("medium", DI, "Which document lists the **goods carried on a ship**?", "Manifest",
     "Customs officers use it to **check** the cargo.",
     {"Prospectus": "invites the public to buy shares", "Debenture": "is a loan certificate of a company", "Payslip": "shows a worker's earnings"}, "Pages 432 and 436")
calc("medium", TT, "In the base year, a country's terms of trade were 100. Since then, export prices have risen by **32%** and import prices by **10%**. What are the terms of trade now?", "120",
     "$\\dfrac{132}{110} \\times 100 =$ **120**.",
     {"122": (122, "adds the difference between the two rises to 100"), "83": (F(110, 132) * 100, "divides import prices by export prices"), "142": (142, "adds both rises to 100")}, F(132, 110) * 100, rounded=True)

# ======================= HARD =======================
idea("hard", AC, "With the same resources, two countries can produce these amounts.\n\n| Country | Rice (bags) | Cloth (rolls) |\n|---|---|---|\n| X | 60 | 30 |\n| Y | 20 | 20 |\n\nAccording to **comparative advantage**, what should they do?", "X should make rice, and Y should make cloth",
     "X gives up ½ roll of cloth for a bag of rice, but Y gives up 1 roll. Y gives up only 1 bag for a roll, but X gives up **2**.",
     {"X should make cloth, and Y should make rice": "gives each country the good with its higher opportunity cost", "X should make both, and Y should make nothing": "looks only at absolute advantage", "They should not trade, because X is better at both": "ignores the gain from different opportunity costs"}, "Page 438")
calc("hard", AC, "Before trade, two countries together make **150 bags of rice and 150 bags of wheat**. After each specialises, they make **200 bags of each**. By what percentage has **world output** grown?", "33.3%",
     "Total output rises from 300 to 400 bags: $\\dfrac{100}{300} \\times 100 =$ **33.3%**.",
     {"25%": (25, "divides by the new output"), "50%": (50, "gives the extra bags of each good, not a percentage"), "66.7%": (F(200, 3), "adds the percentages for the two goods")}, F(100, 300) * 100, rounded=True)
idea("hard", AC, "In country X, 1 bag of rice costs **½ roll** of cloth. In country Y, it costs **1 roll**. At which rate of exchange would **both** gain from trade?", "1 bag of rice for ¾ roll of cloth",
     "The rate must lie **between** the two opportunity costs, ½ and 1.",
     {"1 bag of rice for ¼ roll of cloth": "is less than X gives up to grow it", "1 bag of rice for 1½ rolls of cloth": "is more than Y gives up to grow its own", "1 bag of rice for 2 rolls of cloth": "is more than Y gives up to grow its own"}, "Pages 438-439")
idea("hard", AC, "Country P is better than country Q at producing **both** yams and shoes. Can the two still gain from trade?", "Yes, if their opportunity costs are different",
     "This was **Ricardo's** important point.",
     {"No, because P should make everything itself": "ignores comparative advantage", "Yes, but only if they have the same currency": "is false", "No, because Q has nothing to sell": "is false, since Q can sell the good with its lower opportunity cost"}, "Page 438")
idea("hard", TT, "A country's terms of trade rise from 100 to 125 because its export prices have gone up, but its **export earnings fall**. How is this possible?", "Demand for its exports is price elastic",
     "Sales fell by a **larger percentage** than prices rose.",
     {"Demand for its exports is price inelastic": "would make earnings rise", "Its import prices have doubled": "would lower the terms of trade", "It sold more goods at higher prices": "would make earnings rise"}, "Page 440")
idea("hard", DI, "A country depends on imports for almost all its **food**. Which is the greatest danger of this?", "War or a ban abroad could cut its food supply",
     "This is why many governments support **local farming** even when imports are cheaper.",
     {"Its people will have too many jobs in farming": "is the opposite", "Its food will always be more expensive than local food": "does not follow, since imports may be cheaper", "It will earn too much foreign exchange": "is wrong because imports use foreign exchange"}, "Page 434")
calc("hard", TT, "Last year, a country could buy one tractor with **40 tonnes** of cocoa. This year, the price of cocoa has fallen by **20%** and that of tractors has not changed. How many tonnes does a tractor cost now?", "50 tonnes",
     "40 ÷ 0.8 = **50 tonnes**. The terms of trade have worsened.",
     {"48 tonnes": (48, "adds 20% instead of dividing by 0.8"), "32 tonnes": (32, "reduces the quantity instead of raising it"), "60 tonnes": (60, "adds 20 tonnes")}, 40 / F(80, 100))

paper.write(sys.argv[1])
