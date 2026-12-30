r"""SS2 Budgets, national debt and revenue allocation questions (Essential Economics, Chapter 33, pages 360-368).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss2-budgets-national-debt-and-revenue-allocation.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Public Finance")
calc, idea = paper.calc, paper.idea

BU, ND, RA = "Government budget", "National debt", "Revenue allocation in Nigeria"

# ======================= EASY =======================
idea("easy", BU, "A statement of a government's **expected revenue and planned spending** for a year is a", "budget",
     "In Nigeria, the National Assembly must **approve** the federal budget.",
     {"census": "is a count of the people", "balance of trade": "compares exports with imports", "bank statement": "shows the movements in a bank account"}, "Page 360")
idea("easy", BU, "When planned spending is **greater** than expected revenue, the budget is", "a deficit budget",
     "The government must **borrow** or use savings to fill the gap.",
     {"a surplus budget": "has more revenue than spending", "a balanced budget": "has equal revenue and spending", "a zero budget": "is not a term for this"}, "Page 361")
idea("easy", BU, "When expected revenue **equals** planned spending, the budget is", "balanced",
     "The government neither borrows nor **saves**.",
     {"in surplus": "means that revenue is greater", "in deficit": "means that spending is greater", "in debt": "is not a type of budget"}, "Page 360")
idea("easy", ND, "The total amount that a **government owes** is the", "national debt",
     "It has built up from **past** borrowing.",
     {"national income": "is the value of what a country earns", "budget surplus": "is revenue left over in one year", "terms of trade": "compare export and import prices"}, "Page 362")
idea("easy", ND, "Money that Nigeria's government owes to **lenders in other countries** is", "external debt",
     "It usually has to be repaid in **foreign currency**.",
     {"internal debt": "is owed to people and firms at home", "personal debt": "is owed by individuals", "trade credit": "is given by suppliers to firms"}, "Page 362")
idea("easy", RA, "The sharing of government revenue among **federal, state and local** governments is called", "revenue allocation",
     "In Nigeria, it is done from the **Federation Account**.",
     {"tax evasion": "is the illegal refusal to pay tax", "debt servicing": "is the payment of interest and capital on debts", "price control": "is the fixing of prices by law"}, "Page 363")
idea("easy", RA, "Which principle gives **more revenue to the area** from which it came?", "Derivation",
     "**Oil-producing states** receive extra money under this principle.",
     {"Population": "gives more to states with more people", "Equality of states": "gives each state the same amount", "Land mass": "gives more to larger states"}, "Page 363")
idea("easy", ND, "Which of these is used by the government for **short-term** borrowing?", "Treasury bills",
     "They are repaid within a **year**, often after 91 days.",
     {"Long-term bonds": "are repaid after many years", "Ordinary shares": "are issued by companies", "Banknotes": "are money, not a way to borrow"}, "Page 362")

# ======================= MEDIUM =======================
calc("medium", BU, "A state expects revenue of **₦320 billion** and plans recurrent spending of **₦210 billion** and capital spending of **₦150 billion**. What is the size of its **deficit**?", "₦40 billion",
     "Spending = 210 + 150 = ₦360 billion, and 360 − 320 = **₦40 billion**.",
     {"₦110 billion": (110, "leaves out capital spending"), "₦360 billion": (360, "is the total spending"), "₦170 billion": (170, "leaves out recurrent spending")}, 210 + 150 - 320)
idea("medium", BU, "In a **recession**, why may a government plan a budget deficit?", "To raise demand and create jobs",
     "More spending or **lower taxes** put money into people's hands.",
     {"To reduce the amount of money people spend": "is the aim of a surplus budget", "To lower the price level quickly": "is the aim of a surplus budget", "To avoid borrowing from the public": "is wrong because a deficit needs borrowing"}, "Pages 361 and 390")
idea("medium", BU, "Which budget is most suitable for fighting **demand-pull inflation**?", "A surplus budget",
     "The government takes **more out** of the economy than it puts in.",
     {"A deficit budget": "adds to demand", "A balanced budget with higher spending": "still adds to demand", "A budget paid for by printing money": "adds to demand"}, "Pages 361 and 387")
idea("medium", BU, "What is likely to happen if a government pays for its deficit by **printing money**?", "Prices rise",
     "More money chases the **same** amount of goods.",
     {"Prices fall": "is the opposite", "The value of money rises": "is the opposite", "Output doubles": "is not caused by printing money"}, "Page 361")
idea("medium", ND, "What does **debt servicing** mean?", "Paying the interest and capital due on loans",
     "It uses **revenue** that could have been spent on schools and roads.",
     {"Asking lenders to cancel a loan": "is asking for debt relief", "Taking a new loan each year": "is new borrowing", "Repairing projects built with loans": "is maintenance"}, "Page 362")
idea("medium", ND, "For which purpose is government borrowing **easiest to justify**?", "Building a power station that will earn money",
     "The project can help to **repay** the loan.",
     {"Paying for a yearly party": "leaves nothing to repay the loan with", "Buying luxury cars for officials": "leaves nothing to repay the loan with", "Paying salaries month after month": "is regular spending that revenue should cover"}, "Page 362")
idea("medium", ND, "Why can a large **external** debt be a heavier burden than an internal one?", "Payments take money out of the country",
     "They also need scarce **foreign exchange**.",
     {"It is always interest-free": "is false", "It never has to be repaid": "is false", "It is owed to the country's own citizens": "describes internal debt"}, "Page 363")
idea("medium", RA, "Sharing revenue among the **three tiers** of government is called", "vertical allocation",
     "Sharing among units of the **same** tier, such as the states, is horizontal allocation.",
     {"horizontal allocation": "is sharing among units of the same tier", "derivation": "is one of the principles used for sharing", "decentralisation": "is the passing of powers to lower levels"}, "Page 363")
idea("medium", RA, "Which body **advises on the formula** for sharing revenue in Nigeria?", "RMAFC",
     "It is the Revenue Mobilisation, Allocation and **Fiscal Commission**.",
     {"INEC": "conducts elections", "NAFDAC": "controls food and drugs", "NDIC": "insures bank deposits"}, "Page 363")
idea("medium", RA, "Under Nigeria's 1999 constitution, at least what share of revenue from **natural resources** goes back to the producing states?", "13 per cent",
     "This is the **derivation** principle at work.",
     {"3 per cent": "was the share in an earlier formula", "50 per cent": "was the share in the 1950s and 1960s", "100 per cent": "would leave nothing to share"}, "Page 363")
idea("medium", RA, "Which is a **problem** of using population to share revenue?", "States may claim more people than they have",
     "This makes census figures a **political** issue.",
     {"Population is the same in every state": "is false", "People do not need any services": "is false", "It gives nothing to large states": "is false"}, "Pages 367-368")

# ======================= HARD =======================
calc("hard", BU, "A government's spending is ₦1,040 billion, which is **30% more** than its revenue. What is its **budget deficit**?", "₦240 billion",
     "Revenue = 1,040 ÷ 1.3 = ₦800 billion. Deficit = 1,040 − 800 = **₦240 billion**.",
     {"₦312 billion": (312, "takes 30% of spending instead of revenue"), "₦800 billion": (800, "is the revenue"), "₦728 billion": (728, "takes 30% away from spending")}, 1040 - 1040 / F(13, 10))
calc("hard", RA, "Out of **₦900 billion** of oil revenue, 13% is first set aside for derivation. The **federal government** then takes **52%** of the rest. How much does it receive?", "₦407.16 billion",
     "900 × 0.87 = ₦783 billion, and 52% of 783 = **₦407.16 billion**.",
     {"₦468 billion": (468, "forgets to take out derivation first"), "₦351 billion": (351, "takes away 13% and 48% of the whole amount"), "₦783 billion": (783, "is the amount left after derivation")}, 900 * F(87, 100) * F(52, 100))
calc("hard", ND, "A country's revenue is ₦5 trillion. It owes ₦12 trillion at **10%** interest a year and must also repay **₦0.8 trillion** of capital this year. What **percentage** of its revenue goes on debt servicing?", "40%",
     "Interest = ₦1.2 trillion. Total = 1.2 + 0.8 = ₦2 trillion: $\\dfrac{2}{5} \\times 100 =$ **40%**.",
     {"24%": (24, "counts only the interest"), "16%": (16, "counts only the capital"), "240%": (240, "compares the whole debt with revenue")}, (12 * F(1, 10) + F(8, 10)) / 5 * 100)
idea("hard", BU, "What is the difference between a **budget deficit** and the **national debt**?", "A deficit is for one year, and the debt is the total still owed",
     "Each new deficit usually **adds** to the debt.",
     {"A deficit is owed to banks, and the debt is owed to foreigners": "is false", "A deficit is a kind of tax, and the debt is a kind of spending": "is false", "The two are different names for the same thing": "is false"}, "Pages 361-362")
idea("hard", ND, "A government borrows heavily from **local banks**. How may this reduce private investment?", "Banks have less to lend to firms, so interest rates rise",
     "Economists call this **crowding out**.",
     {"Banks have more to lend to firms, so interest rates fall": "is the opposite", "Firms no longer need machines or buildings": "is false", "The government pays the debts of private firms": "is false"}, "Page 363")
idea("hard", RA, "An oil-producing state argues for **more derivation**, while a poor state with many people argues for **need and population**. What does this show?", "Each prefers the principle that gives it more",
     "This is why revenue sharing in Nigeria is so **hotly debated**.",
     {"Both states want the same formula": "is false", "Derivation gives every state an equal amount": "is false, since it favours producing states", "Population has no place in any formula": "is false, since it is one of the principles used"}, "Pages 365-367")
idea("hard", BU, "A government plans a balanced budget, but the **price of oil falls** by half during the year. What is the most likely result?", "A deficit, unless spending is cut",
     "**Revenue** falls short of what was planned.",
     {"A surplus, because oil is cheaper": "is wrong because the government sells oil", "No change, because the budget is law": "is wrong because revenue still falls", "A larger share for every state": "is wrong because there is less to share"}, "Pages 360-361")

paper.write(sys.argv[1])
