r"""SS2 National income questions (Essential Economics, Chapter 34, pages 369-376).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss2-national-income.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("National Income")
calc, idea = paper.calc, paper.idea

CO, ME, US = "National income concepts", "Measuring national income", "Uses of national income and standard of living"

# ======================= EASY =======================
idea("easy", CO, "The value of all final goods and services produced **within a country** in a year is", "gross domestic product",
     "It counts output made in the country by **citizens and foreigners** alike.",
     {"net national product": "takes away depreciation and adds net income from abroad", "disposable income": "is what people have left after tax", "balance of payments": "records dealings with other countries"}, "Page 369")
idea("easy", CO, "National income divided by **total population** is", "per capita income",
     "It is the **average** income of a person in the country.",
     {"personal income": "is what one individual receives", "real income": "is income measured by what it can buy", "gross income": "is income before deductions"}, "Page 370")
idea("easy", CO, "Income left after **income tax** has been paid is called", "disposable income",
     "It can be **spent or saved**.",
     {"gross income": "is income before tax", "national income": "is the income of the whole country", "transfer income": "is received without producing anything"}, "Page 370")
idea("easy", CO, "The wearing out of **machines and buildings** through use is", "depreciation",
     "It is also called **capital consumption**.",
     {"inflation": "is a rise in the general price level", "devaluation": "is a cut in the value of a currency", "investment": "adds to the stock of capital"}, "Page 369")
idea("easy", ME, "Adding up **wages, rent, interest and profit** gives national income by the", "income method",
     "These are the rewards of the four **factors of production**.",
     {"output method": "adds the value added by each industry", "expenditure method": "adds spending on final goods", "census method": "is not a way to measure national income"}, "Page 371")
idea("easy", ME, "Counting the same output **more than once** is called", "double counting",
     "It is avoided by adding only the **value added** at each stage.",
     {"depreciation": "is the wearing out of capital", "deflation": "is a fall in the general price level", "double taxation": "is taxing the same income twice"}, "Pages 371 and 373")
idea("easy", US, "The **quantity and quality** of goods and services people enjoy shows their", "standard of living",
     "It includes food, housing, **health care** and education.",
     {"cost of living": "is the money needed to buy what people normally use", "rate of exchange": "is the price of one currency in another", "birth rate": "is the number of births per 1,000 people"}, "Page 375")
idea("easy", US, "Which is a **use** of national income figures?", "Measuring the growth of the economy",
     "They also help the government to **plan**.",
     {"Finding the age of each citizen": "is done by a census", "Fixing the date of elections": "is not one of their uses", "Predicting the weather": "is not one of their uses"}, "Pages 372-373")

# ======================= MEDIUM =======================
calc("medium", CO, "GDP is **₦500 billion**, income from abroad is **₦20 billion** and income paid to foreigners is **₦45 billion**. What is **GNP**?", "₦475 billion",
     "Net income from abroad = 20 − 45 = −25, and 500 − 25 = **₦475 billion**.",
     {"₦525 billion": (525, "adds the ₦25 billion instead of subtracting it"), "₦520 billion": (520, "leaves out payments to foreigners"), "₦565 billion": (565, "adds both amounts")}, 500 + 20 - 45)
calc("medium", CO, "GNP is **₦840 billion** and depreciation is **₦60 billion**. What is the **net national product**?", "₦780 billion",
     "NNP = GNP − depreciation = **₦780 billion**.",
     {"₦900 billion": (900, "adds depreciation"), "₦840 billion": (840, "is the GNP"), "₦60 billion": (60, "is the depreciation")}, 840 - 60)
calc("medium", CO, "A country has a national income of **₦90 trillion** and **200 million** people. What is its **per capita income**?", "₦450,000",
     "90,000,000,000,000 ÷ 200,000,000 = **₦450,000**.",
     {"₦45,000": (45000, "has one zero too few"), "₦4,500,000": (4500000, "has one zero too many"), "₦180,000": (180000, "multiplies 90 by 2 instead of dividing")}, F(90 * 10 ** 12, 200 * 10 ** 6))
calc("medium", ME, "In a closed economy with a government, consumption is **₦350 billion**, investment is **₦120 billion** and government spending is **₦160 billion**. What is the **GDP**?", "₦630 billion",
     "C + I + G = 350 + 120 + 160 = **₦630 billion**.",
     {"₦470 billion": (470, "leaves out government spending"), "₦510 billion": (510, "leaves out investment"), "₦390 billion": (390, "subtracts investment instead of adding it")}, 350 + 120 + 160)
calc("medium", ME, "A farmer sells cotton for **₦100**. A spinner turns it into yarn sold at **₦180**, a weaver makes cloth sold at **₦300**, and a tailor sells the dress for **₦500**. What is the **total value added**?", "₦500",
     "100 + 80 + 120 + 200 = **₦500**, which is the value of the final good.",
     {"₦1,080": (1080, "counts the cotton, yarn and cloth more than once"), "₦400": (400, "leaves out the farmer's value added"), "₦200": (200, "is the tailor's value added")}, 100 + 80 + 120 + 200)
idea("medium", ME, "Why are **pensions and gifts** left out of national income?", "Nothing is produced in return for them",
     "They are **transfer payments**: money is only moved from one person to another.",
     {"They are too small to be counted": "is not the reason", "They are paid only to foreigners": "is false", "They are counted under exports": "is false"}, "Page 371")
idea("medium", ME, "Which of these makes national income **hard to measure** in Nigeria?", "Many farmers eat what they grow",
     "**Subsistence** output is not sold, so its value must be guessed.",
     {"All traders keep full records": "would make it easier", "Everything is sold for money": "would make it easier", "There are too many trained statisticians": "is false"}, "Page 373")
idea("medium", US, "Why may **per capita income** give a false picture of how people live?", "It hides how unequally income is shared",
     "A few very rich people can **pull up** the average.",
     {"It is worked out for each person separately": "is false, since it is an average", "It leaves out all the rich people": "is false", "It is always equal to the lowest income": "is false"}, "Page 374")
idea("medium", CO, "**Real** national income differs from **nominal** national income because it", "removes the effect of price changes",
     "It shows whether more **goods and services** were really produced.",
     {"leaves out the income of the poor": "is false", "includes only gold and silver": "is false", "is measured only in dollars": "is false"}, "Page 370")
idea("medium", CO, "What must be done to change NNP at **market prices** into NNP at **factor cost**?", "Subtract indirect taxes and add subsidies",
     "Taxes raise market prices **above** what factors receive, and subsidies lower them.",
     {"Add indirect taxes and subtract subsidies": "reverses both steps", "Subtract depreciation": "changes gross into net", "Add net income from abroad": "changes domestic into national"}, "Page 370")
idea("medium", US, "If the **cost of living** rises and incomes do not, the standard of living will", "fall",
     "The same income buys **fewer** goods and services.",
     {"rise": "is the opposite", "stay the same": "would need incomes to rise as well", "be impossible to measure": "is false"}, "Page 375")

# ======================= HARD =======================
calc("hard", ME, "Use these figures (₦ billion): consumption 400, investment 150, government spending 180, exports 120, imports 90, net income from abroad −20, depreciation 40. What is the **net national product**?", "₦700 billion",
     "GDP = 400 + 150 + 180 + (120 − 90) = 760. GNP = 740. NNP = 740 − 40 = **₦700 billion**.",
     {"₦760 billion": (760, "is the GDP"), "₦740 billion": (740, "is the GNP"), "₦880 billion": (880, "adds imports instead of subtracting them, and then makes the other two adjustments")}, 400 + 150 + 180 + 120 - 90 - 20 - 40)
calc("hard", CO, "Nominal GDP rose from **₦200 billion to ₦264 billion** while the price index rose from **100 to 120**. By what percentage did **real** GDP rise?", "10%",
     "Real GDP = $\\dfrac{264}{120} \\times 100 =$ ₦220 billion, a rise of $\\dfrac{20}{200} =$ **10%**.",
     {"32%": (32, "is the rise in nominal GDP"), "20%": (20, "is the rise in prices"), "12%": (12, "subtracts the rise in prices from the rise in nominal GDP")}, (F(264, 120) * 100 / 200 - 1) * 100)
calc("hard", US, "A country's real national income grows by **5%** in a year, while its population grows by **5%**. If per capita income was ₦300,000, what is it now?", "₦300,000",
     "Income and population grew **at the same rate**, so the average did not change.",
     {"₦315,000": (315000, "ignores the growth of population"), "₦285,000": (285000, "ignores the growth of income"), "₦330,000": (330000, "adds the two rates")}, 300000 * F(105, 100) / F(105, 100))
calc("hard", CO, "NNP at market prices is **₦620 billion**. Indirect taxes are **₦70 billion** and subsidies **₦15 billion**. What is **national income** (NNP at factor cost)?", "₦565 billion",
     "620 − 70 + 15 = **₦565 billion**.",
     {"₦675 billion": (675, "adds the taxes and subtracts the subsidies"), "₦535 billion": (535, "subtracts both"), "₦550 billion": (550, "leaves out the subsidies")}, 620 - 70 + 15)
idea("hard", US, "Country A has a higher per capita income than Country B, yet its people have **shorter lives and less schooling**. What does this suggest?", "Income alone does not measure welfare",
     "Health, education and the **sharing** of income matter too.",
     {"Country B must have a higher national income": "does not follow from the facts", "Country A has no rich people": "does not follow from the facts", "Per capita income was never worked out": "contradicts the question"}, "Page 374")
idea("hard", CO, "A French company makes tyres in **Lagos** and sends part of its profit to France. How is this profit treated in Nigeria's accounts?", "It is in Nigeria's GDP but not in its GNP",
     "GDP is about **where** goods are made. GNP is about **whose** resources make them.",
     {"It is in Nigeria's GNP but not in its GDP": "reverses the two", "It is in both Nigeria's GDP and its GNP": "is wrong because the profit belongs to foreigners", "It is in neither of the two": "is wrong because the tyres are made in Nigeria"}, "Page 369")
idea("hard", ME, "Mrs Eze is paid to cook in a restaurant. She leaves to cook **unpaid at home**. What happens to measured national income?", "It falls, although cooking is still done",
     "**Unpaid** housework is not counted in national income.",
     {"It rises, because she cooks for her family": "is wrong because unpaid work is not counted", "It does not change, because cooking is still done": "is wrong because paid work has ended", "It falls, because she no longer eats": "is false"}, "Page 373")

paper.write(sys.argv[1])
