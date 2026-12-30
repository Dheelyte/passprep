r"""SS1 Tables, graphs and charts questions (Essential Economics, Chapter 2, pages 35-43).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss1-tables-graphs-and-charts.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Tools of Economic Analysis")
calc, idea = paper.calc, paper.idea

TG = "Tables, graphs and charts"

# ======================= EASY =======================
idea("easy", TG, "An arrangement of facts or figures in **rows and columns** is a", "table",
     "A **table** makes data easy to read and compare.",
     {"pie chart": "is a circle divided into sectors", "histogram": "is made of touching rectangles", "line graph": "joins points with a line"}, "Page 35")
idea("easy", TG, "A **circle divided into sectors** to show the parts of a whole is a", "pie chart",
     "Each sector's angle is **proportional** to the quantity it represents.",
     {"bar chart": "uses separate bars of equal width", "pictogram": "uses small pictures", "histogram": "uses rectangles that touch"}, "Page 37")
idea("easy", TG, "What do all the angles of a **pie chart** add up to?", "360°",
     "A full circle has **360 degrees**.",
     {"100°": "confuses degrees with percentages, which add up to 100%", "180°": "is a half circle", "90°": "is a quarter circle"}, "Page 37")
idea("easy", TG, "Data shown by **small drawings** of the items, such as one bag for every 100 bags of rice, is a", "pictogram",
     "A **key** tells the reader what each picture stands for.",
     {"pie chart": "uses sectors of a circle", "line graph": "uses points joined by a line", "table": "uses rows and columns"}, "Page 42")
idea("easy", TG, "In a **bar chart**, the bars should", "have equal width, with gaps between them",
     "The **length** of each bar shows the size of the quantity.",
     {"have different widths and touch one another": "is not how a bar chart is drawn", "all have the same length": "would show that every quantity is equal", "be drawn inside a circle": "describes a pie chart"}, "Page 39")
idea("easy", TG, "Which graph best shows how the price of rice has **changed over ten years**?", "Line graph",
     "A **line graph** shows continuous change over time.",
     {"Pie chart": "shows shares of a whole at one time", "Pictogram": "compares items but does not show a trend clearly", "Frequency table": "shows how often values occur"}, "Page 36")
calc("easy", TG, "In a pictogram, one drawing of a basket stands for **50 baskets** of tomatoes. How many baskets do **7** drawings show?", "350 baskets",
     "7 × 50 = **350**.",
     {"57 baskets": (57, "adds 7 and 50 instead of multiplying"), "300 baskets": (300, "multiplies 50 by 6"), "750 baskets": (750, "just writes 7 in front of 50")}, 7 * 50)
idea("easy", TG, "On a graph, the **horizontal** line is called the", "x-axis",
     "The vertical line is the **y-axis**.",
     {"y-axis": "is the vertical line", "origin": "is the point where the two axes meet", "scale": "tells what each length on an axis stands for"}, "Page 36")

# ======================= MEDIUM =======================
calc("medium", TG, "A country earns ₦90 billion from cocoa out of total exports of ₦360 billion. What **angle** represents cocoa on a pie chart?", "90°",
     "Angle $= \\dfrac{90}{360} \\times 360° =$ **90°**.",
     {"25°": (25, "is the percentage, not the angle"), "270°": (270, "is the angle for all the other exports"), "45°": (45, "is half of the correct angle")}, F(90, 360) * 360)
calc("medium", TG, "A state spends 25% of its budget on **education**. What is the angle of the education sector on a pie chart?", "90°",
     "25% of 360° $= \\dfrac{25}{100} \\times 360° =$ **90°**.",
     {"25°": (25, "uses the percentage as the angle"), "45°": (45, "takes 25% of 180°"), "250°": (250, "takes 25% of 1,000")}, F(25, 100) * 360)
calc("medium", TG, "On a pie chart of a family's spending of **₦180,000**, the sector for food has an angle of **140°**. How much is spent on food?", "₦70,000",
     "$\\dfrac{140}{360} \\times$ ₦180,000 = **₦70,000**.",
     {"₦110,000": (F(220, 360) * 180000, "is the amount spent on everything else"), "₦14,000": (14000, "multiplies 140 by 100"), "₦252,000": (F(140, 100) * 180000, "treats 140 as a percentage")}, F(140, 360) * 180000)
calc("medium", TG, "The table shows a firm's output.\n\n| Year | 2021 | 2022 | 2023 | 2024 |\n|---|---|---|---|---|\n| Bags | 400 | 500 | 450 | 650 |\n\nWhat was the **total** output for the four years?", "2,000 bags",
     "400 + 500 + 450 + 650 = **2,000**.",
     {"1,350 bags": (400 + 500 + 450, "leaves out 2024"), "500 bags": (500, "is the average for a year"), "250 bags": (650 - 400, "is the rise from 2021 to 2024")}, 400 + 500 + 450 + 650)
calc("medium", TG, "Sales rose from **₦400,000** in one year to **₦500,000** in the next. What was the percentage increase?", "25%",
     "$\\dfrac{100\\,000}{400\\,000} \\times 100 =$ **25%**.",
     {"20%": (F(100, 500) * 100, "divides by the new figure instead of the old one"), "80%": (F(400, 500) * 100, "is the old figure as a percentage of the new one"), "125%": (F(500, 400) * 100, "is the new figure as a percentage of the old one")}, F(500 - 400, 400) * 100)
idea("medium", TG, "How does a **histogram** differ from a bar chart?", "Its rectangles touch one another",
     "A histogram shows a **frequency distribution**, so there are no gaps between the rectangles.",
     {"It has a gap between every two bars": "describes a bar chart", "It is drawn as a circle with sectors": "describes a pie chart", "It uses pictures instead of rectangles": "describes a pictogram"}, "Page 42")
idea("medium", TG, "Which chart is best for showing the number of **males and females** in each of four towns, stacked in **one bar** for each town?", "Component bar chart",
     "Each bar is divided into **parts**, and its full height shows the total.",
     {"Simple bar chart": "shows only one quantity for each town", "Multiple bar chart": "puts separate bars side by side", "Line graph": "is used mainly to show change over time"}, "Page 40")
idea("medium", TG, "A chart shows exports of cocoa from **three cities**, with a group of three bars side by side for **each year**. It is a", "multiple bar chart",
     "Bars placed **side by side** make it easy to compare the cities in each year.",
     {"simple bar chart": "has only one bar for each year", "component bar chart": "stacks the parts in one bar", "pie chart": "has sectors, not bars"}, "Page 41")
idea("medium", TG, "Why must a table have a **title** and show its **units**?", "So that readers know what the figures mean",
     "The number 50 means nothing until we know whether it is **bags, tonnes or naira**.",
     {"So that the figures become more accurate": "is wrong because a title cannot correct the figures", "So that the table looks longer": "is not a purpose of a table", "So that no source needs to be given": "is wrong because the source should still be stated"}, "Page 35")
calc("medium", TG, "The marks of 20 students are grouped as follows.\n\n| Mark | 2 | 4 | 6 | 8 |\n|---|---|---|---|---|\n| Frequency | 3 | 7 | ? | 4 |\n\nWhat is the **missing** frequency?", "6",
     "The frequencies add up to 20: 20 − (3 + 7 + 4) = **6**.",
     {"14": (3 + 7 + 4, "is the sum of the other frequencies"), "10": (20 - (3 + 7), "forgets to take away the last frequency"), "5": (5, "is 20 divided by the 4 marks, but the frequencies are not equal")}, 20 - (3 + 7 + 4))
idea("medium", TG, "A line graph of **price against quantity demanded** slopes downwards from left to right. What does this show?", "As price rises, quantity demanded falls",
     "A downward slope means that the two variables move in **opposite** directions.",
     {"As price rises, quantity demanded rises": "would give an upward slope", "Price has no effect on quantity demanded": "would give a vertical line", "Quantity demanded is always zero": "would lie along the price axis"}, "Page 36")

# ======================= HARD =======================
calc("hard", TG, "A pie chart shows how a council spent its money: health 120°, roads 90°, schools 105°, others the **rest**. If ₦27 million went on **roads**, how much went on **others**?", "₦13.5 million",
     "Others = 360° − 315° = 45°, which is half of the 90° for roads: **₦13.5 million**.",
     {"₦45 million": (45, "uses the angle as the amount"), "₦54 million": (54, "doubles the amount for roads instead of halving it"), "₦27 million": (27, "is the amount spent on roads")}, F(360 - 120 - 90 - 105, 90) * 27)
calc("hard", TG, "On a pie chart, the sector for **rent** is 72° and stands for ₦60,000. What is the **total** income?", "₦300,000",
     "$\\dfrac{360}{72} = 5$, so the total is 5 × ₦60,000 = **₦300,000**.",
     {"₦240,000": (240000, "is the income left after rent"), "₦12,000": (F(72, 360) * 60000, "multiplies by 72/360 instead of 360/72"), "₦432,000": (432000, "multiplies 72 by ₦6,000")}, F(360, 72) * 60000)
calc("hard", TG, "A pie chart shows a farm's 1,800 kg of produce. Maize takes 80° and beans take 50°. How much **more** maize than beans is there?", "150 kg",
     "The difference is 30°: $\\dfrac{30}{360} \\times 1800 =$ **150 kg**.",
     {"400 kg": (F(80, 360) * 1800, "is the amount of maize"), "250 kg": (F(50, 360) * 1800, "is the amount of beans"), "650 kg": (F(130, 360) * 1800, "adds maize and beans")}, F(80 - 50, 360) * 1800)
calc("hard", TG, "Loans were given to farmers ₦8 million, miners ₦7 million, bakers ₦6 million, tailors ₦4 million, drivers ₦5 million and teachers ₦10 million. What percentage went to the **primary** sector?", "37.5%",
     "Farmers and miners are primary: ₦15 million out of ₦40 million = **37.5%**.",
     {"20%": (F(8, 40) * 100, "counts farmers only"), "25%": (F(10, 40) * 100, "is the share of bakers and tailors, the secondary sector"), "52.5%": (F(21, 40) * 100, "wrongly counts bakers as primary")}, F(8 + 7, 8 + 7 + 6 + 4 + 5 + 10) * 100)
calc("hard", TG, "A bar chart uses a scale of **2 cm to 500 tonnes**. One bar is **9 cm** long. What quantity does it show?", "2,250 tonnes",
     "1 cm stands for 250 tonnes, so 9 cm stands for 9 × 250 = **2,250 tonnes**.",
     {"4,500 tonnes": (9 * 500, "treats 1 cm as 500 tonnes"), "9,000 tonnes": (9 * 1000, "treats 1 cm as 1,000 tonnes"), "2,500 tonnes": (2500, "is the length of a 10 cm bar")}, F(500, 2) * 9)
calc("hard", TG, "The table shows a school's students.\n\n| Class | Boys | Girls |\n|---|---|---|\n| SS1 | 60 | 40 |\n| SS2 | 45 | 55 |\n| SS3 | 35 | 65 |\n\nWhat percentage of **all** the students are **girls**, to the nearest whole number?", "53%",
     "Girls = 40 + 55 + 65 = 160 out of 300: $\\dfrac{160}{300} \\times 100 \\approx$ **53%**.",
     {"47%": (F(140, 300) * 100, "is the share of boys"), "65%": (65, "uses SS3 only"), "40%": (40, "uses SS1 only")}, F(160, 300) * 100, rounded=True)
idea("hard", TG, "Why is a **pie chart** a poor choice for showing a country's population for each year from 1990 to 2020?", "It shows shares of one total, not a trend",
     "A **line graph** would show the rise from year to year clearly.",
     {"It can only be used for amounts of money": "is false, since it can show shares of any total", "It cannot be drawn without a computer": "is false, since a compass and protractor are enough", "It can show no more than two items at a time": "is false, since it can have several sectors"}, "Pages 36-37")

paper.write(sys.argv[1])
