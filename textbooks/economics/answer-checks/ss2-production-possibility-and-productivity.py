r"""SS2 Production possibility and productivity questions (Essential Economics, Chapter 22, pages 233-239).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss2-production-possibility-and-productivity.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Production")
calc, idea = paper.calc, paper.idea

PP, TP, RS = "Basic Economic Concepts / Production possibility curve", "Total, average and marginal product", "Returns to scale and producer's equilibrium"

# ======================= EASY =======================
idea("easy", PP, "A curve showing the largest amounts of **two goods** a country can make with its resources is the", "production possibility curve",
     "It is also called the production possibility **frontier**.",
     {"demand curve": "shows how much is bought at each price", "total cost curve": "shows the cost of each output", "Lorenz curve": "shows how income is shared"}, "Page 233")
idea("easy", PP, "A point **inside** the production possibility curve shows that", "some resources are idle or wasted",
     "More of **both** goods could be made.",
     {"all resources are fully used": "is true of points on the curve", "the output cannot be reached": "is true of points outside the curve", "the country has no resources": "is false"}, "Page 234")
idea("easy", TP, "The **extra output** gained by employing one more worker is the", "marginal product",
     "It is the change in total product divided by the change in **labour**.",
     {"average product": "is total product divided by the number of workers", "total product": "is all the output produced", "fixed product": "is not a term used here"}, "Page 235")
calc("easy", TP, "Twenty workers produce **500** bags of rice. What is the **average product** of labour?", "25",
     "500 ÷ 20 = **25** bags a worker.",
     {"10,000": (10000, "multiplies instead of dividing"), "480": (480, "subtracts the workers from the output"), "520": (520, "adds the workers to the output")}, F(500, 20))
calc("easy", TP, "Total output rises from **60 to 72** units when a fifth worker is employed. What is the **marginal product** of the fifth worker?", "12",
     "72 − 60 = **12** units.",
     {"72": (72, "is the total product"), "14.4": (F(72, 5), "is the average product"), "132": (132, "adds the two totals")}, 72 - 60)
idea("easy", TP, "When marginal product is **zero**, total product is", "at its highest",
     "One more worker adds **nothing**, so output has stopped rising.",
     {"at its lowest": "is wrong because output has been rising up to that point", "equal to zero": "confuses total with marginal product", "rising fast": "happens when marginal product is large"}, "Page 235")
idea("easy", RS, "If all inputs are doubled and output **more than doubles**, the firm has", "increasing returns to scale",
     "The firm benefits from **economies of scale**.",
     {"decreasing returns to scale": "means that output rises by less than inputs", "constant returns to scale": "means that output rises at the same rate as inputs", "negative returns": "means that output falls"}, "Page 236")
idea("easy", PP, "The production possibility curve slopes **downwards** because", "more of one good means less of the other",
     "The amount given up is the **opportunity cost**.",
     {"prices always fall over time": "has nothing to do with the curve", "resources are unlimited": "is false. They are limited", "demand falls as price rises": "explains the demand curve"}, "Pages 233-234 and 237")

# ======================= MEDIUM =======================
calc("medium", PP, "The table shows what a country can produce in a year.\n\n| Option | A | B | C | D |\n|---|---|---|---|---|\n| Rice (tonnes) | 0 | 10 | 20 | 30 |\n| Cloth (bales) | 90 | 80 | 60 | 30 |\n\nWhat is the opportunity cost of moving from **B to C**?", "20 bales of cloth",
     "Cloth falls from 80 to 60, so **20** bales are given up for 10 more tonnes of rice.",
     {"60 bales of cloth": (60, "is the cloth still produced at C"), "10 bales of cloth": (10, "is the cost of moving from A to B"), "30 bales of cloth": (30, "is the cost of moving from C to D")}, 80 - 60)
idea("medium", PP, "Which of these would **shift** a country's production possibility curve **outwards**?", "Better technology",
     "The same resources can then produce **more** of both goods.",
     {"More unemployment": "moves the country to a point inside the curve", "The emigration of skilled workers": "shifts the curve inwards", "Moving along the curve": "changes the mix of goods only"}, "Page 237")
idea("medium", PP, "A point **outside** the production possibility curve can be reached only if", "the country's resources or technology improve",
     "With **present** resources, it is impossible to produce there.",
     {"the country closes some of its factories": "would reduce output", "the prices of the two goods fall": "does not change what can be made", "resources are used less efficiently": "moves output inside the curve"}, "Pages 234 and 237")
calc("medium", TP, "The table shows output on a farm of fixed size.\n\n| Workers | 1 | 2 | 3 | 4 | 5 |\n|---|---|---|---|---|---|\n| Total product (bags) | 10 | 24 | 39 | 50 | 55 |\n\nWhat is the **marginal product** of the **third** worker?", "15",
     "39 − 24 = **15** bags.",
     {"13": (13, "is the average product of three workers"), "39": (39, "is the total product"), "11": (11, "is the marginal product of the fourth worker")}, 39 - 24)
calc("medium", TP, "The **average product** of 8 workers is 30 units. When a ninth worker joins, total output becomes **261**. What is the marginal product of the ninth worker?", "21",
     "Total with 8 workers = 8 × 30 = 240, and 261 − 240 = **21**.",
     {"29": (29, "is the new average product"), "30": (30, "is the old average product"), "231": (231, "subtracts the average product from the new total")}, 261 - 8 * 30)
idea("medium", TP, "The **law of diminishing returns** says that as more workers are added to a fixed piece of land,", "the extra output from each new worker eventually falls",
     "Each worker has **less land** to work with.",
     {"total output falls from the very first worker": "is false, since output rises at first", "the land produces nothing after some years": "is not what the law says", "the wages of the workers always fall": "is about pay, not output"}, "Page 236")
idea("medium", TP, "Which condition is needed for the law of **diminishing returns** to work?", "At least one factor is fixed",
     "It is a **short-run** law.",
     {"All the factors are increased together": "describes returns to scale", "Technology improves every year": "is wrong because the law assumes constant technology", "No labour is employed at all": "would give no output"}, "Page 236")
idea("medium", TP, "When marginal product is **greater than** average product, average product is", "rising",
     "A new worker who produces more than the average **pulls the average up**.",
     {"falling": "happens when marginal product is below the average", "constant": "happens when the two are equal", "zero": "is wrong because output is positive"}, "Pages 235-236")
idea("medium", RS, "What is the difference between **returns to scale** and diminishing returns?", "All inputs change in the first, and only some in the second",
     "Returns to scale belong to the **long run**, when every input can be changed.",
     {"Only labour changes in the first, and all inputs in the second": "reverses the two", "The first is about prices, and the second about output": "is wrong because both are about output", "The first happens only on farms, and the second in factories": "is wrong because both can happen anywhere"}, "Page 236")
calc("medium", RS, "A firm uses 10 workers and 5 machines to make 100 units. With 20 workers and 10 machines it makes **180** units. By what **percentage** did output rise?", "80%",
     "Inputs rose by 100%, but output rose by only **80%**, so there are **decreasing** returns to scale.",
     {"100%": (100, "is the rise in inputs"), "180%": (180, "is the new output as a percentage of the old"), "44%": (F(80, 180) * 100, "divides by the new output")}, F(180 - 100, 100) * 100, rounded=True)
idea("medium", TP, "At which point should a sensible farmer **stop** adding workers, if they cost nothing?", "When marginal product becomes zero",
     "After that, each extra worker would **reduce** total output.",
     {"When marginal product starts to fall": "is too early, since output is still rising", "When average product is at its highest": "is too early, since output is still rising", "When marginal product is negative": "is too late, since output has begun to fall"}, "Pages 235-236")

# ======================= HARD =======================
calc("hard", TP, "The table is incomplete.\n\n| Workers | 1 | 2 | 3 | 4 |\n|---|---|---|---|---|\n| Average product | 12 | 15 | 16 | 14 |\n\nWhat is the marginal product of the **fourth** worker?", "8",
     "Total for 3 workers = 48. Total for 4 = 56. Marginal product = 56 − 48 = **8**.",
     {"14": (14, "is the average product of four workers"), "2": (2, "is the fall in average product"), "56": (56, "is the total product of four workers")}, 4 * 14 - 3 * 16)
calc("hard", TP, "The marginal products of five workers are **6, 10, 14, 8 and 2**. What is the **average product** of the five workers?", "8",
     "Total product = 6 + 10 + 14 + 8 + 2 = 40, and 40 ÷ 5 = **8**.",
     {"2": (2, "is the marginal product of the fifth worker"), "40": (40, "is the total product"), "14": (14, "is the highest marginal product")}, F(6 + 10 + 14 + 8 + 2, 5))
calc("hard", RS, "The marginal product of labour is **30** units and a worker costs **₦600**. The marginal product of a machine is **80** units. What must a machine cost for the firm to be in **equilibrium**?", "₦1,600",
     "In equilibrium, $\\dfrac{MP_L}{P_L} = \\dfrac{MP_K}{P_K}$: $\\dfrac{30}{600} = \\dfrac{80}{P_K}$, so P = **₦1,600**.",
     {"₦225": (225, "divides 600 by 80 and multiplies by 30"), "₦600": (600, "gives both factors the same price"), "₦2,400": (2400, "multiplies 30 by 80")}, F(600, 30) * 80)
idea("hard", RS, "The last naira spent on **labour** adds 5 units of output, and the last naira spent on **machines** adds 8 units. To produce more at the same total cost, the firm should", "use more machines and less labour",
     "It should move spending until the last naira adds the **same** output in each use.",
     {"use more labour and fewer machines": "moves money to where it adds less", "use less of both factors": "would reduce output", "leave everything as it is": "is wrong because output can still be increased"}, "Pages 236-237")
idea("hard", PP, "A production possibility curve is a **straight line**. What does this tell us about opportunity cost?", "It is constant",
     "Each extra unit of one good costs the **same** amount of the other.",
     {"It is increasing": "gives a curve bowed outwards from the origin", "It is zero": "would mean that nothing is given up", "It cannot be measured": "is false, since the slope measures it"}, "Pages 233-234")
idea("hard", PP, "A country decides to make more **machines** and fewer consumer goods this year. What is the likely effect on its production possibility curve in future?", "It shifts outwards further",
     "More **capital goods** today allow greater output tomorrow.",
     {"It shifts inwards at once": "is wrong because the stock of capital grows", "It becomes a vertical line": "is not an effect of more capital", "It is not affected at all": "ignores the effect of investment on growth"}, "Page 237")
calc("hard", TP, "The table shows output on a fixed plot of land.\n\n| Workers | 1 | 2 | 3 | 4 | 5 | 6 |\n|---|---|---|---|---|---|---|\n| Total product | 5 | 14 | 25 | 34 | 40 | 43 |\n\nWith which worker does marginal product **start to fall**?", "Worker 4",
     "Marginal products are 5, 9, 11, **9**, 6, 3. They fall from the **fourth** worker.",
     {"Worker 3": (3, "has the highest marginal product"), "Worker 5": (5, "comes after the fall has started"), "Worker 6": (6, "has the highest total product but not the first fall")}, next(i for i in range(2, 7) if [0, 5, 14, 25, 34, 40, 43][i] - [0, 5, 14, 25, 34, 40, 43][i - 1] < [0, 5, 14, 25, 34, 40, 43][i - 1] - [0, 5, 14, 25, 34, 40, 43][i - 2]))

paper.write(sys.argv[1])
