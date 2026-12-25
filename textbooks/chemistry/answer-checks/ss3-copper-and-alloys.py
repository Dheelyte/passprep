r"""SS3 Copper and alloys questions (Essential Chemistry, Chapter 30, pages 544-548 and 551-553).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss3-copper-and-alloys.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Metals and Their Compounds")
calc, idea = paper.calc, paper.idea
C, L = "Copper and its compounds", "Alloys"

# ======================= EASY =======================
idea("easy", C, "What is the colour of pure **copper** metal?",
     "Reddish-brown", ["Silvery-white", "Black", "Blue"], "A", r"""
Copper is one of the few metals that is not silvery or grey.

Option Silvery-white is the colour of metals such as aluminium and silver. Option Black is the colour of copper (II) oxide. Option Blue is the colour of many copper (II) salts.
""", "Page 544")

idea("easy", L, "**Brass** is an alloy of which two metals?",
     "Copper and zinc", ["Copper and tin", "Iron and carbon", "Tin and lead"], "B", r"""
**Brass** is used for taps, door handles and musical instruments.

Option Copper and tin make bronze. Option Iron and carbon make steel, and carbon is not a metal. Option Tin and lead make solder.
""", "Page 546")

idea("easy", C, "Why is copper used to make **electric wires**?",
     "It conducts electricity very well and is ductile", ["It does not conduct electricity", "It is the lightest metal", "It reacts quickly with water"], "C", r"""
Copper is one of the best conductors, and it is easily drawn into **thin wires**.

Option It does not conduct electricity is wrong because it conducts very well. Option It is the lightest metal is wrong because lithium is the lightest. Option It reacts quickly with water is wrong because copper does not react with water.
""", "Pages 545-546")

idea("easy", L, "**Bronze**, used for statues and medals, is an alloy of which two metals?",
     "Copper and tin", ["Copper and zinc", "Iron and nickel", "Aluminium and magnesium"], "D", r"""
**Bronze** is harder than copper and resists corrosion. The famous Benin works of art are cast in bronze and brass.

Option Copper and zinc make brass. Option Iron and nickel are used in some steels. Option Aluminium and magnesium make magnalium.
""", "Page 546")

idea("easy", C, "What is the colour of **copper (II) oxide**?",
     "Black", ["White", "Yellow", "Green"], "A", r"""
**Black** copper (II) oxide forms when copper is heated in air: [[2Cu + O2 -> 2CuO]]

Option White is the colour of anhydrous copper (II) tetraoxosulphate (VI). Option Yellow is the colour of cold lead (II) oxide. Option Green is the colour of copper (II) trioxocarbonate (IV).
""", "Page 547")

idea("easy", L, "What is an **alloy**?",
     "A mixture of a metal with one or more other elements", ["A pure metal", "A compound of a metal and oxygen", "A rock that contains a metal"], "B", r"""
Alloys are made by melting the elements **together** and letting them cool.

Option A pure metal contains only one element. Option A compound of a metal and oxygen is an oxide. Option A rock that contains a metal is an ore.
""", "Pages 551-552")

idea("easy", C, "Copper is used for hot-water **pipes**. Which property makes it suitable?",
     "It does not react with water", ["It dissolves in water", "It is brittle", "It floats on water"], "C", r"""
Copper is low in the activity series, so it does not react with cold water or even with **steam**.

Option It dissolves in water would make the pipes useless. Option It is brittle is wrong because copper is malleable and easy to bend. Option It floats on water is wrong because copper is about nine times denser than water.
""", "Page 546")

idea("easy", L, "Which alloy is used for spoons and kitchen sinks because it does **not rust**?",
     "Stainless steel", ["Pig iron", "Solder", "Mild steel"], "D", r"""
**Stainless steel** contains chromium, which forms a protective oxide layer.

Option Pig iron rusts and breaks easily. Option Solder is soft and melts at a low temperature. Option Mild steel rusts when it is not coated.
""", "Page 541")

# ======================= MEDIUM =======================
idea("medium", C, "Copper does **not** give hydrogen with dilute hydrochloric acid. Why?",
     "Copper is below hydrogen in the activity series", ["Copper is covered with oil", "Dilute hydrochloric acid contains no hydrogen", "Copper is above hydrogen in the activity series"], "A", r"""
A metal must be **above** hydrogen to displace it from an acid.

Option Copper is covered with oil is not true. Option Dilute hydrochloric acid contains no hydrogen is wrong because it contains hydrogen ions. Option Copper is above hydrogen in the activity series is the opposite of the truth.
""", "Page 545")

idea("medium", L, "Why is an alloy usually **harder** than the pure metal?",
     "Atoms of different sizes stop the layers from sliding", ["All its atoms are the same size", "It contains no metallic bonds", "It is a compound with ionic bonds"], "B", r"""
In a pure metal, neat layers slide over each other easily. Bigger or smaller atoms **break up** the layers.

Option All its atoms are the same size describes a pure metal. Option It contains no metallic bonds is wrong because alloys still have them. Option It is a compound with ionic bonds is wrong because an alloy is a mixture.
""", "Pages 551-552")

idea("medium", C, "Old copper roofs become covered with a **green** layer. What is it mostly made of?",
     "Basic copper (II) salts, such as the trioxocarbonate (IV)", ["Copper (II) oxide only", "Rust", "Plants that grow on copper"], "C", r"""
Over many years, copper reacts slowly with water, oxygen and **acidic gases** in moist air. The layer protects the metal under it.

Option Copper (II) oxide only is wrong because the oxide is black. Option Rust is hydrated iron (III) oxide, and it is brown. Option Plants that grow on copper is wrong because copper compounds are poisonous to small plants.
""", "Page 545")

idea("medium", C, "Glucose is warmed with Fehling's solution, and a **red** solid forms. What is the solid?",
     "Copper (I) oxide", ["Copper (II) oxide", "Copper (II) hydroxide", "Iron (III) oxide"], "D", r"""
The sugar **reduces** copper (II) ions to copper (I), which form red [[Cu2O]].

Option Copper (II) oxide is black. Option Copper (II) hydroxide is pale blue. Option Iron (III) oxide is reddish-brown, but there is no iron in Fehling's solution.
""", "Page 546")

idea("medium", C, "Which gas is the main one given off when copper reacts with **dilute** trioxonitrate (V) acid?",
     "Nitrogen (II) oxide", ["Hydrogen", "Ammonia", "Nitrogen (IV) oxide"], "A", r"""
[[3Cu + 8HNO3 -> 3Cu(NO3)2 + 2NO + 4H2O]]

The gas is colourless, but it turns **brown** when it meets air.

Option Hydrogen is wrong because copper can't displace it. Option Ammonia is not given off by copper. Option Nitrogen (IV) oxide is the main gas with the concentrated acid.
""", "Page 545")

idea("medium", L, "**Solder** is made from tin (melting point 232 °C) and lead (melting point 327 °C). At what temperature does a common solder with more tin than lead melt?",
     "At about 183 °C, below both metals", ["At exactly 280 °C, halfway between them", "At 559 °C, the sum of the two", "At 327 °C, the same as lead"], "B", r"""
Mixing usually **lowers** the melting point, just as an impurity does. This lets solder join wires without damaging them.

Option At exactly 280 °C, halfway between them is wrong because melting points do not simply average. Option At 559 °C, the sum of the two is wrong because melting points do not add. Option At 327 °C, the same as lead is wrong because the tin changes the melting point.
""", "Pages 551-552")

idea("medium", C, "A **green** powder is heated. It turns black, and the gas given off turns lime water milky. What is the green powder?",
     "Copper (II) trioxocarbonate (IV)", ["Iron (II) tetraoxosulphate (VI)", "Copper (II) tetraoxosulphate (VI)", "Zinc trioxocarbonate (IV)"], "C", r"""
[[CuCO3 -> CuO + CO2]]

The black solid is copper (II) oxide.

Option Iron (II) tetraoxosulphate (VI) leaves a reddish-brown solid and gives oxides of sulphur. Option Copper (II) tetraoxosulphate (VI) is blue and turns white when it is heated gently. Option Zinc trioxocarbonate (IV) is white.
""", "Page 548")

idea("medium", L, "Which of these alloys contains **no** copper?",
     "Solder", ["Brass", "Bronze", "Cupronickel"], "D", r"""
Ordinary **solder** is made of tin and lead.

Option Brass is copper and zinc. Option Bronze is copper and tin. Option Cupronickel is copper and nickel, and is used for coins.
""", "Pages 521, 546")

calc("medium", L, "A brass door handle has a mass of 250 g and is **70% copper**. The rest is zinc. What mass of zinc does it contain?",
     "75 g", ["175 g", "30 g", "180 g"], "A", r"""
The percentage of zinc is $100 - 70 = 30\%$.

$\dfrac{30}{100} \times 250 = 75$ g

Option 175 g is the mass of copper. Option 30 g uses the percentage as if it were the mass. Option 180 g takes 70 g away from 250 g.
""", Q(F("0.3") * 250, "g"), [Q(F("0.7") * 250, "g"), Q(30, "g"), Q(250 - 70, "g")])

idea("medium", C, "[[Cu + 2H2SO4 -> CuSO4 + SO2 + 2H2O]]\n\nIn this reaction, what does the **copper** do?",
     "It acts as a reducing agent", ["It acts as an oxidising agent", "It acts as a catalyst", "It acts as an acid"], "B", r"""
Copper **loses electrons** (0 to +2) and gives them to sulphur, which goes from +6 to +4.

Option It acts as an oxidising agent is the part played by the acid. Option It acts as a catalyst is wrong because the copper is used up. Option It acts as an acid is wrong because copper gives no protons.
""", "Page 545")

idea("medium", L, "How does **high-carbon** steel compare with mild steel?",
     "It is harder but more brittle", ["It is softer and easier to bend", "It does not contain iron", "It has the same properties"], "C", r"""
High-carbon steel is used for **cutting tools**. Mild steel, with less carbon, is easier to shape and is used for car bodies and nails.

Option It is softer and easier to bend describes mild steel. Option It does not contain iron is wrong because all steels are mostly iron. Option It has the same properties is wrong because carbon changes the hardness a lot.
""", "Page 552")

# ======================= HARD =======================
calc("hard", C, "8.0 g of copper (II) oxide is changed completely into crystals of [[CuSO4.5H2O]]. What **mass** of crystals can be obtained? (H = 1, O = 16, S = 32, Cu = 64)",
     "25.0 g", ["16.0 g", "12.5 g", "17.8 g"], "D", r"""
Moles of CuO $= \dfrac{8.0}{80} = 0.1$, which gives 0.1 mole of crystals.

Relative molecular mass of the crystals $= 160 + 90 = 250$

Mass $= 0.1 \times 250 = 25.0$ g

Option 16.0 g is the mass of the anhydrous salt. Option 12.5 g halves the answer for no reason. Option 17.8 g counts only one water molecule.
""", Q(8 / Mr("CuO") * Mr("CuSO4.5H2O"), "g"), [Q(8 / Mr("CuO") * Mr("CuSO4"), "g"), Q(4 / Mr("CuO") * Mr("CuSO4.5H2O"), "g"), Q(8 / Mr("CuO") * Mr("CuSO4.H2O"), "g")])

idea("hard", C, "White copper (I) tetraoxosulphate (VI) is added to water. The solution turns **blue** and a reddish-brown solid forms. What has happened to the copper (I) ions?",
     "Some were oxidised and others were reduced", ["All of them were oxidised", "All of them were reduced", "They only dissolved"], "A", r"""
[[2Cu^+ -> Cu^2+ + Cu]]

The blue colour is from $\mathrm{Cu^{2+}}$ and the solid is **copper metal**. This is called disproportionation.

Option All of them were oxidised would give no copper metal. Option All of them were reduced would give no blue solution. Option They only dissolved does not explain the solid or the colour.
""", "Page 546")

_zn = F("1.12") / F("22.4") * Mr("Zn")
calc("hard", L, "10.0 g of brass (copper and zinc only) is added to excess dilute hydrochloric acid. 1.12 $\\text{dm}^3$ of hydrogen is given off at s.t.p. What is the percentage of **copper** in the brass? (Zn = 65, molar volume = 22.4 $\\text{dm}^3$)",
     "67.5%", ["32.5%", "35.0%", "50.0%"], "B", r"""
Only the zinc reacts: [[Zn + 2HCl -> ZnCl2 + H2]]

Moles of hydrogen $= \dfrac{1.12}{22.4} = 0.05$, so the mass of zinc is $0.05 \times 65 = 3.25$ g.

Mass of copper $= 10.0 - 3.25 = 6.75$ g, which is 67.5%.

Option 32.5% is the percentage of zinc. Option 35.0% uses 2 moles of zinc for each mole of hydrogen. Option 50.0% assumes that there are equal masses of the two metals.
""", Q((10 - _zn) * 10, "%"), [Q(_zn * 10, "%"), Q((10 - 2 * _zn) * 10, "%"), Q(50, "%")])

idea("hard", C, "A black solid dissolves in warm dilute tetraoxosulphate (VI) acid with **no** bubbles, to give a blue solution. Sodium hydroxide then gives a pale blue solid. What is the black solid?",
     "Copper (II) oxide", ["Copper metal powder", "Carbon", "Copper (II) trioxocarbonate (IV)"], "C", r"""
[[CuO + H2SO4 -> CuSO4 + H2O]]

A **base** and an acid give only a salt and water, so there is no gas.

Option Copper metal powder does not react with the dilute acid. Option Carbon does not dissolve in the acid. Option Copper (II) trioxocarbonate (IV) is green and gives bubbles of carbon (IV) oxide.
""", "Page 547")

calc("hard", L, "A piece of bronze contains 128 g of copper and 11.9 g of tin. How many **copper atoms** are there for each tin atom? (Cu = 64, Sn = 119)",
     "20", ["2", "10", "40"], "D", r"""
Moles of copper $= \dfrac{128}{64} = 2$

Moles of tin $= \dfrac{11.9}{119} = 0.1$

$\dfrac{2}{0.1} = 20$

Option 2 is the number of moles of copper. Option 10 uses 1 mole of copper. Option 40 uses 4 moles of copper.
""", (128 / Mr("Cu")) / (F("11.9") / Mr("Sn")), [128 / Mr("Cu"), 1 / (F("11.9") / Mr("Sn")), 4 / (F("11.9") / Mr("Sn"))])

idea("hard", C, "[[Cu2S + O2 -> 2Cu + SO2]]\n\nThis reaction gives copper from its ore. Which element is **oxidised**?",
     "Sulphur", ["Copper", "Oxygen", "Both copper and oxygen"], "A", r"""
Sulphur goes from -2 in $\mathrm{Cu_2S}$ to **+4** in $\mathrm{SO_2}$, so it loses electrons.

Option Copper goes from +1 to 0, so it is reduced. Option Oxygen goes from 0 to -2, so it is reduced. Option Both copper and oxygen are reduced, not oxidised.
""", "Page 544")

calc("hard", L, "Pure gold is called 24-carat gold. In 18-carat gold, 18 parts out of 24 by mass are gold. What mass of **pure gold** is in an 18-carat ring of mass 12 g?",
     "9 g", ["3 g", "16 g", "6 g"], "B", r"""
$\dfrac{18}{24} \times 12 = 9$ g

The rest is copper or silver, which makes the ring **harder** than pure gold.

Option 3 g is the mass of the other metals. Option 16 g uses $\dfrac{24}{18}$, which is upside down. Option 6 g takes 18 away from 24.
""", Q(F(18, 24) * 12, "g"), [Q(F(6, 24) * 12, "g"), Q(F(24, 18) * 12, "g"), Q(24 - 18, "g")])

paper.write(sys.argv[1])
