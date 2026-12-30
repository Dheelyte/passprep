r"""SS2 Consumer behaviour questions (Essential Economics, Chapter 27, pages 274-282).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss2-consumer-behaviour.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Consumer Behaviour")
calc, idea = paper.calc, paper.idea

UT, EQ, SU, IN = "Utility and diminishing marginal utility", "Consumer equilibrium", "Consumer surplus", "Indifference curves and budget lines"

# ======================= EASY =======================
idea("easy", UT, "The **satisfaction** a person gets from using a good is called", "utility",
     "The same good may give **different** satisfaction to different people.",
     {"demand": "is willingness and ability to buy", "value added": "is the increase in worth during production", "revenue": "is money earned from sales"}, "Page 274")
idea("easy", UT, "The extra satisfaction from **one more unit** of a good is", "marginal utility",
     "It is the **change** in total utility.",
     {"total utility": "is the satisfaction from all the units", "average utility": "is total utility divided by the number of units", "place utility": "comes from moving goods to where they are wanted"}, "Page 275")
idea("easy", UT, "A thirsty man enjoys the first cup of water most, the second less and the third **even less**. This shows", "diminishing marginal utility",
     "Each extra cup adds **less** satisfaction than the one before.",
     {"increasing returns to scale": "is about production", "the law of supply": "is about sellers", "consumer surplus": "is the gain from paying less than one would be willing to pay"}, "Page 276")
calc("easy", UT, "Total utility from 3 oranges is **24** and from 4 oranges is **29**. What is the marginal utility of the **fourth** orange?", "5",
     "29 − 24 = **5**.",
     {"53": (53, "adds the two totals"), "7.25": (F(29, 4), "is the average utility of four oranges"), "8": (8, "is the average utility of three oranges")}, 29 - 24)
idea("easy", UT, "Total utility is **highest** when marginal utility is", "zero",
     "This is called the point of **saturation**.",
     {"at its highest": "is wrong because total utility is still rising then", "rising": "is wrong because total utility is still rising then", "negative": "is wrong because total utility is already falling then"}, "Page 276")
idea("easy", SU, "Tolu was willing to pay ₦500 for a pen but bought it for ₦350. The **₦150** difference is her", "consumer surplus",
     "It is the gain from paying **less** than one is willing to pay.",
     {"producer surplus": "is the gain of the seller", "marginal cost": "is the cost of one more unit", "budget deficit": "is spending more than one's income"}, "Page 278")
idea("easy", IN, "A curve showing combinations of two goods that give a consumer **the same satisfaction** is", "an indifference curve",
     "The consumer does not mind **which** combination on it is chosen.",
     {"a demand curve": "shows how much is bought at each price", "a production possibility curve": "shows what a country can produce", "a supply curve": "shows how much is offered at each price"}, "Page 279")
idea("easy", UT, "Moving yams from Benue to Lagos, where they are more useful, creates", "place utility",
     "**Transport** adds to the usefulness of goods.",
     {"form utility": "comes from changing raw material into a finished good", "time utility": "comes from storing goods until they are needed", "negative utility": "is dissatisfaction"}, "Page 274")

# ======================= MEDIUM =======================
idea("medium", EQ, "A consumer of a **single** good is in equilibrium when", "marginal utility equals price",
     "If marginal utility is **above** the price, it is worth buying more.",
     {"marginal utility is zero": "is true only if the good is free", "total utility equals income": "is not the condition", "average utility is highest": "is not the condition"}, "Page 278")
idea("medium", EQ, "A consumer of goods X and Y gets the most satisfaction when", "$\\dfrac{MU_X}{P_X} = \\dfrac{MU_Y}{P_Y}$",
     "The last naira spent on each good then gives the **same** satisfaction.",
     {"$MU_X = MU_Y$ in every case": "ignores the prices of the goods", "$P_X = P_Y$": "is about prices only", "$MU_X \\times P_X = MU_Y \\times P_Y$": "multiplies by the prices instead of dividing"}, "Page 278")
calc("medium", UT, "The marginal utilities of the first five biscuits are **12, 9, 6, 3 and 0**. What is the **total utility** of the first **three** biscuits?", "27",
     "12 + 9 + 6 = **27**.",
     {"30": (30, "is the total utility of all five"), "6": (6, "is the marginal utility of the third biscuit"), "9": (9, "is the average utility of the first three")}, 12 + 9 + 6)
calc("medium", UT, "Use the table.\n\n| Cups of tea | 1 | 2 | 3 | 4 | 5 | 6 |\n|---|---|---|---|---|---|---|\n| Total utility | 10 | 18 | 24 | 27 | 27 | 24 |\n\nWhat is the **marginal utility** of the **sixth** cup?", "−3",
     "24 − 27 = **−3**: the sixth cup reduces satisfaction.",
     {"0": (0, "is the marginal utility of the fifth cup"), "3": (3, "leaves out the minus sign"), "4": (4, "is the average utility of six cups")}, 24 - 27)
calc("medium", EQ, "The marginal utility of a mango, in naira, falls as more are eaten.\n\n| Mango | 1 | 2 | 3 | 4 | 5 |\n|---|---|---|---|---|---|\n| Marginal utility (₦) | 200 | 160 | 120 | 80 | 40 |\n\nIf a mango costs **₦80**, how many should the consumer buy?", "4",
     "The consumer buys until marginal utility equals price: the **fourth** mango is worth ₦80.",
     {"3": (3, "stops while a mango is still worth its price"), "5": (5, "buys a mango worth only ₦40"), "2": (2, "stops too early")}, sum(1 for m in (200, 160, 120, 80, 40) if m >= 80))
idea("medium", EQ, "$\\dfrac{MU}{P}$ is **10** for bread and **6** for eggs. To gain more satisfaction from the same money, the consumer should buy", "more bread and fewer eggs",
     "A naira spent on **bread** gives more satisfaction. As more bread is bought, its marginal utility falls.",
     {"more eggs and less bread": "moves money to where it gives less satisfaction", "less of both goods": "leaves money unspent", "the same quantities as before": "is right only when the two ratios are equal"}, "Page 278")
calc("medium", SU, "A buyer would pay **₦300** for the first shirt, **₦250** for the second and **₦180** for the third. The price is **₦180** each, and three are bought. What is the **consumer surplus**?", "₦190",
     "120 + 70 + 0 = **₦190**.",
     {"₦730": (730, "is the total the buyer would have been willing to pay"), "₦540": (540, "is the amount actually paid"), "₦120": (120, "is the surplus on the first shirt only")}, (300 - 180) + (250 - 180) + (180 - 180))
idea("medium", IN, "Which is a property of **indifference curves**?", "Two of them can never cross",
     "Crossing would mean that one combination gives **two different** levels of satisfaction.",
     {"They slope upwards from left to right": "is false. They slope downwards", "They are all straight lines": "is false. They are usually curved inwards towards the origin", "Lower curves show greater satisfaction": "is false. Higher curves do"}, "Page 279")
idea("medium", IN, "A **budget line** shows", "the combinations of two goods a consumer can just afford",
     "It depends on the consumer's **income** and the prices of the goods.",
     {"the goods that give the consumer equal satisfaction": "is what an indifference curve shows", "the amount of tax that the consumer has to pay": "is not what it shows", "the quantity of goods supplied at each price": "is what a supply curve shows"}, "JAMB syllabus: Theory of consumer behaviour")
idea("medium", UT, "How does diminishing marginal utility explain the **law of demand**?", "Extra units are worth less, so people buy more only if the price falls",
     "This is why the demand curve slopes **downwards**.",
     {"Extra units are worth more, so people pay a higher price for them": "is the opposite of the law", "All units are worth the same, so price does not matter to buyers": "ignores the law", "Extra units cost more to make, so sellers raise the price": "is about supply"}, "Page 278")
calc("medium", IN, "A student has **₦3,000** to spend on pens at **₦150** and books at **₦500**. If only **pens** are bought, how many can the student afford?", "20",
     "3,000 ÷ 150 = **20**. This is where the budget line meets the pen axis.",
     {"6": (6, "is the number of books that could be bought"), "10": (10, "spends only half of the money"), "26": (26, "adds 20 pens and 6 books, which cannot both be afforded")}, F(3000, 150))

# ======================= HARD =======================
calc("hard", EQ, "The table shows marginal utilities. Each orange and each mango costs **₦100**, and the consumer has **₦500**.\n\n| Unit | 1 | 2 | 3 | 4 |\n|---|---|---|---|---|\n| MU of oranges | 50 | 40 | 30 | 20 |\n| MU of mangoes | 40 | 30 | 20 | 10 |\n\nHow many **oranges** should be bought to get the most satisfaction?", "3",
     "3 oranges and 2 mangoes cost ₦500, and the last of each gives **30**.",
     {"2": (2, "leaves the third mango (20) in place of a third orange (30)"), "4": (4, "buys a fourth orange (20) in place of a second mango (30)"), "5": (5, "spends everything on oranges, of which only four are listed")}, max(range(1, 5), key=lambda n: sum([50, 40, 30, 20][:n]) + sum([40, 30, 20, 10][:5 - n])))
calc("hard", EQ, "The marginal utility of rice is **60** and its price is **₦300**. If the price of beans is **₦200**, what must the marginal utility of **beans** be for the consumer to be in equilibrium?", "40",
     "$\\dfrac{60}{300} = \\dfrac{MU}{200}$, so MU = **40**.",
     {"60": (60, "makes the marginal utilities equal and ignores the prices"), "90": (90, "divides by the price of beans and multiplies by that of rice"), "1,000": (1000, "multiplies the two prices and divides by 60")}, F(60, 300) * 200)
calc("hard", UT, "The total utility from $q$ units is $U = 20q - 2q^2$. What is the **marginal utility of the third unit**?", "10",
     "U(3) = 60 − 18 = 42 and U(2) = 40 − 8 = 32. Marginal utility = **10**.",
     {"42": (42, "is the total utility of three units"), "14": (14, "is the average utility of three units"), "32": (32, "is the total utility of two units")}, (20 * 3 - 2 * 9) - (20 * 2 - 2 * 4))
idea("hard", UT, "Water is essential to life but cheap, while diamonds are not essential but **very dear**. Which idea explains this?", "Price depends on marginal utility, and water is plentiful",
     "One more cup of water adds **little**, but one more diamond adds a lot because diamonds are scarce.",
     {"Price depends on total utility, and diamonds give more of it": "is false, since water has the greater total utility", "Water has no utility at all to the people who use it": "is false", "Diamonds are cheaper to find than water is": "is false"}, "Pages 275-278")
idea("hard", IN, "A consumer's income **doubles** while prices stay the same. What happens to the budget line?", "It moves outwards, parallel to the old one",
     "Twice as much of **either** good can now be bought, and the slope depends only on prices.",
     {"It moves inwards, parallel to the old one": "is the effect of a fall in income", "It turns about one end and becomes steeper": "is the effect of a change in one price", "It stays where it was": "ignores the change in income"}, "JAMB syllabus: Theory of consumer behaviour")
idea("hard", IN, "On a diagram, a consumer is in **equilibrium** where the budget line", "just touches the highest indifference curve it can reach",
     "At this point the two have the **same slope**.",
     {"crosses the lowest indifference curve on the diagram": "leaves room to reach a higher curve", "meets the vertical axis of the diagram": "means that only one good is bought", "is furthest from every indifference curve": "is not a point of equilibrium"}, "JAMB syllabus: Theory of consumer behaviour")
idea("hard", SU, "The price of sachet water **falls**. What happens to the consumer surplus of people who buy it?", "It increases",
     "The gap between what they would pay and what they **do** pay becomes wider.",
     {"It decreases": "is the effect of a rise in price", "It becomes zero": "would need a price equal to what each buyer is willing to pay", "It does not change": "ignores the lower price"}, "Page 278")

paper.write(sys.argv[1])
