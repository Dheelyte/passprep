r"""SS1 Introduction to economics questions (Essential Economics, Chapter 1, pages 27-34; JAMB syllabus, topic 3, for methods).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss1-introduction-to-economics.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Basic Economic Concepts")
calc, idea = paper.calc, paper.idea

ME, MR, SC = "Meaning and scope of economics", "Methods of economic reasoning", "Scarcity, choice and opportunity cost"

# ======================= EASY =======================
idea("easy", ME, "Who is known as the **father of economics**?", "Adam Smith",
     "Adam Smith wrote *The Wealth of Nations* (1776), the first full book on economics.",
     {"Alfred Marshall": "described economics as the study of mankind in the ordinary business of life", "Lionel Robbins": "gave the definition based on scarce means and unlimited ends", "Thomas Malthus": "is known for his theory of population"}, "Page 27")
idea("easy", ME, "Economics is called a **social science** because it studies", "human behaviour",
     "It looks at how people behave as they **earn, spend, produce and exchange**.",
     {"plants and animals": "belong to biology", "rocks and minerals": "belong to geology", "matter and energy": "belong to physics"}, "Page 28")
idea("easy", SC, "In economics, **scarcity** means that resources are", "limited compared with wants",
     "Even a rich person or country cannot satisfy **every** want.",
     {"completely used up": "is wrong because scarce things still exist, only not enough of them", "too expensive for poor people": "describes high prices, but scarcity affects everybody", "found only in rural areas": "is wrong because scarcity exists everywhere"}, "Pages 28-29")
idea("easy", SC, "A list of wants arranged in **order of importance** is a", "scale of preference",
     "The most pressing want is placed **first** on the list.",
     {"demand schedule": "shows the quantities bought at different prices", "budget": "is a plan of expected income and spending", "market survey": "collects facts about buyers and sellers"}, "Page 29")
idea("easy", SC, "The alternative that is **given up** when a choice is made is called the", "opportunity cost",
     "It is also called the **real cost** or true cost.",
     {"money cost": "is the amount of money paid", "fixed cost": "is a cost that does not change with output", "selling price": "is what the buyer pays the seller"}, "Page 30")
idea("easy", ME, "Which branch of economics studies **individual** households and firms?", "Micro-economics",
     "**Micro** means small. It looks at the separate units of the economy.",
     {"Macro-economics": "studies the economy as a whole", "Development economics": "studies how poor countries can grow", "Monetary economics": "studies money and banking"}, "Page 32")
idea("easy", SC, "Which of these is a **want**, in economics?", "Bola's desire for a new phone",
     "A **want** is a desire to own goods or enjoy services.",
     {"The price of a phone in the market": "is the amount paid for the good", "The factory where phones are made": "is a resource used in production", "The money paid to phone sellers": "is the seller's revenue"}, "Page 28")
idea("easy", SC, "People must make **choices** because", "wants are many but resources are few",
     "If resources were unlimited, nobody would need to **choose**.",
     {"wants are few but resources are many": "is the opposite of what is true", "all goods have the same price": "is false, and choice would still be needed", "the government tells them to": "is wrong because people choose even without orders"}, "Page 30")

# ======================= MEDIUM =======================
idea("medium", ME, "\"The science which studies human behaviour as a relationship between ends and **scarce means** which have alternative uses.\" Whose definition is this?", "Lionel Robbins",
     "This is the most widely accepted definition. It brings in **ends, scarcity and choice**.",
     {"Adam Smith": "defined economics in terms of the wealth of nations", "Alfred Marshall": "defined it as the study of mankind in the ordinary business of life", "A. C. Pigou": "linked economics with material welfare"}, "Page 27")
idea("medium", ME, "In Robbins' definition, what does the word **ends** refer to?", "Human wants",
     "**Ends** are the wants to be satisfied. **Means** are the resources used to satisfy them.",
     {"Limited resources": "are the means", "Final profits": "are the reward of the entrepreneur", "Finished goods": "are only some of the means of satisfying wants"}, "Page 27")
idea("medium", ME, "Which topic belongs to **macro-economics**?", "The rate of inflation in Nigeria",
     "**Macro-economics** deals with totals, such as national income, inflation and unemployment.",
     {"The output of one bakery in Aba": "is about a single firm", "How a student spends pocket money": "is about a single consumer", "The price of tomatoes in Mile 12 market": "is about one good in one market"}, "Pages 32-33")
idea("medium", ME, "Why is economics **less exact** than physics or chemistry?", "Human behaviour changes with circumstances",
     "People do not always act the same way, so economic laws hold only when **other things are equal**.",
     {"Economists never collect any data": "is false, since they collect and test data", "Economics has no laws or theories": "is false. The law of demand is one example", "It deals only with money and banks": "is false, since it covers all uses of scarce resources"}, "Page 28")
idea("medium", MR, "Moving from **particular observations** to a general law is called the", "inductive method",
     "An economist who studies many markets and then states a general rule is using **induction**.",
     {"deductive method": "goes the other way, from a general statement to particular cases", "normative method": "is about opinions on what ought to be", "historical method": "is the study of past events only"}, "JAMB syllabus, topic 3")
idea("medium", MR, "Which of these is a **positive** statement?", "The price of garri rose by 10% last month",
     "A **positive** statement is about what is. It can be checked against facts.",
     {"The government should reduce the price of garri": "is an opinion on what should be done", "Traders ought to be satisfied with small profits": "is a value judgement", "It is unfair to tax people who earn little": "is an opinion about fairness"}, "JAMB syllabus, topic 3")
idea("medium", MR, "Which of these is a **normative** statement?", "Workers ought to be paid more",
     "A **normative** statement gives an opinion on what **ought to be**.",
     {"Nigeria exports crude oil": "is a fact that can be checked", "A rise in price reduces the quantity demanded": "can be tested with data", "Unemployment was 5% last year": "can be checked against records"}, "JAMB syllabus, topic 3")
idea("medium", SC, "A farmer can grow **either** yam or maize on her only plot. She grows yam. What is her opportunity cost?", "The maize she did not grow",
     "Opportunity cost is the **next best alternative** forgone, not money spent.",
     {"The money she spent on yam seedlings": "is part of the money cost", "The yam she harvested": "is what she gained", "The rent she paid for the plot": "is a money cost that she pays with either crop"}, "Page 30")
calc("medium", SC, "Ada has **₦10,000**. Her scale of preference, in order, is: textbook ₦4,500, shoes ₦3,500, bag ₦2,500, wristwatch ₦1,500. She buys in that order until she cannot afford the next item. How much is left?", "₦2,000",
     "She buys the textbook and the shoes: ₦4,500 + ₦3,500 = **₦8,000**. The bag costs ₦2,500, more than the ₦2,000 left.",
     {"₦5,500": (10000 - 4500, "is what is left after the textbook only"), "₦500": (10000 - 4500 - 3500 - 1500, "wrongly skips the bag and buys the wristwatch"), "₦8,000": (4500 + 3500, "is the amount spent, not the amount left")}, 10000 - 4500 - 3500)
idea("medium", SC, "In what order do these ideas follow from one another?", "Wants, scarcity, scale of preference, choice, opportunity cost",
     "Wants are many, resources are **scarce**, so wants are ranked, a **choice** is made, and something is given up.",
     {"Choice, opportunity cost, wants, scarcity, scale of preference": "puts choice before the wants that make it necessary", "Opportunity cost, scale of preference, choice, scarcity, wants": "begins with the result of choosing", "Scarcity, choice, opportunity cost, wants, scale of preference": "ranks the wants only after the choice has been made"}, "Pages 28-30")
idea("medium", SC, "How does a scale of preference help a consumer with a small income?", "It shows which wants to satisfy first",
     "The consumer can use the limited income on the **most pressing** wants.",
     {"It increases the consumer's income": "is wrong because a list cannot raise income", "It lowers the prices of the goods wanted": "is wrong because prices are set in the market", "It removes the need to give anything up": "is wrong because lower items on the list are still given up"}, "Pages 29-30")

# ======================= HARD =======================
idea("hard", SC, "A state government uses its money to build a hospital instead of a stadium. For the state, the **opportunity cost** of the hospital is", "the stadium that was not built",
     "Governments face opportunity cost too. It is the best **alternative project** forgone.",
     {"the money paid to the contractor": "is the money cost of the hospital", "the salaries of doctors and nurses": "are a money cost of running it", "the taxes paid by the people of the state": "are the source of the money, not the alternative given up"}, "Pages 30-31")
idea("hard", SC, "When does using a resource have **no** opportunity cost?", "When it has no other use",
     "Opportunity cost exists only where there is an **alternative** to give up.",
     {"When it was bought long ago": "is wrong because it could still be used for something else now", "When the owner is very rich": "is wrong because rich people also give up alternatives", "When no money is paid for it": "is wrong because a free resource, such as time, can have other uses"}, "Page 30")
calc("hard", SC, "Musa can earn **₦6,000** a day as a painter or **₦4,500** a day as a driver. He spends a day instead repairing his own roof, using materials that cost **₦2,000**. What is the opportunity cost of his **day**?", "₦6,000",
     "The best alternative use of his day is **painting**, which pays ₦6,000.",
     {"₦10,500": (6000 + 4500, "adds two jobs that he could not do on the same day"), "₦4,500": (4500, "is the second-best use of the day, not the best"), "₦2,000": (2000, "is the money cost of the materials")}, max(6000, 4500))
idea("hard", MR, "\"All consumers buy more when price falls. Rice is now cheaper, so consumers will buy more rice.\" This is an example of", "deductive reasoning",
     "It starts from a **general** law and applies it to a particular case.",
     {"inductive reasoning": "would start from many observations and end with a general law", "normative reasoning": "would say what ought to happen", "a value judgement": "would give an opinion, such as that rice should be cheap"}, "JAMB syllabus, topic 3")
idea("hard", MR, "What does the phrase ***ceteris paribus*** mean in an economic law?", "All other things being equal",
     "The law of demand, for example, holds only if income, tastes and **other factors** stay the same.",
     {"The buyer must beware": "is the meaning of *caveat emptor*", "In the long run": "refers to a period of time", "As a matter of fact": "says that something is true, not that other factors are held still"}, "Pages 28 and 52")
idea("hard", ME, "The study of how a change in the price of cement affects **one** block-making firm, and of how it affects the **country's** general price level, belong respectively to", "micro-economics and macro-economics",
     "One firm is a **small unit**. The general price level is a **national total**.",
     {"macro-economics and micro-economics": "reverses the two branches", "micro-economics and micro-economics": "is wrong because the general price level is a national total", "macro-economics and macro-economics": "is wrong because a single firm is a small unit"}, "Pages 32-33")
idea("hard", SC, "Which statement about scarcity is **correct**?", "It exists in both rich and poor countries",
     "Wants grow with income, so **every** society has fewer resources than it needs to satisfy all wants.",
     {"It ends when a country prints more money": "is wrong because money does not create more resources", "It is the same thing as a shortage in a shop": "is wrong because a shortage can end when the price rises, but scarcity remains", "It exists only where people are lazy": "is wrong because hard work reduces scarcity but cannot end it"}, "Page 29")

paper.write(sys.argv[1])
