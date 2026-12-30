r"""SS1 Barter and money questions (Essential Economics, Chapter 17, pages 190-195).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss1-money.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Money and Inflation")
calc, idea = paper.calc, paper.idea

BA, FQ, TY = "Barter and the history of money", "Functions and qualities of money", "Types of money"

# ======================= EASY =======================
idea("easy", BA, "The exchange of **goods for goods** without money is called", "trade by barter",
     "For example, a farmer may exchange **yams for fish**.",
     {"trade by credit": "is buying now and paying later", "foreign trade": "is trade between countries", "retail trade": "is the sale of goods in small quantities"}, "Page 190")
idea("easy", BA, "Which of these was once used as **money** in Nigeria?", "Cowries",
     "**Cowrie shells** were widely used in West Africa before coins and notes.",
     {"Diamonds": "were not used as everyday money", "Newspapers": "were never used as money", "Plastic beads made today": "are not accepted as money"}, "Page 191")
idea("easy", FQ, "Anything **generally accepted** in payment for goods and debts is called", "money",
     "**General acceptability** is its most important quality.",
     {"capital": "is wealth used to produce more wealth", "income": "is what a person earns over a period", "wealth": "is everything of value that a person owns"}, "Page 190")
idea("easy", FQ, "Buying a loaf of bread with a ₦1,000 note shows money used as a", "medium of exchange",
     "The seller **accepts** the note in return for the bread.",
     {"store of value": "is money saved for later use", "standard of deferred payment": "is money used for paying debts in future", "unit of account": "is money used for keeping records"}, "Page 192")
idea("easy", FQ, "Money can be carried about easily. This quality is called", "portability",
     "Cattle were poor money because they were hard to **move about**.",
     {"durability": "means that it lasts long", "divisibility": "means that it can be split into smaller units", "scarcity": "means that its supply is limited"}, "Page 191")
idea("easy", FQ, "A ₦1,000 note can be changed into **smaller notes**. This quality of money is", "divisibility",
     "It makes **small purchases** possible.",
     {"homogeneity": "means that all units of the same value are alike", "stability": "means that its value does not change much", "portability": "means that it is easy to carry"}, "Page 191")
idea("easy", TY, "Money that must be accepted **by law** in payment of a debt is", "legal tender",
     "In Nigeria, **naira** notes and coins are legal tender.",
     {"quasi-money": "can easily be turned into money but is not money itself", "commodity money": "is a useful good used as money", "bank money": "is made up of deposits in banks"}, "Page 193")
idea("easy", TY, "Money kept in a **bank current account** and moved by cheque or transfer is called", "bank deposit money",
     "The **deposit** is the money. The cheque is only an order to pay it.",
     {"commodity money": "is a useful good used as money", "token money": "is a coin whose metal is worth less than its face value", "paper money": "is made up of banknotes"}, "Pages 193-194")

# ======================= MEDIUM =======================
idea("medium", BA, "A man has a goat and wants rice. He must find someone who has rice **and wants a goat**. This problem of barter is the", "need for a double coincidence of wants",
     "Money removes it, because everyone **accepts** money.",
     {"lack of a store of wealth": "is about keeping value for later", "problem of indivisibility": "is about dividing large goods", "lack of a fixed exchange rate": "is about how much of one good is worth another"}, "Page 190")
idea("medium", BA, "A woman wants to exchange her **cow** for only one loaf of bread. Which problem of barter does she face?", "Indivisibility of goods",
     "A living cow cannot be **cut up** to pay for a small item.",
     {"Lack of transport": "is not the problem described", "Lack of deferred payment": "is about paying later", "Perishable goods": "is about goods that spoil"}, "Page 190")
idea("medium", FQ, "A trader sells on credit and agrees to be paid in **three months**. Which function of money does this show?", "Standard of deferred payment",
     "Debts are **stated in money** and paid in the future.",
     {"Medium of exchange": "is paying for goods on the spot", "Store of value": "is keeping savings in money", "Measure of value": "is comparing the prices of goods"}, "Page 192")
idea("medium", FQ, "A shoe costs ₦9,000 and a shirt ₦3,000, so one shoe is worth **three shirts**. Which function of money is this?", "Measure of value",
     "Prices let us **compare** the worth of different goods.",
     {"Store of value": "is saving money for later", "Medium of exchange": "is handing over money for goods", "Standard of deferred payment": "is paying debts later"}, "Page 192")
idea("medium", FQ, "Why must money be **relatively scarce**?", "If it were too plentiful, it would lose its value",
     "This is why leaves or sand would make **poor money**.",
     {"If it were scarce, nobody could buy anything": "misunderstands the idea, since it is limited but available", "If it were scarce, it would be heavy to carry": "confuses scarcity with portability", "If it were plentiful, it would wear out quickly": "confuses scarcity with durability"}, "Page 191")
idea("medium", FQ, "All ₦500 notes look alike and have the **same value**. Which quality of money is this?", "Homogeneity",
     "Nobody needs to **choose** between one ₦500 note and another.",
     {"Durability": "means that it lasts long", "Divisibility": "means that it can be split into smaller units", "Portability": "means that it is easy to carry"}, "Page 191")
idea("medium", FQ, "How does **rapid inflation** affect money as a store of value?", "Savings buy less as time passes",
     "People then prefer to keep **land or goods** instead of money.",
     {"Savings buy more as time passes": "is what happens when prices fall", "Savings keep the same value": "is true only if prices are stable", "Savings can no longer be counted": "is false"}, "Page 192")
idea("medium", TY, "Gold, salt and cattle used as money are examples of **commodity money**. This means that they", "are useful in themselves",
     "They have value **apart from** their use as money.",
     {"are printed by the Central Bank": "is true of banknotes", "have no other use": "is true of paper money", "are accepted only by banks": "is false"}, "Page 193")
idea("medium", TY, "A modern coin has a face value of ₦2, but its metal is worth **less than ₦2**. It is therefore", "token money",
     "Its face value is **greater** than its intrinsic value.",
     {"commodity money": "is valued for what it is made of", "full-bodied money": "has metal worth as much as its face value", "quasi-money": "is an asset that can easily be turned into cash"}, "Page 193")
idea("medium", TY, "Why is today's **paper money** called fiat money?", "Its value rests on government order, not on gold",
     "The note is accepted because the law and the people's **trust** support it.",
     {"It can be exchanged for gold at any bank": "describes convertible paper money", "It is made by a factory called Fiat": "is false", "It is worth the paper it is printed on": "is false, since the paper is worth very little"}, "Page 194")
idea("medium", BA, "**Paper money** developed from", "receipts given by goldsmiths for gold kept with them",
     "People began to pay one another with the **receipts** instead of the gold.",
     {"letters written by kings to their soldiers": "is not the origin of paper money", "newspapers sold in the markets": "is not the origin of paper money", "tickets used on the first railways": "is not the origin of paper money"}, "Page 191")

# ======================= HARD =======================
calc("hard", BA, "In a barter market, **2 goats = 6 bags of maize**, and **3 bags of maize = 9 fish**. How many fish should be given for **1 goat**?", "9 fish",
     "1 goat = 3 bags of maize, and 3 bags = **9 fish**.",
     {"27 fish": (27, "multiplies 3 bags by 9 fish"), "18 fish": (18, "is the value of 2 goats"), "3 fish": (3, "is the value of 1 bag of maize")}, F(6, 2) * F(9, 3))
idea("hard", BA, "With 10 goods and no money, traders must know **45 exchange rates**. With money, how many prices are needed?", "Ten, one money price for each good",
     "Money serves as a common **measure of value**.",
     {"Forty-five, the same as under barter": "ignores the use of a common measure", "One, the same price for every good": "is wrong because goods have different values", "None, since money replaces prices": "is false, since prices are stated in money"}, "Pages 190-192")
idea("hard", FQ, "A country's prices **double every week**. Traders begin to accept only foreign currency or goods. What has the country's money lost?", "Stability of value, and so its acceptability",
     "People refuse money when they no longer **trust** its value.",
     {"Portability, since the notes are now too heavy": "is not the main cause", "Durability, since the notes tear more easily": "is not affected by prices", "Homogeneity, since the notes now look different": "is false"}, "Pages 191-192")
idea("hard", TY, "A **cheque** is widely used for payment. Why is it **not** itself money?", "It is only an order to transfer a deposit",
     "A seller may **refuse** a cheque, because it is not legal tender.",
     {"It is printed on paper and not on metal": "is not a reason, since banknotes are paper too", "It can be used only by companies": "is false", "It must be written in foreign currency": "is false"}, "Pages 193-194")
idea("hard", TY, "Which of these is **near money** (quasi-money)?", "A treasury bill",
     "It can be turned into cash **quickly** with little loss, but cannot be spent directly.",
     {"A ₦200 note": "is money itself", "A current account balance": "is money, since it can be spent directly", "A plot of land": "takes a long time to sell"}, "Page 194")
idea("hard", FQ, "Suppose a government prints **very many** new notes, but the country's output does not change. Which quality of money is most weakened?", "Relative scarcity",
     "More money chasing the same goods **raises prices**.",
     {"Portability": "is not affected by the number of notes", "Divisibility": "is not affected by the number of notes", "Recognisability": "is not affected, since the notes look the same"}, "Page 191")
idea("hard", FQ, "Which would make the **best** money in a village with no banknotes: ripe tomatoes, large stones, cowrie shells or river sand?", "Cowrie shells",
     "They are **durable, portable**, alike and not too common.",
     {"Ripe tomatoes": "spoil within days", "Large stones": "are hard to carry and to divide", "River sand": "is far too plentiful to hold its value"}, "Page 191")

paper.write(sys.argv[1])
