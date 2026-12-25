r"""SS3 Metals and their extraction questions (Essential Chemistry, Chapter 29, pages 486-489).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss3-metals-and-their-extraction.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Metals and Their Compounds")
calc, idea = paper.calc, paper.idea
P, X = "Properties and reactivity of metals", "Extraction of metals"

# ======================= EASY =======================
idea("easy", P, "Which metal is a **liquid** at room temperature?",
     "Mercury", ["Sodium", "Lead", "Silver"], "A", r"""
**Mercury** melts at about -39 °C, so it is a liquid at room temperature.

Option Sodium is a soft solid that melts at 98 °C. Option Lead melts at 327 °C. Option Silver melts at about 960 °C.
""", "Page 487")

idea("easy", P, "Metals are **malleable**. What does this mean?",
     "They can be hammered into sheets", ["They can be drawn into wires", "They shine when polished", "They ring when they are hit"], "B", r"""
The layers of atoms in a metal can slide over each other, so it changes shape without breaking.

Option They can be drawn into wires means ductile. Option They shine when polished means they have lustre. Option They ring when they are hit means sonorous.
""", "Page 486")

idea("easy", X, "What is an **ore**?",
     "A rock from which a metal can be extracted at a profit", ["A mixture of two metals", "A metal that has rusted", "A furnace for melting metals"], "C", r"""
An ore contains enough of the metal, or of its compound, to be **worth mining**.

Option A mixture of two metals is an alloy. Option A metal that has rusted is corroded iron. Option A furnace for melting metals is a piece of equipment.
""", "Page 488")

idea("easy", P, "Which of these metals is the **most** reactive?",
     "Potassium", ["Zinc", "Iron", "Copper"], "D", r"""
**Potassium** is at the top of the activity series. It loses its outer electron very easily.

Option Zinc is in the middle of the series. Option Iron is below zinc. Option Copper is below hydrogen and is the least reactive of the four.
""", "Pages 487-488")

idea("easy", X, "Which metal is usually found in the ground as the **free metal**?",
     "Gold", ["Aluminium", "Calcium", "Iron"], "A", r"""
**Gold** is so unreactive that it does not combine with oxygen or water, so it is found uncombined.

Option Aluminium is found as its oxide in bauxite. Option Calcium is found in limestone and gypsum. Option Iron is mostly found as its oxides.
""", "Page 489")

idea("easy", P, "How do metal atoms form **ions**?",
     "They lose electrons", ["They gain electrons", "They gain protons", "They lose neutrons"], "B", r"""
Metals have few outer electrons and **lose** them to form positive ions, for example [[Ca -> Ca^2+ + 2e^-]].

Option They gain electrons is what non-metals do. Option They gain protons would change them into other elements. Option They lose neutrons would only change the mass of the atom.
""", "Page 487")

idea("easy", X, "Which metal is extracted from the ore **haematite**?",
     "Iron", ["Tin", "Copper", "Sodium"], "C", r"""
Haematite is mostly **iron (III) oxide**, [[Fe2O3]].

Option Tin comes from cassiterite. Option Copper comes from ores such as copper pyrites. Option Sodium comes from sodium chloride.
""", "Page 536")

idea("easy", P, "Metals such as brass are used for bells because they make a clear sound when hit. What is this property called?",
     "Sonorous", ["Ductile", "Lustrous", "Brittle"], "D", r"""
A **sonorous** metal rings when it is hit.

Option Ductile means that it can be drawn into wires. Option Lustrous means shiny. Option Brittle means easily broken, which is typical of solid non-metals.
""", "Page 486")

# ======================= MEDIUM =======================
idea("medium", X, "Why are sodium and calcium extracted by **electrolysis** and not by heating their oxides with carbon?",
     "They hold oxygen more strongly than carbon does", ["They do not form oxides", "Their compounds do not melt", "They are less reactive than carbon"], "A", r"""
These metals are **above carbon** in reactivity, so carbon can't take the oxygen away from them.

Option They do not form oxides is wrong because both do. Option Their compounds do not melt is wrong because their molten chlorides are used in the electrolysis. Option They are less reactive than carbon is the opposite of the truth.
""", "Page 488")

idea("medium", X, "What **type** of change always happens to the metal ions when a metal is extracted from its compound?",
     "Reduction", ["Oxidation", "Neutralisation", "Hydrolysis"], "B", r"""
The metal ions **gain electrons** to become atoms, for example [[Pb^2+ + 2e^- -> Pb]].

Option Oxidation is loss of electrons, which happens when a metal corrodes. Option Neutralisation is a reaction between an acid and a base. Option Hydrolysis is a reaction with water.
""", "Page 488")

idea("medium", P, "Metal X displaces copper from copper (II) tetraoxosulphate (VI) solution, but it does **not** displace iron from iron (II) solution. What could X be?",
     "Lead", ["Magnesium", "Zinc", "Silver"], "C", r"""
X is above copper but below iron in the activity series. **Lead** fits.

Option Magnesium is above iron, so it would displace it. Option Zinc is also above iron. Option Silver is below copper, so it could not displace it.
""", "Page 488")

idea("medium", X, "Zinc and lead often occur as sulphides. Why is the sulphide ore first **roasted** in air?",
     "To change the sulphide into the oxide", ["To melt the metal out at once", "To turn the metal into its chloride", "To add carbon to the ore"], "D", r"""
The **oxide** can then be reduced with coke: [[2ZnS + 3O2 -> 2ZnO + 2SO2]]

Option To melt the metal out at once is wrong because no free metal is formed yet. Option To turn the metal into its chloride is wrong because no chlorine is present. Option To add carbon to the ore is done later, when coke is added.
""", "Pages 488-489")

idea("medium", P, "What **type** of oxide do most metals form?",
     "Basic", ["Acidic", "Neutral", "Gaseous"], "A", r"""
Metal oxides react with acids to form salts, for example [[CaO + 2HCl -> CaCl2 + H2O]]. A few, such as zinc oxide, are amphoteric.

Option Acidic oxides are usually formed by non-metals. Option Neutral oxides, such as carbon (II) oxide, are formed by a few non-metals. Option Gaseous oxides are also formed by non-metals.
""", "Page 487")

idea("medium", X, "A crushed sulphide ore is mixed with water and a little oil, and **air is blown** through. The froth is skimmed off. What is the purpose?",
     "To separate the ore from the unwanted rock", ["To melt the ore", "To reduce the ore to the metal", "To oxidise the ore to the oxide"], "B", r"""
This is **froth flotation**. The oily ore sticks to the bubbles and floats, and the rock sinks.

Option To melt the ore is wrong because no heat is used. Option To reduce the ore to the metal is done later, in a furnace. Option To oxidise the ore to the oxide needs roasting at a high temperature.
""", "WAEC syllabus (extraction of metals)")

idea("medium", P, "Which list is in order of **decreasing** reactivity?",
     "Magnesium, zinc, iron, copper", ["Copper, iron, zinc, magnesium", "Zinc, magnesium, copper, iron", "Iron, copper, magnesium, zinc"], "C", r"""
The most reactive metal comes first. Each metal in the list can displace the ones **after** it from their solutions.

Option Copper, iron, zinc, magnesium is the order of increasing reactivity. Option Zinc, magnesium, copper, iron has both pairs the wrong way round. Option Iron, copper, magnesium, zinc puts two less reactive metals first.
""", "Page 488")

calc("medium", X, "[[ZnO + C -> Zn + CO]]\n\nWhat mass of **zinc** can be obtained from 16.2 g of zinc oxide? (O = 16, Zn = 65)",
     "13.0 g", ["6.5 g", "3.2 g", "26.0 g"], "D", r"""
Moles of ZnO $= \dfrac{16.2}{81} = 0.2$, and this gives 0.2 mole of zinc.

Mass $= 0.2 \times 65 = 13.0$ g

Option 6.5 g uses 0.1 mole. Option 3.2 g is the mass of oxygen in the oxide. Option 26.0 g uses 2 moles of zinc for each mole of oxide.
""", Q(F("16.2") / Mr("ZnO") * Mr("Zn"), "g"), [Q(F("8.1") / Mr("ZnO") * Mr("Zn"), "g"), Q(F("16.2") / Mr("ZnO") * Mr("O"), "g"), Q(2 * F("16.2") / Mr("ZnO") * Mr("Zn"), "g")])

idea("medium", P, "Hydrogen is passed over four heated oxides. Which one is **not** changed?",
     "Magnesium oxide", ["Copper (II) oxide", "Lead (II) oxide", "Silver oxide"], "A", r"""
**Magnesium** is far above hydrogen in the activity series and holds its oxygen too strongly.

Option Copper (II) oxide is reduced to copper. Option Lead (II) oxide is reduced to lead. Option Silver oxide is reduced easily, and even heat alone breaks it down.
""", "Page 488")

calc("medium", X, "A sample of iron ore is 60% [[Fe2O3]] by mass. What mass of **iron** is in 1,000 kg of the ore? (O = 16, Fe = 56)",
     "420 kg", ["700 kg", "600 kg", "180 kg"], "B", r"""
Mass of $\mathrm{Fe_2O_3} = 60\%$ of 1,000 kg = 600 kg

$\dfrac{112}{160} \times 600 = 420$ kg

Option 700 kg treats the ore as pure $\mathrm{Fe_2O_3}$. Option 600 kg is the mass of $\mathrm{Fe_2O_3}$. Option 180 kg is the mass of oxygen in the $\mathrm{Fe_2O_3}$.
""", Q(600 * 2 * Mr("Fe") / Mr("Fe2O3"), "kg"), [Q(1000 * 2 * Mr("Fe") / Mr("Fe2O3"), "kg"), Q(600, "kg"), Q(600 * 48 / Mr("Fe2O3"), "kg")])

idea("medium", P, "A clean iron nail is put into each of four solutions. In which solution does the nail become coated with **another metal**?",
     "Silver trioxonitrate (V)", ["Magnesium tetraoxosulphate (VI)", "Zinc tetraoxosulphate (VI)", "Sodium chloride"], "C", r"""
Iron is more reactive than **silver**, so it displaces it: [[Fe + 2Ag^+ -> Fe^2+ + 2Ag]]

Option Magnesium tetraoxosulphate (VI) does not react, because magnesium is more reactive than iron. Option Zinc tetraoxosulphate (VI) does not react, because zinc is more reactive than iron. Option Sodium chloride does not give a coat, because sodium is far more reactive than iron.
""", "Page 488")

# ======================= HARD =======================
idea("hard", P, "Metal P displaces Q from a solution of Q's salt. R displaces P from a solution of P's salt. What is the order of **decreasing** reactivity?",
     "R, P, Q", ["P, Q, R", "Q, P, R", "R, Q, P"], "D", r"""
P is above Q, and R is above P. So R is the **most** reactive and Q is the least.

Option P, Q, R puts R last, although R displaces P. Option Q, P, R is the order of increasing reactivity. Option R, Q, P puts Q above P, although P displaces Q.
""", "Page 488")

calc("hard", X, "[[2PbO + C -> 2Pb + CO2]]\n\nWhat volume of carbon (IV) oxide, at s.t.p., is given off when 446 g of lead (II) oxide is reduced completely? (O = 16, Pb = 207, molar volume = 22.4 $\\text{dm}^3$)",
     "$22.4\\text{ dm}^3$", ["$44.8\\text{ dm}^3$", "$11.2\\text{ dm}^3$", "$89.6\\text{ dm}^3$"], "A", r"""
Moles of PbO $= \dfrac{446}{223} = 2$

2 moles of PbO give 1 mole of $\mathrm{CO_2}$, which is $22.4\text{ dm}^3$.

Option $44.8\text{ dm}^3$ uses a ratio of 1 : 1. Option $11.2\text{ dm}^3$ divides by 2 twice. Option $89.6\text{ dm}^3$ multiplies by 2 instead of dividing.
""", Q(F(446) / Mr("PbO") / 2 * F("22.4"), "dm^3"), [Q(F(446) / Mr("PbO") * F("22.4"), "dm^3"), Q(F(446) / Mr("PbO") / 4 * F("22.4"), "dm^3"), Q(F(446) / Mr("PbO") * 2 * F("22.4"), "dm^3")])

idea("hard", X, "Metal M hardly reacts with cold water. It is extracted by heating its oxide with coke, and it displaces iron from iron (II) solution. What is M?",
     "Zinc", ["Calcium", "Aluminium", "Copper"], "B", r"""
**Zinc** is above iron but below carbon, so coke can reduce its oxide.

Option Calcium reacts with cold water and is extracted by electrolysis. Option Aluminium is too reactive for its oxide to be reduced by coke. Option Copper is below iron, so it can't displace it.
""", "Pages 488-489")

idea("hard", P, "The standard electrode potentials are: X = -0.25 V, Y = -2.37 V and Z = +0.34 V. Which statement about these metals is **correct**?",
     "X and Y give hydrogen with dilute acid, but Z does not", ["Z gives hydrogen most quickly", "Only Y gives hydrogen with dilute acid", "Z displaces X from a solution of its salt"], "C", r"""
A metal with a **negative** electrode potential is above hydrogen and can displace it from dilute acid.

Option Z gives hydrogen most quickly is wrong because Z is below hydrogen. Option Only Y gives hydrogen with dilute acid is wrong because X also has a negative value. Option Z displaces X from a solution of its salt is wrong because Z is the least reactive.
""", "Pages 487-488")

calc("hard", X, "25.0 g of a copper ore is treated until all its copper is in 4.0 g of copper (II) oxide. What is the percentage of **copper** in the ore? (O = 16, Cu = 64)",
     "12.8%", ["16%", "80%", "3.2%"], "D", r"""
Mass of copper $= \dfrac{64}{80} \times 4.0 = 3.2$ g

Percentage $= \dfrac{3.2}{25.0} \times 100 = 12.8\%$

Option 16% uses the mass of copper (II) oxide. Option 80% is the percentage of copper in copper (II) oxide. Option 3.2% gives the mass of copper as if it were a percentage.
""", Q(4 * Mr("Cu") / Mr("CuO") / 25 * 100, "%"), [Q(F(4, 25) * 100, "%"), Q(Mr("Cu") / Mr("CuO") * 100, "%"), Q(4 * Mr("Cu") / Mr("CuO"), "%")])

idea("hard", P, "When the trioxonitrate (V) of metal T is heated strongly, the **metal itself** is left. What does this show about T?",
     "It is low in the activity series", ["It is an alkali metal", "Its oxide does not break down on heating", "It reacts with cold water"], "A", r"""
The oxide forms first, but it is so **unstable** that heat breaks it down to the metal, as with silver and mercury.

Option It is an alkali metal is wrong because sodium and potassium trioxonitrates (V) leave dioxonitrates (III). Option Its oxide does not break down on heating is the opposite of what happens. Option It reacts with cold water is true only of metals high in the series.
""", "Page 489")

idea("hard", X, "A factory that roasts zinc sulphide often has a plant for making **tetraoxosulphate (VI) acid** next to it. What is the best reason?",
     "The sulphur (IV) oxide given off is used, so it does not pollute the air", ["Zinc sulphide dissolves only in this acid", "The acid is needed to cool the furnace", "The acid is given off when zinc is formed"], "B", r"""
Roasting gives **sulphur (IV) oxide**, which causes acid rain. Changing it into the acid makes a useful product instead.

Option Zinc sulphide dissolves only in this acid is not true, and it is not the reason. Option The acid is needed to cool the furnace is wrong because acid is not a coolant. Option The acid is given off when zinc is formed is wrong because the gas formed then is an oxide of carbon.
""", "Pages 488-489")

paper.write(sys.argv[1])
