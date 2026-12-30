r"""SS3 The circular flow, saving, investment and the multiplier questions (Essential Economics, Chapter 49, pages 472-480).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss3-income-determination.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("National Income")
calc, idea = paper.calc, paper.idea

CF, CS, EQ = "Circular flow of income", "Consumption, saving and investment", "Equilibrium income and the multiplier"

# ======================= EASY =======================
idea("easy", CF, "The movement of money and goods between **households and firms** is the", "circular flow of income",
     "Firms pay **incomes** to households, who spend them on the firms' goods.",
     {"balance of payments": "records dealings with other countries", "terms of trade": "compare export and import prices", "trade cycle": "is the rise and fall of business activity"}, "Page 472")
idea("easy", CF, "In the circular flow, **households** supply firms with", "factors of production",
     "In return, they receive **wages, rent, interest and profit**.",
     {"finished goods": "are supplied by firms", "import licences": "are given by the government", "subsidies": "are paid by the government"}, "Page 472")
idea("easy", CF, "Which of these is a **leakage** from the circular flow of income?", "Saving",
     "**Taxes and imports** are the other two.",
     {"Investment": "is an injection", "Exports": "are an injection", "Government spending": "is an injection"}, "Page 473")
idea("easy", CF, "Which of these is an **injection** into the circular flow of income?", "Investment",
     "**Exports and government spending** are the other two.",
     {"Saving": "is a leakage", "Taxation": "is a leakage", "Imports": "are a leakage"}, "Page 473")
idea("easy", CS, "The part of income that is **not spent** on goods and services is", "saving",
     "Banks can lend it to **investors**.",
     {"consumption": "is the part that is spent", "investment": "is spending on capital goods", "taxation": "is paid to the government"}, "Page 473")
idea("easy", CS, "In economics, which of these is **investment**?", "Buying a new machine for a factory",
     "It adds to the country's stock of **capital**.",
     {"Buying food for a family": "is consumption", "Paying for a taxi ride": "is consumption", "Keeping cash under a bed": "is hoarding"}, "Page 474")
calc("easy", CS, "A family earns **₦200,000** and spends **₦160,000**. What is its **average propensity to consume**?", "0.8",
     "APC = $\\dfrac{C}{Y} = \\dfrac{160\\,000}{200\\,000} =$ **0.8**.",
     {"0.2": (F(2, 10), "is the average propensity to save"), "1.25": (F(125, 100), "divides income by consumption"), "0.4": (F(4, 10), "is half of the right answer")}, F(160000, 200000))
idea("easy", CS, "The share of any **extra** income that is spent is the", "marginal propensity to consume",
     "MPC = $\\dfrac{\\Delta C}{\\Delta Y}$.",
     {"average propensity to consume": "is total consumption divided by total income", "marginal propensity to save": "is the share of extra income that is saved", "average propensity to save": "is total saving divided by total income"}, "Page 476")

# ======================= MEDIUM =======================
calc("medium", CS, "Income rises from **₦50,000 to ₦70,000**, and consumption rises from **₦40,000 to ₦52,000**. What is the **marginal propensity to consume**?", "0.6",
     "MPC = $\\dfrac{12\\,000}{20\\,000} =$ **0.6**.",
     {"0.4": (F(4, 10), "is the marginal propensity to save"), "0.74": (F(52, 70), "is the average propensity to consume at the new income"), "0.8": (F(8, 10), "is the average propensity to consume at the old income")}, F(52000 - 40000, 70000 - 50000), rounded=True)
calc("medium", EQ, "The marginal propensity to consume is **0.75**. What is the **multiplier**?", "4",
     "$K = \\dfrac{1}{1 - 0.75} = \\dfrac{1}{0.25} =$ **4**.",
     {"1.33": (F(4, 3), "divides 1 by the MPC"), "0.25": (F(1, 4), "is the marginal propensity to save"), "3": (3, "divides the MPC by the MPS")}, 1 / (1 - F(3, 4)), rounded=True)
calc("medium", EQ, "The multiplier is **5**, and investment rises by **₦30 billion**. By how much does national income rise?", "₦150 billion",
     "5 × 30 = **₦150 billion**.",
     {"₦6 billion": (6, "divides instead of multiplying"), "₦35 billion": (35, "adds the two numbers"), "₦120 billion": (120, "leaves out the first round of spending")}, 5 * 30)
calc("medium", CS, "Out of every extra **₦1,000** earned, Ngozi saves **₦350**. What is Ngozi's marginal propensity to **consume**?", "0.65",
     "MPS = 0.35, and MPC = 1 − 0.35 = **0.65**.",
     {"0.35": (F(35, 100), "is the marginal propensity to save"), "1.35": (F(135, 100), "adds 0.35 to 1"), "0.54": (F(35, 65), "divides saving by consumption")}, 1 - F(350, 1000), rounded=True)
idea("medium", EQ, "In a simple economy with only households and firms, national income is in **equilibrium** when", "saving equals investment",
     "What **leaks out** is then equal to what is put in.",
     {"saving is zero": "is not needed", "consumption equals saving": "is not the condition", "investment is greater than saving": "makes income rise"}, "Page 479")
idea("medium", CF, "If injections are **greater** than leakages, national income will", "rise",
     "Firms sell more than they planned and **increase** output.",
     {"fall": "happens when leakages are greater", "stay the same": "happens when the two are equal", "become zero": "is false"}, "Pages 473 and 479")
idea("medium", CS, "How does a **higher rate of interest** usually affect investment?", "It falls, because loans cost more",
     "Fewer projects are then **profitable**.",
     {"It rises, because loans cost less": "is wrong because loans become dearer", "It rises, because firms earn more profit": "is wrong because their costs rise", "It does not change, because firms never borrow": "is false"}, "Page 474")
idea("medium", CS, "As people become **richer**, their average propensity to consume usually", "falls",
     "They spend more in naira but a **smaller share** of their income.",
     {"rises": "is the opposite", "becomes greater than one": "would mean spending more than they earn", "becomes equal to zero": "would mean spending nothing"}, "Page 476")
idea("medium", CS, "In a war, people are **uncertain** about the future. Why does private investment usually fall?", "Businesses expect low profits and high risks",
     "**Expectations** are an important influence on investment.",
     {"Businesses have too much peace and order": "is false", "Interest rates have no effect on loans": "is false", "Factories cost nothing to build": "is false"}, "Page 475")
idea("medium", CF, "How do **imports** affect the circular flow of income at home?", "Money leaves the flow to pay foreign producers",
     "It is a leakage unless **exports** bring money back.",
     {"Money enters the flow from foreign buyers": "describes exports", "The flow is not affected at all": "is false", "Households receive more income from local firms": "is wrong because the money goes abroad"}, "Page 473")
idea("medium", EQ, "The **higher** the marginal propensity to save, the", "smaller the multiplier",
     "More of each round of income **leaks out**.",
     {"larger the multiplier": "is the opposite", "higher the marginal propensity to consume": "is wrong because the two add up to 1", "faster the growth of consumption": "is wrong because less is spent"}, "Page 478")

# ======================= HARD =======================
calc("hard", EQ, "National income must rise by **₦600 billion** to reach full employment. The marginal propensity to consume is **0.8**. By how much must **investment** rise?", "₦120 billion",
     "Multiplier = 1 ÷ 0.2 = 5, and 600 ÷ 5 = **₦120 billion**.",
     {"₦480 billion": (480, "multiplies by the MPC"), "₦3,000 billion": (3000, "multiplies by 5 instead of dividing"), "₦750 billion": (750, "divides by the MPC")}, 600 * (1 - F(8, 10)))
calc("hard", EQ, "In a simple economy, consumption is **C = 40 + 0.75Y** and investment is **I = 60** (₦ billion). What is the **equilibrium** national income?", "₦400 billion",
     "Y = 40 + 0.75Y + 60, so 0.25Y = 100 and Y = **₦400 billion**.",
     {"₦160 billion": (160, "leaves out investment"), "₦100 billion": (100, "adds 40 and 60 and stops"), "₦240 billion": (240, "leaves out the ₦40 billion")}, (40 + 60) / (1 - F(3, 4)))
calc("hard", CS, "When income is **₦100 billion**, saving is **₦10 billion**. When income is **₦180 billion**, saving is **₦30 billion**. What is the **multiplier**?", "4",
     "MPS = $\\dfrac{20}{80} = 0.25$, so the multiplier is 1 ÷ 0.25 = **4**.",
     {"6": (6, "divides the new income by the new saving"), "10": (10, "divides the old income by the old saving"), "1.33": (F(4, 3), "divides 1 by the MPC")}, F(180 - 100, 30 - 10), rounded=True)
idea("hard", EQ, "During a recession, every household tries to **save more** at the same time. What may happen?", "Total income falls, so total saving may not rise",
     "Economists call this the **paradox of thrift**.",
     {"Total income rises, so everyone becomes richer": "is wrong because spending has fallen", "Firms sell more goods and hire more workers": "is wrong because spending has fallen", "Investment must rise by the same amount at once": "is false"}, "Pages 473-479")
idea("hard", EQ, "Nigerians spend a large part of any extra income on **imported goods**. How does this affect the multiplier at home?", "It is smaller, because spending leaks abroad",
     "The extra income is then earned by **foreign** workers and firms.",
     {"It is larger, because imports are an injection": "is wrong because imports are a leakage", "It is larger, because foreign firms earn more": "is wrong because their income is not Nigeria's", "It is not affected, because only saving matters": "ignores imports and taxes"}, "Pages 473 and 478")
calc("hard", CF, "In an economy (₦ billion), saving is 90, taxes are 120, imports are 110, investment is 100, government spending is 140 and exports are 130. By how much do **injections exceed leakages**?", "₦50 billion",
     "Injections = 100 + 140 + 130 = 370. Leakages = 90 + 120 + 110 = 320. Difference = **₦50 billion**.",
     {"₦10 billion": (10, "compares only investment with saving"), "₦370 billion": (370, "is the total of injections"), "₦30 billion": (30, "leaves out exports and imports")}, 100 + 140 + 130 - 90 - 120 - 110)
idea("hard", CS, "A poor family has an average propensity to consume of **1.1**. How is this possible?", "It borrows or uses past savings",
     "It spends ₦110 for every **₦100** it earns.",
     {"It saves a tenth of its income": "would give an APC of 0.9", "It spends exactly what it earns": "would give an APC of 1", "It earns more than it spends": "would give an APC below 1"}, "Page 476")

paper.write(sys.argv[1])
