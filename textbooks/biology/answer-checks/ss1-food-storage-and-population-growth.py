r"""SS1 Food production, storage and population growth questions (Modern Biology, Chapter 4, pages 78-88).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss1-food-storage-and-population-growth.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Biology and Agriculture")
calc, idea = paper.calc, paper.idea

FS, PG = "Food production and storage", "Population growth and food supply"

# ======================= EASY =======================
idea("easy", FS, "Which method is used to preserve fish by coating it with **sodium chloride**?", "Salting",
     "The **salt** draws water out of the fish and out of any microbes on it.",
     {"Canning": "uses heat and airtight tins", "Freezing": "uses very low temperature", "Smoking": "uses heat and chemicals in wood smoke"}, "Page 80")
idea("easy", FS, "What causes most food to **spoil**?", "Bacteria and fungi",
     "These **micro-organisms** feed on the food and break it down.",
     {"Sunlight only": "may affect food but is not the main cause", "Viruses only": "do not grow on dead food", "Nitrogen in the air": "does not make food decay"}, "Page 79")
idea("easy", FS, "Why is **maize dried** before it is stored?", "To remove water that microbes need",
     "Dry grain does not **germinate** or become mouldy easily.",
     {"To make it sweeter": "is not the reason", "To add vitamins to it": "is wrong because drying adds none", "To make the grains larger and heavier": "is wrong because they shrink a little and lose mass"}, "Page 79")
idea("easy", FS, "What does a **refrigerator** do to the bacteria in food?", "Slows down their growth",
     "Most of the bacteria are still alive and will grow again when the food becomes **warm**.",
     {"Kills all of them at once": "is wrong because low temperature does not kill them all", "Makes them grow faster": "is wrong because warmth does that", "Changes them into fungi": "is not possible"}, "Page 79")
idea("easy", FS, "Heating milk to about **72 °C for 15 seconds** and cooling it quickly is called", "pasteurisation",
     "It kills most **harmful bacteria** but does not change the taste much.",
     {"fermentation": "is the use of microbes to change food", "irradiation": "is the use of radiation to kill microbes", "refrigeration": "is storage at low temperature"}, "Page 80")
idea("easy", PG, "What happens to a population when the **birth rate** is higher than the death rate?", "It increases",
     "More people are **added** than are lost.",
     {"It decreases": "happens when the death rate is higher", "It stays the same": "happens when the two rates are equal", "It dies out": "happens only if deaths are higher for a long time"}, "Page 82")
idea("easy", PG, "The severe lack of food over a large area is called", "famine",
     "**Famine** may be caused by drought, war, floods or crop pests.",
     {"epidemic": "is the rapid spread of a disease", "immunity": "is the ability to resist a disease", "migration": "is the movement of people or animals"}, "Page 85")
idea("easy", FS, "Which pest commonly attacks **stored beans and maize**?", "Weevil",
     "**Weevils** lay eggs in the grain, and the larvae eat it from inside.",
     {"Mosquito": "feeds on blood and plant juices", "Tsetse fly": "feeds on blood", "Termite": "mainly attacks wood"}, "Page 81")

# ======================= MEDIUM =======================
idea("medium", FS, "How does a strong **sugar solution** preserve fruit in jam?", "It draws water out of microbes by osmosis",
     "Without enough **water**, bacteria and fungi cannot grow.",
     {"It feeds the microbes until they burst": "is wrong because the microbes lose water", "It freezes the fruit": "is wrong because jam is kept at room temperature", "It adds oxygen to the fruit": "is wrong because sugar does not add oxygen"}, "Page 80")
idea("medium", FS, "Why does food in a sealed **tin** keep for years?", "Heat kills the microbes and no new ones can enter",
     "The tin is also **airtight**, so the food is not oxidised.",
     {"The metal gives off a gas that kills microbes": "is wrong because it does not", "The food is kept frozen inside the tin": "is wrong because tins are kept at room temperature", "The food is no longer food for microbes": "is wrong because it spoils once the tin is opened"}, "Page 80")
idea("medium", FS, "Why is cassava **soaked and fermented** when making garri or fufu?", "To remove poisonous cyanide compounds",
     "**Fermentation** also gives the food its sour taste.",
     {"To increase the amount of protein in it": "is wrong because cassava stays low in protein", "To turn its starch into fat": "is not what happens", "To kill weevils": "is not the purpose"}, "Page 80")
idea("medium", FS, "How does **vinegar** preserve vegetables?", "It makes them too acidic for most microbes",
     "Vinegar contains **ethanoic acid**, which stops many enzymes of microbes from working.",
     {"It removes all the air": "is wrong because vinegar does not remove air", "It heats them to 100 °C": "is wrong because pickling need not use heat", "It dries them completely": "is wrong because pickled food stays wet"}, "Page 80")
idea("medium", FS, "Which method would best keep **fresh meat** unchanged for six months?", "Freezing at −18 °C",
     "Microbes and enzymes almost **stop working** at this temperature.",
     {"Keeping it in a cool cupboard": "would let it spoil in a day or two", "Refrigerating at 4 °C": "keeps meat for only a few days", "Wrapping it in paper": "does not stop microbes"}, "Pages 79-80")
idea("medium", FS, "Which step increases food production **without** using more land?", "Planting improved, high-yielding varieties",
     "Plant breeders **select and cross** plants that give more food and resist disease.",
     {"Clearing more forest": "uses more land", "Draining a swamp to make a farm": "uses more land", "Leaving the farm fallow for ten years": "stops production on that land"}, "Pages 78-79")
idea("medium", PG, "Why did the world's population begin to grow so **quickly** in the last two centuries?", "Better health care and food lowered the death rate",
     "**Vaccines**, clean water and drugs saved many lives, but births stayed high.",
     {"The birth rate dropped sharply": "would slow the growth", "People moved from villages to towns": "does not change the total", "The land area of the Earth increased": "is wrong because it did not"}, "Page 82")
idea("medium", PG, "What does a population pyramid with a very **wide base** show?", "There are many young people",
     "This is usual in countries with a **high birth rate**.",
     {"There are many old people": "would make the top wide", "The birth rate is very low": "would make the base narrow", "There are more men than women": "is shown by comparing the two sides"}, "Pages 82-83")
idea("medium", PG, "Which factor can help to **slow down** rapid human population growth?", "Family planning",
     "Education, especially of girls, and **later marriage** also reduce the birth rate.",
     {"Early marriage": "tends to raise the number of births", "Better control of malaria": "lowers the death rate, although it is a good thing", "Larger family size": "raises the birth rate"}, "Pages 83-84")
idea("medium", PG, "How does **storing** surplus grain help a country?", "It supplies food when harvests are poor",
     "**Silos** also prevent waste and help to keep prices steady.",
     {"It makes the next harvest larger": "is wrong because storage does not affect growth", "It raises the birth rate": "is not a direct result", "It makes farmland unnecessary": "is wrong because grain must still be grown"}, "Pages 81 and 85")
calc("medium", PG, "A town of 40,000 people has **1,400 births** and **600 deaths** in a year. Nobody moves in or out. What is the percentage growth for the year?", "2%",
     "Increase = $1400 - 600 = 800$. Growth = $\\dfrac{800}{40000} \\times 100 = 2\\%$.",
     {"3.5%": (Q(F(1400, 40000) * 100, "%"), "uses births only"), "5%": (Q(F(2000, 40000) * 100, "%"), "adds the deaths instead of taking them away"), "1.5%": (Q(F(600, 40000) * 100, "%"), "uses deaths only")}, Q(F(1400 - 600, 40000) * 100, "%"))

# ======================= HARD =======================
idea("hard", FS, "Milk was treated in four ways and left in a warm room. Which sample will turn sour **last**?", "Boiled, then sealed in a sterile bottle",
     "Boiling kills most microbes, and the **sealed** sterile bottle keeps new ones out.",
     {"Boiled, then left open": "is wrong because microbes fall in from the air", "Not boiled, but sealed": "is wrong because the microbes are already in the milk", "Not boiled and left open": "will turn sour first"}, "Page 81")
idea("hard", FS, "Vegetables are dipped in **boiling water for a minute** (blanched) before they are frozen. Why?", "To destroy enzymes that would spoil the colour and flavour",
     "Freezing only slows the **enzymes** down. The heat also kills many microbes.",
     {"To cook them completely": "is wrong because one minute is too short", "To add minerals to them": "is wrong because some are lost to the water", "To help ice crystals to grow larger": "is not wanted, because large crystals damage the food"}, "Page 80")
idea("hard", FS, "Rats, weevils and mould each attack a store of maize. Which plan deals with **all three**?", "Dry the grain well, fumigate it and use a rat-proof silo",
     "**Drying** stops mould, fumigation kills weevils, and the silo keeps out rats.",
     {"Keep a cat and sprinkle water on the grain": "is wrong because water helps mould to grow", "Dry the grain and leave it in open baskets": "lets in rats and weevils", "Keep the grain warm and damp in a closed room": "helps mould and weevils"}, "Page 81")
idea("hard", PG, "Food production in a country rises by **2%** a year while the population rises by **3%** a year. What will happen to the food available to each person?", "It will fall slowly",
     "The food is shared among a number of people that is growing **faster** than the food.",
     {"It will rise slowly": "would need food to grow faster than the population", "It will stay the same": "would need equal rates", "It will double in a year": "is wrong because the changes are small"}, "Pages 82 and 84-85")
calc("hard", PG, "A population is **2 million** and grows by 3% each year. What will it be after **2 years**?", "2,121,800",
     "After 1 year: $2000000 \\times 1.03 = 2060000$. After 2 years: $2060000 \\times 1.03 = 2121800$.",
     {"2,120,000": (2000000 + 2 * 60000, "adds 3% of the first population twice"), "2,060,000": (2060000, "is the population after one year"), "2,180,000": (2000000 + 180000, "adds 9% instead of finding 3% twice")}, F(2000000) * F(103, 100) ** 2)
idea("hard", PG, "Country X has low birth and death rates. Country Y has a **high birth rate and a falling death rate**. Which statement is correct?", "Y will grow faster than X",
     "The **gap** between births and deaths decides how fast a population grows.",
     {"X will grow faster than Y": "is wrong because the gap in X is small", "Both will grow at the same rate": "is wrong because the gaps differ", "Y will get smaller": "is wrong because births are more than deaths"}, "Pages 82-83")
idea("hard", PG, "Why may a country be **short of food** even when its farms produce enough for everyone?", "Much of it spoils or cannot be moved to where it is needed",
     "Poor **roads, storage and packaging** waste a large part of the harvest. Some people also cannot afford to buy food.",
     {"Food loses its energy when it is harvested": "is wrong because the energy stays in the food", "People in towns do not need food": "is wrong because everyone does", "Crops cannot be stored in the tropics": "is wrong because they can be stored with care"}, "Pages 81 and 84-85")

paper.write(sys.argv[1])
