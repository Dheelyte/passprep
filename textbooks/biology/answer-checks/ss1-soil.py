r"""SS1 Soil questions (Modern Biology, Chapter 5, pages 108-112).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss1-soil.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Basic Ecological Concepts")
calc, idea = paper.calc, paper.idea

SO = "Soil"

# ======================= EASY =======================
idea("easy", SO, "Which type of soil is **best** for growing most crops?", "Loamy soil",
     "**Loam** has a good mixture of sand, silt, clay and humus. It holds water and air well.",
     {"Sandy soil": "drains too fast and holds few minerals", "Clayey soil": "is sticky and holds little air", "Gravel": "holds almost no water"}, "Page 109")
idea("easy", SO, "Which soil has the **largest** particles?", "Sandy soil",
     "The spaces between **sand** grains are large, so water drains quickly.",
     {"Clayey soil": "has the smallest particles", "Loamy soil": "has a mixture of sizes", "Silt": "has particles smaller than sand"}, "Page 109")
idea("easy", SO, "Dark, decayed plant and animal matter in the soil is called", "humus",
     "**Humus** makes the soil fertile and helps it to hold water.",
     {"laterite": "is a hard red soil", "gravel": "is made of small stones", "silt": "is made of fine rock particles"}, "Page 112")
idea("easy", SO, "Which soil becomes **waterlogged** most easily?", "Clayey soil",
     "The tiny spaces between **clay** particles hold water and let it pass only slowly.",
     {"Sandy soil": "lets water pass through quickly", "Loamy soil": "drains well", "Gravel": "lets water pass through very quickly"}, "Page 109")
idea("easy", SO, "Which soil animal makes **tunnels** that let air into the soil?", "Earthworm",
     "**Earthworms** also mix the soil and pull dead leaves into it.",
     {"Housefly": "does not live in the soil as an adult", "Tilapia": "lives in water", "Butterfly": "lives above the ground"}, "Page 108; WAEC syllabus, Section A")
idea("easy", SO, "What do we find out when soil is heated gently at **100 °C** until its mass stops changing?", "The water content",
     "The **water** evaporates, and the loss in mass is the mass of water.",
     {"The humus content": "is found by heating dry soil strongly", "The air content": "is found by mixing soil with water in a measuring cylinder", "The pH": "is found with an indicator"}, "Page 110")
idea("easy", SO, "How can you find out if a soil is **acidic**?", "Test a soil solution with pH paper",
     "The colour of the **paper** is compared with a chart.",
     {"Weigh the soil before and after heating": "measures water or humus", "Pour water through the soil and time it": "measures drainage", "Pass the soil through a sieve": "separates particles of different sizes"}, "Page 112")
idea("easy", SO, "Which substance is **not** part of a fertile soil's natural contents?", "Plastic",
     "Plastic is a **waste** that does not decay in the soil.",
     {"Air": "fills the spaces between the particles", "Water": "is held between the particles", "Humus": "comes from decayed matter"}, "Pages 108-112")

# ======================= MEDIUM =======================
idea("medium", SO, "Soil is shaken with water in a tall jar and left to stand. Which particles settle **first**?", "Gravel and coarse sand",
     "The **heaviest** particles sink fastest. Clay settles last, and humus floats.",
     {"Clay": "is very light and stays in the water for a long time", "Humus": "floats on the surface", "Silt": "settles after the sand"}, "Pages 110-111")
calc("medium", SO, "A sample of fresh soil has a mass of **50 g**. After drying at 100 °C its mass is **40 g**. What is the percentage of water?", "20%",
     "Water lost = $50 - 40 = 10$ g. Percentage = $\\dfrac{10}{50} \\times 100 = 20\\%$.",
     {"25%": (Q(F(10, 40) * 100, "%"), "divides by the dry mass"), "80%": (Q(F(40, 50) * 100, "%"), "gives the percentage of dry soil"), "10%": (Q(10, "%"), "gives the mass lost, not the percentage")}, Q(F(50 - 40, 50) * 100, "%"))
idea("medium", SO, "Equal amounts of sand, loam and clay are placed in funnels, and the same volume of water is poured on each. Which lets the **most water** through in ten minutes?", "Sand",
     "**Sand** has large pore spaces and holds little water.",
     {"Loam": "holds more water than sand", "Clay": "lets water through very slowly", "All three the same": "is wrong because their pore spaces differ"}, "Page 110")
idea("medium", SO, "In which soil will water **rise highest** by capillary action after several days?", "Clayey soil",
     "The very narrow spaces between **clay** particles act like fine tubes.",
     {"Sandy soil": "has wide spaces, so water rises only a little", "Gravel": "has spaces that are far too wide", "Loamy soil": "has spaces of medium size"}, "Pages 109-110")
idea("medium", SO, "How does adding **humus** improve sandy soil?", "It helps the soil to hold water and minerals",
     "Humus acts like a **sponge** and sticks the sand grains into crumbs.",
     {"It makes the sand grains larger": "is wrong because the grains stay the same size", "It removes all the air from the soil": "is wrong because crumbs leave air spaces", "It kills the soil bacteria": "is wrong because humus feeds them"}, "Page 112")
idea("medium", SO, "What is **leaching**?", "The washing of minerals down into deeper soil",
     "Heavy rain carries **soluble minerals** below the reach of the roots.",
     {"The blowing away of topsoil by wind": "is wind erosion", "The breaking of rock into soil": "is weathering", "The rising of water through the soil": "is capillary action"}, "Page 108")
idea("medium", SO, "Fresh soil in a muslin bag is hung over **lime water** in a closed flask. The lime water turns milky. What does this show?", "The soil contains living organisms that respire",
     "The organisms give out **carbon dioxide**.",
     {"The soil contains a lot of water": "is wrong because water does not turn lime water milky", "The soil is rich in minerals": "is wrong because minerals do not give off this gas", "The soil contains oxygen": "is wrong because oxygen does not turn lime water milky"}, "Page 112")
idea("medium", SO, "Why should **heated (sterilised) soil** be used as the control in the experiment that shows living things in soil?", "Its organisms are dead, so nothing else can explain the change",
     "If only the **fresh** soil turns the lime water milky, the gas must have come from living things.",
     {"It gives off more carbon dioxide than fresh soil": "is wrong because it gives off none from respiration", "It has more minerals than fresh soil": "is not the reason", "It absorbs the lime water": "is wrong because it does not touch the lime water"}, "Page 112")
idea("medium", SO, "What is a **disadvantage** of clayey soil to farmers?", "It is heavy and poorly aerated",
     "It is hard to dig, and roots may lack **oxygen** when it is wet.",
     {"It cannot hold any water": "is wrong because clay holds a lot of water", "It contains only large particles": "is wrong because clay particles are very small", "It loses its minerals very quickly": "is wrong because clay holds minerals better than sand"}, "Page 109")
idea("medium", SO, "What causes the **red colour** of laterite soils?", "Iron compounds",
     "Heavy rain washes out the other minerals and leaves **iron and aluminium** compounds behind.",
     {"Humus": "makes soil dark brown or black", "Blood of soil animals": "is wrong because this has no effect on soil colour", "Chlorophyll": "is green and is found in plants"}, "Page 108")
idea("medium", SO, "Which practice reduces the **acidity** of a farm soil?", "Adding lime",
     "**Lime** is alkaline. It also helps clay particles to form crumbs.",
     {"Adding more water": "does not remove the acidity", "Burning the grass every year": "destroys humus and leaves the soil bare", "Planting the same crop each year": "uses up the same minerals each time"}, "Page 110; WAEC syllabus, Section A")

# ======================= HARD =======================
calc("hard", SO, "**100 cm³** of soil is stirred into **100 cm³** of water in a measuring cylinder. The final volume is **170 cm³**. What percentage of the soil was air?", "30%",
     "The total should be 200 cm³, so the air was $200 - 170 = 30$ cm³. Percentage = $\\dfrac{30}{100} \\times 100 = 30\\%$.",
     {"15%": (Q(F(30, 200) * 100, "%"), "divides by the volume of soil and water together"), "70%": (Q(170 - 100, "%"), "gives the volume of the solid part of the soil"), "85%": (Q(F(170, 200) * 100, "%"), "divides the final volume by the total")}, Q(F(200 - 170, 100) * 100, "%"))
calc("hard", SO, "**80 g** of fresh soil becomes **60 g** when dried, and **54 g** after it is heated until red-hot. What percentage of the **fresh** soil is humus?", "7.5%",
     "Humus burnt off = $60 - 54 = 6$ g. Percentage = $\\dfrac{6}{80} \\times 100 = 7.5\\%$.",
     {"10%": (Q(F(6, 60) * 100, "%"), "divides by the dry mass"), "25%": (Q(F(20, 80) * 100, "%"), "gives the percentage of water"), "32.5%": (Q(F(26, 80) * 100, "%"), "counts water and humus together")}, Q(F(60 - 54, 80) * 100, "%"))
idea("hard", SO, """Three soils were tested.

| Soil | Water drained in 5 min (cm³) | Capillary rise in 3 days (cm) |
|---|---|---|
| X | 42 | 6 |
| Y | 8 | 30 |
| Z | 25 | 20 |

Which row identifies the soils?""", "X sand, Y clay, Z loam",
     "**Sand** drains fastest and has the least capillary rise. **Clay** is the opposite.",
     {"X clay, Y sand, Z loam": "is wrong because clay drains slowly", "X loam, Y clay, Z sand": "is wrong because sand drains fastest", "X sand, Y loam, Z clay": "is wrong because clay has the greatest rise"}, "Pages 109-110")
idea("hard", SO, "To find the humus content, why must the soil be **dried first** before it is heated strongly?", "So that the later loss in mass is due to humus only",
     "Otherwise the loss would include **water** as well.",
     {"So that the humus burns more slowly": "is not the reason", "So that the minerals are driven off": "is wrong because the minerals stay behind", "So that the living things are kept alive": "is wrong because heating kills them"}, "Pages 111-112")
idea("hard", SO, "Soils under tropical rain forest lose their fertility **soon after** the trees are cut down. Why?", "Rain washes out the minerals and no more leaves fall",
     "In the forest, fallen leaves decay fast and the minerals are **reused at once**. The soil itself stores little.",
     {"The trees had been adding minerals from the air": "is wrong because plants take minerals from the soil", "Sunlight turns the soil into clay": "is wrong because light does not change the soil type", "The roots take away the minerals when they are cut": "is not the main reason"}, "Pages 108-109")
idea("hard", SO, "Clay soil holds much water, yet plants in it may **wilt** sooner than expected in dry weather. Why?", "Much of the water is held too tightly for roots to absorb",
     "Water sticks strongly to the tiny **clay particles**. In sandy soil, nearly all the water can be absorbed, but there is less of it.",
     {"Clay takes water out of the leaves": "is wrong because the soil does not act on the leaves directly", "Clay contains no water in dry weather": "is wrong because it still holds some water", "Roots cannot grow in any clay soil": "is wrong because many plants grow in clay"}, "Page 109")
idea("hard", SO, "Which treatment would best improve a **heavy clay** garden soil?", "Dig in compost and add some lime",
     "Compost opens up the soil, and **lime** makes the fine particles join into crumbs. Air and water then move more easily.",
     {"Press the soil down with a roller": "would remove the little air it has", "Flood the soil every day": "would make it waterlogged", "Remove the earthworms": "would reduce the air spaces"}, "Pages 109-112")

paper.write(sys.argv[1])
