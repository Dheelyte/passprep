r"""SS3 Balance of payments and exchange rates questions (Essential Economics, Chapter 45, pages 448-455).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss3-balance-of-payments-and-exchange-rates.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("International Trade")
calc, idea = paper.calc, paper.idea

BP, EX = "Balance of payments", "Exchange rates and devaluation"

# ======================= EASY =======================
idea("easy", BP, "A record of all **payments to and receipts from** other countries in a year is the", "balance of payments",
     "It covers goods, services and **movements of capital**.",
     {"balance sheet": "shows what a business owns and owes", "national budget": "shows the government's revenue and spending", "terms of trade": "compare export and import prices"}, "Page 448")
idea("easy", BP, "The difference between the values of **visible** exports and imports is the", "balance of trade",
     "It covers **goods** only, not services.",
     {"balance of payments": "covers goods, services and capital", "terms of trade": "compare prices", "rate of exchange": "is the price of a currency"}, "Page 435")
idea("easy", EX, "The price of one currency **in terms of another** is the", "exchange rate",
     "For example, the number of **naira for one dollar**.",
     {"interest rate": "is the price of borrowing", "inflation rate": "is the speed at which prices rise", "tax rate": "is the share of income taken in tax"}, "Page 452")
idea("easy", EX, "When the **government lowers** the official value of its currency, this is called", "devaluation",
     "It is a **deliberate** decision.",
     {"inflation": "is a rise in the general price level", "revaluation": "raises the value of the currency", "deflation": "is a fall in the general price level"}, "Page 452")
idea("easy", EX, "When a currency loses value because of **demand and supply** in the market, this is called", "depreciation",
     "No government order is **needed**.",
     {"revaluation": "is an official rise in value", "appreciation": "is a rise in value in the market", "privatisation": "is the sale of state firms"}, "Page 452")
idea("easy", BP, "When a country's payments to other countries are **greater** than its receipts, it has a balance of payments", "deficit",
     "It must **borrow** or use its reserves.",
     {"surplus": "means that receipts are greater", "equilibrium": "means that the two are equal", "quota": "is a limit on quantity"}, "Page 449")
idea("easy", BP, "Where in the balance of payments are **exports of goods** recorded?", "Current account",
     "Services such as **shipping and tourism** are recorded there too.",
     {"Savings account": "is a kind of bank account", "Capital account": "records loans and investments", "Reserve account": "shows how the balance is settled"}, "Page 448")
idea("easy", BP, "A **loan** received from another country is recorded in the", "capital account",
     "The capital account also records foreign **investment**.",
     {"current account": "records trade in goods and services", "savings account": "is a kind of bank account", "trading account": "belongs to a business"}, "Page 448")

# ======================= MEDIUM =======================
calc("medium", BP, "A country's figures, in millions of dollars, are: visible exports 500, visible imports 620, invisible exports 180, invisible imports 110. What is its **current account balance**?", "−50 million dollars",
     "(500 + 180) − (620 + 110) = 680 − 730 = **−50 million dollars**.",
     {"−120 million dollars": (-120, "is the balance of trade alone"), "50 million dollars": (50, "has the wrong sign"), "70 million dollars": (70, "is the balance on services alone")}, 500 + 180 - 620 - 110)
calc("medium", EX, "The exchange rate is **₦1,500 to the dollar**. How much in naira will an importer need for goods worth **2,400 dollars**?", "₦3,600,000",
     "2,400 × 1,500 = **₦3,600,000**.",
     {"₦360,000": (360000, "has one zero too few"), "₦36,000,000": (36000000, "has one zero too many"), "₦900,000": (900000, "subtracts 1,500 from 2,400 and then multiplies by 1,000")}, 2400 * 1500)
idea("medium", EX, "A devaluation of the naira makes Nigeria's **exports**", "cheaper to foreigners",
     "Each dollar now buys **more naira**.",
     {"dearer to foreigners": "is the effect of a revaluation", "illegal to foreigners": "is false", "free to foreigners": "is false"}, "Page 452")
idea("medium", EX, "The rate changes from ₦1,000 to **₦1,500** for a dollar. What has happened to the naira?", "It has lost value",
     "**More** naira are now needed to buy one dollar.",
     {"It has gained value": "is wrong because more naira are needed", "It has kept the same value": "is wrong because the rate has changed", "It has replaced the dollar": "is false"}, "Page 453")
idea("medium", BP, "Which measure could help to **correct** a balance of payments deficit?", "Encouraging exports",
     "More **foreign exchange** would come in.",
     {"Removing all duties on luxury imports": "would increase imports", "Borrowing to buy foreign cars": "would increase imports", "Closing down export industries": "would reduce receipts"}, "Page 451")
idea("medium", BP, "How may a country pay for a **short-term** deficit in its balance of payments?", "By using its external reserves",
     "It may also borrow from the **IMF**.",
     {"By lowering the birth rate": "does not bring in foreign exchange", "By printing dollars at home": "is impossible for other countries", "By paying foreigners in local taxes": "is meaningless"}, "Page 451")
idea("medium", BP, "Money sent home by **Nigerians working abroad** helps the balance of payments because it", "brings in foreign exchange",
     "**Remittances** are a large source of dollars for Nigeria.",
     {"increases payments to foreigners": "is wrong because the money comes in", "reduces Nigeria's visible exports": "has no direct effect on them", "is recorded as an import of goods": "is false"}, "Pages 448-451")
idea("medium", EX, "More Nigerians want dollars to pay **school fees abroad**. If the market is free, the price of the dollar in naira will", "rise",
     "Higher **demand** for dollars raises their price.",
     {"fall": "needs lower demand or higher supply", "stay the same": "ignores the higher demand", "become fixed": "is about government control"}, "Page 452")
idea("medium", EX, "Under which system does **demand and supply** alone decide the value of a currency?", "Floating exchange rate",
     "The rate can change from **day to day**.",
     {"Fixed exchange rate": "is set by the government", "Gold standard": "ties the currency to gold", "Barter system": "uses no currency"}, "Page 452")
idea("medium", BP, "Which is a cause of Nigeria's balance of payments **problems**?", "Heavy dependence on imported goods",
     "A fall in the price of **oil** then quickly brings a deficit.",
     {"Too many kinds of exports": "is false", "Too little demand for foreign goods": "is the opposite", "Too few foreign debts": "is the opposite"}, "Page 450")
calc("medium", EX, "A Nigerian exporter sells goods for **5,000 dollars**. How much **more** naira does the exporter receive if the rate moves from **₦1,400 to ₦1,600** for a dollar?", "₦1,000,000",
     "5,000 × (1,600 − 1,400) = **₦1,000,000**.",
     {"₦8,000,000": (8000000, "is the whole amount at the new rate"), "₦7,000,000": (7000000, "is the whole amount at the old rate"), "₦100,000": (100000, "has one zero too few")}, 5000 * (1600 - 1400))

# ======================= HARD =======================
calc("hard", EX, "The rate moves from **₦800** to **₦1,000** for a dollar. By what percentage has the **naira** lost value against the dollar?", "20%",
     "₦1 was worth 1/800 dollar and is now worth 1/1,000 dollar: 1 − $\\dfrac{800}{1000}$ = **20%**.",
     {"25%": (25, "is the rise in the price of the dollar"), "80%": (80, "is the share of its value that remains"), "2%": (2, "misplaces the decimal point")}, (1 - F(800, 1000)) * 100)
calc("hard", BP, "Use the figures (millions of dollars): exports of goods 900, imports of goods 750, services sold 100, services bought 320, foreign investment received 260, investment abroad 90. What is the **overall balance**?", "100 million dollars",
     "Current account = (900 + 100) − (750 + 320) = −70. Capital account = 260 − 90 = 170. Total = **100 million dollars**.",
     {"−70 million dollars": (-70, "is the current account alone"), "170 million dollars": (170, "is the capital account alone"), "240 million dollars": (240, "adds 70 instead of subtracting it")}, 900 + 100 - 750 - 320 + 260 - 90)
idea("hard", EX, "When is devaluation most likely to **improve** the balance of payments?", "When demand for exports and imports is elastic",
     "Foreigners then buy **much more**, and people at home buy much less from abroad.",
     {"When demand for exports and imports is inelastic": "means that quantities hardly change", "When all other countries devalue at the same time": "cancels the effect", "When prices at home rise by as much as the devaluation": "cancels the effect"}, "Page 452")
idea("hard", EX, "Nigeria's oil is **priced in dollars**, and its output is limited. Why does a cheaper naira do little to raise the quantity of oil sold?", "Foreign buyers still pay the same dollar price",
     "The gain comes instead when the government changes its dollars into **more naira**.",
     {"Foreign buyers must now pay in naira": "is false", "Foreign buyers pay a much higher dollar price": "is false", "Oil is sold only inside Nigeria": "is false"}, "Page 452")
idea("hard", EX, "After a devaluation, the prices of **bread and fuel** in Nigeria rise. What best explains this?", "Imported wheat and fuel cost more naira",
     "Devaluation can therefore cause **cost-push inflation**.",
     {"Farmers in Nigeria have stopped growing wheat": "is not caused by devaluation", "Foreigners now buy most of Nigeria's bread": "is false", "The dollar price of wheat has doubled": "does not follow from a devaluation"}, "Page 452")
idea("hard", BP, "Why is a deficit caused by importing **factory machines** less worrying than one caused by importing luxury goods?", "The machines can produce exports or replace imports later",
     "They help the country to **earn or save** foreign exchange.",
     {"Machines are never paid for in foreign currency": "is false", "Machines are not recorded in the balance of payments": "is false", "Luxury goods are always produced at home": "is false"}, "Pages 449-451")
idea("hard", BP, "A country's balance of payments accounts must always **balance** in the end because", "any deficit is matched by borrowing or use of reserves",
     "The **monetary movement** account shows how the gap was filled.",
     {"no country is allowed to import more than it exports": "is false", "exports of goods are always equal to imports of goods": "is false", "deficits are cancelled by the World Bank each year": "is false"}, "Pages 435 and 448")

paper.write(sys.argv[1])
