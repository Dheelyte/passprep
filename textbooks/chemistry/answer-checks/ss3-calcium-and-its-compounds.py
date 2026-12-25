r"""SS3 Calcium and its compounds questions (Essential Chemistry, Chapter 29, pages 501-510).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss3-calcium-and-its-compounds.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Metals and Their Compounds")
calc, idea = paper.calc, paper.idea
K = "Calcium and its compounds"

# ======================= EASY =======================
idea("easy", K, "What is the common name of **calcium oxide**?",
     "Quicklime", ["Slaked lime", "Limestone", "Gypsum"], "A", r"""
**Quicklime**, [[CaO]], is made by heating limestone.

Option Slaked lime is calcium hydroxide. Option Limestone is calcium trioxocarbonate (IV). Option Gypsum is hydrated calcium tetraoxosulphate (VI).
""", "Page 506")

idea("easy", K, "What is a clear solution of **calcium hydroxide** in water called?",
     "Lime water", ["Hard water", "Brine", "Distilled water"], "B", r"""
**Lime water** is used to test for carbon (IV) oxide.

Option Hard water contains dissolved calcium or magnesium salts, but it is not a solution of the hydroxide. Option Brine is sodium chloride solution. Option Distilled water contains no dissolved solids.
""", "Page 507")

idea("easy", K, "**Plaster of Paris** is made by heating which substance?",
     "Gypsum", ["Marble", "Rock salt", "Clay"], "C", r"""
Heating **gypsum** gently removes most of its water of crystallisation:

$\mathrm{2(CaSO_4 \cdot 2H_2O) \rightarrow (CaSO_4)_2 \cdot H_2O \,+\, 3H_2O}$

Option Marble is calcium trioxocarbonate (IV). Option Rock salt is sodium chloride. Option Clay is used with limestone to make cement.
""", "Page 509")

idea("easy", K, "**Cement** is made by heating limestone strongly with which substance?",
     "Clay", ["Sugar", "Common salt", "Charcoal"], "D", r"""
Limestone and **clay** form calcium trioxosilicate (IV) and calcium aluminate, which are ground into a fine powder.

Option Sugar would burn away. Option Common salt is not used to make cement. Option Charcoal is carbon and would only burn as a fuel.
""", "Page 510")

idea("easy", K, "In which part of the body is most of the **calcium** found?",
     "Bones and teeth", ["Hair and nails", "Blood and sweat", "Muscles and fat"], "A", r"""
Bones and teeth contain **calcium tetraoxophosphate (V)**, which makes them hard.

Option Hair and nails are made mostly of protein. Option Blood and sweat contain only a little calcium. Option Muscles and fat also contain very little.
""", "Page 502")

idea("easy", K, "Why do farmers add **slaked lime** to some soils?",
     "To make the soil less acidic", ["To make the soil more acidic", "To kill the crops", "To cool the soil"], "B", r"""
Slaked lime is a **base**, so it neutralises acids in the soil.

Option To make the soil more acidic is the opposite of what a base does. Option To kill the crops is not what a farmer wants. Option To cool the soil is not something that lime does.
""", "Page 508")

idea("easy", K, "What is a mixture of slaked lime, sand and water, used to join bricks, called?",
     "Mortar", ["Concrete", "Glass", "Bronze"], "C", r"""
Lime **mortar** is about one part slaked lime and three parts sand, mixed with water.

Option Concrete is cement, sand, gravel and water. Option Glass is made by melting sand with trioxocarbonates (IV). Option Bronze is an alloy of copper and tin.
""", "Page 510")

idea("easy", K, "What is the formula of **calcium hydroxide**?",
     "[[Ca(OH)2]]", ["[[CaOH]]", "[[Ca2OH]]", "[[CaO]]"], "D", r"""
A calcium ion is $\mathrm{Ca^{2+}}$ and a hydroxide ion is $\mathrm{OH^-}$, so **two** hydroxide ions are needed.

Option [[CaOH]] does not balance the charges. Option [[Ca2OH]] has the numbers the wrong way round. Option [[CaO]] is calcium oxide.
""", "Page 507")

# ======================= MEDIUM =======================
idea("medium", K, "Water is dripped onto lumps of **quicklime**. What is seen?",
     "The lumps get hot, swell and crumble to a powder", ["The lumps get cold and dissolve at once", "The lumps give off a gas that burns with a pop", "Nothing happens"], "A", r"""
Quicklime is **slaked**, and a lot of heat is given out: [[CaO + H2O -> Ca(OH)2]]

Option The lumps get cold and dissolve at once is wrong because the reaction is exothermic and the product is only slightly soluble. Option The lumps give off a gas that burns with a pop is seen with calcium metal, which gives hydrogen. Option Nothing happens is what is seen with sand.
""", "Page 507")

idea("medium", K, "How is **calcium metal** extracted?",
     "By electrolysis of molten calcium chloride", ["By heating calcium oxide with coke", "By electrolysis of calcium chloride solution", "By heating limestone in a kiln"], "B", r"""
Calcium is **too reactive** to be obtained with carbon. A little calcium fluoride is added to lower the melting point of the chloride.

Option By heating calcium oxide with coke gives calcium carbide, not the metal. Option By electrolysis of calcium chloride solution gives hydrogen at the cathode, because water is present. Option By heating limestone in a kiln gives calcium oxide.
""", "Page 504")

idea("medium", K, "Lime **mortar** slowly becomes hard after it is put between bricks. Which gas in the air takes part in this change?",
     "Carbon (IV) oxide", ["Nitrogen", "Oxygen", "Argon"], "C", r"""
The slaked lime turns into hard **calcium trioxocarbonate (IV)**: [[Ca(OH)2 + CO2 -> CaCO3 + H2O]]

Option Nitrogen does not react with slaked lime. Option Oxygen does not react with it either. Option Argon is a noble gas and is unreactive.
""", "Page 510")

idea("medium", K, "Which gas can be dried with **calcium oxide**?",
     "Ammonia", ["Hydrogen chloride", "Sulphur (IV) oxide", "Carbon (IV) oxide"], "D", r"""
Calcium oxide is a **base**. Ammonia is also basic, so the two do not react.

Option Hydrogen chloride is acidic and would react with it. Option Sulphur (IV) oxide is an acidic oxide and would react. Option Carbon (IV) oxide is also an acidic oxide.
""", "Page 507")

idea("medium", K, "Plaster of Paris is mixed with water and put round a broken arm. Why does it become **hard**?",
     "It takes up water and forms gypsum crystals again", ["It loses all its water", "It reacts with the skin", "It turns into limestone"], "A", r"""
$\mathrm{(CaSO_4)_2 \cdot H_2O \,+\, 3H_2O \rightarrow 2(CaSO_4 \cdot 2H_2O)}$

The small crystals of **gypsum** lock together.

Option It loses all its water is wrong because it takes water in. Option It reacts with the skin is wrong because it does not. Option It turns into limestone is what happens to lime mortar.
""", "Page 509")

calc("medium", K, "[[CaO + 3C -> CaC2 + CO]]\n\nWhat mass of **calcium carbide**, [[CaC2]], can be made from 28 g of calcium oxide? (C = 12, O = 16, Ca = 40)",
     "32 g", ["64 g", "14 g", "28 g"], "B", r"""
Moles of CaO $= \dfrac{28}{56} = 0.5$, and this gives 0.5 mole of $\mathrm{CaC_2}$.

Mass $= 0.5 \times 64 = 32$ g

Option 64 g is the mass of 1 mole. Option 14 g is the mass of the carbon (II) oxide. Option 28 g assumes that the mass does not change.
""", Q(F(28) / Mr("CaO") * Mr("CaC2"), "g"), [Q(Mr("CaC2"), "g"), Q(F(28) / Mr("CaO") * Mr("CO"), "g"), Q(28, "g")])

idea("medium", K, "Small pieces of calcium and magnesium are put into **cold water**. What is seen?",
     "Calcium gives a steady stream of bubbles, but magnesium hardly reacts", ["Magnesium gives a steady stream of bubbles, but calcium hardly reacts", "Both catch fire at once", "Neither gives any bubbles"], "C", r"""
Reactivity **increases** down Group 2: [[Ca + 2H2O -> Ca(OH)2 + H2]]

Option Magnesium gives a steady stream of bubbles, but calcium hardly reacts has the two metals the wrong way round. Option Both catch fire at once is wrong, because neither reacts so violently. Option Neither gives any bubbles is wrong because calcium does.
""", "Page 502")

idea("medium", K, "Chlorine is passed over solid **slaked lime**. Which useful product is formed?",
     "Bleaching powder", ["Plaster of Paris", "Cement", "Baking powder"], "D", r"""
**Bleaching powder** is used to bleach cloth and to kill germs in water.

Option Plaster of Paris is made from gypsum. Option Cement is made from limestone and clay. Option Baking powder contains sodium hydrogen trioxocarbonate (IV).
""", "Page 507")

idea("medium", K, "Which solution gives a **white solid** with calcium ions, and is used to confirm that they are present?",
     "Ammonium ethanedioate", ["Dilute hydrochloric acid", "Potassium trioxonitrate (V)", "Sodium chloride"], "A", r"""
**Calcium ethanedioate** does not dissolve in water: [[Ca^2+ + C2O4^2- -> CaC2O4]]

Option Dilute hydrochloric acid gives soluble calcium chloride. Option Potassium trioxonitrate (V) gives no solid, because all trioxonitrates (V) are soluble. Option Sodium chloride also gives soluble calcium chloride.
""", "Page 506")

idea("medium", K, "Which mixture makes **concrete**?",
     "Cement, sand, gravel and water", ["Slaked lime, sugar and water", "Gypsum and salt", "Clay and coal"], "B", r"""
The cement reacts with water and binds the sand and gravel into a very **strong** solid.

Option Slaked lime, sugar and water does not set into a strong solid. Option Gypsum and salt is not a building material. Option Clay and coal would be heated in a kiln, not used for building.
""", "Page 510")

idea("medium", K, "Which statement about the **solubility** of calcium hydroxide in water is correct?",
     "It is slightly soluble, and less dissolves in hot water", ["It is very soluble, and more dissolves in hot water", "It does not dissolve at all", "It dissolves only in salt water"], "C", r"""
Unlike most solids, calcium hydroxide becomes **less** soluble as the temperature rises.

Option It is very soluble, and more dissolves in hot water is true of many other solids. Option It does not dissolve at all is wrong because lime water exists. Option It dissolves only in salt water is not true.
""", "Page 507")

# ======================= HARD =======================
_gy = Mr("CaSO4.2H2O")
_lime = F("9.8") / Mr("H2SO4") * Mr("Ca(OH)2")
calc("hard", K, "[[Ca(OH)2 + H2SO4 -> CaSO4 + 2H2O]]\n\nThe soil on a farm contains 9.8 kg of tetraoxosulphate (VI) acid from acid rain. What mass of slaked lime that is **80% pure** is needed to neutralise it? (H = 1, O = 16, S = 32, Ca = 40)",
     "9.25 kg", ["7.4 kg", "5.92 kg", "18.5 kg"], "D", r"""
98 kg of $\mathrm{H_2SO_4}$ needs 74 kg of $\mathrm{Ca(OH)_2}$, so 9.8 kg needs 7.4 kg.

Only 80% of the slaked lime is $\mathrm{Ca(OH)_2}$, so the mass needed is $\dfrac{7.4}{0.80} = 9.25$ kg.

Option 7.4 kg is enough only if the slaked lime is pure. Option 5.92 kg multiplies by 0.80 instead of dividing. Option 18.5 kg uses 2 moles of slaked lime for each mole of acid.
""", Q(_lime / F("0.8"), "kg"), [Q(_lime, "kg"), Q(_lime * F("0.8"), "kg"), Q(2 * _lime / F("0.8"), "kg")])

_ng = F("34.4") / _gy
calc("hard", K, "$\\mathrm{2(CaSO_4 \\cdot 2H_2O) \\rightarrow (CaSO_4)_2 \\cdot H_2O \\,+\\, 3H_2O}$\n\nWhat mass of **plaster of Paris** is made from 34.4 g of gypsum? (H = 1, O = 16, S = 32, Ca = 40)",
     "29.0 g", ["27.2 g", "58.0 g", "5.4 g"], "A", r"""
Moles of gypsum $= \dfrac{34.4}{172} = 0.2$, which gives 0.1 mole of plaster of Paris.

Relative molecular mass of the plaster $= (2 \times 136) + 18 = 290$

Mass $= 0.1 \times 290 = 29.0$ g

Option 27.2 g takes away all the water, which gives the anhydrous salt. Option 58.0 g uses a ratio of 1 : 1. Option 5.4 g is the mass of the water that is lost.
""", Q(_ng / 2 * (2 * Mr("CaSO4") + 18), "g"), [Q(_ng * Mr("CaSO4"), "g"), Q(_ng * (2 * Mr("CaSO4") + 18), "g"), Q(_ng / 2 * 3 * 18, "g")])

calc("hard", K, "A sample of limestone is 80% calcium trioxocarbonate (IV). What volume of carbon (IV) oxide, at s.t.p., does 12.5 g of it give with excess dilute hydrochloric acid? (C = 12, O = 16, Ca = 40, molar volume = 22.4 $\\text{dm}^3$)",
     "$2.24\\text{ dm}^3$", ["$2.80\\text{ dm}^3$", "$0.56\\text{ dm}^3$", "$1.12\\text{ dm}^3$"], "B", r"""
Mass of $\mathrm{CaCO_3} = 80\%$ of 12.5 g = 10.0 g, which is 0.1 mole.

[[CaCO3 + 2HCl -> CaCl2 + H2O + CO2]]

0.1 mole of $\mathrm{CO_2}$ has a volume of $0.1 \times 22.4 = 2.24\text{ dm}^3$.

Option $2.80\text{ dm}^3$ treats the limestone as pure. Option $0.56\text{ dm}^3$ uses the 20% that is not $\mathrm{CaCO_3}$. Option $1.12\text{ dm}^3$ divides by 2, the number of moles of acid.
""", Q(F("12.5") * F("0.8") / Mr("CaCO3") * F("22.4"), "dm^3"), [Q(F("12.5") / Mr("CaCO3") * F("22.4"), "dm^3"), Q(F("12.5") * F("0.2") / Mr("CaCO3") * F("22.4"), "dm^3"), Q(F("12.5") * F("0.8") / Mr("CaCO3") / 2 * F("22.4"), "dm^3")])

idea("hard", K, "X is a white solid. When X is heated, it gives a gas that turns lime water milky and leaves a white solid, Y. Y gets hot with a little water and forms Z. What are **X, Y and Z**?",
     "X = [[CaCO3]], Y = [[CaO]], Z = [[Ca(OH)2]]", ["X = [[CaO]], Y = [[CaCO3]], Z = [[Ca(OH)2]]", "X = [[Ca(OH)2]], Y = [[CaO]], Z = [[CaCO3]]", "X = [[Na2CO3]], Y = [[Na2O]], Z = [[NaOH]]"], "C", r"""
Heat breaks down **limestone** to quicklime and carbon (IV) oxide. Quicklime is then slaked.

Option X = [[CaO]], Y = [[CaCO3]], Z = [[Ca(OH)2]] is wrong because calcium oxide does not break down on heating. Option X = [[Ca(OH)2]], Y = [[CaO]], Z = [[CaCO3]] is wrong because calcium hydroxide gives steam when heated. Option X = [[Na2CO3]], Y = [[Na2O]], Z = [[NaOH]] is wrong because sodium trioxocarbonate (IV) is not broken down by heating like this.
""", "Pages 506-508")

idea("hard", K, "Heating limestone is a reversible reaction. Why is a strong **draught of air** kept moving through a lime kiln?",
     "It carries away the carbon (IV) oxide, so the reverse reaction can't happen", ["It cools the limestone quickly", "It adds oxygen to the calcium oxide", "It turns the limestone into calcium metal"], "D", r"""
[[CaCO3 <=> CaO + CO2]]

Removing the **carbon (IV) oxide** keeps the equilibrium moving to the right until all the limestone is broken down.

Option It cools the limestone quickly would slow the reaction down. Option It adds oxygen to the calcium oxide is wrong because the oxide does not react with oxygen. Option It turns the limestone into calcium metal is not possible with air.
""", "Page 506")

idea("hard", K, "Calcium and magnesium both have two outer electrons. Why is **calcium** more reactive?",
     "Its outer electrons are further from the nucleus and easier to lose", ["Its nucleus has a smaller charge", "It has more outer electrons", "Its atoms are smaller"], "A", r"""
Calcium (2, 8, 8, 2) has one **more shell** than magnesium (2, 8, 2), so the nucleus holds the outer electrons less strongly.

Option Its nucleus has a smaller charge is wrong because calcium has 20 protons and magnesium has 12. Option It has more outer electrons is wrong because both have two. Option Its atoms are smaller is wrong because they are bigger.
""", "Page 502")

idea("hard", K, "Cement can harden **under water**, but lime mortar can't. What is the best explanation?",
     "Cement hardens by reacting with water, but lime mortar needs carbon (IV) oxide from the air", ["Lime mortar melts in water, but cement does not", "Cement contains no calcium, but lime mortar does", "Cement is lighter than water, but lime mortar is heavier"], "B", r"""
Lime mortar has to dry and take in **carbon (IV) oxide**. Cement forms hard hydrated compounds with water itself, so it is used for bridges and dams.

Option Lime mortar melts in water, but cement does not is wrong because neither melts. Option Cement contains no calcium, but lime mortar does is wrong because cement contains calcium compounds. Option Cement is lighter than water, but lime mortar is heavier is wrong because both are denser than water.
""", "Page 510")

paper.write(sys.argv[1])
