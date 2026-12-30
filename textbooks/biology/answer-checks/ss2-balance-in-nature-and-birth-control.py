r"""SS2 Balance in nature and birth control questions (Modern Biology, Chapter 18, pages 374-379).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss2-balance-in-nature-and-birth-control.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Ecology of Populations")
calc, idea = paper.calc, paper.idea

BN, BC, PS = "Balance in nature", "Reproduction / Birth control", "Population size and overcrowding"

# ======================= EASY =======================
idea("easy", BN, "If all the **snakes** in an area are killed, what will most likely happen to the rats?", "Their number will increase",
     "The snakes no longer **eat** them.",
     {"Their number will decrease": "is wrong because they have lost a predator", "They will all die at once": "is wrong because snakes do not feed them", "They will turn into predators of cattle": "is not possible"}, "Pages 374-375")
idea("easy", BN, "Which is an **abiotic** factor that can reduce a population?", "Drought",
     "**Abiotic** factors are the non-living ones.",
     {"Predation": "is a biotic factor", "Parasitism": "is a biotic factor", "Competition": "is a biotic factor"}, "Page 374")
idea("easy", BC, "What is **birth control**?", "Planning the number and spacing of children",
     "It is also called **family planning**.",
     {"Choosing the sex of a child": "is not the meaning", "Making babies grow faster": "is not the meaning", "Treating a sick baby": "is child health care"}, "Pages 377-378")
idea("easy", BC, "Which method also helps to protect against **HIV**?", "Condom",
     "It is a **barrier** that keeps the body fluids of the two people apart.",
     {"Contraceptive pill": "does not stop germs", "Loop (IUD)": "does not stop germs", "Vasectomy": "does not stop germs"}, "Page 378")
idea("easy", BC, "The surgical cutting or tying of a **man's sperm ducts** is called", "vasectomy",
     "**Sperms** can no longer leave the body, but hormones are still made.",
     {"tubal ligation": "is done to a woman's oviducts", "circumcision": "removes the foreskin only", "Caesarean section": "is an operation to deliver a baby"}, "Page 377")
idea("easy", BN, "The number of deaths per 1,000 people in a year is the", "mortality rate",
     "It falls when **health care**, food and hygiene improve.",
     {"birth rate": "is the number of births per 1,000 in a year", "growth rate": "is the birth rate less the death rate", "fertility rate": "is based on births to women of child-bearing age"}, "Page 376")
idea("easy", BC, "Which is a **benefit** of spacing births?", "The mother has time to regain her strength",
     "Each child also gets better **food and care**.",
     {"The mother will never fall ill again": "is not true", "The children will all be of the same sex": "is not true", "The father will no longer need to work": "is not true"}, "Pages 377-378")
idea("easy", BN, "A count of all the people in a country is called a", "census",
     "Governments use a **census** to plan schools, hospitals and roads.",
     {"quadrat": "is a frame for counting plants", "transect": "is a line across a habitat", "vaccine": "protects against disease"}, "Page 376")

# ======================= MEDIUM =======================
idea("medium", BN, "Which is a **density-dependent** factor?", "Competition for food",
     "Its effect gets **stronger** as the population becomes more crowded.",
     {"A bush fire": "kills whether the population is large or small", "A flood": "kills whether the population is large or small", "A storm": "kills whether the population is large or small"}, "Page 374")
idea("medium", BN, "Graphs of predators and their prey rise and fall in turn. Why does the **predator** curve lag behind?", "More predators can be reared only after the prey has increased",
     "When the **prey** falls, the predators starve a little later.",
     {"Predators are always younger than their prey": "is not the reason", "Prey eat the predators when they are many": "is wrong because prey do not eat predators", "Predators can live for years without any food at all": "is not true"}, "Page 375")
idea("medium", BN, "Why do herds of plant eaters in the **savanna** become smaller in the dry season?", "There is less grass, so some die or move away",
     "The number rises again with the **rains**, when food returns.",
     {"Their predators all go to sleep": "is not true", "They breed more in the dry season": "is the opposite", "The air holds less oxygen": "is not the reason"}, "Pages 374-375")
calc("medium", BN, "A country has a birth rate of **38** per 1,000 and a death rate of **12** per 1,000. What is its natural rate of increase in **per cent**?", "2.6%",
     "$38 - 12 = 26$ per 1,000, which is $\\dfrac{26}{1000} \\times 100 = 2.6\\%$.",
     {"26%": (Q(26, "%"), "takes the figure per 1,000 as a percentage"), "5%": (Q(F(50, 1000) * 100, "%"), "adds the two rates"), "3.8%": (Q(F(38, 1000) * 100, "%"), "uses the birth rate only")}, Q(F(38 - 12, 1000) * 100, "%"))
idea("medium", BC, "How do most contraceptive **pills** work?", "Their hormones stop the release of an egg",
     "They contain hormones like **oestrogen and progesterone**.",
     {"They kill sperms in the vagina": "is how spermicides work", "They block the oviducts": "is the result of tubal ligation", "They cause the ovaries to be removed": "is not true"}, "Pages 378 and 400")
idea("medium", BC, "Which is a **natural** method of birth control?", "Rhythm method",
     "The couple avoid intercourse near the time of **ovulation**.",
     {"Diaphragm": "is a barrier device", "Loop (IUD)": "is a device placed in the uterus", "Injection": "uses hormones"}, "Page 378")
idea("medium", BC, "Why is the **rhythm method** not very reliable?", "The day of ovulation can change from month to month",
     "Illness, stress and travel can **shift** the cycle.",
     {"Sperms can live for a whole year": "is wrong because they live for only a few days", "It stops the ovaries for ever": "is wrong because it does not affect them", "It needs a dangerous operation": "is wrong because it needs none"}, "Page 378")
idea("medium", BC, "**Tubal ligation** prevents pregnancy because", "the sperm and the egg cannot meet",
     "The **oviducts** (Fallopian tubes) are cut or tied.",
     {"the ovaries stop making eggs": "is wrong because eggs are still released", "the uterus is removed": "is wrong because it is not touched", "the sperms are killed by a chemical": "describes a spermicide"}, "Page 377")
idea("medium", BN, "What does **dynamic equilibrium** mean in a community?", "Numbers rise and fall a little around a steady level",
     "Births and arrivals **balance** deaths and departures.",
     {"Numbers stay exactly the same every day": "is wrong because there are small changes", "Numbers keep on rising for ever": "is not possible in nature", "All the species have equal numbers": "is wrong because prey outnumber predators"}, "Page 375")
idea("medium", BN, "Why has the **human** population grown so fast in the last two hundred years?", "Better medicine and food have cut the death rate",
     "More children now live to become **adults**.",
     {"People now have more children than ever before": "is wrong because birth rates have mostly fallen", "People now live without needing much food": "is not true", "All the diseases that kill people have been wiped out": "is not true"}, "Page 376")
idea("medium", PS, "The population pyramid of a country has a **narrow base** and a wide top. Which problem is the country likely to face?", "Too few workers to support many old people",
     "A narrow base means that **few children** are being born.",
     {"Too few schools for its many children": "is a problem when the base is wide", "Too many births for its hospitals": "is a problem when the base is wide", "Too many young people leaving school to look for jobs": "is a problem when the base is wide"}, "Pages 369 and 377")

# ======================= HARD =======================
calc("hard", BN, "In one year there were **5,000** live births in a district, and **350** of the babies died before the age of one. What is the infant mortality rate per 1,000?", "70",
     "Rate = $\\dfrac{350}{5000} \\times 1000 = 70$ per 1,000 live births.",
     {"7": (F(35000, 5000), "gives the percentage"), "35": (F(350, 10), "divides 350 by 10"), "14": (F(5000, 350), "divides the births by the deaths")}, F(350, 5000) * 1000, rounded=True)
idea("hard", BN, "Foreign fish are put into a lake to give people more food. A few years later many **native fish** have disappeared. What is the best explanation?", "The new fish ate or out-competed the native fish",
     "They had few **natural enemies** in the lake, so their number rose quickly.",
     {"The native fish changed into the new kind": "is not possible", "The lake had too much food for the native fish": "is not harmful", "The new fish took all the salt out of the water": "is not true"}, "Pages 375-376")
idea("hard", BN, "A farmer sprays an insecticide that kills both aphids and **ladybirds** (which eat aphids). Later there are more aphids than before. Why?", "Aphids breed faster and their enemies are gone",
     "This shows how spraying can upset the **balance** of nature.",
     {"Insecticide is food for aphids": "is not true", "Dead ladybirds turn into aphids": "is not possible", "Ladybirds breed faster than aphids": "is wrong because aphids breed faster"}, "Pages 374-375")
calc("hard", BN, "The population of a city grows by **5%** of its present size each year. It has **4 million** people now. Using this simple growth, how many **million** people will it have after 6 years?", "5.2",
     "Yearly increase = $0.05 \\times 4 = 0.2$ million. After 6 years: $4 + 6 \\times 0.2 = 5.2$ million.",
     {"4.2": (F(42, 10), "adds the increase for one year only"), "1.2": (F(12, 10), "gives the increase only"), "24": (4 * 6, "multiplies 4 by 6")}, 4 + 6 * F(5, 100) * 4)
idea("hard", BC, "After a **vasectomy**, a man still has a deep voice and facial hair. Why?", "His testes still release testosterone into the blood",
     "Only the **sperm ducts** are cut. Hormones travel in the blood, not in the ducts.",
     {"His sperms still reach the outside": "is wrong because the ducts are cut", "His prostate gland makes the hormone": "is wrong because the testes make it", "His voice and hair do not depend on hormones": "is wrong because testosterone brings them about"}, "Pages 377 and 399")
idea("hard", BC, "Which method would suit a couple who want no children **now** but may want some **in three years**?", "Contraceptive implant or IUD",
     "Its effect ends when it is **removed** by a health worker.",
     {"Vasectomy": "is very hard to reverse", "Tubal ligation": "is very hard to reverse", "Removal of the uterus": "cannot be reversed"}, "Pages 377-378")
idea("hard", BN, "Two villages each have 1,000 people. Village X has 300 women aged 15 to 45, and village Y has 120. Both have the same **number of children per woman**. Which population will grow faster, and why?", "X, because more women can bear children",
     "Births depend on the number of women of **child-bearing** age, not only on the total population.",
     {"Y, because it has more older people": "is wrong because older people do not add births", "Y, because fewer women means more food": "is not what controls the births here", "Both equally, because the totals are the same": "ignores the ages of the people"}, "Pages 376-377")

paper.write(sys.argv[1])
