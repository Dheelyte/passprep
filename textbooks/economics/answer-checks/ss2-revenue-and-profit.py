r"""SS2 Revenue and profit questions (Essential Economics, Chapters 23 and 24, pages 246-253).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss2-revenue-and-profit.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Cost and Revenue")
calc, idea = paper.calc, paper.idea

RE, CC, SL = "Revenue concepts", "Cost concepts", "Short-run and long-run costs"

# ======================= EASY =======================
calc("easy", RE, "A trader sells **60** mugs at **₦400** each. What is the **total revenue**?", "₦24,000",
     "Total revenue = price × quantity = 400 × 60 = **₦24,000**.",
     {"₦460": (460, "adds instead of multiplying"), "₦2,400": (2400, "has one zero too few"), "₦400": (400, "is the average revenue")}, 400 * 60)
idea("easy", RE, "Total revenue divided by the **quantity sold** is", "average revenue",
     "It is the same as the **price** of the good, if every unit is sold at one price.",
     {"marginal revenue": "is the revenue from one more unit", "total profit": "is total revenue minus total cost", "average cost": "is total cost divided by output"}, "Page 251")
idea("easy", RE, "The addition to total revenue from selling **one more unit** is", "marginal revenue",
     "It is the change in total revenue divided by the change in **quantity sold**.",
     {"average revenue": "is total revenue divided by quantity", "marginal cost": "is the cost of one more unit", "net revenue": "is not the name for this change"}, "Page 252")
calc("easy", RE, "A firm's total revenue is **₦90,000** and its total cost is **₦65,000**. What is its **profit**?", "₦25,000",
     "Profit = total revenue − total cost = **₦25,000**.",
     {"₦155,000": (155000, "adds the two"), "₦90,000": (90000, "ignores the cost"), "₦65,000": (65000, "is the total cost")}, 90000 - 65000)
idea("easy", RE, "A firm makes a **loss** when", "total cost is greater than total revenue",
     "The loss is the **difference** between the two.",
     {"total revenue is greater than total cost": "gives a profit", "total revenue equals total cost": "is the break-even point", "price is greater than average cost": "gives a profit"}, "Page 251")
idea("easy", RE, "At the **break-even point**, a firm makes", "neither profit nor loss",
     "Total revenue is exactly **equal** to total cost.",
     {"its highest profit": "happens where marginal cost equals marginal revenue", "its largest loss": "is wrong because there is no loss", "no sales at all": "is wrong because the firm is selling goods"}, "Pages 249 and 251")
calc("easy", RE, "Total revenue rises from **₦900 to ₦950** when a tenth bag is sold. What is the **marginal revenue** of the tenth bag?", "₦50",
     "950 − 900 = **₦50**.",
     {"₦95": (95, "is the average revenue"), "₦950": (950, "is the total revenue"), "₦1,850": (1850, "adds the two totals")}, 950 - 900)
calc("easy", RE, "A firm earns **₦48,000** from selling **120** plates. What is its **average revenue**?", "₦400",
     "48,000 ÷ 120 = **₦400**.",
     {"₦47,880": (47880, "subtracts instead of dividing"), "₦40": (40, "has one zero too few"), "₦4,000": (4000, "has one zero too many")}, F(48000, 120))

# ======================= MEDIUM =======================
idea("medium", RE, "A firm makes its **greatest profit** at the output where", "marginal cost equals marginal revenue",
     "Marginal cost must also be **rising** at that point.",
     {"total revenue is highest": "ignores cost", "average cost is lowest": "ignores revenue", "marginal revenue is zero": "is where total revenue is highest, not profit"}, "Pages 249 and 252")
calc("medium", RE, "The table shows a firm's sales.\n\n| Quantity | 1 | 2 | 3 | 4 |\n|---|---|---|---|---|\n| Price (₦) | 20 | 18 | 16 | 14 |\n\nWhat is the **marginal revenue** of the **third** unit?", "₦12",
     "Total revenue of 2 = ₦36 and of 3 = ₦48. Marginal revenue = **₦12**.",
     {"₦16": (16, "is the price, or average revenue, of 3 units"), "₦48": (48, "is the total revenue of 3 units"), "₦2": (2, "is the fall in price")}, 3 * 16 - 2 * 18)
idea("medium", RE, "A firm in perfect competition sells **every unit at the same price**. Its marginal revenue is therefore", "equal to its average revenue",
     "Each extra unit adds exactly the **market price**.",
     {"less than its average revenue": "is true of a monopolist, who must cut the price to sell more", "greater than its average revenue": "is wrong because each unit brings in only the price", "always equal to zero": "is wrong because each unit is sold for money"}, "Pages 249 and 252")
idea("medium", RE, "Why is a **monopolist's** marginal revenue less than its price?", "It must lower the price on all units to sell more",
     "The gain from the extra unit is partly lost on the **other units**.",
     {"It pays more tax than other firms do": "is not the reason", "It can sell only one unit in each period": "is false", "It never knows what its customers will pay": "is not the reason"}, "Page 252")
idea("medium", RE, "When **total revenue** is at its highest, marginal revenue is", "zero",
     "One more unit then adds **nothing** to revenue.",
     {"at its highest": "is wrong because marginal revenue has been falling", "equal to price": "is true in perfect competition, where total revenue keeps rising", "negative": "is the case once total revenue has begun to fall"}, "Page 252")
calc("medium", RE, "A firm sells 200 units at **₦50** each. Its average total cost is **₦42**. What is its **profit**?", "₦1,600",
     "Profit = (50 − 42) × 200 = **₦1,600**.",
     {"₦8": (8, "is the profit on one unit"), "₦10,000": (10000, "is the total revenue"), "₦8,400": (8400, "is the total cost")}, (50 - 42) * 200)
calc("medium", RE, "A baker has fixed costs of **₦30,000** a week. Each cake costs **₦700** to make and sells for **₦1,200**. How many cakes must be sold to **break even**?", "60",
     "Each cake gives 1,200 − 700 = ₦500 towards fixed cost: 30,000 ÷ 500 = **60**.",
     {"25": (25, "divides the fixed cost by the selling price"), "43": (F(30000, 700), "divides the fixed cost by the cost of a cake"), "16": (F(30000, 1900), "adds the price and the cost of a cake")}, F(30000, 1200 - 700), rounded=True)
idea("medium", RE, "At the present output, marginal revenue is **₦80** and marginal cost is **₦60**. To increase its profit, the firm should", "produce more",
     "Each extra unit adds **₦20** more to revenue than to cost.",
     {"produce less": "would give up units that add to profit", "leave output unchanged": "is right only when the two are equal", "close down": "is wrong because extra output is adding to profit"}, "Pages 249 and 252")
idea("medium", RE, "What is **normal profit**?", "The least profit that keeps a firm in business",
     "It is earned where total revenue **equals** total cost, since economists count it as a cost.",
     {"The highest profit a firm can ever make": "describes maximum profit", "Any profit above total cost": "describes abnormal (supernormal) profit", "The profit left after paying dividends": "is retained profit"}, "Pages 247 and 249")
idea("medium", RE, "Price is **above** average total cost. What kind of profit is the firm making?", "Supernormal profit",
     "It is also called **abnormal** or economic profit.",
     {"Normal profit": "is made when price equals average total cost", "No profit but a loss": "happens when price is below average total cost", "Zero revenue": "is wrong because goods are being sold"}, "Page 249")
idea("medium", SL, "In the short run, a firm should **shut down** when the price is below its", "average variable cost",
     "It cannot even cover the cost of **labour and materials**.",
     {"average total cost": "is not enough, since it may still cover part of its fixed cost", "marginal revenue": "is not a cost", "average fixed cost": "must be paid whether or not it produces"}, "Pages 244 and 253")

# ======================= HARD =======================
calc("hard", RE, "The table shows a firm's position.\n\n| Output | 1 | 2 | 3 | 4 | 5 |\n|---|---|---|---|---|---|\n| Total revenue (₦) | 40 | 80 | 120 | 160 | 200 |\n| Total cost (₦) | 50 | 75 | 95 | 125 | 175 |\n\nAt which output is **profit highest**?", "4 units",
     "Profits are −₦10, ₦5, ₦25, **₦35** and ₦25.",
     {"5 units": (5, "gives the highest revenue, but a profit of only ₦25"), "3 units": (3, "gives a profit of only ₦25"), "2 units": (2, "gives a profit of only ₦5")}, max(range(1, 6), key=lambda q: 40 * q - [50, 75, 95, 125, 175][q - 1]))
calc("hard", RE, "Demand is $P = 100 - 2Q$. What is **total revenue** when 15 units are sold?", "1,050",
     "P = 100 − 30 = 70, and 70 × 15 = **1,050**.",
     {"70": (70, "is the price"), "1,500": (1500, "uses a price of 100"), "970": (970, "subtracts 30 from 1,000")}, (100 - 2 * 15) * 15)
calc("hard", RE, "A firm has $TR = 60Q$ and $TC = 400 + 20Q$. At what output does it **break even**?", "10",
     "60Q = 400 + 20Q, so 40Q = 400 and Q = **10**.",
     {"5": (5, "adds 60 and 20 before dividing"), "20": (20, "divides 400 by 20"), "40": (40, "is the gain on each unit")}, F(400, 60 - 20))
calc("hard", RE, "A firm sells at a constant price of **₦25**. Its costs are:\n\n| Output | 10 | 11 | 12 | 13 |\n|---|---|---|---|---|\n| Total cost (₦) | 180 | 200 | 225 | 255 |\n\nWhat is its **highest** profit?", "₦75",
     "Profits: ₦70, ₦75, **₦75** and ₦70. The marginal cost of the 12th unit (₦25) equals the price.",
     {"₦70": (70, "is the profit at 10 or 13 units"), "₦300": (300, "is the total revenue at 12 units"), "₦25": (25, "is the price")}, max(25 * q - c for q, c in zip((10, 11, 12, 13), (180, 200, 225, 255))))
idea("hard", RE, "A shop **cuts its price** and total revenue falls. What must be true of demand for its goods?", "It is price inelastic",
     "The quantity sold rose by a smaller percentage than the **fall in price**.",
     {"It is price elastic": "would make total revenue rise", "It has unit elasticity": "would leave total revenue unchanged", "It is perfectly elastic": "would bring in every buyer in the market"}, "Pages 251 and 294")
idea("hard", RE, "Marginal cost **equals** marginal revenue at two outputs: 20 units, where marginal cost is falling, and 90 units, where it is rising. Where is profit greatest?", "At 90 units, since marginal cost is rising",
     "At 20 units, each further unit would still **add** more to revenue than to cost.",
     {"At 20 units, since costs are falling": "is wrong because more output would add to profit", "At both, since the two are equal at each": "ignores the need for marginal cost to be rising", "At neither, since they should never be equal": "is false"}, "Page 249")
calc("hard", CC, "The table shows a firm's costs.\n\n| Output | 0 | 1 | 2 | 3 |\n|---|---|---|---|---|\n| Total cost (₦) | 7 | 12 | 14 | 17 |\n\nIf each unit sells for **₦10**, what is the **profit** at 3 units?", "₦13",
     "Revenue = 3 × 10 = ₦30, and 30 − 17 = **₦13**.",
     {"₦20": (20, "ignores the fixed cost of ₦7"), "₦7": (7, "is the fixed cost"), "₦30": (30, "is the total revenue")}, 3 * 10 - 17)

paper.write(sys.argv[1])
