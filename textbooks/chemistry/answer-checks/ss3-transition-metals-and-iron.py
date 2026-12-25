r"""SS3 Transition metals and iron questions (Essential Chemistry, Chapter 30, pages 531-544 and 552-553).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss3-transition-metals-and-iron.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Metals and Their Compounds")
calc, idea = paper.calc, paper.idea
T, I = "Transition metals", "Iron and steel"

def unpaired(d): "unpaired electrons in a d sub-shell, by Hund's rule"; return d if d <= 5 else 10 - d

# ======================= EASY =======================
idea("easy", T, "In which **block** of the periodic table are the transition metals?",
     "The d-block", ["The s-block", "The p-block", "The f-block"], "A", r"""
In transition metals, the **d** orbitals are being filled.

Option The s-block holds Groups 1 and 2. Option The p-block holds Groups 3 to 7 and the noble gases. Option The f-block holds elements such as uranium.
""", "Page 531")

idea("easy", I, "In which **furnace** is iron extracted from its ore?",
     "A blast furnace", ["A lime kiln", "A Downs cell", "A fractionating tower"], "B", r"""
Hot air is **blasted** in near the bottom of the furnace, so the coke burns fiercely.

Option A lime kiln is used to make quicklime. Option A Downs cell is used to extract sodium. Option A fractionating tower is used to separate crude oil.
""", "Pages 536-537")

idea("easy", T, "Which of these is a **transition metal**?",
     "Nickel", ["Calcium", "Aluminium", "Sodium"], "C", r"""
**Nickel** is in the first transition series, between cobalt and copper.

Option Calcium is in Group 2. Option Aluminium is in Group 3. Option Sodium is in Group 1.
""", "Page 531")

idea("easy", I, "**Steel** is mostly iron. Which non-metal does it also contain?",
     "Carbon", ["Helium", "Chlorine", "Iodine"], "D", r"""
Steel contains a small amount of **carbon**, up to about 2%, which makes it harder and stronger than pure iron.

Option Helium is a noble gas and does not form alloys. Option Chlorine would react with iron to form a chloride. Option Iodine would also form a compound.
""", "Pages 552-553")

idea("easy", I, "Which three solids are put in at the **top** of the furnace to make iron?",
     "Iron ore, coke and limestone", ["Iron ore, salt and sand", "Coke, clay and sulphur", "Limestone, copper and zinc"], "A", r"""
The **ore** gives the iron, the **coke** gives heat and carbon (II) oxide, and the **limestone** removes impurities.

Option Iron ore, salt and sand would add more impurities. Option Coke, clay and sulphur contains no source of iron. Option Limestone, copper and zinc contains no iron either.
""", "Page 536")

idea("easy", T, "Which of these ions gives a **blue** solution in water?",
     "[[Cu^2+]]", ["[[Na^+]]", "[[Zn^2+]]", "[[Al^3+]]"], "B", r"""
Many transition metal ions are coloured. **Copper (II)** ions are blue in water.

Option [[Na^+]] is colourless. Option [[Zn^2+]] is colourless, because its d orbitals are full. Option [[Al^3+]] is colourless, because aluminium is not a transition metal.
""", "Page 535")

idea("easy", I, "Pig iron from the furnace is hard but **brittle**. Which impurity is the main cause?",
     "Carbon", ["Oxygen", "Water", "Silver"], "C", r"""
Pig iron contains about 4–5% **carbon**. Most of it must be removed to make steel.

Option Oxygen is removed from the ore in the furnace. Option Water can't stay in iron at such a high temperature. Option Silver is not normally present in iron ore.
""", "Page 537")

idea("easy", T, "Which transition metal is in the purple compound [[KMnO4]]?",
     "Manganese", ["Magnesium", "Potassium", "Molybdenum"], "D", r"""
**Mn** is the symbol for manganese. Its oxidation number here is +7.

Option Magnesium has the symbol Mg and is in Group 2. Option Potassium is in the compound, but it is an alkali metal. Option Molybdenum has the symbol Mo.
""", "Page 533")

# ======================= MEDIUM =======================
idea("medium", I, "What does the **limestone** do in the blast furnace?",
     "It removes sand from the ore as liquid slag", ["It reduces the iron ore to iron", "It cools the furnace", "It adds carbon to the iron"], "A", r"""
Heat turns limestone into calcium oxide, which reacts with **silicon (IV) oxide**: [[CaO + SiO2 -> CaSiO3]]

Option It reduces the iron ore to iron is the job of carbon (II) oxide. Option It cools the furnace is not its purpose. Option It adds carbon to the iron is wrong because the carbon in pig iron comes from the coke.
""", "Page 537")

idea("medium", T, "Why do transition metals show **more than one** oxidation number?",
     "Their 3d and 4s electrons have nearly the same energy", ["They have no outer electrons", "Their nuclei lose protons", "They have only one electron shell"], "B", r"""
After the 4s electrons, one or more **3d** electrons can also be lost or shared, as in $\mathrm{Fe^{2+}}$ and $\mathrm{Fe^{3+}}$.

Option They have no outer electrons is wrong because they have one or two 4s electrons. Option Their nuclei lose protons does not happen in chemical reactions. Option They have only one electron shell is wrong because they have at least four.
""", "Page 533")

idea("medium", I, "Which substance changes most of the **iron (III) oxide** into iron in the blast furnace?",
     "Carbon (II) oxide", ["Carbon (IV) oxide", "Nitrogen", "Calcium oxide"], "C", r"""
[[Fe2O3 + 3CO -> 2Fe + 3CO2]]

**Carbon (II) oxide** is made when carbon (IV) oxide passes over hot coke.

Option Carbon (IV) oxide can't be oxidised any further, so it is not a reducing agent. Option Nitrogen passes through the furnace without reacting. Option Calcium oxide removes the acidic impurities.
""", "Page 537")

idea("medium", T, "Zinc compounds are usually **white**, but copper (II) compounds are coloured. What is the reason?",
     "The 3d orbitals of the zinc ion are completely full", ["Zinc has no electrons", "Zinc compounds do not contain ions", "Zinc is more reactive than copper"], "D", r"""
Colour comes from d electrons moving between energy levels. $\mathrm{Zn^{2+}}$ has ten 3d electrons, so there is **no space** for them to move into.

Option Zinc has no electrons is wrong because a zinc ion has 28. Option Zinc compounds do not contain ions is wrong because many do. Option Zinc is more reactive than copper is true, but it does not explain the colour.
""", "Page 535")

idea("medium", I, "Which metal is added to steel to make it **stainless**?",
     "Chromium", ["Sodium", "Lead", "Mercury"], "A", r"""
**Chromium** forms a thin, tough oxide layer that keeps air and water away from the iron. Nickel is often added too.

Option Sodium would react with water. Option Lead is soft and does not protect steel in this way. Option Mercury is a liquid and poisonous.
""", "Page 541")

idea("medium", I, "Which form of iron is the **purest**, and is soft enough to be hammered into shape when hot?",
     "Wrought iron", ["Pig iron", "Cast iron", "Haematite"], "B", r"""
**Wrought iron** has only about 0.1% carbon, so it is tough and malleable. It is used for gates and chains.

Option Pig iron contains about 4–5% carbon and is brittle. Option Cast iron also contains a lot of carbon and breaks when hammered. Option Haematite is an ore, not a form of the metal.
""", "Pages 537-538")

idea("medium", T, "In the ion $\\mathrm{[Cu(NH_3)_4]^{2+}}$, how are the ammonia molecules joined to the copper ion?",
     "By coordinate bonds", ["By ionic bonds", "By metallic bonds", "By hydrogen bonds"], "C", r"""
Each ammonia molecule gives a **lone pair** of electrons from its nitrogen atom to the copper ion.

Option By ionic bonds is wrong because ammonia molecules have no charge. Option By metallic bonds is wrong because these are found only in metals and alloys. Option By hydrogen bonds is wrong because copper is not bonded in this way.
""", "Page 534")

calc("medium", T, "What is the oxidation number of **iron** in the ion $\\mathrm{[Fe(CN)_6]^{4-}}$? Each cyanide ion has a charge of -1.",
     "+2", ["+3", "+6", "+10"], "D", r"""
Let the oxidation number of iron be $x$.

$x + 6(-1) = -4$, so $x = +2$.

Option +3 is the oxidation number of iron in $\mathrm{[Fe(CN)_6]^{3-}}$. Option +6 balances the six cyanide ions but forgets the charge on the whole ion. Option +10 adds 4 and 6.
""", f"+{-4 + 6}", [f"+{-3 + 6}", "+6", "+10"])

idea("medium", I, "In the blast furnace, molten **slag** floats on the molten iron. How is this useful?",
     "It stops the hot air from oxidising the iron", ["It makes the iron magnetic", "It turns the iron into steel", "It dissolves the iron"], "A", r"""
The layer of slag **covers** the iron. It is also easy to run off separately, because it is less dense.

Option It makes the iron magnetic is wrong because slag does not affect this. Option It turns the iron into steel is wrong because steel is made later, by removing carbon. Option It dissolves the iron is wrong because the two liquids do not mix.
""", "Page 537")

idea("medium", T, "Iron melts at 1,530 °C, but potassium, in the same period, melts at 63 °C. What is the best **explanation**?",
     "In iron, 3d electrons also take part in the metallic bonding", ["Iron atoms are bigger than potassium atoms", "Iron is held together by ionic bonds", "Potassium has no outer electrons"], "B", r"""
Iron gives **more electrons** to the metallic bond, and its atoms are smaller and closer together, so the bonding is much stronger.

Option Iron atoms are bigger than potassium atoms is wrong because they are smaller. Option Iron is held together by ionic bonds is wrong because it is a metal. Option Potassium has no outer electrons is wrong because it has one.
""", "Page 532")

idea("medium", I, "To make steel, **oxygen** is blown into molten pig iron. What does the oxygen do?",
     "It burns off most of the carbon and other impurities", ["It turns all the iron into rust", "It cools the iron so that it sets", "It adds more carbon to the iron"], "C", r"""
Carbon leaves as gaseous oxides. The oxides of silicon and phosphorus are removed as **slag**. The right amounts of carbon and other metals are then added.

Option It turns all the iron into rust is wrong because rust needs water, and the iron is not used up. Option It cools the iron so that it sets is wrong because the reactions give out heat. Option It adds more carbon to the iron is the opposite of what is wanted.
""", "Pages 552-553")

# ======================= HARD =======================
idea("hard", T, "The atomic number of iron is 26. What is the electron configuration of the **[[Fe^2+]]** ion? ([Ar] stands for the 18 electrons of argon.)",
     r"$\mathrm{[Ar]\,3d^6}$", [r"$\mathrm{[Ar]\,3d^4\,4s^2}$", r"$\mathrm{[Ar]\,3d^5\,4s^1}$", r"$\mathrm{[Ar]\,3d^6\,4s^2}$"], "D", r"""
The iron atom is $\mathrm{[Ar]\,3d^6\,4s^2}$. The **4s electrons are lost first**, which leaves $\mathrm{[Ar]\,3d^6}$.

Option $\mathrm{[Ar]\,3d^4\,4s^2}$ removes two 3d electrons instead. Option $\mathrm{[Ar]\,3d^5\,4s^1}$ removes one electron from each. Option $\mathrm{[Ar]\,3d^6\,4s^2}$ is the iron atom, before it loses electrons.
""", "Pages 532, 541")

calc("hard", I, "[[Fe2O3 + 3CO -> 2Fe + 3CO2]]\n\nWhat mass of **iron (III) oxide** is needed to make 280 tonnes of iron? (O = 16, Fe = 56)",
     "400 tonnes", ["800 tonnes", "196 tonnes", "200 tonnes"], "A", r"""
160 tonnes of $\mathrm{Fe_2O_3}$ gives $2 \times 56 = 112$ tonnes of iron.

$\dfrac{280}{112} \times 160 = 400$ tonnes

Option 800 tonnes forgets that each $\mathrm{Fe_2O_3}$ gives two iron atoms. Option 196 tonnes multiplies by $\dfrac{112}{160}$, which is upside down. Option 200 tonnes halves the answer for no reason.
""", Q(F(280) / (2 * Mr("Fe")) * Mr("Fe2O3"), "tonnes"), [Q(F(280) / Mr("Fe") * Mr("Fe2O3"), "tonnes"), Q(F(280) * 2 * Mr("Fe") / Mr("Fe2O3"), "tonnes"), Q(F(280) / (4 * Mr("Fe")) * Mr("Fe2O3"), "tonnes")])

calc("hard", T, "The atomic number of iron is 26. How many **unpaired** electrons are in an [[Fe^3+]] ion?",
     "5", ["4", "3", "0"], "B", r"""
The ion is $\mathrm{[Ar]\,3d^5}$. By Hund's rule, the five electrons go one into each of the **five 3d orbitals**, so none are paired.

Option 4 is the number in an $\mathrm{Fe^{2+}}$ ion, $\mathrm{3d^6}$. Option 3 is the charge on the ion. Option 0 would need every electron to be paired.
""", unpaired(26 - 18 - 3), [unpaired(26 - 18 - 2), 3, unpaired(10)])

idea("hard", I, "Coke is a reducing agent, yet most of the ore in a blast furnace is reduced by **carbon (II) oxide**. Why?",
     "The gas can reach the surface of all the lumps of ore", ["Coke does not react with oxygen", "Carbon (II) oxide is a solid that sticks to the ore", "Coke leaves the furnace before the ore melts"], "C", r"""
Two solids touch at only a few points. A **gas** flows between the lumps and into their pores, so it reacts much faster.

Option Coke does not react with oxygen is wrong because it burns in the hot air. Option Carbon (II) oxide is a solid that sticks to the ore is wrong because it is a gas. Option Coke leaves the furnace before the ore melts is wrong because it burns lower down in the furnace.
""", "Pages 536-537")

calc("hard", I, "[[3Fe + 4H2O -> Fe3O4 + 4H2]]\n\n8.4 g of iron reacts completely with steam. What mass of [[Fe3O4]] forms? (O = 16, Fe = 56)",
     "11.6 g", ["34.8 g", "12.0 g", "10.8 g"], "D", r"""
Moles of iron $= \dfrac{8.4}{56} = 0.15$, which gives $\dfrac{0.15}{3} = 0.05$ mole of $\mathrm{Fe_3O_4}$.

Mass $= 0.05 \times 232 = 11.6$ g

Option 34.8 g uses a ratio of 1 : 1. Option 12.0 g is the mass if $\mathrm{Fe_2O_3}$ formed. Option 10.8 g is the mass if FeO formed.
""", Q(F("8.4") / Mr("Fe") / 3 * Mr("Fe3O4"), "g"), [Q(F("8.4") / Mr("Fe") * Mr("Fe3O4"), "g"), Q(F("8.4") / Mr("Fe") / 2 * Mr("Fe2O3"), "g"), Q(F("8.4") / Mr("Fe") * Mr("FeO"), "g")])

idea("hard", T, "Transition metals and their compounds are often good **catalysts**. Which property helps most to explain this?",
     "They can change easily from one oxidation number to another", ["They are always liquids", "They have very low densities", "They give energy to the products"], "A", r"""
They can take electrons from one reactant and pass them to another, or hold reactants on their surface. This gives a route with a **lower activation energy**.

Option They are always liquids is wrong because nearly all are solids. Option They have very low densities is wrong because their densities are high. Option They give energy to the products is wrong because a catalyst does not supply energy.
""", "Pages 535-536")

idea("hard", I, "Green crystals of $\\mathrm{FeSO_4 \\cdot 7H_2O}$ are heated until no more gas is given off. The last gases are acidic. Which **solid** is left?",
     "Reddish-brown iron (III) oxide", ["Grey iron metal", "White iron (II) tetraoxosulphate (VI)", "Yellow sulphur"], "B", r"""
The water leaves first. Then strong heating breaks down the salt:

[[2FeSO4 -> Fe2O3 + SO2 + SO3]]

Option Grey iron metal needs a reducing agent, not just heat. Option White iron (II) tetraoxosulphate (VI) is left only while the heating is gentle. Option Yellow sulphur is wrong because the sulphur leaves as its oxides.
""", "Page 543")

paper.write(sys.argv[1])
