r"""SS2 Reacting masses, gas volumes and SI units questions (Essential Chemistry, Chapter 14, pages 237-247).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss2-reacting-masses-and-volumes.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Mole Concept and Stoichiometry")
calc, idea = paper.calc, paper.idea
R, V, M = "Reacting masses and volumes", "Molar volume and vapour density", "The mole and Avogadro's constant"
S, E = "Introduction to Chemistry / Measurements and SI units", "Chemical Formulae and Equations / Empirical and molecular formulae"
g, dm, cc = lambda v: Q(v, "g"), lambda v: Q(v, "dm^3"), lambda v: Q(v, "cm^3")
VM = F("22.4")

# ======================= EASY =======================
idea("easy", S, "What is the S.I. unit of the **amount of substance**?",
     "Mole", ["Gram", "Litre", "Kelvin"], "A", r"""
The **mole** (mol) is the S.I. unit of the amount of substance.

Option Gram is a unit of mass. Option Litre is a unit of volume. Option Kelvin is the unit of temperature.
""", "Pages 237-238; WAEC syllabus")

calc("easy", S, "What is 250 $\\text{cm}^3$ in $\\text{dm}^3$?",
     r"$0.25\text{ dm}^3$", [r"$2.5\text{ dm}^3$", r"$25\text{ dm}^3$", r"$250000\text{ dm}^3$"], "B", r"""
$1\text{ dm}^3 = 1{,}000\text{ cm}^3$

$\dfrac{250}{1{,}000} = 0.25\text{ dm}^3$

Option $2.5\text{ dm}^3$ divides by 100. Option $25\text{ dm}^3$ divides by 10. Option $250000\text{ dm}^3$ multiplies by 1,000 instead of dividing.
""", cc(250), [cc(2500), cc(25000), dm(250000)])

calc("easy", R, "[[Mg + 2HCl -> MgCl2 + H2]]\n\nHow many moles of **hydrochloric acid** react with 3 moles of magnesium?",
     "6 mol", ["3 mol", "1.5 mol", "5 mol"], "C", r"""
1 mole of magnesium reacts with 2 moles of hydrochloric acid:

$3 \times 2 = 6$ mol

Option 3 mol uses a ratio of 1 : 1. Option 1.5 mol divides by 2 instead of multiplying. Option 5 mol adds 2 to 3.
""", Q(6, "mol"), [Q(3, "mol"), Q(F("1.5"), "mol"), Q(5, "mol")])

calc("easy", M, "What is the mass of 2 moles of **sodium hydroxide**, [[NaOH]]? (H = 1, O = 16, Na = 23)",
     "80 g", ["40 g", "20 g", "42 g"], "D", r"""
Molar mass $= 23 + 16 + 1 = 40$ g

Mass $= 2 \times 40 = 80$ g

Option 40 g is the mass of 1 mole. Option 20 g divides by 2 instead of multiplying. Option 42 g adds 2 to 40.
""", g(2 * Mr("NaOH")), [g(40), g(20), g(42)])

calc("easy", R, "[[CaCO3 -> CaO + CO2]]\n\nWhat mass of **calcium oxide** is made from 100 g of pure calcium trioxocarbonate (IV)? (C = 12, O = 16, Ca = 40)",
     "56 g", ["44 g", "100 g", "50 g"], "A", r"""
$\mathrm{CaCO_3} = 40 + 12 + 48 = 100$, so 100 g is 1 mole. It gives 1 mole of calcium oxide:

$40 + 16 = 56$ g

Option 44 g is the mass of the carbon (IV) oxide. Option 100 g forgets that a gas is lost. Option 50 g splits the mass equally between the two products.
""", g(Mr("CaO")), [g(Mr("CO2")), g(100), g(50)])

calc("easy", V, "How many moles are in 5.6 $\\text{dm}^3$ of oxygen at s.t.p.? (Molar volume at s.t.p. = 22.4 $\\text{dm}^3$)",
     "0.25 mol", ["4 mol", "0.5 mol", "125.44 mol"], "B", r"""
Moles $= \dfrac{5.6}{22.4} = 0.25$

Option 4 mol divides 22.4 by 5.6. Option 0.5 mol doubles the answer because oxygen has two atoms in a molecule. Option 125.44 mol multiplies instead of dividing.
""", Q(F("5.6") / VM, "mol"), [Q(4, "mol"), Q(F("0.5"), "mol"), Q(F("5.6") * VM, "mol")])

idea("easy", S, "Which piece of apparatus measures exactly **25.0** $\\text{cm}^3$ of a solution?",
     "Pipette", ["Beaker", "Test tube", "Conical flask"], "C", r"""
A **pipette** is made to deliver one exact volume, such as 25.0 $\text{cm}^3$.

Option Beaker has only rough marks. Option Test tube has no volume marks. Option Conical flask is used for mixing the solutions, not for measuring them.
""", "Pages 248-250")

idea("easy", R, "In a reaction, one reactant is used up while some of the other is left over. What is the reactant that is **used up** called?",
     "The limiting reactant", ["The excess reactant", "The catalyst", "The product"], "D", r"""
The **limiting** reactant decides how much product can be formed. When it is used up, the reaction stops.

Option The excess reactant is the one that is left over. Option The catalyst is not used up. Option The product is what the reaction makes.
""", "Pages 242-243")

# ======================= MEDIUM =======================
calc("medium", R, "[[2Mg + O2 -> 2MgO]]\n\nWhat mass of **magnesium oxide** is formed when 6 g of magnesium burns completely? (O = 16, Mg = 24)",
     "10 g", ["20 g", "6 g", "22 g"], "A", r"""
Moles of magnesium $= \dfrac{6}{24} = 0.25$

This gives 0.25 mole of [[MgO]]: $0.25 \times 40 = 10$ g

Option 20 g uses a ratio of 1 : 2. Option 6 g forgets that oxygen adds to the mass. Option 22 g adds the relative atomic mass of oxygen to 6.
""", g(F(6, 24) * Mr("MgO")), [g(20), g(6), g(22)])

calc("medium", V, "[[2KClO3 -> 2KCl + 3O2]]\n\nWhat volume of **oxygen**, at s.t.p., is given off when 0.2 mole of potassium trioxochlorate (V) is heated? (Molar volume at s.t.p. = 22.4 $\\text{dm}^3$)",
     r"$6.72\text{ dm}^3$", [r"$4.48\text{ dm}^3$", r"$13.44\text{ dm}^3$", r"$2.99\text{ dm}^3$"], "B", r"""
2 moles of [[KClO3]] give 3 moles of [[O2]]:

$0.2 \times \dfrac{3}{2} = 0.3$ mole

$0.3 \times 22.4 = 6.72\text{ dm}^3$

Option $4.48\text{ dm}^3$ uses a ratio of 1 : 1. Option $13.44\text{ dm}^3$ uses 0.6 mole, as if each mole of [[KClO3]] gave 3 moles of oxygen. Option $2.99\text{ dm}^3$ turns the ratio upside down.
""", dm(F("0.3") * VM), [dm(F("0.2") * VM), dm(F("0.6") * VM), dm(F("0.4") / 3 * VM)], rounded=True)

calc("medium", R, "[[Fe2O3 + 3CO -> 2Fe + 3CO2]]\n\nWhat mass of **iron** can be got from 32 g of iron (III) oxide? (O = 16, Fe = 56)",
     "22.4 g", ["11.2 g", "44.8 g", "32 g"], "C", r"""
Moles of [[Fe2O3]] $= \dfrac{32}{160} = 0.2$

Moles of iron $= 2 \times 0.2 = 0.4$

Mass $= 0.4 \times 56 = 22.4$ g

Option 11.2 g uses 0.2 mole of iron. Option 44.8 g uses 0.8 mole, which doubles twice. Option 32 g forgets that oxygen is lost.
""", g(32 / Mr("Fe2O3") * 2 * 56), [g(F("11.2")), g(F("44.8")), g(32)])

calc("medium", R, "[[Zn + H2SO4 -> ZnSO4 + H2]]\n\n6.5 g of zinc is added to acid that contains **0.05 mole** of [[H2SO4]]. What mass of zinc is **left over**? (Zn = 65)",
     "3.25 g", ["6.5 g", "0 g", "6.45 g"], "D", r"""
Moles of zinc $= \dfrac{6.5}{65} = 0.1$

0.05 mole of acid reacts with only 0.05 mole of zinc. Zinc left $= 0.1 - 0.05 = 0.05$ mole $= 0.05 \times 65 = 3.25$ g

Option 6.5 g is the mass at the start. Option 0 g takes the zinc to be the limiting reactant. Option 6.45 g takes 0.05 mole away from 6.5 **grams**.
""", g((F("0.1") - F("0.05")) * 65), [g(F("6.5")), g(0), g(F("6.45"))])

calc("medium", V, "[[CaCO3 + 2HCl -> CaCl2 + H2O + CO2]]\n\nWhat mass of calcium trioxocarbonate (IV) gives 1.12 $\\text{dm}^3$ of carbon (IV) oxide at s.t.p. with excess acid? (C = 12, O = 16, Ca = 40; molar volume at s.t.p. = 22.4 $\\text{dm}^3$)",
     "5 g", ["2.2 g", "10 g", "112 g"], "A", r"""
Moles of [[CO2]] $= \dfrac{1.12}{22.4} = 0.05$

The ratio [[CaCO3]] : [[CO2]] is 1 : 1, so the mass is $0.05 \times 100 = 5$ g

Option 2.2 g is the mass of the carbon (IV) oxide. Option 10 g uses a ratio of 2 : 1. Option 112 g multiplies the volume by 100 without finding the moles.
""", g(F("1.12") / VM * Mr("CaCO3")), [g(F("0.05") * 44), g(10), g(112)])

calc("medium", R, "On heating, 50 g of an **impure** sample of limestone gives 22 g of calcium oxide. What is the percentage of calcium trioxocarbonate (IV) in the sample? (C = 12, O = 16, Ca = 40)\n\n[[CaCO3 -> CaO + CO2]]",
     r"$78.6\%$", [r"$44\%$", r"$56\%$", r"$100\%$"], "B", r"""
56 g of [[CaO]] comes from 100 g of [[CaCO3]], so 22 g comes from $\dfrac{100}{56} \times 22 = 39.3$ g

Percentage $= \dfrac{39.3}{50} \times 100\% = 78.6\%$

Option $44\%$ divides the mass of calcium oxide by the mass of the sample. Option $56\%$ is the percentage of calcium oxide that **pure** limestone gives. Option $100\%$ would need 28 g of calcium oxide from 50 g.
""", Q(F(2200, 56) / 50 * 100, "%"), [Q(44, "%"), Q(56, "%"), Q(100, "%")], rounded=True)

idea("medium", S, "Which of these masses is written in the S.I. **base unit** of mass?",
     "0.5 kg", ["500 g", "500,000 mg", "0.0005 tonne"], "C", r"""
The S.I. base unit of mass is the **kilogram** (kg). All four masses here are equal.

Option 500 g uses the gram, which chemists often use, but it is not the base unit. Option 500,000 mg uses the milligram. Option 0.0005 tonne uses the tonne, which is 1,000 kg.
""", "WAEC syllabus, measurements")

calc("medium", M, "How many **sodium ions** are in 5.3 g of sodium trioxocarbonate (IV), [[Na2CO3]]? (C = 12, O = 16, Na = 23; Avogadro's constant = $6.02 \\times 10^{23}$)",
     r"$6.02 \times 10^{22}\text{ ions}$", [r"$3.01 \times 10^{22}\text{ ions}$", r"$1.20 \times 10^{24}\text{ ions}$", r"$9.03 \times 10^{22}\text{ ions}$"], "D", r"""
Moles of [[Na2CO3]] $= \dfrac{5.3}{106} = 0.05$

Moles of [[Na^+]] $= 2 \times 0.05 = 0.1$

Number of ions $= 0.1 \times 6.02 \times 10^{23} = 6.02 \times 10^{22}$

Option $3.01 \times 10^{22}\text{ ions}$ forgets that each unit has two sodium ions. Option $1.20 \times 10^{24}\text{ ions}$ is the number in one whole mole of the salt. Option $9.03 \times 10^{22}\text{ ions}$ counts the trioxocarbonate (IV) ions as well.
""", Q(F("5.3") / Mr("Na2CO3") * 2 * F("6.02e23"), "ions"), [Q(F("3.01e22"), "ions"), Q(2 * F("6.02e23"), "ions"), Q(F("9.03e22"), "ions")], rounded=True)

calc("medium", R, "[[Pb(NO3)2 + 2KI -> PbI2 + 2KNO3]]\n\nWhat mass of **lead (II) iodide** forms when 0.1 mole of potassium iodide reacts with excess lead (II) trioxonitrate (V)? (I = 127, Pb = 207)",
     "23.05 g", ["46.1 g", "92.2 g", "16.7 g"], "A", r"""
2 moles of [[KI]] give 1 mole of [[PbI2]], so 0.1 mole gives 0.05 mole.

$\mathrm{PbI_2} = 207 + 254 = 461$

Mass $= 0.05 \times 461 = 23.05$ g

Option 46.1 g uses a ratio of 1 : 1. Option 92.2 g doubles the moles instead of halving them. Option 16.7 g uses 334, with only one iodine in the formula.
""", g(F("0.05") * Mr("PbI2")), [g(F("46.1")), g(F("92.2")), g(F("0.05") * 334)])

calc("medium", V, "100 $\\text{cm}^3$ of a mixture of nitrogen and carbon (IV) oxide is shaken with sodium hydroxide solution. The volume falls to 65 $\\text{cm}^3$. What percentage of the mixture is **nitrogen**?",
     r"$65\%$", [r"$35\%$", r"$53.8\%$", r"$32.5\%$"], "B", r"""
Sodium hydroxide takes in the acidic gas, carbon (IV) oxide. The 65 $\text{cm}^3$ left is nitrogen:

$\dfrac{65}{100} \times 100\% = 65\%$

Option $35\%$ is the percentage of carbon (IV) oxide. Option $53.8\%$ divides 35 by 65. Option $32.5\%$ halves the answer because nitrogen has two atoms in a molecule.
""", Q(65, "%"), [Q(35, "%"), Q(F(3500, 65), "%"), Q(F("32.5"), "%")], rounded=True)

calc("medium", E, "8 g of copper (II) oxide is **reduced** by hydrogen, and 6.4 g of copper is left. What is the ratio of moles of copper atoms to moles of oxygen atoms in the oxide? (O = 16, Cu = 64)",
     "$1 : 1$", ["$4 : 1$", "$1 : 2$", "$2 : 1$"], "C", r"""
Mass of oxygen $= 8 - 6.4 = 1.6$ g

Copper: $\dfrac{6.4}{64} = 0.1$ mole. Oxygen: $\dfrac{1.6}{16} = 0.1$ mole.

The ratio is $1 : 1$, so the formula is [[CuO]].

Option $4 : 1$ is the ratio of the **masses**. Option $1 : 2$ uses 32 as the mass of one mole of oxygen atoms and then turns the ratio round. Option $2 : 1$ uses 32, the relative molecular mass of [[O2]], for the oxygen.
""", Ratio(1, 1), [Ratio(4, 1), Ratio(1, 2), Ratio(2, 1)])

# ======================= HARD =======================
calc("hard", R, "[[2Al + 3Cl2 -> 2AlCl3]]\n\n5.4 g of aluminium is heated with 14.2 g of chlorine. What is the greatest mass of aluminium chloride that can form? (Al = 27, Cl = 35.5)",
     "17.8 g", ["26.7 g", "19.6 g", "40.05 g"], "D", r"""
Aluminium: $\dfrac{5.4}{27} = 0.2$ mole. Chlorine: $\dfrac{14.2}{71} = 0.2$ mole.

0.2 mole of aluminium would need 0.3 mole of [[Cl2]], so **chlorine** is limiting.

[[AlCl3]] formed $= \dfrac{2}{3} \times 0.2$ mole. Mass $= \dfrac{2}{3} \times 0.2 \times 133.5 = 17.8$ g

Option 26.7 g takes aluminium as the limiting reactant. Option 19.6 g adds the two masses, but some aluminium is left over. Option 40.05 g turns the ratio 2 : 3 upside down.
""", g(F(2, 3) * F("0.2") * Mr("AlCl3")), [g(F("0.2") * Mr("AlCl3")), g(F("19.6")), g(F("0.3") * Mr("AlCl3"))])

calc("hard", V, "[[C3H8 + 5O2 -> 3CO2 + 4H2O]]\n\nWhat volume of **air** at s.t.p. is needed to burn 11 g of propane completely? Air is 20% oxygen by volume. (H = 1, C = 12; molar volume at s.t.p. = 22.4 $\\text{dm}^3$)",
     r"$140\text{ dm}^3$", [r"$28\text{ dm}^3$", r"$5.6\text{ dm}^3$", r"$112\text{ dm}^3$"], "A", r"""
Moles of propane $= \dfrac{11}{44} = 0.25$

Moles of oxygen $= 5 \times 0.25 = 1.25$, which is $1.25 \times 22.4 = 28\text{ dm}^3$

Volume of air $= 28 \times \dfrac{100}{20} = 140\text{ dm}^3$

Option $28\text{ dm}^3$ is the volume of pure oxygen. Option $5.6\text{ dm}^3$ takes 20% of the oxygen instead of dividing by 20%. Option $112\text{ dm}^3$ uses 5 moles of oxygen, the amount for a whole mole of propane.
""", dm(11 / Mr("C3H8") * 5 * VM * 5), [dm(28), dm(F("5.6")), dm(112)])

calc("hard", R, "2.8 g of a metal M reacts with excess dilute acid and gives 1.12 $\\text{dm}^3$ of hydrogen at s.t.p. The equation is $\\mathrm{M + 2HCl \\rightarrow MCl_2 + H_2}$. What is the **relative atomic mass** of M? (Molar volume at s.t.p. = 22.4 $\\text{dm}^3$)",
     "56", ["28", "112", "2.5"], "B", r"""
Moles of hydrogen $= \dfrac{1.12}{22.4} = 0.05$

1 mole of M gives 1 mole of [[H2]], so there is 0.05 mole of M.

$\dfrac{2.8}{0.05} = 56$. The metal is iron.

Option 28 takes the ratio of M to hydrogen as 2 : 1. Option 112 takes the ratio as 1 : 2. Option 2.5 divides 2.8 by the volume, 1.12.
""", F("2.8") / (F("1.12") / VM), [F(28), F(112), F("2.8") / F("1.12")])

calc("hard", E, "Burning 3.0 g of a compound of carbon, hydrogen and oxygen gives 4.4 g of [[CO2]] and 1.8 g of [[H2O]] only. What is its **empirical formula**? (H = 1, C = 12, O = 16)",
     "[[CH2O]]", ["[[CHO]]", "[[CH2]]", "[[CH2O2]]"], "C", r"""
Carbon: $\dfrac{4.4}{44} = 0.1$ mole, or 1.2 g

Hydrogen: $2 \times \dfrac{1.8}{18} = 0.2$ mole, or 0.2 g

Oxygen in the compound: $3.0 - 1.2 - 0.2 = 1.6$ g, or 0.1 mole

The ratio C : H : O is $1 : 2 : 1$.

Option [[CHO]] forgets that each water molecule has 2 hydrogen atoms. Option [[CH2]] leaves out the oxygen in the compound. Option [[CH2O2]] doubles the oxygen, as if its atoms were counted in pairs.
""", empirical({"C": F("1.2"), "H": F("0.2"), "O": F("1.6")}), [Fm("CHO"), Fm("CH2"), Fm("CH2O2")])

calc("hard", R, "A mixture of sand and [[CaCO3]] has a mass of 8 g. With excess dilute acid it gives 1.32 g of carbon (IV) oxide. What is the mass of the **sand**? (C = 12, O = 16, Ca = 40)\n\n[[CaCO3 + 2HCl -> CaCl2 + H2O + CO2]]",
     "5 g", ["3 g", "6.68 g", "2 g"], "D", r"""
Moles of [[CO2]] $= \dfrac{1.32}{44} = 0.03$, so there is 0.03 mole of [[CaCO3]], or $0.03 \times 100 = 3$ g.

Sand does not react: $8 - 3 = 5$ g

Option 3 g is the mass of the calcium trioxocarbonate (IV). Option 6.68 g takes the mass of gas away from 8 g. Option 2 g uses 6 g of [[CaCO3]], with a ratio of 2 : 1.
""", g(8 - F("1.32") / Mr("CO2") * Mr("CaCO3")), [g(3), g(F("6.68")), g(2)])

calc("hard", R, "In a factory, 28 tonnes of nitrogen is mixed with excess hydrogen, and **6.8 tonnes** of ammonia is obtained. What is the percentage yield? (H = 1, N = 14)\n\n[[N2 + 3H2 -> 2NH3]]",
     r"$20\%$", [r"$40\%$", r"$24.3\%$", r"$80\%$"], "A", r"""
28 g of nitrogen can give $2 \times 17 = 34$ g of ammonia, so 28 tonnes can give 34 tonnes.

Percentage yield $= \dfrac{6.8}{34} \times 100\% = 20\%$

Option $40\%$ uses 17 tonnes, from only one mole of ammonia. Option $24.3\%$ divides by the mass of nitrogen. Option $80\%$ is the percentage that was not obtained.
""", Q(F("6.8") / 34 * 100, "%"), [Q(40, "%"), Q(F(680, 28), "%"), Q(80, "%")], rounded=True)

calc("hard", V, "[[2NaHCO3(s) -> Na2CO3(s) + H2O(g) + CO2(g)]]\n\n8.4 g of sodium hydrogen trioxocarbonate (IV) is heated. What is the **total** volume of gas given off, measured at 273 °C and 1 atm? (H = 1, C = 12, O = 16, Na = 23; molar volume at s.t.p. = 22.4 $\\text{dm}^3$)",
     r"$4.48\text{ dm}^3$", [r"$2.24\text{ dm}^3$", r"$1.12\text{ dm}^3$", r"$8.96\text{ dm}^3$"], "B", r"""
Moles of [[NaHCO3]] $= \dfrac{8.4}{84} = 0.1$

It gives 0.05 mole of steam and 0.05 mole of [[CO2]], which is 0.1 mole of gas.

At 0 °C: $0.1 \times 22.4 = 2.24\text{ dm}^3$. At 273 °C (546 K) the volume is **twice** as large: $4.48\text{ dm}^3$

Option $2.24\text{ dm}^3$ is the volume at 0 °C. Option $1.12\text{ dm}^3$ is the volume of the carbon (IV) oxide alone at 0 °C. Option $8.96\text{ dm}^3$ takes 0.2 mole of gas, as if one mole of [[NaHCO3]] gave a mole of each gas.
""", dm(F("8.4") / Mr("NaHCO3") * VM * F(546, 273)), [dm(F("2.24")), dm(F("1.12")), dm(F("8.96"))])

paper.write(sys.argv[1])
