r"""SS2 The value of money, demand for money and price index numbers questions (Essential Economics, Chapters 35 and 36, pages 377-384).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss2-value-of-money-and-price-index.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Money and Inflation")
calc, idea = paper.calc, paper.idea

DM, VM, PI, MM = "Demand for and supply of money", "Value of money and the quantity theory", "Price index numbers", "Financial Institutions / Money and capital markets"

# ======================= EASY =======================
idea("easy", DM, "Keeping money to pay for **daily needs** such as food and transport is the", "transactions motive",
     "People hold it to cover the time **between one payday and the next**.",
     {"speculative motive": "is keeping money to gain from changes in the prices of bonds", "precautionary motive": "is keeping money for emergencies", "profit motive": "is the wish to make a profit"}, "Page 381")
idea("easy", DM, "Keeping money in case of **sudden illness** or an accident is the", "precautionary motive",
     "It is money for **unexpected** needs.",
     {"transactions motive": "is keeping money for daily needs", "speculative motive": "is keeping money to gain from changes in the prices of bonds", "export motive": "is not a motive for holding money"}, "Page 381")
idea("easy", DM, "The three motives for holding money were put forward by", "J. M. Keynes",
     "He called the desire to hold money **liquidity preference**.",
     {"Thomas Malthus": "wrote about population", "Adam Smith": "wrote *The Wealth of Nations*", "Karl Marx": "wrote *Capital*"}, "Page 381")
idea("easy", VM, "The **value of money** means", "what a given amount of money can buy",
     "It is also called the **purchasing power** of money.",
     {"the number printed on a note": "is its face value", "the cost of printing a note": "is very small", "the weight of the coins": "is not its value"}, "Page 382")
idea("easy", VM, "When the general level of prices **rises**, the value of money", "falls",
     "The two move in **opposite** directions.",
     {"rises": "is the opposite", "does not change": "ignores the rise in prices", "becomes zero at once": "is false"}, "Page 382")
idea("easy", PI, "In a price index, the **base year** is given the value", "100",
     "Other years are **compared** with it.",
     {"0": "would make comparison impossible", "1,000": "is not the usual value", "50": "is not the usual value"}, "Page 383")
calc("easy", PI, "A packet of sugar cost **₦20** in the base year and costs **₦30** now. What is its **price index** now?", "150",
     "$\\dfrac{30}{20} \\times 100 =$ **150**, so the price has risen by 50%.",
     {"50": (50, "is only the percentage rise"), "67": (F(20, 30) * 100, "divides the old price by the new one"), "110": (110, "adds the rise of ₦10 to 100")}, F(30, 20) * 100, rounded=True)
idea("easy", DM, "The **supply of money** in a country is made up of", "currency in circulation and bank deposits",
     "Deposits can be spent by **transfer or cheque**.",
     {"gold mines and oil wells": "are natural resources", "land and houses": "are wealth but not money", "imports and exports": "are part of foreign trade"}, "Page 382")

# ======================= MEDIUM =======================
idea("medium", DM, "What usually happens to the **transactions** demand for money when a person's income rises?", "It rises, because the person spends more",
     "Larger **daily spending** needs more cash in hand.",
     {"It falls, because the person spends less": "is wrong because people usually spend more", "It becomes zero, because the person is rich": "is false", "It does not change in any case": "ignores the effect of income"}, "Page 381")
idea("medium", DM, "The **speculative** demand for money depends mainly on", "the rate of interest",
     "When interest rates are **high**, people prefer to hold bonds instead of cash.",
     {"the size of the family": "affects the other motives more", "the date of payday": "affects the transactions motive", "the fear of illness": "affects the precautionary motive"}, "Pages 381-382")
idea("medium", DM, "Which action by the Central Bank **increases** the supply of money?", "Buying government securities from the public",
     "The bank pays with money that enters **circulation**.",
     {"Raising the cash reserve ratio": "leaves banks with less to lend", "Raising the bank rate": "discourages borrowing", "Calling for special deposits": "takes cash away from banks"}, "Page 382")
idea("medium", VM, "In the equation **MV = PT**, what does V stand for?", "The velocity of circulation of money",
     "It is the average number of times each naira is **spent** in a year.",
     {"The value of imports": "does not appear in the equation", "The volume of goods sold": "is T, the volume of transactions", "The value added tax": "does not appear in the equation"}, "Page 384")
calc("medium", VM, "In a country, M = **₦200 million**, V = **5** and T = **50 million** transactions. What is the average price, P, using **MV = PT**?", "₦20",
     "P = $\\dfrac{200 \\times 5}{50}$ = **₦20**.",
     {"₦0.80": (F(200, 250), "divides M by V and T"), "₦4": (4, "leaves out V"), "₦1,000": (1000, "is MV in millions of naira")}, F(200 * 5, 50))
idea("medium", VM, "According to the **quantity theory**, if V and T do not change, doubling the money supply will", "double the price level",
     "P moves in **proportion** to M.",
     {"halve the price level": "is the opposite", "leave the price level unchanged": "is wrong because M affects P", "double the output of goods": "is wrong because T does not change"}, "Page 384")
calc("medium", PI, "The price index rose from **150** in 2023 to **180** in 2024. By what percentage did prices rise?", "20%",
     "$\\dfrac{30}{150} \\times 100 =$ **20%**.",
     {"30%": (30, "gives the rise in points"), "80%": (80, "compares with the base year"), "16.7%": (F(30, 180) * 100, "divides by the new index")}, F(180 - 150, 150) * 100, rounded=True)
idea("medium", PI, "Why are **weights** used in a cost-of-living index?", "People spend more on some goods than on others",
     "A rise in the price of food **matters more** than a rise in the price of matches.",
     {"Some goods are heavier to carry than others": "misreads the word \"weight\"", "All goods rise in price by the same amount": "would make weights unnecessary", "The index must always be above 100": "is false"}, "Page 383")
calc("medium", PI, "A family spends **60%** of its income on food and **40%** on other goods. The index for food is **140** and for other goods **110**. What is the **weighted** price index?", "128",
     "0.6 × 140 + 0.4 × 110 = 84 + 44 = **128**.",
     {"125": (125, "is the simple average"), "122": (122, "swaps the weights"), "250": (250, "adds the two indices")}, F(6, 10) * 140 + F(4, 10) * 110)
idea("medium", MM, "The market in which a company sells **new** shares for the first time is the", "primary market",
     "It is also called the **new issue** market.",
     {"secondary market": "is where existing shares are traded", "money market": "is for short-term loans", "black market": "is an illegal market"}, "Page 379")
idea("medium", MM, "In Nigeria, which body carries out the **clearing and settlement** of deals on the stock exchange?", "CSCS",
     "It is the Central Securities **Clearing System**.",
     {"NCC": "regulates telephone companies", "NAICOM": "regulates insurance companies", "NIPOST": "is the postal service"}, "Page 379")

# ======================= HARD =======================
calc("hard", VM, "Prices rise by **25%**. By what percentage does the **value of money** fall?", "20%",
     "₦100 now buys what $\\dfrac{100}{1.25} =$ ₦80 bought before, a fall of **20%**.",
     {"25%": (25, "assumes that the fall is equal to the rise in prices"), "80%": (80, "is the value left"), "75%": (75, "subtracts 25 from 100")}, (1 - 1 / F(125, 100)) * 100)
calc("hard", VM, "The money supply grows by **32%** in a year in which output (T) grows by **10%**. If V does not change, by what percentage do prices rise, according to **MV = PT**?", "20%",
     "P rises by a factor of $\\dfrac{1.32}{1.10} = 1.2$, which is **20%**.",
     {"22%": (22, "subtracts the two rates instead of dividing"), "42%": (42, "adds the two rates"), "32%": (32, "ignores the growth of output")}, (F(132, 110) - 1) * 100)
calc("hard", PI, "Wages rose from **₦50,000 to ₦80,000** while the cost-of-living index rose from **100 to 125**. By what percentage did **real wages** rise?", "28%",
     "Real wage = 80,000 ÷ 1.25 = ₦64,000, a rise of $\\dfrac{14\\,000}{50\\,000} =$ **28%**.",
     {"60%": (60, "is the rise in money wages"), "35%": (35, "subtracts 25% from 60%"), "25%": (25, "is the rise in the cost of living")}, (F(80000, 125) * 100 / 50000 - 1) * 100)
calc("hard", PI, "Use the table.\n\n| Item | Weight | Price index |\n|---|---|---|\n| Food | 5 | 160 |\n| Housing | 3 | 120 |\n| Transport | 2 | 150 |\n\nWhat is the **weighted** index?", "146",
     "(5 × 160 + 3 × 120 + 2 × 150) ÷ 10 = 1,460 ÷ 10 = **146**.",
     {"143": (F(430, 3), "is the simple average"), "1,460": (1460, "forgets to divide by the total weight"), "430": (430, "adds the three indices")}, F(5 * 160 + 3 * 120 + 2 * 150, 10), rounded=True)
idea("hard", PI, "Why may a cost-of-living index be **misleading** if the same basket of goods is used for twenty years?", "People's spending habits change",
     "For example, families now spend on **phone data**, which was not in old baskets.",
     {"Prices never change over twenty years": "is false", "The base year has no index": "is false, since its index is 100", "An index cannot go above 200": "is false"}, "Page 383")
idea("hard", DM, "Interest rates on savings are **very low**, and people expect the prices of bonds to fall. What will they probably do?", "Hold more money and fewer bonds",
     "Little interest is **lost** by holding cash, and falling bond prices would bring a loss.",
     {"Hold less money and more bonds": "is likely when bond prices are expected to rise", "Borrow money to buy bonds at once": "would lead to a loss if prices fell", "Refuse to use money for daily needs": "is false"}, "Pages 381-382")
idea("hard", VM, "The money supply **doubles**, but prices rise by only 30%. Which could explain this under **MV = PT**?", "Output rose and money was spent more slowly",
     "A higher **T** or a lower **V** weakens the effect of M on P.",
     {"Output fell and money was spent faster": "would make prices rise by more than 100%", "Output and velocity did not change": "would make prices double", "The number of notes was counted twice": "is not an economic explanation"}, "Page 384")

paper.write(sys.argv[1])
