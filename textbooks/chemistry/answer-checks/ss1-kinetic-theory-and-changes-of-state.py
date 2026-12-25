r"""SS1 Kinetic theory of matter and changes of state questions (Essential Chemistry, Chapter 6, pages 102-107).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss1-kinetic-theory-and-changes-of-state.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("States of Matter and Gas Laws")
calc, idea = paper.calc, paper.idea
K, C = "Kinetic theory of matter", "Changes of state and vapour pressure"

# ======================= EASY =======================
idea("easy", K, "How do the particles of a **solid** move?",
     "They vibrate about fixed positions", ["They move freely at high speed", "They slide past one another", "They do not move at all"], "A", r"""
Strong forces hold the particles of a solid in place, so they can only **vibrate**.

Option They move freely at high speed describes a gas. Option They slide past one another describes a liquid. Option They do not move at all is wrong because all particles have some kinetic energy above absolute zero.
""", "Page 102")

idea("easy", C, "Drops of water form on the outside of a bottle taken from a fridge. What is this change of state called?",
     "Condensation", ["Evaporation", "Sublimation", "Melting"], "B", r"""
Water vapour in the air touches the cold bottle, loses energy and turns to liquid. A change from gas to liquid is **condensation**.

Option Evaporation is the change from liquid to gas. Option Sublimation is the change from solid straight to gas. Option Melting is the change from solid to liquid.
""", "Page 106")

idea("easy", K, "Palm oil is poured from a bottle into a wide bowl. What changes?",
     "Its shape only", ["Its volume only", "Its shape and its volume", "Its mass and its volume"], "C", r"""
The oil is a **liquid**. Its particles can slide past one another, so it takes the shape of the bowl. They stay just as close together, so its volume is the same.

Option Its volume only is wrong because the volume of a liquid is fixed. Option Its shape and its volume describes a gas, which spreads out to fill its container. Option Its mass and its volume is wrong because no oil is added or lost.
""", "Page 103")

idea("easy", K, "Why is it easy to **compress** a gas?",
     "There are large spaces between its particles", ["Its particles are soft", "Its particles are not moving", "Its particles attract each other strongly"], "D", r"""
In a gas, the particles are far apart. Pressing on the gas pushes them **closer together**.

Option Its particles are soft is wrong because the particles themselves don't get smaller. Option Its particles are not moving is wrong because they move very fast. Option Its particles attract each other strongly is wrong because the forces between them are very weak.
""", "Page 103")

idea("easy", C, "Which statement about **evaporation** is true?",
     "It happens at the surface at any temperature", ["It happens only at the boiling point", "It happens all through the liquid", "It happens only when a flame is used"], "A", r"""
Fast particles at the **surface** can escape at any temperature. This is why wet clothes dry without boiling.

Option It happens only at the boiling point is true of boiling. Option It happens all through the liquid is also true of boiling, when bubbles form inside the liquid. Option It happens only when a flame is used is wrong because evaporation takes heat from the surroundings.
""", "Pages 104-105")

idea("easy", K, "Tiny specks of pollen in water are seen to move about in a **random**, jerky way. What is this movement called?",
     "Brownian motion", ["Osmosis", "Sublimation", "Convection"], "B", r"""
In **Brownian motion**, the specks are hit from all sides by moving water molecules that are too small to see.

Option Osmosis is the movement of water through a thin membrane. Option Sublimation is a change from solid to gas. Option Convection is the movement of a warm liquid or gas in one direction, which carries heat.
""", "Page 107")

idea("easy", C, "Camphor balls kept among clothes slowly get smaller, but the clothes stay **dry**. What is happening to the camphor?",
     "Sublimation", ["Melting", "Condensation", "Freezing"], "C", r"""
The camphor changes from a solid **straight to a gas**, so no liquid is seen.

Option Melting would make the clothes wet with liquid camphor. Option Condensation is the change from gas to liquid. Option Freezing is the change from liquid to solid.
""", "Page 104")

idea("easy", C, "The temperature of melting ice stays at 0 °C, although it is being heated. What is the heat used for?",
     "Overcoming the forces between the particles", ["Making the particles bigger", "Raising the temperature of the thermometer only", "Turning the ice into a new substance"], "D", r"""
The heat separates the particles from their fixed places in the solid. It is called **latent** (hidden) heat, because the temperature does not rise.

Option Making the particles bigger is wrong because particles don't change size. Option Raising the temperature of the thermometer only is wrong because the thermometer also stays at 0 °C. Option Turning the ice into a new substance is wrong because melting is a physical change, and water is the same substance as ice.
""", "Page 104")

# ======================= MEDIUM =======================
idea("medium", C, "The vapour pressure of ethanol reaches 760 mmHg at 78 °C. What does this tell you?",
     "Ethanol boils at 78 °C at normal pressure", ["Ethanol freezes at 78 °C at normal pressure", "Ethanol does not evaporate below 78 °C", "Ethanol can't be a gas above 78 °C"], "A", r"""
A liquid boils when its vapour pressure is **equal to the pressure of the air** above it. Normal atmospheric pressure is 760 mmHg, so ethanol boils at 78 °C.

Option Ethanol freezes at 78 °C at normal pressure is wrong because the freezing point has nothing to do with reaching 760 mmHg. Option Ethanol does not evaporate below 78 °C is wrong because a liquid evaporates at any temperature. Option Ethanol can't be a gas above 78 °C is wrong because at normal pressure it is a gas above its boiling point.
""", "Page 105")

idea("medium", C, "On the high ground of the Jos Plateau, water boils at a little **below** 100 °C. Why?",
     "The atmospheric pressure is lower there", ["The atmospheric pressure is higher there", "The water there is purer", "The water there is lighter"], "B", r"""
The higher you go, the lower the pressure of the air. The vapour pressure of the water reaches this **lower pressure** at a lower temperature.

Option The atmospheric pressure is higher there would raise the boiling point. Option The water there is purer is wrong because pure water boils at 100 °C at normal pressure, not below it. Option The water there is lighter is wrong because water molecules have the same mass everywhere.
""", "Page 106")

idea("medium", C, "Why do beans cook **faster** in a pressure cooker than in an open pot?",
     "The higher pressure makes the water boil at a higher temperature", ["The higher pressure makes the water boil at a lower temperature", "The steam contains more oxygen", "The beans stay out of the water"], "C", r"""
Steam trapped in the cooker raises the pressure. The water then boils at about 120 °C, and food cooks faster in **hotter** water.

Option The higher pressure makes the water boil at a lower temperature is the wrong way round. It describes what happens on a high mountain. Option The steam contains more oxygen is wrong because steam is only water. Option The beans stay out of the water is wrong because they are cooked in it.
""", "Page 106")

idea("medium", C, "Methylated spirit feels **cold** as it evaporates from your skin. What is the reason?",
     "The fastest particles leave, so the liquid left behind is cooler", ["The slowest particles leave, so the liquid left behind is cooler", "The spirit reacts with the skin and takes in heat", "The spirit is always colder than the air in the room"], "D", r"""
Only particles with a lot of kinetic energy can escape. The **average** energy of those left behind falls, so the liquid cools and takes heat from your skin.

Option The slowest particles leave, so the liquid left behind is cooler is wrong because slow particles can't break away. If they did, the liquid would get warmer. Option The spirit reacts with the skin and takes in heat is wrong because evaporation is a physical change. Option The spirit is always colder than the air in the room is wrong because it starts at room temperature.
""", "Page 104")

calc("medium", K, "Mercury freezes at -39 °C. What is this temperature on the **Kelvin** scale?",
     "234 K", ["312 K", "39 K", "273 K"], "A", r"""
$T = -39 + 273 = 234$ K

Option 312 K adds 39 to 273 and ignores the minus sign. Option 39 K only drops the minus sign. Option 273 K is 0 °C, the freezing point of water.
""", Q(-39 + 273, "K"), [Q(39 + 273, "K"), Q(39, "K"), Q(273, "K")])

idea("medium", K, "Which of these is an assumption of the kinetic theory for an **ideal** gas?",
     "The forces between the molecules are negligible", ["The molecules are at rest", "The molecules lose energy at every collision", "The molecules take up most of the space in the container"], "B", r"""
The molecules of an ideal gas are taken to be so far apart that they **don't attract** each other.

Option The molecules are at rest is wrong because they are in constant, rapid, random motion. Option The molecules lose energy at every collision is wrong because the collisions are taken to be perfectly elastic. Option The molecules take up most of the space in the container is wrong because their own volume is taken to be negligible.
""", "Pages 106-107")

idea("medium", K, "A sealed metal can of gas is left in the sun. Why does the **pressure** inside it rise?",
     "The molecules hit the walls harder and more often", ["The molecules get bigger", "The number of molecules increases", "The molecules attract each other more strongly"], "C", r"""
Heating gives the molecules more kinetic energy, so they move **faster**. They hit the walls more often and with more force.

Option The molecules get bigger is wrong because heating does not change their size. Option The number of molecules increases is wrong because the can is sealed. Option The molecules attract each other more strongly would lower the pressure, not raise it.
""", "Pages 103 and 107")

idea("medium", C, "A substance melts at -7 °C and boils at 59 °C. In what state is it at a room temperature of **28 °C**?",
     "Liquid", ["Solid", "Gas", "A mixture of solid and liquid"], "D", r"""
28 °C is **above** the melting point and **below** the boiling point, so the substance is a liquid. (This is bromine.)

Option Solid would need a temperature below -7 °C. Option Gas would need a temperature above 59 °C. Option A mixture of solid and liquid exists only at the melting point.
""", "Pages 104-106")

idea("medium", C, "Which condition would make a wet shirt dry more **slowly**?",
     "Damp air", ["A strong wind", "Hot sunshine", "Spreading the shirt out"], "A", r"""
**Damp** (humid) air already holds a lot of water vapour. More vapour turns back to liquid, so the shirt dries slowly.

Option A strong wind carries the vapour away, so drying is faster. Option Hot sunshine gives the water particles more energy to escape. Option Spreading the shirt out gives a larger surface for evaporation.
""", "Pages 104-105")

idea("medium", C, "A closed flask contains some water and its vapour. What would **increase** the saturated vapour pressure?",
     "Warming the flask", ["Adding more water", "Using a bigger flask", "Cooling the flask"], "B", r"""
The saturated vapour pressure of a liquid depends on its **temperature**. Warmer particles have more energy, so more of them escape.

Option Adding more water does not change it, as long as some liquid is there. Option Using a bigger flask only means that more water evaporates before the same pressure is reached. Option Cooling the flask lowers it.
""", "Page 105")

idea("medium", C, "A pure solid is heated until it is all gas. On the graph of temperature against time, where are **solid and liquid** both present?",
     "The first flat part", ["The first sloping part", "The second flat part", "The last sloping part"], "C", r"""
The graph is flat while the state is changing. The **first** flat part is melting, when solid and liquid exist together at the melting point.

Option The first sloping part is the solid getting hotter. Option The second flat part is boiling, when liquid and gas are both present. Option The last sloping part is the gas getting hotter.
""", "Pages 104 and 120")

# ======================= HARD =======================
idea("hard", K, "Under which conditions does a **real** gas behave least like an ideal gas?",
     "Low temperature and high pressure", ["High temperature and low pressure", "High temperature and high pressure", "Low temperature and low pressure"], "D", r"""
At **high pressure** the molecules are close together, and at **low temperature** they move slowly. The forces between them, and their own volume, can then no longer be ignored.

Option High temperature and low pressure is where a real gas is **most** like an ideal gas. Option High temperature and high pressure is less serious, because fast molecules are less affected by the forces. Option Low temperature and low pressure is also less serious, because the molecules are far apart.
""", "Page 107")

idea("hard", C, "At 30 °C, the vapour pressures of liquids P, Q and R are 10 kPa, 35 kPa and 90 kPa. Which liquid has the **highest** boiling point?",
     "P", ["Q", "R", "All three boil at the same temperature"], "A", r"""
A liquid boils when its vapour pressure reaches atmospheric pressure, about 101 kPa. **P** has the lowest vapour pressure, so it must be heated the most.

Option Q needs less heating than P, because it starts at 35 kPa. Option R has the lowest boiling point, because 90 kPa is already close to atmospheric pressure. Option All three boil at the same temperature is wrong because their vapour pressures are different at the same temperature.
""", "Pages 105-106")

idea("hard", C, "Warm water at 60 °C is sealed in a flask. When the air above it is pumped out, the water starts to **boil**, although it is not heated. Why?",
     "The pressure above it falls to the vapour pressure of water at 60 °C", ["The temperature of the water rises to 100 °C", "The water splits into hydrogen and oxygen", "The vapour pressure of the water falls to zero"], "B", r"""
Water boils when its vapour pressure equals the pressure above it. Pumping out the air **lowers the pressure** until this happens at 60 °C.

Option The temperature of the water rises to 100 °C is wrong because no heat is supplied. In fact, the water cools as it boils. Option The water splits into hydrogen and oxygen is wrong because the bubbles are water vapour. Option The vapour pressure of the water falls to zero is wrong because then no bubbles could form at all.
""", "Pages 105-106")

idea("hard", C, "The **critical temperature** of oxygen is -118 °C. What does this mean?",
     "Above -118 °C, no pressure can turn oxygen into a liquid", ["Oxygen boils at -118 °C at normal pressure", "Oxygen freezes at -118 °C at normal pressure", "Below -118 °C, oxygen can only be a solid"], "C", r"""
Above its critical temperature, a gas **can't be liquefied by pressure alone**. Oxygen must first be cooled below -118 °C.

Option Oxygen boils at -118 °C at normal pressure is wrong because it boils at -183 °C. Option Oxygen freezes at -118 °C at normal pressure is wrong because it freezes at about -219 °C. Option Below -118 °C, oxygen can only be a solid is wrong because it can be a gas or a liquid there, depending on the pressure.
""", "Page 106")

idea("hard", C, "Some water is left in a **closed** jar for a day, and its level stops falling. What is happening now?",
     "Water evaporates and vapour condenses at the same rate", ["Evaporation has stopped completely", "All the vapour has turned back to water", "Vapour condenses faster than water evaporates"], "D", r"""
The vapour is now saturated. Particles keep leaving and returning to the liquid at **equal rates**. This is called a dynamic equilibrium.

Option Evaporation has stopped completely is wrong because particles never stop escaping. Option All the vapour has turned back to water is wrong because the space above the water is full of vapour. Option Vapour condenses faster than water evaporates would make the level rise.
""", "Page 105")

calc("hard", C, "It takes 334 J of heat to melt 1 g of ice at 0 °C. What mass of ice at 0 °C can be **melted** by 50.1 kJ of heat?",
     "150 g", ["0.15 g", "167 g", "16,700 g"], "A", r"""
$50.1\text{ kJ} = 50{,}100\text{ J}$

Mass $= \dfrac{50{,}100}{334} = 150$ g

Option 0.15 g does not change kilojoules to joules. Option 167 g divides 50,100 by 300. Option 16,700 g multiplies 50.1 by 334 and rounds off.
""", Q(F(50100, 334), "g"), [Q(F("50.1") / 334, "g"), Q(167, "g"), Q(16700, "g")])

idea("hard", K, "Helium and oxygen are at the **same temperature**. Which statement about their molecules is true?",
     "Helium molecules move faster on average, because they are lighter", ["Oxygen molecules move faster on average, because they are heavier", "Both move at the same average speed", "Oxygen molecules have more average kinetic energy"], "B", r"""
At the same temperature, the molecules of all gases have the same **average kinetic energy**. A light molecule must move faster to have the same energy as a heavy one.

Option Oxygen molecules move faster on average, because they are heavier has it the wrong way round. Option Both move at the same average speed mixes up speed with kinetic energy. Option Oxygen molecules have more average kinetic energy is wrong because the average energy depends only on the temperature.
""", "Pages 107 and 111")

paper.write(sys.argv[1])
