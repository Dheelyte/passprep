r"""SS2 Electrolysis questions (Essential Chemistry, Chapter 25, pages 398-412).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss2-electrolysis.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Electrolysis and Electrochemical Cells")
calc, idea = paper.calc, paper.idea
E, L, U = "Electrolytes and electrolysis", "Faraday's laws of electrolysis", "Uses of electrolysis"
FC = 96500
g = lambda v: Q(v, "g")
def deposit(el, charge, I, t):
    "mass in g of an element from a current I (A) flowing for t seconds"
    return F(I) * t / (charge * FC) * Mr(el)

# ======================= EASY =======================
idea("easy", E, "What is the **negative** electrode in electrolysis called?",
     "Cathode", ["Anode", "Electrolyte", "Anion"], "A", r"""
The **cathode** is joined to the negative side of the battery.

Option Anode is the positive electrode. Option Electrolyte is the liquid that conducts and is broken down. Option Anion is a negative ion.
""", "Page 398")

idea("easy", E, "Which of these is a **non-electrolyte**?",
     "Sugar solution", ["Salt solution", "Dilute hydrochloric acid", "Sodium hydroxide solution"], "B", r"""
Sugar dissolves as whole molecules, not **ions**, so its solution does not conduct electricity.

Option Salt solution contains sodium and chloride ions. Option Dilute hydrochloric acid contains hydrogen and chloride ions. Option Sodium hydroxide solution contains sodium and hydroxide ions.
""", "Page 400")

idea("easy", E, "Which particles carry the current through an **electrolyte**?",
     "Ions", ["Protons in the nucleus", "Neutrons", "Whole molecules"], "C", r"""
Positive and negative **ions** move to the electrodes. In the wires, the current is carried by electrons.

Option Protons in the nucleus do not leave the nucleus. Option Neutrons have no charge. Option Whole molecules have no overall charge.
""", "Pages 399-400")

idea("easy", U, "Covering an iron spoon with a thin layer of **silver** by electrolysis is called what?",
     "Electroplating", ["Galvanising", "Distillation", "Smelting"], "D", r"""
**Electroplating** puts a thin coat of one metal on another, to make it look better or to protect it.

Option Galvanising is coating with zinc. Option Distillation is used to separate liquids. Option Smelting is getting a metal from its ore with heat.
""", "Page 411")

idea("easy", E, "Which gas is given off at the **cathode** when acidified water is electrolysed?",
     "Hydrogen", ["Oxygen", "Chlorine", "Carbon (IV) oxide"], "A", r"""
Hydrogen ions are positive, so they go to the negative electrode: [[2H^+ + 2e^- -> H2]]

Option Oxygen is given off at the anode. Option Chlorine is given off only when chloride ions are present. Option Carbon (IV) oxide is not formed from water.
""", "Page 402")

idea("easy", L, "Which formula gives the **quantity of electricity** $Q$, for a current $I$ that flows for a time $t$?",
     "$Q = It$", [r"$Q = \dfrac{I}{t}$", r"$Q = \dfrac{t}{I}$", "$Q = I + t$"], "B", r"""
Quantity of electricity = current × time. With amperes and **seconds**, the answer is in coulombs.

Option $Q = \dfrac{I}{t}$ divides instead of multiplying. Option $Q = \dfrac{t}{I}$ also divides, the other way round. Option $Q = I + t$ adds two different kinds of quantity.
""", "Page 405")

idea("easy", E, "Which material is often used for electrodes because it conducts and hardly **reacts**?",
     "Graphite", ["Wood", "Sodium", "Glass"], "C", r"""
**Graphite** is a form of carbon that conducts electricity. It is cheap and usually does not take part in the reaction.

Option Wood does not conduct electricity. Option Sodium conducts, but it reacts violently with water. Option Glass does not conduct electricity.
""", "Page 401")

idea("easy", U, "Which metal is obtained by **electrolysis** of its purified ore, bauxite?",
     "Aluminium", ["Iron", "Gold", "Tin"], "D", r"""
**Aluminium** is too reactive to be obtained easily with carbon, so electricity is used.

Option Iron is obtained by heating its ore with coke. Option Gold is found as the free metal. Option Tin is obtained by heating its ore with carbon.
""", "Page 411")

# ======================= MEDIUM =======================
idea("medium", E, "**Molten** lead (II) bromide is electrolysed with carbon electrodes. What are the products?",
     "Lead at the cathode and bromine at the anode", ["Bromine at the cathode and lead at the anode", "Hydrogen at the cathode and bromine at the anode", "Lead at the cathode and oxygen at the anode"], "A", r"""
[[Pb^2+ + 2e^- -> Pb]] at the **cathode**, and [[2Br^- -> Br2 + 2e^-]] at the **anode**.

Option Bromine at the cathode and lead at the anode has the electrodes the wrong way round. Option Hydrogen at the cathode and bromine at the anode is wrong because the molten salt contains no water. Option Lead at the cathode and oxygen at the anode is wrong because there is no oxygen in the salt.
""", "Pages 404-405")

idea("medium", E, "**Concentrated** sodium chloride solution is electrolysed with carbon electrodes. Which gases are formed?",
     "Hydrogen at the cathode and chlorine at the anode", ["Chlorine at the cathode and hydrogen at the anode", "Hydrogen at the cathode and oxygen at the anode only", "Oxygen at the cathode and chlorine at the anode"], "B", r"""
[[2H^+ + 2e^- -> H2]] and [[2Cl^- -> Cl2 + 2e^-]]

Hydrogen ions are discharged before sodium ions. Chloride ions are discharged because their **concentration** is much higher than that of hydroxide ions.

Option Chlorine at the cathode and hydrogen at the anode has the electrodes the wrong way round. Option Hydrogen at the cathode and oxygen at the anode only happens when the solution is very dilute. Option Oxygen at the cathode and chlorine at the anode is wrong because oxygen can't form at a cathode.
""", "Page 403")

calc("medium", L, "A current of 2 A flows through a solution for **30 minutes**. What quantity of electricity passes?",
     "3,600 C", ["60 C", "900 C", "1,800 C"], "C", r"""
$t = 30 \times 60 = 1{,}800$ s

$Q = It = 2 \times 1{,}800 = 3{,}600$ C

Option 60 C uses the time in minutes. Option 900 C divides 1,800 by 2. Option 1,800 C is the time in seconds, without the current.
""", Q(2 * 30 * 60, "C"), [Q(60, "C"), Q(900, "C"), Q(1800, "C")])

calc("medium", L, "[[Ag^+ + e^- -> Ag]]\n\nWhat mass of **silver** is deposited by 9,650 C? (Ag = 108, 1 F = 96,500 C)",
     "10.8 g", ["108 g", "5.4 g", "21.6 g"], "D", r"""
Moles of electrons $= \dfrac{9{,}650}{96{,}500} = 0.1$

1 mole of electrons deposits 1 mole of silver, so the mass is $0.1 \times 108 = 10.8$ g.

Option 108 g is the mass deposited by 1 faraday. Option 5.4 g divides by 2, as if the ion were $\mathrm{Ag^{2+}}$. Option 21.6 g multiplies by 2 instead.
""", g(deposit("Ag", 1, 9650, 1)), [g(108), g(F("5.4")), g(F("21.6"))])

idea("medium", U, "A key is to be plated with **copper**. Which arrangement is correct?",
     "The key as the cathode, pure copper as the anode, copper (II) tetraoxosulphate (VI) solution", ["The key as the anode, pure copper as the cathode, copper (II) tetraoxosulphate (VI) solution", "The key as the cathode, pure copper as the anode, sugar solution", "The key as the cathode, carbon as the anode, sodium chloride solution"], "A", r"""
Copper ions are positive, so they go to the **cathode**, which must be the key. The copper anode dissolves and replaces the ions.

Option The key as the anode, pure copper as the cathode, copper (II) tetraoxosulphate (VI) solution would put copper on the wrong object. Option The key as the cathode, pure copper as the anode, sugar solution does not conduct. Option The key as the cathode, carbon as the anode, sodium chloride solution contains no copper.
""", "Page 411")

idea("medium", U, "During the **purification of copper** by electrolysis, what happens to the electrodes?",
     "The impure anode gets smaller and the pure cathode gets bigger", ["The impure anode gets bigger and the pure cathode gets smaller", "Both electrodes get bigger", "Neither electrode changes"], "B", r"""
Anode: [[Cu -> Cu^2+ + 2e^-]]

Cathode: [[Cu^2+ + 2e^- -> Cu]]

Copper moves from the **anode to the cathode**, and the impurities fall to the bottom.

Option The impure anode gets bigger and the pure cathode gets smaller is the opposite. Option Both electrodes get bigger is wrong because the copper has to come from somewhere. Option Neither electrode changes is true only for unreactive electrodes on which nothing is deposited.
""", "Page 411")

idea("medium", E, "Copper (II) tetraoxosulphate (VI) solution is electrolysed with **platinum** electrodes. What happens to the blue colour?",
     "It fades, because copper ions are removed and not replaced", ["It gets darker, because copper ions are added", "It stays the same, because the anode dissolves", "It turns green, because chlorine is formed"], "C", r"""
Copper is deposited at the cathode, but the **platinum anode does not dissolve**, so no new copper ions are made. Oxygen is given off at the anode and the solution becomes acidic.

Option It gets darker, because copper ions are added is wrong because the ions are used up. Option It stays the same, because the anode dissolves is what happens with copper electrodes. Option It turns green, because chlorine is formed is wrong because there are no chloride ions.
""", "Pages 403-404")

idea("medium", E, "Which solution of the same concentration is the **weakest** conductor?",
     "Ethanoic acid", ["Hydrochloric acid", "Sodium chloride", "Potassium hydroxide"], "D", r"""
Ethanoic acid is a **weak electrolyte**. Only a few of its molecules form ions.

Option Hydrochloric acid is fully ionised. Option Sodium chloride is made entirely of ions. Option Potassium hydroxide is a strong alkali and is fully ionised.
""", "Page 400")

calc("medium", L, "How many **faradays** are needed to deposit 1 mole of aluminium?\n\n[[Al^3+ + 3e^- -> Al]]",
     "3 F", ["1 F", "2 F", "27 F"], "A", r"""
Each aluminium ion needs 3 electrons. 1 mole of ions needs 3 moles of electrons, which is **3 F**.

Option 1 F is enough for 1 mole of an ion with one charge, such as $\mathrm{Ag^+}$. Option 2 F is enough for 1 mole of an ion with two charges, such as $\mathrm{Cu^{2+}}$. Option 27 F uses the relative atomic mass of aluminium.
""", Q(3, "F"), [Q(1, "F"), Q(2, "F"), Q(27, "F")])

calc("medium", L, "In an experiment, 0.4 g of copper is deposited in 10 minutes by a steady current. What mass is deposited by the **same current** in 25 minutes?",
     "1.0 g", ["0.16 g", "0.4 g", "10 g"], "B", r"""
By Faraday's first law, the mass is **proportional to the time** when the current is constant.

$0.4 \times \dfrac{25}{10} = 1.0$ g

Option 0.16 g turns the ratio upside down. Option 0.4 g takes the mass to be the same for any time. Option 10 g multiplies 0.4 by 25 and forgets to divide by 10.
""", g(F("0.4") * F(25, 10)), [g(F("0.16")), g(F("0.4")), g(10)])

idea("medium", E, "When dilute tetraoxosulphate (VI) acid is electrolysed, 30 $\\text{cm}^3$ of gas collects at the **anode**. What collects at the cathode, at the same temperature and pressure?",
     r"60 $\text{cm}^3$ of hydrogen", [r"15 $\text{cm}^3$ of hydrogen", r"60 $\text{cm}^3$ of oxygen", r"30 $\text{cm}^3$ of hydrogen"], "C", r"""
Water gives **2 volumes of hydrogen** at the cathode for every 1 volume of oxygen at the anode:

[[2H2O -> 2H2 + O2]]

Option 15 $\text{cm}^3$ of hydrogen turns the ratio upside down. Option 60 $\text{cm}^3$ of oxygen names the gas from the anode. Option 30 $\text{cm}^3$ of hydrogen uses a ratio of 1 : 1.
""", "Page 402")

# ======================= HARD =======================
calc("hard", L, "A current of 5 A is passed through copper (II) tetraoxosulphate (VI) solution for **32 minutes 10 seconds**. What mass of copper is deposited? (Cu = 64, 1 F = 96,500 C)",
     "3.2 g", ["6.4 g", "1.6 g", "0.053 g"], "D", r"""
$t = 32 \times 60 + 10 = 1{,}930$ s

$Q = 5 \times 1{,}930 = 9{,}650$ C, which is 0.1 F.

[[Cu^2+ + 2e^- -> Cu]], so 0.1 F gives 0.05 mole of copper.

Mass $= 0.05 \times 64 = 3.2$ g

Option 6.4 g forgets that each copper ion needs 2 electrons. Option 1.6 g divides by 2 once too often. Option 0.053 g uses the time in minutes.
""", g(deposit("Cu", 2, 5, 32 * 60 + 10)), [g(F("6.4")), g(F("1.6")), g(deposit("Cu", 2, 5, F(1930, 60)))], rounded=True)

calc("hard", L, "The same current passes through silver trioxonitrate (V) solution and copper (II) tetraoxosulphate (VI) solution **in series**. If 5.4 g of silver is deposited, what mass of copper is deposited? (Cu = 64, Ag = 108)",
     "1.6 g", ["3.2 g", "5.4 g", "6.4 g"], "A", r"""
Moles of silver $= \dfrac{5.4}{108} = 0.05$, so 0.05 mole of electrons passed.

Copper needs 2 electrons for each ion: $\dfrac{0.05}{2} = 0.025$ mole of copper.

Mass $= 0.025 \times 64 = 1.6$ g

Option 3.2 g takes copper to need only 1 electron. Option 5.4 g takes the masses to be equal. Option 6.4 g multiplies by 2 instead of dividing.
""", g(F("5.4") / 108 / 2 * 64), [g(F("3.2")), g(F("5.4")), g(F("6.4"))])

calc("hard", L, "What volume of **chlorine**, at s.t.p., is given off when 0.5 F passes through concentrated sodium chloride solution? (Molar volume at s.t.p. = 22.4 $\\text{dm}^3$)\n\n[[2Cl^- -> Cl2 + 2e^-]]",
     r"$5.6\text{ dm}^3$", [r"$11.2\text{ dm}^3$", r"$22.4\text{ dm}^3$", r"$2.8\text{ dm}^3$"], "B", r"""
2 F gives 1 mole of [[Cl2]], so 0.5 F gives $\dfrac{0.5}{2} = 0.25$ mole.

Volume $= 0.25 \times 22.4 = 5.6\text{ dm}^3$

Option $11.2\text{ dm}^3$ takes 1 F to give 1 mole of chlorine molecules. Option $22.4\text{ dm}^3$ multiplies by 2 instead of dividing. Option $2.8\text{ dm}^3$ divides by 4, which is right for oxygen.
""", Q(F("0.5") / 2 * F("22.4"), "dm^3"), [Q(F("11.2"), "dm^3"), Q(F("22.4"), "dm^3"), Q(F("2.8"), "dm^3")])

calc("hard", L, "0.65 g of a metal M is deposited by **1,930 C**. The relative atomic mass of M is 65. What is the charge on the ion of M? (1 F = 96,500 C)",
     "+2", ["+1", "+3", "+4"], "C", r"""
Moles of M $= \dfrac{0.65}{65} = 0.01$

Moles of electrons $= \dfrac{1{,}930}{96{,}500} = 0.02$

Each ion takes $\dfrac{0.02}{0.01} = 2$ electrons, so its charge is **+2**.

Option +1 would need only 965 C. Option +3 would need 2,895 C. Option +4 would need 3,860 C.
""", f"+{F(1930, FC) / (F('0.65') / 65)}", ["+1", "+3", "+4"])

calc("hard", U, "How long must a current of **2 A** flow to plate a spoon with 2.16 g of silver? (Ag = 108, 1 F = 96,500 C)",
     "965 s", ["1,930 s", "482.5 s", "3,860 s"], "D", r"""
Moles of silver $= \dfrac{2.16}{108} = 0.02$

$Q = 0.02 \times 96{,}500 = 1{,}930$ C

$t = \dfrac{Q}{I} = \dfrac{1{,}930}{2} = 965$ s (about 16 minutes)

Option 1,930 s is the charge, not divided by the current. Option 482.5 s divides by 2 twice. Option 3,860 s multiplies by the current.
""", Q(F("0.02") * FC / 2, "s"), [Q(1930, "s"), Q(F("482.5"), "s"), Q(3860, "s")])

idea("hard", E, "In the electrolysis of dilute tetraoxosulphate (VI) acid, the solution slowly becomes **more concentrated**. Why?",
     "Water is used up, but the acid is not", ["More acid is made at the anode", "The acid is discharged at the cathode", "The electrodes dissolve in the acid"], "A", r"""
The hydrogen and oxygen come from the **water**: [[2H2O -> 2H2 + O2]]. The same amount of acid is then left in less water.

Option More acid is made at the anode is wrong because the total amount of acid does not change. Option The acid is discharged at the cathode would make the solution weaker. Option The electrodes dissolve in the acid is wrong because platinum does not react.
""", "Page 402")

idea("hard", E, "Brine is electrolysed with carbon electrodes, and **red litmus** is added to the solution near the cathode. What is seen, and why?",
     "It turns blue, because hydroxide ions are left behind", ["It stays red, because hydrogen ions are left behind", "It turns blue, because sodium metal floats on the solution", "It is bleached, because chlorine forms at the cathode"], "B", r"""
Hydrogen ions are discharged at the cathode. The **hydroxide** ions stay with the sodium ions, so sodium hydroxide solution is formed.

Option It stays red, because hydrogen ions are left behind is wrong because these are the ions that are removed. Option It turns blue, because sodium metal floats on the solution is wrong because sodium ions are not discharged at a carbon cathode. Option It is bleached, because chlorine forms at the cathode is wrong because chlorine forms at the anode.
""", "Page 403")

paper.write(sys.argv[1])
