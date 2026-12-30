r"""SS3 Petroleum and OPEC questions (Essential Economics, Chapter 40, pages 407-413).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss3-petroleum-and-opec.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Natural Resources")
calc, idea = paper.calc, paper.idea

PE, OP = "Petroleum in the Nigerian economy", "International Economic Organisations / OPEC and other organisations"

# ======================= EASY =======================
idea("easy", PE, "Where was crude oil first found in **commercial quantity** in Nigeria in 1956?", "Oloibiri",
     "Oloibiri is in present-day **Bayelsa State**.",
     {"Enugu": "is known for coal", "Jos": "is known for tin", "Abeokuta": "is not in the oil-producing area"}, "Page 407")
idea("easy", PE, "In which part of Nigeria is most crude oil **produced**?", "The Niger Delta",
     "Rivers, Bayelsa, Delta and Akwa Ibom are the **leading** producers.",
     {"The Jos Plateau": "is known for tin and columbite", "The Lake Chad basin": "has been explored, but is not where most oil comes from", "The Obudu Plateau": "is known for tourism"}, "Pages 407-408")
idea("easy", PE, "The process of turning crude oil into **petrol, diesel and kerosene** is called", "refining",
     "It takes place at a **refinery**.",
     {"exploration": "is the search for oil", "drilling": "is the making of wells", "flaring": "is the burning of gas"}, "Page 409")
idea("easy", OP, "OPEC is an organisation of countries that", "export petroleum",
     "The letters stand for Organisation of the **Petroleum Exporting Countries**.",
     {"export cocoa": "describes other producer groups", "import petroleum": "is the opposite", "share one currency": "describes a monetary union"}, "Page 410")
idea("easy", OP, "Where is the **headquarters** of OPEC?", "Vienna",
     "Vienna is the capital of **Austria**.",
     {"Baghdad": "is where OPEC was founded", "Geneva": "is the seat of the World Trade Organization", "Abuja": "is the headquarters of ECOWAS"}, "Page 411")
idea("easy", OP, "In which year did **Nigeria** join OPEC?", "1971",
     "OPEC itself was founded in **1960**.",
     {"1960": "is when OPEC was founded", "1956": "is when oil was found at Oloibiri", "1999": "is when civilian rule returned"}, "Page 411")
idea("easy", PE, "Which is a **harmful** effect of oil production in the Niger Delta?", "Pollution of land and water",
     "Oil spills destroy **farmland and fishing grounds**.",
     {"Payment of royalties": "brings the government revenue", "Training of engineers": "is a benefit", "Building of access roads": "is a benefit"}, "Page 408")
idea("easy", PE, "Nigeria earns most of its **foreign exchange** by exporting", "crude oil",
     "Oil and gas have been the leading exports since the **1970s**.",
     {"cement": "earns far less", "textiles": "earn far less", "coal": "earns far less"}, "Pages 407 and 445")

# ======================= MEDIUM =======================
idea("medium", PE, "An economy that depends on **one main product**, such as crude oil, is called", "a mono-product economy",
     "A fall in the price of that product **hurts** the whole economy.",
     {"a diversified economy": "depends on many products", "a planned economy": "is about who makes decisions", "a closed economy": "does not trade with other countries"}, "Page 408")
idea("medium", PE, "How did the oil boom of the 1970s contribute to the **decline of agriculture** in Nigeria?", "People and money moved out of farming",
     "Workers left for the **towns**, and government paid less attention to farms.",
     {"Oil was used in place of food": "is false", "Farm exports were banned worldwide": "is false", "All farmland was turned into oil wells": "is a great exaggeration"}, "Page 408")
idea("medium", PE, "Oil firms pay the government a share of the value of the oil they take out of the ground. This payment is a", "royalty",
     "It is paid for the **right** to take a natural resource.",
     {"subsidy": "is paid by the government", "dividend": "is paid to shareholders", "premium": "is paid to an insurance company"}, "Pages 407-409")
idea("medium", PE, "Nigeria has exported crude oil but **imported petrol** for many years. What was the main reason?", "Local refineries produced too little",
     "Poor maintenance kept the state refineries **idle**. Large private refining is meant to change this.",
     {"Nigerian crude oil cannot be refined": "is false, since it is of high quality", "Petrol is not used in Nigeria": "is false", "OPEC forbids refining by its members": "is false"}, "Pages 408-409")
idea("medium", PE, "Which industry uses products of petroleum as its main **raw material**?", "Plastics",
     "Plastics are **petrochemical** products.",
     {"Cement": "uses mainly limestone", "Sugar": "uses sugar cane", "Leather": "uses hides and skins"}, "Page 408")
idea("medium", OP, "OPEC gives each member country a limit on the oil it may produce. This limit is a", "production quota",
     "It is used to control **supply** and so influence the price.",
     {"price floor": "is a minimum price", "tariff": "is a tax on imports", "subsidy": "is a payment to producers"}, "Page 411")
idea("medium", OP, "If OPEC **cuts** production and world demand does not change, the price of oil will", "rise",
     "The supply curve shifts to the **left**.",
     {"fall": "is the result of a higher supply", "stay the same": "ignores the fall in supply", "become zero": "is false"}, "Page 411")
idea("medium", OP, "Which of these makes OPEC **less able** to control the price of oil?", "Large output from non-members",
     "Countries such as the USA and Norway can **raise** output when OPEC cuts its own.",
     {"Members keeping to their quotas": "makes OPEC stronger", "Agreement among its members": "makes OPEC stronger", "A growing world demand for oil": "supports the price"}, "Page 412")
idea("medium", OP, "Some OPEC members secretly produce **more than their quotas**. What is the likely effect?", "The price of oil falls",
     "Extra **supply** reaches the market.",
     {"The price of oil rises": "is the result of lower supply", "Demand for oil disappears": "is false", "Other members earn more per barrel": "is wrong because the price falls"}, "Page 412")
idea("medium", OP, "Which countries were among the **five founders** of OPEC?", "Iraq, Kuwait and Venezuela",
     "The other two were **Iran and Saudi Arabia**.",
     {"Nigeria, Libya and Algeria": "joined later", "Britain, Norway and Mexico": "have never been members", "Ghana, Egypt and Angola": "were not founders"}, "Page 410")
calc("medium", PE, "A country exports **1.5 million barrels** of oil a day at **70 dollars** a barrel. How much does it earn in a day?", "105 million dollars",
     "1.5 million × 70 = **105 million dollars**.",
     {"71.5 million dollars": (F(143, 2), "adds the two numbers"), "10.5 million dollars": (F(21, 2), "misplaces the decimal point"), "46.7 million dollars": (F(70) / F(3, 2), "divides instead of multiplying")}, F(3, 2) * 70, rounded=True)

# ======================= HARD =======================
calc("hard", PE, "A budget assumes sales of **2 million barrels** a day at **60 dollars**. Actual sales are **1.6 million barrels** a day at **66 dollars**. By what percentage is daily revenue **below** the plan?", "12%",
     "Planned: 120 million dollars. Actual: 1.6 × 66 = 105.6 million. Shortfall = 14.4 ÷ 120 = **12%**.",
     {"20%": (20, "looks only at the fall in quantity"), "10%": (10, "subtracts the 10% rise in price from the 20% fall in quantity"), "88%": (88, "is the share of the plan that was earned")}, (1 - F(16, 10) * 66 / (2 * 60)) * 100)
idea("hard", OP, "Demand for oil is **price inelastic** in the short run. Why does this help OPEC when it cuts output?", "The price rises by a larger percentage than sales fall",
     "The **total revenue** of the members therefore increases.",
     {"Buyers stop using oil as soon as the price rises": "describes elastic demand", "The price falls while the quantity sold rises": "is the opposite of what a cut does", "Every member can sell as much as it likes": "is wrong because output is being cut"}, "Page 411")
idea("hard", PE, "Oil exports bring in so much foreign money that a country's currency **gains value**. How can this harm its farmers?", "Their exports become dearer and imported food cheaper",
     "Economists call this problem **\"Dutch disease\"**.",
     {"Their exports become cheaper and imported food dearer": "is the effect of a currency that loses value", "They can no longer buy imported fertiliser": "is wrong because imports become cheaper", "They must sell all their crops to oil workers": "is false"}, "Page 408")
idea("hard", PE, "Why is it wise for Nigeria to **save** part of its oil income when prices are high?", "Oil prices rise and fall, and the oil will run out",
     "Savings can support the budget in **bad years** and help future citizens.",
     {"Saving makes the world price of oil rise": "is false", "Money from oil may not be spent at home": "is false", "Oil prices stay the same from year to year": "is false"}, "Page 408")
idea("hard", OP, "If many countries change to **electric cars** and solar power, what is the likely long-term effect on OPEC members?", "Lower demand for oil and lower export earnings",
     "Members need to **diversify** their economies in good time.",
     {"Higher demand for oil and higher export earnings": "is the opposite", "No effect, because oil has no substitutes": "is wrong because these are substitutes", "Lower supply, which will keep prices high for ever": "confuses demand with supply"}, "Page 412")
idea("hard", PE, "Nigeria's oil sector earns most of the country's foreign exchange but employs **few** workers. Why?", "It is capital-intensive",
     "It uses costly **machines** and a small number of skilled workers.",
     {"It is labour-intensive": "would mean that it employs many workers", "It is a tertiary industry": "is wrong because extraction is primary", "It is run by unpaid volunteers": "is false"}, "Pages 407-408")
idea("hard", PE, "What was a main aim of the **Petroleum Industry Act of 2021**?", "To turn the state oil company into a commercial company",
     "It became **NNPC Limited**, and separate bodies now regulate the industry.",
     {"To close all oil wells in the Niger Delta": "is false", "To withdraw Nigeria from OPEC": "is false", "To give the state oil company the power to regulate itself": "is the opposite, since regulation was separated"}, "Page 409, updated")

paper.write(sys.argv[1])
