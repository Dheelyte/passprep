r"""SS2 Alkanes, alkenes, alkynes, benzene and petroleum questions (Essential Chemistry, Chapter 26, pages 437-455).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss2-hydrocarbons.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Hydrocarbons and Petroleum")
calc, idea = paper.calc, paper.idea
A, E, Y, B, P = "Alkanes", "Alkenes", "Alkynes", "Benzene", "Petroleum and natural gas"

# ======================= EASY =======================
idea("easy", A, "Alkanes are called **saturated** hydrocarbons. What does this mean?",
     "Their carbon atoms are joined by single bonds only", ["They are full of water", "They contain a double bond", "They can't burn"], "A", r"""
Each carbon atom holds as many other atoms as it can, because all the bonds are **single**.

Option They are full of water is the everyday meaning of the word, not the chemical one. Option They contain a double bond describes the alkenes. Option They can't burn is wrong because alkanes are used as fuels.
""", "Pages 428 and 439")

idea("easy", P, "Which method is used to separate **crude oil** into petrol, kerosene and other useful parts?",
     "Fractional distillation", ["Filtration", "Crystallisation", "Decantation"], "B", r"""
The parts of crude oil have **different boiling points**, so they are collected at different heights in a tall tower.

Option Filtration separates a solid from a liquid. Option Crystallisation is used to get a solid from its solution. Option Decantation is pouring off a liquid from a solid that has settled.
""", "Pages 437-438")

idea("easy", E, "What is the formula of **ethene**?",
     "[[C2H4]]", ["[[C2H6]]", "[[C2H2]]", "[[CH4]]"], "C", r"""
Ethene is the first alkene. It has two carbon atoms joined by a double bond, and **four** hydrogen atoms.

Option [[C2H6]] is ethane. Option [[C2H2]] is ethyne. Option [[CH4]] is methane.
""", "Page 443")

idea("easy", P, "Which part of crude oil is used for surfacing **roads**?",
     "Bitumen", ["Petrol", "Kerosene", "Natural gas"], "D", r"""
**Bitumen** is the thick, black part that is left at the bottom of the tower.

Option Petrol is used in car engines. Option Kerosene is used in lamps, stoves and jet engines. Option Natural gas is used for cooking and for making electricity.
""", "Page 438")

idea("easy", Y, "Which gas is burnt with oxygen to give the very hot flame used for **welding**?",
     "Ethyne", ["Methane", "Nitrogen", "Carbon (IV) oxide"], "A", r"""
The **oxy-ethyne** (oxy-acetylene) flame is hot enough to melt steel.

Option Methane burns with a cooler flame and is used for cooking. Option Nitrogen does not burn in this way. Option Carbon (IV) oxide does not burn and is used to put out fires.
""", "Pages 449 and 452")

idea("easy", B, "How many carbon atoms are in the ring of a **benzene** molecule?",
     "6", ["5", "8", "12"], "B", r"""
Benzene is [[C6H6]]. Its **six** carbon atoms form a flat ring.

Option 5 is the number in cyclopentane. Option 8 is the number of carbon atoms in octane. Option 12 is the total number of atoms in the molecule.
""", "Pages 437 and 452")

idea("easy", E, "Many ethene molecules join together to form which **plastic**?",
     "Poly(ethene)", ["Nylon", "Glass", "Natural rubber"], "C", r"""
The joining of many small molecules into a very large one is **polymerisation**. Poly(ethene) is used for bags and bottles.

Option Nylon is made from different starting materials that contain nitrogen. Option Glass is not a plastic. Option Natural rubber comes from the rubber tree.
""", "Page 446")

idea("easy", A, "Which alkane has the **smallest** molecule?",
     "Methane", ["Ethane", "Propane", "Butane"], "D", r"""
**Methane**, [[CH4]], has only one carbon atom.

Option Ethane has two carbon atoms. Option Propane has three carbon atoms. Option Butane has four carbon atoms.
""", "Pages 439-440")

# ======================= MEDIUM =======================
idea("medium", E, "Which **test** tells ethene from ethane?",
     "Ethene turns bromine water colourless", ["Ethene turns lime water milky", "Ethane turns bromine water colourless", "Ethene turns blue litmus red"], "A", r"""
Bromine adds across the **double bond**, so its brown colour disappears:

[[C2H4 + Br2 -> C2H4Br2]]

Option Ethene turns lime water milky is the test for carbon (IV) oxide. Option Ethane turns bromine water colourless is wrong because ethane has no double bond. Option Ethene turns blue litmus red is wrong because ethene is neutral.
""", "Pages 444-445")

idea("medium", A, "Methane reacts with chlorine in sunlight. What **type** of reaction is this?\n\n[[CH4 + Cl2 -> CH3Cl + HCl]]",
     "Substitution", ["Addition", "Polymerisation", "Neutralisation"], "B", r"""
One hydrogen atom is **replaced** by a chlorine atom. Saturated compounds react in this way.

Option Addition needs a double or triple bond and gives only one product. Option Polymerisation is the joining of many small molecules. Option Neutralisation is the reaction of an acid with a base.
""", "Page 440")

idea("medium", Y, "How is **ethyne** prepared in the laboratory?",
     "By dropping water on calcium carbide", ["By heating ethanol with concentrated tetraoxosulphate (VI) acid", "By heating sodium ethanoate with soda lime", "By adding dilute acid to marble"], "C", r"""
[[CaC2(s) + 2H2O(l) -> C2H2(g) + Ca(OH)2(aq)]]

Option By heating ethanol with concentrated tetraoxosulphate (VI) acid gives ethene. Option By heating sodium ethanoate with soda lime gives methane. Option By adding dilute acid to marble gives carbon (IV) oxide.
""", "Page 449")

idea("medium", P, "What is the purpose of **cracking** in an oil refinery?",
     "To break large molecules into smaller, more useful ones", ["To join small molecules into larger ones", "To remove water from crude oil", "To separate crude oil into fractions"], "D", r"""
There is more demand for petrol than for heavy oils. **Cracking** turns the heavy oils into petrol and alkenes, with heat and a catalyst.

Option To join small molecules into larger ones is polymerisation. Option To remove water from crude oil does not involve breaking molecules. Option To separate crude oil into fractions is done by distillation, in which no molecules are broken.
""", "Page 438")

idea("medium", E, "Ethene is prepared by heating **ethanol** with excess concentrated tetraoxosulphate (VI) acid at about 180 °C. What does the acid do?",
     "It removes water from the ethanol", ["It adds water to the ethanol", "It neutralises the ethanol", "It adds hydrogen to the ethanol"], "A", r"""
This is **dehydration**:

[[C2H5OH -> C2H4 + H2O]]

Option It adds water to the ethanol is the opposite. Option It neutralises the ethanol is wrong because ethanol is not a base. Option It adds hydrogen to the ethanol is wrong because no hydrogen is supplied.
""", "Page 443")

idea("medium", B, "Benzene has three double bonds in its Kekulé structure, but it does **not** turn bromine water colourless quickly. Why?",
     "Its bonding electrons are spread evenly round the ring", ["It has no carbon atoms", "It is a saturated alkane", "It does not mix with any other liquid"], "B", r"""
The electrons are shared by **all six** carbon atoms, which makes the ring very stable. So benzene prefers substitution to addition.

Option It has no carbon atoms is wrong because it has six. Option It is a saturated alkane is wrong because its formula, [[C6H6]], does not fit $\mathrm{C}_n\mathrm{H}_{2n+2}$. Option It does not mix with any other liquid is wrong because it mixes with many organic liquids.
""", "Page 453")

calc("medium", Y, "What volume of **oxygen** is needed to burn 20 $\\text{cm}^3$ of ethyne completely, at the same temperature and pressure?\n\n[[2C2H2(g) + 5O2(g) -> 4CO2(g) + 2H2O(g)]]",
     r"$50\text{ cm}^3$", [r"$100\text{ cm}^3$", r"$8\text{ cm}^3$", r"$20\text{ cm}^3$"], "C", r"""
2 volumes of ethyne need 5 volumes of oxygen.

$\dfrac{5}{2} \times 20 = 50\text{ cm}^3$

Option $100\text{ cm}^3$ multiplies by 5 but forgets to divide by 2. Option $8\text{ cm}^3$ turns the ratio upside down. Option $20\text{ cm}^3$ uses a ratio of 1 : 1.
""", Q(F(5, 2) * 20, "cm^3"), [Q(100, "cm^3"), Q(8, "cm^3"), Q(20, "cm^3")])

idea("medium", E, "What is formed when **ethene** reacts with hydrogen on a hot nickel catalyst?",
     "Ethane", ["Ethyne", "Ethanol", "Methane"], "D", r"""
Hydrogen **adds** across the double bond:

[[C2H4(g) + H2(g) -> C2H6(g)]]

Option Ethyne has fewer hydrogen atoms than ethene, not more. Option Ethanol is formed when water, not hydrogen, is added. Option Methane has only one carbon atom, but no carbon-carbon bond is broken here.
""", "Page 444")

idea("medium", P, "Which fraction leaves near the **top** of the fractionating tower?",
     "Petrol, because it has a low boiling point", ["Petrol, because it has a high boiling point", "Lubricating oil, because it has a low boiling point", "Bitumen, because it is the lightest"], "A", r"""
The tower is coolest at the top. Only vapours with **low** boiling points get that far before they condense.

Option Petrol, because it has a high boiling point gives the wrong reason. Option Lubricating oil, because it has a low boiling point is wrong because its boiling point is high, so it leaves lower down. Option Bitumen, because it is the lightest is wrong because it is the heaviest and stays at the bottom.
""", "Page 438")

idea("medium", A, "Sodium ethanoate is heated with **soda lime**. Which gas is given off?\n\n[[CH3COONa(s) + NaOH(s) -> CH4(g) + Na2CO3(s)]]",
     "Methane", ["Ethane", "Carbon (IV) oxide", "Hydrogen"], "B", r"""
The ethanoate has two carbon atoms. One goes into the trioxocarbonate (IV), and the other goes into the alkane, so the gas is **methane**.

Option Ethane would be formed from sodium propanoate. Option Carbon (IV) oxide is taken up by the alkali as sodium trioxocarbonate (IV). Option Hydrogen is not formed in this equation.
""", "Page 440")

idea("medium", Y, "Ethyne, ethene and ethane burn in air. Which has the **smokiest** flame, and why?",
     "Ethyne, because it has the highest percentage of carbon", ["Ethane, because it has the highest percentage of carbon", "Ethane, because it has the most hydrogen", "Ethene, because it has a double bond"], "C", r"""
[[C2H2]] is $\dfrac{24}{26} \times 100 = 92\%$ carbon. Some of the carbon does not burn at once and forms **soot**.

Option Ethane, because it has the highest percentage of carbon is wrong because [[C2H6]] is only 80% carbon. Option Ethane, because it has the most hydrogen is wrong because more hydrogen gives a cleaner flame. Option Ethene, because it has a double bond is wrong because [[C2H4]] is 86% carbon, which is less than ethyne.
""", "Pages 444 and 449")

# ======================= HARD =======================
calc("hard", Y, "How many moles of **hydrogen** are needed to change 13 g of ethyne completely into ethane? (H = 1, C = 12)",
     "1.0 mol", ["0.5 mol", "2.0 mol", "0.25 mol"], "D", r"""
[[C2H2 + 2H2 -> C2H6]]

Moles of ethyne $= \dfrac{13}{26} = 0.5$

Moles of hydrogen $= 2 \times 0.5 = 1.0$

Option 0.5 mol changes the ethyne only into ethene. Option 2.0 mol is the number needed for 1 mole of ethyne. Option 0.25 mol divides by 2 instead of multiplying.
""", Q(2 * F(13) / Mr("C2H2"), "mol"), [Q(F("0.5"), "mol"), Q(2, "mol"), Q(F("0.25"), "mol")])

idea("hard", Y, "A gas turns bromine water colourless. It also gives a **reddish-brown** solid with ammoniacal copper (I) chloride solution. Which gas is it?",
     "Ethyne", ["Ethene", "Ethane", "Propene"], "A", r"""
The first test shows a double or triple bond. The second works only for alkynes with the triple bond at the **end** of the chain. The solid is copper (I) dicarbide.

Option Ethene passes the first test but not the second. Option Ethane passes neither test. Option Propene passes only the first test, like ethene.
""", "Page 451")

idea("hard", E, "**Propene**, $\\mathrm{CH_3CH{=}CH_2}$, reacts with hydrogen chloride. According to Markovnikov's rule, what is the main product?",
     "2-chloropropane", ["1-chloropropane", "1,2-dichloropropane", "3-chloropropene"], "B", r"""
The hydrogen atom goes to the carbon atom that **already has more hydrogen** atoms, which is the $\mathrm{CH_2}$ end. The chlorine atom goes to the middle carbon atom: [[CH3CHClCH3]].

Option 1-chloropropane puts the two atoms the wrong way round. Option 1,2-dichloropropane is formed with chlorine gas, not with hydrogen chloride. Option 3-chloropropene still has its double bond, so nothing has been added.
""", "Page 445")

calc("hard", B, "[[C6H6 + HNO3 -> C6H5NO2 + H2O]]\n\nWhat mass of **nitrobenzene**, [[C6H5NO2]], could be made from 15.6 g of benzene? (H = 1, C = 12, N = 14, O = 16)",
     "24.6 g", ["12.3 g", "15.6 g", "28.2 g"], "C", r"""
Moles of benzene $= \dfrac{15.6}{78} = 0.2$

Molar mass of nitrobenzene $= 72 + 5 + 14 + 32 = 123$ g

Mass $= 0.2 \times 123 = 24.6$ g

Option 12.3 g is the mass from 0.1 mole of benzene. Option 15.6 g takes the mass of the product to be the same as the mass of benzene. Option 28.2 g adds the mass of 0.2 mole of trioxonitrate (V) acid but forgets the water that is lost.
""", Q(F("15.6") / Mr("C6H6") * Mr("C6H5NO2"), "g"), [Q(F("12.3"), "g"), Q(F("15.6"), "g"), Q(F("0.2") * (78 + 63), "g")])

idea("hard", P, "One molecule of [[C12H26]] is cracked to give **one** molecule of octane, [[C8H18]], and another product made only of ethene. How many ethene molecules are formed?",
     "2", ["1", "4", "3"], "D", r"""
[[C12H26 -> C8H18 + 2C2H4]]

The atoms left over are $12 - 8 = 4$ carbon and $26 - 18 = 8$ hydrogen, which is **two** [[C2H4]] molecules.

Option 1 leaves two carbon atoms and four hydrogen atoms out. Option 4 is the number of carbon atoms left, not molecules. Option 3 would need six carbon atoms.
""", "Pages 438 and 443")

calc("hard", A, "10 $\\text{cm}^3$ of a gaseous alkane needs exactly **50 $\\text{cm}^3$** of oxygen to burn completely, at the same temperature and pressure. What is the alkane?",
     "[[C3H8]]", ["[[CH4]]", "[[C2H6]]", "[[C4H10]]"], "A", r"""
1 volume of the alkane needs 5 volumes of oxygen.

[[C3H8 + 5O2 -> 3CO2 + 4H2O]]

Option [[CH4]] needs only 2 volumes of oxygen. Option [[C2H6]] needs 3.5 volumes. Option [[C4H10]] needs 6.5 volumes.
""", next(Fm(f"C{n if n > 1 else ''}H{2*n+2}") for n in range(1, 9) if n + F(2 * n + 2, 4) == F(50, 10)), [Fm("CH4"), Fm("C2H6"), Fm("C4H10")])

idea("hard", P, "Petrol **A** has an octane number of 95 and petrol **B** has an octane number of 70. What does this tell a driver?",
     "A causes less knocking in the engine", ["A contains 95% octane and nothing else", "B burns more smoothly than A", "A has a higher density than B"], "B", r"""
**Knocking** is when petrol explodes too early in the engine. The higher the octane number, the more smoothly the petrol burns. Branched and ring compounds give a higher number.

Option A contains 95% octane and nothing else is wrong because the number compares how it burns with a standard mixture. Option B burns more smoothly than A is the opposite. Option A has a higher density than B is wrong because the octane number is not a measure of density.
""", "Page 438; WAEC syllabus")

paper.write(sys.argv[1])
