r"""SS3 Human capital, poverty and development challenges questions (Essential Economics, Chapters 39 and 51, pages 399-406 and 487-490).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss3-human-capital-poverty-and-challenges.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Economic Growth and Development")
calc, idea = paper.calc, paper.idea

HC, PO = "Labour and Factor Rewards / Human capital and brain drain", "Poverty and development challenges"

# ======================= EASY =======================
idea("easy", HC, "The **skills, knowledge and experience** of a country's people are its", "human capital",
     "**Education, training and good health** increase it.",
     {"physical capital": "is made up of machines and buildings", "working capital": "is money for a firm's daily needs", "natural resources": "are gifts of nature"}, "Page 399")
idea("easy", HC, "Which of these is **physical** capital?", "A sewing machine",
     "It is **made by people** and used to produce other goods.",
     {"A tailor's skill": "is human capital", "A nurse's training": "is human capital", "A driver's experience": "is human capital"}, "Pages 399-400")
idea("easy", HC, "The movement of **skilled people** out of a country in search of better conditions is", "brain drain",
     "It is also called **human capital flight**.",
     {"capital flight": "is the movement of money", "rural-urban migration": "takes place inside a country", "division of labour": "is sharing work into tasks"}, "Page 404")
idea("easy", HC, "Which worker's departure abroad is an example of **brain drain** from Nigeria?", "A trained doctor",
     "The country **loses** the skill it paid to develop.",
     {"A foreign tourist": "is only visiting", "A returning student": "adds to human capital", "A visiting footballer": "is only visiting"}, "Page 405")
idea("easy", PO, "A person who cannot afford **basic needs** such as food, clothing and shelter lives in", "absolute poverty",
     "It is measured against a **minimum** level of living.",
     {"relative poverty": "compares a person with others in the society", "full employment": "means that nearly all who want work have it", "economic surplus": "is not about people's needs"}, "Page 487")
idea("easy", PO, "Which programme was set up in **2001** to reduce poverty in Nigeria?", "NAPEP",
     "It is the National **Poverty Eradication** Programme.",
     {"NAFDAC": "controls food and drugs", "OPEC": "is an organisation of oil exporters", "NDIC": "insures bank deposits"}, "Page 488")
idea("easy", PO, "Using a public office for **private gain** is called", "corruption",
     "The **ICPC and EFCC** fight it in Nigeria.",
     {"competition": "is rivalry among firms", "consumption": "is the use of goods and services", "conservation": "is the protection of resources"}, "Page 489")
idea("easy", PO, "The **cancelling or reducing** of what a country owes is called", "debt relief",
     "Nigeria obtained it from the **Paris Club** in 2005.",
     {"debt servicing": "is the payment of interest and capital", "foreign trade": "is buying and selling abroad", "tax evasion": "is the illegal refusal to pay tax"}, "Page 489")

# ======================= MEDIUM =======================
idea("medium", HC, "How does human capital **differ** from physical capital?", "It cannot be separated from its owner",
     "A machine can be sold, but a surgeon's **skill** stays with the surgeon.",
     {"It never needs any investment": "is false, since training costs money", "It is always bought in a shop": "is false", "It cannot increase with use": "is wrong because experience increases it"}, "Page 400")
idea("medium", HC, "Which spending is an **investment in human capital**?", "Vocational training for school leavers",
     "Trained workers can **produce more** in the future.",
     {"New curtains for an office": "are consumption", "A larger car for a manager": "is consumption", "A wall round a car park": "is physical property"}, "Pages 399-402")
idea("medium", HC, "Why is good **health care** important for human capital?", "Healthy workers are more productive",
     "They miss **fewer** days of work.",
     {"Healthy workers need no training": "is false", "Healthy workers accept no wages": "is false", "Healthy workers retire at once": "is false"}, "Page 402")
idea("medium", HC, "Which is a **push** factor that makes Nigerian nurses leave the country?", "Poor pay and working conditions at home",
     "Push factors **drive** people away.",
     {"Higher salaries in other countries": "are a pull factor", "Modern hospitals in other countries": "are a pull factor", "Relatives who live in other countries": "are a pull factor"}, "Page 405")
idea("medium", HC, "Which is a possible **benefit** of emigration to the home country?", "Money sent home by workers abroad",
     "Some also **return** with new skills.",
     {"A shortage of doctors at home": "is a cost", "The loss of money spent on training": "is a cost", "Fewer lecturers in universities": "is a cost"}, "Pages 404-406")
idea("medium", PO, "Which policy helps poor people to **earn their own living**?", "Small loans and skills training",
     "They can start **businesses** instead of depending on gifts.",
     {"Higher prices for basic foods": "make them poorer", "Fewer schools in villages": "keep them poor", "Taxes on small tools": "make it harder to work"}, "Page 488")
idea("medium", PO, "Why does educating **girls** help to reduce poverty?", "They can earn more and raise healthier families",
     "Educated mothers are also more likely to keep their **children in school**.",
     {"They no longer need jobs": "is false", "They must leave the country": "is false", "They have no use for health care": "is false"}, "Page 488")
idea("medium", PO, "How does **HIV/AIDS** harm an economy?", "It reduces the number and strength of workers",
     "It mostly affects people of **working age**. Treatment helps them to stay healthy and at work.",
     {"It raises the output of each worker": "is the opposite", "It lowers what is spent on health": "is the opposite", "It affects only retired people": "is false"}, "Page 489")
idea("medium", PO, "Supporters of **resource control** in Nigeria want", "states to manage the resources found on their land",
     "They would then pay **taxes** to the federal government.",
     {"foreign firms to own all mineral resources": "is false", "the federal government to keep all oil revenue": "is the opposite", "oil production to stop in every state": "is false"}, "Page 489")
calc("medium", PO, "In a village of **2,400** people, **900** live below the poverty line. What is the **poverty rate**?", "37.5%",
     "$\\dfrac{900}{2\\,400} \\times 100 =$ **37.5%**.",
     {"62.5%": (F(625, 10), "is the share above the poverty line"), "60%": (60, "compares the poor with the 1,500 who are not poor"), "26.7%": (F(2400, 90), "divides the wrong way round and misplaces the decimal point")}, F(900, 2400) * 100, rounded=True)
idea("medium", PO, "Nigeria's poor power supply is called a development challenge mainly because", "firms spend much on generators",
     "Their goods become **dearer** than imports.",
     {"homes use too little water": "is not the main link", "power is a luxury": "is false", "factories run better in the dark": "is false"}, "Page 489")

# ======================= HARD =======================
calc("hard", HC, "A course costs **₦600,000**, and the worker loses **₦900,000** in wages while training. Afterwards, the worker earns **₦500,000 a year more**. After how many years is the **full cost** recovered?", "3 years",
     "Full cost = 600,000 + 900,000 = ₦1,500,000, and 1,500,000 ÷ 500,000 = **3 years**.",
     {"1.2 years": (F(12, 10), "leaves out the lost wages"), "1.8 years": (F(18, 10), "counts only the lost wages"), "0.6 years": (F(6, 10), "subtracts the fee from the lost wages")}, F(600000 + 900000, 500000))
idea("hard", HC, "A government trains 1,000 doctors a year, and **600 emigrate**. Which policy deals best with the **cause**?", "Better hospitals and fair pay",
     "Doctors leave because of **conditions** at home.",
     {"Fewer places in medical schools": "would leave even fewer doctors", "A ban on all foreign travel": "attacks the result and limits people's rights", "Higher fees for patients": "does not improve the doctors' conditions"}, "Page 406")
idea("hard", PO, "In a rich country, a family has food and a home but **far less than its neighbours**. This family is in", "relative poverty but not absolute poverty",
     "Relative poverty depends on the standard of the **society**.",
     {"absolute poverty but not relative poverty": "reverses the two", "both absolute and relative poverty": "is wrong because its basic needs are met", "neither absolute nor relative poverty": "is wrong because it has far less than its neighbours"}, "Page 487")
idea("hard", PO, "Average income doubles in a country, but the **poverty rate does not change**. What probably happened?", "The gains went mostly to people who were not poor",
     "Growth reduces poverty only when the **poor** share in it.",
     {"The poor received most of the gains": "would have lowered the poverty rate", "Average income is always equal for everyone": "is false", "Prices fell for all basic goods": "would have lowered the poverty rate"}, "Page 487")
idea("hard", PO, "Which programme is most likely to have a **lasting** effect on rural poverty?", "Feeder roads and training in food processing",
     "They raise the **earning power** of farmers for many years.",
     {"One free bag of rice before an election": "is used up in a few weeks", "A yearly party for village leaders": "does not raise incomes", "Free meals for one day": "are used up at once"}, "Page 488")
idea("hard", PO, "A country uses **debt relief** money to build clinics and train teachers. Why does this help it more than spending on arms?", "It increases human capital and future output",
     "This was an aim of the relief that Nigeria received in **2005**.",
     {"Clinics and teachers cost nothing to keep": "is false, since they need yearly funds", "Lenders forbid every kind of imported good": "is false", "It increases the amount of debt owed": "is false"}, "Pages 487-489")
idea("hard", HC, "Two countries have the same number of workers and machines, but one produces **much more**. Which is the most likely reason?", "Its workers are better trained",
     "Skill raises the output from the **same** machines.",
     {"Its workers are less healthy": "would lower output", "Its machines are never used": "would lower output", "Its workers are fewer": "contradicts the question"}, "Pages 399-404")

paper.write(sys.argv[1])
