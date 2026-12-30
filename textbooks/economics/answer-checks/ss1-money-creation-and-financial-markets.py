r"""SS1 Creation of money and financial markets questions (Essential Economics, Chapter 16, pages 173-175 and 186-188).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss1-money-creation-and-financial-markets.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Financial Institutions")
calc, idea = paper.calc, paper.idea

CR, MM, CN = "Creation of money by banks", "Money and capital markets", "The Central Bank and monetary policy"

# ======================= EASY =======================
idea("easy", CR, "Commercial banks **create money** mainly by", "giving loans",
     "A loan is paid into the borrower's account as a **new deposit**.",
     {"printing notes": "is done for the Central Bank only", "minting coins": "is done for the Central Bank only", "digging for gold": "is not the work of banks"}, "Page 173")
idea("easy", CR, "The part of its deposits that a bank must keep in **cash or at the Central Bank** is the", "cash reserve",
     "It lets the bank pay customers who want their **money back**.",
     {"bank loan": "is money lent to a customer", "bank charge": "is a fee paid by a customer", "share capital": "is money invested by the owners"}, "Pages 173-174")
idea("easy", MM, "The market for **short-term** loans is the", "money market",
     "Loans in this market usually last **one year or less**.",
     {"capital market": "is for medium- and long-term loans", "labour market": "is for the services of workers", "commodity market": "is for goods such as cocoa"}, "Page 186")
idea("easy", MM, "The market for **long-term** funds is the", "capital market",
     "Companies and governments use it to finance **big projects**.",
     {"money market": "is for short-term loans", "foreign exchange market": "is for currencies", "retail market": "is for goods sold in small quantities"}, "Page 187")
idea("easy", MM, "A place where people buy and sell **existing shares** is a", "stock exchange",
     "In Nigeria, the main one is in **Lagos**.",
     {"clearing house": "settles cheques between banks", "warehouse": "is a building for storing goods", "mortgage bank": "gives loans for houses"}, "Page 188")
idea("easy", MM, "Which of these is traded in the **money market**?", "Treasury bills",
     "They are short-term loans to the **government**, often for 91 days.",
     {"Ordinary shares": "are traded in the capital market", "Long-term government bonds": "are traded in the capital market", "Twenty-year debentures": "are traded in the capital market"}, "Pages 186-187")
idea("easy", MM, "A person who buys and sells shares **for clients** on the stock exchange is a", "stockbroker",
     "The broker is paid a **commission**.",
     {"retailer": "sells goods to consumers", "bank cashier": "receives and pays out cash", "auditor": "checks a company's accounts"}, "Page 188")
idea("easy", CN, "Who fixes the **cash reserve ratio** that banks in Nigeria must keep?", "The Central Bank",
     "It changes the ratio to control the **supply of money**.",
     {"The stock exchange": "is a market for shares", "The customers of each bank": "have no such power", "The insurance companies": "have no such power"}, "Page 174")

# ======================= MEDIUM =======================
calc("medium", CR, "A bank receives a deposit of **₦100,000**. The cash reserve ratio is **20%**. How much can it lend out?", "₦80,000",
     "It keeps 20% (₦20,000) and lends the other **₦80,000**.",
     {"₦20,000": (20000, "is the amount kept in reserve"), "₦100,000": (100000, "leaves nothing in reserve"), "₦120,000": (120000, "adds the reserve to the deposit")}, 100000 * (1 - F(20, 100)))
calc("medium", CR, "If the cash reserve ratio is **10%**, what is the **credit (deposit) multiplier**?", "10",
     "Multiplier = $\\dfrac{1}{\\text{reserve ratio}} = \\dfrac{1}{0.1} =$ **10**.",
     {"0.1": (F(1, 10), "is the reserve ratio written as a decimal"), "9": (9, "subtracts the first deposit"), "100": (100, "divides 10 by 0.1")}, 1 / F(1, 10))
calc("medium", CR, "A new deposit of **₦50,000** is made. With a reserve ratio of **25%** and no cash leaving the banks, what is the **largest total** of deposits that can result?", "₦200,000",
     "Multiplier = 1 ÷ 0.25 = 4, and 4 × ₦50,000 = **₦200,000**.",
     {"₦150,000": (150000, "is the new money created, without the first deposit"), "₦62,500": (62500, "adds 25% only once"), "₦37,500": (37500, "is only the first loan")}, 50000 / F(25, 100))
idea("medium", CR, "What happens to banks' power to create money when the **cash reserve ratio is raised**?", "It falls, since they can lend less",
     "A larger part of each deposit must be **kept back**.",
     {"It rises, since they hold more cash": "is wrong because the cash held cannot be lent", "It is not affected at all": "is wrong because lending depends on the ratio", "It doubles in every case": "is false"}, "Page 174")
idea("medium", CR, "Which of these **limits** the creation of money by banks?", "Customers keeping cash at home",
     "This is called a **cash drain**: money outside the banks cannot support new loans.",
     {"Customers paying by bank transfer": "keeps the money inside the banks", "Many firms wanting to borrow": "helps banks to create money", "People saving more in banks": "helps banks to create money"}, "Page 174")
idea("medium", CR, "Why can a bank **not lend out** all of its deposits?", "Some customers will want cash at any time",
     "It must also obey the **reserve ratio** set by the Central Bank.",
     {"It earns nothing when it makes a loan": "is false, since it earns interest", "It must give all deposits to the government": "is false", "Lending is not allowed by law": "is false"}, "Pages 173-174")
idea("medium", MM, "Which of these would a company use to raise money for a **factory that will last 20 years**?", "The capital market",
     "Long-term projects need **long-term** funds, such as shares and debentures.",
     {"The money market": "gives loans that must be repaid too soon", "The foreign exchange market": "is for changing currencies", "The commodity market": "is for trading goods"}, "Page 187")
idea("medium", MM, "How does the **stock exchange** help a person who owns shares?", "The shares can be sold quickly for cash",
     "Without it, finding a **buyer** would be difficult.",
     {"The company must buy back the shares": "is false. They are sold to other investors", "The price of the shares can never fall": "is false, since share prices rise and fall", "The dividend is fixed by the exchange": "is false, since the company decides it"}, "Page 188")
idea("medium", MM, "Which institutions take part in the **money market**?", "Commercial banks and discount houses",
     "The **Central Bank** also takes part in it.",
     {"Building societies and stockbrokers": "belong mainly to the capital market", "Issuing houses and the stock exchange": "belong to the capital market", "Mortgage banks and pension managers": "deal mainly in long-term funds"}, "Page 187")
idea("medium", MM, "A **bill of exchange** is", "a written order to pay a sum of money at a stated date",
     "It is often used in trade, and may be **discounted** at a bank for cash.",
     {"a share in a company listed on the stock exchange": "is a security of the capital market", "a list of the prices of foreign currencies": "is an exchange rate table", "a receipt for goods paid for in cash": "is only proof of payment"}, "Pages 173 and 187")
idea("medium", MM, "What is the difference between the **primary** and the **secondary** markets for shares?", "New shares are sold in the first, and existing shares in the second",
     "A company gets money only when its shares are sold in the **primary** market.",
     {"Food is sold in the first, and clothes in the second": "has nothing to do with shares", "Only governments buy in the first, and only banks in the second": "is false", "Loans are given in the first, and gifts in the second": "is false"}, "Pages 187-188")

# ======================= HARD =======================
calc("hard", CR, "A deposit of **₦400,000** is made in a banking system with a reserve ratio of **20%**. How much **new** money can the banks create, not counting the first deposit?", "₦1,600,000",
     "Total deposits = 400,000 ÷ 0.2 = ₦2,000,000. Taking away the first ₦400,000 leaves **₦1,600,000**.",
     {"₦2,000,000": (2000000, "includes the first deposit"), "₦320,000": (320000, "is only the first loan"), "₦80,000": (80000, "is the first reserve")}, 400000 / F(1, 5) - 400000)
calc("hard", CR, "Bank A receives ₦1,000 and lends out all it can. The borrower's payment is deposited in Bank B, which also lends out all it can. If the reserve ratio is **10%**, how much does **Bank B** lend?", "₦810",
     "Bank A lends 90% of 1,000 = ₦900. Bank B lends 90% of 900 = **₦810**.",
     {"₦900": (900, "is the loan made by Bank A"), "₦800": (800, "takes away ₦100 twice"), "₦90": (90, "is the reserve kept by Bank B")}, 1000 * F(9, 10) ** 2)
calc("hard", CR, "The Central Bank raises the cash reserve ratio from **10% to 25%**. By how much does the largest total of deposits that ₦2 million of reserves can support **fall**?", "₦12 million",
     "Before: 2 ÷ 0.10 = ₦20 million. After: 2 ÷ 0.25 = ₦8 million. The fall is **₦12 million**.",
     {"₦8 million": (8, "is the new total"), "₦0.3 million": (F(15, 100) * 2, "takes 15% of the reserves"), "₦20 million": (20, "is the old total")}, 2 / F(1, 10) - 2 / F(1, 4))
calc("hard", MM, "Kemi buys 1,000 shares at **₦12** each. A year later she receives a dividend of **₦1** a share and sells the shares at **₦14**. What is her total gain as a **percentage** of what she paid?", "25%",
     "Gain = ₦2 + ₦1 = ₦3 a share: $\\dfrac{3}{12} \\times 100 =$ **25%**.",
     {"16.7%": (F(2, 12) * 100, "leaves out the dividend"), "8.3%": (F(1, 12) * 100, "counts only the dividend"), "21.4%": (F(3, 14) * 100, "divides by the selling price")}, F(14 - 12 + 1, 12) * 100, rounded=True)
idea("hard", CR, "Banks have plenty of cash, but in a deep recession they still create **little** new money. Why?", "Few people want or can be trusted with loans",
     "Banks create money only when there are willing, reliable **borrowers**.",
     {"Banks are not allowed to lend in a recession": "is false", "The reserve ratio is always 100% in a recession": "is false", "Deposits cannot be used to make loans": "is false"}, "Pages 174-175")
idea("hard", MM, "The government sells a **91-day treasury bill** with a face value of ₦100 for **₦97**. How does the buyer gain?", "By receiving ₦100 when the bill falls due",
     "The ₦3 **discount** is the buyer's reward for lending.",
     {"By receiving a share of the government's profit": "is false, since a bill is not a share", "By using the bill to vote at company meetings": "is false", "By receiving ₦97 again at the end of the period": "would give no gain"}, "Pages 186-187")
idea("hard", MM, "A company's shares rise from ₦10 to ₦30 on the stock exchange. Does the company itself **receive** the extra ₦20 a share?", "No, the gain goes to the shareholders",
     "On the **secondary** market, investors buy from each other, not from the company.",
     {"Yes, the exchange pays it to the company": "is false", "Yes, but only after tax is taken": "is false", "No, the gain goes to the government": "is false"}, "Page 188")

paper.write(sys.argv[1])
