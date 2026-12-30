r"""SS2 Taxation and public finance questions (Essential Economics, Chapter 32, pages 341-359).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss2-taxation-and-public-finance.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Public Finance")
calc, idea = paper.calc, paper.idea

GR, PT, IE = "Government revenue and expenditure", "Principles and types of taxation", "Incidence and effects of taxation"

# ======================= EASY =======================
idea("easy", GR, "The study of how a government **raises and spends money** is called", "public finance",
     "It also covers government **borrowing**.",
     {"private finance": "is about individuals and firms", "foreign exchange": "is about currencies", "book-keeping": "is the recording of business transactions"}, "Page 341")
idea("easy", PT, "A **compulsory payment** to the government by people and firms is a", "tax",
     "It is paid without a **direct** service in return.",
     {"gift": "is given freely", "loan": "is repaid", "fee": "is paid for a particular service"}, "Pages 344-345")
idea("easy", PT, "Which of these is a **direct** tax?", "Personal income tax",
     "It is taken straight from a person's **income**.",
     {"Value added tax": "is placed on goods and services", "Import duty": "is placed on goods from abroad", "Excise duty": "is placed on goods made in the country"}, "Page 350")
idea("easy", PT, "Which of these is an **indirect** tax?", "Value added tax",
     "It is added to the **price** of goods and services.",
     {"Company income tax": "is a direct tax on profits", "Personal income tax": "is a direct tax on incomes", "Capital gains tax": "is a direct tax on gains from selling assets"}, "Page 351")
idea("easy", PT, "A tax in which the **rate rises** as income rises is", "progressive",
     "Rich people pay a **larger share** of their income.",
     {"proportional": "takes the same percentage from everyone", "regressive": "takes a smaller percentage as income rises", "indirect": "describes where the tax is placed, not how its rate changes"}, "Page 353")
idea("easy", GR, "Money spent on **building roads and hospitals** is", "capital expenditure",
     "It creates assets that **last** for many years.",
     {"recurrent expenditure": "is repeated regularly, such as salaries", "private expenditure": "is made by individuals and firms", "transfer income": "is money received without work"}, "Page 343")
idea("easy", GR, "The payment of **civil servants' salaries** is an example of", "recurrent expenditure",
     "It is made **again and again**, month after month.",
     {"capital expenditure": "is spending on lasting projects", "capital receipts": "are money coming in", "foreign aid": "is help from other countries"}, "Page 343")
idea("easy", PT, "A tax on goods **produced within** the country is called", "excise duty",
     "It is often placed on **cigarettes and beer**.",
     {"import duty": "is placed on goods from abroad", "export duty": "is placed on goods sent abroad", "poll tax": "is a fixed amount for each person"}, "Page 351")

# ======================= MEDIUM =======================
idea("medium", PT, "\"People should pay tax according to their **ability to pay**.\" Which principle of taxation is this?", "Equity",
     "It is one of Adam Smith's **canons** of taxation.",
     {"Convenience": "is about paying at a suitable time and place", "Certainty": "is about knowing how much, when and how to pay", "Economy": "is about keeping the cost of collection low"}, "Page 345")
idea("medium", PT, "It costs ₦90 million to collect a tax that brings in ₦100 million. Which **principle** does this tax break?", "Economy",
     "The cost of **collection** should be small compared with the revenue.",
     {"Equity": "is about ability to pay", "Certainty": "is about knowing what to pay", "Convenience": "is about a suitable time and place for payment"}, "Page 345")
calc("medium", PT, "Mr Sani earns **₦400,000** a month and pays tax at **15%**. What is his **disposable income**?", "₦340,000",
     "Tax = ₦60,000, so 400,000 − 60,000 = **₦340,000**.",
     {"₦60,000": (60000, "is the tax paid"), "₦460,000": (460000, "adds the tax instead of subtracting it"), "₦385,000": (385000, "subtracts ₦15,000 instead of 15%")}, 400000 * F(85, 100))
calc("medium", PT, "The table shows incomes and the tax paid.\n\n| Income (₦) | 100,000 | 200,000 | 400,000 |\n|---|---|---|---|\n| Tax (₦) | 10,000 | 30,000 | 80,000 |\n\nWhat is the **tax rate** on the income of ₦200,000?", "15%",
     "$\\dfrac{30\\,000}{200\\,000} \\times 100 =$ **15%**. The rates 10%, 15% and 20% show a **progressive** tax.",
     {"10%": (10, "is the rate on ₦100,000"), "20%": (20, "is the rate on ₦400,000"), "30%": (30, "divides the tax by ₦100,000")}, F(30000, 200000) * 100)
idea("medium", PT, "A flat **poll tax** of ₦2,000 for every adult, rich or poor, is regressive because", "it takes a larger share of a poor person's income",
     "₦2,000 is 10% of ₦20,000 but only **1%** of ₦200,000.",
     {"rich people pay more naira than poor people": "is false, since all pay the same amount", "the rate rises with a person's income": "describes a progressive tax", "nobody knows how much to pay": "is false, since the amount is fixed"}, "Page 354")
idea("medium", IE, "The **incidence** of a tax refers to", "who finally bears its burden",
     "The person who **pays it to the government** may pass it on to others.",
     {"how often it is collected": "is about timing", "how much it costs to collect": "is about economy", "the date it became law": "has nothing to do with incidence"}, "Page 347")
idea("medium", IE, "Demand for a drug is **perfectly inelastic**. If the government taxes it, who bears the tax?", "The buyers bear all of it",
     "The seller can raise the price by the **full tax** without losing any sales.",
     {"The sellers bear all of it": "is true when demand is perfectly elastic", "It is shared equally by both": "needs demand and supply to be equally elastic", "Nobody bears it": "is false, since the tax must be paid"}, "Page 348")
idea("medium", IE, "How can higher **income tax** help to control demand-pull inflation?", "It leaves people with less money to spend",
     "Lower **demand** eases the pressure on prices.",
     {"It raises the cost of raw materials": "would push prices up", "It increases the number of banknotes": "would push prices up", "It makes people buy more imports": "is wrong because they have less to spend"}, "Page 346")
idea("medium", IE, "Which is an **advantage** of indirect taxes?", "They are hard to avoid when buying the taxed goods",
     "The tax is **hidden** in the price.",
     {"They fall more heavily on the rich than on the poor": "is usually false, since they tend to be regressive", "They always lower the prices of goods": "is false, since they raise prices", "They encourage people to earn more": "is not their effect"}, "Pages 352-353")
idea("medium", IE, "A very **high** rate of income tax may", "discourage people from working harder",
     "Extra effort then brings **little** extra take-home pay.",
     {"make every worker richer": "is false", "raise the savings of workers": "is wrong because they have less to save", "increase workers' disposable income": "is wrong because tax reduces it"}, "Page 351")
idea("medium", GR, "Which is the **largest** source of revenue for Nigeria's federation account over most of the last forty years?", "Petroleum",
     "It includes sales of crude oil, **royalties** and petroleum profits tax.",
     {"Driver's licences": "bring in very little", "Court fines": "bring in very little", "Tourism": "brings in very little"}, "Pages 342 and 154")

# ======================= HARD =======================
calc("hard", PT, "The first **₦200,000** of a salary is free of tax. The next **₦300,000** is taxed at **10%** and the rest at **20%**. How much tax is paid on a salary of **₦900,000**?", "₦110,000",
     "10% of 300,000 = ₦30,000, and 20% of 400,000 = ₦80,000. Total = **₦110,000**.",
     {"₦180,000": (180000, "taxes the whole salary at 20%"), "₦140,000": (140000, "taxes everything above ₦200,000 at 20%"), "₦80,000": (80000, "leaves out the 10% band")}, 300000 * F(1, 10) + 400000 * F(2, 10))
calc("hard", IE, "Before a tax of **₦10** a unit, a good sold at **₦50**. After the tax, the price is **₦57** and 2,000 units are sold. How much of the total tax do the **sellers** bear?", "₦6,000",
     "Buyers bear ₦7 a unit, and sellers bear 10 − 7 = ₦3: 3 × 2,000 = **₦6,000**.",
     {"₦14,000": (14000, "is the part borne by the buyers"), "₦20,000": (20000, "is the whole tax"), "₦10,000": (10000, "shares the tax equally")}, (10 - (57 - 50)) * 2000)
calc("hard", GR, "A government's revenue is made up of company tax ₦240 billion, income tax ₦160 billion, VAT ₦150 billion, import duty ₦90 billion, excise duty ₦80 billion and rents ₦80 billion. What **percentage** of the total comes from **indirect** taxes?", "40%",
     "Indirect taxes = 150 + 90 + 80 = ₦320 billion out of ₦800 billion: **40%**.",
     {"50%": (50, "is the share of the direct taxes"), "10%": (10, "is the share of rents"), "90%": (90, "is the share of all taxes")}, F(150 + 90 + 80, 240 + 160 + 150 + 90 + 80 + 80) * 100)
idea("hard", IE, "The more **inelastic** the demand for a good compared with its supply, the", "larger the share of a tax that buyers bear",
     "Buyers with few **alternatives** cannot easily escape the higher price.",
     {"larger the share of a tax that sellers bear": "is true when supply is the more inelastic", "smaller the revenue the tax brings in": "is wrong because sales hardly fall", "greater the fall in the quantity sold": "is wrong because quantity changes little"}, "Page 348")
calc("hard", PT, "A trader sells a radio for **₦43,000**, a price that **includes VAT at 7.5%**. How much of this is VAT?", "₦3,000",
     "Price without VAT = 43,000 ÷ 1.075 = ₦40,000, so VAT = **₦3,000**.",
     {"₦3,225": (3225, "takes 7.5% of the price that already includes VAT"), "₦2,150": (2150, "uses a rate of 5%"), "₦40,000": (40000, "is the price without VAT")}, 43000 - 43000 / F(1075, 1000))
idea("hard", IE, "A country **doubles the import duty** on cars, but the revenue collected from the duty falls. What is the most likely reason?", "Far fewer cars are imported legally",
     "Demand for imported cars was elastic, or many buyers turned to **smuggled** cars.",
     {"More cars are imported at the higher price": "would raise revenue", "The duty on each car has become smaller": "is false, since it doubled", "Buyers of cars do not notice the higher price": "would raise revenue"}, "Pages 346-353")
idea("hard", GR, "Which spending by a poor country's government is most likely to raise its **future output**?", "Power stations and technical schools",
     "They improve **capital and skills**, which make other industries more productive.",
     {"Ceremonies and state banquets": "are used up at once", "Interest on old debts": "pays for past borrowing", "Fuel for officials' private trips": "is waste"}, "Pages 343-344")

paper.write(sys.argv[1])
