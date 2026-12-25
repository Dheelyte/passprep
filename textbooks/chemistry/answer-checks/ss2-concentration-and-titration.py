r"""SS2 Concentration of solutions and acid-base titration questions (Essential Chemistry, Chapter 14, pages 247-257).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss2-concentration-and-titration.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Mole Concept and Stoichiometry")
calc, idea = paper.calc, paper.idea
C, T = "Concentration of solutions", "Acids, Bases and Salts / Acid-base titration"
g, cc, m, gd = lambda v: Q(v, "g"), lambda v: Q(v, "cm^3"), lambda v: Q(v, "mol/dm^3"), lambda v: Q(v, "g/dm^3")

# ======================= EASY =======================
calc("easy", C, "2 moles of sodium chloride is dissolved in water to make 4 $\\text{dm}^3$ of solution. What is its **concentration**?",
     r"$0.5\text{ mol/dm}^3$", [r"$2\text{ mol/dm}^3$", r"$8\text{ mol/dm}^3$", r"$6\text{ mol/dm}^3$"], "A", r"""
Concentration $= \dfrac{\text{moles}}{\text{volume in dm}^3} = \dfrac{2}{4} = 0.5\text{ mol/dm}^3$

Option $2\text{ mol/dm}^3$ divides the volume by the moles. Option $8\text{ mol/dm}^3$ multiplies the two numbers. Option $6\text{ mol/dm}^3$ adds them.
""", m(F(1, 2)), [m(2), m(8), m(6)])

idea("easy", C, "What is a **standard solution**?",
     "One whose concentration is known", ["One that is saturated", "One that contains an indicator", "One that has a pH of 7"], "B", r"""
The exact **concentration** of a standard solution is known, so it can be used to find the concentration of another solution.

Option One that is saturated can't dissolve any more solute at that temperature. Option One that contains an indicator has a dye that shows its pH. Option One that has a pH of 7 is neutral.
""", "Page 248")

idea("easy", T, "In a titration, which piece of apparatus lets the acid run out **drop by drop** and shows the volume used?",
     "Burette", ["Pipette", "Measuring cylinder", "Beaker"], "C", r"""
A **burette** has a tap and a scale, usually marked every 0.1 $\text{cm}^3$.

Option Pipette delivers one fixed volume, usually of the alkali. Option Measuring cylinder is not exact enough and has no tap. Option Beaker has only rough marks.
""", "Pages 249-250")

idea("easy", T, "What is the purpose of an **indicator** in an acid-base titration?",
     "To show the end point by changing colour", ["To make the reaction faster", "To keep the solution cool", "To make the salt insoluble"], "D", r"""
At the **end point**, the acid has just neutralised the alkali, and the indicator changes colour.

Option To make the reaction faster is wrong because neutralisation is already very fast. Option To keep the solution cool is wrong because a few drops can't do this. Option To make the salt insoluble is wrong because the salt stays in solution.
""", "Page 247")

calc("easy", C, "What is the concentration, in $\\text{g/dm}^3$, of a 0.1 $\\text{mol/dm}^3$ solution of sodium hydroxide? (H = 1, O = 16, Na = 23)",
     r"$4\text{ g/dm}^3$", [r"$40\text{ g/dm}^3$", r"$0.1\text{ g/dm}^3$", r"$400\text{ g/dm}^3$"], "A", r"""
Concentration in $\text{g/dm}^3$ = concentration in $\text{mol/dm}^3$ × molar mass

$0.1 \times 40 = 4\text{ g/dm}^3$

Option $40\text{ g/dm}^3$ is for a 1 $\text{mol/dm}^3$ solution. Option $0.1\text{ g/dm}^3$ leaves out the molar mass. Option $400\text{ g/dm}^3$ divides by 0.1 instead of multiplying.
""", gd(F("0.1") * Mr("NaOH")), [gd(40), gd(F("0.1")), gd(400)])

calc("easy", C, "How many moles of [[HCl]] are in 200 $\\text{cm}^3$ of a 0.5 $\\text{mol/dm}^3$ solution?",
     "0.1 mol", ["100 mol", "2.5 mol", "0.4 mol"], "B", r"""
$200\text{ cm}^3 = 0.2\text{ dm}^3$

Moles $= 0.5 \times 0.2 = 0.1$

Option 100 mol uses 200 $\text{cm}^3$ without changing it to $\text{dm}^3$. Option 2.5 mol divides 0.5 by 0.2. Option 0.4 mol divides 0.2 by 0.5.
""", Q(F("0.1"), "mol"), [Q(100, "mol"), Q(F("2.5"), "mol"), Q(F("0.4"), "mol")])

calc("easy", T, "A student's burette reads 1.20 $\\text{cm}^3$ at the start and 25.70 $\\text{cm}^3$ at the end. What volume of acid was **used**?",
     r"$24.50\text{ cm}^3$", [r"$25.70\text{ cm}^3$", r"$26.90\text{ cm}^3$", r"$13.45\text{ cm}^3$"], "C", r"""
Volume used $= 25.70 - 1.20 = 24.50\text{ cm}^3$

Option $25.70\text{ cm}^3$ is the final reading and forgets the initial one. Option $26.90\text{ cm}^3$ adds the two readings. Option $13.45\text{ cm}^3$ is their average.
""", cc(F("24.5")), [cc(F("25.7")), cc(F("26.9")), cc(F("13.45"))])

idea("easy", T, "During a titration, the conical flask is placed on a **white tile**. Why?",
     "To make the colour change easier to see", ["To keep the solution warm", "To stop the acid from splashing", "To measure the volume"], "D", r"""
The indicator changes colour suddenly at the end point. Against a **white** background, the change is clear.

Option To keep the solution warm is wrong because a tile gives no heat. Option To stop the acid from splashing is wrong because a flat tile can't do this. Option To measure the volume is the job of the burette and the pipette.
""", "Page 249")

# ======================= MEDIUM =======================
calc("medium", T, "25.0 $\\text{cm}^3$ of sodium hydroxide is neutralised by 20.0 $\\text{cm}^3$ of 0.10 $\\text{mol/dm}^3$ hydrochloric acid. What is the concentration of the alkali?\n\n[[NaOH + HCl -> NaCl + H2O]]",
     r"$0.080\text{ mol/dm}^3$", [r"$0.125\text{ mol/dm}^3$", r"$0.160\text{ mol/dm}^3$", r"$0.040\text{ mol/dm}^3$"], "A", r"""
$\dfrac{C_A V_A}{C_B V_B} = \dfrac{1}{1}$

$C_B = \dfrac{0.10 \times 20.0}{25.0} = 0.080\text{ mol/dm}^3$

Option $0.125\text{ mol/dm}^3$ has the two volumes the wrong way round. Option $0.160\text{ mol/dm}^3$ uses a mole ratio of 1 : 2. Option $0.040\text{ mol/dm}^3$ uses a mole ratio of 2 : 1.
""", m(F("0.1") * 20 / 25), [m(F("0.125")), m(F("0.16")), m(F("0.04"))])

calc("medium", T, "What volume of 0.10 $\\text{mol/dm}^3$ **tetraoxosulphate (VI) acid** neutralises 25.0 $\\text{cm}^3$ of 0.20 $\\text{mol/dm}^3$ potassium hydroxide?\n\n[[H2SO4 + 2KOH -> K2SO4 + 2H2O]]",
     r"$25.0\text{ cm}^3$", [r"$50.0\text{ cm}^3$", r"$12.5\text{ cm}^3$", r"$100.0\text{ cm}^3$"], "B", r"""
Moles of [[KOH]] $= \dfrac{25.0 \times 0.20}{1000} = 0.005$

Moles of acid $= \dfrac{0.005}{2} = 0.0025$

Volume $= \dfrac{0.0025}{0.10} \times 1000 = 25.0\text{ cm}^3$

Option $50.0\text{ cm}^3$ uses a mole ratio of 1 : 1. Option $12.5\text{ cm}^3$ halves the volume once too often. Option $100.0\text{ cm}^3$ doubles the moles of acid instead of halving them.
""", cc(25 * F("0.2") / 2 / F("0.1")), [cc(50), cc(F("12.5")), cc(100)])

calc("medium", C, "What mass of anhydrous sodium trioxocarbonate (IV), [[Na2CO3]], is needed to make 250 $\\text{cm}^3$ of a 0.1 $\\text{mol/dm}^3$ solution? (C = 12, O = 16, Na = 23)",
     "2.65 g", ["10.6 g", "26.5 g", "2.08 g"], "C", r"""
Moles needed $= 0.1 \times 0.25 = 0.025$

Mass $= 0.025 \times 106 = 2.65$ g

Option 10.6 g is the mass for a whole 1 $\text{dm}^3$. Option 26.5 g leaves out the 0.1. Option 2.08 g uses 83, with only one sodium in the formula.
""", g(F("0.025") * Mr("Na2CO3")), [g(F("10.6")), g(F("26.5")), g(F("0.025") * 83)], rounded=True)

calc("medium", C, "What volume of **water** must be added to 100 $\\text{cm}^3$ of 2 $\\text{mol/dm}^3$ hydrochloric acid to make it 0.5 $\\text{mol/dm}^3$?",
     r"$300\text{ cm}^3$", [r"$400\text{ cm}^3$", r"$25\text{ cm}^3$", r"$200\text{ cm}^3$"], "D", r"""
$C_1V_1 = C_2V_2$, so $V_2 = \dfrac{2 \times 100}{0.5} = 400\text{ cm}^3$

Water to add $= 400 - 100 = 300\text{ cm}^3$

Option $400\text{ cm}^3$ is the **total** volume after dilution. Option $25\text{ cm}^3$ divides by 4 instead of multiplying. Option $200\text{ cm}^3$ is $2 \times 100$ and leaves out the 0.5.
""", cc(400 - 100), [cc(400), cc(25), cc(200)])

idea("medium", T, "Before a titration, the **burette** is rinsed with the acid that will be put in it. Why not rinse it with water only?",
     "Water left inside would make the acid more dilute", ["Water would react with the acid to form a salt", "Water would change the colour of the indicator", "Water would crack the glass"], "A", r"""
Drops of water left in the burette mix with the acid and **lower its concentration**. The volume used would then be too large.

Option Water would react with the acid to form a salt is wrong because water only dilutes it. Option Water would change the colour of the indicator is wrong because the indicator is in the conical flask. Option Water would crack the glass is wrong because water does not harm glass.
""", "Page 249")

idea("medium", T, "Why is the **conical flask** rinsed with distilled water only, and **not** with the solution it will hold?",
     "Extra solution left in the flask would add to the number of moles", ["Distilled water makes the reaction faster", "The solution would react with the glass", "The flask must be completely dry"], "B", r"""
The pipette puts an exact number of moles into the flask. Any solution left from rinsing would **add** more. Distilled water does no harm, because it does not change the number of moles.

Option Distilled water makes the reaction faster is wrong because dilution does not speed up a reaction. Option The solution would react with the glass is wrong because dilute alkalis do not harm glass in a short time. Option The flask must be completely dry is wrong because water inside it does not matter.
""", "Page 249")

calc("medium", T, "Four titration readings are 24.90, 24.20, 24.10 and 24.30 $\\text{cm}^3$. The first was a **rough** trial. What average volume should be used?",
     r"$24.20\text{ cm}^3$", [r"$24.38\text{ cm}^3$", r"$24.40\text{ cm}^3$", r"$24.50\text{ cm}^3$"], "C", r"""
Leave out the rough value and average the three that agree:

$\dfrac{24.20 + 24.10 + 24.30}{3} = 24.20\text{ cm}^3$

Option $24.38\text{ cm}^3$ is the average of all four readings. Option $24.40\text{ cm}^3$ averages the first three readings. Option $24.50\text{ cm}^3$ averages the largest and the smallest.
""", cc(F("72.6") / 3), [cc(F("97.5") / 4), cc(F("73.2") / 3), cc(F("24.5"))], rounded=True)

calc("medium", C, "A solution contains 9.8 g of [[H2SO4]] in 500 $\\text{cm}^3$. What is its concentration in $\\text{mol/dm}^3$? (H = 1, O = 16, S = 32)",
     r"$0.2\text{ mol/dm}^3$", [r"$0.1\text{ mol/dm}^3$", r"$0.05\text{ mol/dm}^3$", r"$19.6\text{ mol/dm}^3$"], "D", r"""
Moles $= \dfrac{9.8}{98} = 0.1$

Concentration $= \dfrac{0.1}{0.5} = 0.2\text{ mol/dm}^3$

Option $0.1\text{ mol/dm}^3$ is the number of moles and leaves out the volume. Option $0.05\text{ mol/dm}^3$ multiplies by 0.5 instead of dividing. Option $19.6\text{ mol/dm}^3$ is the concentration in $\text{g/dm}^3$.
""", m(F("9.8") / Mr("H2SO4") / F("0.5")), [m(F("0.1")), m(F("0.05")), m(F("19.6"))])

idea("medium", T, "Which indicator is suitable for titrating dilute **hydrochloric acid** with **sodium trioxocarbonate (IV)** solution, to form sodium chloride, water and carbon (IV) oxide?",
     "Methyl orange", ["Phenolphthalein", "Starch", "Lime water"], "A", r"""
This is a strong acid with a weakly alkaline salt, so the end point is at a pH **below 7**. Methyl orange changes colour in this range.

Option Phenolphthalein changes colour too early, when only half of the acid has been added. Option Starch is used with iodine. Option Lime water is the test for carbon (IV) oxide, not an acid-base indicator.
""", "Page 247")

calc("medium", T, "0.02 mole of a certain acid needs exactly 0.04 mole of sodium hydroxide to neutralise it. How many moles of **replaceable hydrogen** are in one mole of the acid (its basicity)?",
     "2", ["1", "0.5", "4"], "B", r"""
Each mole of [[OH^-]] needs one mole of [[H^+]]:

$\dfrac{0.04}{0.02} = 2$

The acid is dibasic, like [[H2SO4]].

Option 1 would need equal numbers of moles. Option 0.5 divides the moles of acid by the moles of alkali. Option 4 comes from reading 0.04 without the 0.02.
""", F("0.04") / F("0.02"), [F(1), F(1, 2), F(4)])

calc("medium", C, "What is the concentration of **chloride ions** in 0.3 $\\text{mol/dm}^3$ calcium chloride, [[CaCl2]]?",
     r"$0.6\text{ mol/dm}^3$", [r"$0.3\text{ mol/dm}^3$", r"$0.15\text{ mol/dm}^3$", r"$0.9\text{ mol/dm}^3$"], "C", r"""
[[CaCl2 -> Ca^2+ + 2Cl^-]]

Each mole gives 2 moles of chloride ions: $2 \times 0.3 = 0.6\text{ mol/dm}^3$

Option $0.3\text{ mol/dm}^3$ is the concentration of the calcium ions. Option $0.15\text{ mol/dm}^3$ halves the value instead of doubling it. Option $0.9\text{ mol/dm}^3$ is the total concentration of all the ions.
""", m(F("0.6")), [m(F("0.3")), m(F("0.15")), m(F("0.9"))])

# ======================= HARD =======================
calc("hard", T, "7.15 g of washing soda, $\\mathrm{Na_2CO_3 \\cdot xH_2O}$, is dissolved to make 250 $\\text{cm}^3$ of solution. 25.0 $\\text{cm}^3$ of this needs 25.0 $\\text{cm}^3$ of 0.20 $\\text{mol/dm}^3$ [[HCl]]. What is **x**? (H = 1, C = 12, O = 16, Na = 23)\n\n[[Na2CO3 + 2HCl -> 2NaCl + H2O + CO2]]",
     "10", ["5", "2", "7"], "D", r"""
Moles of [[HCl]] $= \dfrac{25.0 \times 0.20}{1000} = 0.005$, so moles of [[Na2CO3]] in 25 $\text{cm}^3$ $= 0.0025$

In 250 $\text{cm}^3$: 0.025 mole

Molar mass $= \dfrac{7.15}{0.025} = 286$

$106 + 18x = 286$, so $x = 10$

Option 5 halves the number of water molecules. Option 2 uses a mole ratio of 1 : 1, which gives a molar mass of 143. Option 7 is the number in Epsom salt.
""", (F("7.15") / F("0.025") - Mr("Na2CO3")) / 18, [F(5), F(round((143 - 106) / 18)), F(7)])

calc("hard", T, "2.0 g of **impure** sodium hydroxide is dissolved in water to make 250 $\\text{cm}^3$ of solution. 25.0 $\\text{cm}^3$ of this needs 22.5 $\\text{cm}^3$ of 0.20 $\\text{mol/dm}^3$ [[HCl]]. What is the percentage purity? (H = 1, O = 16, Na = 23)",
     r"$90\%$", [r"$9\%$", r"$45\%$", r"$10\%$"], "A", r"""
Moles of [[HCl]] $= \dfrac{22.5 \times 0.20}{1000} = 0.0045$, the same as the moles of [[NaOH]] in 25 $\text{cm}^3$

In 250 $\text{cm}^3$: 0.045 mole, or $0.045 \times 40 = 1.8$ g

Purity $= \dfrac{1.8}{2.0} \times 100\% = 90\%$

Option $9\%$ forgets that only a tenth of the solution was titrated. Option $45\%$ uses a mole ratio of 1 : 2. Option $10\%$ is the percentage of impurity.
""", Q(F("22.5") * F("0.2") / 1000 * 10 * 40 / 2 * 100, "%"), [Q(9, "%"), Q(45, "%"), Q(10, "%")])

calc("hard", T, "20.0 $\\text{cm}^3$ of 0.05 $\\text{mol/dm}^3$ solution of an acid H$_n$A needs 30.0 $\\text{cm}^3$ of 0.10 $\\text{mol/dm}^3$ sodium hydroxide for complete neutralisation. What is **n**?",
     "3", ["1", "2", "1.5"], "B", r"""
Moles of acid $= \dfrac{20.0 \times 0.05}{1000} = 0.001$

Moles of alkali $= \dfrac{30.0 \times 0.10}{1000} = 0.003$

$n = \dfrac{0.003}{0.001} = 3$

Option 1 takes every acid to have one hydrogen that can be replaced. Option 2 divides the concentrations, 0.10 by 0.05, and leaves out the volumes. Option 1.5 divides the volumes, 30 by 20, and leaves out the concentrations.
""", F(30) * F("0.1") / (20 * F("0.05")), [F(1), F(2), F(3, 2)])

calc("hard", C, "300 $\\text{cm}^3$ of 0.1 $\\text{mol/dm}^3$ [[NaCl]] is mixed with 200 $\\text{cm}^3$ of 0.6 $\\text{mol/dm}^3$ [[NaCl]]. What is the concentration of the mixture?",
     r"$0.3\text{ mol/dm}^3$", [r"$0.35\text{ mol/dm}^3$", r"$0.7\text{ mol/dm}^3$", r"$0.15\text{ mol/dm}^3$"], "C", r"""
Total moles $= (0.3 \times 0.1) + (0.2 \times 0.6) = 0.03 + 0.12 = 0.15$

Total volume $= 0.5\text{ dm}^3$

Concentration $= \dfrac{0.15}{0.5} = 0.3\text{ mol/dm}^3$

Option $0.35\text{ mol/dm}^3$ averages the two concentrations, which works only for equal volumes. Option $0.7\text{ mol/dm}^3$ adds the concentrations. Option $0.15\text{ mol/dm}^3$ is the number of moles, not divided by the volume.
""", m(F("0.15") / F("0.5")), [m(F("0.35")), m(F("0.7")), m(F("0.15"))])

calc("hard", T, "1.0 g of chalk is added to 50.0 $\\text{cm}^3$ of 0.50 $\\text{mol/dm}^3$ [[HCl]]. The acid that is **left** needs 10.0 $\\text{cm}^3$ of 1.0 $\\text{mol/dm}^3$ [[NaOH]]. What is the percentage of [[CaCO3]] in the chalk? (C = 12, O = 16, Ca = 40)\n\n[[CaCO3 + 2HCl -> CaCl2 + H2O + CO2]]",
     r"$75\%$", [r"$50\%$", r"$25\%$", r"$15\%$"], "D", r"""
Moles of [[HCl]] at the start $= 0.050 \times 0.50 = 0.025$

Moles left $= 0.010 \times 1.0 = 0.010$

Moles used by the chalk $= 0.015$, so moles of [[CaCO3]] $= 0.0075$ and its mass is $0.0075 \times 100 = 0.75$ g, which is $75\%$ of 1.0 g.

Option $50\%$ works out the [[CaCO3]] from the acid that was **left**. Option $25\%$ is the percentage of impurity. Option $15\%$ comes from the 0.015 mole of acid, with a slip in the powers of ten.
""", Q((F("0.025") - F("0.01")) / 2 * 100 / 1 * 100, "%"), [Q(50, "%"), Q(25, "%"), Q(15, "%")])

calc("hard", C, "A bottle of concentrated hydrochloric acid has a density of 1.18 $\\text{g/cm}^3$ and is 36.5% [[HCl]] by mass. What is its concentration in $\\text{mol/dm}^3$? (H = 1, Cl = 35.5)",
     r"$11.8\text{ mol/dm}^3$", [r"$32.3\text{ mol/dm}^3$", r"$10.0\text{ mol/dm}^3$", r"$8.5\text{ mol/dm}^3$"], "A", r"""
Mass of 1 $\text{dm}^3 = 1{,}000 \times 1.18 = 1{,}180$ g

Mass of [[HCl]] in it $= 0.365 \times 1{,}180 = 430.7$ g

Moles $= \dfrac{430.7}{36.5} = 11.8$

Option $32.3\text{ mol/dm}^3$ takes the whole 1,180 g to be [[HCl]]. Option $10.0\text{ mol/dm}^3$ takes the density as 1 $\text{g/cm}^3$. Option $8.5\text{ mol/dm}^3$ divides by the density instead of multiplying.
""", m(1180 * F("0.365") / Mr("HCl")), [m(1180 / F("36.5")), m(10), m(10 / F("1.18"))], rounded=True)

idea("hard", T, "During a titration, a student leaves the **funnel** in the top of the burette. A few drops of acid fall from it while the acid is being run out. What is the effect on the result?",
     "The volume of acid recorded is too small", ["The volume of acid recorded is too large", "The acid becomes more dilute", "There is no effect"], "B", r"""
The extra drops **raise** the level in the burette during the titration, so the final reading is lower than it should be. More acid ran out than the readings show.

Option The volume of acid recorded is too large is the opposite of what happens. Option The acid becomes more dilute is wrong because the drops are the same acid. Option There is no effect is wrong because the final reading changes.
""", "Page 249")

paper.write(sys.argv[1])
