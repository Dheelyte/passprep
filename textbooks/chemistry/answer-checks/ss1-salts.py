r"""SS1 Salts questions (Essential Chemistry, Chapter 7, pages 132-141). Pages 136-137 are missing from the scan; insoluble salts follow WAEC syllabus 6 and page 133.

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss1-salts.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Acids, Bases and Salts")
calc, idea = paper.calc, paper.idea
T, W = "Types and preparation of salts", "Water of crystallisation, deliquescence and efflorescence"
g, pc = lambda v: Q(v, "g"), lambda v: Q(v, "%")

# ======================= EASY =======================
idea("easy", T, "Which of these compounds is a **salt**?",
     "[[KNO3]]", ["[[KOH]]", "[[HNO3]]", "[[K2O]]"], "A", r"""
A salt is formed when a metal or ammonium ion takes the place of the hydrogen in an acid. [[KNO3]] comes from [[HNO3]].

Option [[KOH]] is an alkali. Option [[HNO3]] is an acid. Option [[K2O]] is a basic oxide.
""", "Page 132")

idea("easy", T, "Which acid is added to sodium hydroxide to make **sodium chloride**?",
     "Hydrochloric acid", ["Tetraoxosulphate (VI) acid", "Trioxonitrate (V) acid", "Ethanoic acid"], "B", r"""
The acid must supply the chloride ion:

[[NaOH(aq) + HCl(aq) -> NaCl(aq) + H2O(l)]]

Option Tetraoxosulphate (VI) acid gives sodium tetraoxosulphate (VI). Option Trioxonitrate (V) acid gives sodium trioxonitrate (V). Option Ethanoic acid gives sodium ethanoate.
""", "Pages 134-135")

idea("easy", W, "What is the water that is chemically held in crystals such as [[CuSO4.5H2O]] called?",
     "Water of crystallisation", ["Distilled water", "Hard water", "Lime water"], "C", r"""
Many salts form crystals with a fixed number of water molecules. This is their **water of crystallisation**.

Option Distilled water is water purified by distillation. Option Hard water contains dissolved calcium or magnesium salts. Option Lime water is a solution of calcium hydroxide.
""", "Page 138")

idea("easy", T, "Which of these salts does **not** dissolve in water?",
     "[[AgCl]]", ["[[NaCl]]", "[[KNO3]]", "[[NH4Cl]]"], "D", r"""
Most chlorides are soluble. **Silver chloride**, [[AgCl]], is one of the few that are not.

Option [[NaCl]] is soluble, like all common sodium salts. Option [[KNO3]] is soluble, like all trioxonitrates (V). Option [[NH4Cl]] is soluble, like all common ammonium salts.
""", "Pages 133-134")

idea("easy", W, "A few drops of a colourless liquid turn white anhydrous copper (II) tetraoxosulphate (VI) **blue**. What does this show?",
     "The liquid contains water", ["The liquid is an alkali", "The liquid contains copper", "The liquid is a salt"], "A", r"""
The white powder takes up water and turns back into blue crystals, [[CuSO4.5H2O]]. This is a test for **water**.

Option The liquid is an alkali is shown by red litmus turning blue, not by this test. Option The liquid contains copper is wrong because the copper is in the powder already. Option The liquid is a salt can't be shown by this test.
""", "Page 138")

idea("easy", W, "Pellets of sodium hydroxide left in an open dish slowly turn into a small pool of liquid. What is this behaviour called?",
     "Deliquescence", ["Efflorescence", "Sublimation", "Precipitation"], "B", r"""
A **deliquescent** substance takes so much water vapour from the air that it dissolves in it.

Option Efflorescence is the opposite, when crystals **lose** water to the air. Option Sublimation is a change from solid straight to gas. Option Precipitation is the forming of a solid when two solutions are mixed.
""", "Page 140")

idea("easy", T, "Which of these is an **acid salt**?",
     "[[NaHSO4]]", ["[[Na2SO4]]", "[[NaCl]]", "[[K2CO3]]"], "C", r"""
An acid salt still contains hydrogen that a metal can replace. In [[NaHSO4]], only one of the two hydrogen atoms of [[H2SO4]] has been replaced.

Option [[Na2SO4]] is a normal salt, because both hydrogen atoms have been replaced. Option [[NaCl]] is a normal salt of hydrochloric acid. Option [[K2CO3]] is a normal salt of trioxocarbonate (IV) acid.
""", "Page 132")

idea("easy", T, "Two clear solutions are mixed and a white **solid** appears at once. What is this process called?",
     "Precipitation", ["Evaporation", "Distillation", "Filtration"], "D", r"""
Ions from the two solutions join to form an insoluble salt, the **precipitate**.

Option Evaporation leaves a solid only after the water has gone. Option Distillation separates a liquid from a solution by boiling and cooling. Option Filtration is the next step, used to collect the solid.
""", "Page 133")

# ======================= MEDIUM =======================
idea("medium", T, "Which method gives crystals of copper (II) tetraoxosulphate (VI) from **copper (II) oxide**?",
     "Add excess oxide to warm dilute acid, filter, then evaporate and cool", ["Add the oxide to water, filter, then evaporate and cool", "Add excess acid to the oxide, then heat strongly to dryness", "Mix the oxide with sodium chloride solution and filter"], "A", r"""
[[CuO(s) + H2SO4(aq) -> CuSO4(aq) + H2O(l)]]

The excess oxide does not dissolve, so it is filtered off. The blue solution is evaporated until it is concentrated, then cooled to give crystals.

Option Add the oxide to water, filter, then evaporate and cool gives nothing, because the oxide does not dissolve in water. Option Add excess acid to the oxide, then heat strongly to dryness leaves acid with the salt and drives off its water of crystallisation. Option Mix the oxide with sodium chloride solution and filter gives no reaction.
""", "Page 134")

idea("medium", T, "When a salt is made from an acid and an **insoluble** base, the base is added until some is left over. Why?",
     "To make sure that all the acid is used up", ["To make the reaction start", "To dry the salt", "To turn the salt into an acid salt"], "B", r"""
Acid left in the solution would spoil the crystals. Extra base is easy to remove, because it is insoluble and can be **filtered** off.

Option To make the reaction start is wrong because it starts as soon as the first base is added. Option To dry the salt is done later, between filter papers. Option To turn the salt into an acid salt needs extra **acid**, not extra base.
""", "Page 134")

idea("medium", T, "Which pair of solutions would you mix to make **barium tetraoxosulphate (VI)**, an insoluble salt?",
     "[[BaCl2]] and [[Na2SO4]]", ["[[BaCl2]] and [[NaCl]]", "[[Ba(NO3)2]] and [[KCl]]", "[[NaCl]] and [[K2SO4]]"], "C", r"""
One solution must supply [[Ba^2+]] and the other [[SO4^2-]]:

[[BaCl2(aq) + Na2SO4(aq) -> BaSO4(s) + 2NaCl(aq)]]

Option [[BaCl2]] and [[NaCl]] has no [[SO4^2-]] ions. Option [[Ba(NO3)2]] and [[KCl]] has none either. Option [[NaCl]] and [[K2SO4]] has no [[Ba^2+]] ions.
""", "Pages 133-134")

calc("medium", W, "28.6 g of washing soda, [[Na2CO3.10H2O]], is left in dry air until it has all changed to [[Na2CO3.H2O]]. What mass is left? (H = 1, C = 12, O = 16, Na = 23)",
     "12.4 g", ["10.6 g", "16.2 g", "25.7 g"], "D", r"""
Moles $= \dfrac{28.6}{286} = 0.1$

The new solid has a relative mass of $106 + 18 = 124$, so its mass is $0.1 \times 124 = 12.4$ g.

Option 10.6 g is the mass if **all** the water were lost. Option 16.2 g is the mass of water lost. Option 25.7 g takes away one-tenth of the mass of the crystals, but nine of the ten water molecules are lost.
""", g(F("28.6") / Mr("Na2CO3.10H2O") * Mr("Na2CO3.H2O")), [g(F("10.6")), g(F("16.2")), g(F("28.6") * F(9, 10))], rounded=True)

idea("medium", T, "Sodium chloride is made by adding hydrochloric acid to sodium hydroxide solution. Why is an **indicator** used?",
     "To show when the alkali has just been neutralised", ["To make the reaction faster", "To make the salt insoluble", "To take away the water that is formed"], "A", r"""
Both solutions are colourless, and extra acid or alkali can't be filtered off. The indicator changes colour at the **end point**, when neither is in excess.

Option To make the reaction faster is wrong because neutralisation is already very fast. Option To make the salt insoluble is wrong because sodium chloride stays dissolved. Option To take away the water that is formed is done later, by evaporation.
""", "Pages 134-135")

idea("medium", T, "Which salt gives an **alkaline** solution when it dissolves in water?",
     "Sodium trioxocarbonate (IV)", ["Sodium chloride", "Ammonium chloride", "Potassium trioxonitrate (V)"], "B", r"""
This salt comes from a strong base, [[NaOH]], and a weak acid, [[H2CO3]]. Some of its [[CO3^2-]] ions react with water and form [[OH^-]] ions:

[[CO3^2-(aq) + H2O(l) <=> HCO3^-(aq) + OH^-(aq)]]

Option Sodium chloride comes from a strong acid and a strong base, so it is neutral. Option Ammonium chloride comes from a strong acid and a weak base, so it is acidic. Option Potassium trioxonitrate (V) also comes from a strong acid and a strong base.
""", "Page 132")

idea("medium", W, "Which substance is suitable for **drying ammonia** gas?",
     "Quicklime", ["Concentrated tetraoxosulphate (VI) acid", "Phosphorus (V) oxide", "Fused calcium chloride"], "C", r"""
Ammonia is alkaline, so its drying agent must not be acidic. **Quicklime**, [[CaO]], is a base. It takes up water but does not react with ammonia.

Option Concentrated tetraoxosulphate (VI) acid reacts with ammonia and forms a salt. Option Phosphorus (V) oxide is acidic and also reacts with it. Option Fused calcium chloride combines with ammonia to form a new compound.
""", "Pages 140-141")

calc("medium", W, "What is the percentage by mass of water in gypsum, [[CaSO4.2H2O]]? (H = 1, O = 16, S = 32, Ca = 40)",
     r"$20.9\%$", [r"$10.5\%$", r"$26.5\%$", r"$79.1\%$"], "D", r"""
Relative mass of gypsum $= 136 + 36 = 172$

$\dfrac{36}{172} \times 100 = 20.9\%$

Option $10.5\%$ counts only one water molecule. Option $26.5\%$ divides by 136, the mass **without** the water. Option $79.1\%$ is the percentage of calcium tetraoxosulphate (VI).
""", pc(F(3600) / Mr("CaSO4.2H2O")), [pc(F(1800) / Mr("CaSO4.2H2O")), pc(F(3600) / Mr("CaSO4")), pc(100 * Mr("CaSO4") / Mr("CaSO4.2H2O"))], rounded=True)

idea("medium", T, r"Potash alum is $\mathrm{KAl(SO_4)_2 \cdot 12H_2O}$. Why is it called a **double** salt?",
     "It gives two different positive ions in water", ["It contains two kinds of water", "It is made from two different acids", "It has twice the mass of other salts"], "A", r"""
In water, potash alum gives [[K^+]] and [[Al^3+]] ions as well as [[SO4^2-]] ions. It is formed when two simple salts crystallise **together**.

Option It contains two kinds of water is wrong because all the water is the same. Option It is made from two different acids is wrong because its only negative ion comes from one acid, [[H2SO4]]. Option It has twice the mass of other salts is wrong because the name has nothing to do with mass.
""", "Page 133")

idea("medium", W, "A small packet is put into a box to keep a new camera **dry**. Which substance is best for the packet?",
     "Silica gel", ["Washing soda crystals", "Powdered chalk", "Table sugar"], "B", r"""
**Silica gel** takes water vapour from the air and stays solid, so it is a good drying agent.

Option Washing soda crystals are efflorescent, so they would give out water. Option Powdered chalk takes up hardly any water vapour. Option Table sugar takes up little water and becomes sticky, and it attracts insects.
""", "Pages 140-141")

idea("medium", T, "Dilute tetraoxosulphate (VI) acid is added to lumps of marble, [[CaCO3]]. The reaction starts and then soon **stops**. Why?",
     "A layer of insoluble salt covers the marble", ["All the marble has dissolved", "Marble does not react with acids", "The carbon (IV) oxide neutralises the acid"], "C", r"""
[[CaCO3(s) + H2SO4(aq) -> CaSO4(s) + H2O(l) + CO2(g)]]

Calcium tetraoxosulphate (VI) hardly dissolves. It **coats** the marble, and the acid can't reach it any more.

Option All the marble has dissolved is wrong because lumps are still there. Option Marble does not react with acids is wrong because it reacts well with dilute hydrochloric acid. Option The carbon (IV) oxide neutralises the acid is wrong because this gas is itself acidic, and it escapes.
""", "Pages 134 and 155")

# ======================= HARD =======================
calc("hard", W, r"5.56 g of green crystals, $\mathrm{FeSO_4 \cdot xH_2O}$, is heated gently until 3.04 g of anhydrous salt is left. What is $x$? (H = 1, O = 16, S = 32, Fe = 56)",
     "7", ["14", "4", "1"], "D", r"""
Moles of [[FeSO4]] $= \dfrac{3.04}{152} = 0.02$

Moles of water $= \dfrac{5.56 - 3.04}{18} = \dfrac{2.52}{18} = 0.14$

$x = \dfrac{0.14}{0.02} = 7$

Option 14 comes from the 0.14 mole of water alone. Option 4 divides the mass of the **crystals**, 5.56 g, by 152 to find the moles of salt. Option 1 divides the masses 2.52 and 3.04 and rounds off.
""", F("2.52") / 18 / (F("3.04") / Mr("FeSO4")), [F(14), F("2.52") / 18 / (F("5.56") / Mr("FeSO4")), F("2.52") / F("3.04")], rounded=True)

idea("hard", T, "Anhydrous iron (III) chloride is made by passing **dry chlorine over hot iron**, not by evaporating its solution. Why?",
     "The salt reacts with water when its solution is heated", ["Iron (III) chloride does not dissolve in water", "The solution contains no chloride ions", "Iron (III) chloride is a gas at room temperature"], "A", r"""
When the solution is heated, iron (III) chloride is **hydrolysed**. Hydrogen chloride escapes and iron (III) hydroxide is left:

[[FeCl3(aq) + 3H2O(l) -> Fe(OH)3(s) + 3HCl(g)]]

Option Iron (III) chloride does not dissolve in water is wrong because it is very soluble. Option The solution contains no chloride ions is wrong because the salt gives [[Fe^3+]] and [[Cl^-]] ions in water. Option Iron (III) chloride is a gas at room temperature is wrong because it is a dark solid.
""", "Pages 132-135")

calc("hard", T, "6.5 g of zinc is dissolved in excess dilute tetraoxosulphate (VI) acid. What is the greatest mass of [[ZnSO4.7H2O]] crystals that can be made? (H = 1, O = 16, S = 32, Zn = 65)",
     "28.7 g", ["16.1 g", "12.6 g", "19.1 g"], "B", r"""
Moles of zinc $= \dfrac{6.5}{65} = 0.1$, which gives 0.1 mole of the salt.

Relative mass of [[ZnSO4.7H2O]] $= 161 + 126 = 287$, so the mass is $0.1 \times 287 = 28.7$ g.

Option 16.1 g leaves out the water of crystallisation. Option 12.6 g is the mass of the water alone. Option 19.1 g adds the masses of zinc and water, and leaves out the [[SO4]].
""", g(F("0.1") * Mr("ZnSO4.7H2O")), [g(F("16.1")), g(F("12.6")), g(F("6.5") + F("12.6"))])

idea("hard", T, "A solution of salt X gives a **white precipitate** with silver trioxonitrate (V) solution. When X is warmed with sodium hydroxide, it gives off **ammonia**. What is X?",
     "Ammonium chloride", ["Sodium chloride", "Ammonium trioxonitrate (V)", "Sodium trioxonitrate (V)"], "C", r"""
Ammonia comes from the **ammonium** ion. The white precipitate is silver chloride, so X contains the **chloride** ion:

[[Ag^+(aq) + Cl^-(aq) -> AgCl(s)]]

Option Sodium chloride gives the precipitate but no ammonia. Option Ammonium trioxonitrate (V) gives ammonia but no precipitate. Option Sodium trioxonitrate (V) gives neither.
""", "Pages 129 and 133")

idea("hard", T, "1 mole of sodium hydroxide is added to 1 mole of tetraoxosulphate (VI) acid in water. Which salt is formed?",
     "[[NaHSO4]]", ["[[Na2SO4]]", "[[NaHSO3]]", "[[Na2S]]"], "D", r"""
There is only enough alkali to replace **one** of the two hydrogen atoms:

[[NaOH(aq) + H2SO4(aq) -> NaHSO4(aq) + H2O(l)]]

Option [[Na2SO4]] needs 2 moles of sodium hydroxide for each mole of acid. Option [[NaHSO3]] is a salt of trioxosulphate (IV) acid, [[H2SO3]]. Option [[Na2S]] is a salt of hydrogen sulphide, [[H2S]].
""", "Page 132")

calc("hard", T, "A student makes 20 g of [[CuSO4.5H2O]] crystals from 8.0 g of copper (II) oxide and excess acid. What is the percentage yield? (H = 1, O = 16, S = 32, Cu = 64)",
     r"$80\%$", [r"$125\%$", r"$40\%$", r"$32\%$"], "A", r"""
Moles of [[CuO]] $= \dfrac{8.0}{80} = 0.1$

Greatest mass of crystals $= 0.1 \times 250 = 25$ g

Yield $= \dfrac{20}{25} \times 100 = 80\%$

Option $125\%$ compares 20 g with 16 g, the mass of the salt **without** its water. Option $40\%$ divides 8.0 g by 20 g. Option $32\%$ divides 8.0 g by 25 g.
""", pc(20 / (8 / Mr("CuO") * Mr("CuSO4.5H2O")) * 100), [pc(F(2000, 16)), pc(F(800, 20)), pc(F(800, 25))])

idea("hard", W, "Dishes of washing soda crystals and of anhydrous calcium chloride are weighed and left open to the air for a day. What happens to their **masses**?",
     "The washing soda gets lighter and the calcium chloride gets heavier", ["The washing soda gets heavier and the calcium chloride gets lighter", "Both get heavier", "Both get lighter"], "B", r"""
Washing soda is **efflorescent**. It loses most of its water of crystallisation to the air. Calcium chloride is **deliquescent**. It takes water from the air.

Option The washing soda gets heavier and the calcium chloride gets lighter has them the wrong way round. Option Both get heavier is true only if both take up water. Option Both get lighter is true only if both lose water.
""", "Page 140")

paper.write(sys.argv[1])
