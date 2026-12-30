r"""SS2 Changes and types of demand and supply questions (Essential Economics, Chapter 21, pages 222-232).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss2-changes-and-types-of-demand-and-supply.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Demand")
calc, idea = paper.calc, paper.idea

SH, TY, EX = "Movements and shifts of the demand curve", "Types of demand", "Exceptional demand"
SS, TS = "Supply / Movements and shifts of the supply curve", "Supply / Types of supply"

# ======================= EASY =======================
idea("easy", TY, "Goods that are **used together**, such as cars and petrol, are in", "joint demand",
     "They are also called **complementary** goods.",
     {"competitive demand": "is the demand for goods that can replace one another", "composite demand": "is the demand for one good with several uses", "exceptional demand": "is demand that does not follow the law of demand"}, "Page 225")
idea("easy", TY, "Butter and margarine can **replace each other**. They are in", "competitive demand",
     "Such goods are called **substitutes**.",
     {"joint demand": "is the demand for goods used together", "derived demand": "is the demand for something because of what it helps to make", "composite demand": "is the demand for one good with several uses"}, "Page 225")
idea("easy", TY, "The demand for bricklayers rises because people want **more houses**. This is", "derived demand",
     "Labour is wanted for the **goods it helps to produce**.",
     {"joint demand": "is the demand for goods used together", "competitive demand": "is the demand for goods that replace one another", "exceptional demand": "is demand that does not follow the law of demand"}, "Page 225")
idea("easy", SH, "A movement **along** a demand curve is caused by a change in", "the price of the good itself",
     "Other causes **shift** the whole curve.",
     {"consumers' income": "shifts the curve", "the taste of consumers": "shifts the curve", "the size of the population": "shifts the curve"}, "Page 226")
idea("easy", SH, "When demand **increases**, the demand curve shifts", "to the right",
     "More is bought at **every price**.",
     {"to the left": "shows a decrease in demand", "along itself": "is a movement caused by a change in price", "to the vertical axis": "would mean that nothing is bought"}, "Page 227")
idea("easy", TS, "Beef and hides come from the **same animal**. They are in", "joint supply",
     "More beef means **more hides** as well.",
     {"competitive supply": "means that producing more of one good leaves less for the other", "joint demand": "is about goods used together", "derived demand": "is about why something is wanted"}, "Page 225")
idea("easy", SS, "When supply **decreases**, the supply curve shifts", "to the left",
     "Less is offered for sale at **every price**.",
     {"to the right": "shows an increase in supply", "along itself": "is a movement caused by a change in price", "to a circle": "is meaningless"}, "Page 230")
idea("easy", EX, "An **exceptional** (abnormal) demand curve usually slopes", "upwards from left to right",
     "It shows more being bought as the **price rises**.",
     {"downwards from left to right": "is the shape of a normal demand curve", "straight along the quantity axis": "would mean a price of zero", "in a circle": "is not a demand curve"}, "Pages 227-228")

# ======================= MEDIUM =======================
idea("medium", SH, "The price of rice **falls from ₦2,000 to ₦1,500** and people buy more. What has happened?", "The quantity demanded has increased",
     "This is a movement **down** the same demand curve.",
     {"Demand has increased": "would mean a shift of the curve, caused by something other than price", "Demand has decreased": "is wrong because more is bought", "The demand curve has shifted right": "is wrong because only the price of rice changed"}, "Page 226")
idea("medium", SH, "Which of these would **shift** the demand curve for umbrellas to the right?", "The start of the rainy season",
     "More umbrellas are wanted at the **same price**.",
     {"A fall in the price of umbrellas": "causes a movement along the curve", "A rise in the price of umbrellas": "causes a movement along the curve", "A long dry season": "shifts the curve to the left"}, "Pages 224 and 227")
idea("medium", SS, "A new machine **cuts the cost** of making shoes. The supply curve of shoes", "shifts to the right",
     "Producers now offer more at **each price**.",
     {"shifts to the left": "is the effect of a rise in costs", "stays where it is": "is wrong because costs are a condition of supply", "becomes the demand curve": "is meaningless"}, "Pages 224 and 230")
idea("medium", SS, "Farmers offer more beans because the **price of beans has gone up**. This is", "an increase in quantity supplied",
     "It is a movement **up** the same supply curve.",
     {"an increase in supply": "would need a change in something other than price", "a decrease in supply": "is wrong because more is offered", "a change in demand": "is about buyers, not farmers"}, "Page 229")
idea("medium", TY, "Wool is used for making **cloth, carpets and blankets**. The demand for wool is", "composite",
     "A good with **several uses** has a composite demand.",
     {"competitive": "describes the demand for substitutes", "exceptional": "describes demand that rises with price", "joint": "describes the demand for goods used together"}, "Page 225")
idea("medium", TY, "The price of **petrol** rises sharply. What is likely to happen to the demand for large cars?", "It falls, since cars need petrol",
     "Cars and petrol are **complements**.",
     {"It rises, since cars replace petrol": "treats the two as substitutes", "It rises, since petrol is scarce": "is wrong because dearer petrol makes cars costlier to run", "It stays the same in every case": "ignores the link between the two"}, "Page 225")
idea("medium", TY, "The price of **tea** rises. What is likely to happen to the demand for coffee, a substitute?", "It increases",
     "Some tea drinkers **switch** to coffee.",
     {"It decreases": "would be true if the two were complements", "It becomes zero": "is wrong because coffee is now relatively cheaper", "It does not change": "ignores the fact that they are substitutes"}, "Page 225")
idea("medium", TS, "A farmer can grow **maize or cassava** on the same land. If more maize is grown, less cassava is supplied. The two crops are in", "competitive supply",
     "They compete for the **same resources**.",
     {"joint supply": "means that they are produced together from one source", "composite supply": "is supply from several sources to meet one want", "joint demand": "is about goods used together by consumers"}, "Page 226")
idea("medium", EX, "Some rich people buy **more** of a gold watch when its price goes up, to show off their wealth. Such goods are called", "articles of ostentation",
     "They are also called **Veblen** goods.",
     {"Giffen goods": "are cheap staple foods bought by the poor", "complementary goods": "are used together", "public goods": "are provided for everybody"}, "Page 228")
idea("medium", EX, "People buy **more fuel today** although its price has risen, because they think it will rise again tomorrow. This exception to the law of demand is caused by", "expectation of future price changes",
     "Buyers want to **avoid** paying even more later.",
     {"the desire to show off": "applies to luxury goods", "the use of fuel with cars": "is joint demand", "a fall in people's incomes": "would reduce buying"}, "Page 228")
idea("medium", SS, "The government **raises the tax** on cigarette producers. What happens in the cigarette market?", "The supply curve shifts to the left",
     "The tax **adds to costs**, so less is supplied at each price.",
     {"The supply curve shifts to the right": "is the effect of a subsidy", "The demand curve shifts to the right": "is wrong because buyers do not want more", "There is a movement down the supply curve": "is caused by a fall in price"}, "Page 230")

# ======================= HARD =======================
idea("hard", EX, "A poor family spends most of its income on **garri**. When garri becomes dearer, the family gives up meat and buys **even more garri**. To this family, garri is a", "Giffen good",
     "The rise in price makes the family so much **poorer** that it can no longer afford better food.",
     {"luxury good": "is bought mostly by richer people", "complementary good": "is used together with another good", "free good": "has no price"}, "Page 228")
idea("hard", SH, "Which pair of events **both** shift the demand curve for a normal good to the **right**?", "A rise in income and a rise in the price of a substitute",
     "Each makes people want more of the good at the **same price**.",
     {"A fall in the good's price and a rise in income": "includes a change in the good's own price, which causes a movement", "A fall in income and a fall in population": "both shift the curve to the left", "A rise in income and a rise in the price of a complement": "pull in opposite directions"}, "Pages 224 and 227")
calc("hard", SH, "Demand for sachet water is $Q = 80 - 2P$. After an advertising campaign it becomes $Q = 110 - 2P$. At a price of **₦20**, how many **more** sachets are demanded?", "30",
     "Before: 80 − 40 = 40. After: 110 − 40 = 70. Increase = **30**.",
     {"40": (40, "is the old quantity"), "70": (70, "is the new quantity"), "110": (110, "adds the two quantities")}, (110 - 2 * 20) - (80 - 2 * 20))
idea("hard", TS, "The demand for **beef** rises, so more cattle are slaughtered. What is the likely effect on the market for **leather**, if demand for leather is unchanged?", "Supply rises and the price falls",
     "Hides are in **joint supply** with beef, so more beef brings more hides.",
     {"Supply falls and the price rises": "treats the two as being in competitive supply", "Demand rises and the price rises": "is wrong because demand for leather is unchanged", "Nothing changes in the market": "ignores the link between beef and hides"}, "Page 225")
idea("hard", SS, "Above a certain wage, a worker decides to work **fewer hours** and enjoy more leisure. The worker's supply curve of labour is therefore", "backward-bending",
     "At high wages, the worker can reach the **target income** in less time.",
     {"perfectly elastic": "would mean any number of hours at one wage", "downward-sloping at all wages": "is wrong because hours rise with wages at first", "horizontal at every wage": "is wrong because hours change with the wage"}, "Page 231")
idea("hard", SS, "The supply curve of **land** in a town centre is nearly vertical. This means that", "a higher price brings little or no extra land",
     "The amount of land is **fixed**, so its supply is perfectly inelastic.",
     {"a higher price brings a great deal of extra land": "describes an elastic supply", "land is supplied free of charge": "is false", "landowners supply less land as its price rises": "describes a backward-bending curve"}, "Page 231")
idea("hard", TY, "Bread is the main product made from flour. A new fashion for **noodles** makes people eat less bread. How is the baker's demand for ovens affected, and **why**?", "It falls, because ovens are wanted for making bread",
     "The demand for ovens is **derived** from the demand for bread.",
     {"It rises, because ovens and noodles are complements": "is false, since noodles are not baked at home", "It rises, because bread and ovens are substitutes": "is false", "It is unchanged, because ovens are capital goods": "ignores the fact that demand for capital goods is derived"}, "Page 225")

paper.write(sys.argv[1])
