r"""SS2 Markets, perfect competition and break-even questions (Essential Economics, Chapter 29, pages 306-315; JAMB syllabus).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss2-perfect-competition-and-break-even.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Market Structures")
calc, idea = paper.calc, paper.idea

MT, PF, BE = "Markets and their types", "Perfect competition", "Break-even and shut-down points"

# ======================= EASY =======================
idea("easy", MT, "In economics, a **market** is", "any arrangement that brings buyers and sellers together",
     "It may be a place, a **phone call** or a website.",
     {"only a building with stalls and shops": "is too narrow, since goods can be sold online", "a place where only food is sold": "is too narrow", "a meeting of company directors": "is not a market"}, "Page 306")
idea("easy", MT, "The market in which **naira is exchanged for dollars** is the", "foreign exchange market",
     "Importers and travellers use it to get **foreign currency**.",
     {"labour market": "is for the services of workers", "capital market": "is for long-term funds", "commodity market": "is for goods such as cocoa"}, "Page 306")
idea("easy", PF, "A market with **very many buyers and sellers** of an identical good is", "perfectly competitive",
     "No single buyer or seller can **influence the price**.",
     {"a monopoly": "has only one seller", "a duopoly": "has two sellers", "an oligopoly": "has a few sellers"}, "Page 307")
idea("easy", PF, "Goods that are **exactly alike** are described as", "homogeneous",
     "Buyers have no reason to prefer one **seller** to another.",
     {"differentiated": "means made to look or be different", "perishable": "means that they spoil quickly", "complementary": "means that they are used together"}, "Page 307")
idea("easy", PF, "A firm in perfect competition is a **price taker**. This means that it", "accepts the market price",
     "If it charged more, it would sell **nothing**.",
     {"fixes any price it likes": "describes a price maker", "buys at the lowest price": "is not what the term means", "gives discounts to all buyers": "is not what the term means"}, "Pages 307 and 312")
idea("easy", MT, "Workers and employers meet in the", "labour market",
     "**Wages** are the price in this market.",
     {"money market": "is for short-term loans", "goods market": "is for goods and services", "stock market": "is for shares"}, "Page 306")
idea("easy", PF, "Firms can start or leave the business without barriers. This feature is called", "free entry and exit",
     "It keeps **long-run profits** at the normal level.",
     {"price discrimination": "is charging different prices for the same good", "product differentiation": "is making goods look or be different", "perfect knowledge": "means that everyone knows prices and quality"}, "Page 307")
idea("easy", BE, "A firm **breaks even** when", "total revenue equals total cost",
     "It then earns only **normal profit**.",
     {"total revenue is greater than total cost": "gives supernormal profit", "total cost is greater than total revenue": "gives a loss", "it sells its last item": "has nothing to do with cost"}, "JAMB syllabus: Theory of market structures")

# ======================= MEDIUM =======================
idea("medium", PF, "The demand curve facing a **single firm** in perfect competition is", "horizontal",
     "Demand is **perfectly elastic** at the market price.",
     {"vertical": "shows perfectly inelastic demand", "sloping downwards": "is true of the whole market and of a monopolist", "sloping upwards": "shows exceptional demand"}, "Pages 309 and 314")
idea("medium", PF, "For a firm in perfect competition, which of these are **equal** at every output?", "Price, average revenue and marginal revenue",
     "Each extra unit sold adds exactly the **market price** to revenue.",
     {"Price, average cost and marginal cost": "are equal only in long-run equilibrium", "Total revenue, total cost and profit": "are not equal in general", "Fixed cost, variable cost and total cost": "are not equal in general"}, "Pages 309 and 314")
idea("medium", PF, "Firms in a perfectly competitive industry are making **supernormal profits**. What will happen in the long run?", "New firms enter and the price falls",
     "Entry goes on until only **normal profit** is left.",
     {"Existing firms leave and the price rises": "happens when firms are making losses", "The government closes the industry": "is false", "Profits rise without limit": "is prevented by new firms entering"}, "Pages 314-315")
idea("medium", PF, "In the **long run**, a firm in perfect competition earns", "normal profit only",
     "At that point, P = MC = MR = **AC**.",
     {"supernormal profit": "is possible only in the short run", "a loss every year": "would make it leave the industry", "no revenue at all": "is false"}, "Page 315")
idea("medium", PF, "Which market comes **closest** to perfect competition?", "Many farmers selling the same grade of maize",
     "The good is alike, and no single farmer can change the **price**.",
     {"A single firm supplying electricity": "is a monopoly", "Four companies selling phone services": "is an oligopoly", "Hair salons with different styles and names": "is monopolistic competition"}, "Pages 307-309")
idea("medium", PF, "What does **perfect knowledge** mean in a perfect market?", "Buyers and sellers know all the prices",
     "Nobody would then pay **more** than the market price.",
     {"Everyone has been to university": "is not what the term means", "Firms keep their methods secret": "is the opposite", "Only sellers know the true price": "is the opposite of perfect knowledge"}, "Page 308")
calc("medium", BE, "A trader pays **₦24,000** rent for a stall and buys bags at **₦500** to sell at **₦800**. How many bags must be sold to **break even**?", "80",
     "Each bag gives ₦300 towards the rent: 24,000 ÷ 300 = **80**.",
     {"30": (30, "divides the rent by the selling price"), "48": (48, "divides the rent by the cost price"), "18": (F(24000, 1300), "adds the cost and selling prices")}, F(24000, 800 - 500), rounded=True)
idea("medium", BE, "The **shut-down point** of a firm in the short run is where price equals the lowest", "average variable cost",
     "Below it, the firm loses **less** by producing nothing.",
     {"average total cost": "is the break-even point", "average fixed cost": "does not decide whether to produce", "total cost": "is not compared with price"}, "JAMB syllabus: Theory of market structures")
idea("medium", BE, "The **break-even point** of a firm in perfect competition is at the lowest point of its", "average total cost curve",
     "Price then **just covers** all costs, including normal profit.",
     {"average variable cost curve": "is the shut-down point", "marginal cost curve": "comes at a smaller output", "average fixed cost curve": "has no lowest point, since it keeps falling"}, "JAMB syllabus: Theory of market structures")
idea("medium", PF, "How does perfect competition **benefit consumers**?", "They pay low prices",
     "Rivalry pushes price down to the lowest **average cost** in the long run.",
     {"They have a choice of many brands": "is a benefit of monopolistic competition, since goods here are alike", "They can buy only from one firm": "describes a monopoly", "They receive goods free of charge": "is false"}, "Page 307")
idea("medium", MT, "Which of these is a feature of an **imperfect** market?", "Goods differ from seller to seller",
     "Sellers then have some **power over price**.",
     {"There is one price in all parts of the market": "is a feature of a perfect market", "All buyers and sellers have full information": "is a feature of a perfect market", "There are no costs of transport": "is a feature of a perfect market"}, "Page 308")

# ======================= HARD =======================
calc("hard", BE, "A firm in perfect competition has these costs.\n\n| Output | 1 | 2 | 3 | 4 | 5 |\n|---|---|---|---|---|---|\n| Average variable cost (₦) | 30 | 26 | 24 | 25 | 28 |\n| Average total cost (₦) | 70 | 46 | 38 | 35 | 36 |\n\nBelow what **price** should it stop producing in the short run?", "₦24",
     "The lowest average variable cost is **₦24**, at an output of 3.",
     {"₦35": (35, "is the lowest average total cost, the break-even price"), "₦30": (30, "is the average variable cost of the first unit"), "₦28": (28, "is the average variable cost of 5 units")}, min(30, 26, 24, 25, 28))
calc("hard", PF, "The market price is **₦40**. A firm's marginal costs are:\n\n| Unit | 1 | 2 | 3 | 4 | 5 | 6 |\n|---|---|---|---|---|---|---|\n| Marginal cost (₦) | 35 | 25 | 20 | 30 | 40 | 55 |\n\nHow many units should it make to get the **most profit**?", "5",
     "It should produce up to the unit whose rising marginal cost **equals** the price: the fifth.",
     {"3": (3, "is where marginal cost is lowest"), "4": (4, "stops before marginal cost reaches the price"), "6": (6, "makes a unit that costs more than it brings in")}, sum(1 for m in (35, 25, 20, 30, 40, 55) if m <= 40))
calc("hard", PF, "A firm in perfect competition sells 500 units at **₦60**. Its average total cost is **₦52**, of which **₦20** is average fixed cost. What is its **total variable cost**?", "₦16,000",
     "Average variable cost = 52 − 20 = ₦32, and 32 × 500 = **₦16,000**.",
     {"₦26,000": (26000, "is the total cost"), "₦10,000": (10000, "is the total fixed cost"), "₦4,000": (4000, "is the profit")}, (52 - 20) * 500)
calc("hard", BE, "At a price of **₦30** a firm sells 100 units. Its total variable cost is **₦2,400** and its fixed cost is **₦1,000**. How much does the firm lose by **producing** in the short run?", "₦400",
     "Revenue = ₦3,000, cost = ₦3,400: a loss of **₦400**. Closing would lose the ₦1,000 fixed cost, so it should go on producing.",
     {"₦1,000": (1000, "is the loss if it closes"), "₦600": (600, "is the amount by which revenue exceeds variable cost"), "₦3,400": (3400, "is the total cost")}, 2400 + 1000 - 30 * 100)
idea("hard", PF, "Demand for beans **falls** in a perfectly competitive market that was in long-run equilibrium. What happens to the number of farmers in the long run?", "It falls, because some farmers make losses and leave",
     "As they leave, supply falls and the price rises until **normal profit** returns.",
     {"It rises, because the lower price attracts new farmers": "is wrong because a lower price brings losses", "It stays the same, because entry is not allowed": "is wrong because entry and exit are free", "It falls to zero, because nobody can sell beans": "is wrong because some demand remains"}, "Pages 307 and 315")
idea("hard", PF, "Why does a firm in perfect competition **not advertise** its own product?", "Its goods are the same as everyone else's",
     "It can already sell all it wants at the **market price**, so advertising only adds to cost.",
     {"The law forbids it to advertise": "is false", "It wants buyers to go to other firms": "is false", "It has no goods to sell": "is false"}, "Pages 307-308")
idea("hard", MT, "The same phone costs **₦80,000 in one shop and ₦95,000** in another across the road. Which condition of a perfect market is most likely missing?", "Perfect knowledge",
     "Some buyers do not **know** about the cheaper shop.",
     {"A large number of buyers": "would not by itself explain two prices for the same phone", "An identical product": "is present, since the phone is the same", "Easy transport between the shops": "is present, since the shops are close together"}, "Pages 307-308")

paper.write(sys.argv[1])
