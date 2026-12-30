r"""SS2 Monopoly and imperfect competition questions (Essential Economics, Chapter 29, pages 308-316).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss2-monopoly-and-imperfect-competition.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Market Structures")
calc, idea = paper.calc, paper.idea

MO, IM = "Monopoly and price discrimination", "Monopolistic competition and oligopoly"

# ======================= EASY =======================
idea("easy", MO, "A market with only **one seller** of a good that has no close substitute is a", "monopoly",
     "The seller is called a **monopolist**.",
     {"monopsony": "has only one buyer", "duopoly": "has two sellers", "perfect market": "has very many sellers"}, "Page 309")
idea("easy", IM, "A market with only **two sellers** is a", "duopoly",
     "It is the simplest form of **oligopoly**.",
     {"monopoly": "has one seller", "monopsony": "has one buyer", "perfect market": "has very many sellers"}, "Page 309")
idea("easy", IM, "A market controlled by a **few large sellers** is an", "oligopoly",
     "Nigeria's **mobile phone networks** are an example.",
     {"entrepreneurship": "is the starting and running of a business", "example of perfect competition": "has very many small sellers", "open monopoly": "is not a type of market"}, "Page 309")
idea("easy", MO, "The sole right given by law to an **inventor** to make and sell an invention for a time is a", "patent",
     "It rewards people for **new ideas**.",
     {"tariff": "is a tax on imports", "copyright": "protects books, films and music", "subsidy": "is money paid by the government to lower costs"}, "Page 310")
idea("easy", MO, "Charging **different buyers different prices** for the same good is", "price discrimination",
     "For example, **students** may pay less than adults for the same bus ride.",
     {"price control": "is the fixing of prices by the government", "price taking": "is accepting the market price", "price stability": "means that prices do not change much"}, "Page 311")
idea("easy", IM, "Many firms sell toothpaste that is **similar but not identical**. This is", "monopolistic competition",
     "Each firm uses its **brand** to win buyers.",
     {"perfect competition": "needs identical goods", "pure monopoly": "has only one firm", "monopsony": "has only one buyer"}, "Page 308")
idea("easy", MO, "A monopolist is described as a **price maker** because it can", "set its own price",
     "It has no **direct rival**.",
     {"sell any amount at any price": "is false, since buyers still decide how much to buy", "make its own money": "is false", "force people to buy": "is false"}, "Page 312")
idea("easy", IM, "A market with only **one buyer** is a", "monopsony",
     "An example is a marketing board that is the **only** buyer of a crop.",
     {"monopoly": "has one seller", "duopoly": "has two sellers", "cartel": "is a group of sellers acting together"}, "Page 309")

# ======================= MEDIUM =======================
idea("medium", MO, "Which is a **barrier to entry** that protects a monopolist?", "The very large capital needed to start",
     "**Patents** and control of raw materials are other barriers.",
     {"The free flow of information": "helps new firms to enter", "The low cost of starting up": "helps new firms to enter", "The large number of sellers": "is not found in a monopoly"}, "Pages 310 and 313-314")
idea("medium", MO, "To sell **more units**, a monopolist must", "lower its price",
     "Its demand curve is the market demand curve, which slopes **downwards**.",
     {"raise its price": "would reduce the quantity sold", "keep its price unchanged": "would leave the quantity unchanged", "close some of its shops": "would reduce sales"}, "Pages 314-315")
idea("medium", MO, "A monopolist gets the **most profit** where", "marginal cost equals marginal revenue",
     "This rule holds in **every** type of market.",
     {"price equals marginal cost": "is the rule in perfect competition only", "average cost equals marginal cost": "is where average cost is lowest", "total revenue is highest": "ignores cost"}, "Page 315")
idea("medium", MO, "Compared with perfect competition, a monopolist usually charges", "a higher price and produces less",
     "Less output keeps the **price up**.",
     {"a lower price and produces more": "is the opposite", "the same price and produces the same": "ignores its market power", "a lower price and produces less": "is wrong because less output raises the price"}, "Pages 312-315")
idea("medium", MO, "Which condition is needed for **price discrimination** to work?", "Buyers in the cheap market cannot resell in the dear one",
     "Otherwise everyone would buy in the **cheaper** market.",
     {"All buyers have the same elasticity of demand": "would make discrimination pointless", "There are many sellers of the same product": "would give the seller no power over price", "The two groups of buyers live in the same house": "would make it hard to keep the markets apart"}, "Page 311")
idea("medium", MO, "A discriminating monopolist should charge the **higher** price where demand is", "less elastic",
     "Those buyers have **few alternatives** and will go on buying.",
     {"more elastic": "would drive buyers away", "perfectly elastic": "would lose all buyers", "equal in both markets": "gives no reason to charge different prices"}, "Page 311")
idea("medium", MO, "Which is a possible **advantage** of a monopoly?", "Large-scale production can lower costs",
     "One firm avoids **wasteful duplication**, such as two sets of water pipes.",
     {"Consumers have a wide choice of sellers": "is false, since there is only one", "Prices are always lower than under competition": "is false", "New firms can enter easily": "is false, since entry is blocked"}, "Page 311")
idea("medium", MO, "How can the government **control** a monopoly?", "By removing barriers and allowing rival firms",
     "It may also **fix prices** or tax monopoly profits.",
     {"By giving it more patents": "would strengthen the monopoly", "By helping it to buy its rivals": "would strengthen the monopoly", "By banning all substitutes": "would strengthen the monopoly"}, "Page 312")
idea("medium", IM, "Why do firms in **monopolistic competition** spend so much on advertising?", "To make buyers see their goods as different",
     "**Brand loyalty** lets a firm charge a little more.",
     {"To show that all the goods are identical": "is the opposite of their aim", "To help rival firms sell more": "is false", "To reduce the number of buyers": "is false"}, "Page 308")
idea("medium", IM, "In the long run, a firm in **monopolistic competition** earns only normal profit because", "new firms are free to enter",
     "They sell close **substitutes** and take away some buyers.",
     {"the government takes all its profit": "is false", "it is the only firm in the market": "describes a monopoly", "its goods are identical to others": "describes perfect competition"}, "Page 308")
idea("medium", IM, "**OPEC**, a group of oil-producing countries that agree on how much oil to sell, is an example of a", "cartel",
     "Members try to keep the price **high** by limiting output.",
     {"monopsony": "is a market with one buyer", "perfect market": "has sellers who act separately", "trade union": "is an association of workers"}, "Page 310")

# ======================= HARD =======================
calc("hard", MO, "A monopolist faces this demand.\n\n| Quantity | 1 | 2 | 3 | 4 | 5 |\n|---|---|---|---|---|---|\n| Price (₦) | 100 | 90 | 80 | 70 | 60 |\n\nMarginal cost is constant at **₦40**, and there is no fixed cost. What **price** gives the highest profit?", "₦70",
     "Profits: ₦60, ₦100, ₦120, **₦120** and ₦100. The marginal revenue of the 4th unit (₦40) equals marginal cost.",
     {"₦60": (60, "gives a profit of ₦100"), "₦90": (90, "gives a profit of ₦100"), "₦100": (100, "gives a profit of ₦60")}, min(p for q, p in zip(range(1, 6), (100, 90, 80, 70, 60)) if q * (p - 40) == 120))
calc("hard", MO, "A cinema sells 200 tickets to adults at **₦3,000** and 300 to students at **₦1,500**. If it charged everyone ₦3,000, it would sell the same 200 adult tickets but only **50** student tickets. How much **more revenue** does price discrimination bring?", "₦300,000",
     "With two prices: 600,000 + 450,000 = ₦1,050,000. With one price: 250 × 3,000 = ₦750,000. Gain = **₦300,000**.",
     {"₦450,000": (450000, "is the revenue from students and ignores the 50 who would pay ₦3,000"), "₦1,050,000": (1050000, "is the total revenue with two prices"), "₦150,000": (150000, "is the revenue from the 50 students")}, 200 * 3000 + 300 * 1500 - 250 * 3000)
idea("hard", MO, "Is it true that a monopolist can **never make a loss**?", "No, its costs may be higher than the price buyers will pay",
     "If the **average cost** curve lies above the demand curve, no output is profitable.",
     {"Yes, because it can charge any price and still sell the same amount": "is wrong because buyers buy less at higher prices", "Yes, because the law guarantees it a profit": "is false", "No, because it is not allowed to choose its price": "is wrong because it is a price maker"}, "Page 316")
idea("hard", IM, "One of three cement companies **cuts its price**, and the other two quickly do the same. What does this show about an oligopoly?", "Firms must watch and react to their rivals",
     "Economists call this **interdependence**.",
     {"Firms are too small to affect each other": "describes perfect competition", "There is only one price maker, the government": "is false", "Each firm sells to only one buyer": "is false"}, "Page 309")
idea("hard", MO, "An airline charges **business travellers** more than holidaymakers for the same flight. Why does this raise its profit?", "Business demand is less elastic",
     "Business travellers must fly on certain **dates**, so a higher price does not turn many away.",
     {"Business travellers weigh more": "is not the reason", "Holidaymakers have less elastic demand": "is the reverse of the truth", "It costs more to fly business travellers": "is wrong because the flight is the same"}, "Page 311")
idea("hard", MO, "The government allows a **single company** to supply piped water to a city, but regulates its price. What is the best reason?", "One network of pipes is cheaper than several",
     "This is a **natural monopoly**. Regulation stops the company from overcharging.",
     {"Water has very many close substitutes": "is false, since water has none", "Several companies would charge no price": "is false", "One company never needs to be supervised": "is wrong because the government still regulates it"}, "Pages 310-311")
idea("hard", IM, "In which way is monopolistic competition **like** perfect competition, and in which way like monopoly?", "Many sellers and free entry, but some control over price",
     "The control over price comes from **product differences**.",
     {"One seller, but identical goods": "fits neither description", "Few sellers and blocked entry, but no control over price": "is false on all points", "Many sellers of identical goods, but one buyer": "is false on both points"}, "Pages 308-309")

paper.write(sys.argv[1])
