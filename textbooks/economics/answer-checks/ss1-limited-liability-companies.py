r"""SS1 Limited liability companies questions (Essential Economics, Chapter 9, pages 93-108).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss1-limited-liability-companies.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Business Organisations")
calc, idea = paper.calc, paper.idea

LC, BF = "Limited liability companies", "Sources and problems of business finance"

# ======================= EASY =======================
idea("easy", LC, "In a limited liability company, the owners are called", "shareholders",
     "Each **share** is a unit of the company's capital.",
     {"debtors": "are people who owe money", "trustees": "look after property for others", "partners": "are the owners of a partnership"}, "Pages 94 and 103")
idea("easy", LC, "**Limited liability** means that shareholders can lose only", "the amount they agreed to invest",
     "Their **personal property** is safe if the company fails.",
     {"their houses and cars": "are personal property, which is protected", "all the money in their bank accounts": "is personal property, which is protected", "their yearly dividend": "is wrong because the money invested can be lost too"}, "Page 94")
idea("easy", LC, "The part of a company's profit that is **shared among shareholders** is called", "dividend",
     "It is **declared** when the company makes a profit.",
     {"interest": "is paid to lenders, such as debenture holders", "rent": "is paid for the use of land or buildings", "salary": "is paid to workers"}, "Page 103")
idea("easy", LC, "The name of a **public** limited company in Nigeria ends with", "Plc",
     "**Plc** stands for public limited company.",
     {"Ltd": "is used by private limited companies", "& Sons": "is often used by family businesses", "Corporation": "is often used by government enterprises"}, "Page 94")
idea("easy", BF, "Which of these shares are also called **equities**?", "Ordinary shares",
     "**Ordinary** shareholders are the real owners and bear the most risk.",
     {"Preference shares": "carry a fixed dividend", "Debentures": "are loans, not shares", "Treasury bills": "are short-term loans to the government"}, "Page 104")
idea("easy", BF, "A **debenture** is a", "loan to a company",
     "The debenture holder is a **creditor** and is paid interest.",
     {"share in the ownership of a company": "is what a shareholder has", "tax on company profits": "is company income tax", "gift from the government": "is a grant"}, "Page 106")
idea("easy", LC, "Which of these companies may invite the **general public** to buy its shares?", "A public limited company",
     "It does so through a **prospectus**.",
     {"A private limited company": "may not offer its shares to the public", "A sole proprietorship": "has no shares", "A partnership": "has no shares"}, "Pages 94 and 96")
idea("easy", LC, "Who **manages** a public limited company on behalf of the owners?", "The board of directors",
     "The shareholders **elect** the directors at the annual general meeting.",
     {"The Registrar of Companies": "registers companies but does not manage them", "The company's customers": "only buy its goods", "The stock exchange": "is a market for shares"}, "Page 100")

# ======================= MEDIUM =======================
idea("medium", LC, "A company can own property, **sue and be sued** in its own name. This is because it is", "a separate legal entity",
     "In law, the company is an artificial **person**, different from its owners.",
     {"an arm of the government": "describes a public corporation", "owned by one person only": "does not explain its legal position", "a member of the stock exchange": "is not needed for a company to sue or be sued"}, "Pages 95 and 99-100")
idea("medium", LC, "Which document sets out a company's **name, objects and capital**, and governs its relations with outsiders?", "Memorandum of association",
     "It is a **public** document once it is registered.",
     {"Articles of association": "contain the internal rules of the company", "Prospectus": "invites the public to buy shares", "Deed of partnership": "belongs to a partnership"}, "Page 96")
idea("medium", LC, "How **meetings are held** and how directors are appointed are found in the", "articles of association",
     "They are the rules for the **internal** running of the company.",
     {"memorandum of association": "deals with the outside world", "certificate of incorporation": "is proof that the company is registered", "prospectus": "is an invitation to buy shares"}, "Page 96")
idea("medium", LC, "Which document is the **\"birth certificate\"** of a company?", "Certificate of incorporation",
     "It shows that the company has been **registered** and now exists in law.",
     {"Share certificate": "shows that a person owns shares", "Articles of association": "are the company's internal rules", "Prospectus": "invites the public to buy shares"}, "Pages 96-97")
idea("medium", LC, "Which is a feature of a **private** limited company?", "Its shares cannot be freely transferred",
     "Shares can usually be sold only with the **consent** of the other shareholders.",
     {"Its shares are traded on the stock exchange": "is a feature of a quoted public company", "It has no limit on the number of members": "is a feature of a public company. A private company may not have more than 50", "Its owners have unlimited liability": "is false. Their liability is limited"}, "Pages 94-98")
idea("medium", LC, "A major shareholder of a public company **dies**. What happens to the company?", "It continues, since its life is separate from its owners",
     "This is called **perpetual existence**.",
     {"It must be closed at once and its property shared": "is false", "It is taken over by the government": "is false", "It becomes a partnership of the other shareholders": "is false"}, "Page 100")
idea("medium", LC, "Which is a **disadvantage** of a public limited company?", "Its accounts must be published",
     "Competitors can learn about its affairs, so there is little **privacy**.",
     {"It cannot raise large sums of money": "is false, since it can sell shares to the public", "Its owners have unlimited liability": "is false", "It ends when a shareholder leaves": "is false, since it has perpetual existence"}, "Page 101")
idea("medium", BF, "How do **preference** shares differ from ordinary shares?", "They receive a fixed dividend, paid first",
     "**Ordinary** shareholders are paid last, and their dividend changes with profit.",
     {"They receive the highest dividend in good years": "is wrong because the rate is normally fixed", "They carry the greatest risk in the company": "is true of ordinary shares", "They always give more votes at meetings": "is false, since they usually carry no vote"}, "Pages 103-104")
calc("medium", BF, "Amina owns **4,000** ordinary shares. The company declares a dividend of **₦2.50** a share. How much does she receive?", "₦10,000",
     "4,000 × ₦2.50 = **₦10,000**.",
     {"₦1,600": (F(4000) / F("2.5"), "divides instead of multiplying"), "₦8,000": (4000 * 2, "leaves out the 50 kobo"), "₦4,000": (4000, "is the number of shares")}, 4000 * F("2.5"))
idea("medium", BF, "What is the difference between a **share** and a **debenture**?", "A share gives ownership, and a debenture is a loan",
     "Shareholders receive **dividends**. Debenture holders receive **interest**.",
     {"A share is a loan, and a debenture gives ownership": "reverses the two", "A share earns interest, and a debenture earns rent": "is false for both", "A share is sold only by banks, and a debenture only by governments": "is false for both"}, "Pages 106-107")
idea("medium", BF, "A company makes a **loss** this year. Which of these must it still pay?", "Interest to debenture holders",
     "Interest on a loan is due whether or not there is a **profit**.",
     {"Dividend to ordinary shareholders": "is paid only out of profit", "Dividend to preference shareholders": "is paid only out of profit", "Dividend to deferred shareholders": "is paid only after all other dividends"}, "Page 106")

# ======================= HARD =======================
calc("hard", BF, "A company has 100,000 **8% preference shares** of ₦1 each and 200,000 ordinary shares of ₦1 each. It shares out a profit of **₦48,000**. What is the dividend on **each ordinary share**?", "20 kobo",
     "Preference dividend = 8% of ₦100,000 = ₦8,000. That leaves ₦40,000 for 200,000 shares: ₦0.20 = **20 kobo**.",
     {"24 kobo": (F(48000, 200000) * 100, "forgets to pay the preference shareholders first"), "8 kobo": (8, "is the dividend on each preference share"), "16 kobo": (F(48000, 300000) * 100, "shares the profit equally over all the shares")}, F(48000 - F(8, 100) * 100000, 200000) * 100)
calc("hard", BF, "A shareholder holds 5,000 **cumulative** preference shares of ₦1 at **10%**. No dividend was paid last year. This year there is enough profit to pay in full. How much should the shareholder receive?", "₦1,000",
     "10% of ₦5,000 = ₦500 a year. **Cumulative** shares also carry last year's unpaid ₦500: total ₦1,000.",
     {"₦500": (500, "ignores last year's unpaid dividend"), "₦5,000": (5000, "is the value of the shares"), "₦1,500": (1500, "counts three years instead of two")}, 2 * F(10, 100) * 5000)
idea("hard", BF, "A company is **wound up**. In what order are these people paid?", "Debenture holders, preference shareholders, ordinary shareholders",
     "**Creditors** come before owners, and ordinary shareholders come last.",
     {"Ordinary shareholders, preference shareholders, debenture holders": "puts the risk-bearers first", "Preference shareholders, debenture holders, ordinary shareholders": "pays owners before creditors", "Debenture holders, ordinary shareholders, preference shareholders": "forgets that preference shares come before ordinary shares"}, "Pages 103-107")
idea("hard", LC, "In a public company, the **owners do not manage** the business directly. Why may this be a problem?", "Directors may follow their own interests, not the shareholders'",
     "This is the problem of the **separation of ownership from control**.",
     {"Shareholders become liable for all the company's debts": "is false. Their liability is still limited", "The company loses its right to sell shares to the public": "is false", "The company can no longer employ skilled managers": "is false, since it can hire experts"}, "Page 101")
idea("hard", LC, "Three friends run a growing partnership. Which is the **best** reason to turn it into a private limited company?", "They would no longer risk their personal property",
     "A company gives **limited liability** and does not end when one owner leaves.",
     {"They could sell shares to the general public": "is true only of a public company", "They would no longer pay any tax on profits": "is false, since companies pay tax", "They would have fewer legal documents to prepare": "is false, since a company needs more"}, "Page 99")
calc("hard", BF, "A company has an **authorised** capital of ₦10 million. It has **issued** shares worth ₦6 million, on which shareholders have so far been asked to pay **75%**. What is the **called-up** capital?", "₦4.5 million",
     "Called-up capital is 75% of the issued capital: 0.75 × ₦6 million = **₦4.5 million**.",
     {"₦7.5 million": (F(3, 4) * 10, "takes 75% of the authorised capital"), "₦6 million": (6, "is the issued capital"), "₦1.5 million": (F(1, 4) * 6, "is the part not yet called up")}, F(3, 4) * 6)
idea("hard", BF, "When a company offers new shares **first to its existing shareholders** on good terms, it is making a", "rights issue",
     "Shareholders may buy new shares in **proportion** to the ones they hold.",
     {"placing": "sells the shares through stockbrokers to their clients", "offer for sale": "sells the shares through an issuing house to the public", "debenture issue": "is the raising of a loan, not the sale of shares"}, "Pages 104-105")

paper.write(sys.argv[1])
