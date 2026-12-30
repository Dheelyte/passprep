r"""SS1 Banks and other financial institutions questions (Essential Economics, Chapter 16, pages 168-186).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss1-banks-and-other-financial-institutions.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Financial Institutions")
calc, idea = paper.calc, paper.idea

CB, CN, OT = "Commercial banks", "The Central Bank and monetary policy", "Other financial institutions"

# ======================= EASY =======================
idea("easy", CB, "The bank that accepts **deposits from the public** and gives short-term loans to make a profit is a", "commercial bank",
     "Its oldest function is to **keep money safely**.",
     {"central bank": "does not deal with private individuals", "development bank": "gives long-term loans for projects", "blood bank": "stores blood in a hospital"}, "Page 169")
idea("easy", CN, "Which bank has the **sole right to issue** naira notes and coins?", "Central Bank of Nigeria",
     "It began work in **1959**.",
     {"Bank of Industry": "gives loans to industries", "Bank of Agriculture": "gives loans to farmers", "First Bank of Nigeria": "is a commercial bank"}, "Pages 180-181")
idea("easy", CB, "Which bank account is normally operated with a **cheque book**?", "Current account",
     "Its owner can withdraw money **on demand**.",
     {"Savings account": "encourages small savers and pays interest", "Fixed deposit account": "keeps money for an agreed period", "Loan account": "records money borrowed from the bank"}, "Pages 170-171")
idea("easy", CB, "Money kept in a bank for an **agreed period**, such as six months, is in a", "fixed deposit account",
     "It usually earns **higher interest** than a savings account.",
     {"current account": "allows withdrawal at any time", "savings account": "allows withdrawals without a fixed period", "joint account": "is an account owned by two or more people"}, "Page 171")
idea("easy", OT, "The payment made regularly by an insured person to an **insurance company** is the", "premium",
     "In return, the company promises to pay for certain **losses**.",
     {"dividend": "is paid to shareholders", "bonus": "is an extra payment to workers", "deposit": "is money placed in a bank"}, "Page 185")
idea("easy", OT, "Which institution gives long-term loans to people who want to **build or buy houses**?", "Mortgage bank",
     "The loan is repaid in **instalments** over many years.",
     {"Commercial bank": "gives mainly short-term loans", "Insurance company": "protects people against losses", "Stock exchange": "is a market for shares"}, "Page 185")
idea("easy", OT, "Traditional savings groups such as **esusu** help members to", "save and borrow money",
     "Members **contribute** a fixed sum and take turns to collect the total.",
     {"issue banknotes": "is the work of the Central Bank", "buy foreign currency": "is done through banks and dealers", "control inflation": "is the work of the Central Bank"}, "Page 186")
idea("easy", CB, "The person who **writes and signs** a cheque is the", "drawer",
     "The drawer orders the bank to pay money from their **account**.",
     {"drawee": "is the bank that pays the cheque", "payee": "is the person who receives the money", "cashier": "is the bank worker who pays out cash"}, "Page 177")

# ======================= MEDIUM =======================
idea("medium", CB, "What is the difference between a **loan** and an **overdraft**?", "A loan is a fixed sum, and an overdraft is extra money drawn from a current account",
     "Interest on an **overdraft** is charged only on the amount overdrawn.",
     {"A loan carries no interest, and an overdraft does": "is wrong because both carry interest", "A loan is given to governments, and an overdraft to individuals": "is false", "A loan is never repaid, and an overdraft is repaid with goods": "is false, since both are repaid in money"}, "Page 172")
calc("medium", CB, "Mr Bello has **₦45,000** in his current account. His bank allows him to draw a cheque for **₦70,000**. How large is the overdraft?", "₦25,000",
     "70,000 − 45,000 = **₦25,000**.",
     {"₦115,000": (45000 + 70000, "adds the two amounts"), "₦70,000": (70000, "is the value of the cheque"), "₦45,000": (45000, "is his own money")}, 70000 - 45000)
idea("medium", CB, "Why does a bank ask for **collateral security** before giving a loan?", "It can sell the property if the borrower does not pay",
     "Collateral **reduces the bank's risk**.",
     {"It wants to use the property during the loan": "is wrong because the borrower normally keeps using it", "It shows that the borrower needs no loan": "is false", "It lowers the amount the bank must repay": "is wrong because the borrower, not the bank, repays"}, "Pages 172-173")
idea("medium", CB, "A cheque with **two parallel lines** drawn across its face", "must be paid into a bank account",
     "A **crossed** cheque cannot be cashed over the counter, so it is safer.",
     {"can be cashed by anyone who finds it": "describes an open bearer cheque", "has been cancelled by the bank": "is false", "can be used only by the government": "is false"}, "Page 178")
idea("medium", CB, "For which reason would a bank **dishonour** a cheque?", "There is not enough money in the account",
     "An **irregular signature** or a missing date would have the same result.",
     {"The amount in words and figures agrees": "is correct practice", "The drawer has signed it properly": "is correct practice", "The payee has a bank account": "is no reason to refuse it"}, "Page 180")
idea("medium", CN, "The Central Bank is called the **\"lender of last resort\"** because it", "lends to banks that cannot get money elsewhere",
     "This helps to keep public **trust** in the banking system.",
     {"lends to every person who is refused a loan": "is false, since it does not lend to individuals", "gives loans only on the last day of the year": "is false", "is the last bank to be set up in a country": "is false"}, "Page 181")
idea("medium", CN, "Which is a **function** of the Central Bank?", "Acting as banker to the government",
     "It also supervises other **banks** and manages the country's reserves.",
     {"Opening savings accounts for traders": "is done by commercial banks", "Selling insurance to motorists": "is done by insurance companies", "Making profit for its shareholders": "is the aim of commercial banks"}, "Page 181")
idea("medium", CN, "How does the Central Bank **differ** from commercial banks?", "It does not aim to make a profit",
     "Its aim is to serve the **whole economy**.",
     {"It is owned by private shareholders": "is true of commercial banks", "It takes deposits from the public": "is true of commercial banks", "There are many of them in a country": "is true of commercial banks"}, "Pages 181-182")
idea("medium", OT, "What is the main work of a **development bank**?", "Giving long-term loans for projects",
     "An example is Nigeria's **Bank of Industry**.",
     {"Issuing currency": "is the work of the Central Bank", "Cashing cheques for the public": "is the work of commercial banks", "Insuring goods in transit": "is the work of insurance companies"}, "Page 183")
idea("medium", OT, "Which statement explains how **insurance** works?", "Many people pay a little, and the few who suffer loss are paid from the pool",
     "This is called the **pooling of risks**.",
     {"Everyone who pays a premium is sure to receive more than they paid": "is false, since most make no claim", "The government pays for all the losses of citizens through taxes": "is not insurance", "Only people who have already lost something may join": "is wrong because insurance covers future losses"}, "Pages 185-186")
idea("medium", OT, "Which of these is a **non-bank** financial institution?", "An insurance company",
     "Its liabilities are **not** counted as part of the money supply.",
     {"A commercial bank": "accepts deposits that can be used as money", "The Central Bank": "is the apex bank", "A merchant bank": "is a banking institution"}, "Page 168")

# ======================= HARD =======================
calc("hard", CB, "Aisha puts **₦200,000** into a fixed deposit at **9%** simple interest a year. How much will she have in all after **8 months**?", "₦212,000",
     "Interest = 200,000 × 0.09 × $\\dfrac{8}{12}$ = ₦12,000. Total = **₦212,000**.",
     {"₦218,000": (218000, "gives interest for a full year"), "₦344,000": (200000 + 200000 * F(9, 100) * 8, "treats 8 months as 8 years"), "₦206,000": (206000, "gives interest for 4 months")}, 200000 * (1 + F(9, 100) * F(8, 12)))
calc("hard", CB, "A bank pays savers **4%** a year and charges borrowers **15%**. It takes in deposits of ₦50 million and lends out **₦40 million** of it for a year. How much does it earn from interest after paying the savers?", "₦4 million",
     "It receives 15% of 40 = ₦6 million and pays 4% of 50 = ₦2 million: 6 − 2 = **₦4 million**.",
     {"₦4.4 million": (F(11, 100) * 40, "pays interest on only ₦40 million of deposits"), "₦5.5 million": (F(11, 100) * 50, "assumes that all the deposits are lent out"), "₦6 million": (6, "forgets to pay the savers")}, F(15, 100) * 40 - F(4, 100) * 50)
idea("hard", CB, "A trader has a sum that will not be needed for a year. Another trader pays suppliers **every day**. Which accounts suit them best?", "Fixed deposit for the first, current for the second",
     "The first wants **interest**, and the second wants easy payment by cheque or transfer.",
     {"Current for the first, fixed deposit for the second": "gives each trader the wrong account", "Fixed deposit for both of them": "would stop the second from paying daily", "Current for both of them": "would give the first little or no interest"}, "Pages 170-171")
idea("hard", CB, "If **all the customers** of a bank asked for their money on the same day, why could the bank not pay them at once?", "Most of the deposits have been lent out",
     "Banks keep only a part of deposits as **cash reserves**.",
     {"Banks do not keep any record of deposits": "is false", "Deposits belong to the bank for ever": "is false, since they must be repaid", "The government collects all deposits each day": "is false"}, "Pages 169 and 173")
idea("hard", CN, "Why does the Central Bank **not** open accounts for ordinary customers?", "It would compete with the banks it supervises",
     "It is the **bankers' bank**, so its customers are banks and the government.",
     {"It does not have the right to hold any money": "is false", "Ordinary customers have no need for banks": "is false", "It must make a profit from the government alone": "is false, since profit is not its aim"}, "Pages 181-182")
idea("hard", OT, "A shop worth ₦2 million is insured for its full value and burns down. **On what principle** does the insurer pay ₦2 million and not ₦3 million?", "Indemnity",
     "Insurance puts the owner back in the **same position** as before the loss. It is not meant to give a profit.",
     {"Subrogation": "lets the insurer take over the owner's rights after paying", "Insurable interest": "requires the insured to stand to lose if the property is damaged", "Utmost good faith": "requires all important facts to be told"}, "Page 185")
idea("hard", OT, "Why might a small farmer find a **thrift society** easier to borrow from than a commercial bank?", "Members know one another and ask for little security",
     "Banks usually require **collateral** and a lot of paperwork.",
     {"Thrift societies print the money they lend out": "is false", "Commercial banks are not allowed to lend to farmers": "is false", "Loans from thrift societies need never be repaid": "is false"}, "Page 186")

paper.write(sys.argv[1])
