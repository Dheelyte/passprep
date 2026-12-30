r"""SS1 Population theories and structure questions (Essential Economics, Chapter 11, pages 131-148).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss1-population-theories-and-structure.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Population")
calc, idea = paper.calc, paper.idea

TH, ST, OP = "Theories of population", "Population structure and distribution", "Overpopulation, underpopulation and optimum population"

# ======================= EASY =======================
idea("easy", TH, "Which writer argued that population grows **faster than food supply**?", "Thomas Malthus",
     "He published *An Essay on the Principle of Population* in **1798**.",
     {"Adam Smith": "wrote *The Wealth of Nations*", "David Ricardo": "is known for the theory of comparative cost", "Lionel Robbins": "defined economics in terms of scarcity"}, "Pages 135-136")
idea("easy", OP, "The population size that gives the **highest output per head** is the", "optimum population",
     "It is the **best** size for the resources and technology a country has.",
     {"maximum population": "is the largest size, which may be too large", "ageing population": "has a growing share of old people", "dependent population": "is made up of children and the aged"}, "Page 135")
idea("easy", OP, "A country with **too many people** for its resources is said to be", "overpopulated",
     "Output per head and the **standard of living** fall.",
     {"underpopulated": "has too few people for its resources", "industrialised": "has many industries", "unpopulated": "has no people at all"}, "Page 133")
idea("easy", ST, "Which group makes up the **dependent** population?", "Children and the aged",
     "They depend on the **working population** for their needs.",
     {"Farmers and traders": "are part of the working population", "Teachers and nurses": "are part of the working population", "Drivers and mechanics": "are part of the working population"}, "Page 138")
idea("easy", ST, "The grouping of people according to the **kind of work** they do is called", "occupational distribution",
     "It shows how many people are in farming, industry and **services**.",
     {"geographical distribution": "shows where people live", "age distribution": "groups people by age", "sex distribution": "groups people into male and female"}, "Page 140")
idea("easy", ST, "The spread of people over **different parts of a country** is the", "geographical distribution",
     "In Nigeria, some areas are densely populated and others are **sparsely** populated.",
     {"occupational distribution": "shows the kinds of work people do", "age distribution": "groups people by age", "income distribution": "shows how income is shared"}, "Page 140")
idea("easy", OP, "Which is a sign of **underpopulation**?", "Natural resources are not fully used",
     "There are **too few workers** for the land and minerals available.",
     {"There is too little land for each farmer": "is a sign of overpopulation", "Classrooms are badly overcrowded": "is a sign of overpopulation", "Many people are looking for work": "is a sign of overpopulation"}, "Page 134")
idea("easy", TH, "According to Malthus, **war, famine and disease** are", "positive checks",
     "They **raise the death rate** and bring population back into line with food supply.",
     {"preventive checks": "lower the birth rate, as late marriage does", "population policies": "are plans made by governments", "economies of scale": "are cost savings from large output"}, "Page 136")

# ======================= MEDIUM =======================
idea("medium", TH, "Malthus said that population tends to grow in a **geometric** progression. Which series shows this?", "2, 4, 8, 16, 32",
     "In a **geometric** progression, each term is multiplied by the same number.",
     {"2, 4, 6, 8, 10": "is arithmetic, since 2 is added each time", "1, 2, 3, 4, 5": "is arithmetic, as Malthus said of food supply", "10, 8, 6, 4, 2": "is falling, not growing"}, "Page 136")
idea("medium", TH, "Why did Malthus' prediction **not come true** in countries such as Britain?", "Better farming methods greatly raised food output",
     "Trade, new lands and **smaller families** also helped.",
     {"Their populations never grew at all": "is false, since they grew greatly", "Food supply fell faster than population": "would have proved him right", "They stopped trading with other countries": "is false, since trade increased"}, "Page 136")
idea("medium", TH, "Which of these is a **preventive** check on population?", "Late marriage",
     "**Preventive** checks reduce the birth rate.",
     {"Famine": "is a positive check, since it raises the death rate", "Epidemic": "is a positive check, since it raises the death rate", "War": "is a positive check, since it raises the death rate"}, "Page 136")
idea("medium", TH, "In the **first stage** of the demographic transition, population grows very slowly because", "birth and death rates are both high",
     "The many births are cancelled out by many **deaths**.",
     {"birth and death rates are both low": "describes the last stage", "the birth rate is high and the death rate low": "describes the stage of rapid growth", "nobody is allowed to have children": "is false"}, "Page 137")
idea("medium", TH, "In which stage of the demographic transition does population grow **fastest**?", "When death rates fall but birth rates stay high",
     "The **gap** between births and deaths is then at its widest.",
     {"When birth and death rates are both low": "gives little growth", "When birth and death rates are both high": "gives little growth", "When death rates are higher than birth rates": "makes the population fall"}, "Page 137")
calc("medium", ST, "A town has 40,000 children, 60,000 people of working age and 5,000 aged people. What is its **dependency ratio**, as dependants for every 100 workers?", "75",
     "Dependants = 45,000: $\\dfrac{45\\,000}{60\\,000} \\times 100 =$ **75**.",
     {"67": (F(40000, 60000) * 100, "leaves out the aged"), "43": (F(45000, 105000) * 100, "divides by the total population"), "133": (F(60000, 45000) * 100, "divides workers by dependants")}, F(40000 + 5000, 60000) * 100, rounded=True)
idea("medium", ST, "What does a **high dependency ratio** mean for the working population?", "Each worker supports more people",
     "Less income can be **saved**, and taxes may be higher.",
     {"Each worker supports fewer people": "is the effect of a low ratio", "There are more workers than dependants": "is the case when the ratio is low", "Workers no longer need to pay taxes": "is false"}, "Page 139")
idea("medium", ST, "An **ageing** population is one in which", "the share of old people is rising",
     "It is common in rich countries where **birth rates** are low.",
     {"most people are below 15 years": "describes a young population", "nobody lives beyond 60 years": "is false", "the birth rate is rising quickly": "would make the population younger"}, "Page 131")
idea("medium", ST, "In many developing countries, **most** workers are found in", "farming and other primary work",
     "In richer countries, most workers are in **services**.",
     {"car and aircraft factories": "employ few people in these countries", "banks and insurance firms": "employ only a small share of workers", "mines and oil rigs only": "employ few people compared with farming"}, "Page 140")
idea("medium", OP, "A country is **below** its optimum population. If its population grows a little, output per head will", "rise",
     "More workers allow the country to make **better use** of its resources.",
     {"fall": "is what happens above the optimum", "stay at zero": "is false", "become negative": "is impossible, since output cannot be negative"}, "Page 135")
idea("medium", OP, "Why is the optimum population said to be **dynamic**?", "It changes as resources and technology change",
     "Finding oil or using better machines can support **more people**.",
     {"It is the same size in every country": "is false, since each country has its own", "It never changes once it is reached": "is the opposite of dynamic", "It is fixed by the United Nations": "is false"}, "Page 135")

# ======================= HARD =======================
calc("hard", OP, "The table shows output at different sizes of population.\n\n| Population (million) | 20 | 40 | 60 | 80 |\n|---|---|---|---|---|\n| Total output (₦ billion) | 200 | 600 | 1,080 | 1,120 |\n\nWhat is the **optimum** population?", "60 million",
     "Output per head is ₦10,000, ₦15,000, **₦18,000** and ₦14,000. It is highest at 60 million.",
     {"80 million": (80, "gives the highest total output, but not the highest output per head"), "40 million": (40, "gives only ₦15,000 per head"), "20 million": (20, "gives only ₦10,000 per head")}, max({20: 200, 40: 600, 60: 1080, 80: 1120}.items(), key=lambda p: F(p[1], p[0]))[0])
calc("hard", ST, "On a pie chart of a population of **180 million**, children take 150° and the aged take 30°. How many people are of **working age**?", "90 million",
     "The working group takes 360° − 180° = 180°, which is half: **90 million**.",
     {"75 million": (F(150, 360) * 180, "is the number of children"), "15 million": (F(30, 360) * 180, "is the number of aged people"), "105 million": (F(210, 360) * 180, "takes away only the angle for children")}, F(360 - 150 - 30, 360) * 180)
calc("hard", TH, "Suppose population **doubles** every 25 years and food output rises by the **same amount** each time. Both start at 1 unit, and food rises by 1 unit every 25 years. After **100 years**, how many units of population will there be for each unit of food?", "3.2",
     "After 4 periods, population = 2⁴ = 16 units and food = 1 + 4 = 5 units: 16 ÷ 5 = **3.2**.",
     {"16": (16, "is the population, not the population for each unit of food"), "4": (F(16, 4), "divides by 4 units of food, forgetting the starting unit"), "2": (F(8, 4), "stops after 75 years")}, F(2 ** 4, 1 + 4))
idea("hard", TH, "Which fact would best **support** Malthus' theory today?", "In some poor countries, food output rises more slowly than population",
     "Hunger in such countries fits his idea of population pressing on the **means of subsistence**.",
     {"In rich countries, families have become smaller as incomes have risen": "goes against his theory", "Better seeds have doubled harvests in many parts of the world": "goes against his theory", "World trade moves food to places where it is short": "goes against his theory"}, "Pages 136-137")
idea("hard", OP, "Country X has 200 million people and is rich. Country Y has 10 million people and is poor and **overpopulated**. What does this show?", "Overpopulation depends on resources, not just on numbers",
     "A small country can be overpopulated if its **resources** are very limited.",
     {"A country with more people is always overpopulated": "is wrong because X is not overpopulated", "A poor country can never be overpopulated": "is wrong because Y is", "Population has nothing to do with resources": "is the opposite of the truth"}, "Pages 133-135")
idea("hard", ST, "A country's population pyramid has a very **wide base** and a narrow top. What should its government expect?", "A growing need for schools and jobs",
     "A wide base means many **children**, who will soon need education and then work.",
     {"A falling need for schools and teachers": "would follow from a narrow base", "A very large number of pensioners at present": "would show as a wide top", "A shrinking population in the next few years": "is wrong because many births are likely"}, "Pages 138-139")
idea("hard", OP, "Which policy would help an **underpopulated** country that is rich in minerals?", "Encouraging skilled immigrants",
     "More workers would allow the resources to be **used fully**.",
     {"Discouraging large families": "would keep the population too small", "Encouraging workers to emigrate": "would make the shortage of labour worse", "Closing its mines to save labour": "would waste its resources"}, "Page 134")

paper.write(sys.argv[1])
