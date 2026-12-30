r"""SS1 Living things and the scientific method questions (Modern Biology, Chapter 1, pages 4-8, and Chapter 2, pages 34-39).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss1-living-things-and-scientific-method.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Concept of Living Things")
calc, idea = paper.calc, paper.idea

SM, CH, DF, LO = "Biology and the scientific method", "Characteristics of living things", "Differences between plants and animals", "Levels of organisation"

# ======================= EASY =======================
idea("easy", SM, "What is **biology**?", "The study of living things",
     "The word comes from the Greek *bios* (life) and *logos* (study).",
     {"The study of matter and its changes": "describes chemistry", "The study of the Earth's rocks": "describes geology",
      "The study of heat, light and sound": "describes part of physics"}, "Page 5")
idea("easy", SM, "Which branch of biology deals with **plants**?", "Botany",
     "The two main branches of biology are **botany** (plants) and **zoology** (animals).",
     {"Zoology": "is the study of animals", "Ecology": "is the study of living things and their surroundings", "Genetics": "is the study of heredity"}, "Page 5")
idea("easy", CH, "Which process do living things use to **release energy** from food?", "Respiration",
     "**Respiration** breaks food down inside the cells and releases its energy.",
     {"Excretion": "gets rid of waste made in the body", "Reproduction": "produces young", "Sensitivity": "is the ability to respond to changes"}, "Page 7")
idea("easy", CH, "A plant shoot bends towards a window. Which characteristic of living things does this show?", "Sensitivity",
     "The shoot detects light and **responds** to it. This is sensitivity, also called irritability.",
     {"Excretion": "is the removal of waste made in the body", "Nutrition": "is taking in or making food", "Reproduction": "is producing new individuals"}, "Pages 4 and 7")
idea("easy", DF, "Why can plants make their own food while animals cannot?", "Plants have chlorophyll",
     "**Chlorophyll** traps light energy, which the plant uses to make food from carbon dioxide and water.",
     {"Plants have roots": "is true of most plants, but roots only take in water and minerals", "Plants do not move about": "is true, but staying still does not make food",
      "Plants have no sense organs": "is true, but it has nothing to do with making food"}, "Pages 7-8")
idea("easy", LO, "What is a group of **similar cells** that do the same work called?", "A tissue",
     "Muscle tissue and epidermis are examples of **tissues**.",
     {"An organ": "is made of several different tissues", "A system": "is made of several organs working together", "An organelle": "is a small structure inside one cell"}, "Page 35")
idea("easy", LO, "Which of these is an **organ**?", "Heart",
     "The **heart** is made of several tissues, such as muscle, nerve and connective tissue, working together.",
     {"Blood": "is a tissue", "Red blood cell": "is a single cell", "Mitochondrion": "is an organelle"}, "Page 35")
idea("easy", CH, "Which word means the **removal of waste** made by processes in the body?", "Excretion",
     "Carbon dioxide and urea are examples of **excretory** wastes.",
     {"Ingestion": "is taking food into the body", "Secretion": "is the release of useful substances, such as enzymes", "Respiration": "is the release of energy from food"}, "Page 7")

# ======================= MEDIUM =======================
idea("medium", SM, "What is a **hypothesis**?", "A possible explanation that can be tested",
     "A scientist first suggests a **hypothesis**, then does experiments to test it.",
     {"A law that has never been wrong": "describes a scientific law, which comes after a great deal of testing",
      "The result of an experiment": "is wrong because the hypothesis comes before the results", "A list of the apparatus used": "is part of the method"}, "Page 4")
idea("medium", SM, "Which is the usual **order** of steps in the scientific method?", "Observation, hypothesis, experiment, conclusion",
     "The scientist notices something, suggests an explanation, tests it, and then decides what the results show.",
     {"Experiment, observation, conclusion, hypothesis": "leaves the explanation until the end, so there is nothing to test", 
      "Hypothesis, conclusion, observation, experiment": "draws a conclusion before testing",
      "Conclusion, experiment, hypothesis, observation": "starts with the conclusion, which should come last"}, "Pages 4 and 8")
idea("medium", SM, "In an experiment to find out if seeds need **water** to germinate, which set-up is the control?", "Dry seeds, with all other conditions the same",
     "Only the factor being tested, **water**, differs. The dry seeds are compared with the moist seeds.",
     {"Moist seeds, kept in a refrigerator": "changes the temperature as well", "Dry seeds, kept in a refrigerator": "changes two factors at once",
      "Moist seeds of a different plant": "changes the kind of seed, so the comparison is not fair"}, "Pages 4 and 6")
idea("medium", CH, "Which of these do all living things do, but a **growing crystal** does not?", "Respire",
     "A crystal grows only because material is added to its **outer surface**. It has no life processes.",
     {"Get bigger": "is something a crystal can also do", "Have a definite shape": "is true of crystals too", "Contain atoms and molecules": "is true of all matter"}, "Page 7")
idea("medium", CH, "How does the growth of a living thing **differ** from that of a crystal?", "New material is made inside its body",
     "A living thing takes in food and builds new material **within** its cells. A crystal gains material on its surface.",
     {"New material is added to its surface": "describes the crystal", "It never stops growing": "is not true of most animals", "It grows without needing any food": "is wrong because living things need food to grow"}, "Page 7")
idea("medium", DF, "Which statement about **growth** is correct?", "Plants grow mainly at the tips of roots and shoots",
     "Growth in plants is mostly at the **tips** and goes on throughout life. In animals it happens in all parts and then stops.",
     {"Animals grow only at the tips of their limbs": "is wrong because growth happens in all parts of an animal", "Plants stop growing after a few weeks": "is wrong because plant growth is not limited",
      "Plants and animals grow in the same way": "is wrong because their growing regions differ"}, "Page 8")
idea("medium", DF, "Which feature is found in **plant cells** but not in animal cells?", "Cellulose cell wall",
     "The **cell wall** is made of cellulose and gives the cell a firm shape.",
     {"Cell membrane": "surrounds every living cell", "Nucleus": "is found in both kinds of cell", "Cytoplasm": "is found in both kinds of cell"}, "Page 8")
idea("medium", LO, "Which list shows the levels of organisation from the **simplest** to the most complex?", "Cell, tissue, organ, system",
     "Cells form tissues, tissues form **organs**, and organs work together in systems.",
     {"Tissue, cell, organ, system": "is wrong because tissues are made of cells", "Cell, organ, tissue, system": "is wrong because organs are made of tissues",
      "System, organ, tissue, cell": "runs from the most complex to the simplest"}, "Pages 34-36")
idea("medium", LO, "Which organism is made of **tissues** but has no true organs?", "Hydra",
     "*Hydra* has a body wall of two layers of cells. It is the usual example of life at the **tissue** level.",
     {"Amoeba": "is a single cell", "Earthworm": "has organs and systems", "Toad": "has organs and systems"}, "Pages 34-36")
idea("medium", LO, "An **onion bulb** is an example of which level of organisation?", "Organ",
     "The bulb is made of several tissues and does the job of **storing food**, so it is an organ.",
     {"Cell": "is only the smallest living part of the bulb", "Tissue": "is one kind of cell doing one job, but the bulb has several", "System": "is made of several organs"}, "Page 35")
idea("medium", SM, "When does a hypothesis become a **theory**?", "When many tests have supported it",
     "A **theory** is backed by evidence from repeated experiments.",
     {"When it is first suggested": "is too early, because nothing has been tested yet", "When it is written in a book": "does not make an idea correct",
      "When one test proves it wrong": "means the hypothesis must be changed or dropped"}, "Page 4")

# ======================= HARD =======================
idea("hard", CH, "A car uses fuel, moves and gives out waste gases. Why is it **not** a living thing?", "It cannot grow or reproduce",
     "Living things show **all** the characteristics of life. A non-living thing may show only one or two.",
     {"It cannot use energy": "is wrong because a car gets energy from its fuel", "It cannot get rid of waste": "is wrong because exhaust gases are waste",
      "It is made of atoms": "is also true of living things"}, "Page 7")
idea("hard", SM, "A student gave plant A light and plant B no light. Plant A was also watered **more often**. What is wrong with this experiment?", "Two factors were changed at once",
     "If plant A grows better, the student cannot tell if **light** or **water** was the cause.",
     {"No plant was left in the dark": "is wrong because plant B had no light", "The plants should not have been watered": "is wrong because both plants need water to live",
      "Plants do not respond to light": "is wrong because plants need light to grow well"}, "Page 4")
idea("hard", SM, "In an experiment, 8 of 10 seeds germinated on wet cotton wool, 0 of 10 on dry cotton wool, and 5 of 10 under water. Which conclusion fits these results **best**?",
     "Seeds need water, but too much slows germination",
     "No dry seeds germinated, so water is needed. Fewer germinated **under water**, probably because they had less air.",
     {"Seeds germinate best without water": "is wrong because none of the dry seeds germinated", "The more water, the better the germination": "is wrong because fewer seeds germinated under water",
      "Water has no effect on germination": "is wrong because the three results are very different"}, "Page 6")
idea("hard", LO, "Which is a **disadvantage** of having a complex, many-celled body?", "The cells depend on one another to survive",
     "Specialised cells cannot live alone. If one organ fails, the **whole body** may suffer.",
     {"Different cells can do different jobs": "is an advantage, called division of labour", "The body can grow larger": "is an advantage",
      "Reproduction does not destroy the parent": "is an advantage"}, "Page 35")
idea("hard", LO, "Why does a large animal need a **transport system**, while *Amoeba* does not?", "Its surface area is small for its volume",
     "As a body gets bigger, its volume grows faster than its surface. **Diffusion** through the surface is then too slow to supply every cell.",
     {"Its surface area is large for its volume": "describes a tiny organism such as *Amoeba*", "Its cells do not need oxygen": "is wrong because all its cells respire",
      "Its cells are much bigger": "is wrong because large animals have more cells, not much bigger ones"}, "Page 35")
idea("hard", DF, "Which statement about **respiration** is correct?", "Plants and animals both respire day and night",
     "All living cells need energy all the time, so respiration never stops. **Photosynthesis** happens only in light.",
     {"Plants respire only at night": "is a common mistake. In daylight, photosynthesis hides the respiration", "Only animals respire": "is wrong because plant cells need energy too",
      "Plants photosynthesise instead of respiring": "is wrong because photosynthesis makes food and respiration releases its energy"}, "Pages 7-8 and 39")
calc("hard", LO, "A cube-shaped cell has sides of 2 μm. What is the **ratio** of its surface area to its volume, using numbers only?", "$3 : 1$",
     r"""Surface area $= 6 \times 2 \times 2 = 24$ and volume $= 2 \times 2 \times 2 = 8$.

$24 : 8 = 3 : 1$""",
     {"$1 : 3$": (Ratio(8, 24), "gives volume to surface area"), "$1 : 2$": (Ratio(4, 8), "uses the area of one face only"),
      "$4 : 1$": (Ratio(24, 6), "adds the sides ($2 + 2 + 2 = 6$) instead of multiplying them")}, Ratio(6 * 2 ** 2, 2 ** 3))

paper.write(sys.argv[1])
