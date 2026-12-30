r"""SS1 Public corporations, joint ventures and co-operatives questions (Essential Economics, Chapter 10, pages 109-122).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss1-public-corporations-and-co-operatives.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Business Organisations")
calc, idea = paper.calc, paper.idea

PC, CO, BF = "Public corporations and joint ventures", "Co-operative societies", "Sources and problems of business finance"

# ======================= EASY =======================
idea("easy", PC, "A business set up by an **Act of Parliament** and owned by the government is a", "public corporation",
     "It is also called a **statutory** corporation.",
     {"public limited company": "is owned by shareholders and formed under company law", "partnership": "is formed by agreement between partners", "co-operative society": "is owned by its members"}, "Page 109")
idea("easy", PC, "What is the **main aim** of a public corporation?", "To provide essential services",
     "Examples of such services are ports, railways and **electricity**.",
     {"To make the highest possible profit": "is the main aim of private firms", "To pay dividends to shareholders": "is wrong because it has no private shareholders", "To compete with small traders": "is not its aim"}, "Page 109")
idea("easy", CO, "A business owned by people who come together to **promote their common interests** is a", "co-operative society",
     "Members **pool** their resources to help one another.",
     {"public corporation": "is owned by the government", "joint stock company": "is formed mainly to make a profit", "sole proprietorship": "is owned by one person"}, "Page 116")
idea("easy", CO, "In a co-operative society, each member has", "one vote, whatever the number of shares held",
     "This makes co-operatives **democratic**.",
     {"one vote for each share held": "is how a company usually votes", "no vote at all": "is false, since members elect the committee", "votes based on age": "is false"}, "Page 116")
idea("easy", PC, "Which of these is a **public corporation**?", "Nigerian Railway Corporation",
     "It is owned by the **Federal Government**.",
     {"A corner shop": "is usually a sole proprietorship", "A family bakery": "is a private business", "A law firm": "is usually a partnership"}, "Page 109")
idea("easy", CO, "A society whose members **save together** and lend money to one another is a", "thrift and credit co-operative",
     "It helps people with low incomes to **save and borrow** cheaply.",
     {"consumers' co-operative": "buys goods in bulk for its members", "producers' co-operative": "helps members to make or sell their products", "public corporation": "is owned by the government"}, "Page 117")
idea("easy", PC, "A business owned **jointly** by the government and a private company is a", "joint venture",
     "**Resources and risks** are shared by the owners.",
     {"sole proprietorship": "has one owner", "consumers' co-operative": "is owned by its members", "general partnership": "is formed by private individuals"}, "Page 120")
idea("easy", BF, "Buying goods now and **paying the supplier later** is called", "trade credit",
     "It gives a business time to **sell the goods** before paying for them.",
     {"overdraft": "is a loan from a bank through a current account", "hire purchase": "is paying for an item in instalments while using it", "grant": "is money that does not have to be paid back"}, "Page 120")

# ======================= MEDIUM =======================
idea("medium", PC, "Who appoints the **board of directors** of a public corporation?", "The government",
     "In a public limited company, the **shareholders** elect the board.",
     {"The shareholders": "elect the board of a company", "The customers": "have no such power", "The trade unions": "speak for workers but do not appoint the board"}, "Pages 109 and 115")
idea("medium", PC, "Why does the government, and not a private firm, often provide **water and railways**?", "They need huge capital, and returns are slow",
     "Private investors may be **unwilling** to put money into such projects.",
     {"They are not needed by the public": "is false", "They always bring in very quick profits": "is false, since quick profits would attract private firms", "They cost very little to set up": "is false"}, "Pages 110-112")
idea("medium", PC, "Which is a common **problem** of public corporations in Nigeria?", "Political interference",
     "Board members may be chosen for **political** reasons and not for their skill.",
     {"Too much competition from other railways": "is false, since many are monopolies", "Too little work for the government to do": "is not a problem of corporations", "Too many private shareholders": "is false, since the government owns them"}, "Pages 110 and 114")
idea("medium", PC, "If a public corporation makes a **loss**, who finally bears it?", "Taxpayers",
     "The government covers the loss with **public money**.",
     {"Shareholders": "do not exist in a public corporation", "The board members personally": "are not liable for its losses", "Foreign customers": "are not responsible for its losses"}, "Page 109")
idea("medium", CO, "How is the **surplus** of a consumers' co-operative shared?", "According to how much each member bought",
     "This is called sharing according to **patronage**.",
     {"According to the age of the members": "is false", "Equally among all the workers": "is false", "According to each member's political party": "is false"}, "Page 116")
idea("medium", CO, "Why can a **consumers'** co-operative sell goods to members at low prices?", "It buys in bulk and cuts out middlemen",
     "The profits of **wholesalers and retailers** are saved.",
     {"It receives all its goods free of charge": "is false", "It sells only goods that are damaged": "is false", "It pays no rent, wages or transport costs": "is false"}, "Pages 116-118")
idea("medium", CO, "Cocoa farmers form a society to **store and sell** their cocoa together. This is a", "producers' co-operative",
     "Together, they can bargain for a **better price**.",
     {"consumers' co-operative": "buys goods for its members to use", "thrift and credit co-operative": "deals with savings and loans", "joint venture": "is a business shared by two or more firms or by government and firms"}, "Page 116")
idea("medium", CO, "Which is a **weakness** of co-operative societies?", "Managers may lack training",
     "Officers are elected from among the members and often work only **part-time**.",
     {"Members have no say in decisions": "is false, since each member has a vote", "They are owned by foreigners": "is false", "They force members to buy at high prices": "is false, since they aim at low prices"}, "Pages 118-119")
idea("medium", PC, "What is a **reason** for forming a joint venture between government and private investors?", "To combine public funds with private skills",
     "It aims to avoid the inefficiency of full **government ownership**.",
     {"To make sure that no profit is made": "is false, since joint ventures aim to make a profit", "To avoid the use of any capital": "is false, since capital is needed", "To put an end to all private business": "is false, since a private firm takes part"}, "Page 120")
idea("medium", BF, "A transporter pays for a bus **in instalments** while using it. This method of finance is", "hire purchase",
     "The buyer becomes the owner after paying the **last instalment**.",
     {"trade credit": "is given by suppliers for goods bought for resale or production", "a debenture": "is a long-term loan to a company", "retained profit": "is profit kept in the business"}, "Page 120")
idea("medium", BF, "Which problem of Nigerian businesses is caused by **poor infrastructure**?", "Firms must buy generators and fuel",
     "Irregular **electricity** raises the cost of production.",
     {"Managers steal company money": "is a problem of dishonesty", "Customers prefer foreign goods": "is a problem of taste", "Workers are not well trained": "is a problem of skills"}, "Page 121")

# ======================= HARD =======================
calc("hard", CO, "A consumers' co-operative has a surplus of **₦300,000** to share according to patronage. Members bought goods worth ₦2,000,000 in all. Halima bought goods worth **₦80,000**. What is her share?", "₦12,000",
     "She made $\\dfrac{80\\,000}{2\\,000\\,000} = 4\\%$ of the purchases: 4% of ₦300,000 = **₦12,000**.",
     {"₦3,200": (F(4, 100) * 80000, "takes 4% of her purchases"), "₦80,000": (80000, "is the value of her purchases"), "₦24,000": (F(8, 100) * 300000, "uses 8% instead of 4%")}, F(80000, 2000000) * 300000)
idea("hard", PC, "A public corporation and a public limited company are **different** because", "one is owned by the state and the other by shareholders",
     "The word **public** means government-owned in the first, and open to the public in the second.",
     {"one is large and the other is always small": "is wrong because both are usually large", "one can be sued and the other cannot": "is wrong because both are legal entities", "one has a board of directors and the other has none": "is wrong because both have boards"}, "Page 115")
idea("hard", PC, "An electricity corporation is the **only supplier** in the country. Why might this harm consumers?", "Without rivals, it may be inefficient or charge too much",
     "Consumers have **no other supplier** to turn to.",
     {"With no rivals, it must keep its prices very low": "is wrong because competition, not monopoly, pushes prices down", "Consumers will have too many suppliers to choose from": "is false", "It is certain to close down within one year": "is false"}, "Pages 111 and 114")
idea("hard", CO, "Ten members hold these shares in a co-operative: one holds 500, and nine hold 10 each. How many votes does the **largest** shareholder have at a meeting?", "One, the same as every other member",
     "Co-operatives follow the rule of **one member, one vote**.",
     {"500, one for each share held": "is how a company would vote", "Fifty, one for every ten shares": "is not a co-operative rule", "None, because the holding is too large": "is false, since every member can vote"}, "Page 116")
idea("hard", BF, "A small company wants money for **twenty years** to build a factory. Which source is **least** suitable?", "Bank overdraft",
     "An **overdraft** is a short-term loan that the bank can call back at any time.",
     {"Issue of shares": "gives long-term capital", "Issue of debentures": "gives a long-term loan", "Loan from a development bank": "is meant for long-term projects"}, "Pages 98 and 120")
idea("hard", CO, "Which best shows the difference between a co-operative and a **limited liability company**?", "The co-operative puts members' welfare before profit",
     "A company's main aim is to **make a profit** for its shareholders.",
     {"The co-operative is not registered, but the company is": "is wrong because both are registered", "The co-operative has no members, but the company has": "is false", "The co-operative has a board elected by the government": "is false. Its committee is elected by members"}, "Page 119")
idea("hard", BF, "Why may a firm prefer **retained profits** to a bank loan?", "No interest has to be paid",
     "Ploughing back profit is the cheapest source, since there is **no lender** to repay.",
     {"It gives far more money than any bank": "is wrong because profits may be small", "It must be repaid within a year": "is false, since it is not a loan", "It increases the dividend paid this year": "is wrong because less is left for dividends"}, "Pages 98 and 120")

paper.write(sys.argv[1])
