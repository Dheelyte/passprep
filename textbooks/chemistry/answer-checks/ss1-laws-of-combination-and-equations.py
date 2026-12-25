r"""SS1 Laws of chemical combination, chemical equations and reacting masses questions (Essential Chemistry, Chapter 4, pages 75-83).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss1-laws-of-combination-and-equations.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Chemical Formulae and Equations")
calc, idea = paper.calc, paper.idea
L, EQ, RM = "Laws of chemical combination", "Chemical equations", "Mole Concept and Stoichiometry / Reacting masses and volumes"
g = lambda v: Q(v, "g")

# ======================= EASY =======================
idea("easy", L, "In a chemical reaction, the total mass of the products equals the total mass of the reactants. Which law is this?",
     "The law of conservation of mass", ["The law of definite proportions", "The law of multiple proportions", "Boyle's law"], "A", r"""
Atoms are only rearranged in a reaction. None are made or lost, so the total mass **stays the same**.

Option The law of definite proportions says that a pure compound always has the same elements in the same ratio by mass. Option The law of multiple proportions is about two elements that form more than one compound. Option Boyle's law is about the pressure and volume of a gas.
""", "Page 75")

idea("easy", EQ, "What does the state symbol **(aq)** mean in a chemical equation?",
     "Dissolved in water", ["A pure liquid", "A solid", "A gas"], "B", r"""
(aq) is short for *aqueous*, which means **dissolved in water**.

Option A pure liquid is shown by (l). Option A solid is shown by (s). Option A gas is shown by (g).
""", "Page 80")

idea("easy", EQ, "This equation is not balanced: [[! H2 + Cl2 -> HCl]]. Which number must be put in front of [[HCl]]?",
     "2", ["1", "3", "4"], "C", r"""
There are 2 hydrogen atoms and 2 chlorine atoms on the left. Two molecules of [[HCl]] contain the same:

[[H2 + Cl2 -> 2HCl]]

Option 1 leaves the equation as it is, with atoms missing on the right. Option 3 gives 3 of each atom on the right. Option 4 gives 4 of each atom on the right.
""", "Page 79")

calc("easy", EQ, "How many **oxygen** atoms are shown by [[4HNO3]]?",
     "12", ["3", "7", "4"], "D", r"""
Each [[HNO3]] has 3 oxygen atoms, and the 4 in front multiplies the whole formula:

$4 \times 3 = 12$

Option 3 is the number in one molecule. Option 7 adds 4 and 3. Option 4 is the number of molecules.
""", F(12), [F(3), F(7), F(4)])

idea("easy", EQ, "Which equation for the burning of sodium in chlorine is **balanced**?",
     "[[2Na + Cl2 -> 2NaCl]]", ["[[! Na + Cl2 -> NaCl]]", "[[! 2Na + Cl2 -> NaCl]]", "[[! Na + Cl2 -> 2NaCl]]"], "A", r"""
In [[2Na + Cl2 -> 2NaCl]], each side has 2 sodium atoms and 2 chlorine atoms.

Option [[! Na + Cl2 -> NaCl]] has 2 chlorine atoms on the left and 1 on the right. Option [[! 2Na + Cl2 -> NaCl]] has too few sodium and chlorine atoms on the right. Option [[! Na + Cl2 -> 2NaCl]] has 1 sodium atom on the left and 2 on the right.
""", "Pages 79-80")

idea("easy", L, "Pure water from rain, from a river and from a laboratory reaction always contains 11.1% hydrogen by mass. Which law does this show?",
     "The law of definite proportions", ["The law of conservation of mass", "The law of multiple proportions", "Charles' law"], "B", r"""
The law of **definite proportions** says that all pure samples of a compound contain the same elements in the same proportion by mass.

Option The law of conservation of mass compares the masses before and after a reaction. Option The law of multiple proportions needs two or more compounds of the same elements, but there is only one compound here. Option Charles' law is about the volume and temperature of a gas.
""", "Page 75")

idea("easy", EQ, "What name is given to the substances on the **left-hand side** of a chemical equation?",
     "Reactants", ["Products", "Residues", "Filtrates"], "C", r"""
The substances that react together, the **reactants**, are written on the left. The arrow points to the products.

Option Products are formed in the reaction and are on the right. Option Residues are the solids left on filter paper. Option Filtrates are the liquids that pass through filter paper.
""", "Page 79")

calc("easy", L, "When 2.4 g of magnesium is burnt completely, 4.0 g of magnesium oxide is formed. What mass of oxygen was used?",
     "1.6 g", ["6.4 g", "9.6 g", "0.6 g"], "D", r"""
Mass is conserved, so magnesium + oxygen = magnesium oxide.

$4.0 - 2.4 = 1.6$ g

Option 6.4 g adds the masses instead of subtracting. Option 9.6 g multiplies them. Option 0.6 g divides 2.4 by 4.0.
""", g(F("1.6")), [g(F("6.4")), g(F("9.6")), g(F("0.6"))])

# ======================= MEDIUM =======================
idea("medium", L, "12 g of carbon combines with 16 g of oxygen in one oxide and with 32 g of oxygen in another. Which law do these results show?",
     "The law of multiple proportions", ["The law of definite proportions", "The law of conservation of mass", "Gay-Lussac's law"], "A", r"""
The same mass of carbon combines with 16 g and 32 g of oxygen. These are in the simple ratio **1 : 2**, which is what the law of multiple proportions says.

Option The law of definite proportions is about one compound, but there are two here. Option The law of conservation of mass compares the masses before and after a reaction. Option Gay-Lussac's law is about the volumes of reacting gases.
""", "Page 77")

idea("medium", EQ, "What are the smallest whole numbers, in order, that balance this equation? [[! Al + O2 -> Al2O3]]",
     "4, 3, 2", ["2, 3, 1", "2, 1, 1", "4, 2, 3"], "B", r"""
Oxygen comes in twos on the left and in threes on the right, so 6 oxygen atoms are needed on each side. That gives [[3O2]] and [[2Al2O3]], and so 4 aluminium atoms:

[[4Al + 3O2 -> 2Al2O3]]

Option 2, 3, 1 has 6 oxygen atoms on the left and only 3 on the right. Option 2, 1, 1 has 2 oxygen atoms on the left and 3 on the right. Option 4, 2, 3 swaps the numbers for oxygen and the oxide.
""", "Pages 79-80")

calc("medium", RM, "What mass of calcium oxide is formed when 25 g of calcium trioxocarbonate (IV) is heated until no more gas is given off? (C = 12, O = 16, Ca = 40)\n\n[[CaCO3(s) -> CaO(s) + CO2(g)]]",
     "14 g", ["11 g", "56 g", "44.6 g"], "C", r"""
100 g of [[CaCO3]] gives 56 g of [[CaO]].

$\dfrac{56}{100} \times 25 = 14$ g

Option 11 g is the mass of carbon (IV) oxide given off. Option 56 g is the mass formed from 100 g. Option 44.6 g divides by 56 and multiplies by 100, which is upside down. It is also more than the 25 g used.
""", g(25 * Mr("CaO") / Mr("CaCO3")), [g(25 * Mr("CO2") / Mr("CaCO3")), g(56), g(25 * Mr("CaCO3") / Mr("CaO"))], rounded=True)

idea("medium", L, "Phosphorus is burnt inside a **sealed** flask. The flask and its contents are weighed before and after. What happens to the total mass?",
     "It stays the same", ["It increases, because oxides are heavier", "It decreases, because the phosphorus is used up", "It decreases, because smoke has no mass"], "D", r"""
Nothing can enter or leave the sealed flask, and no atoms are made or destroyed. The total mass is **conserved**.

Option It increases, because oxides are heavier forgets that the oxygen was already in the flask and had already been weighed. Option It decreases, because the phosphorus is used up is wrong because its atoms are still there, in the oxide. Option It decreases, because smoke has no mass is wrong because smoke is made of tiny solid particles, which have mass.
""", "Page 75")

calc("medium", RM, "What mass of iron is obtained from 80 g of iron (III) oxide? (O = 16, Fe = 56)\n\n[[Fe2O3(s) + 3CO(g) -> 2Fe(s) + 3CO2(g)]]",
     "56 g", ["28 g", "112 g", "24 g"], "A", r"""
160 g of [[Fe2O3]] gives $2 \times 56 = 112$ g of iron.

$\dfrac{112}{160} \times 80 = 56$ g

Option 28 g forgets that each [[Fe2O3]] gives two iron atoms. Option 112 g is the mass from 160 g of the oxide. Option 24 g is the mass of oxygen removed.
""", g(80 * 2 * 56 / Mr("Fe2O3")), [g(28), g(112), g(80 * 48 / Mr("Fe2O3"))])

idea("medium", EQ, "Cooking gas contains propane, [[C3H8]]. How many molecules of oxygen are needed to burn **one** molecule of propane completely?",
     "5", ["10", "7", "3"], "B", r"""
[[C3H8 + 5O2 -> 3CO2 + 4H2O]]

The products contain $6 + 4 = 10$ oxygen atoms, which is **5** molecules of [[O2]].

Option 10 is the number of oxygen atoms, not molecules. Option 7 adds the numbers in front of [[CO2]] and [[H2O]]. Option 3 supplies oxygen for the carbon only and forgets the hydrogen.
""", "Page 80")

calc("medium", RM, "What mass of hydrogen is given off when 13 g of zinc reacts with excess hydrochloric acid? (H = 1, Zn = 65)\n\n[[Zn(s) + 2HCl(aq) -> ZnCl2(aq) + H2(g)]]",
     "0.4 g", ["0.2 g", "0.8 g", "2 g"], "C", r"""
Moles of zinc $= \dfrac{13}{65} = 0.2$, so 0.2 mole of [[H2]] is formed.

Mass $= 0.2 \times 2 = 0.4$ g

Option 0.2 g is the number of **moles** of hydrogen, or uses 1 for the mass of [[H2]]. Option 0.8 g doubles the answer because of the 2 in front of [[HCl]]. Option 2 g is the mass given by 65 g of zinc.
""", g(F(13, 65) * 2), [g(F("0.2")), g(F("0.8")), g(2)])

idea("medium", EQ, "Which **ionic** equation shows what happens when any strong acid neutralises any strong alkali?",
     "[[H^+(aq) + OH^-(aq) -> H2O(l)]]", ["[[Na^+(aq) + Cl^-(aq) -> NaCl(s)]]", "[[2H^+(aq) + O^2-(aq) -> H2O(l)]]", "[[H2(g) + Cl2(g) -> 2HCl(g)]]"], "D", r"""
The acid supplies [[H^+]] ions and the alkali supplies [[OH^-]] ions. They join to form **water**. The other ions stay in the solution unchanged.

Option [[Na^+(aq) + Cl^-(aq) -> NaCl(s)]] happens only when the water is evaporated, and only for one salt. Option [[2H^+(aq) + O^2-(aq) -> H2O(l)]] is wrong because an alkali in water contains [[OH^-]] ions, not [[O^2-]] ions. Option [[H2(g) + Cl2(g) -> 2HCl(g)]] shows how hydrogen chloride is made, not neutralisation.
""", "Page 79; WAEC syllabus 2(e)")

calc("medium", L, "A 4.0 g sample of copper (II) oxide contains 3.2 g of copper. What mass of copper is in a 10.0 g sample of the **same** oxide?",
     "8.0 g", ["2.0 g", "12.5 g", "9.2 g"], "A", r"""
By the law of definite proportions, the fraction of copper is the same in both samples.

$\dfrac{3.2}{4.0} \times 10.0 = 8.0$ g

Option 2.0 g is the mass of oxygen in the second sample. Option 12.5 g turns the fraction upside down, and is more than the whole sample. Option 9.2 g adds 6.0 g to the copper, because the sample is 6.0 g heavier. But part of the extra mass is oxygen.
""", g(F("3.2") / 4 * 10), [g(2), g(F("12.5")), g(F("9.2"))])

calc("medium", RM, "What volume of oxygen, measured at s.t.p., is given off when 17 g of sodium trioxonitrate (V) is heated? (N = 14, O = 16, Na = 23; molar volume at s.t.p. = 22.4 $\\text{dm}^3$)\n\n[[2NaNO3(s) -> 2NaNO2(s) + O2(g)]]",
     r"$2.24\text{ dm}^3$", [r"$4.48\text{ dm}^3$", r"$22.4\text{ dm}^3$", r"$1.12\text{ dm}^3$"], "B", r"""
Moles of [[NaNO3]] $= \dfrac{17}{85} = 0.2$

2 moles of [[NaNO3]] give 1 mole of [[O2]], so 0.1 mole of [[O2]] is formed.

$0.1 \times 22.4 = 2.24\text{ dm}^3$

Option $4.48\text{ dm}^3$ takes the moles of oxygen as 0.2. Option $22.4\text{ dm}^3$ is the volume of one whole mole. Option $1.12\text{ dm}^3$ halves the moles twice.
""", Q(F("2.24"), "dm^3"), [Q(F("4.48"), "dm^3"), Q(F("22.4"), "dm^3"), Q(F("1.12"), "dm^3")])

idea("medium", EQ, "This equation is balanced with the smallest whole numbers: [[! NH3 + O2 -> NO + H2O]]. Which number goes in front of [[NH3]]?",
     "4", ["2", "6", "5"], "C", r"""
[[4NH3 + 5O2 -> 4NO + 6H2O]]

Each side has 4 nitrogen, 12 hydrogen and 10 oxygen atoms.

Option 2 would need $2\frac{1}{2}$ molecules of oxygen, which is not a whole number. Option 6 is the number in front of [[H2O]]. Option 5 is the number in front of [[O2]].
""", "Pages 79-80")

# ======================= HARD =======================
calc("hard", RM, "10 g of hydrogen is mixed with 64 g of oxygen and exploded. What mass of water is formed? (H = 1, O = 16)\n\n[[2H2(g) + O2(g) -> 2H2O(g)]]",
     "72 g", ["90 g", "74 g", "36 g"], "D", r"""
Moles of [[H2]] $= \dfrac{10}{2} = 5$ and moles of [[O2]] $= \dfrac{64}{32} = 2$

2 moles of [[O2]] need only 4 moles of [[H2]], so the oxygen runs out first. It gives 4 moles of water:

$4 \times 18 = 72$ g

Option 90 g uses all 5 moles of hydrogen, but there is not enough oxygen for that. Option 74 g adds the two masses, but 2 g of hydrogen is left over. Option 36 g takes 1 mole of oxygen as giving 1 mole of water.
""", g(2 * F(64, 32) * 18), [g(F(10, 2) * 18), g(74), g(36)])

calc("hard", L, "One oxide of sulphur is 50% sulphur by mass and another is 40% sulphur. What is the ratio of the masses of oxygen that combine with **1 g of sulphur** in the two oxides?",
     "$2 : 3$", ["$5 : 6$", "$5 : 4$", "$3 : 2$"], "A", r"""
First oxide: 50 g of sulphur combines with 50 g of oxygen, so 1 g combines with 1 g.

Second oxide: 40 g of sulphur combines with 60 g of oxygen, so 1 g combines with 1.5 g.

The ratio is $1 : 1.5$, or $2 : 3$. A simple ratio like this shows the law of multiple proportions.

Option $5 : 6$ compares the percentages of oxygen without fixing the mass of sulphur. Option $5 : 4$ compares the percentages of sulphur. Option $3 : 2$ puts the second oxide first.
""", Ratio(2, 3), [Ratio(50, 60), Ratio(50, 40), Ratio(3, 2)])

calc("hard", RM, "A 5.0 g sample of impure zinc reacts with excess hydrochloric acid and gives 1.344 $\\text{dm}^3$ of hydrogen at s.t.p. The impurities don't react. What is the percentage purity of the zinc? (Zn = 65; molar volume at s.t.p. = 22.4 $\\text{dm}^3$)\n\n[[Zn(s) + 2HCl(aq) -> ZnCl2(aq) + H2(g)]]",
     r"$78\%$", [r"$22\%$", r"$39\%$", r"$6\%$"], "B", r"""
Moles of hydrogen $= \dfrac{1.344}{22.4} = 0.06$, so 0.06 mole of zinc reacted.

Mass of zinc $= 0.06 \times 65 = 3.9$ g

Purity $= \dfrac{3.9}{5.0} \times 100 = 78\%$

Option $22\%$ is the percentage of the impurities. Option $39\%$ halves the moles because of the 2 in front of [[HCl]]. Option $6\%$ turns the 0.06 mole straight into a percentage.
""", Q(F("1.344") / F("22.4") * 65 / 5 * 100, "%"), [Q(22, "%"), Q(39, "%"), Q(6, "%")])

calc("hard", RM, "A 20 g mixture of calcium trioxocarbonate (IV) and calcium oxide is heated strongly until its mass stops changing. It loses 4.4 g. What mass of calcium **trioxocarbonate (IV)** was in the mixture? (C = 12, O = 16, Ca = 40)\n\n[[CaCO3(s) -> CaO(s) + CO2(g)]]",
     "10 g", ["4.4 g", "5.6 g", "15.6 g"], "C", r"""
Calcium oxide does not break down, so the loss is all carbon (IV) oxide from the calcium trioxocarbonate (IV).

44 g of [[CO2]] comes from 100 g of [[CaCO3]], so 4.4 g comes from 10 g.

Option 4.4 g is the mass of carbon (IV) oxide. Option 5.6 g is the mass of new calcium oxide formed. Option 15.6 g is the mass of solid left at the end.
""", g(F("4.4") * Mr("CaCO3") / Mr("CO2")), [g(F("4.4")), g(F("5.6")), g(F("15.6"))])

calc("hard", RM, "7.2 g of magnesium is heated with 3.2 g of oxygen until the reaction stops. What mass of magnesium is **left over**? (O = 16, Mg = 24)\n\n[[2Mg(s) + O2(g) -> 2MgO(s)]]",
     "2.4 g", ["4.0 g", "4.8 g", "0.8 g"], "D", r"""
Moles of [[O2]] $= \dfrac{3.2}{32} = 0.1$, which reacts with $2 \times 0.1 = 0.2$ mole of magnesium.

Mass of magnesium used $= 0.2 \times 24 = 4.8$ g

Mass left $= 7.2 - 4.8 = 2.4$ g

Option 4.0 g subtracts the mass of oxygen from the mass of magnesium. Option 4.8 g is the mass that reacted. Option 0.8 g takes the ratio 2 : 1 as a ratio of masses, not of moles.
""", g(F("7.2") - 2 * F("3.2") / 32 * 24), [g(4), g(F("4.8")), g(F("7.2") - 2 * F("3.2"))])

idea("hard", L, "In methane, 3 g of carbon combines with 1 g of hydrogen. In water, 8 g of oxygen combines with 1 g of hydrogen. What does the law of **reciprocal proportions** predict for carbon and oxygen when they combine with each other?",
     "3 g of carbon to 8 g of oxygen, or a simple multiple of this", ["8 g of carbon to 3 g of oxygen, or a simple multiple of this", "4 g of carbon to 9 g of oxygen, or a simple multiple of this", "Any masses, because the compounds are different"], "A", r"""
The masses of carbon and oxygen that combine with the **same** mass of hydrogen (1 g) are 3 g and 8 g. The law says that they combine with each other in this ratio, or a simple multiple of it. In [[CO2]] the ratio is $12 : 32$, which is exactly $3 : 8$.

Option 8 g of carbon to 3 g of oxygen, or a simple multiple of this has the two elements the wrong way round. Option 4 g of carbon to 9 g of oxygen, or a simple multiple of this adds the hydrogen to each mass. Option Any masses, because the compounds are different is wrong because elements always combine in fixed proportions.
""", "Page 79")

calc("hard", RM, "When 0.1 mole of a hydrocarbon is burnt completely, it gives 17.6 g of carbon (IV) oxide and 9.0 g of water. What is its **molecular** formula? (H = 1, C = 12, O = 16)",
     "[[C4H10]]", ["[[C4H5]]", "[[C2H5]]", "[[C5H4]]"], "B", r"""
Moles of [[CO2]] $= \dfrac{17.6}{44} = 0.4$, so 0.1 mole of the hydrocarbon holds 0.4 mole of C.

Moles of [[H2O]] $= \dfrac{9.0}{18} = 0.5$, which holds $2 \times 0.5 = 1.0$ mole of H.

One mole of the hydrocarbon therefore has 4 moles of C and 10 moles of H.

Option [[C4H5]] forgets that each water molecule has 2 hydrogen atoms. Option [[C2H5]] is the empirical formula. Option [[C5H4]] swaps the moles of carbon (IV) oxide and water.
""", Fm(f"C{F('17.6') / 44 / F('0.1')}H{2 * F(9, 18) / F('0.1')}"), [Fm("C4H5"), Fm("C2H5"), Fm("C5H4")])

paper.write(sys.argv[1])
