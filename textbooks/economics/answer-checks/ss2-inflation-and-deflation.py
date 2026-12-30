r"""SS2 Inflation and deflation questions (Essential Economics, Chapter 37, pages 385-391).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss2-inflation-and-deflation.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Money and Inflation")
calc, idea = paper.calc, paper.idea

IN, DE = "Inflation", "Deflation"

# ======================= EASY =======================
idea("easy", IN, "A **persistent rise** in the general level of prices is called", "inflation",
     "One price rise is not inflation. **Most** prices must keep on rising.",
     {"deflation": "is a persistent fall in prices", "devaluation": "is a cut in the value of a currency", "taxation": "is the raising of money by the government"}, "Page 385")
idea("easy", DE, "A **persistent fall** in the general level of prices is called", "deflation",
     "The **value of money** rises during this period.",
     {"inflation": "is a persistent rise in prices", "reflation": "is a policy to raise demand again", "stagflation": "is inflation together with stagnation"}, "Page 389")
idea("easy", IN, "\"Too much money chasing **too few goods**\" describes", "demand-pull inflation",
     "Total demand is greater than the **supply** of goods.",
     {"cost-push inflation": "starts from rising costs", "deflation": "is a fall in prices", "a price ceiling": "is the highest price allowed by law"}, "Page 385")
idea("easy", IN, "Inflation caused by a rise in **wages and prices of raw materials** is", "cost-push inflation",
     "Producers pass the higher **costs** on to buyers.",
     {"demand-pull inflation": "starts from too much spending", "deflation": "is a fall in prices", "creeping deflation": "is not caused by rising costs"}, "Page 385")
idea("easy", IN, "Prices that rise so fast that money **quickly loses almost all its value** show", "hyperinflation",
     "It is also called **galloping** or runaway inflation.",
     {"creeping inflation": "is slow and steady", "deflation": "is a fall in prices", "price stability": "means that prices hardly change"}, "Pages 385-386")
idea("easy", IN, "During inflation, the **value of money**", "falls",
     "Each naira buys **less** than before.",
     {"rises": "happens during deflation", "stays the same": "happens when prices are stable", "doubles": "is false"}, "Page 387")
idea("easy", IN, "Who is likely to be **hurt most** by inflation?", "A pensioner on a fixed income",
     "The income stays the same while **prices rise**.",
     {"A trader who can raise prices": "can keep up with inflation", "A person who owes a large debt": "gains, because the debt loses value", "A landlord who raises the rent": "can keep up with inflation"}, "Page 387")
idea("easy", DE, "Which is a likely effect of **deflation**?", "Firms cut output and jobs",
     "Falling prices reduce **profits**.",
     {"Firms hire many more workers": "is wrong because profits are falling", "The value of money falls": "happens during inflation", "Borrowers find debts easier to repay": "is wrong because debts become heavier"}, "Page 390")

# ======================= MEDIUM =======================
calc("medium", IN, "The price index was **120** last year and is **138** this year. What is the **rate of inflation**?", "15%",
     "$\\dfrac{138 - 120}{120} \\times 100 =$ **15%**.",
     {"18%": (18, "gives the rise in points, not in per cent"), "38%": (38, "compares with the base year"), "13%": (F(18, 138) * 100, "divides by the new index")}, F(138 - 120, 120) * 100, rounded=True)
idea("medium", IN, "Why do **borrowers gain** and lenders lose when there is unexpected inflation?", "The money repaid is worth less than the money lent",
     "₦10,000 repaid next year buys **less** than ₦10,000 lent today.",
     {"Borrowers no longer have to repay": "is false", "Lenders receive more goods than they gave up": "is the opposite", "The interest rate becomes zero by law": "is false"}, "Pages 386-387")
idea("medium", IN, "Which Central Bank action helps to **reduce** demand-pull inflation?", "Raising the bank rate",
     "Loans become **dearer**, so people and firms spend less.",
     {"Buying treasury bills from the public": "puts more money into circulation", "Lowering the cash reserve ratio": "lets banks lend more", "Printing more notes": "adds to demand"}, "Page 387")
idea("medium", IN, "Which **fiscal** measure helps to control demand-pull inflation?", "Cutting government spending",
     "**Higher taxes** would also reduce demand.",
     {"Raising the bank rate": "is a monetary measure", "Selling government securities to banks": "is a monetary measure", "Lowering income tax": "would increase demand"}, "Page 387")
idea("medium", IN, "The naira loses value against the dollar, and the price of imported machines, fuel and wheat rises. This leads to", "cost-push inflation",
     "It is sometimes called **imported** inflation.",
     {"deflation": "is wrong because prices are rising", "a budget surplus": "is about government revenue", "demand-pull inflation": "starts from too much spending at home"}, "Page 385")
idea("medium", IN, "Workers ask for higher pay because prices have risen, and firms then raise prices to pay the workers. This is a", "wage-price spiral",
     "Each rise **leads to** another.",
     {"balanced budget": "is equal revenue and spending", "price ceiling": "is a maximum price", "trade cycle": "is the rise and fall of business activity"}, "Page 388")
idea("medium", IN, "**Stagflation** means that", "prices rise while output stagnates",
     "**Unemployment** is high at the same time.",
     {"prices fall while output grows": "is the opposite", "prices and output both stay the same": "would be stability", "prices fall while wages rise": "is not what the term means"}, "Page 389")
idea("medium", DE, "Which policy would help to **end deflation**?", "Cutting taxes and raising government spending",
     "Both put more **money** into people's hands.",
     {"Raising taxes and cutting government spending": "would reduce demand further", "Raising the cash reserve ratio": "would reduce lending", "Selling government securities to the public": "would take money out of circulation"}, "Page 390")
idea("medium", DE, "Why may people **put off buying** a car during deflation?", "They expect it to be cheaper later",
     "Lower spending then makes the **slump** worse.",
     {"They expect it to be dearer later": "would make them buy at once", "They have too much money": "is not the reason", "Cars stop working when prices fall": "is false"}, "Page 390")
idea("medium", IN, "How does inflation affect a country's **exports**, if the exchange rate does not change?", "They become dearer to foreigners",
     "Foreign buyers may turn to **other countries**.",
     {"They become cheaper to foreigners": "is wrong because prices have risen", "They are not affected": "is wrong because their prices rise", "They are given away free": "is false"}, "Page 387")
idea("medium", IN, "**Creeping** inflation is", "a slow and steady rise in prices",
     "A mild rate, of 2 or 3 per cent, may even **encourage** producers.",
     {"a sudden doubling of all prices": "is closer to hyperinflation", "a slow and steady fall in prices": "is deflation", "a rise in the price of one good only": "is not inflation at all"}, "Page 386")

# ======================= HARD =======================
calc("hard", IN, "Inflation is **20%** a year. Garri that costs ₦1,000 today will cost how much after **two years**?", "₦1,440",
     "1,000 × 1.2 = 1,200, and 1,200 × 1.2 = **₦1,440**.",
     {"₦1,400": (1400, "adds 20% of the first price twice"), "₦1,200": (1200, "is the price after one year"), "₦1,040": (1040, "adds 2% twice")}, 1000 * F(12, 10) ** 2)
calc("hard", IN, "Dayo lends **₦50,000** for a year at **10%** interest. Prices rise by **25%** in the year. What is the money he receives worth at the **prices of a year ago**?", "₦44,000",
     "He receives ₦55,000, and 55,000 ÷ 1.25 = **₦44,000**. In real terms, he has lost.",
     {"₦55,000": (55000, "ignores the rise in prices"), "₦41,250": (41250, "takes 25% off instead of dividing by 1.25"), "₦40,000": (40000, "leaves out the interest")}, 50000 * F(110, 100) / F(125, 100))
idea("hard", IN, "Prices are rising because a **drought** has cut food supplies. Why may raising interest rates **not** be the best cure?", "It cuts demand but does not produce more food",
     "The cause is on the **supply** side, so output must be raised.",
     {"It increases the supply of money": "is false, since it reduces lending", "It makes the drought last longer": "is false", "It lowers the cost of borrowing for farmers": "is the opposite of what it does"}, "Pages 386-388")
idea("hard", IN, "During rapid inflation, many people move their savings into **land, gold or dollars**. Which function of money has failed?", "Store of value",
     "They choose assets that will **keep** their worth.",
     {"Unit of weight": "is not a function of money", "Measure of distance": "is not a function of money", "Token of friendship": "is not a function of money"}, "Pages 387-388")
idea("hard", IN, "Why may **price control** alone fail to stop demand-pull inflation?", "It hides the excess demand without removing it",
     "**Queues and black markets** appear, because people still want more than there is.",
     {"It raises the supply of goods too much": "is wrong because low prices discourage producers", "It takes too much money out of circulation": "is wrong because it takes out none", "It makes buyers want fewer goods": "is wrong because low prices encourage buying"}, "Page 388")
idea("hard", IN, "Which of these people **gains** from inflation that was not expected?", "A farmer repaying a fixed-interest loan",
     "The farmer's crops sell for more, but the **debt** stays the same.",
     {"A teacher on a fixed salary": "loses, because the salary buys less", "A widow living on savings in cash": "loses, because the savings buy less", "A bank that lent at a fixed rate": "loses, because it is repaid in cheaper money"}, "Pages 386-387")
idea("hard", DE, "Prices fall by 10% while a worker's money wage **stays the same**. What has happened to the worker's real wage, and what danger remains?", "It has risen, but the worker may lose the job",
     "In deflation, those who keep their jobs gain, but falling profits cause **layoffs**.",
     {"It has fallen, and the worker may lose the job": "is wrong because the wage buys more", "It has risen, and the job is quite safe": "ignores the unemployment that deflation brings", "It has not changed, and there is no danger": "is wrong because prices have fallen"}, "Page 390")

paper.write(sys.argv[1])
