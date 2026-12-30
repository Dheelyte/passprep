r"""SS2 Transport in plants questions (Modern Biology, Chapter 14, pages 312-317).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss2-transport-in-plants.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Transport")
calc, idea = paper.calc, paper.idea

WT, TV = "Water uptake and transpiration", "Translocation and vascular tissues"

# ======================= EASY =======================
idea("easy", TV, "Which tissue carries **water** from the roots to the leaves?", "Xylem",
     "The **xylem** vessels form long, hollow tubes.",
     {"Phloem": "carries manufactured food", "Cortex": "is a packing tissue", "Epidermis": "is the outer layer"}, "Page 313")
idea("easy", TV, "Which tissue carries **manufactured food** from the leaves to other parts?", "Phloem",
     "This movement of food is called **translocation**.",
     {"Xylem": "carries water and mineral salts", "Pith": "stores food in some stems", "Cork": "protects old stems"}, "Pages 313 and 316")
idea("easy", WT, "The loss of water vapour from the **leaves** is called", "transpiration",
     "Most of it takes place through the **stomata**.",
     {"translocation": "is the movement of food in the phloem", "respiration": "is the release of energy from food", "guttation": "is the loss of water as drops at the edge of the leaf"}, "Page 314")
idea("easy", WT, "Which part of a root **absorbs** most of the water?", "Root hairs",
     "There are very many **root hairs**, and they give a large surface.",
     {"Root cap": "protects the tip of the root", "Old, woody part": "is covered with cork", "Pith": "is inside the root"}, "Page 313")
idea("easy", WT, "By which process does water enter **root hairs** from the soil?", "Osmosis",
     "The cell sap is more **concentrated** than the soil water.",
     {"Transpiration": "is the loss of water from leaves", "Photosynthesis": "is the making of food", "Digestion": "is the breaking down of food"}, "Page 313")
idea("easy", WT, "Through which openings do leaves lose most of their **water**?", "Stomata",
     "Each **stoma** is opened and closed by two guard cells.",
     {"Lenticels": "are small openings in woody stems", "Root hairs": "take in water", "Veins": "carry water to the leaf cells"}, "Pages 314-315")
idea("easy", WT, "Which instrument is used to compare the rate of **water uptake** by a leafy shoot?", "Potometer",
     "The movement of an **air bubble** in its tube shows how fast water is taken up.",
     {"Barometer": "measures air pressure", "Thermometer": "measures temperature", "Auxanometer": "measures growth in length"}, "Page 316")
idea("easy", WT, "What happens to dry, **blue cobalt chloride paper** when water touches it?", "It turns pink",
     "It is used to show that water vapour comes out of **leaves**.",
     {"It turns black": "is not its colour change", "It turns yellow": "is not its colour change", "It stays blue": "happens only when it is kept dry"}, "Pages 315-316")

# ======================= MEDIUM =======================
idea("medium", WT, "On which day will a plant lose water **fastest**?", "Hot, dry and windy",
     "Heat speeds up evaporation, and dry moving air carries the **vapour** away.",
     {"Cool, humid and still": "gives the slowest rate", "Hot, humid and still": "is slower because the air is already moist", "Cool, dry and still": "is slower because it is cool and there is no wind"}, "Page 315")
idea("medium", WT, "What is the main force that **pulls** water up a tall tree?", "Transpiration pull",
     "As water evaporates from the leaves, more is drawn up the **xylem** in an unbroken column.",
     {"Root pressure": "is too weak to lift water to the top of a tall tree", "Capillary action alone": "lifts water only a short distance", "Gravity": "pulls water down"}, "Pages 314-316")
idea("medium", WT, "Give one way in which transpiration is **useful** to a plant.", "It draws mineral salts up to the leaves",
     "It also **cools** the leaves.",
     {"It makes the soil drier": "is not useful to the plant", "It makes the plant wilt": "is harmful", "It makes glucose in the roots": "is wrong because glucose is made in green parts"}, "Page 315")
idea("medium", WT, "Why do roots take up mineral salts more slowly in **waterlogged** soil?", "They have too little oxygen for respiration",
     "The salts are taken in by **active transport**, which needs energy.",
     {"They have too much light": "is wrong because roots are in the dark", "The salts change to gas": "is not what happens", "The root hairs grow too long": "is wrong because root hairs die in such soil"}, "Pages 313-314")
idea("medium", WT, "A leafy shoot is left in water coloured with **red dye** (eosin). Which part of the stem is stained?", "Xylem",
     "This shows the path taken by **water**.",
     {"Phloem": "carries food, not water from the cut end", "Pith": "does not conduct water", "Epidermis": "does not conduct water"}, "Page 314")
idea("medium", TV, "A **ring of bark** is removed from a stem. After some weeks, the part just above the ring swells. Why?", "Food moving down the phloem collects there",
     "The bark contains the **phloem**, so food cannot pass the ring.",
     {"Water moving up the xylem collects there": "is wrong because the xylem is not cut", "The roots send food up to it": "is wrong because food is made in the leaves", "The wound absorbs water from the air": "is not the reason"}, "Pages 313 and 316")
idea("medium", TV, "How do **sieve tubes** differ from xylem vessels?", "Sieve tubes are living",
     "They have thin walls and cross-walls with holes. Mature **xylem** vessels are dead and hollow.",
     {"Sieve tubes have lignified walls": "is wrong because xylem has these", "Sieve tubes carry water upwards only": "is the work of xylem", "Sieve tubes have no cross-walls": "is true of xylem vessels"}, "Page 313")
idea("medium", WT, "Why do many plants have more stomata on the **lower side** of the leaf?", "It is cooler there, so less water is lost",
     "The upper side faces the **sun**.",
     {"More light falls there": "is wrong because more light falls on the upper side", "Insects cannot reach it": "is not the reason", "The leaf has no cells on the upper side": "is wrong because it has cells on both sides"}, "Page 315")
idea("medium", WT, "What must be done when cutting a shoot for a **potometer**?", "Cut it under water",
     "This keeps **air bubbles** out of the xylem, which would block the flow of water.",
     {"Remove all its leaves": "would stop most of the transpiration", "Dry the cut end": "would let air into the xylem", "Seal the cut end with oil": "would stop water from entering"}, "Page 316")
idea("medium", WT, "Which feature helps a plant to **reduce** transpiration?", "A thick waxy cuticle",
     "Other features are **sunken stomata**, hairs and small leaves.",
     {"Broad, thin leaves": "lose much water", "Many stomata on both sides": "increase the loss", "Large air spaces open to the wind": "increase the loss"}, "Pages 315 and 362")
idea("medium", WT, "When does a plant **wilt**?", "When it loses water faster than it takes it in",
     "The cells lose their **turgor** and the leaves droop.",
     {"When it takes in water faster than it loses it": "would keep the cells turgid", "When its stomata are all closed": "would reduce water loss", "When it makes more food than it uses": "does not cause wilting"}, "Page 315")

# ======================= HARD =======================
calc("hard", WT, "The bubble in a potometer moves **45 mm** in 5 minutes in still air and **120 mm** in 5 minutes in front of a fan. How many mm per minute **faster** is it in front of the fan?", "15",
     "Still air: $45 \\div 5 = 9$ mm/min. Fan: $120 \\div 5 = 24$ mm/min. Difference: $24 - 9 = 15$ mm/min.",
     {"75": (120 - 45, "gives the difference for 5 minutes"), "24": (F(120, 5), "gives the rate in front of the fan only"), "33": (F(165, 5), "adds the two rates")}, F(120 - 45, 5))
idea("hard", WT, "A potometer does not measure transpiration **exactly**. Why?", "Some of the water taken in is used by the plant",
     "A little is used in **photosynthesis** and to keep cells turgid.",
     {"Water also enters through the leaves": "is not the main reason", "The bubble moves the wrong way": "is wrong because it moves towards the shoot", "The shoot makes water in the dark": "makes only a very small difference"}, "Page 316")
idea("hard", WT, """Four similar leaves were treated with petroleum jelly, weighed and hung up for a day.

| Leaf | Surface covered with jelly | Loss in mass (g) |
|---|---|---|
| P | None | 5.0 |
| Q | Upper | 4.1 |
| R | Lower | 1.2 |
| S | Both | 0.2 |

What can be concluded?""", "Most water is lost through the lower surface",
     "Covering the **lower** side (R) reduced the loss far more than covering the upper side (Q).",
     {"Most water is lost through the upper surface": "is wrong because leaf Q still lost 4.1 g", "Both surfaces lose equal amounts": "is wrong because Q and R differ greatly", "Jelly increases the loss of water": "is wrong because covered leaves lost less"}, "Page 315")
idea("hard", TV, "A plant was given **radioactive carbon dioxide** in the light. Later, radioactivity was found in the phloem of the stem but not in the xylem. What does this show?", "Sugars made in the leaves travel in the phloem",
     "The carbon was built into **sugar** by photosynthesis and then moved away.",
     {"Carbon dioxide travels up the stem in the xylem": "is wrong because the xylem had no radioactivity", "Mineral salts travel in the phloem": "was not tested here", "The stem makes all the food": "is wrong because the leaves make most of it"}, "Page 316")
idea("hard", TV, "**Aphids** were cut off so that only their mouthparts stayed in a stem. A sweet liquid flowed out for hours. Where were the tips of the mouthparts?", "In a sieve tube",
     "The liquid in the **phloem** is under pressure and is rich in sugar.",
     {"In a xylem vessel": "holds mostly water with mineral salts", "In the pith": "does not carry a flow of sugar", "In an air space": "holds gases"}, "Page 316")
idea("hard", WT, "Why does the column of water in the xylem **not break** when it is pulled upwards?", "Water molecules hold on to one another",
     "This is **cohesion**. Water also sticks to the walls of the vessels (adhesion).",
     {"The xylem cells squeeze the water": "is wrong because the vessels are dead", "The roots push harder than the leaves pull": "is wrong because root pressure is weak", "The water is frozen inside the xylem": "is wrong because it is liquid"}, "Page 316")
idea("hard", WT, "Seedlings that have just been transplanted often wilt. Some farmers **remove a few leaves** first. How does this help?", "It lowers water loss until new root hairs grow",
     "Many **root hairs** are torn off during transplanting, so less water is taken up.",
     {"It gives the plant more light": "is not the reason", "It makes the roots absorb food from the soil": "is wrong because food is not absorbed from the soil", "It stops the plant from respiring": "is wrong because all living plants respire"}, "Pages 313-315")

paper.write(sys.argv[1])
