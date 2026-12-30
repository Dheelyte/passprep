r"""SS1 Micro-organisms and their benefits questions (Modern Biology, Chapter 8, pages 164-178).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss1-micro-organisms-and-their-benefits.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Micro-organisms and Health")
calc, idea = paper.calc, paper.idea

MA, BM = "Micro-organisms around us", "Benefits of micro-organisms"

# ======================= EASY =======================
idea("easy", MA, "What are **micro-organisms**?", "Living things too small to be seen with the naked eye",
     "We need a **microscope** to see them. Bacteria, many fungi, protozoa and viruses are studied as microbes.",
     {"Any animals that cause disease": "is wrong because many microbes are harmless and some large animals cause disease", "Small insects that live in the soil": "is wrong because insects can be seen without a microscope", "Plants that have no leaves": "is wrong because microbes are not plants"}, "Page 164")
idea("easy", MA, "Where can micro-organisms be found?", "In air, water, soil and our bodies",
     "They live almost **everywhere**.",
     {"Only in dirty water": "is wrong because they are also in clean-looking places", "Only inside the bodies of sick people": "is wrong because healthy people carry many microbes", "Only in soil": "is wrong because they are in many other places"}, "Page 164")
idea("easy", MA, "Growing micro-organisms in a prepared food in the laboratory is called", "culturing",
     "The food is called a **culture medium**. It is often agar jelly with nutrients.",
     {"grafting": "is a way of joining plants", "vaccination": "protects a person against a disease", "staining": "is adding dye to make cells easier to see"}, "Pages 164-165")
idea("easy", BM, "Which micro-organism is used to make **bread rise**?", "Yeast",
     "**Yeast** ferments sugar and gives off carbon dioxide.",
     {"*Plasmodium*": "causes malaria", "*Rhizobium*": "fixes nitrogen in root nodules", "*Penicillium*": "is used to make penicillin"}, "Page 176")
idea("easy", BM, "Which drug is obtained from a **mould**?", "Penicillin",
     "**Penicillin** comes from *Penicillium* and kills many bacteria.",
     {"Quinine": "comes from the bark of a tree", "Aspirin": "is made from chemicals", "Insulin": "is a hormone, not a product of a mould in nature"}, "Page 177")
idea("easy", BM, "Bacteria are used to turn milk into", "yoghurt",
     "Lactic acid bacteria make the milk **sour and thick**.",
     {"palm wine": "is made from the sap of palm trees", "bread": "is made from flour", "vinegar": "is made from alcohol"}, "Page 176")
idea("easy", MA, "What is a **colony** of bacteria?", "A visible group grown from one cell",
     "The cells are too small to see one by one, but **millions** together can be seen on agar.",
     {"A dish used to grow bacteria": "is a petri dish", "A single very large bacterium": "is wrong because a colony has very many cells", "A liquid food for bacteria": "is called broth"}, "Page 165")
idea("easy", BM, "Which organisms turn dead leaves into **humus**?", "Bacteria and fungi",
     "They are **decomposers**.",
     {"Viruses": "can multiply only inside living cells", "Mosses and ferns": "make their own food", "Houseflies": "may lay eggs in waste but are not the main decomposers"}, "Page 175")

# ======================= MEDIUM =======================
idea("medium", MA, "Why can **viruses** not be grown on ordinary nutrient agar?", "They multiply only inside living cells",
     "They are grown in **fertile eggs** or in cultures of living cells.",
     {"They need sunlight to grow": "is wrong because they do not photosynthesise", "They are killed by water": "is wrong because water does not kill them", "They are too large for the dish": "is wrong because viruses are the smallest microbes"}, "Pages 164 and 167")
idea("medium", MA, "What is **agar** used for in a culture medium?", "To make it set like jelly",
     "**Agar** comes from seaweed. The food for the microbes is added to it.",
     {"To kill unwanted microbes": "is wrong because agar does not kill microbes", "To give the bacteria oxygen": "is wrong because agar does not supply oxygen", "To stain the bacteria": "is done with dyes"}, "Pages 164-165")
idea("medium", MA, "Six dishes of sterile agar were opened in different places, but one was **never opened**. What is the unopened dish for?", "As a control, to show that the agar was sterile",
     "If nothing grows in it, the microbes in the other dishes came from the **places tested**.",
     {"To grow the largest colony": "is wrong because nothing should grow in it", "To keep the other dishes cool": "is not its purpose", "To keep some agar ready in case another dish breaks": "is not its purpose in the experiment"}, "Page 168")
idea("medium", MA, "Why is a wire loop held in a **flame** before it is used to pick up bacteria?", "To kill any microbes already on it",
     "This is **sterilising**. It keeps unwanted microbes out of the culture.",
     {"To make the bacteria stick to it": "is not the reason", "To make it bend easily": "is not the reason", "To feed the bacteria with carbon": "is wrong because the loop gives no food"}, "Page 166")
idea("medium", MA, "A bacterium shaped like a **rod** is called a", "bacillus",
     "Bacteria are grouped by shape. Rods are **bacilli**.",
     {"coccus": "is round", "spirillum": "is spiral", "vibrio": "is curved like a comma"}, "Page 170")
idea("medium", MA, "Many microbes live on our skin and in our intestine **without harming us**. How do they help?", "They leave little room or food for harmful microbes",
     "These are our normal **microflora**. Some in the intestine also make vitamins.",
     {"They digest the skin": "would be harmful", "They make all the food that the body needs to live": "is wrong because we still have to eat", "They turn into white blood cells": "is not possible"}, "Page 171")
idea("medium", BM, "How do micro-organisms help in **sewage treatment**?", "They break down waste into harmless substances",
     "**Bacteria** feed on the organic matter. The dried sludge can be used as fertiliser.",
     {"They filter out stones and sand": "is done by screens and settling", "They add oxygen to the waste": "is wrong because many of them use oxygen", "They make the waste more poisonous": "is the opposite of what happens"}, "Pages 175-176")
idea("medium", BM, "Fresh **palm sap** left in a pot becomes alcoholic after some time. Why?", "Wild yeast ferments the sugar in it",
     "The bubbles seen are **carbon dioxide**.",
     {"The pot gives out alcohol": "is wrong because the pot has none", "Sunlight changes water to alcohol": "is not possible", "The sap absorbs alcohol from the air": "is wrong because air has no alcohol to give"}, "Page 178")
idea("medium", BM, "How does ***Rhizobium*** help a cowpea plant?", "It changes nitrogen gas into a form the plant can use",
     "The bacteria live in the **root nodules** and get sugar from the plant.",
     {"It protects the leaves from insects": "is wrong because it lives in the roots", "It absorbs sunlight for the roots": "is wrong because it does not photosynthesise", "It breaks up the stem to form humus": "is the work of decomposers"}, "Page 177")
idea("medium", BM, "Which pair of product and **raw material** is correct?", "Cheese - milk",
     "Bacteria **sour** the milk before the solid part is made into cheese.",
     {"Beer - palm sap": "is wrong because beer is made from cereal grain", "Vinegar - milk": "is wrong because vinegar is made from alcohol", "Bread - sour milk": "is wrong because bread is made from flour"}, "Page 176")
idea("medium", BM, "Some bacteria can feed on **crude oil**. How could they be useful in Nigeria?", "To clean up oil spills",
     "They break the oil down into **harmless** substances such as carbon dioxide and water.",
     {"To make more crude oil": "is wrong because they use up the oil", "To mine coal": "is not what these bacteria do", "To make soap from sand": "is not possible"}, "Page 179")

# ======================= HARD =======================
calc("hard", MA, "Bacteria in warm milk divide every **30 minutes**. How many **hours** will it take 50 bacteria to become 1,600?", "2.5",
     "$1600 \\div 50 = 32 = 2^5$, so there are 5 divisions. $5 \\times \\dfrac{1}{2} = 2.5$ hours.",
     {"16": (16, "takes 32 as the number of divisions"), "5": (5, "gives the number of divisions, not the hours"), "2": (2, "counts one division too few")}, F(5, 2))
idea("hard", MA, "A bacterial population in a closed flask grows fast and then **stops growing**. Which is the best explanation?", "Food runs short and wastes build up",
     "This is the **stationary phase**. As many cells die as are formed.",
     {"The cells have become too large to divide": "is wrong because their size does not keep increasing", "The cells have turned into viruses": "is not possible", "The flask has become too light": "has no effect on the bacteria"}, "Page 174")
calc("hard", MA, "**0.1 cm³** of a sample that had been diluted **1,000 times** gave 45 colonies on agar. How many living bacteria were in 1 cm³ of the original sample?", "450,000",
     "0.1 cm³ gave 45, so 1 cm³ of the diluted sample has 450. Multiply by the dilution: $450 \\times 1000 = 450000$.",
     {"45,000": (45 * 1000, "forgets that only 0.1 cm³ was used"), "4,500": (4500, "uses a dilution of 10 instead of 1,000"), "450": (450, "forgets the dilution")}, 45 * 10 * 1000)
idea("hard", MA, "A disc soaked in penicillin was placed on agar covered with bacteria. After two days there was a **clear ring** round the disc. What does the ring show?", "Penicillin spread out and stopped the bacteria from growing",
     "The **wider** the clear ring, the more the bacteria are affected by the drug.",
     {"The bacteria were attracted to the disc": "is wrong because no bacteria are seen near it", "The bacteria ate the agar round the disc": "is wrong because the ring is clear of bacteria, not of agar", "Penicillin is food for the bacteria": "is wrong because growth would then be thicker near the disc"}, "Page 192")
idea("hard", BM, "Why is it cheaper to make human **insulin** using bacteria than to take it from animals?", "Bacteria with the human gene multiply fast in large tanks",
     "The insulin gene is put into the bacteria by **genetic engineering**. The insulin is also the same as our own.",
     {"Bacteria make insulin naturally in soil": "is wrong because they need the human gene", "Animals do not make any insulin": "is wrong because pigs and cattle make it", "Bacteria need no food at all": "is wrong because they must be fed"}, "Page 177")
idea("hard", MA, "Which test would show that a bacterium is an **obligate anaerobe**?", "It grows deep in the agar but not on the surface",
     "**Oxygen** at the surface stops it from growing.",
     {"It grows only on the surface": "shows that it needs oxygen", "It grows equally well everywhere": "shows that it can live with or without oxygen", "It does not grow anywhere": "gives no information about oxygen"}, "Page 168")
idea("hard", BM, "Yeast can be grown as a source of protein (**single-cell protein**). Which is the best reason for doing this?", "It makes much more protein in a day than the same mass of cattle",
     "It also grows on **cheap wastes** and needs little space.",
     {"It tastes better than meat to most people": "is wrong because taste is one of the problems", "It contains no other food substances": "is wrong because it has vitamins too", "It grows without any source of carbon": "is wrong because yeast must be fed"}, "Page 176")

paper.write(sys.argv[1])
