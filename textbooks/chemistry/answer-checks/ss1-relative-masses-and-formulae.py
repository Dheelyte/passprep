r"""SS1 Relative masses, formulae, naming and oxidation number questions (Essential Chemistry, Chapters 3 and 4, pages 60-74).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss1-relative-masses-and-formulae.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Chemical Formulae and Equations")
calc, idea = paper.calc, paper.idea
SY, NM, EM = "Chemical symbols and formulae", "Naming inorganic compounds", "Empirical and molecular formulae"
R, OX = "Atomic Structure / Relative atomic and molecular mass", "Oxidation and Reduction / Oxidation numbers"
pct = lambda e, k, f: Q(100 * AR[e] * k / Mr(f), "%")
from chem import AR, atoms

# ======================= EASY =======================
idea("easy", SY, "What is the chemical symbol for **potassium**?",
     "K", ["P", "Po", "Ca"], "A", r"""
The symbol comes from the Latin name, *kalium*, so it is **K**.

Option P is phosphorus. Option Po is polonium. Option Ca is calcium.
""", "Page 68")

calc("easy", R, "What is the relative molecular mass of carbon (IV) oxide, [[CO2]]? (C = 12, O = 16)",
     "44", ["28", "56", "22"], "B", r"""
$12 + (2 \times 16) = 12 + 32 = 44$

Option 28 counts only one oxygen atom, so it is carbon (II) oxide. Option 56 doubles the carbon as well as the oxygen. Option 22 is half of the right answer, which is the vapour density.
""", Mr("CO2"), [Mr("CO"), Mr("C2O2"), Mr("CO2") / 2])

idea("easy", SY, "Aluminium has a valency of 3 and oxygen has a valency of 2. What is the formula of aluminium oxide?",
     "[[Al2O3]]", ["[[AlO]]", "[[Al3O2]]", "[[AlO3]]"], "C", r"""
Exchange the valencies: aluminium takes the 2 and oxygen takes the 3, giving [[Al2O3]].

Check with the charges: $2 \times (+3) + 3 \times (-2) = 0$.

Option [[AlO]] does not balance the charges, because +3 and −2 do not add up to zero. Option [[Al3O2]] writes each valency next to its own element. Option [[AlO3]] leaves out the 2 for aluminium.
""", "Pages 69-70")

calc("easy", SY, "How many atoms are shown in the formula [[Mg(OH)2]]?",
     "5", ["3", "4", "6"], "D", r"""
The 2 outside the bracket multiplies **everything** inside it: 1 magnesium, 2 oxygen and 2 hydrogen atoms.

$1 + 2 + 2 = 5$

Option 3 counts the kinds of atom, not the atoms. Option 4 applies the 2 to the hydrogen only. Option 6 applies the 2 to the magnesium too.
""", F(sum(atoms("Mg(OH)2").values())), [F(3), F(4), F(6)])

idea("easy", NM, "What is the name of [[FeCl3]]?",
     "Iron (III) chloride", ["Iron (II) chloride", "Iron (I) chloride", "Iron (III) trioxochlorate (V)"], "A", r"""
Each chloride ion has a charge of −1. Three of them need iron with an oxidation number of **+3**.

Option Iron (II) chloride is [[FeCl2]]. Option Iron (I) chloride would be FeCl, but iron does not usually have an oxidation number of +1. Option Iron (III) trioxochlorate (V) contains oxygen, and there is none in [[FeCl3]].
""", "Page 71")

idea("easy", OX, "What is the oxidation number of oxygen in **oxygen gas**, [[O2]]?",
     "0", ["-2", "+2", "-1"], "B", r"""
An element that is not combined with another element always has an oxidation number of **0**.

Option -2 is the oxidation number of oxygen in most of its compounds. Option +2 has the wrong sign as well. Option -1 is the oxidation number of oxygen in peroxides, such as [[H2O2]].
""", "Pages 69-71")

idea("easy", EM, "The molecular formula of glucose is [[C6H12O6]]. What is its **empirical** formula?",
     "[[CH2O]]", ["[[C6H12O6]]", "[[C3H6O3]]", "[[CHO]]"], "C", r"""
The empirical formula shows the simplest whole-number ratio. Divide 6, 12 and 6 by 6 to get 1 : 2 : 1.

Option [[C6H12O6]] is the molecular formula. Option [[C3H6O3]] can still be divided by 3. Option [[CHO]] loses the 2 for hydrogen.
""", "Page 72")

idea("easy", NM, "Which is the **tetraoxosulphate (VI)** ion?",
     "[[SO4^2-]]", ["[[SO3^2-]]", "[[SO4^-]]", "[[S^2-]]"], "D", r"""
"Tetraoxo" means four oxygen atoms. The ion is [[SO4^2-]], in which sulphur has an oxidation number of +6.

Option [[SO3^2-]] has only three oxygen atoms and is the trioxosulphate (IV) ion. Option [[SO4^-]] has the wrong charge. Option [[S^2-]] has no oxygen and is the sulphide ion.
""", "Pages 68-69")

# ======================= MEDIUM =======================
calc("medium", R, "Bones contain calcium tetraoxophosphate (V), [[Ca3(PO4)2]]. What is the percentage by mass of **phosphorus** in it? (O = 16, P = 31, Ca = 40)",
     r"$20.0\%$", [r"$10.0\%$", r"$14.4\%$", r"$38.7\%$"], "A", r"""
Relative formula mass $= (3 \times 40) + (2 \times 31) + (8 \times 16) = 310$

$\dfrac{2 \times 31}{310} \times 100 = 20.0\%$

Option $10.0\%$ counts only one phosphorus atom. Option $14.4\%$ leaves out the 2 outside the bracket altogether. Option $38.7\%$ is the percentage of calcium.
""", pct("P", 2, "Ca3(PO4)2"), [pct("P", 1, "Ca3(PO4)2"), pct("P", 1, "Ca3PO4"), pct("Ca", 3, "Ca3(PO4)2")], rounded=True)

calc("medium", OX, "What is the oxidation number of chromium in potassium heptaoxodichromate (VI), [[K2Cr2O7]]?",
     "+6", ["+12", "+7", "-6"], "B", r"""
Let the oxidation number of chromium be $x$. The total must be 0.

$2(+1) + 2x + 7(-2) = 0$

$2x = 12$, so $x = +6$

Option +12 is the total for both chromium atoms. Option +7 leaves out the potassium. Option -6 has the wrong sign.
""", ox("K2Cr2O7", "Cr"), ["+12", ox("Cr2O7", "Cr"), "-6"])

idea("medium", NM, "What is the systematic name of [[KClO3]]?",
     "Potassium trioxochlorate (V)", ["Potassium trioxochlorate (VI)", "Potassium chloride", "Potassium oxochlorate (I)"], "C", r"""
There are three oxygen atoms, so it is a **trioxo**chlorate. The oxidation number of chlorine is given by $+1 + x - 6 = 0$, so $x = +5$.

Option Potassium trioxochlorate (VI) leaves out the +1 of potassium. Option Potassium chloride is KCl, which has no oxygen. Option Potassium oxochlorate (I) is KClO, with only one oxygen atom.
""", "Page 71")

calc("medium", EM, "A compound contains 52.2% carbon, 13.0% hydrogen and 34.8% oxygen by mass. What is its empirical formula? (H = 1, C = 12, O = 16)",
     "[[C2H6O]]", ["[[CH3O]]", "[[C4HO3]]", "[[C2H6O2]]"], "D", r"""
Divide each percentage by the relative atomic mass:

C: $\dfrac{52.2}{12} = 4.35$, H: $\dfrac{13.0}{1} = 13.0$, O: $\dfrac{34.8}{16} = 2.175$

Divide by the smallest, 2.175, to get 2 : 6 : 1.

Option [[CH3O]] halves the carbon and the hydrogen but not the oxygen. Option [[C4HO3]] uses the percentages themselves as the ratio. Option [[C2H6O2]] divides the oxygen by 8 instead of 16.
""", empirical({"C": "52.2", "H": "13.0", "O": "34.8"}), [Fm("CH3O"), Fm("C4HO3"), Fm("C2H6O2")])

calc("medium", EM, "A hydrocarbon has the empirical formula [[CH2]] and a relative molecular mass of 70. What is its molecular formula? (H = 1, C = 12)",
     "[[C5H10]]", ["[[CH2]]", "[[C5H12]]", "[[C10H20]]"], "A", r"""
The mass of one [[CH2]] unit is $12 + 2 = 14$.

$\dfrac{70}{14} = 5$ units, so the molecule is [[C5H10]].

Option [[CH2]] is the empirical formula, with a mass of only 14. Option [[C5H12]] has a mass of 72, and its atoms are not in the ratio 1 : 2. Option [[C10H20]] has a mass of 140, which treats 70 as the vapour density.
""", Fm(f"C{70 // 14}H{2 * 70 // 14}"), [Fm("CH2"), Fm("C5H12"), Fm("C10H20")])

calc("medium", OX, "What is the oxidation number of nitrogen in the ammonium ion, [[NH4^+]]?",
     "-3", ["+3", "-4", "-5"], "B", r"""
In an ion, the oxidation numbers add up to the **charge**, which is +1 here.

$x + 4(+1) = +1$, so $x = -3$

Option +3 has the wrong sign. Option -4 makes the total 0, but this is an ion and not a neutral molecule. Option -5 uses a charge of −1.
""", ox("NH4", "N", 1), ["+3", ox("NH4", "N"), ox("NH4", "N", -1)])

idea("medium", SY, "What is the formula of iron (III) tetraoxosulphate (VI)?",
     "[[Fe2(SO4)3]]", ["[[Fe3(SO4)2]]", "[[FeSO4]]", "[[Fe(SO4)3]]"], "C", r"""
Iron (III) is [[Fe^3+]] and the tetraoxosulphate (VI) ion is [[SO4^2-]]. Two [[Fe^3+]] ions (+6) balance three [[SO4^2-]] ions (−6).

Option [[Fe3(SO4)2]] gives a total charge of $+9 - 4$, which is not zero. Option [[FeSO4]] is iron (**II**) tetraoxosulphate (VI). Option [[Fe(SO4)3]] gives a total charge of $+3 - 6$.
""", "Pages 69-70")

idea("medium", SY, r"The formula of the chloride of a metal M is $\mathrm{MCl_3}$. What is the formula of its **oxide**?",
     r"$\mathrm{M_2O_3}$", [r"$\mathrm{MO_3}$", r"$\mathrm{M_3O_2}$", r"$\mathrm{MO}$"], "D", r"""
Chlorine has a valency of 1, so M has a valency of **3**. Oxygen has a valency of 2. Exchange them to get $\mathrm{M_2O_3}$.

Option $\mathrm{MO_3}$ only puts O in place of Cl, but one oxygen does the work of two chlorines. Option $\mathrm{M_3O_2}$ writes each valency beside its own element. Option $\mathrm{MO}$ is right only for a metal with a valency of 2.
""", "Pages 69-70")

calc("medium", R, "What percentage by mass of washing soda, [[Na2CO3.10H2O]], is **water**? (H = 1, C = 12, O = 16, Na = 23)",
     r"$62.9\%$", [r"$6.3\%$", r"$37.1\%$", r"$10\%$"], "A", r"""
Mass of water $= 10 \times 18 = 180$

Total mass $= 106 + 180 = 286$

$\dfrac{180}{286} \times 100 = 62.9\%$

Option $6.3\%$ counts only one water molecule. Option $37.1\%$ is the percentage of the salt without its water. Option $10\%$ reads the number 10 in the formula as a percentage.
""", Q(180 * 100 / Mr("Na2CO3.10H2O"), "%"), [Q(18 * 100 / Mr("Na2CO3.10H2O"), "%"), Q(106 * 100 / Mr("Na2CO3.10H2O"), "%"), Q(10, "%")], rounded=True)

idea("medium", NM, "Baking soda is [[NaHCO3]]. What is its systematic name?",
     "Sodium hydrogen trioxocarbonate (IV)", ["Sodium trioxocarbonate (IV)", "Sodium hydroxide", "Sodium hydrogen tetraoxosulphate (VI)"], "B", r"""
The ion [[HCO3^-]] is the **hydrogen trioxocarbonate (IV)** ion. Carbon has an oxidation number of +4 in it.

Option Sodium trioxocarbonate (IV) is [[Na2CO3]], which has no hydrogen. Option Sodium hydroxide is [[NaOH]], which has no carbon. Option Sodium hydrogen tetraoxosulphate (VI) is [[NaHSO4]], which contains sulphur.
""", "Pages 69-71")

idea("medium", NM, "Which formula is **copper (I) oxide**?",
     "[[Cu2O]]", ["[[CuO]]", "[[CuO2]]", "[[Cu(OH)2]]"], "C", r"""
In copper (I) oxide, copper has an oxidation number of +1. Two copper atoms are needed to balance the −2 of one oxygen: [[Cu2O]].

Option [[CuO]] is copper (**II**) oxide. Option [[CuO2]] would need copper with an oxidation number of +4. Option [[Cu(OH)2]] is copper (II) hydroxide.
""", "Pages 71 and 78")

# ======================= HARD =======================
calc("hard", EM, "When 5.20 g of chromium is burnt in oxygen, 7.60 g of an oxide is formed. What is its empirical formula? (O = 16, Cr = 52)",
     "[[Cr2O3]]", ["[[CrO]]", "[[Cr3O2]]", "[[CrO3]]"], "D", r"""
Mass of oxygen $= 7.60 - 5.20 = 2.40$ g

Moles of Cr $= \dfrac{5.20}{52} = 0.10$ and moles of O $= \dfrac{2.40}{16} = 0.15$

The ratio $0.10 : 0.15$ is $2 : 3$.

Option [[CrO]] rounds 1.5 down to 1. Option [[Cr3O2]] turns the ratio upside down. Option [[CrO3]] divides the mass of oxygen by 8 instead of 16.
""", empirical({"Cr": "5.20", "O": "2.40"}), [Fm("CrO"), Fm("Cr3O2"), Fm("CrO3")])

calc("hard", EM, r"When 4.88 g of hydrated barium chloride, $\mathrm{BaCl_2 \cdot xH_2O}$, is heated, 4.16 g of the anhydrous salt is left. What is $x$? (H = 1, O = 16, Cl = 35.5, Ba = 137)",
     "2", ["0.5", "4", "0.17"], "A", r"""
Moles of [[BaCl2]] $= \dfrac{4.16}{208} = 0.02$

Mass of water $= 4.88 - 4.16 = 0.72$ g, so moles of water $= \dfrac{0.72}{18} = 0.04$

$x = \dfrac{0.04}{0.02} = 2$

Option 0.5 divides the wrong way round. Option 4 comes from the 0.04 mole of water alone. Option 0.17 divides the masses instead of the moles.
""", (F("0.72") / 18) / (F("4.16") / Mr("BaCl2")), [F(1, 2), F(4), F("0.72") / F("4.16")], rounded=True)

calc("hard", R, "Chlorophyll is 2.7% magnesium by mass. Each molecule contains **one** magnesium atom. What is its relative molecular mass, to the nearest whole number? (Mg = 24)",
     "889", ["9", "65", "444"], "B", r"""
2.7% of the relative molecular mass is 24, so:

$M_r = \dfrac{24 \times 100}{2.7} = 889$

Option 9 divides 24 by 2.7 and forgets that 2.7 is a percentage. Option 65 multiplies 24 by 2.7. Option 444 uses 12, the atomic number of magnesium.
""", 24 * 100 / F("2.7"), [24 / F("2.7"), 24 * F("2.7"), 12 * 100 / F("2.7")], rounded=True)

calc("hard", OX, "What is the oxidation number of sulphur in [[Na2S2O3]]?",
     "+2", ["+4", "+6", "-2"], "C", r"""
$2(+1) + 2x + 3(-2) = 0$

$2x = 4$, so $x = +2$ (the average for the two sulphur atoms)

Option +4 is the total for both sulphur atoms. Option +6 is the oxidation number in tetraoxosulphate (VI) salts, such as [[Na2SO4]]. Option -2 is the oxidation number in sulphides, such as [[Na2S]].
""", ox("Na2S2O3", "S"), ["+4", ox("Na2SO4", "S"), ox("Na2S", "S")])

_n = {f: 100 * 14 * atoms(f)["N"] / Mr(f) for f in ("CO(NH2)2", "NH4NO3", "(NH4)2SO4", "NaNO3")}
assert [round(float(v), 1) for v in _n.values()] == [46.7, 35.0, 21.2, 16.5]
idea("hard", R, "A farmer wants the fertiliser with the **highest** percentage of nitrogen by mass. Which one is it? (H = 1, C = 12, N = 14, O = 16, Na = 23, S = 32)",
     "Urea, [[CO(NH2)2]]", ["Ammonium trioxonitrate (V), [[NH4NO3]]", "Ammonium tetraoxosulphate (VI), [[(NH4)2SO4]]", "Sodium trioxonitrate (V), [[NaNO3]]"], "D", r"""
Work out $\dfrac{\text{mass of N}}{\text{relative mass}} \times 100$ for each.

Urea: $\dfrac{28}{60} \times 100 = 46.7\%$

Option Ammonium trioxonitrate (V), [[NH4NO3]] has $\dfrac{28}{80}$, or 35.0%. Option Ammonium tetraoxosulphate (VI), [[(NH4)2SO4]] has $\dfrac{28}{132}$, or 21.2%. Option Sodium trioxonitrate (V), [[NaNO3]] has $\dfrac{14}{85}$, or 16.5%.
""", "Pages 62-63 and 171")

assert empirical({"C": "26.7", "H": "2.2", "O": "71.1"}) == "CHO2" and Mr("C2H2O4") == 90
idea("hard", EM, "An acid contains 26.7% carbon, 2.2% hydrogen and 71.1% oxygen by mass. Its relative molecular mass is 90. What is its molecular formula? (H = 1, C = 12, O = 16)",
     "[[C2H2O4]]", ["[[CHO2]]", "[[C3H6O3]]", "[[C2H2O2]]"], "A", r"""
C: $\dfrac{26.7}{12} = 2.2$, H: $\dfrac{2.2}{1} = 2.2$, O: $\dfrac{71.1}{16} = 4.4$

The ratio is 1 : 1 : 2, so the empirical formula is [[CHO2]], with a mass of 45. Since $\dfrac{90}{45} = 2$, the molecular formula is [[C2H2O4]].

Option [[CHO2]] is only the empirical formula. Option [[C3H6O3]] also has a relative molecular mass of 90, but it is 40% carbon. Option [[C2H2O2]] has too little oxygen, and its relative molecular mass is 58.
""", "Pages 72-73")

calc("hard", R, r"The relative formula mass of $\mathrm{M_2(SO_4)_3}$ is 400. What is the relative atomic mass of the metal M? (O = 16, S = 32)",
     "56", ["112", "152", "200"], "B", r"""
Mass of three [[SO4]] groups $= 3 \times 96 = 288$

Mass of two M atoms $= 400 - 288 = 112$, so M $= \dfrac{112}{2} = 56$

Option 112 is the mass of both atoms of M. Option 152 takes away only one [[SO4]] group before halving. Option 200 halves the whole mass and ignores the [[SO4]] groups.
""", (400 - 3 * Mr("SO4")) / 2, [400 - 3 * Mr("SO4"), (400 - Mr("SO4")) / 2, F(200)])

paper.write(sys.argv[1])
