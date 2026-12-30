r"""SS2 Price elasticity of demand questions (Essential Economics, Chapter 28, pages 287-291 and 294).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss2-price-elasticity-of-demand.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Demand")
calc, idea = paper.calc, paper.idea

PE = "Price elasticity of demand"

# ======================= EASY =======================
idea("easy", PE, "**Price elasticity of demand** measures how much quantity demanded responds to a change in", "the price of the good",
     "It is the % change in quantity divided by the % change in **price**.",
     {"the income of the consumer": "is measured by income elasticity", "the price of another good": "is measured by cross elasticity", "the cost of production": "affects supply, not this measure"}, "Page 287")
idea("easy", PE, "When a small change in price causes a **larger** percentage change in quantity demanded, demand is", "elastic",
     "Its elasticity is **greater than 1**.",
     {"inelastic": "means that quantity changes by a smaller percentage", "unitary": "means that the two percentages are equal", "perfectly inelastic": "means that quantity does not change at all"}, "Page 288")
idea("easy", PE, "Demand for **salt** changes very little when its price changes. Demand for salt is", "inelastic",
     "Salt is a **necessity** and takes up very little of a family's income.",
     {"perfectly elastic": "means that any rise in price stops all buying", "elastic": "means that quantity changes by a larger percentage than price", "unitary": "means that the two percentages are equal"}, "Pages 288-289")
idea("easy", PE, "If price elasticity of demand is exactly **1**, demand is", "unitary",
     "The two **percentage changes** are equal.",
     {"zero elastic": "has an elasticity of 0", "elastic": "has an elasticity greater than 1", "inelastic": "has an elasticity less than 1"}, "Page 288")
calc("easy", PE, "The price of a good rises by **10%** and the quantity demanded falls by **30%**. What is the price elasticity of demand (ignoring the sign)?", "3",
     "30% ÷ 10% = **3**.",
     {"0.33": (F(1, 3), "divides the wrong way round"), "20": (20, "subtracts the percentages"), "300": (300, "multiplies the percentages")}, F(30, 10), rounded=True)
idea("easy", PE, "The demand curve of a good with **perfectly inelastic** demand is", "a vertical line",
     "The same quantity is bought at **every price**.",
     {"a horizontal line": "shows perfectly elastic demand", "a line sloping upwards": "shows exceptional demand", "a circle": "is not a demand curve"}, "Page 289")
idea("easy", PE, "Which good is likely to have the **most elastic** demand?", "One brand of soap among many",
     "Buyers can easily move to another **brand**.",
     {"Drinking water": "is a necessity with no substitute", "Insulin for a diabetic patient": "is a necessity with no close substitute", "Salt": "is a cheap necessity"}, "Page 289")
idea("easy", PE, "Goods that have **many close substitutes** usually have", "elastic demand",
     "A small rise in price sends buyers to the **substitutes**.",
     {"inelastic demand": "is usual for goods with few substitutes", "zero elastic demand": "would mean that buyers never change", "no demand": "is false"}, "Page 289")

# ======================= MEDIUM =======================
calc("medium", PE, "The price of a loaf rises from **₦400 to ₦500** and weekly sales fall from **200 to 100**. What is the price elasticity of demand, using the old price and quantity?", "2",
     "% change in quantity = 50%. % change in price = 25%. 50 ÷ 25 = **2**.",
     {"0.5": (F(1, 2), "divides the wrong way round"), "1": (1, "divides the change of 100 by the change of 100"), "4": (4, "uses a fall of 100% in quantity")}, F(100, 200) / F(100, 400))
calc("medium", PE, "The price of a good rises from **₦50 to ₦70**, and the quantity bought falls from **20 kg to 16 kg**. What is the price elasticity of demand?", "0.5",
     "% change in quantity = 20%. % change in price = 40%. 20 ÷ 40 = **0.5**.",
     {"2": (2, "divides the wrong way round"), "0.2": (F(1, 5), "is the change in quantity divided by the change in price"), "0.8": (F(16, 20), "is the new quantity divided by the old")}, F(4, 20) / F(20, 50))
idea("medium", PE, "Demand for a trader's oranges is **elastic**. To earn more revenue, the trader should", "lower the price",
     "Quantity sold will rise by a **larger percentage** than the fall in price.",
     {"raise the price": "would lose so many buyers that revenue falls", "keep the price unchanged": "would not increase revenue", "sell fewer oranges": "would not increase revenue when demand is elastic"}, "Page 294")
idea("medium", PE, "The government wants to **raise revenue** from a tax on goods. It should tax goods whose demand is", "inelastic",
     "People keep on buying them even when the tax makes them **dearer**.",
     {"elastic": "would lead people to stop buying", "perfectly elastic": "would end all sales at the higher price", "zero at every price": "would bring in nothing"}, "Page 294")
calc("medium", PE, "The price elasticity of demand for fuel is **0.2**. If the price rises by **15%**, by what percentage will the quantity demanded **fall**?", "3%",
     "0.2 × 15% = **3%**.",
     {"75%": (75, "divides 15 by 0.2"), "15%": (15, "assumes unitary elasticity"), "0.3%": (F(3, 10), "puts the decimal point in the wrong place")}, F(2, 10) * 15)
calc("medium", PE, "A good has a price elasticity of demand of **2.5**. By what percentage must the price be cut to raise sales by **20%**?", "8%",
     "20 ÷ 2.5 = **8%**.",
     {"50%": (50, "multiplies 20 by 2.5"), "12.5%": (F(125, 10), "divides 2.5 by 0.2"), "20%": (20, "assumes unitary elasticity")}, 20 / F(5, 2))
idea("medium", PE, "Why is demand usually **more elastic in the long run**?", "Buyers have time to find substitutes",
     "For example, they may change to **solar power** when fuel stays dear.",
     {"Buyers forget the price of the good": "is false", "The good becomes a necessity over time": "would make demand less elastic", "The supply of the good becomes fixed": "is about supply"}, "Page 289")
idea("medium", PE, "A good that takes a **very small part** of a person's income, such as matches, tends to have", "inelastic demand",
     "A rise in its price is hardly **noticed**.",
     {"elastic demand": "is more usual for goods that take a large part of income", "perfectly elastic demand": "would mean that nobody buys after a small rise", "exceptional demand": "would mean that more is bought at a higher price"}, "Page 289")
idea("medium", PE, "Why is the demand for **cigarettes** inelastic?", "Smokers have formed a habit",
     "**Addiction** makes it hard to buy less when the price rises.",
     {"Cigarettes have many other uses": "would make demand more elastic", "Cigarettes take most of every family's income": "would make demand more elastic", "Cigarettes are given out free": "is false"}, "Page 289")
idea("medium", PE, "The price of a good rises, and the **total amount spent** on it does not change. Its price elasticity of demand is", "equal to one",
     "The fall in quantity exactly **balances** the rise in price.",
     {"greater than one": "would make total spending fall", "less than one": "would make total spending rise", "equal to zero": "would make total spending rise"}, "Pages 288 and 294")
idea("medium", PE, "Compared with the demand for **food as a whole**, the demand for one kind of food, such as yam, is", "more elastic",
     "Rice or garri can replace yam, but nothing can replace **food**.",
     {"less elastic": "is wrong because yam has close substitutes", "equally elastic": "ignores the substitutes for yam", "perfectly inelastic": "would mean that no substitutes exist"}, "Page 289")

# ======================= HARD =======================
calc("hard", PE, "Demand is $Q = 100 - 5P$. What is the price elasticity of demand at a price of **8** (ignoring the sign)?", "0.67",
     "At P = 8, Q = 60. Elasticity = 5 × $\\dfrac{8}{60}$ = **0.67**.",
     {"5": (5, "is the slope, not the elasticity"), "1.5": (F(3, 2), "divides the wrong way round"), "0.13": (F(8, 60), "forgets to multiply by 5")}, 5 * F(8, 60), rounded=True)
calc("hard", PE, "A cinema sells 500 tickets a day at **₦2,000**. Elasticity of demand is **1.6**. If the price is cut by **10%**, what will be the **new daily revenue**?", "₦1,044,000",
     "Tickets rise by 16% to 580, and the price falls to ₦1,800: 580 × 1,800 = **₦1,044,000**.",
     {"₦1,000,000": (1000000, "is the old revenue"), "₦900,000": (900000, "forgets that more tickets are sold"), "₦1,160,000": (1160000, "forgets that the price is lower")}, 500 * F(116, 100) * 1800)
calc("hard", PE, "When the price was **₦60**, 300 units were sold. A **20% cut** in price raised sales to **360**. What is the price elasticity of demand?", "1",
     "Quantity rose by $\\dfrac{60}{300} = 20\\%$, and 20 ÷ 20 = **1**.",
     {"3": (3, "divides 60 units by 20"), "5": (5, "divides 300 by 60"), "1.2": (F(360, 300), "is the new quantity divided by the old")}, F(60, 300) / F(20, 100))
idea("hard", PE, "Farmers have a **very good harvest**, yet their total income from yams falls. What does this suggest about the demand for yams?", "It is price inelastic",
     "The larger supply pushed the price down by a **greater percentage** than the rise in quantity sold.",
     {"It is price elastic": "would have raised their income", "It is unitary": "would have left their income unchanged", "It is perfectly elastic": "would have left the price unchanged and raised their income"}, "Pages 288 and 294")
idea("hard", PE, "On a **straight-line** demand curve, elasticity is", "different at every point",
     "It is high near the **price** axis and low near the **quantity** axis.",
     {"the same at every point": "is wrong because only the slope is constant", "always equal to one": "is true only at the mid-point", "always equal to zero": "is true only of a vertical line"}, "Page 288")
idea("hard", PE, "A bus company **raises its fares by 10%** and its total revenue goes up by 4%. What can be said about demand?", "It is inelastic, since passengers fell by less than 10%",
     "Revenue rises with price only when elasticity is **below 1**.",
     {"It is elastic, since revenue changed": "is wrong because revenue would have fallen", "It is unitary, since both figures rose": "is wrong because revenue would not have changed", "It is perfectly elastic, since fares rose": "is wrong because all passengers would have left"}, "Page 294")
calc("hard", PE, "The price elasticity of demand for a good is **0.4**, and 1,000 units are sold at **₦50**. The price goes up to **₦60**. How much is spent on the good now?", "₦55,200",
     "Price rose by 20%, so quantity falls by 8% to 920: 920 × 60 = **₦55,200**.",
     {"₦60,000": (60000, "forgets that fewer units are sold"), "₦50,000": (50000, "is the old amount spent"), "₦46,000": (46000, "uses the old price")}, 1000 * (1 - F(4, 10) * F(20, 100)) * 60)

paper.write(sys.argv[1])
