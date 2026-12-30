r"""SS1 Ecological factors and their measurement questions (Modern Biology, Chapter 5, pages 101-115).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss1-ecological-factors-and-instruments.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Basic Ecological Concepts")
calc, idea = paper.calc, paper.idea

EF = "Ecological factors and their measurement"

# ======================= EASY =======================
idea("easy", EF, "Which instrument measures the **amount of rainfall**?", "Rain gauge",
     "Rain falls through the funnel of the **rain gauge** into a cylinder and is measured.",
     {"Hygrometer": "measures humidity", "Anemometer": "measures wind speed", "Barometer": "measures air pressure"}, "Page 112")
idea("easy", EF, "Which instrument measures the **speed of wind**?", "Anemometer",
     "The cups of the **anemometer** turn faster in a stronger wind.",
     {"Wind vane": "shows the direction of the wind", "Thermometer": "measures temperature", "Light meter": "measures light intensity"}, "Page 113")
idea("easy", EF, "Which instrument measures the **relative humidity** of the air?", "Hygrometer",
     "**Humidity** is the amount of water vapour in the air. A wet-and-dry bulb hygrometer is a common type.",
     {"Hydrometer": "measures the density of liquids", "Barometer": "measures air pressure", "Rain gauge": "measures rainfall"}, "Page 113")
idea("easy", EF, "The amount of **dissolved salt** in water is called its", "salinity",
     "**Salinity** is high in the sea and low in rivers.",
     {"turbidity": "is the cloudiness of water", "density": "is the mass of each unit of volume", "acidity": "is shown by the pH"}, "Page 107")
idea("easy", EF, "Which factor affects organisms in **water but not** those on land?", "Salinity",
     "Water organisms must deal with the **salt** in the water around them.",
     {"Temperature": "affects both", "Light": "affects both", "pH": "affects both, through the water or the soil"}, "Page 107")
idea("easy", EF, "What does a **wind vane** show?", "The direction of the wind",
     "The arrow of the **wind vane** points to where the wind is coming from.",
     {"The speed of the wind": "is measured with an anemometer", "The wetness of the wind": "is measured with a hygrometer", "The temperature of the wind": "is measured with a thermometer"}, "Page 113")
idea("easy", EF, "Which instrument is lowered into a pond to compare how **cloudy** the water is?", "Secchi disc",
     "The depth at which the **disc** can no longer be seen is recorded. The cloudier the water, the smaller the depth.",
     {"Photometer": "measures light intensity", "Rain gauge": "measures rainfall", "Slope gauge": "measures the slope of land"}, "Page 114")
idea("easy", EF, "What is the pH of a **neutral** substance?", "7",
     "Values below 7 are acidic, and values above **7** are alkaline.",
     {"1": "is strongly acidic", "14": "is strongly alkaline", "0": "is even more acidic than 1"}, "Page 103")

# ======================= MEDIUM =======================
idea("medium", EF, "Which climatic factor has the greatest effect on the type of **vegetation in Nigeria**?", "Rainfall",
     "It is warm all over the country, but **rainfall** drops from the coast to the north, so forest gives way to savanna.",
     {"Temperature": "does not vary as much as rainfall in the tropics", "Air pressure": "has little direct effect on vegetation", "Day length": "is nearly the same all year in Nigeria"}, "Pages 92 and 101-103")
idea("medium", EF, "What happens to the **temperature** as you climb a high mountain?", "It falls",
     "The air becomes colder with height, so the **vegetation** also changes.",
     {"It rises": "is wrong because the air is colder higher up", "It stays the same": "is wrong because height affects temperature", "It rises and then falls": "is wrong because it falls steadily"}, "Page 101")
idea("medium", EF, "Which water is likely to hold the **most dissolved oxygen**?", "A cool, fast-flowing stream",
     "Cold water holds more gas than warm water, and **moving** water mixes with air.",
     {"A warm, still pond": "holds less gas and mixes little with air", "The bottom of a deep lake": "is far from the air", "A gutter full of rotting leaves": "is short of oxygen because bacteria use it up"}, "Page 107")
idea("medium", EF, "How does high **turbidity** affect water plants?", "They get less light for photosynthesis",
     "**Mud and other particles** in the water block the light.",
     {"They get more light for photosynthesis": "is wrong because cloudy water lets less light through", "They get too much oxygen": "is wrong because less photosynthesis means less oxygen", "They lose water faster": "is wrong because the plants are in water"}, "Pages 107 and 114")
idea("medium", EF, "How do animals in **fast streams** avoid being swept away?", "They have hooks or suckers",
     "They hold on to **rocks**, or hide under them.",
     {"They have large, broad fins": "would catch the current", "They float on the surface": "would let the stream carry them off", "They have very light bodies": "would make it easier to be carried off"}, "Pages 107-108")
idea("medium", EF, "Which wind brings **dry, dusty weather** to Nigeria?", "The north-east harmattan",
     "It blows from the **Sahara** between about November and March.",
     {"The south-west monsoon": "comes from the ocean and brings rain", "The sea breeze": "brings moist air to the coast by day", "The land breeze": "blows from land to sea at night"}, "Pages 103 and 106")
idea("medium", EF, "Which thermometer records the **highest and lowest** temperature of a day?", "Maximum and minimum thermometer",
     "It has two **markers** that stay at the highest and lowest points reached.",
     {"Clinical thermometer": "measures body temperature", "Soil thermometer": "measures the temperature of the soil at one moment", "Wet-and-dry bulb thermometer": "is used to find humidity"}, "Page 112")
idea("medium", EF, "Desert plants have leaves reduced to **spines**. Which factor is this an adaptation to?", "Low humidity and little rain",
     "Small leaves lose less **water** by transpiration.",
     {"Low light": "is wrong because deserts are very bright", "Strong acid soil": "is not what the spines help with", "High air pressure": "is not a factor that limits desert plants"}, "Page 108")
idea("medium", EF, "How does a **steep slope** affect the soil on it?", "The soil is thin because water washes it away",
     "Rain runs off quickly and causes **erosion**, so few large plants grow there.",
     {"The soil is deep because it collects there": "is what happens at the bottom of a slope", "The soil holds more water than on flat land": "is wrong because water runs off", "The soil is richer in humus than on flat land": "is wrong because the top layer is carried off"}, "Page 108")
calc("medium", EF, "A floating cork moves **12 m** along a stream in 30 seconds. How fast is the water flowing?", "0.4 m/s",
     "Speed = distance ÷ time = $12 \\div 30 = 0.4$ m/s.",
     {"2.5 m/s": (Q(F(30, 12), "m/s"), "divides time by distance"), "360 m/s": (Q(12 * 30, "m/s"), "multiplies distance by time"), "18 m/s": (Q(30 - 12, "m/s"), "subtracts the two numbers")}, Q(F(12, 30), "m/s"))
idea("medium", EF, "Which list contains only **abiotic** factors?", "Wind, light, rainfall",
     "These are **non-living** parts of the surroundings.",
     {"Wind, predators, light": "is wrong because predators are living", "Parasites, food, water": "is wrong because parasites are living", "Bacteria, soil, temperature": "is wrong because bacteria are living"}, "Pages 91 and 101")

# ======================= HARD =======================
calc("hard", EF, "A 1 m pole stands 5 m from a student's eye at ground level. The top of the pole lines up with the top of a tree that is **30 m** from the eye. How tall is the tree?", "6 m",
     "The triangles are similar: $\\dfrac{\\text{tree}}{30} = \\dfrac{1}{5}$, so the tree is $30 \\div 5 = 6$ m tall.",
     {"5 m": (Q(F(25, 5), "m"), "uses the distance from the pole to the tree"), "150 m": (Q(30 * 5, "m"), "multiplies instead of dividing"), "35 m": (Q(30 + 5, "m"), "adds the two distances")}, Q(F(30, 5), "m"))
idea("hard", EF, "On a **wet-and-dry bulb** hygrometer, both bulbs show 26 °C. What does this mean?", "The air is full of water vapour",
     "No water can **evaporate** from the wet bulb, so it is not cooled. The relative humidity is 100%.",
     {"The air is completely dry": "would make the wet bulb much cooler", "The wind is very strong": "would cool the wet bulb if the air was dry", "The air pressure is very low": "is not measured by this instrument"}, "Page 113")
idea("hard", EF, "Which adaptation would you expect in a small animal living between the **tide marks** on a rocky shore?", "A hard shell and a strong grip on the rock",
     "The shell keeps it from **drying** when the tide is out, and the grip holds it against the waves.",
     {"A thin, moist skin and long legs": "would let it dry out and be knocked off", "Gills open to the air and no shell": "would dry up when the tide is out", "A light body that floats well": "would be carried away by the waves"}, "Page 107")
idea("hard", EF, "Which row shows how **height, pressure and oxygen** change as you climb a mountain?", "Pressure falls and there is less oxygen",
     "The air gets **thinner** higher up, so each breath contains less oxygen.",
     {"Pressure rises and there is less oxygen": "is wrong because pressure falls with height", "Pressure falls and there is more oxygen": "is wrong because thinner air has less oxygen", "Pressure rises and there is more oxygen": "is wrong on both points"}, "Page 107")
idea("hard", EF, "The side of a mountain that **faces the wet wind** has forest, but the other side has only grass and shrubs. Why?", "Most of the rain falls before the wind crosses the top",
     "Air rising up the first side cools and drops its rain. The air going down the other side is **dry**.",
     {"The other side is closer to the sun": "is wrong because this difference is far too small to matter", "The soil on the other side has no minerals": "is not the main cause", "The wind blows the forest seeds back": "is not the main cause"}, "Pages 103 and 106")
idea("hard", EF, "Water plants are plentiful in the top 5 m of a lake but **absent below 20 m**. Which factor best explains this?", "Light intensity",
     "**Light** is absorbed as it passes through water, so photosynthesis is impossible far down.",
     {"Salinity": "changes little with depth in a lake", "Wind speed": "acts only at the surface", "Rainfall": "is the same for the whole lake"}, "Pages 90 and 107")
idea("hard", EF, "To compare **light** under a mango tree and in an open field, which plan is best?", "Take several readings in both places at the same time of day",
     "Light changes with the **time and the clouds**. Several readings give a better average.",
     {"Take one reading in each place on different days": "is wrong because the weather may change", "Take readings under the tree at noon and in the field at 6 p.m.": "is wrong because the time of day differs", "Take many readings in the field and guess the other": "is wrong because both places must be measured"}, "Pages 112-113")

paper.write(sys.argv[1])
