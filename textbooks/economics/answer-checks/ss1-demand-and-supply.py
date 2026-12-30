r"""SS1 Demand, supply and equilibrium price questions (Essential Economics, Chapter 3, pages 52-58).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss1-demand-and-supply.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Demand")
calc, idea = paper.calc, paper.idea

DL, DF, SL, SF, EQ = "Demand and the law of demand", "Factors affecting demand", "Supply / Supply and the law of supply", "Supply / Factors affecting supply", "Price Determination / Equilibrium price and quantity"

# ======================= EASY =======================
idea("easy", DL, "The desire for a good, backed by the **ability and willingness to pay**, is called", "effective demand",
     "A desire without the money to pay is only a **want**.",
     {"supply": "is what sellers offer for sale", "a need": "may exist without any money to pay for it", "a scale of preference": "is a list of wants in order of importance"}, "Page 52")
idea("easy", DL, "The **law of demand** states that, other things being equal,", "the higher the price, the lower the quantity demanded",
     "Price and quantity demanded move in **opposite** directions.",
     {"the higher the price, the higher the quantity demanded": "reverses the relationship", "the higher the income, the lower the price": "is not about price and quantity", "the lower the price, the lower the quantity supplied": "is the law of supply"}, "Page 52")
idea("easy", SL, "The **law of supply** states that, other things being equal,", "the higher the price, the higher the quantity supplied",
     "A higher price makes production more **profitable**.",
     {"the higher the price, the lower the quantity supplied": "reverses the relationship", "the lower the price, the higher the quantity demanded": "is the law of demand", "supply is always equal to demand": "is true only at the equilibrium price"}, "Page 55")
idea("easy", DL, "A **demand curve** normally slopes", "downwards from left to right",
     "At lower prices, consumers buy **more**.",
     {"upwards from left to right": "describes a normal supply curve", "straight up from the quantity axis": "would mean that price has no effect on quantity", "in a circle around the origin": "is not the shape of any demand curve"}, "Page 54")
idea("easy", EQ, "At the **equilibrium price**,", "quantity demanded equals quantity supplied",
     "The market is **cleared**: there is no surplus and no shortage.",
     {"quantity demanded is greater than quantity supplied": "describes a shortage, when price is too low", "quantity supplied is greater than quantity demanded": "describes a surplus, when price is too high", "both quantities are zero": "would mean that no trade takes place"}, "Pages 56-58")
idea("easy", DL, "A table showing the quantities of a good that will be **bought at different prices** is a", "demand schedule",
     "Plotting the schedule on a graph gives the **demand curve**.",
     {"supply schedule": "shows the quantities offered for sale", "scale of preference": "lists wants in order of importance", "budget line": "shows what a consumer's income can buy"}, "Page 53")
idea("easy", DF, "Which of these will **increase** the demand for umbrellas?", "The start of the rainy season",
     "**Weather and season** affect the demand for some goods.",
     {"A long dry season": "reduces the need for umbrellas", "A fall in people's incomes": "leaves people with less to spend", "A tax on people's wages": "leaves people with less to spend"}, "Page 55")
idea("easy", SF, "Which of these will **reduce** the supply of maize?", "A long drought",
     "**Natural disasters** such as drought, floods and pests cut farm output.",
     {"Better seeds": "raise output", "A government subsidy on fertiliser": "lowers cost and raises supply", "More farmers planting maize": "raises supply"}, "Pages 57-58")

# ======================= MEDIUM =======================
calc("medium", DL, "At ₦500 a tin, Ade buys 3 tins of milk, Bisi buys 5 and Chidi buys 2. If these are the only buyers, what is the **market demand** at that price?", "10 tins",
     "Market demand is the **sum** of all individual demands: 3 + 5 + 2 = 10.",
     {"5 tins": (5, "is Bisi's demand only"), "30 tins": (3 * 5 * 2, "multiplies the demands instead of adding them"), "8 tins": (3 + 5, "leaves out Chidi")}, 3 + 5 + 2)
idea("medium", DF, "Beef and fish are **substitutes**. If the price of beef rises, what happens to the demand for fish?", "It increases",
     "Some buyers **switch** from beef to fish.",
     {"It decreases": "would happen if the goods were used together", "It falls to zero": "is wrong because more people now want fish", "It stays the same": "would happen only if the goods were unrelated"}, "Page 55")
idea("medium", DF, "Consumers hear that the price of cooking gas will **rise next week**. What is likely to happen to demand **this week**?", "It rises, as people buy before the increase",
     "**Expected** future prices affect demand today.",
     {"It falls, as people wait for the higher price": "is wrong because waiting would cost them more", "It stays the same until the price really changes": "ignores the effect of expectations", "It falls to zero until next week": "is wrong because people still cook this week"}, "Page 55")
idea("medium", SF, "A new machine lets a factory make shoes **faster and more cheaply**. What happens to the supply of shoes?", "It increases",
     "Better **technology** raises output and lowers the cost of each unit.",
     {"It decreases": "is wrong because each pair now costs less to make", "It does not change": "ignores the effect of technology on cost", "It becomes equal to zero": "is wrong because production is now easier"}, "Page 57")
idea("medium", SF, "How does a **subsidy** to rice farmers affect the supply of rice?", "It lowers production costs, so supply rises",
     "A subsidy is money from the government that pays **part of the cost** of production.",
     {"It raises production costs, so supply falls": "describes the effect of a tax", "It lowers farmers' incomes, so supply falls": "is wrong because farmers receive help", "It affects demand only, not supply": "is wrong because it changes the producers' costs"}, "Page 57")
idea("medium", SL, "How does the **supply** of a good differ from the **stock** of it?", "Supply is the part offered for sale at a given price",
     "A farmer may have 100 bags in **stock** but offer only 40 for sale at today's price.",
     {"Supply is everything the producer has ever made": "is closer to total output", "Supply is the goods kept back in the store": "is what is not supplied", "Supply and stock always mean the same thing": "is wrong because some stock may be held back"}, "Page 55")
calc("medium", EQ, "The table shows the market for beans.\n\n| Price (₦ per cup) | 100 | 200 | 300 | 400 |\n|---|---|---|---|---|\n| Quantity demanded | 80 | 60 | 40 | 20 |\n| Quantity supplied | 20 | 30 | 40 | 50 |\n\nWhat is the **equilibrium price**?", "₦300",
     "At ₦300, the quantity demanded and the quantity supplied are both **40** cups.",
     {"₦100": (100, "gives a shortage of 60 cups"), "₦200": (200, "gives a shortage of 30 cups"), "₦400": (400, "gives a surplus of 30 cups")}, next(p for p, d, s in zip((100, 200, 300, 400), (80, 60, 40, 20), (20, 30, 40, 50)) if d == s))
calc("medium", EQ, "In a market, at **₦50** the quantity demanded is 120 units and the quantity supplied is 75 units. What is the **shortage** (excess demand)?", "45 units",
     "Shortage = quantity demanded − quantity supplied = 120 − 75 = **45**.",
     {"195 units": (120 + 75, "adds the two quantities"), "75 units": (75, "is the quantity supplied"), "25 units": (75 - 50, "subtracts the price from the quantity supplied")}, 120 - 75)
idea("medium", DF, "Which of these is **not** a factor that affects the demand for a good?", "The cost of producing it",
     "**Cost of production** affects supply. Buyers respond to price, income, tastes and similar factors.",
     {"The income of consumers": "affects how much they can buy", "The taste of consumers": "affects what they want to buy", "The size of the population": "affects the number of buyers"}, "Pages 55 and 57")
idea("medium", SL, "Why does a supply curve normally slope **upwards** from left to right?", "Higher prices encourage sellers to offer more",
     "A higher price brings more **profit** on each unit sold.",
     {"Higher prices encourage buyers to buy more": "is wrong because buyers normally buy less at higher prices", "Producers make more only when the price falls": "is the opposite of the law of supply", "Costs are always zero in the short run": "is false"}, "Page 57")
idea("medium", DL, "Which of these is an example of **effective demand**?", "Ngozi has ₦20,000 and buys a ₦15,000 dress",
     "She has both the **money** and the willingness to spend it.",
     {"Tunde has no money but dreams of owning a car": "is only a want", "Halima can afford a radio but does not want one": "has the ability but not the willingness", "Emeka would like a house if it were free": "is not willing or able to pay the price"}, "Page 52")

# ======================= HARD =======================
calc("hard", SL, "Three farmers supply rice as follows.\n\n| Price (₦'000 per bag) | Musa | Ojo | Eze |\n|---|---|---|---|\n| 60 | 10 | 15 | 5 |\n| 80 | 20 | 25 | 15 |\n\nBy how many bags does **market supply** rise when price goes from ₦60,000 to ₦80,000?", "30 bags",
     "Market supply rises from 30 to 60 bags: 60 − 30 = **30**.",
     {"60 bags": (20 + 25 + 15, "is the market supply at the higher price"), "10 bags": (20 - 10, "is the rise for one farmer only"), "90 bags": (90, "adds the two market supplies")}, (20 + 25 + 15) - (10 + 15 + 5))
idea("hard", EQ, "The price of tomatoes is **above** equilibrium. What will happen in a free market?", "A surplus will push the price down",
     "Sellers with unsold tomatoes **cut their prices** until the market clears.",
     {"A shortage will push the price up": "happens when price is below equilibrium", "The price will stay where it is": "is wrong because the unsold goods put pressure on sellers", "A surplus will push the price up": "is wrong because a surplus makes sellers lower their prices"}, "Pages 56-58")
idea("hard", DF, "Which event would increase the **demand** for bread, and not just the quantity demanded?", "A rise in the price of yam, a substitute",
     "A change in anything **other than bread's own price** changes demand itself.",
     {"A fall in the price of bread": "changes only the quantity demanded", "A bakery's special offer that halves the price of bread": "is a change in bread's own price", "A rise in the cost of flour": "affects the supply of bread"}, "Page 55")
idea("hard", SF, "Farmers can grow either **maize or millet** on the same land. The price of millet rises sharply. What happens to the supply of maize?", "It falls, as land is switched to millet",
     "The prices of **other goods** that a producer could make affect supply.",
     {"It rises, as maize now earns more than before": "is wrong because millet has become more profitable", "It is unchanged, as only the price of maize matters": "ignores the farmers' other choices", "It rises, as more people now eat maize": "is about demand for maize, not its supply"}, "Page 58")
calc("hard", EQ, "The table shows a market for garri.\n\n| Price (₦) | 200 | 250 | 300 | 350 |\n|---|---|---|---|---|\n| Demanded (bowls) | 90 | 75 | 60 | 45 |\n| Supplied (bowls) | 30 | 45 | 60 | 75 |\n\nIf the price is fixed at **₦250**, how many bowls will actually be **sold**?", "45 bowls",
     "Buyers want 75 bowls, but sellers offer only 45. Sales cannot be more than the **smaller** quantity.",
     {"75 bowls": (75, "is what buyers want, but sellers do not offer that much"), "60 bowls": (60, "is the quantity sold at the equilibrium price of ₦300"), "30 bowls": (75 - 45, "is the shortage")}, min(75, 45))
idea("hard", SF, "Rice farmers face **higher fertiliser prices**, while good **rainfall** raises the harvest. What can be said about the supply of rice?", "It may rise or fall, depending on which effect is stronger",
     "Higher input prices **reduce** supply, but good weather **raises** it.",
     {"It must rise, because weather is the only thing that matters to farmers": "ignores the cost of inputs", "It must fall, because cost is the only thing that matters to farmers": "ignores the weather", "It cannot change, because the two always cancel out exactly": "is wrong because the two effects may not be equal"}, "Page 57")
idea("hard", DL, "The law of demand assumes that **other things are equal**. Which of these would break that assumption?", "Consumers' incomes double while price is rising",
     "If **income** changes at the same time, people may buy more even at a higher price.",
     {"The price of the good itself changes": "is what the law is about", "Consumers buy less as the price rises": "is what the law predicts", "The quantity bought is measured every week": "is only a way of collecting the facts"}, "Pages 52-53")

paper.write(sys.argv[1])
