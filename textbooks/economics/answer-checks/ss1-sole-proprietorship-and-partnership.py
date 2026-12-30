r"""SS1 Sole proprietorship and partnership questions (Essential Economics, Chapters 7 and 8, pages 80-92).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss1-sole-proprietorship-and-partnership.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Business Organisations")
calc, idea = paper.calc, paper.idea

FI, SO, PA = "Firms, industries and size of firms", "Sole proprietorship", "Partnership"

# ======================= EASY =======================
idea("easy", SO, "A business owned, financed and controlled by **one person** is a", "sole proprietorship",
     "It is the **oldest and most common** form of business.",
     {"partnership": "is owned by two or more people", "public limited company": "is owned by many shareholders", "public corporation": "is owned by the government"}, "Page 86")
idea("easy", PA, "The written agreement that guides the members of a partnership is the", "deed of partnership",
     "It states how **profits, losses and duties** are shared.",
     {"certificate of incorporation": "is given to a registered company", "prospectus": "invites the public to buy shares in a company", "articles of association": "are the internal rules of a company"}, "Page 91")
idea("easy", FI, "A group of firms that produce **similar goods** for the same market is an", "industry",
     "All the cement companies in Nigeria make up the cement **industry**.",
     {"estate": "is an area of land set aside for buildings", "entrepreneur": "is the person who starts and runs a business", "enterprise": "is a single business"}, "Page 80")
idea("easy", SO, "Who takes all the **profit** of a sole proprietorship?", "The owner",
     "The owner provides the capital and bears the risk, so all the **profit** goes to the owner.",
     {"The government": "receives only tax", "The workers": "receive wages", "The customers": "receive goods and services"}, "Page 87")
idea("easy", PA, "A partner who contributes capital but takes **no part in running** the business is a", "sleeping partner",
     "A sleeping partner is also called a **dormant** partner.",
     {"active partner": "takes part in the day-to-day running", "nominal partner": "lends only a name to the business", "managing director": "runs a company, not a partnership"}, "Page 90")
idea("easy", FI, "The main aim of a **private** enterprise is to", "make a profit",
     "**Public** enterprises, in contrast, aim mainly to provide services.",
     {"provide free services to the public": "is closer to the aim of some public enterprises", "collect taxes for the government": "is the work of tax authorities", "train civil servants": "is not the aim of a business"}, "Pages 80-82")
idea("easy", SO, "Which of these is a common **source of capital** for a sole proprietor?", "Personal savings",
     "Small traders often start with their own **savings** or loans from relatives.",
     {"Sale of shares to the public": "is open only to public companies", "Sale of government bonds": "is a way for governments to borrow", "Taxes": "are a source of government revenue"}, "Page 86")
idea("easy", FI, "A business owned and controlled by the **government** is called a", "public enterprise",
     "Examples are the Nigerian Ports Authority and the Nigerian Railway **Corporation**.",
     {"private enterprise": "is owned by individuals", "partnership": "is a type of private enterprise", "sole proprietorship": "is owned by one person"}, "Pages 81 and 109")

# ======================= MEDIUM =======================
idea("medium", SO, "A sole proprietor has **unlimited liability**. What does this mean?", "Personal property can be taken to pay the business's debts",
     "In law, the owner and the business are **the same person**.",
     {"Only the money put into the business can be lost": "describes limited liability", "The business can borrow as much as it likes": "is about loans, not liability for debts", "The government will pay the business's debts": "is false"}, "Page 88")
idea("medium", SO, "Why can a sole proprietor take **quick decisions**?", "There is no need to consult anyone else",
     "Partners and directors must hold **meetings** before big decisions.",
     {"The law fixes all the decisions in advance": "is false", "Every decision is taken by the workers": "is false, since the owner decides", "The business never faces any problems": "is false"}, "Page 87")
idea("medium", SO, "Which is a **disadvantage** of a sole proprietorship?", "It may end when the owner dies",
     "This is the problem of **continuity**.",
     {"It must publish its accounts every year": "is false. Its affairs are private", "The profit is shared among many people": "is false, since one person takes it all", "It takes a long time to register and set up": "is false, since it is easy to start"}, "Page 88")
idea("medium", SO, "Which business is best suited to **sole proprietorship**?", "A tailor's shop in a small town",
     "It needs little capital, and customers want **personal attention**.",
     {"An oil refinery": "needs a very large amount of capital", "An airline": "needs a very large amount of capital", "A national railway": "is usually run by the government"}, "Pages 86-88")
idea("medium", PA, "Which is an **advantage** of a partnership over a sole proprietorship?", "More capital can be raised",
     "Several partners contribute money, and they also share **skills and risks**.",
     {"Decisions are always quicker": "is false, since partners must agree", "One owner keeps all the profit": "is true of a sole proprietorship, not a partnership", "There is never any disagreement": "is false, since partners may quarrel"}, "Page 91")
calc("medium", PA, "Ade, Bola and Chike share profits in the ratio **2 : 3 : 5**. The profit for the year is ₦800,000. What is Bola's share?", "₦240,000",
     "Total parts = 10. Bola gets $\\dfrac{3}{10} \\times$ ₦800,000 = **₦240,000**.",
     {"₦160,000": (F(2, 10) * 800000, "is Ade's share"), "₦400,000": (F(5, 10) * 800000, "is Chike's share"), "₦80,000": (F(1, 10) * 800000, "is the value of one part")}, F(3, 10) * 800000)
idea("medium", PA, "In a **limited partnership**, there must be at least one partner with", "unlimited liability",
     "Someone must be **fully responsible** for the firm's debts.",
     {"no capital in the firm": "is not a requirement", "a university degree": "is not a requirement", "a government post": "is not a requirement"}, "Page 89")
idea("medium", PA, "A famous footballer allows a partnership to use her **name**, but she brings no money and does no work in it. She is a", "nominal partner",
     "Her good name attracts **customers** to the firm.",
     {"sleeping partner": "contributes capital", "active partner": "takes part in running the business", "limited partner": "contributes capital but has limited liability"}, "Page 90")
idea("medium", FI, "What is the difference between a **firm** and a **plant**?", "A firm is a business unit, and a plant is a place where it produces",
     "One firm may own **several** plants, such as factories in Lagos, Kano and Aba.",
     {"A firm is a place where goods are made, and a plant is a business unit": "reverses the two meanings", "A firm produces goods, and a plant only sells them": "is wrong because production is done in the plant", "A firm is owned by one person, and a plant by the government": "is about ownership, which does not separate the two"}, "Page 80")
idea("medium", PA, "Why may a partnership find it hard to raise **very large** sums of money?", "It cannot sell shares to the public",
     "Its capital depends on what the **partners** can contribute or borrow.",
     {"It is not allowed to open a bank account": "is false", "Its partners are not allowed to borrow": "is false", "All its profit must go to the government": "is false. It pays only tax"}, "Page 92")
idea("medium", FI, "Which of these helps to determine the **size** of a firm?", "The size of the market for its product",
     "Capital, management ability and **technology** matter too.",
     {"The letters in the firm's name": "have no effect on its size", "The number of public holidays": "does not decide how large a firm grows", "The colour of its buildings": "has no effect on its size"}, "Pages 84-85")

# ======================= HARD =======================
calc("hard", PA, "Musa and Ngozi put ₦600,000 and ₦900,000 into a partnership and share profits in the **ratio of their capital**. In a year the firm makes ₦500,000. How much **more** does Ngozi receive than Musa?", "₦100,000",
     "The ratio is 2 : 3, so Musa gets ₦200,000 and Ngozi ₦300,000: a difference of **₦100,000**.",
     {"₦300,000": (F(3, 5) * 500000, "is Ngozi's share, or the difference in capital"), "₦200,000": (F(2, 5) * 500000, "is Musa's share"), "₦250,000": (250000, "is an equal share of the profit")}, F(9, 15) * 500000 - F(6, 15) * 500000)
calc("hard", PA, "In a partnership, Uche is first paid a **salary of ₦200,000**. The rest of the profit is shared **equally** between Uche and Dayo. If the profit is ₦1,000,000, how much does Uche receive altogether?", "₦600,000",
     "The rest is ₦800,000, so each gets ₦400,000. Uche gets ₦200,000 + ₦400,000 = **₦600,000**.",
     {"₦400,000": (400000, "leaves out the salary"), "₦700,000": (500000 + 200000, "shares the whole profit before taking out the salary"), "₦500,000": (500000, "shares the profit equally and ignores the salary")}, 200000 + F(1000000 - 200000, 2))
idea("hard", SO, "A sole proprietor put ₦500,000 into a business. It fails with **debts of ₦800,000** and assets worth ₦300,000. What may the creditors do?", "Claim the remaining ₦500,000 from the owner's personal property",
     "Liability is **unlimited**: 800,000 − 300,000 = ₦500,000 is still owed.",
     {"Claim nothing more, since the business has closed": "is wrong because the owner is still liable", "Claim ₦500,000 from the workers' savings": "is wrong because workers are not liable for the debts", "Claim only the ₦300,000 and cancel the rest": "would be true only if liability were limited"}, "Page 88")
idea("hard", PA, "One partner signs a bad contract **without telling the others**. The other partners", "are bound by it, since each partner is an agent of the firm",
     "This is why partners must **trust** one another.",
     {"are free of it, since they did not sign it themselves": "is wrong because each partner acts for all of them", "can pass the loss to the firm's customers by law": "is false", "can ask the government to pay for the loss": "is false"}, "Pages 89-92")
idea("hard", FI, "A business has **three owners** who run it themselves, share its profits by agreement and are personally liable for its debts. What is it?", "A general partnership",
     "In a **general** (ordinary) partnership, all partners have unlimited liability and may take part in management.",
     {"A sole proprietorship": "has only one owner", "A private limited company": "gives its owners limited liability", "A co-operative society": "shares its surplus according to patronage"}, "Pages 89-90")
idea("hard", SO, "Why do banks often **hesitate** to lend large sums to sole proprietors?", "They have few assets to offer as security",
     "A business that depends on one person is also **risky** for a lender.",
     {"They are not allowed by law to borrow": "is false", "They always have too much capital already": "is false, since most lack capital", "Their profits belong to the government": "is false"}, "Page 88")
idea("hard", FI, "Many West African firms remain small. Which is the **best** explanation?", "Capital, skilled managers and power supply are lacking",
     "Low incomes also mean a **small market** for local goods.",
     {"Large firms are forbidden in West Africa": "is false, since many large firms exist there", "People there do not want manufactured goods": "is false", "Raw materials can never be found there": "is false, since the region is rich in them"}, "Pages 83-84")

paper.write(sys.argv[1])
