r"""SS1 Responses and movement questions (Modern Biology, Chapter 11, pages 248-252).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss1-responses-and-movement.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Cell Biology")
calc, idea = paper.calc, paper.idea

RM = "Responses and movement"

# ======================= EASY =======================
idea("easy", RM, "A change in the surroundings that makes an organism **react** is called a", "stimulus",
     "Light, heat, touch and chemicals can each be a **stimulus**.",
     {"response": "is the reaction itself", "hormone": "is a chemical messenger", "receptor": "is the part that detects the change"}, "Page 248")
idea("easy", RM, "The bending of a shoot towards **light** is called", "phototropism",
     "*Photo* means light. A **tropism** is a growth movement of part of a plant.",
     {"geotropism": "is a response to gravity", "hydrotropism": "is a response to water", "thigmotropism": "is a response to touch"}, "Page 249")
idea("easy", RM, "Roots grow **downwards** in response to", "gravity",
     "Roots are **positively geotropic**.",
     {"light": "makes some roots grow away from it, but it is not what pulls them down", "wind": "has no effect on the direction of root growth", "sound": "has no effect on root growth"}, "Page 249")
idea("easy", RM, "What do the leaflets of ***Mimosa pudica*** do when they are touched?", "Fold up",
     "This quick movement does not depend on the direction of the touch, so it is a **nastic** movement.",
     {"Bend towards the finger": "would be a response in one direction, but the leaflets simply close", "Fall off": "is wrong because the leaflets open again later", "Change colour": "is wrong because the colour stays the same"}, "Page 249")
idea("easy", RM, "Which structure does ***Euglena*** use to swim?", "Flagellum",
     "The **flagellum** is a long, whip-like thread.",
     {"Cilia": "are short hairs, used by *Paramecium*", "Pseudopodium": "is used by *Amoeba*", "Fin": "is used by a fish"}, "Page 252")
idea("easy", RM, "The movement of a **whole organism** towards or away from a stimulus is a", "taxis",
     "For example, *Euglena* swims towards **dim light**.",
     {"tropism": "is a growth movement of part of a plant", "nastic movement": "does not depend on the direction of the stimulus", "reflex arc": "is the path of a nerve impulse"}, "Page 249")
idea("easy", RM, "Where in a plant is **auxin** made?", "At the tips of shoots and roots",
     "It then moves back to the region where the cells **lengthen**.",
     {"In the root hairs": "is wrong because root hairs absorb water", "In the bark": "is wrong because bark is mainly for protection", "In the flowers only": "is wrong because growing tips are the main source"}, "Page 252")
idea("easy", RM, "The **streaming** of cytoplasm round a cell is called", "cyclosis",
     "**Cyclosis** carries food and other materials to all parts of the cell.",
     {"osmosis": "is the movement of water through a membrane", "mitosis": "is cell division", "plasmolysis": "is the shrinking of the cytoplasm when water is lost"}, "Page 251")

# ======================= MEDIUM =======================
idea("medium", RM, "The tendril of a climbing plant coils round a stick. Which response is this?", "Thigmotropism",
     "The tendril grows round the support in response to **touch**.",
     {"Hydrotropism": "is a response to water", "Phototropism": "is a response to light", "Chemotropism": "is a response to chemicals"}, "Page 249")
idea("medium", RM, "How does a **tropism** differ from a nastic movement?", "Its direction depends on the direction of the stimulus",
     "A nastic movement is always the **same**, no matter where the stimulus comes from.",
     {"It is found only in animals": "is wrong because tropisms are found in plants", "It never involves growth": "is wrong because a tropism is a growth movement", "It happens much faster than a nastic movement": "is wrong because tropisms are slow"}, "Page 249")
idea("medium", RM, "An earthworm moves into its burrow when a torch is shone on it. This is an example of", "negative phototaxis",
     "The whole animal moves **away** from light, so the taxis is negative.",
     {"positive phototaxis": "is movement towards light", "negative phototropism": "is the growth of part of a plant away from light", "positive geotropism": "is growth towards gravity"}, "Page 249")
idea("medium", RM, "Which statement about a normal **shoot** is correct?", "It is positively phototropic and negatively geotropic",
     "A shoot grows **towards light** and away from gravity.",
     {"It is negatively phototropic and positively geotropic": "describes most roots", "It is positively phototropic and positively geotropic": "is wrong because shoots grow upwards", "It shows no response to light or gravity": "is wrong because it responds to both"}, "Page 249")
idea("medium", RM, "The leaflets of the flamboyant tree **close at night**. What is this called?", "A sleep movement",
     "It is a **nastic** movement caused by the drop in light.",
     {"Phototaxis": "is movement of the whole organism", "Hydrotropism": "is growth in response to water", "Wilting": "is caused by loss of water, not by darkness"}, "Page 249")
idea("medium", RM, "The sperm of a moss swim to the egg because of a **chemical** it gives out. This is", "chemotaxis",
     "The whole **sperm cell** moves towards the chemical.",
     {"chemotropism": "is a growth movement, such as that of a pollen tube", "phototaxis": "is a response to light", "thermotaxis": "is a response to temperature"}, "Page 249")
idea("medium", RM, "What makes the leaflets of *Mimosa* **fold** when they are touched?", "Cells at their bases lose water quickly",
     "The cells lose their **turgor**, and the leaflets fold. They open again when the cells refill.",
     {"Cells on one side grow longer": "describes a tropism, which is much slower", "Muscles in the leaflets contract": "is wrong because plants have no muscles", "Nerves send a message from the brain": "is wrong because plants have neither nerves nor a brain"}, "Page 249")
idea("medium", RM, "Which is a **difference** between cilia and flagella?", "Cilia are shorter and more numerous",
     "A cell such as *Paramecium* has thousands of **cilia**, while *Euglena* has one long flagellum.",
     {"Cilia are found only in plants": "is wrong because they line the human windpipe", "Flagella are used only for feeding": "is wrong because they are used for swimming", "Cilia need no energy": "is wrong because both use ATP"}, "Pages 251-252")
idea("medium", RM, "What do the **cilia** in the human windpipe do?", "Move mucus and dust towards the throat",
     "The cilia beat together and keep the **lungs** clean.",
     {"Absorb oxygen into the blood": "is done by the alveoli", "Warm the food before swallowing": "is wrong because food does not pass through the windpipe", "Produce the voice": "is done by the voice box"}, "Page 252")
idea("medium", RM, "Plants usually respond **more slowly** than animals. Why?", "Most plant responses depend on growth",
     "Animals have **nerves and muscles**, which act in a fraction of a second.",
     {"Plants cannot detect stimuli": "is wrong because plants detect light, gravity, water and touch", "Plants have no living cells": "is wrong because plants are made of living cells", "Plants respond only at night": "is wrong because they respond at any time"}, "Pages 248-249")
idea("medium", RM, "Woodlice in a long tube, **damp** at one end and dry at the other, gather at the damp end. What does this show?", "They respond to humidity",
     "Staying in damp places keeps woodlice from **drying out**.",
     {"They respond to gravity": "is wrong because the tube is level", "They respond to sound": "is wrong because sound was not changed", "They are attracted by food": "is wrong because no food was used"}, "Page 250")

# ======================= HARD =======================
idea("hard", RM, "Light falls on a shoot from the **left** only. Where does more auxin collect, and what happens?", "On the right, so the shoot bends to the left",
     "Auxin gathers on the **shaded** side. The cells there grow longer and push the tip towards the light.",
     {"On the left, so the shoot bends to the left": "is wrong because auxin moves to the shaded side", "On the left, so the shoot bends to the right": "is wrong because shoots bend towards light", "On both sides equally, so the shoot grows straight": "happens when light comes from all sides"}, "Page 252")
idea("hard", RM, "A seedling is laid on its side. Auxin collects on the **lower** side of both root and shoot. Why does the root bend down while the shoot bends up?", "High auxin slows growth in roots but speeds it up in shoots",
     "The lower side of the **root** grows less, so it bends down. The lower side of the **shoot** grows more, so it bends up.",
     {"High auxin speeds up growth in both": "would make the root bend up as well", "High auxin slows growth in both": "would make the shoot bend down as well", "Roots do not respond to auxin": "is wrong because root growth is very sensitive to auxin"}, "Pages 245 and 252")
idea("hard", RM, "Seedlings are fixed on a **clinostat** that turns slowly. The roots keep growing straight. Why?", "Gravity acts equally on all sides of the root",
     "The turning cancels the **one-sided** effect of gravity, so there is no reason to bend.",
     {"The roots have stopped growing": "is wrong because they continue to lengthen", "There is no gravity on a clinostat": "is wrong because gravity still acts, but on every side in turn", "The seedlings are kept in the dark": "is wrong because light does not decide this result"}, "Pages 250-251")
idea("hard", RM, """Four similar shoots were treated as shown, with light from one side.

| Shoot | Treatment |
|---|---|
| 1 | Left alone |
| 2 | Tip cut off |
| 3 | Tip covered with foil |
| 4 | Base covered with foil |

Which shoots will **bend** towards the light?""", "1 and 4",
     "The **tip** detects the light. Shoot 2 has no tip, and in shoot 3 the light cannot reach it.",
     {"1 only": "is wrong because covering the base of shoot 4 does not stop the tip from detecting light", "2 and 3": "is wrong because these are the shoots that will not bend", "1, 2 and 4": "is wrong because shoot 2 has no tip"}, "Page 252")
idea("hard", RM, "Roots of a seedling grow **sideways** towards a wet sponge instead of straight down. What does this show?", "The response to water was stronger than the response to gravity",
     "Roots are **positively hydrotropic** as well as positively geotropic.",
     {"Roots do not respond to gravity": "is wrong because roots normally grow down", "Roots respond only to light": "is wrong because light is not involved here", "Gravity makes roots grow towards water": "is wrong because gravity pulls straight down"}, "Page 249")
idea("hard", RM, "An agar block that has absorbed auxin from a shoot tip is placed on the **left edge** of a cut shoot in the dark. What happens?", "The shoot bends to the right",
     "Auxin moves down the **left side** only. The cells there lengthen more and push the shoot over to the right.",
     {"The shoot bends to the left": "is wrong because the left side grows longer, not shorter", "The shoot grows straight up": "would happen if the block covered the whole cut end", "The shoot does not grow at all": "would happen with a plain agar block"}, "Page 252")
idea("hard", RM, "*Euglena* swims **towards dim** light but **away from very bright** light. How does this help it to live?", "It gets light for photosynthesis but avoids damage",
     "Very strong light can **harm** the cell and its chlorophyll.",
     {"It can feed only in complete darkness": "is wrong because it needs light to make food", "It is warmer in dim light": "is not the reason", "Its enemies live only in dim light": "would be a reason to avoid dim light, not to seek it"}, "Page 249")

paper.write(sys.argv[1])
