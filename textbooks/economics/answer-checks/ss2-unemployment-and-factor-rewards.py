r"""SS2 Unemployment, rent, interest and profit questions (Essential Economics, Chapter 26, pages 266-273; JAMB syllabus).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss2-unemployment-and-factor-rewards.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Labour and Factor Rewards")
calc, idea = paper.calc, paper.idea

UN, RI = "Unemployment", "Rent, interest and profit"

# ======================= EASY =======================
idea("easy", UN, "People who are able and willing to work but **cannot find jobs** are", "unemployed",
     "They are part of the **labour force**.",
     {"retired": "have stopped working because of age", "self-employed": "work for themselves", "on strike": "have jobs but have stopped work for a time"}, "Page 266")
idea("easy", UN, "Farm workers with no work in the **dry season** suffer from", "seasonal unemployment",
     "Work returns when the **rains** begin.",
     {"cyclical unemployment": "is caused by a general fall in demand", "voluntary unemployment": "is a choice not to work", "structural unemployment": "is caused by lasting changes in industry"}, "Page 266")
idea("easy", UN, "A graduate who works only **two hours a day** but wants full-time work is", "underemployed",
     "The person's time and **skills** are not fully used.",
     {"fully employed": "is wrong because the person wants more work", "retired": "is wrong because the person still works", "voluntarily unemployed": "is wrong because the person has some work and wants more"}, "Page 266")
idea("easy", RI, "Mrs Bello lets out her shop for **₦400,000** a year. In economics, this payment is her", "rent",
     "She receives it for the use of **property** that she owns.",
     {"wage": "is a payment for labour", "interest": "is a payment for the use of money", "dividend": "is a payment to shareholders"}, "Page 240")
idea("easy", RI, "Money left for the owner after **all the costs** of a business have been paid is", "profit",
     "It can be **negative**. The owner then makes a loss.",
     {"revenue": "is all the money received from sales", "salary": "is a fixed payment to a worker", "principal": "is the sum of money borrowed"}, "Page 240")
calc("easy", RI, "Uche borrows **₦50,000** for one year at **12%** interest. How much **interest** will Uche pay?", "₦6,000",
     "12% of 50,000 = **₦6,000**.",
     {"₦56,000": (56000, "is the loan and the interest together"), "₦600": (600, "misplaces the decimal point"), "₦44,000": (44000, "subtracts the interest from the loan")}, 50000 * F(12, 100))
idea("easy", UN, "Which is an **effect** of high unemployment on a country?", "More crime and poverty",
     "Output is also **lost**, because people who could produce are idle.",
     {"A higher standard of living": "is the opposite of what happens", "More tax paid by workers": "is wrong because fewer people earn incomes", "Fewer dependants for each worker": "is the opposite of what happens"}, "Pages 267-268")
idea("easy", UN, "Which policy can **reduce** unemployment?", "Building new industries",
     "Skills **training** and help for small businesses also create jobs.",
     {"Closing down factories": "would put more people out of work", "Banning self-employment": "would put more people out of work", "Importing goods made cheaply at home": "would harm local jobs"}, "Page 268")

# ======================= MEDIUM =======================
calc("medium", UN, "A country has a labour force of **50 million**, of whom **42 million** have jobs. What is its **unemployment rate**?", "16%",
     "Unemployed = 8 million: $\\dfrac{8}{50} \\times 100 =$ **16%**.",
     {"19%": (F(8, 42) * 100, "divides by the number with jobs"), "84%": (84, "is the share of the labour force with jobs"), "8%": (8, "is the number unemployed in millions")}, F(8, 50) * 100, rounded=True)
idea("medium", UN, "Typists lose their jobs for good because **computers** have changed office work. This is", "structural unemployment",
     "When caused by new machines, it is also called **technological** unemployment.",
     {"seasonal unemployment": "comes and goes with the time of the year", "frictional unemployment": "is short and happens between jobs", "voluntary unemployment": "is a choice not to work"}, "Pages 266-267")
idea("medium", UN, "Amaka has left one job and will start another **next month**. For now, her unemployment is", "frictional",
     "It is **short-term** and exists even in a healthy economy.",
     {"cyclical": "is caused by a fall in total demand", "structural": "is caused by lasting changes in industry", "seasonal": "is caused by the time of the year"}, "Page 266")
idea("medium", UN, "In a recession, people buy less, and firms in **many industries** lay off workers. This is", "cyclical unemployment",
     "It is caused by a fall in **aggregate demand**.",
     {"frictional unemployment": "is short and happens between jobs", "seasonal unemployment": "affects only some trades at some times", "voluntary unemployment": "is a choice not to work"}, "Page 267")
idea("medium", UN, "Which policy is best for **structural** unemployment?", "Retraining workers in new skills",
     "The jobs lost will not return, so workers need **different skills**.",
     {"Waiting for the next season": "suits seasonal unemployment", "Raising the retirement age": "would keep more people in the labour force", "Giving the old industry more holidays": "does not help"}, "Page 268")
idea("medium", UN, "How can the **school system** help to reduce unemployment among young people?", "By teaching practical and business skills",
     "Young people can then find work or **employ themselves**.",
     {"By giving certificates without training": "does not give skills", "By closing technical colleges": "would reduce useful skills", "By making every student study the same subject": "would not match the needs of employers"}, "Pages 267-268")
idea("medium", UN, "Which is an **advantage** of self-employment?", "Freedom to choose one's working hours",
     "The owner also keeps the **profit**.",
     {"A fixed salary every month": "is an advantage of paid employment", "No risk of losing money": "is false, since the owner bears all the risk", "A pension paid by an employer": "is an advantage of paid employment"}, "Page 271")
idea("medium", RI, "In economics, **economic rent** is the", "payment to a factor above its supply price",
     "The **supply price** (transfer earnings) is the least that keeps the factor in its present use.",
     {"money paid each month for a house": "is commercial rent", "interest paid on a bank loan": "is the reward for capital", "tax paid on land by its owner": "is a payment to the government"}, "JAMB syllabus: Theory of distribution")
calc("medium", RI, "A singer earns **₦900,000** a month. The best other job open to the singer pays **₦250,000**. What is the singer's **economic rent**?", "₦650,000",
     "Economic rent = present earnings − transfer earnings = 900,000 − 250,000 = **₦650,000**.",
     {"₦250,000": (250000, "is the transfer earnings"), "₦1,150,000": (1150000, "adds the two amounts"), "₦900,000": (900000, "is the whole of the earnings")}, 900000 - 250000)
idea("medium", RI, "According to **liquidity preference** theory, the rate of interest depends on", "the demand for and supply of money",
     "The theory was developed by J. M. **Keynes**.",
     {"the quantity of land and labour": "does not enter the theory", "the number of banks in a town": "is not what the theory says", "the profits made by farmers": "is not what the theory says"}, "JAMB syllabus: Theory of distribution")
idea("medium", RI, "Which of these is **not** a reason for paying interest?", "Lenders own the borrower's business",
     "A lender is a **creditor**, not an owner.",
     {"Lenders give up the use of their money": "is a good reason for interest", "Lenders face the risk of not being repaid": "is a good reason for interest", "Prices may rise before the loan is repaid": "is a good reason for interest"}, "JAMB syllabus: Theory of distribution")

# ======================= HARD =======================
calc("hard", UN, "A country has 80 million people of working age. **60%** are in the labour force, and **12%** of the labour force are unemployed. How many people are **employed**?", "42.24 million",
     "Labour force = 48 million. Employed = 88% of 48 = **42.24 million**.",
     {"5.76 million": (F(576, 100), "is the number unemployed"), "48 million": (48, "is the whole labour force"), "38.4 million": (F(384, 10), "takes 12% of the whole population of working age from the labour force")}, 80 * F(60, 100) * F(88, 100))
idea("hard", UN, "After a year of searching, many jobless people **stop looking** for work. What happens to the official unemployment rate, if nothing else changes?", "It falls, although no jobs were created",
     "People who are not seeking work are **not counted** in the labour force.",
     {"It rises, because more people are idle": "is wrong because they leave the count of the unemployed", "It stays the same, because nobody was employed": "ignores the change in the labour force", "It becomes zero, because nobody is looking": "is wrong because others are still looking"}, "Page 266")
idea("hard", RI, "The supply of a certain piece of land is **perfectly inelastic**, and it has only one use. Its whole earnings are therefore", "economic rent",
     "It has no other use, so its **transfer earnings** are zero.",
     {"transfer earnings": "is wrong because the land has no other use", "interest": "is the reward for capital", "wages of management": "is a reward for labour"}, "JAMB syllabus: Theory of distribution")
calc("hard", RI, "A saver earns **14%** interest a year while prices rise by **18%**. What is the approximate **real** rate of interest?", "−4%",
     "Real rate = 14 − 18 = **−4%**. The saver's money buys less at the end of the year.",
     {"4%": (4, "takes the rates in the wrong order"), "32%": (32, "adds the two rates"), "14%": (14, "is the money (nominal) rate")}, 14 - 18)
idea("hard", RI, "Why may profit be **negative**, while wages, rent and interest are not?", "Profit is what is left after the others are paid",
     "The entrepreneur is a **residual** claimant and bears any loss.",
     {"Profit is fixed by contract before work starts": "is true of wages, rent and interest", "Profit is paid first, before wages and rent": "is false, since it comes last", "Profit is a gift from the government": "is false"}, "JAMB syllabus: Theory of distribution")
idea("hard", UN, "The government spends more on **road building** during a recession. How does this reduce unemployment beyond the road workers themselves?", "The workers spend their pay, creating jobs in other trades",
     "This is the **multiplier** effect.",
     {"The roads replace the need for other kinds of work": "is false", "The workers leave the labour force when paid": "is false", "The spending causes other firms to close down": "is not the usual effect in a recession"}, "Page 268")
idea("hard", UN, "Which statement about **full employment** is correct?", "Some people will still be between jobs",
     "**Frictional** unemployment exists even when there are enough jobs.",
     {"Not a single person is without a job": "is wrong because of people changing jobs", "Everyone in the population is working": "is wrong because children and the aged do not work", "All workers earn the same wage": "has nothing to do with full employment"}, "Page 266")

paper.write(sys.argv[1])
