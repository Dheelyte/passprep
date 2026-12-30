r"""SS1 Mean, median and mode questions (Essential Economics, Chapter 2, pages 43-51).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss1-mean-median-and-mode.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Tools of Economic Analysis")
calc, idea = paper.calc, paper.idea

MM = "Mean, median and mode"

# ======================= EASY =======================
idea("easy", MM, "The value that occurs **most often** in a set of data is the", "mode",
     "In 3, 5, 5, 8 the **mode** is 5.",
     {"mean": "is the total divided by the number of values", "median": "is the middle value", "range": "is the highest value minus the lowest"}, "Page 48")
idea("easy", MM, "The **middle value** when data are arranged in order of size is the", "median",
     "Half of the values lie **above** it and half lie below it.",
     {"mean": "is the total divided by the number of values", "mode": "is the value that occurs most often", "range": "is the highest value minus the lowest"}, "Page 45")
calc("easy", MM, "Find the **mean** of 4, 8, 6, 10 and 12.", "8",
     "Total = 40. There are 5 values: 40 ÷ 5 = **8**.",
     {"40": (sum([4, 8, 6, 10, 12]), "is the total, before dividing by 5"), "10": (F(40, 4), "divides by 4 instead of 5"), "6": (6, "is the value in the middle of the list as given, before arranging")}, F(sum([4, 8, 6, 10, 12]), 5))
calc("easy", MM, "Find the **mode** of 12, 15, 12, 18, 20, 12, 15.", "12",
     "12 occurs **three** times, more than any other value.",
     {"15": (15, "occurs only twice"), "18": (18, "occurs only once"), "20": (20, "is the largest value")}, mode([12, 15, 12, 18, 20, 12, 15]))
calc("easy", MM, "Find the **median** of 7, 3, 9, 5 and 11.", "7",
     "In order: 3, 5, **7**, 9, 11. The third value is in the middle.",
     {"9": (9, "is the middle of the list before arranging it"), "5": (5, "is the second value in order"), "11": (11, "is the largest value")}, median([7, 3, 9, 5, 11]))
calc("easy", MM, "Four traders earn ₦2,000, ₦3,000, ₦5,000 and ₦6,000 in a day. What is their **average** (mean) income?", "₦4,000",
     "₦16,000 ÷ 4 = **₦4,000**.",
     {"₦16,000": (16000, "is their total income"), "₦3,000": (3000, "is the second trader's income"), "₦5,000": (5000, "is the third trader's income")}, mean([2000, 3000, 5000, 6000]))
idea("easy", MM, "Mean, median and mode are all measures of", "central tendency",
     "Each gives **one value** that represents the whole set of data.",
     {"dispersion": "is how spread out the data are, as shown by the range", "elasticity": "measures response to a change in price or income", "inflation": "is measured with price index numbers"}, "Page 43")
idea("easy", MM, "A set of data with **two modes** is said to be", "bimodal",
     "For example, 2, 2, 5, 7, 7 has the modes **2 and 7**.",
     {"unimodal": "means having one mode", "multimodal": "means having more than two modes", "symmetrical": "describes the shape of the data, not the number of modes"}, "Page 48")

# ======================= MEDIUM =======================
calc("medium", MM, "Find the **median** of 14, 8, 20, 12, 18 and 10.", "13",
     "In order: 8, 10, 12, 14, 18, 20. The middle two are 12 and 14: (12 + 14) ÷ 2 = **13**.",
     {"16": (F(20 + 12, 2), "averages the middle two before arranging them"), "12": (12, "takes only the third value"), "14": (14, "takes only the fourth value")}, median([14, 8, 20, 12, 18, 10]))
calc("medium", MM, "The mean of five numbers is **12**. Four of them are 10, 8, 15 and 13. What is the **fifth**?", "14",
     "Total = 5 × 12 = 60. The four add up to 46: 60 − 46 = **14**.",
     {"12": (12, "is the mean, not the missing number"), "46": (46, "is the total of the four numbers"), "2": (4 * 12 - 46, "multiplies the mean by 4 instead of 5")}, 5 * 12 - sum([10, 8, 15, 13]))
calc("medium", MM, "The table shows marks scored in a test.\n\n| Mark | 1 | 2 | 3 | 4 | 5 |\n|---|---|---|---|---|---|\n| Students | 2 | 3 | 6 | 5 | 4 |\n\nWhat is the **modal** mark?", "3",
     "The highest frequency is 6, which belongs to the mark **3**.",
     {"6": (6, "is the highest frequency, not the mark"), "5": (5, "is the highest mark"), "4": (4, "has a frequency of only 5")}, max({1: 2, 2: 3, 3: 6, 4: 5, 5: 4}.items(), key=lambda p: p[1])[0])
calc("medium", MM, "The table shows the prices paid for a loaf in 10 shops.\n\n| Price (₦) | 800 | 900 | 1,000 |\n|---|---|---|---|\n| Shops | 3 | 5 | 2 |\n\nWhat is the **mean** price?", "₦890",
     "(800 × 3 + 900 × 5 + 1,000 × 2) ÷ 10 = 8,900 ÷ 10 = **₦890**.",
     {"₦900": (F(800 + 900 + 1000, 3), "averages the three prices without the frequencies"), "₦8,900": (8900, "is the total, before dividing by 10"), "₦800": (800, "is the lowest price")}, F(800 * 3 + 900 * 5 + 1000 * 2, 10))
calc("medium", MM, "The ages of a group are shown below.\n\n| Age | 14 | 15 | 16 | 17 |\n|---|---|---|---|---|\n| Number | 4 | 6 | 8 | 3 |\n\nWhat is the **median** age?", "16",
     "There are 21 people, so the median is the **11th**. The first 10 are aged 14 or 15, so the 11th is 16.",
     {"15.5": (F(14 + 15 + 16 + 17, 4), "averages the four ages without the frequencies"), "15": (15, "is the age of the 5th to the 10th people"), "8": (8, "is a frequency, not an age")}, median([14] * 4 + [15] * 6 + [16] * 8 + [17] * 3))
idea("medium", MM, "Which average is **most affected** by one very high or very low value?", "Mean",
     "The mean uses **every** value, so one extreme value pulls it up or down.",
     {"Median": "depends only on the middle position", "Mode": "depends only on the most common value", "None of the averages": "is wrong because the mean changes when any value changes"}, "Page 45")
idea("medium", MM, "A shoe seller wants to know which **size** to stock most. Which average is best?", "Mode",
     "The mode is the size that is **bought most often**.",
     {"Mean": "may give a size that does not exist, such as 41.3", "Median": "gives the middle size, which may not be the most popular", "Range": "is not an average, and only shows the spread of sizes"}, "Page 48")
idea("medium", MM, "Which is an **advantage** of the arithmetic mean?", "It uses every value in the data",
     "Because it uses **all** the information, it is useful for further calculations.",
     {"It is not affected by extreme values": "is an advantage of the median, not the mean", "It can always be read off without calculation": "is false, since the mean must be calculated", "It is always one of the given values": "is false. The mean of 1 and 2 is 1.5"}, "Page 45")
calc("medium", MM, "Seven traders made these profits, in thousands of naira: 5, 9, 5, 7, 12, 5, 13. What is the **mean minus the mode**?", "3",
     "Mean = 56 ÷ 7 = 8. Mode = 5. Difference = **3**.",
     {"8": (8, "is the mean"), "2": (7 - 5, "is the median minus the mode"), "5": (5, "is the mode")}, F(56, 7) - mode([5, 9, 5, 7, 12, 5, 13]))
calc("medium", MM, "A shop sold goods worth ₦30,000, ₦45,000, ₦25,000, ₦50,000, ₦60,000 and ₦30,000 from Monday to Saturday. What were its **average daily sales**?", "₦40,000",
     "Total = ₦240,000 over 6 days: ₦240,000 ÷ 6 = **₦40,000**.",
     {"₦48,000": (F(240000, 5), "divides by 5 days instead of 6"), "₦30,000": (30000, "is the mode"), "₦37,500": (F(30000 + 45000, 2), "is the median")}, F(30000 + 45000 + 25000 + 50000 + 60000 + 30000, 6))
idea("medium", MM, "What must always be done **before** finding the median of a list of numbers?", "Arrange the numbers in order",
     "Ascending or descending order gives the **same** median.",
     {"Add up all the numbers": "is the first step in finding the mean", "Count how often each number occurs": "is how to find the mode", "Remove the largest and smallest numbers": "is not needed"}, "Pages 45-46")

# ======================= HARD =======================
calc("hard", MM, "The mean monthly pay of **8** workers is ₦50,000. The manager's pay of ₦140,000 is then **included**. What is the new mean?", "₦60,000",
     "(8 × ₦50,000 + ₦140,000) ÷ 9 = ₦540,000 ÷ 9 = **₦60,000**.",
     {"₦95,000": (F(50000 + 140000, 2), "averages the two figures, ignoring that there are 8 workers"), "₦67,500": (F(540000, 8), "divides by 8 instead of 9"), "₦50,000": (50000, "leaves out the manager")}, F(8 * 50000 + 140000, 9))
calc("hard", MM, "The mean of **6** numbers is 15. When one number is **removed**, the mean of the rest is 13. Which number was removed?", "25",
     "The totals are 6 × 15 = 90 and 5 × 13 = 65: 90 − 65 = **25**.",
     {"2": (15 - 13, "subtracts the means instead of the totals"), "12": (6 * 15 - 6 * 13, "multiplies both means by 6"), "10": (5 * 15 - 5 * 13, "multiplies both means by 5")}, 6 * 15 - 5 * 13)
calc("hard", MM, "Class A has **30** students with a mean mark of 60. Class B has **20** students with a mean mark of 70. What is the mean mark of all 50 students?", "64",
     "(30 × 60 + 20 × 70) ÷ 50 = 3,200 ÷ 50 = **64**.",
     {"65": (F(60 + 70, 2), "averages the two means, ignoring the class sizes"), "66": (F(20 * 60 + 30 * 70, 50), "swaps the class sizes"), "130": (130, "adds the two means")}, F(30 * 60 + 20 * 70, 50))
calc("hard", MM, "The table shows grouped marks.\n\n| Marks | 1–5 | 6–10 | 11–15 |\n|---|---|---|---|\n| Students | 4 | 10 | 6 |\n\nUsing the **class marks** (mid-points), what is the mean mark?", "8.5",
     "The mid-points are 3, 8 and 13: (3 × 4 + 8 × 10 + 13 × 6) ÷ 20 = 170 ÷ 20 = **8.5**.",
     {"8": (F(3 + 8 + 13, 3), "averages the mid-points without the frequencies"), "10.5": (F(5 * 4 + 10 * 10 + 15 * 6, 20), "uses the upper limits instead of the mid-points"), "6.5": (F(1 * 4 + 6 * 10 + 11 * 6, 20), "uses the lower limits instead of the mid-points")}, F(3 * 4 + 8 * 10 + 13 * 6, 20))
calc("hard", MM, "The numbers **3, x, 8, 10** and **14** are in ascending order, and their mean is **8**. What is $x$?", "5",
     "Total = 5 × 8 = 40, so x = 40 − (3 + 8 + 10 + 14) = **5**.",
     {"8": (8, "is the mean, and also the median"), "35": (35, "is the total of the known numbers"), "13": (6 * 8 - 35, "multiplies the mean by 6 instead of 5")}, 5 * 8 - (3 + 8 + 10 + 14))
calc("hard", MM, "The table shows the children in 40 families.\n\n| Children | 0 | 1 | 2 | 3 | 4 | 5 |\n|---|---|---|---|---|---|---|\n| Families | 2 | 5 | 9 | 12 | 8 | 4 |\n\nWhat is the **median** number of children?", "3",
     "The median is halfway between the 20th and 21st families. The first 16 have up to 2 children, and the next 12 have **3**.",
     {"2.5": (F(0 + 1 + 2 + 3 + 4 + 5, 6), "averages the numbers 0 to 5 and ignores the families"), "2": (2, "is the number for the 8th to the 16th families"), "12": (12, "is the highest frequency")}, median([0] * 2 + [1] * 5 + [2] * 9 + [3] * 12 + [4] * 8 + [5] * 4))
idea("hard", MM, "In a village, most families earn about ₦60,000 a month, but two families earn over ₦5 million. Which average best shows a **typical** income?", "Median, because extreme values do not affect it",
     "The two rich families would pull the **mean** far above what most families earn.",
     {"Mean, because it includes the two rich families": "is wrong because this makes the mean misleading here", "Range, because it shows the gap between rich and poor": "is wrong because the range is not an average", "Mean, because it is never affected by extreme values": "is false, since the mean is strongly affected by them"}, "Pages 45-48")

paper.write(sys.argv[1])
