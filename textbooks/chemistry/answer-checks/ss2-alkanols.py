r"""SS2 Alkanols questions (Essential Chemistry, Chapter 26, pages 455-461).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss2-alkanols.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Organic Functional Groups")
calc, idea = paper.calc, paper.idea
A = "Alkanols"

# ======================= EASY =======================
idea("easy", A, "Which **functional group** do all alkanols contain?",
     r"$\mathrm{-OH}$", [r"$\mathrm{-COOH}$", r"$\mathrm{-CHO}$", r"$\mathrm{-NH_2}$"], "A", r"""
The **hydroxyl** group, $\mathrm{-OH}$, gives alkanols their properties.

Option $\mathrm{-COOH}$ is found in alkanoic acids. Option $\mathrm{-CHO}$ is found in alkanals. Option $\mathrm{-NH_2}$ is found in amines.
""", "Page 455")

idea("easy", A, "Which alkanol is found in **palm wine** and beer?",
     "Ethanol", ["Methanol", "Propan-1-ol", "Butan-1-ol"], "B", r"""
Yeast changes the sugar in palm juice into **ethanol**.

Option Methanol is very poisonous and can cause blindness. Option Propan-1-ol is used as a solvent. Option Butan-1-ol is also used as a solvent, not as a drink.
""", "Pages 455-458")

idea("easy", A, "What is the process in which **yeast** changes sugar into ethanol called?",
     "Fermentation", ["Distillation", "Polymerisation", "Neutralisation"], "C", r"""
[[C6H12O6 -> 2C2H5OH + 2CO2]]

Enzymes in the yeast speed up this **fermentation**.

Option Distillation is used later to separate the ethanol. Option Polymerisation is the joining of small molecules into large ones. Option Neutralisation is the reaction of an acid with a base.
""", "Page 458")

idea("easy", A, "What is the formula of **methanol**?",
     "[[CH3OH]]", ["[[C2H5OH]]", "[[CH4]]", "[[HCOOH]]"], "D", r"""
Methanol is the first alkanol. It has **one** carbon atom and one $\mathrm{-OH}$ group.

Option [[C2H5OH]] is ethanol. Option [[CH4]] is methane. Option [[HCOOH]] is methanoic acid.
""", "Page 456")

idea("easy", A, "Which gas is given off when sugar **ferments**?",
     "Carbon (IV) oxide", ["Oxygen", "Hydrogen", "Nitrogen"], "A", r"""
The bubbles in fresh palm wine are **carbon (IV) oxide**. The same gas makes bread dough rise.

Option Oxygen is not produced, and fermentation works best without air. Option Hydrogen is not formed from sugar by yeast. Option Nitrogen is wrong because sugar contains no nitrogen.
""", "Page 458")

idea("easy", A, "Which of these is a **use** of ethanol?",
     "As a solvent for perfumes", ["As a fertiliser", "For making cement", "For galvanising iron"], "B", r"""
Ethanol dissolves many substances that water does not, and it **evaporates** quickly from the skin.

Option As a fertiliser is wrong because it contains no nitrogen, phosphorus or potassium. Option For making cement uses limestone and clay. Option For galvanising iron uses zinc.
""", "Pages 460-461")

idea("easy", A, "Which process is used to get purer **ethanol** from a fermented mixture?",
     "Fractional distillation", ["Filtration", "Evaporation to dryness", "Sieving"], "C", r"""
Ethanol boils at **78 °C** and water at 100 °C, so ethanol comes off first.

Option Filtration removes the yeast, but not the water. Option Evaporation to dryness would lose the ethanol. Option Sieving separates solid pieces of different sizes.
""", "Page 458")

idea("easy", A, "What is seen when ethanol **burns** in plenty of air?",
     "A pale blue flame", ["A yellow, smoky flame", "A green flame", "Dense white smoke"], "D", r"""
Ethanol burns cleanly, with a **pale blue** flame, to give carbon (IV) oxide and water.

Option A yellow, smoky flame is seen with compounds that are rich in carbon, such as benzene. Option A green flame is seen with copper compounds. Option Dense white smoke is not formed when ethanol burns.
""", "Page 459")

# ======================= MEDIUM =======================
idea("medium", A, "What is the **general formula** of the alkanols with one $\\mathrm{-OH}$ group?",
     r"$\mathrm{C}_n\mathrm{H}_{2n+1}\mathrm{OH}$", [r"$\mathrm{C}_n\mathrm{H}_{2n+2}\mathrm{OH}$", r"$\mathrm{C}_n\mathrm{H}_{2n}\mathrm{OH}$", r"$\mathrm{C}_n\mathrm{H}_{2n+1}\mathrm{COOH}$"], "A", r"""
One hydrogen atom of an alkane, $\mathrm{C}_n\mathrm{H}_{2n+2}$, is **replaced** by $\mathrm{-OH}$. That leaves $2n + 1$ hydrogen atoms on the carbon chain.

Option $\mathrm{C}_n\mathrm{H}_{2n+2}\mathrm{OH}$ forgets to take away the hydrogen atom. Option $\mathrm{C}_n\mathrm{H}_{2n}\mathrm{OH}$ takes away one too many. Option $\mathrm{C}_n\mathrm{H}_{2n+1}\mathrm{COOH}$ is for the alkanoic acids.
""", "Page 455")

idea("medium", A, "Why does **ethanol** mix with water, although ethane does not dissolve in it?",
     "Its $\\mathrm{-OH}$ group forms hydrogen bonds with water", ["It forms ions in water", "It is less dense than water", "It has a lower boiling point than ethane"], "B", r"""
The $\mathrm{-OH}$ group is polar, so ethanol and water molecules attract each other by **hydrogen bonds**.

Option It forms ions in water is wrong because ethanol is a neutral covalent compound. Option It is less dense than water is true, but kerosene is also less dense and does not mix. Option It has a lower boiling point than ethane is wrong because its boiling point is much higher.
""", "Page 459")

idea("medium", A, "A small piece of **sodium** is added to ethanol. Which gas is given off?\n\n[[2C2H5OH + 2Na -> 2C2H5ONa + H2]]",
     "Hydrogen", ["Oxygen", "Ethene", "Carbon (IV) oxide"], "C", r"""
Sodium takes the place of the hydrogen atom in the **$\mathrm{-OH}$** group. The reaction is slower than with water.

Option Oxygen stays in the sodium ethoxide. Option Ethene is formed when ethanol loses water. Option Carbon (IV) oxide is formed when ethanol burns.
""", "Page 459")

idea("medium", A, "Palm wine left open for some days tastes **sour**. What has happened to the ethanol?",
     "It has been oxidised to ethanoic acid", ["It has been reduced to ethane", "It has been changed back into sugar", "It has formed ethene"], "D", r"""
Bacteria use oxygen from the air to change ethanol into **ethanoic acid**, which is the sour substance in vinegar.

Option It has been reduced to ethane is wrong because adding oxygen is oxidation, and ethane is not sour. Option It has been changed back into sugar is wrong because sugar is sweet. Option It has formed ethene is wrong because this needs hot concentrated acid.
""", "Pages 460 and 464")

idea("medium", A, "Which of these is a **secondary** alkanol?",
     "[[CH3CH(OH)CH3]]", ["[[CH3CH2CH2OH]]", "[[CH3OH]]", "[[(CH3)3COH]]"], "A", r"""
In a secondary alkanol, the carbon atom with the $\mathrm{-OH}$ group is joined to **two** other carbon atoms. This is propan-2-ol.

Option [[CH3CH2CH2OH]] is primary, because that carbon atom is joined to only one other. Option [[CH3OH]] is joined to no other carbon atom, and it is also classed as primary. Option [[(CH3)3COH]] is tertiary, because that carbon atom is joined to three others.
""", "Pages 456-457")

idea("medium", A, "What is formed when ethanol is warmed with **ethanoic acid** and a little concentrated tetraoxosulphate (VI) acid?",
     "A sweet-smelling ester", ["A soap", "An alkane", "A plastic"], "B", r"""
This is **esterification**. The product is ethyl ethanoate:

[[CH3COOH + C2H5OH <=> CH3COOC2H5 + H2O]]

Option A soap is made from a fat and an alkali. Option An alkane is not formed from an alkanol and an acid. Option A plastic is made of very large molecules.
""", "Page 460")

calc("medium", A, "[[C6H12O6 -> 2C2H5OH + 2CO2]]\n\nWhat mass of **ethanol** can be made from 90 g of glucose, if all of it ferments? (H = 1, C = 12, O = 16)",
     "46 g", ["23 g", "92 g", "44 g"], "C", r"""
Moles of glucose $= \dfrac{90}{180} = 0.5$

Moles of ethanol $= 2 \times 0.5 = 1.0$

Mass $= 1.0 \times 46 = 46$ g

Option 23 g uses a ratio of 1 : 1. Option 92 g is the mass from 1 mole of glucose. Option 44 g is the mass of carbon (IV) oxide.
""", Q(F(90) / Mr("C6H12O6") * 2 * Mr("C2H5OH"), "g"), [Q(23, "g"), Q(92, "g"), Q(44, "g")])

idea("medium", A, "How is most **industrial** ethanol made from ethene?",
     "By adding steam with an acid catalyst", ["By adding hydrogen with a nickel catalyst", "By burning it in oxygen", "By adding chlorine"], "D", r"""
Water **adds** across the double bond:

[[C2H4(g) + H2O(g) -> C2H5OH(g)]]

Option By adding hydrogen with a nickel catalyst gives ethane. Option By burning it in oxygen gives carbon (IV) oxide and water. Option By adding chlorine gives 1,2-dichloroethane.
""", "Page 457")

idea("medium", A, "Butan-1-ol boils at 118 °C, but **pentane**, with nearly the same relative molecular mass, boils at 36 °C. Why?",
     "Butan-1-ol molecules are held together by hydrogen bonds", ["Butan-1-ol is an ionic compound", "Pentane has stronger covalent bonds", "Pentane has more carbon atoms"], "A", r"""
The $\mathrm{-OH}$ groups attract one another by **hydrogen bonds**, so more energy is needed to separate the molecules.

Option Butan-1-ol is an ionic compound is wrong because it is covalent. Option Pentane has stronger covalent bonds is wrong because covalent bonds do not break in boiling. Option Pentane has more carbon atoms is true, but this would make its boiling point higher, not lower.
""", "Page 459")

idea("medium", A, "How many $\\mathrm{-OH}$ groups are in one molecule of **propane-1,2,3-triol** (glycerol)?",
     "3", ["1", "2", "6"], "B", r"""
**Tri**ol means three $\mathrm{-OH}$ groups, one on each carbon atom: [[CH2(OH)CH(OH)CH2OH]].

Option 1 is the number in propan-1-ol. Option 2 is the number in ethane-1,2-diol. Option 6 adds the three position numbers.
""", "Page 456")

idea("medium", A, "Which list shows alkanols in order of **decreasing** solubility in water?",
     "Ethanol, pentan-1-ol, octan-1-ol", ["Octan-1-ol, pentan-1-ol, ethanol", "Pentan-1-ol, ethanol, octan-1-ol", "Octan-1-ol, ethanol, pentan-1-ol"], "C", r"""
The $\mathrm{-OH}$ group likes water, but the carbon chain does not. The **longer** the chain, the less soluble the alkanol.

Option Octan-1-ol, pentan-1-ol, ethanol is the order of increasing solubility. Option Pentan-1-ol, ethanol, octan-1-ol puts pentan-1-ol before ethanol, which mixes with water completely. Option Octan-1-ol, ethanol, pentan-1-ol starts with the least soluble.
""", "Page 459")

# ======================= HARD =======================
idea("hard", A, "Ethanol is warmed with **acidified potassium heptaoxodichromate (VI)**. What colour change is seen, and what happens to the ethanol?",
     "Orange to green, and the ethanol is oxidised", ["Green to orange, and the ethanol is oxidised", "Orange to green, and the ethanol is reduced", "Purple to colourless, and the ethanol is reduced"], "D", r"""
The ethanol is oxidised first to ethanal and then to **ethanoic acid**. The orange chromium (VI) is reduced to green chromium (III).

Option Green to orange, and the ethanol is oxidised has the colours the wrong way round. Option Orange to green, and the ethanol is reduced has the right colours, but ethanol gains oxygen. Option Purple to colourless, and the ethanol is reduced uses the colours of potassium tetraoxomanganate (VII).
""", "Page 460")

idea("hard", A, "Three alkanols are warmed with an acidified oxidising agent. X gives an alkanoic acid, Y gives an alkanone and Z does **not** react. What types of alkanol are they?",
     "X is primary, Y is secondary, Z is tertiary", ["X is tertiary, Y is secondary, Z is primary", "X is secondary, Y is primary, Z is tertiary", "X is primary, Y is tertiary, Z is secondary"], "A", r"""
- **Primary** alkanols are oxidised to alkanals and then to alkanoic acids.
- **Secondary** alkanols are oxidised to alkanones.
- **Tertiary** alkanols are not easily oxidised.

Option X is tertiary, Y is secondary, Z is primary has the first and last the wrong way round. Option X is secondary, Y is primary, Z is tertiary has the first two the wrong way round. Option X is primary, Y is tertiary, Z is secondary has the last two the wrong way round.
""", "Page 460")

calc("hard", A, "[[C2H5OH + 3O2 -> 2CO2 + 3H2O]]\n\nWhat volume of **carbon (IV) oxide**, at s.t.p., is formed when 11.5 g of ethanol burns completely? (H = 1, C = 12, O = 16; molar volume at s.t.p. = 22.4 $\\text{dm}^3$)",
     r"$11.2\text{ dm}^3$", [r"$5.6\text{ dm}^3$", r"$16.8\text{ dm}^3$", r"$22.4\text{ dm}^3$"], "B", r"""
Moles of ethanol $= \dfrac{11.5}{46} = 0.25$

Moles of [[CO2]] $= 2 \times 0.25 = 0.5$

Volume $= 0.5 \times 22.4 = 11.2\text{ dm}^3$

Option $5.6\text{ dm}^3$ uses a ratio of 1 : 1. Option $16.8\text{ dm}^3$ is the volume of oxygen used. Option $22.4\text{ dm}^3$ is the volume of 1 mole.
""", Q(F("11.5") / Mr("C2H5OH") * 2 * F("22.4"), "dm^3"), [Q(F("5.6"), "dm^3"), Q(F("16.8"), "dm^3"), Q(F("22.4"), "dm^3")])

idea("hard", A, "Ethanol is heated with concentrated tetraoxosulphate (VI) acid at two temperatures. What is the **main** organic product at 180 °C with excess acid, and at 140 °C with excess ethanol?",
     "Ethene at 180 °C and ethoxyethane at 140 °C", ["Ethoxyethane at 180 °C and ethene at 140 °C", "Ethane at 180 °C and ethanal at 140 °C", "Ethanoic acid at 180 °C and ethene at 140 °C"], "C", r"""
At 180 °C, **one** molecule loses water: [[C2H5OH -> C2H4 + H2O]]

At 140 °C, **two** molecules lose one water molecule between them: [[2C2H5OH -> C2H5OC2H5 + H2O]]

Option Ethoxyethane at 180 °C and ethene at 140 °C has the products the wrong way round. Option Ethane at 180 °C and ethanal at 140 °C is wrong because removing water does not give these. Option Ethanoic acid at 180 °C and ethene at 140 °C is wrong because the acid needs an oxidising agent.
""", "Page 460")

calc("hard", A, "An alkanol with one $\\mathrm{-OH}$ group has a relative molecular mass of **74**. What is its molecular formula? (H = 1, C = 12, O = 16)",
     "[[C4H10O]]", ["[[C3H8O]]", "[[C5H12O]]", "[[C4H8O]]"], "D", r"""
The formula is $\mathrm{C}_n\mathrm{H}_{2n+2}\mathrm{O}$, so $14n + 2 + 16 = 74$.

$14n = 56$, so $n = 4$. The formula is [[C4H10O]].

Option [[C3H8O]] has a relative molecular mass of 60. Option [[C5H12O]] has a relative molecular mass of 88. Option [[C4H8O]] has a relative molecular mass of 72, and it has too few hydrogen atoms for this kind of alkanol.
""", next(Fm(f"C{n}H{2*n+2}O") for n in range(2, 9) if Mr(f"C{n}H{2*n+2}O") == 74), [Fm("C3H8O"), Fm("C5H12O"), Fm("C4H8O")])

idea("hard", A, "Fermentation of sugar solution stops when the mixture contains about **15%** ethanol, even if some sugar is left. Why?",
     "The ethanol kills the yeast", ["All the water has been used up", "The ethanol turns back into sugar", "The carbon (IV) oxide has frozen the mixture"], "A", r"""
Yeast is a living thing, and too much **ethanol** is poisonous to it. Stronger drinks are made by distilling the mixture.

Option All the water has been used up is wrong because water is still most of the mixture. Option The ethanol turns back into sugar is wrong because the reaction does not go backwards. Option The carbon (IV) oxide has frozen the mixture is wrong because fermentation gives out heat.
""", "Pages 458-459; WAEC syllabus")

idea("hard", A, "2-methylpropan-2-ol, [[(CH3)3COH]], is an isomer of butan-1-ol. Why is it called a **tertiary** alkanol?",
     "The carbon atom with the $\\mathrm{-OH}$ group is joined to three other carbon atoms", ["It contains three $\\mathrm{-OH}$ groups", "It has three carbon atoms in its molecule", "It is the third member of the alkanol series"], "B", r"""
Alkanols are primary, secondary or tertiary according to the number of **carbon atoms joined** to the carbon atom that holds the $\mathrm{-OH}$ group.

Option It contains three $\mathrm{-OH}$ groups describes a triol, such as glycerol. Option It has three carbon atoms in its molecule is wrong because it has four. Option It is the third member of the alkanol series is wrong because the third member is propanol.
""", "Page 457")

paper.write(sys.argv[1])
