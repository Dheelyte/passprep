r"""SS2 Evaporation, boiling and humidity questions (New School Physics, Book 2, Chapter 9, sections 9.3-9.5, pages 228-239).

Original questions that follow the chapter. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss2-evaporation-boiling-and-humidity.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q  # also puts mcq.py on the path
from mcq import Ratio

paper = Paper("Heat Energy")
calc, idea = paper.calc, paper.idea
B, H, L = "Evaporation, boiling and vapour pressure", "Humidity and dew point", "Latent heat"

# ======================= EASY =======================
idea("easy", B, "Where in a liquid does **evaporation** take place?",
     "Only at the surface", ["Only at the bottom", "All through the liquid", "Only where bubbles form"], "A", r"""
Only the fast molecules **at the surface** can escape into the air.

Option Only at the bottom is wrong because molecules there are held in by the liquid above. Option All through the liquid describes **boiling**, not evaporation. Option Only where bubbles form also describes boiling.
""", "Book 2, pages 228 and 230")

idea("easy", B, "Wet clothes are hung out to dry. In which conditions do they dry **fastest**?",
     "A hot, dry and windy day", ["A hot, humid and still day", "A cool, dry and still day", "A cool, humid and windy day"], "B", r"""
Evaporation is faster at a higher temperature, in drier air and in wind, which carries the vapour away. A **hot, dry and windy** day has all three.

Option A hot, humid and still day has air that already holds much vapour, and no wind to remove it. Option A cool, dry and still day has a low temperature and no wind. Option A cool, humid and windy day has a low temperature and moist air.
""", "Book 2, page 228")

idea("easy", B, "Why does methylated spirit feel cold on the skin?",
     "It evaporates and takes latent heat from the skin", ["It is always colder than the air", "It gives out latent heat to the skin", "It stops the blood from flowing"], "C", r"""
Methylated spirit evaporates quickly. The **latent heat of vaporization** that it needs comes from the skin, so the skin cools.

Option It is always colder than the air is wrong because spirit in a bottle is at room temperature. Option It gives out latent heat to the skin has the direction wrong, and would make the skin **warmer**. Option It stops the blood from flowing is wrong because the spirit only cools the skin.
""", "Book 2, page 228")

idea("easy", B, "When does a liquid **boil**?",
     "When its saturated vapour pressure equals the outside pressure", ["When its saturated vapour pressure is zero", "When all its molecules have the same speed", "When its temperature reaches 100 °C, for every liquid"], "D", r"""
Bubbles of vapour can form inside the liquid only when the vapour pressure in them can balance the pressure outside. This happens when the **s.v.p. equals the outside pressure**.

Option When its saturated vapour pressure is zero is wrong because no vapour could form then. Option When all its molecules have the same speed never happens in a liquid. Option When its temperature reaches 100 °C, for every liquid is true only for pure water at standard pressure.
""", "Book 2, page 233")

idea("easy", H, "What is the **dew point**?",
     "The temperature at which the water vapour in the air just saturates it", ["The temperature at which dew boils", "The temperature at which water freezes", "The highest temperature of the day"], "A", r"""
When air is cooled, it can hold less and less water vapour. At the **dew point** the vapour already present is just enough to saturate it. Below this, dew forms.

Option The temperature at which dew boils is $100^\circ\text{C}$, because dew is water. Option The temperature at which water freezes is $0^\circ\text{C}$. Option The highest temperature of the day has nothing to do with saturated air.
""", "Book 2, page 234")

idea("easy", H, "What does a **wet-and-dry-bulb hygrometer** measure?",
     "The relative humidity of the air", ["The relative density of a liquid", "The pressure of the air", "The speed of the wind"], "B", r"""
Water evaporates from the wet bulb and cools it. The difference between the two thermometers is used to find the **relative humidity**.

Option The relative density of a liquid is measured with a **hydrometer**. The two names are easy to mix up. Option The pressure of the air is measured with a barometer. Option The speed of the wind is measured with an anemometer.
""", "Book 2, pages 234-235")

idea("easy", B, "What is it called when a solid changes **straight into vapour** without becoming a liquid?",
     "Sublimation", ["Condensation", "Fusion", "Evaporation"], "C", r"""
Iodine crystals and dry ice (solid carbon dioxide) do this. The change is called **sublimation**.

Option Condensation is the change from vapour to liquid. Option Fusion is another name for melting, the change from solid to liquid. Option Evaporation is the change from **liquid** to vapour.
""", "Book 2, page 231")

calc("easy", H, "A certain volume of air holds 12 g of water vapour. At the same temperature, 20 g would saturate it. What is the relative humidity?",
     "60%", ["167%", "8%", "40%"], "D", r"""
$\text{R.H.} = \dfrac{\text{mass of vapour present}}{\text{mass needed to saturate}} \times 100\% = \dfrac{12}{20} \times 100\% = 60\%$

Option 167% divides the wrong way round. Option 8% subtracts the masses. Option 40% is how much more vapour the air could take.
""", Q(60, "%"), [Q(F(2000, 12), "%"), Q(8, "%"), Q(40, "%")], rounded=True)

# ======================= MEDIUM =======================
idea("medium", B, "Food cooks faster in a **pressure cooker** than in an open pot. Why?",
     "The higher pressure makes the water boil at a higher temperature", ["The higher pressure makes the water boil at a lower temperature", "The thick metal gives out extra heat", "The steam cannot touch the food"], "A", r"""
The trapped steam raises the pressure on the water. Its boiling point goes up to about $120^\circ\text{C}$, so the food is cooked at a **higher temperature**.

Option The higher pressure makes the water boil at a lower temperature is the opposite. That happens on a high mountain, where the pressure is **low**. Option The thick metal gives out extra heat is wrong because the metal only passes on the heat of the fire. Option The steam cannot touch the food is wrong because the food is surrounded by steam.
""", "Book 2, pages 230-231")

idea("medium", B, "Which statement about boiling and evaporation is correct?",
     "Boiling takes place at a fixed temperature for a given pressure, but evaporation takes place at any temperature", ["Evaporation takes place only at the boiling point", "Wind speeds up boiling but not evaporation", "Boiling needs latent heat but evaporation does not"], "B", r"""
At a given pressure a pure liquid boils at **one** temperature. It evaporates at **all** temperatures.

Option Evaporation takes place only at the boiling point is wrong because a puddle dries up far below $100^\circ\text{C}$. Option Wind speeds up boiling but not evaporation has the two the wrong way round. Option Boiling needs latent heat but evaporation does not is wrong because both turn liquid into vapour, and this always needs latent heat.
""", "Book 2, page 230")

idea("medium", B, "How does the kinetic theory explain why a liquid **cools** as it evaporates?",
     "The fastest molecules escape, so the average energy of the rest is lower", ["The slowest molecules escape, so the average energy of the rest is higher", "All the molecules slow down as they reach the surface", "The molecules that are left become heavier"], "C", r"""
Only the **fastest** molecules can break away from the surface. Those left behind have a lower average kinetic energy, which means a lower temperature.

Option The slowest molecules escape, so the average energy of the rest is higher would make the liquid warmer. Option All the molecules slow down as they reach the surface is wrong because the fast ones have enough energy to escape. Option The molecules that are left become heavier is wrong because molecules do not change their mass.
""", "Book 2, page 229")

idea("medium", H, "A bottle of water from a refrigerator is left on a table in a humid room. Drops of water soon cover the **outside** of the bottle. Where do they come from?",
     "Water vapour in the air condenses on the cold bottle", ["Water passes through the wall of the bottle", "Ice on the inside melts and flows out", "Water evaporates from the table"], "D", r"""
The bottle cools the air next to it **below its dew point**. The air can no longer hold all its vapour, so some of it condenses on the bottle.

Option Water passes through the wall of the bottle is wrong because glass and plastic are waterproof. Option Ice on the inside melts and flows out is wrong because the drops form even on a closed bottle with no ice. Option Water evaporates from the table is wrong because the table is dry.
""", "Book 2, page 234")

calc("medium", H, r"The temperature of a room is $30^\circ\text{C}$ and the dew point is $20^\circ\text{C}$. The saturated vapour pressure of water is 31.8 mmHg at $30^\circ\text{C}$ and 17.5 mmHg at $20^\circ\text{C}$. What is the relative humidity?",
     "55%", ["67%", "182%", "45%"], "A", r"""
$\text{R.H.} = \dfrac{\text{s.v.p. at the dew point}}{\text{s.v.p. at the air temperature}} \times 100\% = \dfrac{17.5}{31.8} \times 100\% = 55\%$

Option 67% divides the temperatures: $\dfrac{20}{30}$. Option 182% divides the wrong way round. Option 45% is $100\% - 55\%$.
""", Q(1750 / 31.8, "%"), [Q(200 / 3, "%"), Q(3180 / 17.5, "%"), Q(100 - 1750 / 31.8, "%")], rounded=True)

idea("medium", H, "The two thermometers of a wet-and-dry-bulb hygrometer show **exactly the same** temperature. What does this tell you about the air?",
     "It is saturated with water vapour", ["It contains no water vapour", "Its relative humidity is about 50%", "It is below its dew point by many degrees"], "B", r"""
The wet bulb is cooled by evaporation. If it is not cooler than the dry bulb, no water is evaporating. This happens when the air is **saturated**, with a relative humidity of 100%.

Option It contains no water vapour would make the evaporation fast and the difference very **large**. Option Its relative humidity is about 50% would still give some difference. Option It is below its dew point by many degrees is not possible for long, because the extra vapour would condense.
""", "Book 2, page 235")

idea("medium", B, "Water boils at about $95^\\circ\\text{C}$ in a town high in the mountains. What is the reason?",
     "The air pressure is lower there", ["The air pressure is higher there", "The water there contains salt", "The air is colder there"], "C", r"""
High above sea level the **air pressure is lower**. The s.v.p. of water reaches this pressure at a lower temperature, so the water boils below $100^\circ\text{C}$.

Option The air pressure is higher there would **raise** the boiling point. Option The water there contains salt would also raise it. Option The air is colder there may be true, but it only makes the water take longer to boil. It does not change the boiling point.
""", "Book 2, pages 230-231")

idea("medium", B, "Some water and its saturated vapour are in a closed cylinder with a piston. The piston is pushed in **slowly**, and the temperature does not change. What happens to the pressure of the vapour?",
     "It stays the same, and some vapour condenses", ["It doubles when the volume is halved", "It falls, and some water evaporates", "It rises steadily until all the water is gone"], "D", r"""
The pressure of a **saturated** vapour depends only on the temperature. When the space gets smaller, some vapour turns to liquid and the pressure stays the same.

Option It doubles when the volume is halved is Boyle's law, which a saturated vapour does not follow. Option It falls, and some water evaporates describes the first moment after the piston is pulled **out**. Option It rises steadily until all the water is gone is wrong because the amount of water increases.
""", "Book 2, page 233")

idea("medium", B, "What does the refrigerant do inside the pipes round the **freezing compartment** of a refrigerator?",
     "It evaporates and takes in latent heat", ["It condenses and gives out latent heat", "It freezes and gives out latent heat", "It burns and takes in oxygen"], "A", r"""
The liquid refrigerant **evaporates** in these pipes. The latent heat it needs comes from the inside of the refrigerator, which becomes cold.

Option It condenses and gives out latent heat happens in the pipes at the **back**, outside the cabinet. Option It freezes and gives out latent heat is wrong because the refrigerant changes only between liquid and vapour. Option It burns and takes in oxygen is wrong because no burning takes place.
""", "Book 2, page 229")

calc("medium", L, r"A runner loses 0.25 kg of sweat by evaporation. How much heat does this take from the body? (Specific latent heat of vaporization of sweat at body temperature $= 2.4 \times 10^6\text{ J/kg}$)",
     r"$6.0 \times 10^5\text{ J}$", [r"$9.6 \times 10^6\text{ J}$", r"$2.4 \times 10^6\text{ J}$", r"$6.0 \times 10^6\text{ J}$"], "B", r"""
$H = mL = 0.25 \times 2.4 \times 10^6 = 0.60 \times 10^6 = 6.0 \times 10^5\text{ J}$

Option $9.6 \times 10^6\text{ J}$ divides by the mass. Option $2.4 \times 10^6\text{ J}$ is the heat for 1 kg. Option $6.0 \times 10^6\text{ J}$ makes a mistake with the powers of 10.
""", Q(6e5, "J"), [Q(9.6e6, "J"), Q(2.4e6, "J"), Q(6e6, "J")])

idea("medium", H, "Why does a person sweat but still feel hot and sticky in very **humid** weather?",
     "Sweat evaporates slowly because the air is nearly saturated", ["Sweat evaporates too fast to cool the skin", "Humid air gives the skin extra latent heat of fusion", "The body stops making sweat in humid air"], "C", r"""
Sweating cools the body only if the sweat **evaporates**. Humid air already holds nearly all the vapour it can, so evaporation is slow and the sweat stays on the skin.

Option Sweat evaporates too fast to cool the skin is wrong because fast evaporation cools **more**. Option Humid air gives the skin extra latent heat of fusion is wrong because fusion is melting, which does not happen here. Option The body stops making sweat in humid air is wrong because the person is sweating.
""", "Book 2, page 233")

# ======================= HARD =======================
calc("hard", H, r"The air in a room of volume $50\text{ m}^3$ has a relative humidity of 70%. Saturated air at the same temperature holds 20 g of water vapour in each cubic metre. How much **more** water could evaporate into the room before the air is saturated?",
     "300 g", ["700 g", "1000 g", "6 g"], "D", r"""
1. Vapour needed to saturate the room: $50 \times 20 = 1000\text{ g}$
2. Vapour present: $70\% \times 1000 = 700\text{ g}$
3. More that can evaporate: $1000 - 700 = 300\text{ g}$

Option 700 g is the vapour already in the air. Option 1000 g is all the vapour that the room can hold. Option 6 g is the answer for only **one** cubic metre.
""", Q(300, "g"), [Q(700, "g"), Q(1000, "g"), Q(6, "g")])

calc("hard", H, "The table shows the saturated vapour pressure (s.v.p.) of water.\n\n| Temperature (°C) | 10 | 15 | 20 | 25 |\n|---|---|---|---|---|\n| S.v.p. (mmHg) | 9.2 | 12.8 | 17.5 | 23.8 |\n\nOn a day when the air is at $25^\\circ\\text{C}$, the pressure of the water vapour in the air is 12.8 mmHg. What is the relative humidity?",
     "54%", ["60%", "73%", "46%"], "A", r"""
The vapour pressure in the air is 12.8 mmHg. The s.v.p. at the air temperature, $25^\circ\text{C}$, is 23.8 mmHg:

$\text{R.H.} = \dfrac{12.8}{23.8} \times 100\% = 54\%$

The table also shows that the dew point is $15^\circ\text{C}$.

Option 60% divides the temperatures: $\dfrac{15}{25}$. Option 73% uses the s.v.p. at $20^\circ\text{C}$. Option 46% is $100\% - 54\%$.
""", Q(1280 / 23.8, "%"), [Q(60, "%"), Q(1280 / 17.5, "%"), Q(100 - 1280 / 23.8, "%")], rounded=True)

idea("hard", B, "Water in a round flask is boiled. The flask is taken off the fire, corked and turned upside down. The water stops boiling. **Cold** water is then poured on the flask, and the water inside boils again. Why?",
     "The cold water condenses the vapour, so the pressure inside falls", ["The cold water gives heat to the water inside", "The cold water raises the pressure inside", "The cork lets cold air into the flask"], "B", r"""
Cooling the flask makes the vapour above the water **condense**. The pressure on the water falls, so its boiling point falls below its temperature at that moment, and it boils.

Option The cold water gives heat to the water inside is wrong because heat flows from hot to cold. Option The cold water raises the pressure inside is the opposite. A higher pressure would **stop** the boiling. Option The cork lets cold air into the flask is wrong because the flask is sealed.
""", "Book 2, page 230")

calc("hard", L, r"10 g of ether evaporates quickly from a dish that stands on a film of water at $0^\circ\text{C}$. Half of the latent heat comes from the water. What mass of ice is formed? (Specific latent heat of vaporization of ether $= 3.7 \times 10^5\text{ J/kg}$, specific latent heat of fusion of ice $= 3.36 \times 10^5\text{ J/kg}$)",
     "5.5 g", ["11.0 g", "4.5 g", "5.0 g"], "C", r"""
1. Latent heat taken in by the ether: $0.010 \times 3.7 \times 10^5 = 3700\text{ J}$
2. Half of it comes from the water: $1850\text{ J}$
3. Mass frozen: $\dfrac{1850}{3.36 \times 10^5} = 0.0055\text{ kg} = 5.5\text{ g}$

Option 11.0 g takes all the heat from the water. Option 4.5 g divides the two latent heats the wrong way round. Option 5.0 g takes the two latent heats as equal.
""", Q(1850 / 3.36e5, "kg"), [Q(3700 / 3.36e5, "kg"), Q(5 * 3.36 / 3.7, "g"), Q(5, "g")], rounded=True)

calc("hard", H, r"The air in a sealed room is at $20^\circ\text{C}$ and is just saturated. The room is warmed to $30^\circ\text{C}$, and no water vapour is added or removed. Saturated air holds 17 g of vapour in each cubic metre at $20^\circ\text{C}$ and 30 g at $30^\circ\text{C}$. What is the relative humidity now?",
     "57%", ["100%", "176%", "43%"], "D", r"""
The mass of vapour is still 17 g in each cubic metre, but the warmer air **could** hold 30 g:

$\text{R.H.} = \dfrac{17}{30} \times 100\% = 57\%$

This is why warming the air makes it feel drier.

Option 100% forgets that warm air can hold more vapour. Option 176% divides the wrong way round, and relative humidity cannot be more than 100%. Option 43% is $100\% - 57\%$.
""", Q(1700 / 30, "%"), [Q(100, "%"), Q(3000 / 17, "%"), Q(100 - 1700 / 30, "%")], rounded=True)

idea("hard", B, "Salt water is boiled in an open pot. How does its temperature change while it **keeps boiling**, and why?",
     "It rises slowly, because the salt becomes more concentrated", ["It stays at 100 °C, because the water is boiling", "It falls slowly, because latent heat is lost", "It rises quickly, because the pressure on it rises"], "A", r"""
Dissolved salt **raises** the boiling point. As water boils away, the salt left behind becomes more concentrated, so the boiling point goes on rising slowly.

Option It stays at 100 °C, because the water is boiling is true only for **pure** water at standard pressure. Option It falls slowly, because latent heat is lost is wrong because the fire supplies the latent heat. Option It rises quickly, because the pressure on it rises is wrong because the pressure on an open pot does not change.
""", "Book 2, page 231")

calc("hard", H, r"Air at $30^\circ\text{C}$ holds 24 g of water vapour in each cubic metre. It is cooled to $15^\circ\text{C}$, at which saturated air holds only 13 g in each cubic metre. How much water condenses from $200\text{ m}^3$ of this air? Ignore the change in volume of the air.",
     "2.2 kg", ["4.8 kg", "2.6 kg", "11 kg"], "B", r"""
1. Each cubic metre must lose $24 - 13 = 11\text{ g}$
2. From $200\text{ m}^3$: $200 \times 11 = 2200\text{ g} = 2.2\text{ kg}$

This is how an air conditioner removes water from the air.

Option 4.8 kg is all the vapour in the air at first. Option 2.6 kg is the vapour that **stays** in the air. Option 11 kg uses $1000\text{ m}^3$ instead of $200\text{ m}^3$.
""", Q(2.2, "kg"), [Q(4.8, "kg"), Q(2.6, "kg"), Q(11, "kg")])

paper.write(sys.argv[1])
