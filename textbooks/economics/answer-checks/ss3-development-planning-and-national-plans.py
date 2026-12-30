r"""SS3 Development planning, national plans and the Asian Tigers questions (Essential Economics, Chapters 38, 47 and 50, pages 393-398, 461-463 and 481-486).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss3-development-planning-and-national-plans.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Economic Growth and Development")
calc, idea = paper.calc, paper.idea

DP, NP, AT = "Development planning", "National economic plans: MDGs, NEEDS and Vision 2020", "Lessons from the Asian Tigers and Japan"

# ======================= EASY =======================
idea("easy", DP, "A government's statement of **economic targets** for a number of years, and how to reach them, is a", "development plan",
     "Many of Nigeria's early plans covered about **five years**.",
     {"population census": "is a count of the people", "company prospectus": "invites the public to buy shares", "bill of lading": "is a shipping document"}, "Pages 461-463")
idea("easy", DP, "Nigeria's **First National Development Plan** began in", "1962",
     "It ran until **1968**.",
     {"1914": "is the year of amalgamation", "1986": "is when the Structural Adjustment Programme began", "2004": "is when NEEDS began"}, "Page 463")
idea("easy", NP, "How many **Millennium Development Goals** were there?", "Eight",
     "They were agreed after a United Nations meeting in **2000**.",
     {"Four": "is too few", "Seventeen": "is the number of Sustainable Development Goals", "Twenty": "is too many"}, "Page 481")
idea("easy", NP, "The first Millennium Development Goal was to", "end extreme poverty and hunger",
     "One target was to **halve** the share of very poor people by 2015.",
     {"explore the Moon": "was never one of the goals", "reduce world trade": "was never one of the goals", "build more armies": "was never one of the goals"}, "Pages 481-482")
idea("easy", NP, "In 2015, the MDGs were followed by the", "Sustainable Development Goals",
     "There are **17** of them, with 2030 as the target year.",
     {"Structural Adjustment Programme": "began in Nigeria in 1986", "Universal Basic Education scheme": "is a Nigerian programme", "Second National Development Plan": "covered 1970 to 1974"}, "Pages 481-482, updated")
idea("easy", AT, "Which of these is one of the four **Asian Tigers**?", "Singapore",
     "The others are **Hong Kong, South Korea and Taiwan**.",
     {"Nepal": "is not one of the four", "Afghanistan": "is not one of the four", "Mongolia": "is not one of the four"}, "Page 393")
idea("easy", AT, "The Asian Tigers grew fast mainly by making goods for", "export",
     "They sold clothes, electronics and **ships** to the whole world.",
     {"their own farmers only": "would have been too small a market", "museums": "is false", "barter with villages": "is false"}, "Pages 393-394")
idea("easy", NP, "**Vision 20:2020** aimed to place Nigeria among the world's twenty largest", "economies by 2020",
     "The target was **not reached**.",
     {"armies by 2020": "was not the aim", "countries by land area in 2020": "is impossible to plan", "football teams by 2020": "was not the aim"}, "Page 484")

# ======================= MEDIUM =======================
idea("medium", DP, "Why do developing countries make **development plans**?", "To use scarce resources for the most important needs",
     "Planning sets **priorities**.",
     {"To make all prices equal": "is not an aim", "To remove the need for any statistics": "is wrong because plans need statistics", "To stop private firms from working": "is not an aim"}, "Page 461")
idea("medium", DP, "Planning that covers **all the main sectors** of the economy is called", "comprehensive planning",
     "It sets targets for farming, industry, health, education **and more**.",
     {"partial planning": "covers only one part of the economy", "family planning": "is about the number of children", "manpower planning": "is about workers and skills"}, "Page 462")
idea("medium", DP, "How does a lack of **reliable statistics** harm development planning?", "Targets are based on guesses",
     "Planners may build **too many or too few** schools, for example.",
     {"Targets are always reached too early": "is false", "Private firms stop paying workers": "does not follow", "The country has no natural resources": "does not follow"}, "Page 462")
idea("medium", DP, "Which of these is an **internal** source of money for a development plan?", "Taxes paid by citizens and firms",
     "Local borrowing and **savings** are others.",
     {"Loans from the World Bank": "are external", "Grants from foreign governments": "are external", "Investment by overseas firms": "is external"}, "Page 462")
idea("medium", DP, "A new government **drops** the projects of the last one and starts its own. Which planning problem is this?", "Lack of continuity",
     "Much money is **wasted** on projects that are never finished.",
     {"Lack of natural resources": "is a different problem", "Too much foreign aid": "is a different problem", "Shortage of workers": "is a different problem"}, "Page 462")
idea("medium", NP, "NEEDS, begun in 2004, aimed at wealth creation, poverty reduction and", "creation of jobs",
     "The states had a matching programme called **SEEDS**.",
     {"control of the weather": "was not an aim", "closing of private firms": "is the opposite, since it relied on private firms", "an end to foreign trade": "was not an aim"}, "Pages 482-483")
idea("medium", NP, "NEEDS gave the **private sector** the role of", "main driver of growth",
     "The government was to provide good **conditions** for business.",
     {"owner of the Central Bank": "is false", "collector of all taxes": "is false", "planner of all prices": "is false"}, "Page 483")
idea("medium", AT, "Which policy helped the Asian Tigers to have **skilled workers**?", "Heavy spending on education",
     "They stressed good **basic schooling** and technical training.",
     {"A ban on foreign books": "is false", "Child labour in place of school": "is false", "Free imports of luxury goods": "has no link with skills"}, "Pages 393-394")
idea("medium", AT, "Japan and the Asian Tigers have few **mineral resources**. What does their success show?", "People and good policies matter more than minerals",
     "They **imported** raw materials and exported finished goods.",
     {"Countries without minerals cannot develop": "is the opposite", "Minerals must be exported in raw form": "does not follow", "Growth is possible only in cold climates": "is false"}, "Pages 394-396")
idea("medium", AT, "**High savings** helped the Asian Tigers because they", "provided money for investment",
     "Banks lent the savings to **firms** for factories and machines.",
     {"reduced the output of factories": "is false", "made goods more expensive to produce": "is false", "forced the banks to close": "is false"}, "Page 393")
idea("medium", AT, "In 1960, Japan's prime minister, Hayato Ikeda, began a plan to **double** the country's", "national income in ten years",
     "The target was reached **early**.",
     {"land area in ten years": "is impossible", "number of soldiers in ten years": "was not the plan", "imports of cars in ten years": "was not the plan"}, "Page 396")

# ======================= HARD =======================
calc("hard", NP, "A country wants to raise its GDP from **₦200 trillion to ₦242 trillion** in **two years**. What **equal yearly rate of growth** does it need?", "10%",
     "200 × 1.1 × 1.1 = 242, so the rate is **10%**.",
     {"21%": (21, "is the total growth over two years"), "10.5%": (F(105, 10), "halves the total growth and ignores compounding"), "42%": (42, "is the rise in trillions of naira")}, 10)
calc("hard", NP, "In 1990, **60%** of a country's people were very poor. The goal was to **halve** this share by 2015. In 2015, 54 million of its 150 million people were very poor. By how many **percentage points** did it miss the goal?", "6 percentage points",
     "54 ÷ 150 = 36%. The goal was 30%, so it missed by **6** percentage points.",
     {"24 percentage points": (24, "is the fall since 1990"), "30 percentage points": (30, "is the goal itself"), "36 percentage points": (36, "is the share in 2015")}, F(54, 150) * 100 - F(60, 2))
idea("hard", DP, "A plan expected oil to sell at **100 dollars** a barrel, but the price fell to 50. What should planners learn from this?", "Plans should not depend on one uncertain source of income",
     "More **tax** revenue from many industries makes plans safer.",
     {"Plans should use the highest price ever seen": "makes the same mistake again", "Plans should leave out all revenue": "is impossible", "Plans should be kept secret from the public": "does not deal with the problem"}, "Page 462")
idea("hard", DP, "What is the main **difference** between planning in a mixed economy and in a socialist economy?", "In a mixed economy, plans guide private firms rather than command them",
     "In a **command** economy, the state owns most firms and gives orders.",
     {"In a mixed economy, there is no government": "is false", "In a socialist economy, private firms make the plan": "is false", "In a socialist economy, plans have no targets": "is false"}, "Page 462")
idea("hard", AT, "South Korea protected some industries but **withdrew help** from firms that failed to export. Why did this work better than protection without conditions?", "Firms had to become efficient",
     "Selling abroad **tested** their quality and cost.",
     {"Firms could sell poor goods at home for ever": "is the weakness of protection without conditions", "Firms no longer needed any workers": "is false", "Firms paid no attention to foreign buyers": "is the opposite"}, "Pages 393-394")
idea("hard", AT, "Which plan for Nigeria follows the **experience of the Asian Tigers** most closely?", "Train workers and export factory goods",
     "They moved from **simple** goods, such as clothes, to electronics and cars.",
     {"Export only crude oil and raw cocoa": "is what the Tigers avoided", "Close the ports and stop all trade": "is the opposite", "Spend all revenue on imports": "leaves nothing for investment"}, "Pages 397-398")
idea("hard", NP, "Vision 20:2020 set a target of **60,000 megawatts** of electricity, but the country produced only a small part of this. Which lesson is most useful?", "Targets need money, projects and people to carry them out",
     "A plan without **implementation** is only a wish.",
     {"Targets should never be written down": "is false", "Electricity has no link with growth": "is false", "Large targets are always reached": "is contradicted by the facts"}, "Pages 484-485")

paper.write(sys.argv[1])
