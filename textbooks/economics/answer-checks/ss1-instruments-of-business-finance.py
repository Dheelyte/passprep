r"""SS1 Instruments of business finance questions (Essential Economics, Chapter 19, pages 206-211).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss1-instruments-of-business-finance.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Business Organisations")
calc, idea = paper.calc, paper.idea

BF, LC, SO = "Sources and problems of business finance", "Limited liability companies", "Sole proprietorship"

# ======================= EASY =======================
idea("easy", BF, "A **unit of ownership** in a company is called a", "share",
     "A person who holds one is a **shareholder**.",
     {"loan": "is money that must be paid back", "cheque": "is an order to a bank to pay money", "tax": "is a payment to the government"}, "Pages 206-207")
idea("easy", BF, "Money given to a business that does **not** have to be paid back is a", "grant",
     "Grants may come from the **government** or from other organisations.",
     {"loan": "must be paid back, usually with interest", "debenture": "is a long-term loan to a company", "mortgage": "is a loan secured on property"}, "Page 206")
idea("easy", BF, "Who gives a **bond** in exchange for money borrowed from the public?", "A government or a large company",
     "The holder of a bond is paid **interest**.",
     {"A pupil in a school": "cannot issue bonds", "A market trader": "is too small to issue bonds", "A village family": "is too small to issue bonds"}, "Page 207")
idea("easy", BF, "The reward paid to someone who **lends** money is", "interest",
     "It is usually stated as a **percentage** of the loan each year.",
     {"dividend": "is paid to shareholders", "rent": "is paid for the use of land or buildings", "wages": "are paid to workers"}, "Page 209")
idea("easy", BF, "Property that a borrower offers to a bank as **security** for a loan is called", "collateral",
     "Land and **buildings** are often used.",
     {"dividend": "is a share of a company's profit", "capital gain": "is profit from selling an asset", "discount": "is a reduction in price"}, "Page 210")
idea("easy", BF, "Which shareholders receive their dividend **first**?", "Preference shareholders",
     "They have **priority** over other shareholders.",
     {"Ordinary shareholders": "are paid after preference shareholders", "Deferred shareholders": "are paid last", "Founders": "usually hold deferred shares and are paid last"}, "Page 207")
idea("easy", BF, "The highest amount of share capital that a company is **allowed to issue** is its", "authorised capital",
     "It is also called **nominal or registered** capital.",
     {"working capital": "is used for day-to-day running", "called-up capital": "is what shareholders have been asked to pay", "borrowed capital": "comes from lenders"}, "Page 209")
idea("easy", BF, "Which is a problem small farmers face when they want a **bank loan**?", "They lack collateral security",
     "Many do not have **documents** for their land.",
     {"They live too close to the bank": "is not a problem", "They keep very detailed records": "would help them to get a loan", "They already have too much money": "is false"}, "Page 210")

# ======================= MEDIUM =======================
idea("medium", BF, "A type of preference share on which **unpaid dividends are carried forward** to later years is", "cumulative",
     "The arrears must be paid before **ordinary** shareholders get anything.",
     {"participating": "gets an extra share of profit in good years", "redeemable": "can be bought back by the company", "non-cumulative": "loses the dividend of a year in which none is paid"}, "Page 207")
idea("medium", BF, "Preference shares that the company can **buy back** at a later date are", "redeemable",
     "The date or terms are fixed when the shares are **issued**.",
     {"cumulative": "carry forward unpaid dividends", "participating": "get an extra share of profit in good years", "irredeemable": "cannot be bought back"}, "Page 208")
idea("medium", BF, "What do **participating** preference shareholders receive in a very good year?", "Their fixed dividend plus a share of the extra profit",
     "They take part in the **surplus** after ordinary shareholders have been paid an agreed rate.",
     {"Their fixed dividend only, however large the profit": "describes ordinary preference shares", "The whole profit of the company for that year": "is false", "Interest in place of a dividend": "is paid to lenders, not to shareholders"}, "Page 207")
idea("medium", BF, "Why are **ordinary** shareholders called the risk-bearers of a company?", "They are paid last and may get nothing",
     "In good years, however, their dividend can be **very high**.",
     {"They must pay all the company's debts themselves": "is false, since their liability is limited", "They receive a fixed dividend every year": "is true of preference shareholders", "They lend money to the company": "is what debenture holders do"}, "Page 208")
idea("medium", BF, "A company sells its whole issue to a **merchant bank**, which then sells the shares to the public. This is", "an offer for sale",
     "The **issuing house** takes over the work and the risk of selling.",
     {"a rights issue": "offers shares to existing shareholders", "a placing": "sells shares to a few chosen investors", "a prospectus issue": "is sold by the company directly to the public"}, "Page 208")
idea("medium", BF, "A debenture **secured on the company's property** is a", "mortgage debenture",
     "If the company fails to pay, the **property** can be sold.",
     {"naked debenture": "has no security", "deferred share": "is a share, not a loan", "treasury bill": "is a loan to the government"}, "Page 210")
idea("medium", BF, "A **naked** (simple) debenture is one that", "has no security",
     "Its holder trusts the company's **good name** alone.",
     {"never has to be repaid": "describes an irredeemable debenture, at least until the company is wound up", "carries no interest": "is false, since debentures carry interest", "gives voting rights": "is false, since debenture holders are lenders"}, "Page 210")
calc("medium", BF, "A company issues 200,000 shares with a face value of **₦5** each. Shareholders are asked to pay **₦3** a share now. How much is **uncalled**?", "₦400,000",
     "₦2 a share has not been called: 200,000 × 2 = **₦400,000**.",
     {"₦600,000": (600000, "is the called-up capital"), "₦1,000,000": (1000000, "is the whole issued capital"), "₦1,600,000": (1600000, "adds the called-up and issued capital")}, 200000 * (5 - 3))
calc("medium", BF, "Chidi borrows **₦300,000** for 2 years at **12%** simple interest a year. How much interest does he pay in all?", "₦72,000",
     "300,000 × 0.12 × 2 = **₦72,000**.",
     {"₦36,000": (36000, "is the interest for one year"), "₦372,000": (372000, "is the loan plus the interest"), "₦24,000": (24000, "uses 4% a year")}, 300000 * F(12, 100) * 2)
idea("medium", BF, "How do **high interest rates** affect small firms?", "They borrow and invest less",
     "The cost of a loan may be greater than the **expected profit**.",
     {"They borrow and invest more": "is the usual effect of low interest rates", "Their loans become free of charge": "is false", "They no longer need to repay loans": "is false"}, "Page 209")
idea("medium", BF, "Why are banks often **unwilling to lend to farmers**?", "Harvests depend on weather that nobody can control",
     "A failed crop may mean that the **loan is not repaid**.",
     {"Farmers sell nothing that people need": "is false, since everybody needs food", "Farm loans are forbidden by law": "is false", "Farmers always repay their loans too early": "is false"}, "Page 210")

# ======================= HARD =======================
calc("hard", BF, "A company has ₦2 million of **10% debentures**, 1,000,000 **6% preference shares** of ₦1 and 1,000,000 ordinary shares of ₦1. Before paying interest it earns **₦500,000**. If all the profit is shared out and there is no tax, what is the dividend on each ordinary share?", "24 kobo",
     "Interest = ₦200,000 and preference dividend = ₦60,000. That leaves ₦240,000 for 1,000,000 shares: **24 kobo**.",
     {"30 kobo": (30, "forgets the preference dividend"), "44 kobo": (44, "forgets the debenture interest"), "50 kobo": (50, "forgets both the interest and the preference dividend")}, F(500000 - 200000 - 60000, 1000000) * 100)
idea("hard", BF, "A company expects its profit to **vary a lot** from year to year. Why may it prefer ordinary shares to debentures?", "Dividends can be left out in a bad year",
     "Debenture **interest** must be paid even when there is a loss.",
     {"Ordinary shares must be repaid with interest": "is false", "Debentures give outsiders control of the firm": "is false, since debenture holders do not vote", "Ordinary shareholders are always paid first": "is false, since they are paid last"}, "Pages 207-210")
idea("hard", BF, "The owners of a company want new money but do **not** want to share control. Which should they choose?", "Debentures",
     "Debenture holders are **lenders** and have no vote.",
     {"Ordinary shares sold to the public": "give votes to new owners", "A new partner with equal rights": "would share control", "A merger with a larger firm": "would give up control"}, "Pages 208-210")
idea("hard", BF, "An investor wants a **steady income and little risk**. Which is the best choice?", "Government bonds",
     "They pay fixed **interest**, and the government is very likely to repay.",
     {"Ordinary shares in a new company": "carry high risk and an uncertain dividend", "Deferred shares in a mining firm": "are paid only after everyone else", "A partnership in a small shop": "brings unlimited liability"}, "Pages 206-210")
calc("hard", BF, "Shares with a face value of **₦1** pay a dividend of **15%**. Bisi bought hers on the stock exchange at **₦3** each. What is her yield, as a percentage of what she paid?", "5%",
     "Dividend = 15 kobo a share on ₦3 paid: $\\dfrac{0.15}{3} \\times 100 =$ **5%**.",
     {"15%": (15, "is based on the face value"), "45%": (45, "multiplies by 3 instead of dividing"), "12%": (12, "subtracts 3 from 15")}, F(15, 100) / 3 * 100)
idea("hard", SO, "A tailor needs ₦60,000 for a new sewing machine. Why is an issue of **shares** not a possible way to raise it?", "Only companies can issue shares",
     "A sole proprietor depends on **savings, loans** and credit.",
     {"Shares can be bought only with dollars": "is false", "Shares are always repaid within a month": "is false", "A sewing machine is not a capital good": "is false, since it is used to make clothes"}, "Pages 86 and 206-208")
idea("hard", LC, "Why does the law require a **prospectus** to be truthful?", "Investors rely on it when they decide to buy shares",
     "False statements could make people lose their **savings**.",
     {"Workers use it to find out their hours of work": "is not its purpose", "It is the list of prices of a company's goods": "is not what a prospectus is", "Banks use it as a form of legal tender": "is false"}, "Page 208")

paper.write(sys.argv[1])
