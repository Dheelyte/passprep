r"""SS3 Economic growth and development questions (Essential Economics, Chapter 46, pages 456-460).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss3-economic-growth-and-development.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Economic Growth and Development")
calc, idea = paper.calc, paper.idea

GD, PD = "Growth, development and their indicators", "Problems of developing countries"

# ======================= EASY =======================
idea("easy", GD, "A steady increase in a country's **output of goods and services** is called", "economic growth",
     "It is usually measured by the rise in **real GDP**.",
     {"economic development": "also includes better living conditions", "economic planning": "is setting targets for the economy", "economic recession": "is a fall in output"}, "Page 456")
idea("easy", GD, "Growth together with **better health, education and living conditions** for most people is", "economic development",
     "It is **wider** than growth.",
     {"economic growth": "is only a rise in output", "economic integration": "is the joining of markets", "economic stagnation": "is the absence of growth"}, "Page 456")
idea("easy", GD, "The Human Development Index (HDI) combines income, education and", "life expectancy",
     "It is published by the **United Nations Development Programme**.",
     {"land area": "is not part of the index", "rainfall": "is not part of the index", "military strength": "is not part of the index"}, "Pages 456-458")
idea("easy", PD, "Which is a common feature of a **developing** country?", "Low income per person",
     "**Savings** are low as a result.",
     {"Very high literacy": "is a feature of developed countries", "Advanced technology in all industries": "is a feature of developed countries", "A very low birth rate": "is a feature of developed countries"}, "Page 457")
idea("easy", PD, "Which of these is usually **high** in a developing country?", "Birth rate",
     "A fast-growing **population** then has to share a small income.",
     {"Income per person": "is usually low", "Literacy rate": "is usually lower than in developed countries", "Rate of saving": "is usually low"}, "Page 457")
idea("easy", PD, "Which of these **slows down** economic development?", "Political instability",
     "Investors avoid places where the future is **uncertain**.",
     {"Good roads": "help development", "Skilled workers": "help development", "Steady electricity": "helps development"}, "Page 459")
idea("easy", GD, "Which of these is a sign of a **high** standard of living?", "Clean water in most homes",
     "Good **sanitation** also reduces disease.",
     {"A high infant death rate": "is a sign of poor health care", "One doctor for 50,000 people": "is a sign of poor health care", "Few children in school": "is a sign of poor education"}, "Pages 456-458")
idea("easy", PD, "Roads, railways, power and water supply are together called", "infrastructure",
     "They **support** all other economic activities.",
     {"raw materials": "are used to make goods", "consumer goods": "are used by households", "invisible trade": "is trade in services"}, "Page 458")

# ======================= MEDIUM =======================
idea("medium", GD, "How can a country have **growth without development**?", "The extra income goes to a few rich people",
     "Most people's lives then **do not improve**.",
     {"Its output falls every year": "is not growth", "Everyone becomes healthier and better educated": "is development", "Its population becomes zero": "is false"}, "Page 456")
calc("medium", GD, "Real GDP rose from **₦80 trillion to ₦84 trillion** in a year. What was the rate of economic growth?", "5%",
     "$\\dfrac{4}{80} \\times 100 =$ **5%**.",
     {"4%": (4, "gives the rise in trillions of naira"), "4.8%": (F(4, 84) * 100, "divides by the new figure"), "105%": (105, "divides the new figure by the old one")}, F(4, 80) * 100, rounded=True)
idea("medium", GD, "Why is **real** GDP used to measure growth, not nominal GDP?", "It is not raised by higher prices alone",
     "Nominal GDP can rise even when a country **produces no more**.",
     {"It includes only the income of the government": "is false", "It is always larger than nominal GDP": "is false", "It counts imports instead of output": "is false"}, "Page 456")
idea("medium", PD, "Low income → low savings → low investment → low output → **low income**. What is this chain called?", "The vicious circle of poverty",
     "Each problem is both a cause and a **result** of the others.",
     {"The law of demand": "links price and quantity demanded", "The multiplier": "shows how extra spending raises income", "The circular flow of income": "shows payments between firms and households"}, "Pages 457-458")
idea("medium", PD, "In many developing countries, a small **modern** sector exists beside a large **traditional** one. Such an economy is", "a dual economy",
     "Lagos banks and **hoe farming** can be found in the same country.",
     {"a closed economy": "does not trade with other countries", "a market economy": "is run by private owners", "a planned economy": "is directed by the state"}, "Page 458")
idea("medium", PD, "How does **high population growth** slow the rise in income per person?", "Output must be shared among more people",
     "Income per person rises only if output grows **faster** than population.",
     {"More people always means less output": "is false, since workers also produce", "The government stops collecting taxes": "is false", "Land becomes larger as people increase": "is false"}, "Page 458")
idea("medium", PD, "Which measure would help to **break** low productivity in farming?", "Better seeds, tools and storage",
     "Farmers would produce more and **lose less** after harvest.",
     {"Smaller farms with no roads": "would make things worse", "A ban on training for farmers": "would make things worse", "Higher taxes on fertiliser": "would make things worse"}, "Pages 459-460")
idea("medium", GD, "Which set of figures best shows a country's level of **development**?", "Life expectancy, literacy and income per person",
     "They cover **health, education and income**.",
     {"Land area, rainfall and number of rivers": "describe geography", "Number of airports, flags and embassies": "do not show how people live", "Total population and number of states": "do not show how people live"}, "Page 456")
idea("medium", PD, "Why does **corruption** hold back development?", "Money for public projects ends in private pockets",
     "Roads, schools and hospitals are then **poorly built** or never built.",
     {"It gives every citizen an equal share": "is false", "It lowers the cost of public projects": "is wrong because it raises the cost", "It brings in more honest investors": "is wrong because it drives them away"}, "Page 459")
idea("medium", PD, "What is **capital flight**?", "Moving money out of a country to a safer place",
     "It leaves **less** for investment at home.",
     {"Buying new aircraft for a national airline": "misreads the words", "Moving the capital city to another place": "misreads the words", "Workers leaving the country for better jobs": "is brain drain"}, "Pages 457-459")
idea("medium", PD, "Which policy would best encourage **foreign investors** to build factories in a developing country?", "Stable laws and reliable power",
     "**Tax holidays** help too, but only where a firm can work well.",
     {"Sudden changes in tax rules": "drive investors away", "Seizure of foreign firms": "drives investors away", "Long delays at the ports": "drive investors away"}, "Pages 459-460")

# ======================= HARD =======================
calc("hard", GD, "Real national income grows by **6.6%** in a year when population grows by **2.5%**. By about what percentage does **real income per person** grow?", "4%",
     "$\\dfrac{1.066}{1.025} = 1.04$, a rise of **4%**.",
     {"9.1%": (F(91, 10), "adds the two rates"), "6.6%": (F(66, 10), "ignores the growth of population"), "2.6%": (F(66, 25), "divides one rate by the other")}, (F(1066, 1025) - 1) * 100, rounded=True)
idea("hard", GD, "Use the table.\n\n| Country | Income per person (dollars) | Life expectancy (years) | Adult literacy |\n|---|---|---|---|\n| P | 9,000 | 56 | 60% |\n| Q | 6,000 | 74 | 95% |\n\nWhich conclusion is **best supported**?", "P is richer, but Q has better human development",
     "Q does better on both **health and education**.",
     {"P is more developed in every way": "ignores life expectancy and literacy", "Q is richer and has better human development": "is wrong because P has the higher income", "Income decides how long people live": "is contradicted by the table"}, "Pages 374 and 456")
calc("hard", GD, "A country's real GDP is **₦50 trillion** and grows by **10%** a year. What will it be after **two years**?", "₦60.5 trillion",
     "50 × 1.1 × 1.1 = **₦60.5 trillion**.",
     {"₦60 trillion": (60, "adds 10% of the first figure twice"), "₦55 trillion": (55, "is the figure after one year"), "₦70 trillion": (70, "adds ₦10 trillion each year")}, 50 * F(11, 10) ** 2)
idea("hard", GD, "A country's GDP rises quickly because **forests are cut down** and sold. Why may this growth not be **sustainable**?", "It uses up resources that future citizens will need",
     "Sustainable development meets today's needs **without harming** those of the future.",
     {"Timber is not counted in GDP": "is false", "Forests grow back in a few days": "is false", "Exports always reduce national income": "is false"}, "Page 456")
idea("hard", PD, "A poor country receives a large foreign grant and spends it on **imported cars for officials**. Why does the vicious circle continue?", "The grant does not raise the country's power to produce",
     "**Machines, roads and training** would have raised output and incomes.",
     {"The grant must be repaid with high interest": "describes a loan", "Cars are recorded as exports": "is false", "The grant has increased savings too much": "is false"}, "Pages 458-459")
idea("hard", PD, "Prices of raw cocoa fall while those of tractors rise. How does this affect the development of a **cocoa exporter**?", "It must export more to buy the same machines",
     "This is a worsening of its **terms of trade**.",
     {"It can buy more machines with less cocoa": "is the opposite", "It no longer needs machines": "is false", "It earns more foreign exchange for each tonne": "is the opposite"}, "Pages 440 and 458")
idea("hard", GD, "Output rises **one per cent** a year while machines replace workers and **unemployment** climbs. Which statement is correct?", "There is growth, but development is doubtful",
     "Development should also bring **jobs** and a fairer sharing of income.",
     {"There is development but no growth": "is wrong because output is rising", "There is neither growth nor output": "is wrong because output is rising", "There must be full employment": "contradicts the question"}, "Page 456")

paper.write(sys.argv[1])
