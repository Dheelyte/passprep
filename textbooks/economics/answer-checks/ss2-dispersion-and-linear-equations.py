r"""SS2 Measures of dispersion and linear equations questions (Essential Economics, Chapter 20, pages 213-221).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss2-dispersion-and-linear-equations.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Tools of Economic Analysis")
calc, idea = paper.calc, paper.idea

from math import sqrt
DI, LI = "Measures of dispersion", "Linear equations in economics"

# ======================= EASY =======================
calc("easy", DI, "The daily sales of a kiosk, in thousands of naira, were **12, 7, 15, 9 and 20**. What is the **range**?", "13",
     "Range = highest − lowest = 20 − 7 = **13**.",
     {"8": (20 - 12, "subtracts the first figure from the highest"), "20": (20, "is only the highest value"), "27": (27, "adds the highest and the lowest")}, max(12, 7, 15, 9, 20) - min(12, 7, 15, 9, 20))
idea("easy", DI, "Measures of **dispersion** show how", "spread out a set of figures is",
     "Two groups can have the same mean but a very different **spread**.",
     {"large a sample must be": "is a question of sampling", "often the mode appears": "is a frequency", "central the mean is": "is about averages, not spread"}, "Page 218")
idea("easy", DI, "The square root of the **variance** is the", "standard deviation",
     "It is in the **same units** as the data.",
     {"mean deviation": "is the average distance from the mean, ignoring signs", "range": "is the highest value minus the lowest", "median": "is the middle value"}, "Page 218")
calc("easy", DI, "The variance of a set of prices is **49**. What is the **standard deviation**?", "7",
     "$\\sqrt{49} =$ **7**.",
     {"24.5": (F(49, 2), "divides by 2 instead of taking the square root"), "49": (49, "is the variance itself"), "2401": (49 ** 2, "squares the variance")}, sqrt(49))
calc("easy", LI, "The cost of $q$ loaves is given by $C = 50 + 20q$. What is the cost of **10** loaves?", "250",
     "C = 50 + 20 × 10 = **250**.",
     {"200": (200, "leaves out the 50"), "700": (700, "adds 50 and 20 before multiplying by 10"), "80": (80, "adds 50, 20 and 10")}, 50 + 20 * 10)
calc("easy", LI, "If $2P + 4 = 20$, what is $P$?", "8",
     "2P = 16, so P = **8**.",
     {"12": (12, "adds 4 to 20 before dividing"), "16": (16, "forgets to divide by 2"), "10": (10, "ignores the 4")}, F(20 - 4, 2))
idea("easy", LI, "The graph of a **linear equation** is a", "straight line",
     "That is why demand and supply equations such as $Q = 40 - 2P$ are easy to **draw**.",
     {"circle": "comes from a different kind of equation", "U-shaped curve": "comes from a quadratic equation", "zigzag line": "is not the graph of one linear equation"}, "Page 213")
idea("easy", DI, "Which measure of dispersion uses **only two** of the values in a set?", "The range",
     "It uses the **highest and the lowest** values only.",
     {"The variance": "uses every value", "The standard deviation": "uses every value", "The mean deviation": "uses every value"}, "Page 218")

# ======================= MEDIUM =======================
calc("medium", DI, "Find the **variance** of the numbers **2, 4, 6, 8, 10**.", "8",
     "Mean = 6. Squared deviations: 16 + 4 + 0 + 4 + 16 = 40, and 40 ÷ 5 = **8**.",
     {"40": (40, "is the sum of the squared deviations"), "6": (6, "is the mean"), "2.8": (sqrt(8), "is the standard deviation")}, pvariance([2, 4, 6, 8, 10]), rounded=True)
calc("medium", DI, "What is the **mean deviation** of **3, 5, 7, 9, 11**?", "2.4",
     "Mean = 7. Distances from it: 4 + 2 + 0 + 2 + 4 = 12, and 12 ÷ 5 = **2.4**.",
     {"0": (0, "adds the deviations with their signs, which always gives zero"), "12": (12, "is the sum of the distances"), "7": (7, "is the mean")}, F(sum(abs(x - 7) for x in (3, 5, 7, 9, 11)), 5))
calc("medium", DI, "Find the **standard deviation** of **1, 3, 5, 7, 9**, correct to one decimal place.", "2.8",
     "Mean = 5. Squared deviations: 16 + 4 + 0 + 4 + 16 = 40. $\\sqrt{40 \\div 5} = \\sqrt{8} =$ **2.8**.",
     {"8.0": (8, "is the variance"), "6.3": (sqrt(40), "forgets to divide by 5"), "5.0": (5, "is the mean")}, pstdev([1, 3, 5, 7, 9]), rounded=True)
idea("medium", DI, "Two traders have the same average daily profit, but trader X's profits have a **larger standard deviation**. What does this mean?", "X's profits vary more from day to day",
     "A small standard deviation means that figures lie **close to the mean**.",
     {"X earns more profit in total": "is wrong because the averages are equal", "X's profits are the same every day": "would give a standard deviation of zero", "X always makes a loss": "is wrong because the averages are equal"}, "Pages 218-220")
idea("medium", DI, "Why is the **range** often a poor measure of dispersion?", "One extreme value can change it greatly",
     "It ignores all the values **between** the highest and the lowest.",
     {"It is very difficult to calculate": "is false, since it needs one subtraction", "It uses every value in the set": "is false, since it uses only two", "It is always equal to the mean": "is false"}, "Page 218")
calc("medium", LI, "Solve the equations $x + y = 13$ and $x - y = 5$. What is $x$?", "9",
     "Adding the equations gives 2x = 18, so x = **9** (and y = 4).",
     {"4": (4, "is the value of y"), "18": (18, "forgets to divide by 2"), "8": (8, "subtracts 5 from 13")}, F(13 + 5, 2))
calc("medium", LI, "Three pens and two books cost **₦1,900**. One pen and two books cost **₦1,300**. How much does **one pen** cost?", "₦300",
     "Subtracting: 2 pens cost ₦600, so one pen costs **₦300**. (One book costs ₦500.)",
     {"₦600": (600, "is the cost of two pens"), "₦500": (500, "is the cost of one book"), "₦380": (380, "divides ₦1,900 by five items")}, F(1900 - 1300, 2))
calc("medium", LI, "Demand is $Q = 100 - 4P$. At what price will **60** units be demanded?", "10",
     "60 = 100 − 4P, so 4P = 40 and P = **10**.",
     {"40": (40, "forgets to divide by 4"), "15": (15, "divides 60 by 4"), "25": (25, "is the price at which nothing is demanded")}, F(100 - 60, 4))
calc("medium", LI, "A taxi charges a **fixed fee of ₦500** plus **₦150 a kilometre**. A passenger pays ₦2,750. How long was the trip?", "15 km",
     "2,750 − 500 = 2,250, and 2,250 ÷ 150 = **15 km**.",
     {"18.3 km": (F(2750, 150), "ignores the fixed fee"), "5.5 km": (F(2750, 500), "divides by the fixed fee"), "4.2 km": (F(2750, 650), "adds the fixed fee and the rate for one kilometre")}, F(2750 - 500, 150), rounded=True)
calc("medium", DI, "The lower quartile of a set of wages is **₦32,000** and the upper quartile is **₦58,000**. What is the **interquartile range**?", "₦26,000",
     "58,000 − 32,000 = **₦26,000**.",
     {"₦13,000": (13000, "is half of it, called the semi-interquartile range"), "₦45,000": (45000, "is the mid-point of the two quartiles"), "₦90,000": (90000, "adds the two quartiles")}, 58000 - 32000)
idea("medium", DI, "If all the workers in a firm earn **exactly the same wage**, the standard deviation of their wages is", "zero",
     "No wage is any **distance** from the mean.",
     {"one": "is wrong because there is no spread at all", "equal to the wage": "is wrong because the wage is the mean", "equal to the number of workers": "is wrong because the number of workers is not a spread"}, "Pages 218-219")

# ======================= HARD =======================
calc("hard", DI, "The table shows the number of goods sold by 10 shops.\n\n| Goods sold ($x$) | 2 | 4 | 6 |\n|---|---|---|---|\n| Number of shops ($f$) | 3 | 4 | 3 |\n\nFind the **variance**.", "2.4",
     "Mean = 40 ÷ 10 = 4. Σf(x − 4)² = 3 × 4 + 0 + 3 × 4 = 24, and 24 ÷ 10 = **2.4**.",
     {"24": (24, "forgets to divide by the 10 shops"), "8": (8, "divides by 3, the number of columns"), "1.5": (sqrt(F(12, 5)), "is the standard deviation")}, pvariance([2] * 3 + [4] * 4 + [6] * 3), rounded=True)
calc("hard", DI, "Every worker in a firm receives a **₦5,000 rise**. Before the rise, the mean wage was ₦60,000 and the standard deviation ₦8,000. What is the **new standard deviation**?", "₦8,000",
     "Every wage moves up by the same amount, so the **spread** does not change.",
     {"₦13,000": (13000, "adds the rise to the standard deviation"), "₦65,000": (65000, "is the new mean"), "₦3,000": (3000, "subtracts the rise")}, 8000)
calc("hard", DI, "The mean of **4, 7, $k$, 9, 10** is 8. What is the **variance**?", "5.2",
     "k = 40 − 30 = 10. Squared deviations: 16 + 1 + 4 + 1 + 4 = 26, and 26 ÷ 5 = **5.2**.",
     {"26": (26, "is the sum of the squared deviations"), "10": (10, "is the value of k"), "2.3": (sqrt(F(26, 5)), "is the standard deviation")}, pvariance([4, 7, 10, 9, 10]), rounded=True)
calc("hard", LI, "A trader buys $n$ eggs at **₦100** each. **Ten** break, and the rest are sold at **₦150** each. The profit is **₦2,500**. How many eggs were bought?", "80",
     "150(n − 10) − 100n = 2,500, so 50n = 4,000 and n = **80**.",
     {"50": (50, "forgets the loss on the broken eggs"), "70": (70, "is the number sold"), "60": (60, "takes only ₦500 for the broken eggs")}, F(2500 + 150 * 10, 150 - 100))
calc("hard", LI, "A firm has 40 workers. Skilled workers earn **₦9,000** a day and unskilled workers **₦5,000**. The daily wage bill is **₦260,000**. How many workers are **skilled**?", "15",
     "5,000 × 40 = 200,000. The extra 60,000 ÷ 4,000 = **15** skilled workers.",
     {"25": (25, "is the number of unskilled workers"), "20": (20, "shares the workers equally"), "29": (29, "divides the whole bill by ₦9,000")}, F(260000 - 200000, 4000))
calc("hard", DI, "The coefficient of variation is $\\dfrac{\\text{standard deviation}}{\\text{mean}} \\times 100$. The price of yam has mean ₦2,000 and standard deviation ₦300. What is its **coefficient of variation**?", "15%",
     "$\\dfrac{300}{2\\,000} \\times 100 =$ **15%**.",
     {"6.7%": (F(2000, 300), "divides the mean by the standard deviation"), "30%": (30, "divides by half the mean"), "60%": (60, "multiplies 300 by 2,000 and moves the decimal point")}, F(300, 2000) * 100, rounded=True)
idea("hard", DI, "Two towns have the same **mean income**, but the standard deviation of incomes is ₦5,000 in Town A and ₦60,000 in Town B. What can you conclude?", "Income is shared more equally in Town A",
     "The mean alone **hides** the gap between rich and poor.",
     {"Town B is richer than Town A on average": "is wrong because the means are equal", "Everybody in Town A is poor": "cannot be known from these figures", "Town B has more people than Town A": "cannot be known from these figures"}, "Pages 218-220")

paper.write(sys.argv[1])
