r"""SS3 Alkanals, alkanones and amines questions (Essential Chemistry, Chapter 31, pages 569-575).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss3-alkanals-alkanones-and-amines.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Organic Functional Groups")
calc, idea = paper.calc, paper.idea
K, N = "Alkanals and alkanones", "Amines"

# ======================= EASY =======================
idea("easy", K, "Which **group** is found in both alkanals and alkanones?",
     r"$\mathrm{C{=}O}$", [r"$\mathrm{C{=}C}$", r"$\mathrm{-COOH}$", r"$\mathrm{-NH_2}$"], "A", r"""
$\mathrm{C{=}O}$ is called the **carbonyl** group.

Option $\mathrm{C{=}C}$ is found in alkenes. Option $\mathrm{-COOH}$ is found in alkanoic acids. Option $\mathrm{-NH_2}$ is found in primary amines.
""", "Page 569")

idea("easy", K, "The name of an **alkanal** ends in which letters?",
     "-al", ["-ol", "-one", "-ane"], "B", r"""
For example, [[CH3CHO]] is ethan**al**.

Option -ol is the ending for alkanols. Option -one is the ending for alkanones. Option -ane is the ending for alkanes.
""", "Page 570")

idea("easy", N, "Amines can be thought of as **ammonia** in which something has been replaced. What has been replaced?",
     "One or more hydrogen atoms", ["The nitrogen atom", "An oxygen atom", "A chlorine atom"], "C", r"""
In [[CH3NH2]], one **hydrogen** atom of ammonia is replaced by a methyl group.

Option The nitrogen atom is still there in every amine. Option An oxygen atom is not present in ammonia. Option A chlorine atom is not present in ammonia either.
""", "Page 572")

idea("easy", K, "A solution of which compound is used to **preserve** dead animals in laboratories?",
     "Methanal", ["Methane", "Ethanol", "Glucose"], "D", r"""
A solution of **methanal**, [[HCHO]], in water is called formalin. It is poisonous, so it must be used with care.

Option Methane is a gas used as fuel. Option Ethanol can preserve small specimens, but it is not formalin. Option Glucose would feed bacteria.
""", "Page 572")

idea("easy", K, "What is the name of the **simplest** alkanone?",
     "Propanone", ["Methanone", "Ethanone", "Butanone"], "A", r"""
The carbonyl group of an alkanone must have a **carbon atom on each side**, so at least three carbon atoms are needed: [[CH3COCH3]].

Option Methanone can't exist, because one carbon atom has no neighbours. Option Ethanone can't exist, because the carbonyl group would be at the end of the chain. Option Butanone has four carbon atoms, so it is the second member.
""", "Page 570")

idea("easy", N, "What is the functional group of a **primary** amine?",
     r"$\mathrm{-NH_2}$", [r"$\mathrm{-OH}$", r"$\mathrm{-NO_2}$", r"$\mathrm{-CHO}$"], "B", r"""
The **amino** group, $\mathrm{-NH_2}$, is joined to one alkyl group.

Option $\mathrm{-OH}$ is the functional group of the alkanols. Option $\mathrm{-NO_2}$ is the nitro group. Option $\mathrm{-CHO}$ is the functional group of the alkanals.
""", "Pages 572-573")

idea("easy", K, "Which of these is a common use of **propanone**?",
     "Removing nail varnish", ["Baking bread", "Filling balloons", "Making pencils"], "C", r"""
Propanone (acetone) is a very good **solvent** for paints, varnishes and plastics.

Option Baking bread uses yeast or baking powder. Option Filling balloons uses helium. Option Making pencils uses graphite and clay.
""", "Page 572")

idea("easy", N, "What do many simple **amines** smell like?",
     "Rotting fish", ["Ripe bananas", "Fresh bread", "Roses"], "D", r"""
Amines are formed when the proteins in dead **fish** and meat break down.

Option Ripe bananas owe their smell to an ester. Option Fresh bread does not smell of amines. Option Roses also have sweet-smelling compounds, not amines.
""", "Page 574")

# ======================= MEDIUM =======================
idea("medium", K, "Ethanal is warmed with **Tollens' reagent** in a clean test tube. What is seen?",
     "A silver mirror on the glass", ["A brick-red solid", "A deep blue solution", "Bubbles of hydrogen"], "A", r"""
The alkanal **reduces** the silver ions to silver metal, which coats the glass.

Option A brick-red solid is seen with Fehling's solution. Option A deep blue solution is seen when excess ammonia is added to copper (II) ions. Option Bubbles of hydrogen are not given off.
""", "Page 572")

idea("medium", K, "What is formed when **propan-2-ol** is oxidised?",
     "Propanone", ["Propanal", "Propanoic acid", "Propene"], "B", r"""
A **secondary** alkanol gives an alkanone.

Option Propanal is formed from propan-1-ol, a primary alkanol. Option Propanoic acid is formed when propan-1-ol is oxidised further. Option Propene is formed when water is removed from the alkanol.
""", "Page 571")

idea("medium", N, "What does a solution of **methylamine** in water do to red litmus paper, and why?",
     "It turns it blue, because the amine takes hydrogen ions from water", ["It turns it blue, because the amine gives hydrogen ions to water", "It has no effect, because the amine is neutral", "It bleaches it, because the amine is an oxidising agent"], "C", r"""
The lone pair on nitrogen accepts a **proton**, just as in ammonia:

[[CH3NH2 + H2O <=> CH3NH3^+ + OH^-]]

Option It turns it blue, because the amine gives hydrogen ions to water is wrong because an acid does that. Option It has no effect, because the amine is neutral is wrong because amines are basic. Option It bleaches it, because the amine is an oxidising agent is wrong because amines do not bleach.
""", "Page 574")

idea("medium", K, "Fehling's solution gives a red solid with alkanals but **not** with simple alkanones. Why?",
     "Alkanals are easily oxidised, but alkanones are not", ["Alkanones contain no oxygen", "Alkanals are stronger acids", "Alkanones are oxidised much faster"], "D", r"""
In an alkanal, a **hydrogen atom** is joined to the carbonyl carbon, so it is easily oxidised to an acid. An alkanone has no such hydrogen atom.

Option Alkanones contain no oxygen is wrong because they contain the carbonyl group. Option Alkanals are stronger acids is wrong because neither is an acid. Option Alkanones are oxidised much faster is the opposite of the truth.
""", "Pages 571-572")

idea("medium", N, "What type of amine is [[(CH3)2NH]]?",
     "Secondary", ["Primary", "Tertiary", "Quaternary"], "A", r"""
The nitrogen atom is joined to **two** alkyl groups and one hydrogen atom.

Option Primary amines have one alkyl group on the nitrogen atom. Option Tertiary amines have three alkyl groups and no hydrogen atom on the nitrogen. Option Quaternary describes an ammonium salt with four such groups.
""", "Page 573")

idea("medium", K, "What is formed when **ethanal** is reduced?",
     "Ethanol", ["Ethanoic acid", "Ethyl ethanoate", "Ethyne"], "B", r"""
An alkanal is reduced to a **primary alkanol**. Hydrogen is added across the $\mathrm{C{=}O}$ bond:

[[CH3CHO + H2 -> C2H5OH]]

Option Ethanoic acid is formed when ethanal is oxidised. Option Ethyl ethanoate is an ester, made from ethanoic acid and ethanol. Option Ethyne has no oxygen and is not formed in this way.
""", "Page 571")

idea("medium", N, "Ethylamine is added to dilute hydrochloric acid. What is formed?",
     "A salt, ethylammonium chloride", ["Chloroethane and ammonia", "Ethanol and nitrogen", "Ethene and ammonium chloride"], "C", r"""
The amine is a **base**, so it reacts with the acid as ammonia does:

[[C2H5NH2 + HCl -> C2H5NH3Cl]]

Option Chloroethane and ammonia are the starting materials for making ethylamine. Option Ethanol and nitrogen form with dioxonitrate (III) acid. Option Ethene and ammonium chloride are not formed with the cold, dilute acid.
""", "Page 574")

idea("medium", K, "When ethanal is made from ethanol, it is **distilled off** as soon as it forms. Why?",
     "To stop it from being oxidised to ethanoic acid", ["To stop it from freezing", "To turn it into ethane", "To make it react with more ethanol"], "D", r"""
Ethanal boils at only 21 °C, so it leaves the flask easily. If it stays with the **oxidising agent**, it becomes ethanoic acid.

Option To stop it from freezing is wrong because the flask is hot. Option To turn it into ethane is wrong because distilling does not change it. Option To make it react with more ethanol is wrong because distilling takes it away from the ethanol.
""", "Page 570")

idea("medium", N, "Which name fits $\\mathrm{CH_3CH_2CH_2NH_2}$?",
     "Propylamine", ["Ethylamine", "Propanamide", "Trimethylamine"], "A", r"""
It is **ammonia** with one hydrogen atom replaced by a propyl group. Another name is propan-1-amine.

Option Ethylamine has only two carbon atoms. Option Propanamide is $\mathrm{CH_3CH_2CONH_2}$, which also has a carbonyl group. Option Trimethylamine is $\mathrm{(CH_3)_3N}$, an isomer.
""", "Page 573")

idea("medium", K, "What is the relationship between **propanal** and **propanone**?",
     "They are isomers", ["They are polymers", "They are the same compound", "They are allotropes"], "B", r"""
Both have the molecular formula [[C3H6O]], but the **carbonyl group** is at the end of the chain in one and in the middle in the other.

Option They are polymers is wrong because their molecules are small. Option They are the same compound is wrong because their structures and properties differ. Option They are allotropes is wrong because that word is for forms of one element.
""", "Page 570")

idea("medium", N, "Which of these is an important use of **amines**?",
     "Making nylon and dyes", ["Purifying copper", "Welding metals", "Softening water"], "C", r"""
Amines with two $\mathrm{-NH_2}$ groups react with dicarboxylic acids to make **nylon**. Phenylamine is used to make many dyes.

Option Purifying copper is done by electrolysis. Option Welding metals uses ethyne and oxygen. Option Softening water uses washing soda or an ion-exchange resin.
""", "Page 575")

# ======================= HARD =======================
idea("hard", K, "What is the IUPAC name of $\\mathrm{CH_3CH_2COCH_2CH_3}$?",
     "Pentan-3-one", ["Pentan-2-one", "Pentanal", "Butan-2-one"], "D", r"""
There are five carbon atoms, and the carbonyl carbon is the **third** from either end.

Option Pentan-2-one is $\mathrm{CH_3COCH_2CH_2CH_3}$. Option Pentanal has the carbonyl group at the end of the chain. Option Butan-2-one has only four carbon atoms.
""", "Page 570")

idea("hard", K, "Alkanol X, [[C4H10O]], is oxidised to Y, [[C4H8O]]. Y does **not** react with Tollens' reagent. What is X?",
     "Butan-2-ol", ["Butan-1-ol", "2-methylpropan-1-ol", "2-methylpropan-2-ol"], "A", r"""
Y is not an alkanal, so it must be an **alkanone**. Only a secondary alkanol gives an alkanone.

Option Butan-1-ol is primary and gives butanal, which reacts with Tollens' reagent. Option 2-methylpropan-1-ol is also primary and gives an alkanal. Option 2-methylpropan-2-ol is tertiary and is not oxidised in this way.
""", "Pages 570-572")

idea("hard", N, "Which list shows the bases in order of **decreasing** strength?",
     "Ethylamine, ammonia, phenylamine", ["Phenylamine, ammonia, ethylamine", "Ammonia, ethylamine, phenylamine", "Phenylamine, ethylamine, ammonia"], "B", r"""
The ethyl group **pushes** electrons towards the nitrogen atom, so its lone pair takes a proton more easily. The benzene ring draws the lone pair away, so phenylamine is the weakest.

Option Phenylamine, ammonia, ethylamine is the order of increasing strength. Option Ammonia, ethylamine, phenylamine puts ammonia before the stronger ethylamine. Option Phenylamine, ethylamine, ammonia puts the weakest base first.
""", "Page 574")

idea("hard", K, "Butane, propanone and propan-1-ol have nearly the same relative molecular mass. They boil at about 0 °C, 56 °C and 97 °C. Why does propanone boil **below** propan-1-ol?",
     "Propanone molecules are polar but can't hydrogen-bond with each other", ["Propanone molecules are not polar at all", "Propanone is much heavier than propan-1-ol", "Propanone has ionic bonds"], "C", r"""
Propanone has a polar $\mathrm{C{=}O}$ bond, so it boils above butane. It has no **O–H** bond, so it has no hydrogen bonds between its own molecules, as propan-1-ol has.

Option Propanone molecules are not polar at all would make its boiling point close to that of butane. Option Propanone is much heavier than propan-1-ol is wrong because the masses are 58 and 60. Option Propanone has ionic bonds is wrong because it is covalent.
""", "WAEC syllabus, hydrogen bonding; page 571")

calc("hard", N, "What is the percentage by mass of **nitrogen** in ethylamine, [[C2H5NH2]]? (H = 1, C = 12, N = 14)",
     "31.1%", ["45.2%", "82.4%", "15.6%"], "D", r"""
Relative molecular mass $= 24 + 7 + 14 = 45$

$\dfrac{14}{45} \times 100 = 31.1\%$

Option 45.2% is the value for methylamine. Option 82.4% is the value for ammonia. Option 15.6% is the percentage of hydrogen.
""", Q(14 / Mr("C2H7N") * 100, "%"), [Q(14 / Mr("CH5N") * 100, "%"), Q(14 / Mr("NH3") * 100, "%"), Q(7 / Mr("C2H7N") * 100, "%")], rounded=True)

calc("hard", K, "One mole of an alkanal reduces **2 moles** of silver ions to silver. What mass of silver is deposited by 4.4 g of ethanal, [[CH3CHO]]? (H = 1, C = 12, O = 16, Ag = 108)",
     "21.6 g", ["10.8 g", "43.2 g", "5.4 g"], "A", r"""
Moles of ethanal $= \dfrac{4.4}{44} = 0.1$, which gives 0.2 mole of silver.

Mass $= 0.2 \times 108 = 21.6$ g

Option 10.8 g uses a ratio of 1 : 1. Option 43.2 g uses 4 moles of silver for each mole of ethanal. Option 5.4 g divides by 2 instead of multiplying.
""", Q(F("4.4") / Mr("C2H4O") * 2 * Mr("Ag"), "g"), [Q(F("4.4") / Mr("C2H4O") * Mr("Ag"), "g"), Q(F("4.4") / Mr("C2H4O") * 4 * Mr("Ag"), "g"), Q(F("4.4") / Mr("C2H4O") / 2 * Mr("Ag"), "g")])

idea("hard", N, "How many different **amines** (primary, secondary and tertiary together) have the molecular formula [[C3H9N]]?",
     "4", ["2", "3", "5"], "B", r"""
- Primary: $\mathrm{CH_3CH_2CH_2NH_2}$ and $\mathrm{(CH_3)_2CHNH_2}$
- Secondary: $\mathrm{CH_3CH_2NHCH_3}$
- Tertiary: $\mathrm{(CH_3)_3N}$

Option 2 counts only the primary amines. Option 3 leaves out one of them, such as the tertiary amine. Option 5 counts one structure twice.
""", "Page 573")

paper.write(sys.argv[1])
