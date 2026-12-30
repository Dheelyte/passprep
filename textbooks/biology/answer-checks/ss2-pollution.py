r"""SS2 Pollution questions (Modern Biology, Chapter 7, pages 148-156).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss2-pollution.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Ecological Management")
calc, idea = paper.calc, paper.idea

PO = "Pollution"

# ======================= EASY =======================
idea("easy", PO, "What is **pollution**?", "The adding of harmful things to the environment",
     "**Pollutants** may be substances, such as smoke and oil, or forms of energy, such as noise and heat.",
     {"The planting of trees in a bare area": "is afforestation", "The wise use of natural resources": "is conservation", "The natural change of one community to another": "is succession"}, "Page 148")
idea("easy", PO, "Which of these is an **air** pollutant?", "Carbon monoxide",
     "**Carbon monoxide** is a poisonous gas from engines and generators.",
     {"Oxygen": "is a normal and useful gas", "Nitrogen": "is the main gas in clean air", "Argon": "is a harmless gas found in clean air"}, "Page 148")
idea("easy", PO, "Which waste is **biodegradable**?", "Banana peel",
     "**Biodegradable** waste is broken down by bacteria and fungi.",
     {"Plastic bottle": "does not decay", "Glass jar": "does not decay", "Polythene bag": "does not decay for a very long time"}, "Page 148")
idea("easy", PO, "Which form of pollution can damage a person's **hearing**?", "Noise pollution",
     "Loud **noise** from machines, generators and loudspeakers harms the ear over time.",
     {"Thermal pollution": "is the heating of water bodies", "Oil pollution": "harms water and land", "Soil pollution": "harms the land"}, "Pages 150-151")
idea("easy", PO, "**Oil spills** are a serious problem in which part of Nigeria?", "The Niger Delta",
     "This is where most of the country's **crude oil** is produced.",
     {"The Jos Plateau": "had tin mining, not oil production", "The Chad Basin": "is not where most oil is produced", "The Sokoto Plains": "are not a major oil-producing area"}, "Page 153; WAEC syllabus, Section A")
idea("easy", PO, "Which disease can be spread by water polluted with **sewage**?", "Typhoid",
     "**Sewage** may contain the germs of typhoid, cholera and dysentery.",
     {"Malaria": "is spread by mosquitoes", "Rickets": "is caused by lack of vitamin D or calcium", "Goitre": "is caused by lack of iodine"}, "Page 152")
idea("easy", PO, "Which gas dissolves in rain to form **acid rain**?", "Sulphur (IV) oxide",
     "It comes mainly from burning coal and oil that contain **sulphur**.",
     {"Oxygen": "does not make rain acidic", "Nitrogen gas": "does not make rain acidic by itself", "Hydrogen": "is not a common air pollutant"}, "Page 149")
idea("easy", PO, "What is the main **source** of carbon monoxide in busy cities?", "Motor vehicles",
     "It forms when fuel burns with **too little air**.",
     {"Green plants": "give out oxygen in light", "Sewage": "pollutes water", "Fertilisers": "pollute water and soil"}, "Page 148")

# ======================= MEDIUM =======================
idea("medium", PO, "Why is **carbon monoxide** so dangerous to breathe?", "It stops haemoglobin from carrying oxygen",
     "The **brain** may be damaged within minutes.",
     {"It burns a hole in the lungs": "is wrong because it does not burn tissue", "It turns all of the blood into water": "is not possible", "It makes the blood clot at once": "is not its effect"}, "Pages 148-149")
idea("medium", PO, "What does the **ozone layer** do?", "It absorbs harmful ultraviolet rays from the sun",
     "Chemicals called **CFCs** have damaged it.",
     {"It keeps all the oxygen from escaping into space": "is not its function", "It makes rain fall": "is not its function", "It stops noise from aircraft": "is not its function"}, "Page 150")
idea("medium", PO, "**Eutrophication** of a lake is caused mainly by", "nitrates and phosphates",
     "These act as **fertilisers** and make algae grow too fast.",
     {"sand and gravel": "do not feed algae", "salt and sugar": "are not the usual cause", "smoke and dust": "are mainly air pollutants"}, "Page 153")
idea("medium", PO, "How does an **oil film** on a pond harm water animals?", "It keeps oxygen from dissolving in the water",
     "It also cuts down the **light** for water plants and clogs gills and feathers.",
     {"It makes the water boil on very hot, sunny days": "is not true", "It adds too much oxygen": "is the opposite of its effect", "It turns the water into acid": "is not its main effect"}, "Pages 153-154")
idea("medium", PO, "Lichens **do not grow** on trees near a busy factory. What does this suggest?", "The air contains sulphur (IV) oxide",
     "Lichens are very sensitive to this gas, so they are used as **indicators** of clean air.",
     {"The trees are too old": "is not the usual reason", "The soil does not contain enough nitrogen": "is wrong because lichens do not get food from the soil", "The air has too much oxygen": "is wrong because oxygen does not harm them"}, "Pages 149 and 154")
idea("medium", PO, "Why is **hot water** from a power station a pollutant when it enters a river?", "Warm water holds less oxygen",
     "Fish may die, or move away. This is **thermal** pollution.",
     {"Warm water is always poisonous": "is wrong because it contains no poison", "Warm water holds more salt than the sea": "is not true", "Warm water stops the river from flowing": "is not true"}, "Pages 152-153")
idea("medium", PO, "Which action would reduce **air pollution** in a town?", "Keeping vehicle engines in good condition",
     "A well-kept engine burns its fuel **completely** and gives off less soot and carbon monoxide.",
     {"Burning refuse in the open": "adds smoke to the air", "Cutting down roadside trees": "removes plants that clean the air", "Using more generators": "adds more fumes"}, "Page 155")
idea("medium", PO, "Which substance from old paint and leaded petrol can damage the **brain of a child**?", "Lead",
     "**Lead** builds up in the body because it is not easily removed.",
     {"Iron": "is needed by the body for haemoglobin", "Calcium": "is needed for bones", "Carbon": "is not the metal in old paint"}, "Page 150")
idea("medium", PO, "What is the best way to deal with **plastic** waste?", "Collect and recycle it",
     "Plastics do not decay, and **burning** them gives off poisonous fumes.",
     {"Bury it in the farm": "is wrong because it stays in the soil for many years", "Throw it into the lagoon": "harms fish and turtles", "Burn it in the compound": "makes poisonous smoke"}, "Pages 148 and 156-159")
idea("medium", PO, "How does the **dumping of refuse** in gutters lead to disease?", "Blocked water becomes a breeding place for mosquitoes",
     "It also causes **flooding** when it rains.",
     {"The refuse turns into viruses": "is not possible", "The gutters produce carbon monoxide": "is wrong because this gas comes from burning", "The water becomes too pure to drink": "is not true"}, "Pages 155 and 193-197")
idea("medium", PO, "Which list contains only **water** pollutants?", "Crude oil, sewage, mercury waste",
     "All of these harm **water life** and may harm people who use the water.",
     {"Noise, soot, dust": "are mainly air pollutants", "CFCs, smoke, carbon monoxide": "are air pollutants", "Oxygen, carbon dioxide, plankton": "are normal in water"}, "Pages 151-154")

# ======================= HARD =======================
idea("hard", PO, "The amount of **DDT** in lake water is tiny, but fish-eating birds contain millions of times more. Which statement explains this?", "DDT is stored in fat and builds up along the food chain",
     "Each animal eats many smaller ones and keeps the **DDT** from all of them.",
     {"Birds drink large amounts of lake water": "adds very little DDT", "DDT is made in the bodies of birds": "is wrong because it is a man-made chemical", "DDT breaks down quickly in fish": "is wrong because it lasts for years"}, "Page 153")
idea("hard", PO, "Samples from two streams were kept for five days. Stream P used **2 mg** of oxygen per litre and stream Q used **45 mg**. What does this show?", "Q has far more organic waste than P",
     "This is the **biochemical oxygen demand** (BOD). Bacteria use more oxygen when there is more waste to break down.",
     {"P has far more organic waste than Q": "is the wrong way round", "Q is safer to drink than P": "is wrong because a high BOD means polluted water", "Both streams are equally clean": "is wrong because the values differ greatly"}, "Page 153")
idea("hard", PO, "After **fertiliser** ran into a pond, these events took place. Which order is correct?", "Algae grow, algae die, bacteria multiply, oxygen falls, fish die",
     "The fish die because the **bacteria** use up the oxygen, not because the fertiliser poisons them.",
     {"Fish die, algae grow, oxygen falls, bacteria multiply, algae die": "is wrong because the fish die last", "Bacteria multiply, algae grow, fish die, algae die, oxygen falls": "is wrong because the algae grow first", "Oxygen falls, fish die, algae die, algae grow, bacteria multiply": "is wrong because oxygen falls only after the bacteria multiply"}, "Page 153")
idea("hard", PO, "**Acid rain** falls on a forest far from any factory. How can this happen?", "Wind carries the polluting gases for long distances",
     "For this reason countries must **work together** to control air pollution.",
     {"The trees make sulphur (IV) oxide": "is not true", "Rain is strongly acidic everywhere": "is wrong because clean rain is only very slightly acidic", "The forest soil turns to gas": "is not possible"}, "Page 149")
idea("hard", PO, "Oil-eating **bacteria** already live in the sea. Why was fertiliser sprayed on beaches after an oil spill?", "To help the bacteria multiply faster",
     "Oil has plenty of carbon but little **nitrogen and phosphorus**, which bacteria also need.",
     {"To dissolve the oil in the sand": "is wrong because fertiliser does not dissolve oil", "To feed the sea birds": "is wrong because birds do not eat fertiliser", "To kill all the bacteria": "is the opposite of the aim"}, "Page 155")
idea("hard", PO, "Why do people exposed to **radiation** sometimes have children with disorders?", "Radiation can change the genes in sex cells",
     "Such a change is a **mutation**, and it can be passed on.",
     {"Radiation makes the parents forget to eat well": "is not the reason", "Radiation is caught like an infection": "is wrong because it is not a germ", "Radiation removes all the blood from the body": "is not true"}, "Page 151")
idea("hard", PO, "A factory wants to keep running but must **stop polluting** a river. Which is the best step?", "Treat the waste before it leaves the factory",
     "**Poisons** can be removed and organic matter broken down in tanks first.",
     {"Pour the waste in only at night": "does not reduce the pollution", "Add clean water and pour it all in": "spreads the same amount of poison", "Move the pipe further down the river": "moves the problem to other people"}, "Pages 152 and 156")

paper.write(sys.argv[1])
