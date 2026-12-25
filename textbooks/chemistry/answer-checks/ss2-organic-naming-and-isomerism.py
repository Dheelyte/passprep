r"""SS2 Homologous series, naming and isomerism questions (Essential Chemistry, Chapter 26, pages 425-436).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss2-organic-naming-and-isomerism.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Hydrocarbons and Petroleum")
calc, idea = paper.calc, paper.idea
N, I = "Homologous series and naming organic compounds", "Isomerism"

# ======================= EASY =======================
idea("easy", N, "Which element is found in **every** organic compound?",
     "Carbon", ["Oxygen", "Nitrogen", "Chlorine"], "A", r"""
Organic chemistry is the study of the compounds of **carbon**.

Option Oxygen is found in many organic compounds, such as ethanol, but not in methane. Option Nitrogen is found in proteins, but not in most hydrocarbons. Option Chlorine is found only in some, such as chloromethane.
""", "Page 425")

idea("easy", N, "What is a **hydrocarbon**?",
     "A compound of carbon and hydrogen only", ["A compound of carbon, hydrogen and oxygen", "A mixture of carbon and water", "Any compound that contains hydrogen"], "B", r"""
Methane, [[CH4]], and ethene, [[C2H4]], are hydrocarbons. They contain **only** carbon and hydrogen.

Option A compound of carbon, hydrogen and oxygen describes sugars and alkanols. Option A mixture of carbon and water is not a compound. Option Any compound that contains hydrogen would include water and ammonia.
""", "Page 437")

idea("easy", N, "What is the name of the alkane with **three** carbon atoms?",
     "Propane", ["Ethane", "Butane", "Pentane"], "C", r"""
The first five alkanes are methane (1), ethane (2), **propane** (3), butane (4) and pentane (5).

Option Ethane has two carbon atoms. Option Butane has four. Option Pentane has five.
""", "Page 439")

idea("easy", N, "The name of a hydrocarbon ends in **-ene**. Which bond does its molecule contain?",
     "A carbon-carbon double bond", ["A carbon-carbon triple bond", "Only single bonds", "An ionic bond"], "D", r"""
**-ene** shows an alkene, such as ethene, which has a double bond.

Option A carbon-carbon triple bond is shown by the ending -yne. Option Only single bonds are shown by the ending -ane. Option An ionic bond is not found in hydrocarbons.
""", "Pages 428 and 441")

idea("easy", I, "Two compounds have the same **molecular formula** but different structures. What are they called?",
     "Isomers", ["Isotopes", "Allotropes", "Polymers"], "A", r"""
**Isomers** have the same numbers of the same atoms, joined in different ways.

Option Isotopes are atoms of one element with different numbers of neutrons. Option Allotropes are different forms of one element. Option Polymers are very large molecules made from many small ones.
""", "Page 434")

idea("easy", N, "By which group do two **neighbouring** members of a homologous series differ?",
     "[[CH2]]", ["[[CH3]]", "[[CH4]]", "[[C2H4]]"], "B", r"""
Methane is [[CH4]] and ethane is [[C2H6]]. The difference is one carbon atom and two hydrogen atoms, which is **[[CH2]]**.

Option [[CH3]] is the methyl group. Option [[CH4]] is methane, the first alkane. Option [[C2H4]] is ethene.
""", "Page 427")

idea("easy", N, "What is the name of the group $\\mathrm{-CH_3}$?",
     "Methyl", ["Ethyl", "Methane", "Propyl"], "C", r"""
An alkyl group is an alkane that has lost one hydrogen atom. Methane, [[CH4]], gives the **methyl** group.

Option Ethyl is the group $\mathrm{-C_2H_5}$. Option Methane is the whole molecule, [[CH4]]. Option Propyl is the group $\mathrm{-C_3H_7}$.
""", "Page 427")

idea("easy", N, "What does **catenation** mean?",
     "Atoms of the same element joining to form chains", ["Atoms losing electrons to form ions", "Molecules breaking up when heated", "A liquid turning into a gas"], "D", r"""
Carbon atoms can join **to each other** in long chains, branches and rings. This is why there are so many organic compounds.

Option Atoms losing electrons to form ions is ionisation. Option Molecules breaking up when heated is thermal decomposition. Option A liquid turning into a gas is evaporation.
""", "Page 425")

# ======================= MEDIUM =======================
idea("medium", N, "What is the **general formula** of the alkenes?",
     r"$\mathrm{C}_n\mathrm{H}_{2n}$", [r"$\mathrm{C}_n\mathrm{H}_{2n+2}$", r"$\mathrm{C}_n\mathrm{H}_{2n-2}$", r"$\mathrm{C}_n\mathrm{H}_{2n+1}$"], "A", r"""
Ethene is [[C2H4]] and propene is [[C3H6]]. There are always **twice** as many hydrogen atoms as carbon atoms.

Option $\mathrm{C}_n\mathrm{H}_{2n+2}$ is for the alkanes. Option $\mathrm{C}_n\mathrm{H}_{2n-2}$ is for the alkynes. Option $\mathrm{C}_n\mathrm{H}_{2n+1}$ is for an alkyl group.
""", "Page 427")

calc("medium", N, "What is the molecular formula of the **alkane** that has 8 carbon atoms?",
     "[[C8H18]]", ["[[C8H16]]", "[[C8H14]]", "[[C8H17]]"], "B", r"""
For alkanes, the formula is $\mathrm{C}_n\mathrm{H}_{2n+2}$.

Number of hydrogen atoms $= 2(8) + 2 = 18$

Option [[C8H16]] uses the formula of the alkenes. Option [[C8H14]] uses the formula of the alkynes. Option [[C8H17]] is the octyl group, not a whole molecule.
""", Fm(f"C8H{2*8+2}"), [Fm("C8H16"), Fm("C8H14"), Fm("C8H17")])

idea("medium", N, "What is the IUPAC name of [[CH3CH(CH3)CH2CH3]]?",
     "2-methylbutane", ["3-methylbutane", "2-ethylpropane", "Pentane"], "C", r"""
The **longest chain** has 4 carbon atoms, so it is a butane. The methyl group is on carbon 2 when we count from the nearer end.

Option 3-methylbutane counts from the wrong end. Option 2-ethylpropane does not use the longest chain. Option Pentane has five carbon atoms in one straight chain.
""", "Pages 431-432")

idea("medium", I, "Which compound is an **isomer** of butane, [[CH3CH2CH2CH3]]?",
     "2-methylpropane", ["Propane", "But-1-ene", "2-methylbutane"], "D", r"""
Both butane and 2-methylpropane are **[[C4H10]]**.

Option Propane is [[C3H8]]. Option But-1-ene is [[C4H8]]. Option 2-methylbutane is [[C5H12]].
""", "Pages 425 and 434")

idea("medium", N, "Which statement is true of the members of a **homologous series**?",
     "They have similar chemical properties", ["They have the same boiling point", "They have the same molecular formula", "They have the same relative molecular mass"], "A", r"""
They all have the same **functional group**, so they react in similar ways.

Option They have the same boiling point is wrong because the boiling point rises as the molecules get bigger. Option They have the same molecular formula describes isomers. Option They have the same relative molecular mass is wrong because it goes up by 14 each time.
""", "Page 427")

idea("medium", N, "Which part of an organic molecule mostly decides its **chemical** reactions?",
     "The functional group", ["The number of neutrons", "The colour of the compound", "The length of the carbon chain"], "B", r"""
For example, all compounds with the $\mathrm{-COOH}$ **functional group** behave as acids.

Option The number of neutrons does not affect chemical reactions much. Option The colour of the compound is a physical property. Option The length of the carbon chain mainly affects physical properties, such as the boiling point.
""", "Pages 427-428")

idea("medium", N, "Which compound belongs to the **alkanoic acids**?",
     "[[CH3COOH]]", ["[[CH3CH2OH]]", "[[CH3CHO]]", "[[CH3CH3]]"], "C", r"""
Alkanoic acids contain the group **$\mathrm{-COOH}$**. [[CH3COOH]] is ethanoic acid, which is in vinegar.

Option [[CH3CH2OH]] is ethanol, an alkanol. Option [[CH3CHO]] is ethanal, an alkanal. Option [[CH3CH3]] is ethane, an alkane.
""", "Pages 428-429")

idea("medium", I, "How many **structural isomers** have the formula [[C5H12]]?",
     "3", ["2", "4", "5"], "D", r"""
They are pentane, 2-methylbutane and 2,2-dimethylpropane, so there are **3**.

Option 2 is the number for [[C4H10]]. Option 4 counts 3-methylbutane as well, but that is the same molecule as 2-methylbutane. Option 5 is the number for [[C6H14]].
""", "Page 434")

idea("medium", N, "What is the IUPAC name of $\\mathrm{CH_3CH{=}CHCH_3}$?",
     "But-2-ene", ["But-1-ene", "But-3-ene", "But-2-yne"], "A", r"""
There are four carbon atoms, and the double bond starts at carbon **2** from either end.

Option But-1-ene is $\mathrm{CH_2{=}CHCH_2CH_3}$. Option But-3-ene is not a correct name, because counting from the other end gives but-1-ene. Option But-2-yne has a triple bond.
""", "Pages 431 and 442")

calc("medium", N, "An alkene has a relative molecular mass of **70**. How many carbon atoms are in one molecule? (H = 1, C = 12)",
     "5", ["6", "10", "7"], "B", r"""
The formula is $\mathrm{C}_n\mathrm{H}_{2n}$, so the mass is $12n + 2n = 14n$.

$14n = 70$, so $n = 5$. The alkene is [[C5H10]].

Option 6 divides 70 by 12 and leaves out the hydrogen atoms. Option 10 is the number of hydrogen atoms. Option 7 divides 70 by 10.
""", 70 // 14, [6, 10, 7])

idea("medium", I, "Ethanol and methoxymethane both have the formula [[C2H6O]], but ethanol reacts with sodium and methoxymethane does **not**. Why?",
     "They have different functional groups", ["They have different numbers of carbon atoms", "Methoxymethane contains no oxygen", "They have different relative molecular masses"], "C", r"""
Ethanol is [[CH3CH2OH]] and has an **$\mathrm{-OH}$ group**. Methoxymethane is [[CH3OCH3]] and has none.

Option They have different numbers of carbon atoms is wrong because each has two. Option Methoxymethane contains no oxygen is wrong because it has one oxygen atom. Option They have different relative molecular masses is wrong because isomers have the same mass, 46 here.
""", "Page 435")

# ======================= HARD =======================
idea("hard", N, "What is the IUPAC name of [[CH3CH2CH(CH3)CH2CH2CH3]]?",
     "3-methylhexane", ["4-methylhexane", "2-ethylpentane", "3-methylpentane"], "D", r"""
The longest chain has **6** carbon atoms. The methyl group is on carbon 3 from the left and on carbon 4 from the right. We use the **lower** number.

Option 4-methylhexane counts from the wrong end. Option 2-ethylpentane does not use the longest chain. Option 3-methylpentane has a chain of only five carbon atoms.
""", "Pages 431-432")

idea("hard", I, "Which alkene has **cis and trans** (geometric) isomers?",
     "But-2-ene", ["But-1-ene", "Propene", "2-methylpropene"], "A", r"""
Each carbon atom of the double bond must have **two different groups** on it. In $\mathrm{CH_3CH{=}CHCH_3}$ each has $\mathrm{H}$ and $\mathrm{CH_3}$.

Option But-1-ene has a carbon atom with two hydrogen atoms. Option Propene also has a $\mathrm{CH_2{=}}$ end. Option 2-methylpropene has two methyl groups on one carbon atom and two hydrogen atoms on the other.
""", "Page 436")

idea("hard", I, "Pentane boils at 36 °C, but its isomer 2,2-dimethylpropane boils at about 10 °C. What is the best explanation?",
     "Its molecules are rounder, so the forces between them are weaker", ["Its molecules have a smaller mass", "Its covalent bonds are weaker", "Its molecules are held together by ionic bonds"], "B", r"""
Straight molecules can lie close together along their whole length. **Branched** molecules touch over a smaller area, so less energy is needed to separate them.

Option Its molecules have a smaller mass is wrong because isomers have the same mass. Option Its covalent bonds are weaker is wrong because covalent bonds do not break in boiling. Option Its molecules are held together by ionic bonds is wrong, and that would give a much higher boiling point.
""", "Page 435")

calc("hard", N, "An organic compound contains 40.0% carbon, 6.7% hydrogen and 53.3% oxygen by mass. Its vapour density is **30**. What is its molecular formula? (H = 1, C = 12, O = 16)",
     "[[C2H4O2]]", ["[[CH2O]]", "[[C2H6O]]", "[[C4H8O4]]"], "C", r"""
C : H : O $= \dfrac{40.0}{12} : \dfrac{6.7}{1} : \dfrac{53.3}{16} = 3.33 : 6.7 : 3.33 = 1 : 2 : 1$

The empirical formula is [[CH2O]], with a mass of 30.

$M_r = 2 \times 30 = 60$, so $n = \dfrac{60}{30} = 2$. The formula is [[C2H4O2]].

Option [[CH2O]] is the empirical formula. It takes the vapour density to be the relative molecular mass. Option [[C2H6O]] is ethanol, which contains 52.2% carbon. Option [[C4H8O4]] has a relative molecular mass of 120.
""", Fm("C2H4O2") if 2 * 30 == Mr("C2H4O2") and empirical({"C": 40, "H": F("6.7"), "O": F("53.3")}) == Fm("CH2O") else None, [Fm("CH2O"), Fm("C2H6O"), Fm("C4H8O4")])

idea("hard", N, "A student names a compound **2-ethylbutane**. What is its correct IUPAC name?",
     "3-methylpentane", ["2-methylpentane", "Hexane", "2,2-dimethylbutane"], "D", r"""
2-ethylbutane is [[CH3CH(C2H5)CH2CH3]]. The longest chain goes **through the ethyl group** and has 5 carbon atoms: [[CH3CH2CH(CH3)CH2CH3]].

Option 2-methylpentane has the methyl group next to the end carbon atom. Option Hexane has no branch. Option 2,2-dimethylbutane has two methyl branches on one carbon atom.
""", "Pages 432-435")

idea("hard", I, "How many different alkanols have the formula [[C3H8O]], and what are their **names**?",
     "Two: propan-1-ol and propan-2-ol", ["One: propan-1-ol", "Three: propan-1-ol, propan-2-ol and propan-3-ol", "Two: propan-1-ol and methoxyethane"], "A", r"""
The $\mathrm{-OH}$ group can be on an **end** carbon atom or on the **middle** one.

Option One: propan-1-ol leaves out the one with the group in the middle. Option Three: propan-1-ol, propan-2-ol and propan-3-ol counts propan-1-ol twice, because propan-3-ol is the same molecule seen from the other end. Option Two: propan-1-ol and methoxyethane includes an ether, which is an isomer but not an alkanol.
""", "Pages 434-435 and 456")

idea("hard", N, "What is the IUPAC name of $\\mathrm{CH_3CHBrCH_2CH_2Cl}$?",
     "3-bromo-1-chlorobutane", ["2-bromo-4-chlorobutane", "1-chloro-3-bromobutane", "3-bromo-1-chloropropane"], "B", r"""
Count from the end that gives the lower set of numbers: **1 and 3**, not 2 and 4. Then write the groups in **alphabetical** order, so bromo comes before chloro.

Option 2-bromo-4-chlorobutane counts from the wrong end. Option 1-chloro-3-bromobutane has the right numbers, but the groups are not in alphabetical order. Option 3-bromo-1-chloropropane has a chain of only three carbon atoms.
""", "Page 432")

paper.write(sys.argv[1])
