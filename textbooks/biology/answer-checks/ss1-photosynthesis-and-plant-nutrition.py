r"""SS1 Photosynthesis and plant nutrition questions (Modern Biology, Chapter 3, pages 41-49).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss1-photosynthesis-and-plant-nutrition.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Nutrition")
calc, idea = paper.calc, paper.idea

PH, MI = "Photosynthesis", "Mineral requirements of plants"

# ======================= EASY =======================
idea("easy", PH, "Which gas do green plants **take in** for photosynthesis?", "Carbon dioxide",
     "Plants use **carbon dioxide and water** to make food, and give out oxygen.",
     {"Oxygen": "is given out during photosynthesis", "Nitrogen": "gas is not used in photosynthesis", "Hydrogen": "comes from water, not from the air"}, "Page 41")
idea("easy", PH, "In which part of a plant cell does photosynthesis take place?", "Chloroplast",
     "**Chloroplasts** contain chlorophyll, which absorbs light energy.",
     {"Nucleus": "controls the activities of the cell", "Mitochondrion": "is where aerobic respiration takes place", "Vacuole": "stores cell sap"}, "Page 41")
idea("easy", PH, "Which reagent is used to test a leaf for **starch**?", "Iodine solution",
     "**Iodine solution** turns blue-black where starch is present.",
     {"Benedict's solution": "is used to test for reducing sugars", "Millon's reagent": "is used to test for proteins", "Sudan III": "is used to test for fats and oils"}, "Page 42")
idea("easy", PH, "Which gas is **given out** as a by-product of photosynthesis?", "Oxygen",
     "The **oxygen** comes from the splitting of water. It relights a glowing splint.",
     {"Carbon dioxide": "is a raw material of photosynthesis", "Nitrogen": "is not produced by photosynthesis", "Water vapour": "is lost by transpiration, not made by photosynthesis"}, "Pages 41-42")
idea("easy", PH, "Through which openings do gases **enter and leave** a leaf?", "Stomata",
     "Most **stomata** are on the lower surface. Each one is opened and closed by two guard cells.",
     {"Lenticels": "are openings in the bark of woody stems", "Root hairs": "absorb water and minerals from the soil", "Veins": "carry water and food inside the leaf"}, "Page 45")
idea("easy", MI, "Which element do plants need to make **proteins**?", "Nitrogen",
     "All amino acids and proteins contain **nitrogen**. Plants take it in mainly as nitrates.",
     {"Sodium": "is not one of the major elements plants need", "Boron": "is a trace element, needed in tiny amounts", "Iron": "is needed to make chlorophyll"}, "Page 47")
idea("easy", MI, "Which of these is a **micro-element** (trace element) for plants?", "Zinc",
     "Plants need **micro-elements** such as zinc, copper, boron and manganese in very small amounts.",
     {"Nitrogen": "is needed in large amounts", "Potassium": "is needed in large amounts", "Phosphorus": "is needed in large amounts"}, "Page 47; WAEC syllabus, B1(b)")
idea("easy", PH, "In what form is most of the extra food **stored** in a leaf during the day?", "Starch",
     "Glucose is changed to **starch**, which does not dissolve in water and so stays in the cells.",
     {"Glycogen": "is the storage carbohydrate of animals", "Protein": "is made using nitrogen and is not the main store", "Cellulose": "is used to build cell walls"}, "Page 41")

# ======================= MEDIUM =======================
idea("medium", PH, "Why is a plant kept in the **dark** for a day or two before an experiment on photosynthesis?", "To remove the starch from its leaves",
     "This is called **destarching**. Any starch found later must have been made during the experiment.",
     {"To make the leaves lose their chlorophyll": "is wrong because the leaves stay green for that short time", "To help the leaves store more starch": "is the opposite of what happens", "To make the stomata open widely": "is wrong because stomata usually close in the dark"}, "Pages 42-43")
idea("medium", PH, "During the starch test, why is the leaf warmed in **ethanol**?", "To remove the chlorophyll",
     "Without its green colour, the leaf shows the change in the **iodine** clearly. The ethanol is heated in a water bath because it catches fire easily.",
     {"To kill the cells": "is done first, by dipping the leaf in boiling water", "To change glucose to starch": "is wrong because ethanol does not do this", "To make the leaf blue-black": "is done by iodine when starch is present"}, "Page 43")
idea("medium", PH, "A **variegated** leaf (green and white) is tested for starch after a day in sunlight. What is the result?", "Only the green parts turn blue-black",
     "The white parts have no **chlorophyll**, so they made no starch.",
     {"Only the white parts turn blue-black": "is the opposite of what happens", "The whole leaf turns blue-black": "is wrong because the white parts have no starch", "No part turns blue-black": "is wrong because the green parts made starch in the light"}, "Pages 42-43")
idea("medium", PH, "In an experiment, a leaf is enclosed in a flask containing **sodium hydroxide** solution. What is the solution for?", "To absorb carbon dioxide",
     "The leaf then makes no starch, which shows that **carbon dioxide** is needed for photosynthesis.",
     {"To absorb oxygen": "is done by alkaline pyrogallol, not by sodium hydroxide", "To supply extra carbon dioxide": "is done with sodium hydrogentrioxocarbonate (IV)", "To remove the chlorophyll": "is done with hot ethanol"}, "Pages 42-43")
idea("medium", PH, "Which cells of a leaf contain the **most chloroplasts**?", "Palisade mesophyll cells",
     "They lie just below the **upper epidermis**, where the light is strongest.",
     {"Upper epidermal cells": "have no chloroplasts and let light pass through", "Spongy mesophyll cells": "have fewer chloroplasts and many air spaces between them", "Xylem cells": "carry water and have no chloroplasts"}, "Page 45")
idea("medium", PH, "How does a **broad, thin** leaf help photosynthesis?", "It traps more light and lets gases diffuse quickly",
     "A broad blade has a large **surface area**, and in a thin leaf gases have only a short way to travel.",
     {"It stops water from leaving the leaf": "is the job of the cuticle, and a broad leaf actually loses more water", "It stores much more starch for the plant": "is wrong because thin leaves store little", "It keeps light away from the chloroplasts": "is the opposite of what is needed"}, "Page 46")
idea("medium", MI, "A plant has stunted growth and small, **yellow leaves**. Which element is most likely missing?", "Nitrogen",
     "Without **nitrogen** the plant cannot make enough protein and chlorophyll.",
     {"Phosphorus": "shortage causes poor root growth and purplish leaves", "Potassium": "shortage makes the leaf edges turn brown", "Boron": "is needed only in tiny amounts, and its lack mainly harms growing tips"}, "Page 47")
idea("medium", MI, "Which element is part of the **chlorophyll** molecule?", "Magnesium",
     "A **magnesium** atom lies at the centre of each chlorophyll molecule. Without it, leaves turn yellow.",
     {"Iron": "is needed for making chlorophyll but is not part of it", "Calcium": "is used in cell walls", "Sulphur": "is part of some proteins"}, "Page 47")
idea("medium", MI, "In a water culture experiment, why is the jar covered with **black paper**?", "To stop algae from growing in the solution",
     "Without light, **algae** cannot grow and use up the minerals.",
     {"To keep the roots warm": "is not the purpose of the black paper", "To stop water from evaporating": "is wrong because paper around the jar does not do this", "To help the roots photosynthesise": "is wrong because roots have no chlorophyll and the paper keeps out light"}, "Page 48")
idea("medium", MI, "Why is **air** bubbled through the culture solution in a water culture experiment?", "To give the roots oxygen for respiration",
     "Roots need energy from **respiration** to take in mineral salts by active transport.",
     {"To give the roots carbon dioxide for photosynthesis": "is wrong because roots do not photosynthesise", "To supply nitrogen gas for making proteins": "is wrong because most plants cannot use nitrogen gas", "To make the minerals dissolve": "is wrong because they are already dissolved"}, "Page 48")
idea("medium", PH, "What is the **source of energy** for photosynthesis?", "Sunlight",
     "**Chlorophyll** traps light energy, which is changed to chemical energy in food.",
     {"Glucose": "is a product, and it stores the energy", "Soil minerals": "are raw materials for growth, not a source of energy", "Oxygen": "is a by-product"}, "Page 41")

# ======================= HARD =======================
idea("hard", PH, "What happens to water during the **light stage** of photosynthesis?", "It is split into hydrogen and oxygen",
     "Light energy splits water. This is called **photolysis**. The hydrogen is used in the dark stage and the oxygen is given out.",
     {"It joins with carbon dioxide directly": "is wrong because only the hydrogen from water is used to reduce carbon dioxide", "It is changed to starch": "is wrong because starch is made from glucose", "It is absorbed by the stomata": "is wrong because water is absorbed by the roots"}, "Page 44")
idea("hard", PH, "Which statement about the **dark stage** of photosynthesis is correct?", "It uses ATP and hydrogen to reduce carbon dioxide",
     "This stage takes place in the **stroma**. It does not need light directly, but it uses the products of the light stage.",
     {"It takes place only at night": "is a common mistake. It normally happens in the day, straight after the light stage", "It splits water to release oxygen": "describes the light stage", "It takes place in the grana": "is wrong because the light stage happens there"}, "Page 44")
calc("hard", PH, "In the equation $6CO_2 + 6H_2O \\rightarrow C_6H_{12}O_6 + xO_2$, what is the value of $x$?", "6",
     "The left side has $12 + 6 = 18$ oxygen atoms. Glucose takes 6, which leaves 12, enough for $12 \\div 2 = 6$ molecules of oxygen.",
     {"12": (18 - 6, "gives the number of oxygen atoms, not molecules"), "3": (F(18 - 6, 4), "divides the 12 atoms by 4 instead of 2"), "9": (F(18, 2), "forgets the 6 oxygen atoms in glucose")}, F(6 * 2 + 6 - 6, 2))
idea("hard", PH, "A student counts the bubbles given off by a **water plant** as a lamp is moved closer. After a point, the rate stops rising. What is the best explanation?", "Another factor, such as carbon dioxide, is now limiting",
     "When there is plenty of light, the rate depends on whichever factor is in **shortest supply**.",
     {"The plant has stopped photosynthesising": "is wrong because bubbles are still given off at a steady rate", "The plant has used up all its chlorophyll": "is wrong because chlorophyll is not used up", "Light has no effect on photosynthesis": "is wrong because the rate rose at first"}, "Page 48")
idea("hard", PH, "Which **colours** of light are absorbed most by chlorophyll?", "Red and blue",
     "Leaves look **green** because they reflect green light and absorb little of it.",
     {"Green and yellow": "are absorbed least", "Green only": "is reflected, which is why leaves look green", "Yellow and orange": "are absorbed much less than red and blue"}, "Page 45")
idea("hard", MI, "Seedlings in a **complete** solution grow well. Seedlings in distilled water grow well for a few days, then stop. Why do they grow at first?", "They use minerals stored in the seed",
     "The **cotyledons** or endosperm supply food and minerals until these run out.",
     {"Distilled water contains many minerals": "is wrong because distilled water has none", "Seedlings never need any minerals": "is wrong because their growth stops without them", "They absorb minerals from the glass jar": "is not a real source of minerals"}, "Pages 47-48")
idea("hard", PH, "On a bright afternoon a leaf gives out oxygen. Late in the evening it gives out **no oxygen and no carbon dioxide**. What does this show?", "Photosynthesis and respiration are going on at the same rate",
     "This is the **compensation point**. The carbon dioxide from respiration is all used in photosynthesis.",
     {"Photosynthesis is going on but respiration has stopped": "is wrong because respiration never stops in living cells", "Respiration is going on but photosynthesis has stopped": "is wrong because carbon dioxide would then be given out", "Both processes have stopped": "is wrong because the leaf cells are still alive"}, "Pages 39 and 130")

paper.write(sys.argv[1])
