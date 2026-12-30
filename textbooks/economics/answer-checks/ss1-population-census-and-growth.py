r"""SS1 Population census and growth questions (Essential Economics, Chapter 11, pages 123-131 and 142-144).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss1-population-census-and-growth.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Population")
calc, idea = paper.calc, paper.idea

CE, GR = "Population census", "Population size and growth"

# ======================= EASY =======================
idea("easy", CE, "The official **counting of all the people** in a country at a given time is a", "population census",
     "It also collects facts such as **age, sex and occupation**.",
     {"population density": "is the number of people per square kilometre", "market survey": "collects facts about buyers and goods", "general election": "is held to choose leaders"}, "Page 123")
idea("easy", CE, "A population census is **usually** held every", "10 years",
     "Regular counts make it possible to work out the **rate of growth**.",
     {"2 years": "would be far too costly", "5 years": "is more often than most countries manage", "50 years": "is too long, since the figures would be out of date"}, "Page 123")
idea("easy", GR, "The number of live births per 1,000 people in a year is the", "birth rate",
     "It is also called the **natality** rate.",
     {"death rate": "is the number of deaths per 1,000 people in a year", "growth rate": "takes births, deaths and migration into account", "dependency ratio": "compares dependants with workers"}, "Page 126")
idea("easy", GR, "The movement of people **out of** their own country to live in another is", "emigration",
     "Emigration **reduces** a country's population.",
     {"immigration": "is movement into a country", "urbanisation": "is the growth of towns and cities", "importation": "is the bringing in of goods"}, "Page 127")
idea("easy", GR, "The movement of people from **villages to towns** is called", "rural-urban migration",
     "Many young people move to look for **jobs** and better amenities.",
     {"urban-rural migration": "is movement from towns to villages", "international migration": "is movement from one country to another", "seasonal migration": "is movement at certain times of the year"}, "Page 127")
idea("easy", GR, "The number of people living in each **square kilometre** of land is the", "population density",
     "Population density = total population ÷ **land area**.",
     {"population census": "is the counting of the people", "birth rate": "is the number of births per 1,000 people", "optimum population": "is the size that gives the highest output per head"}, "Page 130")
idea("easy", GR, "Which three things **directly** change the size of a country's population?", "Births, deaths and migration",
     "Births and immigration **add** people. Deaths and emigration take them away.",
     {"Prices, incomes and taxes": "affect the economy but do not directly change the number of people", "Land, labour and capital": "are factors of production", "Imports, exports and savings": "are part of trade and finance"}, "Page 126")
idea("easy", CE, "Which is a **use** of census figures?", "Planning schools and hospitals",
     "The government must know **how many** people live in each place.",
     {"Fixing the daily price of crude oil": "is decided by the world market", "Forecasting the weather": "is the work of meteorologists", "Printing more banknotes": "is the work of the Central Bank"}, "Pages 124-125")

# ======================= MEDIUM =======================
idea("medium", CE, "A census that counts **only the people present** in a place on census day is called", "de facto",
     "*De facto* means \"**in fact**\": people are counted where they are found.",
     {"de jure": "counts people by their usual place of residence, present or not", "ad hoc": "means made for one special purpose", "ex officio": "means by virtue of one's office"}, "Page 124")
idea("medium", CE, "In a **de jure** census, a trader who is travelling on census day is", "counted at the usual home",
     "People are counted by **permanent residence**, even if they are away.",
     {"counted in the town being visited": "is what happens in a de facto census", "left out of the count completely": "would make the count wrong", "counted twice, at home and away": "would make the count wrong"}, "Page 124")
idea("medium", CE, "Which is a **problem** of taking a census in Nigeria?", "Some areas are hard to reach",
     "Lack of money, few trained **enumerators** and false figures are also problems.",
     {"There are too few people to count": "is false", "People have no homes or families": "is false", "The law does not allow a census": "is false"}, "Page 125")
idea("medium", CE, "Why may some communities **inflate** their census figures?", "To get more revenue and seats in parliament",
     "Money and **political seats** are partly shared according to population.",
     {"To pay more tax to the government": "is wrong because nobody wants to pay more", "To make the census cheaper to run": "is wrong because it does not cut the cost", "To help enumerators finish early": "is not a reason"}, "Page 125")
calc("medium", GR, "A state has **6,000,000** people and a land area of **40,000 km²**. What is its population density?", "150 people per square kilometre",
     "$\\dfrac{6\\,000\\,000}{40\\,000} =$ **150**.",
     {"15 people per square kilometre": (15, "has one zero too few"), "240 people per square kilometre": (240, "multiplies 6 by 40 instead of dividing"), "1,500 people per square kilometre": (1500, "has one zero too many")}, F(6000000, 40000))
calc("medium", GR, "In a year, a country has 900,000 births, 400,000 deaths, 60,000 immigrants and 110,000 emigrants. By how much does its population **grow**?", "450,000",
     "Natural increase = 500,000. Net migration = 60,000 − 110,000 = −50,000. Growth = **450,000**.",
     {"500,000": (900000 - 400000, "ignores migration"), "550,000": (900000 - 400000 + 110000 - 60000, "adds the emigrants and subtracts the immigrants"), "960,000": (900000 + 60000, "leaves out deaths and emigrants")}, 900000 - 400000 + 60000 - 110000)
calc("medium", GR, "A country's birth rate is **38 per 1,000** and its death rate is **13 per 1,000**. What is its rate of **natural increase**?", "2.5%",
     "38 − 13 = 25 per 1,000, which is **2.5%**.",
     {"25%": (25, "forgets that the rates are per 1,000, not per 100"), "5.1%": (F(38 + 13, 10), "adds the two rates"), "3.8%": (F(38, 10), "is the birth rate only")}, F(38 - 13, 10))
idea("medium", GR, "Better **medical services** usually raise the rate of population growth because they", "reduce the death rate",
     "Fewer children die, and people live **longer**.",
     {"increase emigration": "is wrong because health care does not push people away", "reduce the birth rate at once": "is wrong because birth rates fall slowly, if at all", "reduce the supply of food": "is false"}, "Pages 126 and 129")
idea("medium", GR, "Which is an **effect** of rural-urban migration on the **villages** people leave?", "Fewer young people to work on farms",
     "Food **production** may fall as able-bodied youths leave.",
     {"Overcrowded housing": "is a problem of the towns", "Traffic jams": "are a problem of the towns", "More pressure on city hospitals": "is a problem of the towns"}, "Page 128")
idea("medium", GR, "Which policy would best **reduce** rural-urban migration?", "Providing jobs and amenities in rural areas",
     "People move mainly because villages lack **work, water, power and good schools**.",
     {"Building more houses in the cities only": "would attract more people to the cities", "Closing down rural schools and clinics": "would push more people out", "Paying lower prices to farmers": "would make rural life harder"}, "Page 128")
idea("medium", GR, "Which is an **advantage** of a large population?", "A large market for goods",
     "It also provides a large **labour force**.",
     {"Pressure on schools and hospitals": "is a disadvantage", "Traffic congestion": "is a disadvantage", "High unemployment": "is a disadvantage"}, "Pages 129-130")

# ======================= HARD =======================
calc("hard", GR, "A country had 60 million people. In the next ten years, it had 25 million births, 9 million deaths, 3 million immigrants and 7 million emigrants. By what **percentage** did the population grow?", "20%",
     "Growth = 25 − 9 + 3 − 7 = 12 million: $\\dfrac{12}{60} \\times 100 =$ **20%**.",
     {"12%": (12, "gives the growth in millions as a percentage"), "26.7%": (F(16, 60) * 100, "ignores migration"), "16.7%": (F(12, 72) * 100, "divides by the new population")}, F(25 - 9 + 3 - 7, 60) * 100, rounded=True)
calc("hard", GR, "The population density of a district is **250 people per km²**, and its land area is **1,600 km²**. If the population rises by 100,000, what is the **new** density?", "312.5 people per square kilometre",
     "Old population = 250 × 1,600 = 400,000. New density = 500,000 ÷ 1,600 = **312.5**.",
     {"62.5 people per square kilometre": (F(100000, 1600), "is only the increase in density"), "350 people per square kilometre": (350, "adds 100 to the old density"), "250 people per square kilometre": (250, "is the old density")}, F(250 * 1600 + 100000, 1600))
calc("hard", GR, "A town of **200,000** people grows by **10%** in one period and by **10%** again in the next. What is its population after the two periods?", "242,000",
     "200,000 × 1.1 = 220,000, and 220,000 × 1.1 = **242,000**.",
     {"240,000": (240000, "adds 20% of the first figure, forgetting that the second 10% is taken on a larger number"), "220,000": (220000, "is the population after one period"), "204,000": (204000, "adds 1% twice")}, 200000 * F(11, 10) ** 2)
idea("hard", GR, "A country's birth rate **falls**, yet its population still grows quickly. Which explains this best?", "The death rate has fallen even faster",
     "Growth depends on the **gap** between births and deaths, and on migration.",
     {"More people are leaving than entering the country": "would slow the growth", "The death rate has risen above the birth rate": "would make the population fall", "A census was not taken in that year": "has no effect on real growth"}, "Page 126")
idea("hard", CE, "Why must a census be taken **everywhere at the same time**?", "To stop people from being counted twice or missed",
     "People **move about**, so counting on different days would cause errors.",
     {"To make the enumerators' work last longer": "is not a purpose", "To allow each state to choose its own total": "would make the figures false", "To avoid the need to train the enumerators": "is wrong because training is still needed"}, "Page 124")
idea("hard", GR, "Two states have the **same population**, but State X is twice as large in area as State Y. How do their densities compare?", "X has half the density of Y",
     "With the same population, twice the **area** means half as many people in each km².",
     {"X has twice the density of Y": "reverses the relationship", "They have the same density": "ignores the difference in area", "X has four times the density of Y": "is wrong because density falls as area rises"}, "Pages 130-131")
idea("hard", CE, "A planner wants to know how many **new primary schools** a state needs. Which census information is most useful?", "Age distribution",
     "The number of **young children** shows how many school places are needed.",
     {"Sex distribution": "shows only the numbers of males and females", "Occupational distribution": "shows the kinds of work people do", "Total population only": "does not show how many are children"}, "Pages 125 and 138")

paper.write(sys.argv[1])
