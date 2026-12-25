r"""SS2 Types of reactions, redox and oxidation number questions (Essential Chemistry, Chapter 24, pages 381-396).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss2-types-of-reactions-and-redox.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Oxidation and Reduction")
calc, idea = paper.calc, paper.idea
T, R, X = "Chemical Formulae and Equations / Types of chemical reactions", "Redox reactions", "Oxidation numbers"
A, B = "Oxidising and reducing agents", "Balancing redox equations"

# ======================= EASY =======================
idea("easy", R, "In terms of **electrons**, what is oxidation?",
     "Loss of electrons", ["Gain of electrons", "Sharing of electrons", "Splitting of electrons"], "A", r"""
**O**xidation **i**s **l**oss and **r**eduction **i**s **g**ain (OIL RIG).

Option Gain of electrons is reduction. Option Sharing of electrons is covalent bonding. Option Splitting of electrons does not happen in chemical reactions.
""", "Page 387")

idea("easy", T, "What **type** of reaction is this?\n\n[[CaCO3 -> CaO + CO2]]",
     "Decomposition", ["Combination", "Displacement", "Double decomposition"], "B", r"""
One compound breaks up into two simpler substances. This is **decomposition**.

Option Combination is the joining of two or more substances into one. Option Displacement is when one element takes the place of another. Option Double decomposition is when two compounds exchange ions.
""", "Pages 381-382")

idea("easy", T, "What **type** of reaction is this?\n\n[[Zn + CuSO4 -> ZnSO4 + Cu]]",
     "Displacement", ["Decomposition", "Combination", "Neutralisation"], "C", r"""
Zinc takes the place of copper in the salt, because zinc is **more reactive**.

Option Decomposition is the breaking up of one compound. Option Combination would give only one product. Option Neutralisation is the reaction of an acid with a base.
""", "Page 382")

idea("easy", R, "Carbon is burnt in oxygen. What happens to the **carbon**?\n\n[[C + O2 -> CO2]]",
     "It is oxidised", ["It is reduced", "It is neutralised", "It is dissolved"], "D", r"""
The carbon **gains oxygen**, so it is oxidised.

Option It is reduced would mean that it lost oxygen. Option It is neutralised happens to acids and bases. Option It is dissolved is wrong because no solvent is used.
""", "Page 386")

idea("easy", X, "What is the oxidation number of any **uncombined element**, such as sodium metal?",
     "0", ["+1", "-1", "+11"], "A", r"""
The atoms have not lost or gained any electrons, so the number is **0**.

Option +1 is the oxidation number of sodium in its compounds. Option -1 is the oxidation number of chlorine in sodium chloride. Option +11 uses the atomic number of sodium.
""", "Page 389")

idea("easy", A, "What does an **oxidising agent** do to the substance that it reacts with?",
     "It takes electrons from it", ["It gives electrons to it", "It gives protons to it", "It takes neutrons from it"], "B", r"""
An oxidising agent oxidises something else by **taking electrons**. It is itself reduced.

Option It gives electrons to it describes a reducing agent. Option It gives protons to it describes an acid. Option It takes neutrons from it is wrong because chemical reactions do not change the nucleus.
""", "Page 391")

idea("easy", T, "Which reaction is a **combination** reaction?",
     "[[2Mg + O2 -> 2MgO]]", ["[[2HgO -> 2Hg + O2]]", "[[Fe + CuCl2 -> FeCl2 + Cu]]", "[[HCl + NaOH -> NaCl + H2O]]"], "C", r"""
Two substances **join** to form only one product.

Option [[2HgO -> 2Hg + O2]] is decomposition. Option [[Fe + CuCl2 -> FeCl2 + Cu]] is displacement. Option [[HCl + NaOH -> NaCl + H2O]] is neutralisation.
""", "Pages 381-382")

idea("easy", A, "Which of these is a common **reducing agent**?",
     "Carbon", ["Oxygen", "Chlorine", "Potassium tetraoxomanganate (VII)"], "D", r"""
**Carbon** takes away oxygen from many metal oxides. It is used in this way to get iron from its ore.

Option Oxygen is an oxidising agent. Option Chlorine is an oxidising agent, because it takes electrons easily. Option Potassium tetraoxomanganate (VII) is a strong oxidising agent.
""", "Page 391")

# ======================= MEDIUM =======================
calc("medium", X, "What is the oxidation number of **manganese** in the ion [[MnO4^-]]?",
     "+7", ["+8", "+9", "-1"], "A", r"""
The oxidation numbers must add up to the charge, $-1$:

$x + 4(-2) = -1$, so $x = +7$

Option +8 leaves out the charge on the ion. Option +9 adds 1 where it should be taken away. Option -1 is the charge on the whole ion.
""", ox("MnO4", "Mn", -1), [ox("MnO4", "Mn"), "+9", "-1"])

idea("medium", A, "[[Fe2O3 + 3CO -> 2Fe + 3CO2]]\n\nWhich substance is the **reducing agent**?",
     "[[CO]]", ["[[Fe2O3]]", "[[Fe]]", "[[CO2]]"], "B", r"""
Carbon (II) oxide takes oxygen away from the iron (III) oxide and is itself **oxidised** to carbon (IV) oxide.

Option [[Fe2O3]] is reduced, so it is the oxidising agent. Option [[Fe]] is a product. Option [[CO2]] is also a product.
""", "Pages 386 and 390")

idea("medium", R, "[[Mg + 2Ag^+ -> Mg^2+ + 2Ag]]\n\nWhich statement is correct?",
     "Magnesium loses electrons and is oxidised", ["Magnesium gains electrons and is reduced", "Silver ions lose electrons and are oxidised", "Silver ions lose electrons and are reduced"], "C", r"""
[[Mg -> Mg^2+ + 2e^-]] (oxidation)

[[Ag^+ + e^- -> Ag]] (reduction)

Option Magnesium gains electrons and is reduced is wrong because a metal atom becomes a positive ion by losing electrons. Option Silver ions lose electrons and are oxidised is wrong because they gain electrons. Option Silver ions lose electrons and are reduced is wrong because reduction is a gain of electrons.
""", "Pages 387-388")

idea("medium", R, "Which of these is **not** a redox reaction?",
     "[[NaOH + HCl -> NaCl + H2O]]", ["[[2Na + Cl2 -> 2NaCl]]", "[[CuO + H2 -> Cu + H2O]]", "[[Zn + 2HCl -> ZnCl2 + H2]]"], "D", r"""
In neutralisation, **no oxidation number changes**: Na stays +1, Cl stays -1, H stays +1 and O stays -2.

Option [[2Na + Cl2 -> 2NaCl]] takes sodium from 0 to +1 and chlorine from 0 to -1. Option [[CuO + H2 -> Cu + H2O]] takes copper from +2 to 0. Option [[Zn + 2HCl -> ZnCl2 + H2]] takes zinc from 0 to +2.
""", "Pages 386-390")

calc("medium", X, "What is the oxidation number of **phosphorus** in [[H3PO4]]?",
     "+5", ["+8", "+3", "-3"], "A", r"""
$3(+1) + x + 4(-2) = 0$

$x = 8 - 3 = +5$

Option +8 leaves out the hydrogen atoms. Option +3 is the oxidation number in [[H3PO3]]. Option -3 is the oxidation number in phosphine, [[PH3]].
""", ox("H3PO4", "P"), ["+8", ox("H3PO3", "P"), ox("PH3", "P")])

idea("medium", A, "A gas is bubbled into **orange** acidified potassium heptaoxodichromate (VI) solution, and the solution turns **green**. What does this show about the gas?",
     "It is a reducing agent", ["It is an oxidising agent", "It is a catalyst", "It is a drying agent"], "B", r"""
The orange $\mathrm{Cr_2O_7^{2-}}$ ions gain electrons and become green $\mathrm{Cr^{3+}}$ ions. The gas **gives** these electrons.

Option It is an oxidising agent would take electrons and could not reduce the chromium. Option It is a catalyst is wrong because the solution itself is changed. Option It is a drying agent only removes water.
""", "Page 392")

idea("medium", T, "Silver trioxonitrate (V) and sodium chloride solutions are mixed, and a white solid forms. What **type** of reaction is this?\n\n[[AgNO3 + NaCl -> AgCl + NaNO3]]",
     "Double decomposition", ["Thermal decomposition", "Redox reaction", "Combination"], "C", r"""
The two salts **exchange ions**. One of the products, silver chloride, is insoluble.

Option Thermal decomposition is the breaking up of one compound by heat. Option Redox reaction is wrong because no oxidation number changes. Option Combination would give only one product.
""", "Page 382")

calc("medium", B, "How many **electrons** are needed to balance this half-equation?\n\n$\\mathrm{NO_3^- + 4H^+ + }x\\mathrm{e^- \\rightarrow NO + 2H_2O}$",
     "3", ["2", "4", "5"], "D", r"""
The charge on the right is 0. On the left, without electrons, it is $-1 + 4 = +3$.

So 3 electrons are needed: [[NO3^- + 4H^+ + 3e^- -> NO + 2H2O]]

This agrees with nitrogen going from +5 to +2.

Option 2 is the number of water molecules. Option 4 is the number of hydrogen ions. Option 5 adds the charges as $1 + 4$ and forgets the minus sign.
""", -1 + 4, [2, 4, 5])

idea("medium", T, "Solid ammonium chloride is heated in a test tube. It seems to vanish, and then a white solid appears on the **cool** part of the tube. What is this kind of change called?\n\n[[NH4Cl(s) <=> NH3(g) + HCl(g)]]",
     "Thermal dissociation", ["Double decomposition", "Displacement", "Neutralisation only"], "A", r"""
Heat splits the salt into two gases, and they **join again** when they cool. A reversible splitting by heat is thermal dissociation.

Option Double decomposition needs two compounds that exchange ions. Option Displacement needs an element that takes the place of another. Option Neutralisation only is the backward reaction, and it leaves out the splitting.
""", "Pages 385-386")

calc("medium", X, "[[2FeCl2 + Cl2 -> 2FeCl3]]\n\nWhat is the **change** in the oxidation number of iron?",
     "From +2 to +3", ["From +3 to +2", "From 0 to +3", "From +2 to 0"], "B", r"""
In [[FeCl2]] iron is +2. In [[FeCl3]] it is +3. The number goes **up**, so the iron is oxidised.

Option From +3 to +2 reads the equation backwards. Option From 0 to +3 would be the change for iron metal. Option From +2 to 0 would mean that iron metal is formed.
""", f"From {ox('FeCl2', 'Fe')} to {ox('FeCl3', 'Fe')}", ["From +3 to +2", "From 0 to +3", "From +2 to 0"])

idea("medium", A, "Which test shows that a solution contains an **oxidising agent**?",
     "It turns potassium iodide solution brown", ["It turns purple potassium tetraoxomanganate (VII) colourless", "It turns blue litmus red", "It gives a white solid with barium chloride"], "C", r"""
An oxidising agent takes electrons from iodide ions and frees **iodine**, which is brown: [[2I^- -> I2 + 2e^-]]

Option It turns purple potassium tetraoxomanganate (VII) colourless is the test for a reducing agent. Option It turns blue litmus red is the test for an acid. Option It gives a white solid with barium chloride is part of the test for tetraoxosulphate (VI) ions.
""", "Pages 391-392")

# ======================= HARD =======================
calc("hard", B, "The equation below is to be balanced. What is the value of $x$?\n\n$\\mathrm{MnO_4^- + 8H^+ + }x\\mathrm{Fe^{2+} \\rightarrow Mn^{2+} + 4H_2O + }x\\mathrm{Fe^{3+}}$",
     "5", ["3", "7", "8"], "D", r"""
Manganese goes from +7 to +2, which is a gain of **5 electrons**. Each iron (II) ion loses 1 electron, so 5 iron (II) ions are needed.

Check the charges: left $-1 + 8 + 10 = +17$, right $+2 + 15 = +17$.

Option 3 is the charge on the iron (III) ion. Option 7 is the oxidation number of manganese in $\mathrm{MnO_4^-}$. Option 8 is the number of hydrogen ions.
""", 7 - 2, [3, 7, 8])

idea("hard", A, "[[2H2O2 -> 2H2O + O2]]\n\nThe oxidation number of oxygen in hydrogen peroxide is -1. What happens to the **oxygen** in this reaction?",
     "Some of it is oxidised and some is reduced", ["All of it is oxidised", "All of it is reduced", "Its oxidation number does not change"], "A", r"""
In water, oxygen is **-2**, so some of the oxygen goes from -1 to -2 (reduction). In oxygen gas it is **0**, so the rest goes from -1 to 0 (oxidation).

Option All of it is oxidised leaves out the oxygen that ends up in the water. Option All of it is reduced leaves out the oxygen gas. Option Its oxidation number does not change is wrong because it goes both up and down.
""", "Pages 390 and 302")

idea("hard", B, "Which is the correct balanced **ionic equation** for aluminium and copper (II) ions?",
     "[[2Al + 3Cu^2+ -> 2Al^3+ + 3Cu]]", ["[[! Al + Cu^2+ -> Al^3+ + Cu]]", "[[! 3Al + 2Cu^2+ -> 3Al^3+ + 2Cu]]", "[[! 2Al + Cu^2+ -> 2Al^3+ + Cu]]"], "B", r"""
[[Al -> Al^3+ + 3e^-]] and [[Cu^2+ + 2e^- -> Cu]]

The electrons lost must equal the electrons gained. The smallest common number is **6**: 2 aluminium atoms and 3 copper (II) ions.

Option [[! Al + Cu^2+ -> Al^3+ + Cu]] has a charge of +2 on the left and +3 on the right. Option [[! 3Al + 2Cu^2+ -> 3Al^3+ + 2Cu]] has +4 on the left and +9 on the right. Option [[! 2Al + Cu^2+ -> 2Al^3+ + Cu]] has +2 on the left and +6 on the right.
""", "Pages 392-396")

calc("hard", X, "In which compound does **nitrogen** have its highest oxidation number?",
     "[[HNO3]]", ["[[NO2]]", "[[N2O]]", "[[NH3]]"], "C", r"""
[[HNO3]]: $+1 + x - 6 = 0$, so $x = +5$.

Option [[NO2]] has nitrogen at +4. Option [[N2O]] has nitrogen at +1. Option [[NH3]] has nitrogen at -3, which is the lowest.
""", max(map(Fm, ["HNO3", "NO2", "N2O", "NH3"]), key=lambda f: int(ox(f, "N"))), [Fm("NO2"), Fm("N2O"), Fm("NH3")])

calc("hard", B, "[[Cr2O7^2- + 14H^+ + 6e^- -> 2Cr^3+ + 7H2O]]\n\nHow many moles of [[Fe^2+]] can be oxidised to [[Fe^3+]] by **0.02 mole** of [[Cr2O7^2-]]?",
     "0.12 mol", ["0.02 mol", "0.04 mol", "0.06 mol"], "D", r"""
1 mole of [[Cr2O7^2-]] takes **6 moles** of electrons. Each [[Fe^2+]] ion gives 1 electron.

Moles of [[Fe^2+]] $= 6 \times 0.02 = 0.12$

Option 0.02 mol uses a ratio of 1 : 1. Option 0.04 mol uses the 2 in front of $\mathrm{Cr^{3+}}$. Option 0.06 mol counts the electrons for one chromium atom only.
""", Q(6 * F("0.02"), "mol"), [Q(F("0.02"), "mol"), Q(F("0.04"), "mol"), Q(F("0.06"), "mol")])

idea("hard", A, "Sulphur (IV) oxide can be an oxidising agent **or** a reducing agent, but hydrogen sulphide can only be a reducing agent. Why? (Sulphur shows oxidation numbers from -2 to +6.)",
     "Sulphur in hydrogen sulphide is already at its lowest oxidation number", ["Hydrogen sulphide contains no sulphur atoms that can lose electrons", "Sulphur in sulphur (IV) oxide is at its highest oxidation number", "Sulphur in both compounds has the same oxidation number"], "A", r"""
In [[H2S]] sulphur is at **-2**. It can't go lower, so it can only lose electrons. In [[SO2]] it is at +4, between the two ends, so it can go up or down.

Option Hydrogen sulphide contains no sulphur atoms that can lose electrons is wrong because losing electrons is just what a reducing agent does. Option Sulphur in sulphur (IV) oxide is at its highest oxidation number is wrong because +6 is higher. Option Sulphur in both compounds has the same oxidation number is wrong because the numbers are -2 and +4.
""", "Pages 351-356 and 390-391")

idea("hard", R, "Potassium iodide solution and iron (III) solution are in separate beakers, joined by a **salt bridge**. A wire with a meter joins the platinum rods in the two beakers. Which way do the electrons flow in the wire?\n\n[[2Fe^3+ + 2I^- -> 2Fe^2+ + I2]]",
     "From the iodide beaker to the iron (III) beaker", ["From the iron (III) beaker to the iodide beaker", "In both directions equally", "Nowhere, because the solutions do not touch"], "B", r"""
Iodide ions **lose** electrons at their rod. The electrons go through the wire to the other rod, where iron (III) ions take them.

Option From the iron (III) beaker to the iodide beaker is wrong because iron (III) ions gain electrons. Option In both directions equally is wrong because the meter shows a current one way. Option Nowhere, because the solutions do not touch is wrong because the salt bridge lets ions move and completes the circuit.
""", "Pages 388-389")

paper.write(sys.argv[1])
