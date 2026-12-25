r"""SS3 Alkanoic acids and esters questions (Essential Chemistry, Chapter 31, pages 558-565).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss3-alkanoic-acids-and-esters.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Organic Functional Groups")
calc, idea = paper.calc, paper.idea
A, E = "Alkanoic acids", "Alkanoates (esters)"

# ======================= EASY =======================
idea("easy", A, "What is the **functional group** of the alkanoic acids?",
     r"$\mathrm{-COOH}$", [r"$\mathrm{-OH}$", r"$\mathrm{-CHO}$", r"$\mathrm{-NH_2}$"], "A", r"""
The **carboxyl** group, $\mathrm{-COOH}$, gives these compounds their acidic properties.

Option $\mathrm{-OH}$ is the functional group of the alkanols. Option $\mathrm{-CHO}$ is the functional group of the alkanals. Option $\mathrm{-NH_2}$ is found in amines.
""", "Page 558")

idea("easy", A, "Which acid is found in **vinegar**?",
     "Ethanoic acid", ["Hydrochloric acid", "Methanoic acid", "Tetraoxosulphate (VI) acid"], "B", r"""
Vinegar is a dilute solution of **ethanoic acid**, [[CH3COOH]].

Option Hydrochloric acid is in the stomach. Option Methanoic acid is in ant stings. Option Tetraoxosulphate (VI) acid is used in car batteries.
""", "Page 560")

idea("easy", E, "Which property are simple **esters** best known for?",
     "Their sweet, fruity smell", ["Their bright blue colour", "Their sour taste", "Their high density"], "C", r"""
Many flowers and fruits, such as bananas and oranges, owe their **smell** to esters.

Option Their bright blue colour is wrong because simple esters are colourless. Option Their sour taste is typical of acids. Option Their high density is wrong because most of them float on water.
""", "Pages 563-564")

idea("easy", E, "An ester is formed when an alkanoic acid reacts with which kind of compound?",
     "An alkanol", ["An alkane", "An alkali metal", "A noble gas"], "D", r"""
Alkanoic acid + **alkanol** ⇌ ester + water

Option An alkane does not react with acids. Option An alkali metal gives a salt and hydrogen. Option A noble gas does not react.
""", "Page 563")

idea("easy", A, "What is the formula of **methanoic acid**?",
     "[[HCOOH]]", ["[[CH3COOH]]", "[[CH3OH]]", "[[HCHO]]"], "A", r"""
**Meth-** shows one carbon atom, which is the one in the carboxyl group.

Option [[CH3COOH]] is ethanoic acid, with two carbon atoms. Option [[CH3OH]] is methanol. Option [[HCHO]] is methanal.
""", "Page 559")

idea("easy", A, "Which acid gives **oranges and lemons** their sour taste?",
     "Citric acid", ["Trioxonitrate (V) acid", "Ethanoic acid", "Hydrochloric acid"], "B", r"""
**Citric acid** is an organic acid with three carboxyl groups in each molecule.

Option Trioxonitrate (V) acid is a mineral acid and is dangerous to eat. Option Ethanoic acid is found in vinegar. Option Hydrochloric acid is a mineral acid found in the stomach.
""", "Page 558")

idea("easy", E, "What is the reaction between an acid and an alkanol, to form an ester and water, called?",
     "Esterification", ["Saponification", "Fermentation", "Cracking"], "C", r"""
**Esterification** is slow and reversible, so a catalyst is used.

Option Saponification is the reaction of a fat or oil with an alkali to make soap. Option Fermentation changes sugar into ethanol. Option Cracking breaks large hydrocarbon molecules into smaller ones.
""", "Page 563")

idea("easy", A, "What does ethanoic acid do to damp **blue litmus** paper?",
     "It turns it red", ["It turns it green", "It makes it black", "It has no effect"], "D", r"""
Ethanoic acid gives **hydrogen ions** in water, so it behaves like other acids.

Option It turns it green is not a colour that litmus shows. Option It makes it black is done by substances that char paper, such as concentrated tetraoxosulphate (VI) acid. Option It has no effect is true of neutral substances, such as ethanol.
""", "Page 561")

# ======================= MEDIUM =======================
idea("medium", A, "Which reagent can be used to tell **ethanoic acid** from ethanol?",
     "Sodium hydrogen trioxocarbonate (IV)", ["Water", "Sodium metal", "Sodium chloride solution"], "A", r"""
The acid **fizzes** and gives off carbon (IV) oxide. Ethanol does not react.

[[CH3COOH + NaHCO3 -> CH3COONa + H2O + CO2]]

Option Water mixes with both of them. Option Sodium metal gives hydrogen with both. Option Sodium chloride solution reacts with neither.
""", "Page 561")

idea("medium", E, "What is the IUPAC name of [[CH3COOC2H5]]?",
     "Ethyl ethanoate", ["Methyl propanoate", "Butanoic acid", "Ethoxyethane"], "B", r"""
$\mathrm{CH_3COO-}$ comes from **ethanoic** acid, and $\mathrm{-C_2H_5}$ is the **ethyl** group from ethanol.

Option Methyl propanoate is $\mathrm{CH_3CH_2COOCH_3}$, an isomer. Option Butanoic acid is $\mathrm{CH_3CH_2CH_2COOH}$, another isomer. Option Ethoxyethane is $\mathrm{C_2H_5OC_2H_5}$, an ether.
""", "Page 564")

idea("medium", A, "Ethanoic acid boils at 118 °C, but propan-1-ol, with the **same** relative molecular mass, boils at 97 °C. Why?",
     "Two acid molecules are held together by two hydrogen bonds", ["Ethanoic acid is an ionic solid", "Ethanoic acid has no hydrogen atoms", "Propan-1-ol has stronger covalent bonds"], "C", r"""
Ethanoic acid molecules form **pairs**, joined by two hydrogen bonds. More energy is needed to separate them.

Option Ethanoic acid is an ionic solid is wrong because it is a covalent liquid. Option Ethanoic acid has no hydrogen atoms is wrong because it has four. Option Propan-1-ol has stronger covalent bonds is wrong because covalent bonds do not break when a liquid boils.
""", "Page 559")

idea("medium", E, "A little **concentrated tetraoxosulphate (VI) acid** is added when ethanol reacts with ethanoic acid. What does it do?",
     "It is a catalyst, and it removes the water formed", ["It neutralises the ethanoic acid", "It gives the ester its smell", "It cools the mixture"], "D", r"""
It speeds up the reaction. By **taking up water**, it also moves the equilibrium towards the ester.

Option It neutralises the ethanoic acid is wrong because both are acids. Option It gives the ester its smell is wrong because the smell is from the ester itself. Option It cools the mixture is wrong because mixing it in gives out heat.
""", "Page 564")

idea("medium", A, "**Magnesium** ribbon is added to dilute ethanoic acid. What is formed?",
     "Magnesium ethanoate and hydrogen", ["Magnesium hydroxide and oxygen", "Ethanol and magnesium oxide", "Magnesium ethanoate and carbon (IV) oxide"], "A", r"""
The acid behaves like any other acid with a reactive metal:

[[2CH3COOH + Mg -> (CH3COO)2Mg + H2]]

Option Magnesium hydroxide and oxygen are not products of a metal and an acid. Option Ethanol and magnesium oxide is wrong because the acid is not reduced to ethanol here. Option Magnesium ethanoate and carbon (IV) oxide would form with magnesium trioxocarbonate (IV).
""", "Page 561")

idea("medium", E, "Ethyl ethanoate is boiled with **sodium hydroxide** solution. What are the products?",
     "Sodium ethanoate and ethanol", ["Ethanoic acid and ethane", "Sodium ethoxide and water", "Methane and sodium trioxocarbonate (IV)"], "B", r"""
The ester is **hydrolysed**. The acid part forms its sodium salt:

[[CH3COOC2H5 + NaOH -> CH3COONa + C2H5OH]]

Option Ethanoic acid and ethane is wrong because the alkali turns the acid into its salt, and no ethane forms. Option Sodium ethoxide and water is wrong because sodium ethoxide does not form in water. Option Methane and sodium trioxocarbonate (IV) are formed when sodium ethanoate is heated with soda lime.
""", "Page 565")

idea("medium", A, "What is the IUPAC name of $\\mathrm{CH_3CH_2CH_2COOH}$?",
     "Butanoic acid", ["Propanoic acid", "Butan-1-ol", "Pentanoic acid"], "C", r"""
There are **four** carbon atoms, counting the one in the carboxyl group, so the name comes from butane.

Option Propanoic acid has three carbon atoms, and it forgets the one in the carboxyl group. Option Butan-1-ol is an alkanol, $\mathrm{CH_3CH_2CH_2CH_2OH}$. Option Pentanoic acid has five carbon atoms.
""", "Page 559")

idea("medium", E, "Which **acid** is an isomer of methyl ethanoate, [[CH3COOCH3]]?",
     "Propanoic acid", ["Ethanoic acid", "Methanoic acid", "Butanoic acid"], "D", r"""
Both have the molecular formula $\mathrm{C_3H_6O_2}$, but different functional groups.

Option Ethanoic acid is $\mathrm{C_2H_4O_2}$. Option Methanoic acid is $\mathrm{CH_2O_2}$. Option Butanoic acid is $\mathrm{C_4H_8O_2}$.
""", "Pages 559, 563")

idea("medium", A, "Ethanoic acid is made by heating ethanol with an acidified oxidising agent under **reflux**. Why is a reflux condenser used?",
     "Vapours turn back to liquid and fall into the flask, so the oxidation is complete", ["It lets the ethanol escape quickly", "It adds more oxygen to the mixture", "It separates the acid from water"], "A", r"""
Ethanol first becomes ethanal, which boils at 21 °C. The condenser **returns** both vapours to the flask, where they become ethanoic acid.

Option It lets the ethanol escape quickly is the opposite of its purpose. Option It adds more oxygen to the mixture is wrong because the oxygen comes from the oxidising agent. Option It separates the acid from water needs distillation afterwards.
""", "Pages 560-561")

idea("medium", E, "Ethyl ethanoate boils at 77 °C, but butanoic acid, its isomer, boils at 164 °C. What is the best **explanation**?",
     "Ester molecules can't form hydrogen bonds with each other", ["Ester molecules are much heavier", "Ester molecules contain no oxygen", "Esters are ionic compounds"], "B", r"""
An ester has no **O–H** bond, so its molecules attract each other less strongly.

Option Ester molecules are much heavier is wrong because isomers have the same relative molecular mass. Option Ester molecules contain no oxygen is wrong because each has two oxygen atoms. Option Esters are ionic compounds is wrong because they are covalent.
""", "Pages 559, 565")

calc("medium", A, "[[CH3COOH + NaHCO3 -> CH3COONa + H2O + CO2]]\n\nWhat volume of carbon (IV) oxide, at s.t.p., is given off when 6.0 g of ethanoic acid reacts with excess sodium hydrogen trioxocarbonate (IV)? (H = 1, C = 12, O = 16, molar volume = 22.4 $\\text{dm}^3$)",
     "$2.24\\text{ dm}^3$", ["$1.12\\text{ dm}^3$", "$4.48\\text{ dm}^3$", "$22.4\\text{ dm}^3$"], "C", r"""
Moles of acid $= \dfrac{6.0}{60} = 0.1$, and this gives 0.1 mole of $\mathrm{CO_2}$.

Volume $= 0.1 \times 22.4 = 2.24\text{ dm}^3$

Option $1.12\text{ dm}^3$ divides by 2, as for a trioxocarbonate (IV). Option $4.48\text{ dm}^3$ multiplies by 2. Option $22.4\text{ dm}^3$ is the volume of 1 mole.
""", Q(6 / Mr("C2H4O2") * F("22.4"), "dm^3"), [Q(6 / Mr("C2H4O2") / 2 * F("22.4"), "dm^3"), Q(6 / Mr("C2H4O2") * 2 * F("22.4"), "dm^3"), Q(F("22.4"), "dm^3")])

# ======================= HARD =======================
_full = 12 / Mr("C2H4O2") * Mr("C4H8O2")
calc("hard", E, "[[CH3COOH + C2H5OH <=> CH3COOC2H5 + H2O]]\n\n12 g of ethanoic acid is heated with excess ethanol. The yield of **ethyl ethanoate** is 75%. What mass is obtained? (H = 1, C = 12, O = 16)",
     "13.2 g", ["17.6 g", "9.0 g", "4.4 g"], "D", r"""
Moles of acid $= \dfrac{12}{60} = 0.2$, which could give $0.2 \times 88 = 17.6$ g of ester.

75% of 17.6 g = 13.2 g

Option 17.6 g is the mass for a yield of 100%. Option 9.0 g is 75% of the mass of the acid. Option 4.4 g is the 25% that is not obtained.
""", Q(_full * F("0.75"), "g"), [Q(_full, "g"), Q(12 * F("0.75"), "g"), Q(_full * F("0.25"), "g")])

calc("hard", A, "Each molecule of ethanedioic acid, $\\mathrm{(COOH)_2}$, has two carboxyl groups. How many moles of **sodium hydroxide** neutralise 9.0 g of the anhydrous acid? (H = 1, C = 12, O = 16)",
     "0.20 mol", ["0.10 mol", "0.05 mol", "0.40 mol"], "A", r"""
Relative molecular mass $= 2 \times 45 = 90$, so 9.0 g is 0.10 mole.

Each mole needs **2 moles** of NaOH, so $2 \times 0.10 = 0.20$ mol.

Option 0.10 mol is the number of moles of the acid. Option 0.05 mol divides by 2 instead of multiplying. Option 0.40 mol multiplies by 4.
""", Q(9 / Mr("C2H2O4") * 2, "mol"), [Q(9 / Mr("C2H2O4"), "mol"), Q(9 / Mr("C2H2O4") / 2, "mol"), Q(9 / Mr("C2H2O4") * 4, "mol")])

idea("hard", E, "Which two compounds react to form the ester $\\mathrm{CH_3CH_2COOCH_3}$?",
     "Propanoic acid and methanol", ["Methanoic acid and propan-1-ol", "Ethanoic acid and ethanol", "Butanoic acid and methanol"], "B", r"""
$\mathrm{CH_3CH_2COO-}$ comes from **propanoic acid**, and $\mathrm{-CH_3}$ comes from **methanol**.

Option Methanoic acid and propan-1-ol give $\mathrm{HCOOCH_2CH_2CH_3}$. Option Ethanoic acid and ethanol give $\mathrm{CH_3COOCH_2CH_3}$. Option Butanoic acid and methanol give an ester with five carbon atoms.
""", "Page 563")

idea("hard", A, "Compound Z has the molecular formula [[C2H4O2]]. It dissolves in water and gives carbon (IV) oxide with sodium trioxocarbonate (IV). Which **structure** does Z have?",
     r"$\mathrm{CH_3COOH}$", [r"$\mathrm{HCOOCH_3}$", r"$\mathrm{HOCH_2CHO}$", r"$\mathrm{CH_3CH_2OH}$"], "C", r"""
Only a compound with a **carboxyl group** is acidic enough to set free carbon (IV) oxide.

Option $\mathrm{HCOOCH_3}$ has the same formula, but it is an ester and is not acidic. Option $\mathrm{HOCH_2CHO}$ also has the same formula, but it has no carboxyl group. Option $\mathrm{CH_3CH_2OH}$ is ethanol, which has a different molecular formula.
""", "Pages 559-561")

idea("hard", E, "[[CH3COOH + C2H5OH <=> CH3COOC2H5 + H2O]]\n\nWhich change gives **more** of the ester at equilibrium?",
     "Using a large excess of ethanol", ["Adding more water", "Using twice as much catalyst", "Adding more ethyl ethanoate"], "D", r"""
More of a **reactant** moves the equilibrium to the right (Le Chatelier's principle).

Option Adding more water moves it to the left. Option Using twice as much catalyst only makes the reaction reach equilibrium sooner. Option Adding more ethyl ethanoate also moves it to the left.
""", "Pages 563-564")

idea("hard", A, "Solutions of hydrochloric acid, ethanoic acid and ethanol have the same concentration. Which list is in order of **increasing pH**?",
     "Hydrochloric acid, ethanoic acid, ethanol", ["Ethanol, ethanoic acid, hydrochloric acid", "Ethanoic acid, hydrochloric acid, ethanol", "Hydrochloric acid, ethanol, ethanoic acid"], "A", r"""
Hydrochloric acid is fully ionised, so it has the lowest pH. Ethanoic acid is only partly ionised. **Ethanol** is neutral, with a pH of 7.

Option Ethanol, ethanoic acid, hydrochloric acid is the order of decreasing pH. Option Ethanoic acid, hydrochloric acid, ethanol puts the weak acid before the strong acid. Option Hydrochloric acid, ethanol, ethanoic acid puts a neutral substance before an acid.
""", "Page 561")

idea("hard", A, "Sodium propanoate, $\\mathrm{CH_3CH_2COONa}$, is heated with soda lime. Which **hydrocarbon** is given off?",
     "Ethane", ["Methane", "Propane", "Ethene"], "B", r"""
Soda lime removes the carboxyl carbon, so the product has **one carbon atom fewer**:

[[C2H5COONa + NaOH -> C2H6 + Na2CO3]]

Option Methane is formed from sodium ethanoate. Option Propane would need all three carbon atoms to stay together. Option Ethene is unsaturated and does not form in this reaction.
""", "Page 563")

paper.write(sys.argv[1])
