r"""SS1 Acids, bases, pH and indicators questions (Essential Chemistry, Chapter 7, pages 125-132).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss1-acids-and-bases.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Acids, Bases and Salts")
calc, idea = paper.calc, paper.idea
P, W, H = "Properties of acids and bases", "Strong and weak acids and bases", "pH and indicators"

# ======================= EASY =======================
idea("easy", P, "What colour does **blue** litmus paper turn in lime juice?",
     "Red", ["Green", "Yellow", "It stays blue"], "A", r"""
Lime juice contains citric acid. Acids turn blue litmus **red**.

Option Green is the colour of universal indicator in a neutral solution, not of litmus. Option Yellow is the colour of methyl orange in an alkali. Option It stays blue happens in a neutral or alkaline solution.
""", "Page 126")

idea("easy", P, "Which ion do **all** acids produce when they dissolve in water?",
     "[[H^+]]", ["[[OH^-]]", "[[Na^+]]", "[[Cl^-]]"], "B", r"""
An acid gives **hydrogen ions**, [[H^+]], as its only positive ions in water. They join with water molecules to form [[H3O^+]].

Option [[OH^-]] is produced by alkalis. Option [[Na^+]] comes from sodium compounds, such as sodium hydroxide. Option [[Cl^-]] is produced by hydrochloric acid, but not by other acids such as [[HNO3]].
""", "Page 125")

idea("easy", H, "Which of these has a pH of **7**?",
     "Pure water", ["Vinegar", "Orange juice", "Soap solution"], "C", r"""
A pH of 7 is **neutral**. Pure water is neither acidic nor alkaline.

Option Vinegar is acidic, with a pH of about 3. Option Orange juice is also acidic, with a pH of about 3 or 4. Option Soap solution is alkaline, with a pH of about 9 or 10.
""", "Pages 130-131")

idea("easy", P, "What is a base that **dissolves in water** called?",
     "An alkali", ["A salt", "An indicator", "An acid anhydride"], "D", r"""
All bases neutralise acids. Those that dissolve in water, such as sodium hydroxide, are called **alkalis**.

Option A salt is formed when an acid reacts with a base. Option An indicator is a dye that changes colour with pH. Option An acid anhydride is a non-metal oxide that forms an acid with water.
""", "Page 128")

idea("easy", P, "Which acid gives **vinegar** its sour taste?",
     "Ethanoic acid", ["Citric acid", "Lactic acid", "Hydrochloric acid"], "A", r"""
Vinegar is a dilute solution of **ethanoic acid**, [[CH3COOH]].

Option Citric acid is in limes and lemons. Option Lactic acid is in sour milk. Option Hydrochloric acid is a mineral acid. It is found in the stomach, not in vinegar.
""", "Page 125")

idea("easy", H, "A solution has a pH of **2**. What does this show?",
     "It is strongly acidic", ["It is neutral", "It is weakly alkaline", "It is strongly alkaline"], "B", r"""
The pH scale runs from 0 to 14. The further **below 7**, the more acidic the solution.

Option It is neutral would need a pH of 7. Option It is weakly alkaline would need a pH a little above 7. Option It is strongly alkaline would need a pH close to 14.
""", "Pages 130-131")

idea("easy", P, "An acid reacts with a base to form a salt and water only. What is this reaction called?",
     "Neutralisation", ["Fermentation", "Electrolysis", "Sublimation"], "C", r"""
In **neutralisation**, the [[H^+]] ions of the acid join the [[OH^-]] or [[O^2-]] ions of the base to form water.

Option Fermentation is the breaking down of sugar by yeast. Option Electrolysis is the splitting of a compound by electricity. Option Sublimation is a change from solid straight to gas.
""", "Page 128")

idea("easy", H, "What colour is **phenolphthalein** in sodium hydroxide solution?",
     "Pink", ["Colourless", "Yellow", "Green"], "D", r"""
Phenolphthalein is **pink** in alkaline solutions with a pH above about 8.3 to 10.

Option Colourless is its colour in acidic and neutral solutions. Option Yellow is the colour of methyl orange in an alkali. Option Green is the colour of universal indicator at pH 7.
""", "Page 131")

# ======================= MEDIUM =======================
idea("medium", P, "Which gas is given off when zinc is added to **dilute** tetraoxosulphate (VI) acid?",
     "Hydrogen", ["Oxygen", "Carbon (IV) oxide", "Sulphur (IV) oxide"], "A", r"""
Zinc is more reactive than hydrogen, so it pushes hydrogen out of the acid:

[[Zn(s) + H2SO4(aq) -> ZnSO4(aq) + H2(g)]]

Option Oxygen is wrong because the oxygen stays in the [[SO4^2-]] ion. Option Carbon (IV) oxide is given off by trioxocarbonates (IV), not by metals. Option Sulphur (IV) oxide is given off when zinc is heated with the **concentrated** acid.
""", "Pages 126 and 134")

idea("medium", P, "How many moles of sodium hydroxide are needed to neutralise 1 mole of tetraoxophosphate (V) acid, [[H3PO4]], **completely**?",
     "3", ["1", "2", "4"], "B", r"""
All three hydrogen atoms of [[H3PO4]] can be replaced, so its basicity is 3:

[[H3PO4(aq) + 3NaOH(aq) -> Na3PO4(aq) + 3H2O(l)]]

Option 1 replaces only one hydrogen atom and gives [[NaH2PO4]]. Option 2 replaces two and gives [[Na2HPO4]]. Option 4 is the number of oxygen atoms.
""", "Page 126")

idea("medium", W, "What does it mean to say that ethanoic acid is a **weak** acid?",
     "Only a few of its molecules form ions in water", ["It is mixed with a lot of water", "Its pH is above 7", "It does not react with alkalis"], "C", r"""
In water, only a small part of a weak acid ionises:

[[CH3COOH(aq) <=> H^+(aq) + CH3COO^-(aq)]]

Option It is mixed with a lot of water describes a **dilute** acid. Option Its pH is above 7 describes an alkali. Option It does not react with alkalis is wrong because all acids are neutralised by alkalis.
""", "Page 125")

idea("medium", H, "Tests show that the soil on a farm has a pH of 4.5. What should the farmer add to **raise** the pH?",
     "Slaked lime", ["Vinegar", "Powdered sulphur", "Common salt"], "D", r"""
The soil is too acidic. **Slaked lime**, calcium hydroxide, is a base, so it neutralises some of the acid.

Option Vinegar is an acid and would lower the pH further. Option Powdered sulphur is slowly changed into acid in the soil, so it also lowers the pH. Option Common salt is neutral. It does not change the pH and is harmful to most crops.
""", "Pages 130-131")

idea("medium", H, "A solution turns methyl orange **red** and leaves phenolphthalein **colourless**. What could its pH be?",
     "2", ["7", "9", "12"], "A", r"""
Methyl orange is red only below a pH of about 3, so the solution is strongly acidic. Phenolphthalein is colourless in acids.

Option 7 would turn methyl orange yellow. Option 9 would also turn it yellow, and phenolphthalein would begin to turn pink. Option 12 would turn phenolphthalein pink.
""", "Page 131")

idea("medium", P, "Drops of an acid are put on a piece of eggshell, which is mostly calcium trioxocarbonate (IV). It **fizzes**. Which gas is given off?",
     "Carbon (IV) oxide", ["Hydrogen", "Oxygen", "Chlorine"], "B", r"""
Acids react with trioxocarbonates (IV) to give a salt, water and **carbon (IV) oxide**:

[[CaCO3(s) + 2HCl(aq) -> CaCl2(aq) + H2O(l) + CO2(g)]]

Option Hydrogen is given off when an acid reacts with a **metal**. Option Oxygen is not given off in this reaction. Option Chlorine stays in the solution as chloride ions.
""", "Page 127")

idea("medium", W, "0.1 $\\text{mol/dm}^3$ hydrochloric acid conducts electricity much **better** than 0.1 $\\text{mol/dm}^3$ ethanoic acid. Why?",
     "It contains more ions", ["It is more concentrated", "Its molecules are larger", "It contains free electrons"], "C", r"""
Ions carry the current. Hydrochloric acid is a **strong** acid, so it ionises completely. Only a little of the ethanoic acid does.

Option It is more concentrated is wrong because both are 0.1 $\text{mol/dm}^3$. Option Its molecules are larger is wrong because [[HCl]] is smaller than [[CH3COOH]], and molecules don't carry the current anyway. Option It contains free electrons describes metals.
""", "Page 142")

idea("medium", P, "Which oxide forms an **acid** when it is added to water?",
     "[[SO3]]", ["[[Na2O]]", "[[CaO]]", "[[MgO]]"], "D", r"""
Sulphur is a non-metal, and its oxides are acidic:

[[SO3(g) + H2O(l) -> H2SO4(aq)]]

Option [[Na2O]] forms sodium hydroxide, an alkali. Option [[CaO]] forms calcium hydroxide, also an alkali. Option [[MgO]] is a base and hardly dissolves in water.
""", "Pages 127-128")

idea("medium", P, "Dilute **trioxonitrate (V) acid** is not normally used to make hydrogen from zinc. Why?",
     "It is an oxidising agent and turns the hydrogen into water", ["It does not contain hydrogen", "It is too weak to react with zinc", "It gives off chlorine instead"], "A", r"""
Trioxonitrate (V) acid is a strong **oxidising agent**. It oxidises the hydrogen to water and is itself reduced to oxides of nitrogen.

Option It does not contain hydrogen is wrong because its formula is [[HNO3]]. Option It is too weak to react with zinc is wrong because it is a strong acid and reacts quickly. Option It gives off chlorine instead is wrong because it contains no chlorine.
""", "Pages 126 and 134")

idea("medium", P, "Tablets of magnesium hydroxide are taken for stomach pain caused by **too much acid**. How do they work?",
     "They neutralise the extra acid", ["They dissolve the stomach wall", "They turn the acid into a stronger one", "They stop the body from making water"], "B", r"""
Magnesium hydroxide is a mild base. It neutralises hydrochloric acid in the stomach:

[[Mg(OH)2(s) + 2HCl(aq) -> MgCl2(aq) + 2H2O(l)]]

Option They dissolve the stomach wall would do harm, and is why a strong alkali such as sodium hydroxide is never used. Option They turn the acid into a stronger one would make the pain worse. Option They stop the body from making water has nothing to do with the acid.
""", "Page 130")

idea("medium", P, "Which oxide reacts with **both** hydrochloric acid and sodium hydroxide solution?",
     "Zinc oxide", ["Magnesium oxide", "Carbon (IV) oxide", "Potassium oxide"], "C", r"""
An oxide that reacts with both acids and alkalis is **amphoteric**. The oxides of zinc, aluminium and lead are amphoteric.

Option Magnesium oxide is basic, so it reacts only with acids. Option Carbon (IV) oxide is acidic, so it reacts only with alkalis. Option Potassium oxide is strongly basic, so it reacts only with acids.
""", "Page 130")

# ======================= HARD =======================
idea("hard", H, "Solution A has a pH of 3 and solution B has a pH of 5. How does the concentration of [[H^+]] ions in A compare with that in B?",
     "It is 100 times as large", ["It is twice as large", "It is 20 times as large", "It is 100 times as small"], "D", r"""
Each step of **1** on the pH scale means a change of **10 times** in the concentration of [[H^+]]. The lower pH has the higher concentration.

Two steps: $10 \times 10 = 100$ times

Option It is twice as large uses the difference between the two pH values. Option It is 20 times as large adds 10 and 10 instead of multiplying. Option It is 100 times as small has A and B the wrong way round.
""", "Pages 130-131; JAMB syllabus 7")

calc("hard", H, "What is the pH of 0.01 $\\text{mol/dm}^3$ **hydrochloric acid**?",
     "2", ["12", "0.01", "1"], "A", r"""
Hydrochloric acid ionises completely, so $[\mathrm{H^+}] = 0.01 = 10^{-2}\text{ mol/dm}^3$

$\text{pH} = -\log_{10} 10^{-2} = 2$

Option 12 is the pOH, or the pH of 0.01 $\text{mol/dm}^3$ sodium hydroxide. Option 0.01 is the concentration, not the pH. Option 1 is the pH of 0.1 $\text{mol/dm}^3$ hydrochloric acid.
""", F(2), [F(12), F(1, 100), F(1)])

idea("hard", P, "A white solid is warmed with sodium hydroxide solution. A gas with a choking smell is given off, and it turns damp **red** litmus paper blue. Which ion does the solid contain?",
     "[[NH4^+]]", ["[[CO3^2-]]", "[[Cl^-]]", "[[Na^+]]"], "B", r"""
The only common gas that is alkaline is **ammonia**. Alkalis drive it out of ammonium salts:

[[NH4^+(aq) + OH^-(aq) -> NH3(g) + H2O(l)]]

Option [[CO3^2-]] gives carbon (IV) oxide with an **acid**, and that gas turns blue litmus red. Option [[Cl^-]] does not react with sodium hydroxide. Option [[Na^+]] does not react with it either.
""", "Page 129")

calc("hard", P, "What mass of sodium hydroxide is needed to neutralise 4.9 g of tetraoxosulphate (VI) acid? (H = 1, O = 16, Na = 23, S = 32)\n\n[[2NaOH(aq) + H2SO4(aq) -> Na2SO4(aq) + 2H2O(l)]]",
     "4.0 g", ["2.0 g", "8.0 g", "1.0 g"], "C", r"""
Moles of acid $= \dfrac{4.9}{98} = 0.05$

Moles of [[NaOH]] $= 2 \times 0.05 = 0.10$

Mass $= 0.10 \times 40 = 4.0$ g

Option 2.0 g uses a mole ratio of 1 : 1. Option 8.0 g doubles the moles twice. Option 1.0 g halves the moles instead of doubling them.
""", Q(2 * F("4.9") / Mr("H2SO4") * Mr("NaOH"), "g"), [Q(2, "g"), Q(8, "g"), Q(1, "g")])

idea("hard", W, "Equal volumes of 0.1 $\\text{mol/dm}^3$ hydrochloric acid and 0.1 $\\text{mol/dm}^3$ ethanoic acid are neutralised with sodium hydroxide. Which statement is true?",
     "Both need the same amount of sodium hydroxide", ["Hydrochloric acid needs more, because it is stronger", "Ethanoic acid needs more, because it is weaker", "Ethanoic acid needs none, because it is hardly ionised"], "D", r"""
Both acids give one [[H^+]] per molecule and have the same number of moles. As the alkali removes [[H^+]] ions, more ethanoic acid molecules **ionise**, until all of them have reacted.

Option Hydrochloric acid needs more, because it is stronger mixes up strength with the amount of acid. Option Ethanoic acid needs more, because it is weaker makes the same mistake the other way. Option Ethanoic acid needs none, because it is hardly ionised forgets that the molecules go on ionising.
""", "Pages 125-129")

idea("hard", H, "Which list puts these 0.1 $\\text{mol/dm}^3$ solutions in order of **increasing** pH?",
     "[[HCl]], [[CH3COOH]], [[NaCl]], [[NaOH]]", ["[[CH3COOH]], [[HCl]], [[NaCl]], [[NaOH]]", "[[NaOH]], [[NaCl]], [[CH3COOH]], [[HCl]]", "[[HCl]], [[NaCl]], [[CH3COOH]], [[NaOH]]"], "A", r"""
The lowest pH belongs to the most acidic solution. The strong acid [[HCl]] has a pH of 1 and the weak acid [[CH3COOH]] about 3. The salt [[NaCl]] is neutral, 7, and the strong alkali [[NaOH]] is 13.

Option [[CH3COOH]], [[HCl]], [[NaCl]], [[NaOH]] puts the weak acid below the strong one. Option [[NaOH]], [[NaCl]], [[CH3COOH]], [[HCl]] is the order of **decreasing** pH. Option [[HCl]], [[NaCl]], [[CH3COOH]], [[NaOH]] puts a neutral salt below an acid.
""", "Pages 125-131")

idea("hard", W, "Which words correctly describe a 0.001 $\\text{mol/dm}^3$ solution of **hydrochloric acid**?",
     "Strong and dilute", ["Strong and concentrated", "Weak and dilute", "Weak and concentrated"], "B", r"""
**Strong** means that the acid is completely ionised, which is always true of hydrochloric acid in water. **Dilute** means that there is little acid in a lot of water, and 0.001 $\text{mol/dm}^3$ is very little.

Option Strong and concentrated is wrong because a concentrated solution holds many moles in each $\text{dm}^3$. Option Weak and dilute mixes up "weak" with "dilute". Adding water does not make [[HCl]] a weak acid. Option Weak and concentrated has both words wrong.
""", "Pages 125-126")

paper.write(sys.argv[1])
