r"""SS1 Diffusion, osmosis and active transport questions (Modern Biology, Chapter 10, pages 226-230).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss1-diffusion-osmosis-and-active-transport.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Cell Biology")
calc, idea = paper.calc, paper.idea

DO, EX = "Diffusion, osmosis and active transport", "Excretion in simple organisms"

# ======================= EASY =======================
idea("easy", DO, "What is **diffusion**?", "Movement of particles from high to low concentration",
     "Particles spread out until they are **evenly** distributed.",
     {"Movement of particles from low to high concentration": "describes active transport, which needs energy", "Movement of water only, through a membrane": "describes osmosis", "Movement of a whole cell towards food": "is a kind of locomotion"}, "Page 227")
idea("easy", DO, "The smell of frying fish spreads through a house. Which process is this?", "Diffusion",
     "The particles that carry the smell move through the air from where they are **many** to where they are few.",
     {"Osmosis": "is the movement of water through a membrane", "Active transport": "takes place only in living cells", "Plasmolysis": "is the shrinking of the contents of a plant cell"}, "Pages 226-227")
idea("easy", DO, "Osmosis is the movement of which substance?", "Water",
     "In osmosis, **water** passes through a selectively permeable membrane from a weak to a strong solution.",
     {"Oxygen": "moves into cells by diffusion", "Sugar": "molecules are too large to pass through such a membrane easily", "Salt": "is the dissolved substance, not the one that moves in osmosis"}, "Pages 227-228")
idea("easy", DO, "Which process needs **energy** from respiration?", "Active transport",
     "**Active transport** moves substances against the concentration gradient.",
     {"Diffusion": "depends only on the movement of the particles", "Osmosis": "is a special kind of diffusion", "Evaporation": "is not a way of moving substances into cells"}, "Page 229")
idea("easy", DO, "A plant cell that is **full of water** and firm is described as", "turgid",
     "The water presses the cytoplasm against the cell wall. **Turgid** cells help to hold up soft plants.",
     {"flaccid": "describes a cell that is limp because it has lost water", "plasmolysed": "describes a cell whose cytoplasm has pulled away from the wall", "haemolysed": "describes a red blood cell that has burst"}, "Pages 228-229")
idea("easy", DO, "What happens to a red blood cell placed in **distilled water**?", "It swells and bursts",
     "Water enters by **osmosis**. The cell has no wall to stop it from bursting. This is haemolysis.",
     {"It shrinks and wrinkles": "happens in a strong salt solution", "It stays the same": "happens in a solution of the same strength as the cell contents", "It divides into two": "is wrong because mature red blood cells do not divide"}, "Page 230")
idea("easy", EX, "Which structure removes **extra water** from the body of *Amoeba*?", "Contractile vacuole",
     "It fills with water, moves to the surface and **empties** outside the cell.",
     {"Food vacuole": "digests food", "Nucleus": "controls the cell", "Pseudopodium": "is used for moving and feeding"}, "Pages 213 and 239")
idea("easy", EX, "How does **carbon dioxide** leave the body of *Amoeba*?", "By diffusion through the cell membrane",
     "The cell is so small that wastes quickly **diffuse** out through its surface.",
     {"Through a pair of lungs": "is wrong because a single cell has no organs", "Through the kidney": "is wrong because a single cell has no organs", "By way of the food vacuole": "is wrong because this vacuole is for digestion"}, "Page 239")

# ======================= MEDIUM =======================
idea("medium", DO, "Which change makes diffusion **faster**?", "Raising the temperature",
     "Particles have more energy and **move faster** when they are warm.",
     {"Making the membrane thicker": "gives the particles farther to travel", "Making the concentrations equal": "removes the gradient, so there is no net diffusion", "Using larger particles": "slows diffusion because large particles move more slowly"}, "Page 227")
idea("medium", DO, "A plant cell is placed in a **strong sugar solution**. What happens?", "The cytoplasm shrinks away from the cell wall",
     "Water leaves the cell by osmosis. This is called **plasmolysis**.",
     {"The cell swells and bursts": "is wrong because water leaves the cell, and the wall prevents bursting", "The cell becomes turgid": "happens in water or a very weak solution", "Sugar rushes in and fills the vacuole": "is wrong because the membrane keeps most of the sugar out"}, "Pages 228-230")
idea("medium", DO, "Why does an animal cell burst in water while a **plant cell** does not?", "A plant cell has a strong cell wall",
     "The **wall** stretches only a little and then stops more water from entering.",
     {"A plant cell has no cell membrane": "is wrong because all cells have a membrane", "Water cannot enter a plant cell": "is wrong because water enters by osmosis", "An animal cell has a larger vacuole": "is wrong because plant cells have the large vacuole"}, "Pages 228-229")
idea("medium", DO, "A solution that has the **same concentration** as the cell contents is called", "isotonic",
     "There is no net movement of water in an **isotonic** solution.",
     {"hypertonic": "means more concentrated than the cell contents", "hypotonic": "means less concentrated than the cell contents", "saturated": "means that no more solute can dissolve"}, "Page 228")
idea("medium", DO, "How do root hairs take in mineral salts that are **more concentrated** inside the root than in the soil?", "By active transport",
     "The salts move **against** the concentration gradient, so energy is needed.",
     {"By diffusion": "is wrong because diffusion moves substances from high to low concentration", "By osmosis": "is wrong because osmosis moves water, not salts", "By transpiration": "is wrong because transpiration is the loss of water from the leaves"}, "Page 229")
idea("medium", DO, "How does a white blood cell take in a **bacterium**?", "By phagocytosis",
     "The cell surrounds the solid particle and encloses it in a **vacuole**. *Amoeba* feeds in the same way.",
     {"By osmosis": "is wrong because osmosis moves only water", "By pinocytosis": "is the taking in of tiny drops of liquid", "By diffusion": "is wrong because a bacterium is far too large to diffuse through the membrane"}, "Page 229")
idea("medium", DO, "A yam tuber with a hole filled with strong sugar solution stands in water. After some hours the liquid in the hole **rises**. Why?", "Water enters the hole by osmosis through the yam cells",
     "The living cells act as **selectively permeable membranes** between the water and the sugar solution.",
     {"Sugar moves out into the water": "is wrong because this would not raise the level", "The yam makes more sugar": "is wrong because the tuber does not photosynthesise", "The sugar expands as it dissolves": "is wrong because the rise comes from water entering"}, "Page 230")
idea("medium", DO, "Which statement about diffusion and osmosis is correct?", "Osmosis needs a membrane but diffusion does not",
     "Osmosis happens only through a **selectively permeable** membrane. Diffusion can take place in open air or water.",
     {"Diffusion needs energy but osmosis does not": "is wrong because neither needs energy from the cell", "Osmosis happens only in gases": "is wrong because it involves water", "Diffusion happens only in living things": "is wrong because it happens in non-living things too"}, "Pages 227-229")
idea("medium", DO, "Vegetables become limp when **salt** is sprinkled on them. Why?", "Their cells lose water by osmosis",
     "The salt makes a **strong solution** on the surface, which draws water out of the cells.",
     {"Their cells take in too much water": "would make them firmer", "The salt destroys their cell walls": "is wrong because the walls remain", "Their cells stop respiring at once": "is not the cause of the limpness"}, "Pages 228-229")
idea("medium", EX, "Which of these is **not** an excretory product?", "Undigested food",
     "Undigested food was never part of the reactions in the cells. Removing it is called **egestion**.",
     {"Carbon dioxide": "is a waste product of respiration", "Urea": "is a waste product from the breakdown of amino acids", "Water from respiration": "is a waste product of respiration"}, "Page 239")
idea("medium", EX, "In which form does *Amoeba* get rid of most of its **nitrogen waste**?", "Ammonia",
     "**Ammonia** is poisonous, but it dissolves quickly in the surrounding water and is carried away.",
     {"Protein": "is a food substance, not a waste", "Glucose": "contains no nitrogen", "Oxygen": "contains no nitrogen and is used in respiration"}, "Page 239; WAEC syllabus, A6(c)")

# ======================= HARD =======================
idea("hard", EX, "What would happen to a freshwater *Amoeba* if its **contractile vacuole** stopped working?", "It would swell and burst",
     "Water keeps entering by **osmosis**, because the cell contents are more concentrated than fresh water.",
     {"It would shrink and dry up": "is wrong because water enters and does not leave", "It would starve": "is wrong because food is taken in by the pseudopodia", "It would divide at once": "is wrong because this structure does not control division"}, "Pages 213, 228 and 239")
idea("hard", DO, """Equal pieces of yam were left in sugar solutions for an hour.

| Solution | Change in mass |
|---|---|
| P | +0.8 g |
| Q | 0 g |
| R | −0.6 g |

Which statement is correct?""", "Q has the same concentration as the yam cells",
     "The mass did not change in Q, so no **net** water moved in or out.",
     {"P is more concentrated than the yam cells": "is wrong because the yam gained water in P", "R is less concentrated than the yam cells": "is wrong because the yam lost water in R", "R is pure water": "is wrong because the yam would gain mass in pure water"}, "Pages 228-230")
idea("hard", DO, "Sea fish have less salt in their blood than there is in **sea water**. What tends to happen to the water in their bodies?", "It leaves the body by osmosis",
     "Water moves from the weaker solution (blood) to the **stronger** one (sea water). Sea fish drink a lot to replace it.",
     {"It enters the body by osmosis": "is what happens in freshwater fish", "It stays the same without any effort": "is wrong because the two concentrations differ", "It turns to salt in the blood": "is not possible"}, "Page 228; WAEC syllabus, Section C, C5")
idea("hard", DO, "Which observation shows that a cell takes in a substance by **active transport**?", "Uptake stops when respiration is stopped",
     "Active transport depends on **ATP** from respiration, so a respiratory poison stops it.",
     {"Uptake is from high to low concentration": "describes diffusion", "Uptake goes on in dead cells": "is wrong because dead cells cannot supply energy", "Uptake stops when the concentrations are equal": "describes diffusion"}, "Page 229")
calc("hard", DO, "A cube of side 1 cm is cut into cubes of side **0.5 cm**. By how many times does the total surface area increase?", "2",
     "One large cube has $6 \\times 1^2 = 6$ cm². The 8 small cubes have $8 \\times 6 \\times 0.5^2 = 12$ cm². So $12 \\div 6 = 2$. Diffusion is faster when the surface is larger.",
     {"8": (8, "is the number of small cubes"), "4": (F(1, 1) / F(1, 2) ** 2, "compares one face of each cube"), "1": (1, "wrongly assumes that cutting does not change the surface")}, 8 * 6 * F(1, 2) ** 2 / 6)
idea("hard", DO, "Why do too many **fertiliser** granules around a seedling make it wilt?", "The soil water becomes stronger than the cell sap",
     "Water then leaves the root cells by **osmosis** instead of entering them.",
     {"The roots take in water too fast": "would make the plant turgid", "The fertiliser blocks the stomata": "is wrong because the stomata are on the leaves", "The leaves stop making food at once": "is not the direct cause of wilting"}, "Pages 228-229")
idea("hard", DO, "Which cells are best suited to **absorbing** substances quickly?", "Cells with many fine folds on the surface",
     "Folds, such as microvilli, give a large **surface area** without a large increase in volume.",
     {"Large, round cells with a smooth surface": "have a small surface for their volume", "Cells with a thick, waterproof cover": "keep substances out", "Cells packed tightly with starch": "are suited to storage"}, "Page 229")

paper.write(sys.argv[1])
