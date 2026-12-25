r"""SS3 Tests for ions and gases questions (Essential Chemistry, Chapter 27, pages 471-474).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss3-tests-for-ions-and-gases.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Chemical Analysis")
calc, idea = paper.calc, paper.idea
C, A, G = "Tests for cations", "Tests for anions", "Tests for gases"

# ======================= EASY =======================
idea("easy", C, "A salt gives a **golden yellow** flame in a flame test. Which metal does it contain?",
     "Sodium", ["Potassium", "Calcium", "Copper"], "A", r"""
Sodium salts colour a flame **golden yellow**.

Option Potassium gives a lilac flame. Option Calcium gives a brick-red flame. Option Copper gives a green flame.
""", "Page 471")

idea("easy", C, "Sodium hydroxide solution is added to a solution of an **iron (III)** salt. What colour is the solid that forms?",
     "Reddish-brown", ["White", "Pale blue", "Dirty green"], "B", r"""
The solid is iron (III) hydroxide: [[Fe^3+ + 3OH^- -> Fe(OH)3]]

Option White is the colour of the hydroxides of zinc, aluminium and calcium. Option Pale blue is the colour of copper (II) hydroxide. Option Dirty green is the colour of iron (II) hydroxide.
""", "Page 473")

idea("easy", G, "What is seen when water is added to **anhydrous** copper (II) tetraoxosulphate (VI)?",
     "It changes from white to blue", ["It changes from blue to pink", "It changes from green to black", "It changes from yellow to white"], "C", r"""
The white powder takes up water to form **blue** crystals, so it is used to test for water.

[[CuSO4 + 5H2O -> CuSO4.5H2O]]

Option It changes from blue to pink describes cobalt (II) chloride paper. Option It changes from green to black happens when copper (II) trioxocarbonate (IV) is heated. Option It changes from yellow to white is seen when hot zinc oxide cools.
""", "Page 472")

idea("easy", A, "A salt **fizzes** with dilute hydrochloric acid, and the gas turns lime water milky. Which ion does the salt contain?",
     "[[CO3^2-]]", ["[[Cl^-]]", "[[SO4^2-]]", "[[NO3^-]]"], "D", r"""
The gas is carbon (IV) oxide, which a **trioxocarbonate (IV)** gives with an acid:

[[CO3^2- + 2H^+ -> CO2 + H2O]]

Option [[Cl^-]] gives no gas with dilute acid. Option [[SO4^2-]] gives no gas with dilute acid. Option [[NO3^-]] gives no gas with dilute acid either.
""", "Page 474")

idea("easy", C, "A few drops of sodium hydroxide solution are added to **copper (II)** tetraoxosulphate (VI) solution. What is seen?",
     "A pale blue solid", ["A black solid", "A reddish-brown solid", "A colourless gas"], "A", r"""
Copper (II) hydroxide forms: [[Cu^2+ + 2OH^- -> Cu(OH)2]]

Option A black solid is copper (II) oxide, which forms only on heating. Option A reddish-brown solid forms with iron (III) ions. Option A colourless gas, ammonia, forms when an ammonium salt is warmed with an alkali.
""", "Page 473")

idea("easy", G, "A gas is **reddish-brown**, has a choking smell and turns damp blue litmus paper red. Which gas is it?",
     "Nitrogen (IV) oxide", ["Carbon (IV) oxide", "Ammonia", "Hydrogen sulphide"], "B", r"""
**Nitrogen (IV) oxide** is the common gas with this colour, and it is acidic.

Option Carbon (IV) oxide is colourless and has no smell. Option Ammonia is colourless and turns red litmus blue. Option Hydrogen sulphide is colourless and smells of rotten eggs.
""", "Page 472")

idea("easy", A, "Which solution is added, with dilute trioxonitrate (V) acid, to test for **chloride** ions?",
     "Silver trioxonitrate (V)", ["Barium chloride", "Sodium hydroxide", "Lime water"], "C", r"""
Silver ions and chloride ions form a **white solid**: [[Ag^+ + Cl^- -> AgCl]]

Option Barium chloride is used to test for tetraoxosulphate (VI) ions. Option Sodium hydroxide is used to test for metal ions. Option Lime water is used to test for carbon (IV) oxide.
""", "Page 474")

idea("easy", C, "What does **qualitative analysis** of a salt tell us?",
     "Which ions are in it", ["How much of it there is", "How much it costs", "How fast it dissolves"], "D", r"""
Qualitative analysis finds out **what** is present. Quantitative analysis, such as titration, finds out how much.

Option How much of it there is comes from quantitative analysis. Option How much it costs is not a chemical test. Option How fast it dissolves is a rate, not a test for ions.
""", "Page 471")

# ======================= MEDIUM =======================
idea("medium", C, "A solution gives a white solid with sodium hydroxide solution, and the solid **dissolves in excess**. With aqueous ammonia it gives a white solid that does **not** dissolve in excess. Which ion could it contain?",
     "[[Al^3+]]", ["[[Zn^2+]]", "[[Ca^2+]]", "[[Fe^2+]]"], "A", r"""
Aluminium hydroxide is **amphoteric**, so it dissolves in excess sodium hydroxide. Aqueous ammonia is too weak an alkali to dissolve it.

Option [[Zn^2+]] gives a solid that dissolves in excess of both. Option [[Ca^2+]] gives a solid that does not dissolve in excess sodium hydroxide. Option [[Fe^2+]] gives a dirty green solid.
""", "Page 473")

idea("medium", C, "Which reagent, added until it is in **excess**, tells zinc ions from aluminium ions?",
     "Aqueous ammonia", ["Sodium hydroxide solution", "Dilute hydrochloric acid", "Dilute trioxonitrate (V) acid"], "B", r"""
Both ions give a white solid with ammonia. Only **zinc** hydroxide dissolves in excess, because it forms a complex ion with ammonia.

Option Sodium hydroxide solution dissolves both hydroxides in excess. Option Dilute hydrochloric acid gives no solid with either ion. Option Dilute trioxonitrate (V) acid gives no solid with either ion.
""", "Page 473")

idea("medium", C, "A **blood-red** colour appears when potassium thiocyanate solution is added to a solution. Which ion is present?",
     "[[Fe^3+]]", ["[[Fe^2+]]", "[[Cu^2+]]", "[[Pb^2+]]"], "C", r"""
Iron (III) ions form a blood-red complex ion with thiocyanate ions. This confirms **iron (III)**.

Option [[Fe^2+]] gives no red colour with thiocyanate. Option [[Cu^2+]] gives a deep blue solution with excess ammonia. Option [[Pb^2+]] gives a yellow solid with potassium iodide.
""", "Page 474")

idea("medium", C, "Potassium iodide solution is added to **lead (II)** trioxonitrate (V) solution. What is seen?",
     "A bright yellow solid", ["A black solid", "A white solid", "A deep blue solution"], "D", r"""
Lead (II) iodide is a bright yellow solid that does not dissolve in cold water: [[Pb^2+ + 2I^- -> PbI2]]

Option A black solid, lead (II) sulphide, forms with hydrogen sulphide. Option A white solid forms with chloride ions. Option A deep blue solution forms when excess ammonia is added to copper (II) ions.
""", "Page 473")

idea("medium", A, "Acidified silver trioxonitrate (V) solution gives a **yellow** solid that does not dissolve in aqueous ammonia. Which ion is present?",
     "[[I^-]]", ["[[Cl^-]]", "[[CO3^2-]]", "[[NO3^-]]"], "A", r"""
The solid is silver **iodide**: [[Ag^+ + I^- -> AgI]]

Option [[Cl^-]] gives a white solid that dissolves in ammonia. Option [[CO3^2-]] is destroyed by the acid and leaves no solid. Option [[NO3^-]] gives no solid, because all trioxonitrates (V) are soluble.
""", "WAEC syllabus, 10.0 (tests for halide ions)")

idea("medium", A, "In the test for tetraoxosulphate (VI) ions with barium chloride, **dilute hydrochloric acid** is also added. Why?",
     "To stop trioxocarbonate (IV) ions from giving a white solid", ["To make the white solid dissolve", "To give chloride ions for the solid", "To warm the solution"], "B", r"""
Barium trioxocarbonate (IV) and barium trioxosulphate (IV) are also white, but they **dissolve in the acid**. Only barium tetraoxosulphate (VI) is left.

Option To make the white solid dissolve is wrong because barium tetraoxosulphate (VI) does not dissolve in acid. Option To give chloride ions for the solid is wrong because the solid contains no chloride. Option To warm the solution is not the purpose of the acid.
""", "Page 474")

idea("medium", G, "A gas puts out a burning splint. It does not change damp litmus paper or lime water. Which gas is it most likely to be?",
     "Nitrogen", ["Oxygen", "Hydrogen", "Carbon (IV) oxide"], "C", r"""
**Nitrogen** is neutral, does not burn and does not support burning. It has no simple positive test.

Option Oxygen makes a splint burn more brightly. Option Hydrogen burns with a pop. Option Carbon (IV) oxide turns lime water milky.
""", "Page 472")

idea("medium", C, "A white salt leaves a solid that is **yellow when hot and white when cold**. Which metal ion did the salt contain?",
     "[[Zn^2+]]", ["[[Pb^2+]]", "[[Cu^2+]]", "[[Ca^2+]]"], "D", r"""
The solid is **zinc oxide**, which has this colour change.

Option [[Pb^2+]] leaves lead (II) oxide, which is reddish-brown when hot and yellow when cold. Option [[Cu^2+]] leaves black copper (II) oxide. Option [[Ca^2+]] leaves calcium oxide, which is white both hot and cold.
""", "Page 471")

idea("medium", A, "A salt is warmed with dilute acid. The gas has a choking smell and turns **orange** potassium heptaoxodichromate (VI) paper **green**. Which ion does the salt contain?",
     "[[SO3^2-]]", ["[[SO4^2-]]", "[[CO3^2-]]", "[[Cl^-]]"], "A", r"""
The gas is sulphur (IV) oxide, a reducing agent, so the salt is a **trioxosulphate (IV)**:

[[SO3^2- + 2H^+ -> SO2 + H2O]]

Option [[SO4^2-]] gives no gas with dilute acid. Option [[CO3^2-]] gives carbon (IV) oxide, which has no smell and does not change the paper. Option [[Cl^-]] gives no gas with dilute acid.
""", "Page 474")

idea("medium", C, "Before a flame test, the platinum wire is dipped in concentrated hydrochloric acid and heated. Then it is dipped in the acid again before it touches the salt. Why?",
     "To clean the wire and form chlorides, which vaporise easily", ["To make the wire melt in the flame", "To give the flame a green colour", "To stop the salt from getting hot"], "B", r"""
The first dip removes anything left from earlier tests. The second helps the salt to form a **chloride**, which turns to vapour easily and colours the flame.

Option To make the wire melt in the flame is wrong because platinum has a very high melting point. Option To give the flame a green colour is wrong because the acid itself gives no colour. Option To stop the salt from getting hot is wrong because the salt must be hot to give a colour.
""", "Page 471")

idea("medium", G, "Two gases are colourless, and both turn damp blue litmus paper red. One gives **dense white fumes** with ammonia and the other has no smell. What are they?",
     "Hydrogen chloride and carbon (IV) oxide", ["Ammonia and oxygen", "Chlorine and nitrogen (IV) oxide", "Hydrogen and nitrogen"], "C", r"""
**Hydrogen chloride** and ammonia form white fumes: [[HCl + NH3 -> NH4Cl]]

**Carbon (IV) oxide** is weakly acidic and has no smell.

Option Ammonia and oxygen is wrong because ammonia is alkaline and oxygen is neutral. Option Chlorine and nitrogen (IV) oxide are both coloured gases. Option Hydrogen and nitrogen are both neutral.
""", "Page 472")

# ======================= HARD =======================
idea("hard", C, "The dirty green solid made from iron (II) ions and sodium hydroxide solution turns **brown** at the top after some time in the test tube. Why?",
     "Air oxidises iron (II) hydroxide to iron (III) hydroxide", ["Iron (II) hydroxide breaks down to iron", "Sodium hydroxide reduces the iron (II) ions", "Carbon (IV) oxide turns the solid into iron (II) trioxocarbonate (IV)"], "D", r"""
Oxygen reaches the top first:

[[4Fe(OH)2 + O2 + 2H2O -> 4Fe(OH)3]]

**Iron (III) hydroxide** is reddish-brown.

Option Iron (II) hydroxide breaks down to iron is wrong because no metal forms here. Option Sodium hydroxide reduces the iron (II) ions is wrong because it is not a reducing agent. Option Carbon (IV) oxide turns the solid into iron (II) trioxocarbonate (IV) does not explain the brown colour of iron (III).
""", "Page 473")

idea("hard", C, "Salt X is white and dissolves in water.\n\n- Its flame colour is brick red.\n- Sodium hydroxide solution gives a white solid that does not dissolve in excess.\n- Acidified silver trioxonitrate (V) gives a white solid that dissolves in ammonia.\n\nWhat is X?",
     "Calcium chloride", ["Zinc chloride", "Calcium trioxonitrate (V)", "Sodium chloride"], "A", r"""
The flame and the hydroxide show **calcium** ions. The silver test shows **chloride** ions.

Option Zinc chloride gives a solid that dissolves in excess sodium hydroxide. Option Calcium trioxonitrate (V) gives no solid with silver trioxonitrate (V). Option Sodium chloride gives a yellow flame and no solid with sodium hydroxide.
""", "Pages 471-474")

idea("hard", A, "How can **sodium trioxocarbonate (IV)** solution be told from **sodium hydrogen trioxocarbonate (IV)** solution?",
     "Add cold magnesium tetraoxosulphate (VI) solution", ["Add dilute hydrochloric acid", "Carry out a flame test", "Dip in damp red litmus paper"], "B", r"""
Trioxocarbonate (IV) ions give a **white solid at once** in the cold: [[Mg^2+ + CO3^2- -> MgCO3]]

Magnesium hydrogen trioxocarbonate (IV) is soluble, so the other solution gives a solid only when it is heated.

Option Add dilute hydrochloric acid gives carbon (IV) oxide with both. Option Carry out a flame test gives a yellow flame with both. Option Dip in damp red litmus paper turns the paper blue in both, because both are alkaline.
""", "WAEC syllabus, 10.0 (tests for anions)")

idea("hard", C, "Lead (II) ions and aluminium ions behave in the same way with sodium hydroxide solution and with aqueous ammonia. Which reagent tells them **apart**?",
     "Dilute tetraoxosulphate (VI) acid", ["More sodium hydroxide solution", "More aqueous ammonia", "Dilute trioxonitrate (V) acid"], "C", r"""
Only lead (II) ions give a white solid: [[Pb^2+ + SO4^2- -> PbSO4]]

Aluminium tetraoxosulphate (VI) is soluble.

Option More sodium hydroxide solution dissolves both hydroxides. Option More aqueous ammonia dissolves neither hydroxide. Option Dilute trioxonitrate (V) acid gives no solid with either ion.
""", "Pages 472-473")

idea("hard", G, "A mixture of gases contains sulphur (IV) oxide. How can you show that it **also** contains carbon (IV) oxide?",
     "Pass it through acidified potassium tetraoxomanganate (VII), and then through lime water", ["Pass it straight into lime water", "Hold damp blue litmus paper in it", "Pass it through lime water, and then hold a lighted splint in it"], "D", r"""
**Both** gases turn lime water milky. Acidified potassium tetraoxomanganate (VII) removes the sulphur (IV) oxide by oxidising it. If the lime water still turns milky, carbon (IV) oxide is present.

Option Pass it straight into lime water does not show which gas made it milky. Option Hold damp blue litmus paper in it gives red with either gas. Option Pass it through lime water, and then hold a lighted splint in it is no help, because the lime water removes both gases.
""", "Page 472")

idea("hard", C, "A pale green salt is dissolved in water.\n\n- Cold sodium hydroxide solution gives a dirty green solid.\n- On warming, a gas that turns damp red litmus paper blue is given off.\n- Barium chloride and dilute hydrochloric acid give a white solid.\n\nWhich ions does the salt contain?",
     "[[Fe^2+]], [[NH4^+]] and [[SO4^2-]]", ["[[Fe^3+]], [[NH4^+]] and [[SO4^2-]]", "[[Fe^2+]], [[Na^+]] and [[SO4^2-]]", "[[Cu^2+]], [[NH4^+]] and [[Cl^-]]"], "A", r"""
The dirty green solid shows iron (II), the alkaline gas is ammonia from **ammonium** ions, and the white solid is barium **tetraoxosulphate (VI)**.

Option [[Fe^3+]], [[NH4^+]] and [[SO4^2-]] would give a reddish-brown solid. Option [[Fe^2+]], [[Na^+]] and [[SO4^2-]] would give no ammonia. Option [[Cu^2+]], [[NH4^+]] and [[Cl^-]] would give a pale blue solid, and no white solid with barium chloride.
""", "Pages 473-474")

idea("hard", A, "In the test for chloride ions, the solution is acidified with trioxonitrate (V) acid. Why is **hydrochloric acid** not used instead?",
     "It would give a white solid with silver ions by itself", ["It would not remove trioxocarbonate (IV) ions", "It would dissolve silver chloride at once", "It is a weaker acid than trioxonitrate (V) acid"], "B", r"""
Hydrochloric acid **contains chloride ions**, so every solution would seem to contain chloride.

Option It would not remove trioxocarbonate (IV) ions is wrong because any strong acid removes them. Option It would dissolve silver chloride at once is wrong because the solid does not dissolve in dilute acid. Option It is a weaker acid than trioxonitrate (V) acid is wrong because both are strong acids.
""", "Page 474")

paper.write(sys.argv[1])
