r"""SS2 Costs of production questions (Essential Economics, Chapter 23, pages 240-250).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss2-costs-of-production.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Cost and Revenue")
calc, idea = paper.calc, paper.idea

CC, SL, EA = "Cost concepts", "Short-run and long-run costs", "Economist's and accountant's views of cost"

# ======================= EASY =======================
idea("easy", CC, "Costs that **do not change** with the level of output are called", "fixed costs",
     "Examples are **rent** and the cost of machinery.",
     {"variable costs": "rise and fall with output", "marginal costs": "are the costs of one more unit", "prime costs": "are another name for variable costs"}, "Page 240")
idea("easy", CC, "Which of these is a **variable** cost to a bakery?", "Flour",
     "The more bread is baked, the more **flour** is needed.",
     {"Rent of the building": "is fixed, whatever the output", "Insurance of the oven": "is fixed, whatever the output", "The manager's yearly salary": "is fixed, whatever the output"}, "Page 240")
calc("easy", CC, "A firm has fixed costs of **₦20,000** and variable costs of **₦35,000**. What is its **total cost**?", "₦55,000",
     "Total cost = fixed cost + variable cost = **₦55,000**.",
     {"₦15,000": (15000, "subtracts instead of adding"), "₦35,000": (35000, "is only the variable cost"), "₦20,000": (20000, "is only the fixed cost")}, 20000 + 35000)
calc("easy", CC, "It costs **₦12,000** to make 40 cushions. What is the **average cost** of a cushion?", "₦300",
     "12,000 ÷ 40 = **₦300**.",
     {"₦480,000": (480000, "multiplies instead of dividing"), "₦11,960": (11960, "subtracts the number from the cost"), "₦30": (30, "divides by 400")}, F(12000, 40))
idea("easy", CC, "The extra cost of producing **one more unit** is the", "marginal cost",
     "It is the change in total cost divided by the change in **output**.",
     {"average cost": "is total cost divided by output", "fixed cost": "does not change with output", "sunk cost": "has already been spent and cannot be recovered"}, "Page 242")
idea("easy", SL, "The period in which **at least one factor** of production is fixed is the", "short run",
     "A firm may hire more workers but cannot quickly build a **new factory**.",
     {"long run": "is a period in which all factors can be changed", "financial year": "is a period used for accounts", "peak season": "is a time of high demand"}, "Page 244")
idea("easy", EA, "To an **economist**, the real cost of a thing is", "the next best alternative given up",
     "This is called **opportunity cost**.",
     {"only the money paid for it": "is the accountant's view", "the price of the cheapest brand": "is not a measure of cost", "the tax paid on it": "is only a part of its price"}, "Page 244")
idea("easy", EA, "Payments that a firm makes to **outsiders**, such as wages and rent, are", "explicit costs",
     "They appear in the **accounts** of the firm.",
     {"implicit costs": "are the costs of the owner's own resources", "social costs": "fall on the whole of society", "opportunity costs only": "is wrong because actual money is paid out"}, "Page 243")

# ======================= MEDIUM =======================
calc("medium", CC, "Total cost is **₦900** for 10 units and **₦960** for 11 units. What is the **marginal cost** of the 11th unit?", "₦60",
     "960 − 900 = **₦60**.",
     {"₦90": (90, "is the average cost of 10 units"), "₦87": (F(960, 11), "is about the average cost of 11 units"), "₦960": (960, "is the total cost of 11 units")}, 960 - 900, rounded=True)
calc("medium", CC, "A firm's total cost for 50 units is **₦8,000**, and its fixed cost is **₦3,000**. What is its **average variable cost**?", "₦100",
     "Variable cost = 8,000 − 3,000 = ₦5,000, and 5,000 ÷ 50 = **₦100**.",
     {"₦160": (160, "is the average total cost"), "₦60": (60, "is the average fixed cost"), "₦5,000": (5000, "is the total variable cost")}, F(8000 - 3000, 50))
idea("medium", CC, "As output rises, **average fixed cost**", "falls continuously",
     "The same fixed cost is **spread** over more and more units.",
     {"rises continuously": "is wrong because the fixed cost does not grow", "stays the same": "is true of total fixed cost, not of the average", "falls and then rises": "is the shape of average total cost"}, "Pages 242-243")
idea("medium", CC, "Where does the **marginal cost** curve cut the average cost curve?", "At the lowest point of average cost",
     "When marginal cost is **below** the average it pulls the average down, and when above it pushes it up.",
     {"At the highest point of average cost": "is wrong because the average cost curve is U-shaped", "At the point where output is zero": "is false", "At the lowest point of marginal cost": "is reached earlier, at a smaller output"}, "Pages 242-243")
idea("medium", SL, "A firm produces **nothing** for a month in the short run. Which costs must it still pay?", "Fixed costs",
     "**Rent and insurance** are due even when output is zero.",
     {"Variable costs": "are zero when nothing is produced", "Marginal costs": "arise only when output changes", "No costs at all": "is true only in the long run"}, "Page 244")
idea("medium", SL, "Why are there **no fixed costs** in the long run?", "The firm can change all its inputs",
     "It can move to a **larger or smaller** factory, or leave the industry.",
     {"The firm no longer pays for its inputs": "is false", "The government pays all the bills": "is false", "Output is always zero in the long run": "is false"}, "Page 244")
idea("medium", EA, "Ngozi runs a shop in **her own building** and could have rented it out for ₦400,000 a year. To an economist, this ₦400,000 is", "an implicit cost of the shop",
     "It is the income **given up** by using her own building.",
     {"an explicit cost of the shop": "is wrong because no money is paid out", "part of the shop's sales revenue": "is wrong because it was not earned by selling goods", "not a cost of any kind": "is how an accountant might see it"}, "Page 243")
calc("medium", EA, "In a year, a shop has sales of **₦5 million** and explicit costs of **₦3.5 million**. The owner gave up a job paying **₦1 million**. What is the **economic profit**?", "₦0.5 million",
     "5 − 3.5 − 1 = **₦0.5 million**. The accountant would report a profit of ₦1.5 million.",
     {"₦1.5 million": (F(3, 2), "is the accounting profit"), "₦2.5 million": (F(5, 2), "adds the lost salary instead of subtracting it"), "₦4 million": (4, "leaves out the explicit costs")}, 5 - F(7, 2) - 1)
idea("medium", CC, "Why does the **short-run average cost** curve have a U-shape?", "Costs fall at first, then rise as diminishing returns set in",
     "Spreading fixed cost lowers the average **at first**. Later, extra workers add less and less output.",
     {"The price of the product falls at first, and later it rises": "is about price, not cost", "Fixed cost falls at first, and then rises with every unit made": "is wrong because total fixed cost does not change", "The firm changes the size of its factory again and again": "is possible only in the long run"}, "Pages 241-243")
idea("medium", SL, "What causes the **long-run** average cost of a growing firm to fall?", "Economies of scale",
     "Large firms buy in **bulk** and use bigger machines.",
     {"Diminishing returns": "are a short-run cause of rising costs", "Diseconomies of scale": "make long-run average cost rise", "A rise in wages": "raises costs"}, "Page 244")
calc("medium", CC, "The table shows a firm's costs.\n\n| Output | 0 | 1 | 2 | 3 | 4 |\n|---|---|---|---|---|---|\n| Total cost (₦) | 50 | 80 | 100 | 130 | 180 |\n\nWhat is the **average fixed cost** at an output of **2** units?", "₦25",
     "Fixed cost is the total cost at zero output: ₦50. Then 50 ÷ 2 = **₦25**.",
     {"₦50": (50, "is the total fixed cost, or the average total cost at 2 units"), "₦20": (20, "is the marginal cost of the second unit"), "₦100": (100, "is the total cost of 2 units")}, F(50, 2))

# ======================= HARD =======================
calc("hard", CC, "The table shows a firm's costs.\n\n| Output | 2 | 3 | 4 | 5 |\n|---|---|---|---|---|\n| Total cost (₦) | 90 | 108 | 140 | 200 |\n\nAt which output is **average cost lowest**?", "4 units",
     "Average costs are ₦45, ₦36, **₦35** and ₦40.",
     {"3 units": (3, "gives an average of ₦36"), "2 units": (2, "gives the lowest total cost, but an average of ₦45"), "5 units": (5, "gives an average of ₦40")}, min(range(2, 6), key=lambda q: F([90, 108, 140, 200][q - 2], q)))
calc("hard", CC, "A firm's total cost is $C = 200 + 15Q$. What is its **average total cost** when it makes **40** units?", "20",
     "C = 200 + 600 = 800, and 800 ÷ 40 = **20**.",
     {"15": (15, "is the average variable cost"), "5": (5, "is the average fixed cost"), "800": (800, "is the total cost")}, F(200 + 15 * 40, 40))
calc("hard", CC, "At 20 units of output, average total cost is **₦50** and average variable cost is **₦38**. What is the firm's **total fixed cost**?", "₦240",
     "Average fixed cost = 50 − 38 = ₦12, and 12 × 20 = **₦240**.",
     {"₦12": (12, "is the average fixed cost"), "₦760": (760, "is the total variable cost"), "₦1,000": (1000, "is the total cost")}, (50 - 38) * 20)
calc("hard", CC, "A firm makes 10 units at an average cost of **₦30**. When it makes 11 units, the average cost falls to **₦29**. What is the **marginal cost** of the 11th unit?", "₦19",
     "Total costs: 10 × 30 = ₦300 and 11 × 29 = ₦319. Marginal cost = **₦19**.",
     {"₦1": (1, "is the fall in average cost"), "₦29": (29, "is the new average cost"), "₦30": (30, "is the old average cost")}, 11 * 29 - 10 * 30)
idea("hard", SL, "In the short run, a firm's price **does not cover its average total cost** but is above its average variable cost. What should the firm do?", "Keep producing, since part of the fixed cost is covered",
     "If it closed, it would lose **all** of its fixed cost.",
     {"Close at once, since it is making a loss": "is wrong because closing would make the loss larger", "Raise its fixed cost until it equals the price": "would increase the loss", "Produce less until variable cost is zero": "is the same as closing"}, "Page 244")
idea("hard", EA, "A firm earns **zero economic profit**. Why do its owners stay in business?", "They earn as much as in their next best alternative",
     "This is called **normal profit**, and it is counted as part of cost.",
     {"They are making no money of any kind": "is wrong because all costs, including their own reward, are covered", "They are not allowed to close the firm": "is false", "They earn far more than in any other business": "would be a positive economic profit"}, "Pages 243-244")
idea("hard", SL, "When a very large firm finds that its **long-run average cost is rising**, the most likely reason is", "difficulty in managing so large a business",
     "Poor communication and slow decisions are **diseconomies of scale**.",
     {"the spreading of fixed costs over more units": "lowers average cost in the short run", "the buying of materials in bulk": "is an economy of scale", "the use of larger and faster machines": "is an economy of scale"}, "Page 244")

paper.write(sys.argv[1])
