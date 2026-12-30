r"""SS1 Factors of production questions (Essential Economics, Chapter 4, pages 61-69).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss1-factors-of-production.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Production")
calc, idea = paper.calc, paper.idea

FP = "Factors of production"

# ======================= EASY =======================
idea("easy", FP, "What is the reward for **land**?", "Rent",
     "Each factor has its own reward: land earns **rent**.",
     {"Wages": "are the reward for labour", "Interest": "is the reward for capital", "Profit": "is the reward for the entrepreneur"}, "Page 62")
idea("easy", FP, "What is the reward for the **entrepreneur**?", "Profit",
     "**Profit** rewards the entrepreneur for bearing risks and organising production.",
     {"Rent": "is the reward for land", "Interest": "is the reward for capital", "Salary": "is a reward for labour"}, "Page 67")
idea("easy", FP, "All **human effort**, physical or mental, used in production is called", "labour",
     "A teacher's lesson and a bricklayer's work are both **labour**.",
     {"capital": "is made up of man-made assets", "land": "is made up of the gifts of nature", "enterprise": "is the organising of the other factors"}, "Page 64")
idea("easy", FP, "Which of these is **land**, in economics?", "A river",
     "Land includes all **natural resources**: soil, rivers, forests, minerals and air.",
     {"A tractor": "is man-made, so it is capital", "A fisherman": "provides labour", "A fishing boat": "is man-made, so it is capital"}, "Page 62")
idea("easy", FP, "**Man-made** goods used to produce other goods are called", "capital",
     "Examples are **machines, tools and factory buildings**.",
     {"labour": "is human effort", "land": "is a gift of nature", "profit": "is the reward of the entrepreneur"}, "Page 65")
idea("easy", FP, "Which of these is **skilled** labour?", "A surgeon",
     "**Skilled** labour needs long training or higher education.",
     {"A cleaner": "needs little training", "A night guard": "needs little training", "A messenger": "needs little training"}, "Page 64")
idea("easy", FP, "The factor of production that **combines and organises** the others is", "the entrepreneur",
     "The entrepreneur also takes the **major decisions** and bears the risk of loss.",
     {"land": "is organised by the entrepreneur", "labour": "is hired by the entrepreneur", "capital": "is provided and used by the entrepreneur"}, "Page 67")
idea("easy", FP, "The reward for **capital** is", "interest",
     "A person who lends money to a business is paid **interest**.",
     {"rent": "is the reward for land", "wages": "are the reward for labour", "bonus": "is an extra payment to workers"}, "Page 65")

# ======================= MEDIUM =======================
idea("medium", FP, "Which is a feature of **land** but **not** of capital?", "It is a free gift of nature",
     "Land was not made by people. **Capital** must be produced first.",
     {"It is useful in production": "is true of both", "It can earn an income for its owner": "is true of both, as rent or interest", "It can be owned by a person": "is true of both"}, "Pages 62 and 65")
idea("medium", FP, "Land is said to be **geographically immobile** because", "it cannot be moved from place to place",
     "A plot in Kano cannot be taken to Lagos, although its **use** can change.",
     {"it can be used for only one purpose": "is wrong because land can have many uses", "nobody is allowed to sell it": "is wrong because land can be bought and sold", "it has no value until it is farmed": "is wrong because land can be valuable for building or mining"}, "Page 62")
idea("medium", FP, "Which of these is **working** (circulating) capital?", "Flour in a bakery",
     "**Working capital** is used up or changes its form during production.",
     {"The bakery's oven": "is fixed capital, since it is used again and again", "The bakery's building": "is fixed capital", "The bakery's delivery van": "is fixed capital"}, "Page 65")
idea("medium", FP, "Roads, electricity and water supply provided by the **government** are examples of", "social capital",
     "These **amenities** help all firms to produce.",
     {"liquid capital": "is money for day-to-day running", "working capital": "is made up of raw materials and fuel", "human capital": "is the skill and knowledge of people"}, "Page 66")
idea("medium", FP, "The fall in the value of a machine because of **wear and tear** is called", "depreciation",
     "Firms set money aside for **depreciation** so that they can replace old machines.",
     {"inflation": "is a general rise in prices", "devaluation": "is a cut in the official value of a currency", "capital formation": "is an increase in the stock of capital"}, "Pages 65 and 67")
idea("medium", FP, "An increase in a country's stock of **machines, buildings and equipment** is called", "capital formation",
     "It needs **savings**, which are turned into investment.",
     {"capital consumption": "is the using up of existing capital", "capital market": "is where long-term funds are raised", "capital flight": "is the movement of money out of a country"}, "Page 66")
idea("medium", FP, "Which shows the **vicious circle of poverty**?", "Low income, low savings, low investment, low output, low income",
     "Each step leads to the next, so a poor country may **stay** poor.",
     {"High income, high savings, high investment, high output, high income": "is a circle of growth, not of poverty", "Low prices, high demand, high output, high profit, low prices": "is about a market", "Low rainfall, low harvest, high prices, low demand, low rainfall": "is wrong because demand does not affect rainfall"}, "Page 66")
idea("medium", FP, "Which of these would help **capital formation** in Nigeria?", "Higher savings, invested in industry",
     "Savings give banks the money to **lend** to producers.",
     {"More spending on imported luxuries": "reduces savings", "Large sums spent on parties": "reduces savings", "Machines left without repairs": "leads to capital consumption"}, "Pages 66-67")
idea("medium", FP, "Why is **labour** different from the other factors of production?", "It has feelings and must be motivated",
     "Workers do better when they are **well treated** and fairly paid.",
     {"It is fixed in supply for all time": "is wrong because the labour force can grow", "It earns no reward": "is wrong because it earns wages", "It can be stored for later use": "is wrong because an unused day of work is lost"}, "Page 64")
idea("medium", FP, "The supply of **land** to a whole country is usually said to be", "fixed",
     "People can use land better, but they can hardly **increase** its area.",
     {"rising every year": "is wrong because the area of a country hardly changes", "falling as prices rise": "is wrong because price does not change the total area", "equal to the supply of labour": "is wrong because the two are not linked"}, "Page 62")
idea("medium", FP, "Chika saves money, rents a shop, hires two tailors and buys sewing machines to start a business. Her main role is that of", "an entrepreneur",
     "She **brings together** land, labour and capital, and takes the risk.",
     {"a landlord": "would be the person who rents out the shop", "a hired worker": "would be one of the tailors", "a money lender": "would lend money and earn interest"}, "Page 67")

# ======================= HARD =======================
calc("hard", FP, "In a month, a firm pays ₦80,000 for its shop, ₦300,000 to its workers, and ₦20,000 on a bank loan. The owner is left with ₦150,000. How much is paid as the reward for **capital**?", "₦20,000",
     "The payment on a loan is **interest**, the reward for capital.",
     {"₦80,000": (80000, "is rent, the reward for land"), "₦300,000": (300000, "is wages, the reward for labour"), "₦150,000": (150000, "is profit, the reward for the entrepreneur")}, 20000)
calc("hard", FP, "A machine bought for **₦900,000** will last **6 years** and then be worth nothing. Its value falls by the same amount each year. What is it worth after **2 years**?", "₦600,000",
     "It loses ₦900,000 ÷ 6 = ₦150,000 a year: ₦900,000 − 2 × ₦150,000 = **₦600,000**.",
     {"₦300,000": (2 * F(900000, 6), "is the value lost in 2 years"), "₦150,000": (F(900000, 6), "is the value lost in one year"), "₦450,000": (F(900000, 2), "divides the price by 2")}, 900000 - 2 * F(900000, 6))
idea("hard", FP, "A country's machines wear out **faster** than it replaces them. The country is experiencing", "capital consumption",
     "Its stock of capital is **shrinking**, so future output may fall.",
     {"capital formation": "is an increase in the stock of capital", "labour mobility": "is the movement of workers", "economies of scale": "are cost savings from producing more"}, "Page 67")
calc("hard", FP, "In a year, a country adds **₦500 billion** of new machines and buildings, while **₦180 billion** of old ones wear out. What is its **net** capital formation?", "₦320 billion",
     "Net = new capital − depreciation = 500 − 180 = **₦320 billion**.",
     {"₦680 billion": (500 + 180, "adds depreciation instead of subtracting it"), "₦500 billion": (500, "is gross capital formation"), "₦180 billion": (180, "is depreciation")}, 500 - 180)
idea("hard", FP, "Which of these is **capital** in economics?", "The kiosk from which a trader sells phones",
     "Capital is a **man-made** asset that helps in production. The kiosk helps to provide a service.",
     {"The phone used by a pupil to play games": "is a consumer good", "The skill of the trader": "is part of labour, or human capital", "The land on which the kiosk stands": "is a natural resource"}, "Page 65")
idea("hard", FP, "An economist says that money in a bank account is **not itself** a factor that makes goods. Why?", "Money must first be turned into real assets or materials",
     "It is the machines, tools and raw materials that **produce** goods. Money only helps to buy them.",
     {"Money is a gift of nature like land": "is wrong because money is made by people", "Money cannot be used to buy machines": "is false", "Money always loses its value in a year": "is not the reason, and is not always true"}, "Page 65")
idea("hard", FP, "Which of these risks is borne by the **entrepreneur**, not by a hired worker?", "Loss of the money invested if the goods do not sell",
     "Workers must be paid agreed wages, but the owner's reward is **uncertain**.",
     {"Loss of a week's wages through absence from work": "is borne by the worker", "Injury at work while using a machine": "is a risk mainly to the worker", "Transfer to another branch far from home": "is a risk to the worker"}, "Pages 67-68")

paper.write(sys.argv[1])
