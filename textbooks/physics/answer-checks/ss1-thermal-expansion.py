r"""SS1 Thermal expansion questions (New School Physics, Book 1, Chapter 4, sections 4.1-4.5, pages 38-48).

Original questions that follow the chapter: heat and temperature, effects of heat, linear, area and cubic expansivity, uses of
expansion, expansion of liquids, and the anomalous expansion of water. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss1-thermal-expansion.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q

paper = Paper("Heat Energy")
calc, idea = paper.calc, paper.idea
EXP, TEMP = "Thermal expansion", "Temperature and thermometers"
E6 = F(1, 10 ** 6)

# ======================= EASY =======================
idea("easy", TEMP, "A hot metal spoon is dropped into a cup of cold water. Which statement is correct?",
     "Heat flows from the spoon to the water until their temperatures are equal", ["Heat flows from the water to the spoon", "Cold flows from the water into the spoon", "Heat flows until the spoon and the water hold the same amount of heat"], "A", r"""
Heat always flows from the **hotter** body to the **colder** one. It stops when both are at the same **temperature**.

Option Heat flows from the water to the spoon is the wrong direction, because the water is colder. Option Cold flows from the water into the spoon is wrong because "cold" is not something that flows. The spoon gets cold because heat leaves it. Option Heat flows until the spoon and the water hold the same amount of heat is wrong because it is the temperatures that become equal, not the amounts of heat.
""", "Book 1, page 38")

idea("easy", EXP, "Small gaps filled with soft tar are left between the concrete slabs of a road. What are the gaps for?",
     "To let the slabs expand in hot weather", ["To let the slabs dry faster after rain", "To make the road less slippery", "To make the slabs lighter"], "B", r"""
Concrete **expands** when it gets hot. The soft tar is squeezed and gives the slabs room to grow. Without the gaps, the slabs would push against each other and crack or lift.

Option To let the slabs dry faster after rain is wrong because the gaps are filled with tar, not left open. Option To make the road less slippery is wrong because grip depends on the rough surface of the slabs. Option To make the slabs lighter is wrong because the gaps are far too thin to change the weight much.
""", "Book 1, page 42 (expansion gaps)")

calc("easy", EXP, r"A steel rod is 2.0 m long. Its linear expansivity is $1.2 \times 10^{-5}\text{ K}^{-1}$. By how much does it expand when its temperature rises by 50 K?",
     "1.2 mm", ["0.6 mm", "2.4 mm", "3.6 mm"], "C", r"""
$\text{Expansion} = \alpha l\theta = 1.2 \times 10^{-5} \times 2.0 \times 50 = 1.2 \times 10^{-3}\text{ m} = 1.2\text{ mm}$

Option 0.6 mm leaves out the length, 2.0 m. Option 2.4 mm uses $2\alpha$, which is for area. Option 3.6 mm uses $3\alpha$, which is for volume.
""", Q(12 * E6 * 2 * 50, "m"), [Q(12 * E6 * 50, "m"), Q(2 * 12 * E6 * 2 * 50, "m"), Q(3 * 12 * E6 * 2 * 50, "m")])

calc("easy", EXP, r"The linear expansivity of brass is $1.9 \times 10^{-5}\text{ K}^{-1}$. What is its **cubic** expansivity?",
     r"$5.7 \times 10^{-5}\text{ K}^{-1}$", [r"$1.9 \times 10^{-5}\text{ K}^{-1}$", r"$3.8 \times 10^{-5}\text{ K}^{-1}$", r"$6.3 \times 10^{-6}\text{ K}^{-1}$"], "D", r"""
A solid expands in three directions, so its cubic expansivity is three times its linear expansivity:

$\gamma = 3\alpha = 3 \times 1.9 \times 10^{-5} = 5.7 \times 10^{-5}\text{ K}^{-1}$

Option $1.9 \times 10^{-5}\text{ K}^{-1}$ is the linear expansivity, unchanged. Option $3.8 \times 10^{-5}\text{ K}^{-1}$ is $2\alpha$, the **area** expansivity. Option $6.3 \times 10^{-6}\text{ K}^{-1}$ divides by 3 instead of multiplying.
""", Q(3 * 19 * E6, "K^{-1}"), [Q(19 * E6, "K^{-1}"), Q(2 * 19 * E6, "K^{-1}"), Q(F(19, 3) * E6, "K^{-1}")], rounded=True)

idea("easy", EXP, "At what temperature does a fixed mass of water have its **smallest** volume?",
     r"$4^\circ\text{C}$", [r"$0^\circ\text{C}$", r"$20^\circ\text{C}$", r"$100^\circ\text{C}$"], "A", r"""
Water contracts as it cools, but only down to $4^\circ\text{C}$. Below that, it **expands** until it freezes. So its volume is smallest, and its density greatest, at $4^\circ\text{C}$. This is called the anomalous expansion of water.

Option $0^\circ\text{C}$ is a common guess, but water has already expanded a little by then. Option $20^\circ\text{C}$ is about the temperature of a cool room, and the water would still contract if cooled further. Option $100^\circ\text{C}$ is the boiling point, where the volume of liquid water is greatest.
""", "Book 1, page 47")

idea("easy", EXP, "A straight bimetallic strip is made of brass and iron joined together. Brass expands more than iron. What happens when the strip is **heated**?",
     "It bends, with the brass on the outside of the curve", ["It bends, with the iron on the outside of the curve", "It gets longer but stays straight", "The two metals melt together"], "B", r"""
The brass becomes longer than the iron. The outside of a curve is longer than the inside, so the strip bends with the **brass on the outside**.

Option It bends, with the iron on the outside of the curve is what happens when the strip is **cooled**, because brass also contracts more. Option It gets longer but stays straight would need both metals to expand equally. Option The two metals melt together would need a much higher temperature.
""", "Book 1, page 43")

idea("easy", TEMP, "According to the kinetic theory, the temperature of a body is a measure of what?",
     "The average kinetic energy of its molecules", ["The total number of its molecules", "The size of its molecules", "The average distance between its molecules"], "C", r"""
The molecules of a body are always moving. When the body gets hotter, they move faster, so their **average kinetic energy** rises.

Option The total number of its molecules depends on how much substance there is. A cup and a bucket of water can be at the same temperature. Option The size of its molecules does not change when the body is heated. Option The average distance between its molecules usually grows on heating, but that is **expansion**, not temperature.
""", "Book 1, page 39")

idea("easy", EXP, "A thick glass tumbler cracks when boiling water is poured into it. Why?",
     "The inside of the glass expands before the outside does", ["The glass melts where the water touches it", "The water contracts and pulls the glass inwards", "The outside of the glass expands before the inside does"], "D", r"""
Glass is a poor conductor of heat. The **inside** gets hot and expands at once, but the outside is still cool. This strain cracks the glass.

Option The glass melts where the water touches it is wrong because glass melts at a much higher temperature than $100^\circ\text{C}$. Option The water contracts and pulls the glass inwards is wrong because a little cooling of the water does not pull on the glass. Option The outside of the glass expands before the inside does is the wrong way round, because the heat comes from the inside.
""", "Book 1, page 44")

# ======================= MEDIUM =======================
e = F(102, 100000)
calc("medium", EXP, r"A metal rod is 0.80 m long at $25^\circ\text{C}$. At $100^\circ\text{C}$, it is 1.02 mm longer. What is the linear expansivity of the metal?",
     r"$1.7 \times 10^{-5}\text{ K}^{-1}$", [r"$1.3 \times 10^{-5}\text{ K}^{-1}$", r"$1.4 \times 10^{-5}\text{ K}^{-1}$", r"$1.7 \times 10^{-2}\text{ K}^{-1}$"], "A", r"""
Temperature rise: $\theta = 100 - 25 = 75\text{ K}$

$\alpha = \dfrac{\text{expansion}}{\text{original length} \times \theta} = \dfrac{1.02 \times 10^{-3}}{0.80 \times 75} = 1.7 \times 10^{-5}\text{ K}^{-1}$

Option $1.3 \times 10^{-5}\text{ K}^{-1}$ uses 100 as the temperature rise. Option $1.4 \times 10^{-5}\text{ K}^{-1}$ leaves out the original length. Option $1.7 \times 10^{-2}\text{ K}^{-1}$ leaves the expansion in millimetres.
""", Q(e / (F(4, 5) * 75), "K^{-1}"), [Q(e / (F(4, 5) * 100), "K^{-1}"), Q(e / 75, "K^{-1}"), Q(1000 * e / (F(4, 5) * 75), "K^{-1}")], rounded=True)

calc("medium", EXP, r"An aluminium sheet has an area of $500\text{ cm}^2$. Its linear expansivity is $2.3 \times 10^{-5}\text{ K}^{-1}$. By how much does its area increase when it is heated through 40 K?",
     r"$0.92\text{ cm}^2$", [r"$0.46\text{ cm}^2$", r"$1.38\text{ cm}^2$", r"$0.023\text{ cm}^2$"], "B", r"""
For area, use $\beta = 2\alpha = 4.6 \times 10^{-5}\text{ K}^{-1}$.

$\text{Increase in area} = A\beta\theta = 500 \times 4.6 \times 10^{-5} \times 40 = 0.92\text{ cm}^2$

Option $0.46\text{ cm}^2$ uses $\alpha$ instead of $2\alpha$. Option $1.38\text{ cm}^2$ uses $3\alpha$, which is for volume. Option $0.023\text{ cm}^2$ leaves out the temperature rise.
""", Q(500 * 2 * 23 * E6 * 40, "cm^2"), [Q(500 * 23 * E6 * 40, "cm^2"), Q(500 * 3 * 23 * E6 * 40, "cm^2"), Q(500 * 2 * 23 * E6, "cm^2")])

ga, al = 180 * E6, 8 * E6
calc("medium", EXP, r"The apparent cubic expansivity of a liquid in a glass vessel is $1.80 \times 10^{-4}\text{ K}^{-1}$. The **linear** expansivity of the glass is $8.0 \times 10^{-6}\text{ K}^{-1}$. What is the real cubic expansivity of the liquid?",
     r"$2.04 \times 10^{-4}\text{ K}^{-1}$", [r"$1.88 \times 10^{-4}\text{ K}^{-1}$", r"$1.96 \times 10^{-4}\text{ K}^{-1}$", r"$1.56 \times 10^{-4}\text{ K}^{-1}$"], "C", r"""
The glass expands too, so the real expansion is larger than the one we see.

1. Cubic expansivity of the glass: $3 \times 8.0 \times 10^{-6} = 2.4 \times 10^{-5}\text{ K}^{-1}$
2. $\gamma_{real} = \gamma_{apparent} + \gamma_{glass} = 1.80 \times 10^{-4} + 0.24 \times 10^{-4} = 2.04 \times 10^{-4}\text{ K}^{-1}$

Option $1.88 \times 10^{-4}\text{ K}^{-1}$ adds the linear expansivity of the glass. Option $1.96 \times 10^{-4}\text{ K}^{-1}$ adds its area expansivity. Option $1.56 \times 10^{-4}\text{ K}^{-1}$ subtracts the cubic expansivity instead of adding it.
""", Q(ga + 3 * al, "K^{-1}"), [Q(ga + al, "K^{-1}"), Q(ga + 2 * al, "K^{-1}"), Q(ga - 3 * al, "K^{-1}")])

idea("medium", EXP, "The metal lid of a glass jar is too tight to open. It becomes loose after hot water is run over it. Why?",
     "The metal lid expands more than the glass", ["The glass expands more than the metal lid", "The metal lid contracts when it is heated", "The hot water dissolves the rim of the glass"], "D", r"""
Both the lid and the glass expand, but metal has a larger expansivity and heats up faster than glass. The **lid expands more**, so it becomes loose.

Option The glass expands more than the metal lid would make the lid even tighter. Option The metal lid contracts when it is heated is wrong because metals expand when heated. Option The hot water dissolves the rim of the glass is wrong because glass does not dissolve in water like that.
""", "Book 1, pages 40 (Table 4.1) and 44")

idea("medium", TEMP, r"Ice at $0^\circ\text{C}$ is heated slowly and stirred. What happens to the temperature while the ice is **melting**?",
     "It stays the same until all the ice has melted", ["It rises steadily from the start", "It rises only until half of the ice has melted", "It falls until all the ice has melted"], "A", r"""
While the ice melts, all the heat is used to change its **state** from solid to liquid. The temperature stays at $0^\circ\text{C}$ until no ice is left.

Option It rises steadily from the start is what happens when heating does not cause a change of state. Option It rises only until half of the ice has melted is wrong because the temperature does not rise at all while any ice is left. Option It falls until all the ice has melted is wrong because heat is being added, not removed.
""", "Book 1, pages 38 and 48")

calc("medium", EXP, r"A steel bridge is 150 m long at $15^\circ\text{C}$. The highest temperature expected is $40^\circ\text{C}$. What is the smallest expansion gap needed? (Linear expansivity of steel $= 1.2 \times 10^{-5}\text{ K}^{-1}$)",
     "4.5 cm", ["7.2 cm", "0.45 cm", "9 cm"], "B", r"""
Temperature rise: $\theta = 40 - 15 = 25\text{ K}$

$\text{Expansion} = \alpha l\theta = 1.2 \times 10^{-5} \times 150 \times 25 = 0.045\text{ m} = 4.5\text{ cm}$

Option 7.2 cm uses 40 as the temperature rise. Option 0.45 cm makes a mistake in changing metres to centimetres. Option 9 cm uses $2\alpha$, which is for area.
""", Q(12 * E6 * 150 * 25, "m"), [Q(12 * E6 * 150 * 40, "m"), Q(12 * E6 * 150 * 25 / 10, "m"), Q(2 * 12 * E6 * 150 * 25, "m")])

calc("medium", EXP, r"A brass ball has a volume of $200\text{ cm}^3$ at $20^\circ\text{C}$. The linear expansivity of brass is $1.9 \times 10^{-5}\text{ K}^{-1}$. What is its volume at $120^\circ\text{C}$?",
     r"$201.14\text{ cm}^3$", [r"$200.38\text{ cm}^3$", r"$200.76\text{ cm}^3$", r"$201.37\text{ cm}^3$"], "C", r"""
- $\gamma = 3\alpha = 5.7 \times 10^{-5}\text{ K}^{-1}$
- $\theta = 120 - 20 = 100\text{ K}$

$V_2 = V_1(1 + \gamma\theta) = 200(1 + 5.7 \times 10^{-5} \times 100) = 200 \times 1.0057 = 201.14\text{ cm}^3$

Option $200.38\text{ cm}^3$ uses $\alpha$ instead of $3\alpha$. Option $200.76\text{ cm}^3$ uses $2\alpha$, which is for area. Option $201.37\text{ cm}^3$ uses 120 as the temperature rise.
""", Q(200 * (1 + 57 * E6 * 100), "cm^3"), [Q(200 * (1 + 19 * E6 * 100), "cm^3"), Q(200 * (1 + 38 * E6 * 100), "cm^3"), Q(200 * (1 + 57 * E6 * 120), "cm^3")], rounded=True)

idea("medium", EXP, "A glass flask with a narrow tube is full of coloured water. When it is placed in hot water, the level in the tube first **falls** a little and then rises. Why does it fall at first?",
     "The glass expands before the coloured water gets hot", ["The coloured water contracts when heat first reaches it", "Some of the coloured water evaporates", "The glass contracts before the coloured water gets hot"], "D", r"""
Heat reaches the **glass** first. The flask gets bigger, so the water level drops. Then the water heats up too. It expands more than the glass, so the level rises.

Option The coloured water contracts when heat first reaches it is wrong because water at room temperature expands when heated. Option Some of the coloured water evaporates is wrong because very little evaporates in such a short time, and the level later rises. Option The glass contracts before the coloured water gets hot would make the level **rise**.
""", "Book 1, page 45")

rise = F(34, 10000) / (17 * E6 * 5)
calc("medium", EXP, r"A copper wire is 5.0 m long at $25^\circ\text{C}$. At what temperature will it be 3.4 mm longer? (Linear expansivity of copper $= 1.7 \times 10^{-5}\text{ K}^{-1}$)",
     r"$65^\circ\text{C}$", [r"$40^\circ\text{C}$", r"$15^\circ\text{C}$", r"$225^\circ\text{C}$"], "A", r"""
1. Temperature rise: $\theta = \dfrac{\text{expansion}}{\alpha l} = \dfrac{3.4 \times 10^{-3}}{1.7 \times 10^{-5} \times 5.0} = 40\text{ K}$
2. Final temperature: $25 + 40 = 65^\circ\text{C}$

Option $40^\circ\text{C}$ is only the **rise** in temperature. Option $15^\circ\text{C}$ subtracts 25 from 40 instead of adding it. Option $225^\circ\text{C}$ leaves out the length of the wire.
""", Q(25 + rise, "°C"), [Q(rise, "°C"), Q(rise - 25, "°C"), Q(25 + F(34, 10000) / (17 * E6), "°C")])

idea("medium", TEMP, "When the filament of a lamp is very hot, electrons escape from its surface. What is this effect of heat called?",
     "Thermionic emission", ["Evaporation", "Sublimation", "Thermal expansion"], "B", r"""
In **thermionic emission**, heat gives some electrons in a metal enough energy to leave its surface.

Option Evaporation is the escape of **molecules** from the surface of a liquid. Option Sublimation is the change of a solid straight to a gas. Option Thermal expansion is an increase in size, and nothing leaves the surface.
""", "Book 1, page 38; WAEC syllabus, topic 16(b)")

idea("medium", EXP, "How does the bimetallic strip in an electric pressing iron stop the iron from getting too hot?",
     "It bends and breaks the circuit", ["It melts and breaks the circuit", "It bends and carries the heat away", "It shrinks and lets a larger current flow"], "C", r"""
When the iron reaches the set temperature, the strip **bends** away from its contact. This **breaks the circuit** and the heater goes off. When the iron cools, the strip straightens and the heater comes on again.

Option It melts and breaks the circuit describes a **fuse**, which works only once. Option It bends and carries the heat away is wrong because the strip is a switch, not a cooler. Option It shrinks and lets a larger current flow would make the iron even hotter.
""", "Book 1, page 44")

# ======================= HARD =======================
lb = F(57 * 12, 19)
calc("hard", EXP, r"A steel rod is 57 cm long. A brass rod is to be chosen so that the **difference** in length between the two rods is the same at every temperature. How long must the brass rod be? (Linear expansivities: steel $1.2 \times 10^{-5}\text{ K}^{-1}$, brass $1.9 \times 10^{-5}\text{ K}^{-1}$)",
     "36 cm", ["90.25 cm", "57 cm", "21 cm"], "D", r"""
The difference stays the same only if both rods expand by the **same amount** for each kelvin:

$l_{brass} \times 1.9 \times 10^{-5} = 57 \times 1.2 \times 10^{-5}$

$l_{brass} = \dfrac{57 \times 1.2}{1.9} = 36\text{ cm}$

Brass expands more for each centimetre, so the brass rod must be shorter.

Option 90.25 cm turns the ratio upside down. Option 57 cm uses equal lengths, but the brass would then expand more. Option 21 cm is the difference between the two lengths.
""", Q(lb, "cm"), [Q(F(57 * 19, 12), "cm"), Q(57, "cm"), Q(57 - lb, "cm")])

calc("hard", EXP, r"A bottle holds 62.4 g of a liquid when full at $20^\circ\text{C}$. When it is heated to $80^\circ\text{C}$, some of the liquid overflows and 60.0 g is left. What is the **apparent** cubic expansivity of the liquid?",
     r"$6.67 \times 10^{-4}\text{ K}^{-1}$", [r"$6.41 \times 10^{-4}\text{ K}^{-1}$", r"$5.00 \times 10^{-4}\text{ K}^{-1}$", r"$4.00 \times 10^{-2}\text{ K}^{-1}$"], "A", r"""
- Mass that overflows: $62.4 - 60.0 = 2.4\text{ g}$
- Temperature rise: $80 - 20 = 60\text{ K}$

$\gamma_a = \dfrac{\text{mass that overflows}}{\text{mass left} \times \theta} = \dfrac{2.4}{60.0 \times 60} = 6.67 \times 10^{-4}\text{ K}^{-1}$

Use the mass **left**, because it is this liquid that expanded to fill the whole bottle.

Option $6.41 \times 10^{-4}\text{ K}^{-1}$ divides by the mass at the start, 62.4 g. Option $5.00 \times 10^{-4}\text{ K}^{-1}$ uses 80 as the temperature rise. Option $4.00 \times 10^{-2}\text{ K}^{-1}$ leaves out the temperature rise.
""", Q(F("2.4") / (60 * 60), "K^{-1}"), [Q(F("2.4") / (F("62.4") * 60), "K^{-1}"), Q(F("2.4") / (60 * 80), "K^{-1}"), Q(F("2.4") / 60, "K^{-1}")], rounded=True)

th = F(1, 100) / (5 * 19 * E6)
calc("hard", EXP, r"A brass ring has an inside diameter of 5.00 cm at $20^\circ\text{C}$. To what temperature must it be heated so that a rod of diameter 5.01 cm can just pass through it? (Linear expansivity of brass $= 1.9 \times 10^{-5}\text{ K}^{-1}$)",
     r"$125^\circ\text{C}$", [r"$105^\circ\text{C}$", r"$85^\circ\text{C}$", r"$73^\circ\text{C}$"], "B", r"""
The hole expands as if it were made of brass, so the diameter must grow by 0.01 cm.

1. $\theta = \dfrac{0.01}{1.9 \times 10^{-5} \times 5.00} = 105\text{ K}$ (to the nearest whole number)
2. Final temperature: $20 + 105 = 125^\circ\text{C}$

Option $105^\circ\text{C}$ is only the rise in temperature. Option $85^\circ\text{C}$ subtracts 20 instead of adding it. Option $73^\circ\text{C}$ uses $2\alpha$, but a diameter is a **length**.
""", Q(20 + th, "°C"), [Q(th, "°C"), Q(th - 20, "°C"), Q(20 + th / 2, "°C")], rounded=True)

calc("hard", EXP, r"The density of a cooking oil is $900\text{ kg/m}^3$ at $20^\circ\text{C}$. Its cubic expansivity is $7.0 \times 10^{-4}\text{ K}^{-1}$. What is its density at $80^\circ\text{C}$, to the nearest whole number?",
     r"$864\text{ kg/m}^3$", [r"$938\text{ kg/m}^3$", r"$852\text{ kg/m}^3$", r"$799\text{ kg/m}^3$"], "C", r"""
The mass stays the same but the volume grows, so the density **falls**. The temperature rise is $80 - 20 = 60\text{ K}$.

$\rho_2 = \dfrac{\rho_1}{1 + \gamma\theta} = \dfrac{900}{1 + 7.0 \times 10^{-4} \times 60} = \dfrac{900}{1.042} = 864\text{ kg/m}^3$

Option $938\text{ kg/m}^3$ multiplies by 1.042, but a hot liquid is less dense. Option $852\text{ kg/m}^3$ uses 80 as the temperature rise. Option $799\text{ kg/m}^3$ multiplies the expansivity by 3, but the value given is already the **cubic** one.
""", Q(900 / F("1.042"), "kg/m^3"), [Q(900 * F("1.042"), "kg/m^3"), Q(900 / F("1.056"), "kg/m^3"), Q(900 / F("1.126"), "kg/m^3")], rounded=True)

idea("hard", EXP, r"Water is cooled slowly from $10^\circ\text{C}$ to $0^\circ\text{C}$ without freezing. What happens to its **density**?",
     r"It increases until $4^\circ\text{C}$ and then decreases", ["It increases all the time", "It decreases all the time", r"It decreases until $4^\circ\text{C}$ and then increases"], "D", r"""
From $10^\circ\text{C}$ to $4^\circ\text{C}$, water contracts like other liquids, so its density increases. From $4^\circ\text{C}$ to $0^\circ\text{C}$, it **expands**, so its density decreases.

This is why ice forms at the **top** of a lake: the coldest water is less dense and stays at the surface.

Option It increases all the time is true for most other liquids, but not for water. Option It decreases all the time would mean that water expands all the way from $10^\circ\text{C}$. Option It decreases until $4^\circ\text{C}$ and then increases describes the **volume**, not the density.
""", "Book 1, page 47")

li, lc = F(100), F("99.97")
calc("hard", EXP, r"At $0^\circ\text{C}$, an iron rod is 100.00 cm long and a copper rod is 99.97 cm long. At about what temperature will they have the **same** length? (Linear expansivities: iron $1.2 \times 10^{-5}\text{ K}^{-1}$, copper $1.7 \times 10^{-5}\text{ K}^{-1}$)",
     r"$60^\circ\text{C}$", [r"$25^\circ\text{C}$", r"$18^\circ\text{C}$", r"$10^\circ\text{C}$"], "A", r"""
Both rods expand, but the copper one expands more and catches up. The copper must gain 0.03 cm on the iron.

For each kelvin, the copper gains about $100 \times (1.7 - 1.2) \times 10^{-5} = 5 \times 10^{-4}\text{ cm}$.

$\theta = \dfrac{0.03}{5 \times 10^{-4}} = 60\text{ K}$, so the temperature is about $60^\circ\text{C}$.

Option $25^\circ\text{C}$ uses only the expansion of the iron. Option $18^\circ\text{C}$ uses only the expansion of the copper, as if the iron stayed the same. Option $10^\circ\text{C}$ adds the two expansivities instead of subtracting them.
""", Q((li - lc) / (lc * 17 * E6 - li * 12 * E6), "°C"), [Q((li - lc) / (li * 12 * E6), "°C"), Q((li - lc) / (lc * 17 * E6), "°C"), Q((li - lc) / (lc * 17 * E6 + li * 12 * E6), "°C")], rounded=True)

idea("hard", TEMP, r"A cup holds 0.2 kg of water at $90^\circ\text{C}$. A bathtub holds 100 kg of water at $40^\circ\text{C}$. The room is at $25^\circ\text{C}$. Which statement is correct?",
     "The cup is at a higher temperature, but the bathtub gives out more heat as it cools to room temperature", ["The cup is at a higher temperature, so it gives out more heat as it cools to room temperature", "The bathtub is at a higher temperature because it holds more water", "Both give out the same heat because both contain water"], "B", r"""
Temperature tells us how **hot** a body is. Heat is **energy**, and it also depends on the mass.

- Cup: 0.2 kg cools by 65 K, and $0.2 \times 65 = 13$
- Bathtub: 100 kg cools by 15 K, and $100 \times 15 = 1500$

Both are water, so the bathtub gives out over 100 times as much heat.

Option The cup is at a higher temperature, so it gives out more heat as it cools to room temperature mixes up temperature and heat. Option The bathtub is at a higher temperature because it holds more water is wrong because temperature does not depend on the amount of water. Option Both give out the same heat because both contain water ignores the different masses and temperatures.
""", "Book 1, pages 38-39; the comparison is worked out in the explanation")

paper.write(sys.argv[1])
