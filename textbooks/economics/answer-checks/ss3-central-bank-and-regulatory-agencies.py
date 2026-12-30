r"""SS3 The Central Bank and regulatory agencies questions (Essential Economics, Chapter 43, pages 424-429).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss3-central-bank-and-regulatory-agencies.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Financial Institutions")
calc, idea = paper.calc, paper.idea

CB, RE = "The Central Bank and monetary policy", "Regulatory agencies"

# ======================= EASY =======================
idea("easy", RE, "Which body **insures bank deposits** in Nigeria?", "NDIC",
     "It is the Nigeria **Deposit Insurance** Corporation.",
     {"SEC": "regulates the capital market", "NNPC": "is the state oil company", "NIMASA": "deals with shipping"}, "Page 428")
idea("easy", RE, "Which body regulates Nigeria's **capital market**?", "SEC",
     "It is the **Securities and Exchange** Commission.",
     {"NDIC": "insures bank deposits", "NAFDAC": "controls food and drugs", "INEC": "conducts elections"}, "Page 428")
idea("easy", CB, "In which year did the Central Bank of Nigeria **begin operations**?", "1959",
     "It took over the issue of currency from the **West African Currency Board**.",
     {"1914": "is the year of amalgamation", "1973": "is when the naira was introduced", "1999": "is when civilian rule returned"}, "Page 425")
idea("easy", CB, "Before Nigeria had a central bank, its currency was issued by the", "West African Currency Board",
     "It served **Nigeria, Ghana, Sierra Leone and The Gambia**.",
     {"World Bank": "lends to countries for development", "African Development Bank": "was founded in 1964", "Nigerian Stock Exchange": "dealt in shares"}, "Page 425")
idea("easy", CB, "The lowest rate at which the Central Bank **lends to other banks** is the", "bank rate",
     "In Nigeria, the **Monetary Policy Rate** plays this part.",
     {"exchange rate": "is the price of one currency in another", "tax rate": "is set by the government", "birth rate": "is about population"}, "Page 427")
idea("easy", CB, "The buying and selling of government securities by the Central Bank is called", "open market operations",
     "It changes the amount of **money** in circulation.",
     {"moral suasion": "is an appeal to the banks", "special deposits": "are extra sums that banks must keep with it", "deficit financing": "is how a government pays for a budget gap"}, "Pages 426-427")
idea("easy", CB, "Who **owns** the Central Bank of Nigeria?", "The federal government",
     "It is not run to make a **profit**.",
     {"Commercial banks": "are its customers", "Private shareholders": "own commercial banks", "The World Bank": "is an international body"}, "Pages 425 and 427")
idea("easy", RE, "Which body regulates **insurance companies** in Nigeria?", "NAICOM",
     "It is the **National Insurance Commission**.",
     {"NAFDAC": "controls food and drugs", "NCC": "regulates telephone companies", "NUC": "regulates universities"}, "Pages 424-425")

# ======================= MEDIUM =======================
idea("medium", RE, "Why does the government **regulate** banks closely?", "A failed bank can harm many savers and other banks",
     "Fear can spread and cause a **run** on healthy banks too.",
     {"Banks are owned by foreign governments": "is false", "Banks do not handle the public's money": "is false", "Regulation lets banks lend without limit": "is the opposite"}, "Page 424")
idea("medium", RE, "How does **deposit insurance** help to prevent a rush to withdraw money?", "Savers know that they will get back at least part of it",
     "Each depositor is covered up to a **maximum** amount.",
     {"Savers are not allowed to visit the bank": "is false", "Banks never fail when they are insured": "is false", "Savers receive double what they put in": "is false"}, "Page 428")
idea("medium", RE, "A company wants to sell **new shares** to the public in Nigeria. Whose approval does it need?", "Securities and Exchange Commission",
     "The commission checks that the **prospectus** is honest and complete.",
     {"Nigeria Deposit Insurance Corporation": "deals with bank deposits", "National Insurance Commission": "deals with insurance firms", "Nigerian Communications Commission": "deals with telecoms"}, "Pages 428-429")
idea("medium", RE, "Why must companies on the stock exchange publish their **accounts**?", "So that investors can judge how well they are doing",
     "Decisions made with **full information** are safer.",
     {"So that rivals can copy their products": "is not the reason", "So that they can avoid paying tax": "is false", "So that the price of shares never changes": "is false"}, "Page 424")
idea("medium", CB, "The Central Bank **asks** banks to lend more to farmers, without giving an order. Which instrument is this?", "Moral suasion",
     "It depends on **persuasion**, not force.",
     {"Special directive": "is an order that must be obeyed", "Cash reserve ratio": "is a fixed share of deposits to be kept", "Bank rate": "is an interest rate"}, "Page 427")
idea("medium", CB, "Which action would the Central Bank take to **increase** lending in a recession?", "Lower the cash reserve ratio",
     "Banks can then lend out **more** of their deposits.",
     {"Raise the bank rate": "makes borrowing dearer", "Sell government securities": "takes money out of circulation", "Demand special deposits": "leaves banks with less to lend"}, "Pages 426-427")
idea("medium", CB, "The Central Bank **sells** treasury bills to the public. What happens?", "Bank deposits and lending fall",
     "Buyers **pay out** money, which leaves circulation.",
     {"Bank deposits and lending rise": "happens when it buys", "The government's debt disappears": "is false", "The price of every good doubles": "is false"}, "Pages 426-427")
calc("medium", CB, "A bank holds deposits of **₦80 billion**, and the cash reserve ratio is raised from **20% to 30%**. How much **more** must it keep with the Central Bank?", "₦8 billion",
     "30% − 20% = 10%, and 10% of ₦80 billion = **₦8 billion**.",
     {"₦24 billion": (24, "is the whole of the new reserve"), "₦16 billion": (16, "is the old reserve"), "₦56 billion": (56, "is what is left after the new reserve")}, 80 * F(30 - 20, 100))
idea("medium", CB, "What does a central bank do when it acts as **lender of last resort**?", "It lends to a sound bank that is short of cash",
     "This helps to keep trust in the **whole** banking system.",
     {"It lends to any person who has been refused a loan": "is wrong because it does not serve individuals", "It gives free money to all depositors": "is false", "It lends to companies that make losses": "is not its duty"}, "Page 426")
idea("medium", CB, "Which is a difference between the **Central Bank** and a commercial bank?", "Only the Central Bank issues the country's currency",
     "Commercial banks serve **the public** and aim at profit.",
     {"Only the Central Bank aims at making a profit": "reverses the two", "Only the Central Bank opens accounts for traders": "reverses the two", "Only the Central Bank has many rival banks in the country": "reverses the two"}, "Page 427")
idea("medium", CB, "The Central Bank keeps the country's **external reserves**. What are these mainly used for?", "Paying for imports and supporting the naira",
     "They are held mostly in **foreign currencies**.",
     {"Paying the salaries of state teachers": "is done from state revenue", "Printing textbooks for schools": "is not their purpose", "Insuring the deposits of savers": "is the work of the NDIC"}, "Page 426")

# ======================= HARD =======================
idea("hard", CB, "The Central Bank raises the bank rate, but commercial banks already hold **plenty of spare cash**. Why may the policy have little effect?", "The banks do not need to borrow from it",
     "It would do better to **raise the cash reserve ratio** or sell securities.",
     {"The banks must borrow twice as much": "is false", "The bank rate applies only to foreign banks": "is false", "A higher rate always increases lending": "is false"}, "Page 427")
calc("hard", CB, "The Central Bank buys securities worth **₦6 billion** from the public, who put the money in banks. The cash reserve ratio is **15%**. At most, by how much can **total deposits** rise?", "₦40 billion",
     "Total deposits = 6 ÷ 0.15 = **₦40 billion**.",
     {"₦34 billion": (34, "leaves out the first deposit"), "₦0.9 billion": (F(9, 10), "multiplies by 15% instead of dividing"), "₦5.1 billion": (F(51, 10), "is only the first round of lending")}, 6 / F(15, 100))
idea("hard", CB, "Which **mix** of measures would reduce inflation most strongly?", "Sell securities and raise the cash reserve ratio",
     "Both leave banks with **less** to lend.",
     {"Buy securities and raise the cash reserve ratio": "uses two measures that work against each other", "Sell securities and lower the cash reserve ratio": "uses two measures that work against each other", "Buy securities and lower the cash reserve ratio": "would make inflation worse"}, "Pages 426-427")
idea("hard", RE, "The NDIC pays only **up to a fixed limit** for each depositor when a bank fails. Which reason best supports having a limit?", "Large depositors will take care to choose sound banks",
     "Full cover might make people and banks **careless**.",
     {"Small savers should lose all their money": "is wrong because small savers are the ones covered", "The NDIC wants banks to fail": "is false", "Large deposits are not real money": "is false"}, "Page 428")
idea("hard", RE, "An app promises to **double** your money in 30 days and is not registered with SEC or CBN. What is the wisest conclusion?", "It is probably a fraud, so avoid it",
     "Ponzi schemes pay early members with the money of **later** ones, then collapse.",
     {"It is safe because many people have joined": "is wrong because Ponzi schemes attract many people", "It is safe because the NDIC covers every app": "is false", "It is safe because high returns mean low risk": "is the opposite of the truth"}, "Pages 424-429")
idea("hard", RE, "The director of a company buys its shares just before **good results that only insiders know about** are announced. Why does SEC forbid this?", "It cheats investors who do not have the information",
     "It is called **insider dealing**.",
     {"Directors may never own any shares": "is false", "Good results must always be kept secret": "is false", "It lowers the company's profit": "is not the reason"}, "Pages 424 and 429")
idea("hard", CB, "Why do many economists want a central bank to be **independent** of politicians?", "Politicians may push it to print money before elections",
     "That could bring short-term popularity but later **inflation**.",
     {"Politicians always want lower spending": "is false", "An independent bank can make the largest profit": "is wrong because profit is not its aim", "It would then have no duty to the country": "is false"}, "Pages 425-426")

paper.write(sys.argv[1])
