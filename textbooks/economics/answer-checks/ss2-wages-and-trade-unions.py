r"""SS2 Wages and trade unions questions (Essential Economics, Chapter 26, pages 261-266 and 268-269).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss2-wages-and-trade-unions.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Labour and Factor Rewards")
calc, idea = paper.calc, paper.idea

WA, TU = "Wages and wage determination", "Trade unions and employers' associations"

# ======================= EASY =======================
idea("easy", WA, "The amount of **money** a worker is paid is called the", "nominal wage",
     "It is also called the **money wage**.",
     {"real wage": "is what the money can buy", "fringe benefit": "is an extra, such as free housing", "pension": "is paid after retirement"}, "Page 262")
idea("easy", WA, "The quantity of **goods and services** that a worker's pay can buy is the", "real wage",
     "It falls when prices rise **faster** than pay.",
     {"money wage": "is the amount of money received", "minimum wage": "is the lowest pay allowed by law", "piece rate": "is pay for each item produced"}, "Page 262")
idea("easy", WA, "Paying workers according to the **amount they produce** is the", "piece-rate system",
     "It encourages workers to work **faster**.",
     {"time-rate system": "pays by the hour, day or month", "barter system": "is the exchange of goods for goods", "commission of inquiry": "is a body that investigates something"}, "Page 263")
idea("easy", WA, "A guard is paid **₦60,000 a month**, whatever happens at work. This is", "a time rate",
     "The pay depends on the **time** spent at work.",
     {"a piece rate": "depends on the number of items produced", "a dividend": "is paid to shareholders", "a royalty": "is paid to the owner of a mineral, a book or an invention"}, "Page 262")
idea("easy", TU, "An association of **workers** formed to improve their pay and conditions is a", "trade union",
     "An example is the **Nigeria Union of Teachers**.",
     {"chamber of commerce": "is an association of business people", "co-operative society": "is a business owned by its members", "employers' association": "is formed by employers"}, "Pages 264-265")
idea("easy", TU, "A **strike** is", "a stoppage of work by employees",
     "It is used to **press** employers to accept workers' demands.",
     {"the closing of a factory by the owner": "is a lock-out", "a talk between workers and employers": "is collective bargaining", "a rise in the price of labour": "is a wage increase"}, "Page 265")
idea("easy", TU, "Talks between a union and employers on **pay and conditions** are called", "collective bargaining",
     "One agreement covers **all** the workers concerned.",
     {"picketing": "is standing at the gate to persuade others not to work", "a lock-out": "is the closing of the workplace by the employer", "arbitration": "is the settling of a dispute by an outsider"}, "Page 265")
idea("easy", WA, "The lowest wage that the **law allows** an employer to pay is the", "minimum wage",
     "It is meant to **protect** low-paid workers.",
     {"real wage": "is what a worker's pay can buy", "overtime wage": "is pay for extra hours", "equilibrium wage": "is set by demand and supply"}, "Page 264")

# ======================= MEDIUM =======================
idea("medium", WA, "Musa's pay rose by **10%** in a year in which prices rose by **25%**. His real wage", "fell",
     "His pay can now buy **fewer** goods than before.",
     {"rose": "is wrong because prices rose faster than his pay", "stayed the same": "would need pay and prices to rise equally", "doubled": "is false"}, "Page 262")
idea("medium", WA, "For which job is a **piece rate** most suitable?", "Sewing shirts in a factory",
     "The output of each worker can easily be **counted**.",
     {"Teaching a class": "is hard to measure, and quality matters most", "Guarding a bank": "gives no output that can be counted", "Nursing patients": "needs care, not speed"}, "Page 263")
idea("medium", WA, "Why are **doctors** usually paid more than cleaners?", "Their training is long and few people qualify",
     "The **supply** of doctors is small compared with the demand for them.",
     {"They work outdoors in all kinds of weather": "is not usually true", "Cleaners are not allowed to earn high pay": "is false", "Everybody can become a doctor in a few weeks": "is false"}, "Pages 263-264")
idea("medium", WA, "In a competitive labour market, a fall in the **demand** for bricklayers will", "reduce their wages",
     "Employers are now looking for **fewer** workers.",
     {"raise their wages": "is the effect of a rise in demand or a fall in supply", "leave their wages unchanged": "ignores the change in demand", "increase their number at once": "is wrong because there is less work"}, "Page 264")
calc("medium", WA, "Bola earns **₦500 an hour** for a 40-hour week and **time and a half** for overtime. How much does she earn in a week of **46 hours**?", "₦24,500",
     "40 × 500 = ₦20,000, and 6 × 750 = ₦4,500. Total = **₦24,500**.",
     {"₦23,000": (23000, "pays the overtime at the normal rate"), "₦34,500": (34500, "pays all 46 hours at the overtime rate"), "₦20,000": (20000, "leaves out the overtime")}, 40 * 500 + 6 * 750)
idea("medium", WA, "A **minimum wage** is set **above** the equilibrium wage. What may happen in a competitive labour market?", "Fewer workers are employed than want jobs",
     "At a higher wage, employers want **fewer** workers, while more people offer to work.",
     {"More workers are employed than want jobs": "reverses the effect", "Wages fall below the equilibrium": "is wrong because the law forbids lower pay", "Everyone who wants a job finds one": "is wrong because supply exceeds demand"}, "Page 264")
idea("medium", TU, "Workers obey **every rule so strictly** that work slows down. This action is called", "work to rule",
     "It puts **pressure** on the employer without stopping work completely.",
     {"a lock-out": "is an action by the employer", "a general strike": "is a complete stoppage by many workers", "blacklisting": "is an action by employers against some workers"}, "Page 265")
idea("medium", TU, "Which weapon may be used by **employers** in a dispute?", "Lock-out",
     "The employer **closes** the workplace until the dispute is settled.",
     {"Picketing": "is used by workers", "Go-slow": "is used by workers", "Strike": "is used by workers"}, "Page 266")
idea("medium", TU, "Which body is the main umbrella organisation of **employers** in Nigeria?", "NECA",
     "It is the Nigeria Employers' **Consultative** Association.",
     {"NLC": "is the Nigeria Labour Congress, for workers", "ASUU": "is a union of university lecturers", "NUPENG": "is a union of oil and gas workers"}, "Page 265")
idea("medium", WA, "The demand for labour is a **derived demand**. This means that workers are employed because of", "the goods and services they produce",
     "If people stop buying shoes, fewer **shoemakers** are needed.",
     {"their need for money": "is why workers supply labour", "the taxes they pay": "is not why firms hire them", "the size of their families": "is not why firms hire them"}, "Page 261")
idea("medium", TU, "When is a trade union in the **strongest** position to win higher wages?", "When its members cannot easily be replaced",
     "Employers then lose a lot if there is a **strike**.",
     {"When many unemployed people have the same skills": "weakens the union", "When the firm is about to close down": "weakens the union", "When few of the workers are members": "weakens the union"}, "Pages 263-265")

# ======================= HARD =======================
calc("hard", WA, "A worker's monthly pay rose from **₦80,000 to ₦100,000** while the price index rose from **100 to 160**. What is the new **real** wage at the old prices?", "₦62,500",
     "$\\dfrac{100\\,000}{160} \\times 100 =$ **₦62,500**, which is less than the old ₦80,000.",
     {"₦160,000": (160000, "multiplies by the index instead of dividing"), "₦50,000": (50000, "divides the old pay by the index"), "₦40,000": (40000, "takes 60% away from the new pay")}, F(100000, 160) * 100)
calc("hard", WA, "The table shows a labour market.\n\n| Wage (₦ thousand a month) | 30 | 40 | 50 | 60 |\n|---|---|---|---|---|\n| Workers demanded | 900 | 700 | 500 | 300 |\n| Workers supplied | 300 | 500 | 700 | 900 |\n\nIf the government fixes the wage at **₦50,000**, how many people who want work at that wage will **not** find it?", "200",
     "700 want to work and 500 are demanded: 700 − 500 = **200**.",
     {"500": (500, "is the number employed"), "700": (700, "is the number who want to work"), "600": (600, "is the gap at a wage of ₦60,000")}, 700 - 500)
calc("hard", WA, "The table shows hours worked at different wages.\n\n| Wage per hour (₦) | 200 | 300 | 400 | 500 |\n|---|---|---|---|---|\n| Hours worked a day | 6 | 9 | 10 | 7 |\n\nAt which wage does the worker earn the **most** in a day?", "₦400",
     "Daily income is ₦1,200, ₦2,700, **₦4,000** and ₦3,500.",
     {"₦500": (500, "gives only ₦3,500, because the worker chooses more leisure"), "₦300": (300, "gives ₦2,700"), "₦200": (200, "gives ₦1,200")}, max((200, 300, 400, 500), key=lambda w: w * {200: 6, 300: 9, 400: 10, 500: 7}[w]))
idea("hard", WA, "Oil workers who live **offshore** are often paid far more than workers with similar skills on land. The best explanation is that the extra pay", "makes up for danger and time away from home",
     "Without it, too **few** people would take the job.",
     {"shows that they pay no tax": "is false", "is a gift that has no economic reason": "ignores the need to attract workers", "shows that they work fewer hours": "is not usually true"}, "Pages 263-264")
idea("hard", TU, "A union wins a large pay rise, but output per worker does **not** change. What is the likely result?", "Higher prices or fewer jobs",
     "The cost of each unit of output has **risen**.",
     {"Lower prices and more jobs": "is wrong because costs have risen", "No change in the firm's costs": "is wrong because the wage bill is larger", "A fall in the wages of union members": "contradicts the pay rise"}, "Pages 264-268")
idea("hard", WA, "Why might an employer choose a **time rate** for workers who make fine jewellery?", "Speed could ruin the quality",
     "A **piece rate** would reward haste.",
     {"Quality does not matter in jewellery": "is false", "Jewellery can be made without workers": "is false", "The workers must never be supervised": "is false, since time-rate workers often need supervision"}, "Page 263")
idea("hard", WA, "Wages of computer programmers rise sharply, and **ten years later** they have fallen back a little. What could explain the later fall?", "More people trained as programmers",
     "High pay attracted **new workers**, and the supply of labour increased.",
     {"Demand for programmers kept on growing": "would push wages up", "Fewer people could do the job": "would push wages up", "Programmers became more productive": "would tend to push wages up"}, "Page 264")

paper.write(sys.argv[1])
