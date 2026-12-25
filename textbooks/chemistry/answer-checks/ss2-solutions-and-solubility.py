r"""SS2 Solutions, solubility and colloids questions (Essential Chemistry, Chapter 15, pages 266-273).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss2-solutions-and-solubility.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Water and Solutions")
calc, idea = paper.calc, paper.idea
S, K = "Solubility and solubility curves", "Suspensions and colloids"
g, m = lambda v: Q(v, "g"), lambda v: Q(v, "mol/dm^3")

# ======================= EASY =======================
idea("easy", S, "Sugar is stirred into water until it dissolves. What is the **sugar** called?",
     "The solute", ["The solvent", "The solution", "The filtrate"], "A", r"""
The substance that dissolves is the **solute**.

Option The solvent is the liquid that does the dissolving, here water. Option The solution is the mixture of the two. Option The filtrate is the liquid that passes through a filter paper.
""", "Page 266")

idea("easy", S, "What is a **saturated** solution?",
     "One that can't dissolve any more solute at that temperature", ["One that contains only a little solute", "One that contains no solute", "One that has just been filtered"], "B", r"""
A saturated solution holds **as much solute as it can** at that temperature, in contact with undissolved solute.

Option One that contains only a little solute is dilute. Option One that contains no solute is just the solvent. Option One that has just been filtered may be saturated or not.
""", "Page 269")

idea("easy", S, "Which solvent is best for removing a stain of **oil paint**?",
     "Kerosene", ["Cold water", "Salt water", "Vinegar"], "C", r"""
Oil paint is non-polar, so it dissolves in a non-polar solvent such as **kerosene**. The rule is 'like dissolves like'.

Option Cold water is polar and does not dissolve oil. Option Salt water is also polar. Option Vinegar is mostly water.
""", "Page 267")

idea("easy", K, "Which of these is a **suspension**?",
     "Muddy water", ["Salt water", "Sugar solution", "Vinegar"], "D", r"""
In **muddy water**, small pieces of solid are spread through the water without dissolving. They settle if the water is left to stand.

Option Salt water is a true solution. Option Sugar solution is a true solution. Option Vinegar is a solution of ethanoic acid in water.
""", "Page 267")

idea("easy", K, "Which of these is a **colloid**?",
     "Milk", ["Salt water", "Sand in water", "Air"], "A", r"""
**Milk** has tiny drops of fat spread through water. They are too small to see and they do not settle.

Option Salt water is a true solution. Option Sand in water settles quickly, so it is a suspension. Option Air is a mixture of gases, which is a true solution.
""", "Pages 267-268")

idea("easy", S, "What happens to the solubility of **most solids** in water when the temperature rises?",
     "It increases", ["It decreases", "It stays the same", "It becomes zero"], "B", r"""
Most solids, such as potassium trioxonitrate (V), dissolve **better** in hot water.

Option It decreases is true for gases and for a few solids, such as calcium hydroxide. Option It stays the same is nearly true for sodium chloride, but not for most solids. Option It becomes zero is wrong because solids do not stop dissolving when they are heated.
""", "Pages 269-271")

idea("easy", S, "What does a **solubility curve** show?",
     "How solubility changes with temperature", ["How solubility changes with time", "How volume changes with pressure", "How pH changes with volume"], "C", r"""
The **temperature** is on the horizontal axis and the solubility on the vertical axis.

Option How solubility changes with time is wrong because the solubility at one temperature does not depend on time. Option How volume changes with pressure is shown by a graph for a gas. Option How pH changes with volume is shown by a titration curve.
""", "Page 271")

idea("easy", S, "A bottle of a soft drink is opened, and bubbles of gas come out. Why?",
     "The pressure falls, so less gas stays dissolved", ["The pressure rises, so more gas dissolves", "The sugar turns into a gas", "The water boils"], "D", r"""
Carbon (IV) oxide is dissolved under **high pressure**. When the bottle is opened the pressure drops, and the gas comes out of the solution.

Option The pressure rises, so more gas dissolves is the opposite of what happens. Option The sugar turns into a gas is wrong because the sugar stays dissolved. Option The water boils is wrong because the drink is cold.
""", "Page 272")

# ======================= MEDIUM =======================
calc("medium", S, "25 $\\text{cm}^3$ of a saturated solution contains 0.05 mole of a salt. What is the **solubility** of the salt in $\\text{mol/dm}^3$?",
     r"$2.0\text{ mol/dm}^3$", [r"$1.25\text{ mol/dm}^3$", r"$0.5\text{ mol/dm}^3$", r"$0.002\text{ mol/dm}^3$"], "A", r"""
$\dfrac{0.05}{25} \times 1000 = 2.0\text{ mol/dm}^3$

Option $1.25\text{ mol/dm}^3$ multiplies 25 by 0.05. Option $0.5\text{ mol/dm}^3$ divides 25 by 1,000 and then by 0.05. Option $0.002\text{ mol/dm}^3$ is the number of moles in only 1 $\text{cm}^3$.
""", m(F("0.05") / 25 * 1000), [m(F("1.25")), m(F(25, 1000) / F("0.05")), m(F("0.002"))])

calc("medium", S, "The solubility of a salt is 60 g in 100 g of water at 70 °C and 35 g in 100 g of water at 30 °C. A saturated solution in 100 g of water is **cooled** from 70 °C to 30 °C. What mass of crystals forms?",
     "25 g", ["35 g", "95 g", "60 g"], "B", r"""
Mass of crystals $= 60 - 35 = 25$ g

Option 35 g is the mass that stays dissolved at 30 °C. Option 95 g adds the two solubilities. Option 60 g would need all the salt to come out.
""", g(60 - 35), [g(35), g(95), g(60)])

calc("medium", S, "20 g of water at 40 °C dissolves 8 g of a salt to give a saturated solution. What is the solubility of the salt in **g per 100 g of water**?",
     "40 g", ["8 g", "28.6 g", "250 g"], "C", r"""
$\dfrac{8}{20} \times 100 = 40$ g per 100 g of water

Option 8 g is the mass in only 20 g of water. Option 28.6 g divides by the mass of the whole solution, 28 g. Option 250 g divides 20 by 8.
""", g(F(8, 20) * 100), [g(8), g(F(800, 28)), g(250)], rounded=True)

idea("medium", K, "A beam of light is passed through two liquids in a dark room. The beam can be **seen** in liquid P but not in liquid Q. What are P and Q?",
     "P is a colloid and Q is a true solution", ["P is a true solution and Q is a colloid", "Both are true solutions", "Both are pure liquids"], "D", r"""
The particles in a colloid are large enough to **scatter light**. This is the Tyndall effect. The particles in a true solution are too small to do this.

Option P is a true solution and Q is a colloid has the two the wrong way round. Option Both are true solutions is wrong because the beam would not be seen in either. Option Both are pure liquids is wrong for the same reason.
""", "Page 268")

idea("medium", K, "How can a **colloid** be separated from a true solution that is mixed with it?",
     "By dialysis through a membrane", ["By filtration through filter paper", "By using a magnet", "By leaving it to settle"], "A", r"""
In **dialysis**, the small particles of the true solution pass through the tiny holes of a membrane, but the larger colloid particles do not.

Option By filtration through filter paper is wrong because both kinds of particle pass through ordinary filter paper. Option By using a magnet works only for magnetic solids such as iron. Option By leaving it to settle is wrong because colloid particles do not settle.
""", "Page 268")

idea("medium", S, "A hot solution is saturated and then cooled **slowly without being disturbed**. No crystals form. What kind of solution is it now?",
     "Supersaturated", ["Unsaturated", "Dilute", "Colloidal"], "B", r"""
It holds **more** solute than it normally can at the lower temperature. If a tiny crystal is added, the extra solute comes out at once.

Option Unsaturated is wrong because an unsaturated solution can dissolve more solute. Option Dilute means that there is only a little solute. Option Colloidal is wrong because the solute is still made of single molecules or ions.
""", "Page 269")

idea("medium", S, "How do temperature and pressure affect the solubility of a **gas** in water?",
     "It is greatest at low temperature and high pressure", ["It is greatest at high temperature and high pressure", "It is greatest at low temperature and low pressure", "It is greatest at high temperature and low pressure"], "C", r"""
Heating drives dissolved gas out of water. A **higher pressure** pushes more gas into it.

Option It is greatest at high temperature and high pressure has the wrong temperature. Option It is greatest at low temperature and low pressure has the wrong pressure. Option It is greatest at high temperature and low pressure has both conditions wrong.
""", "Page 272")

calc("medium", S, "The solubility of [[KNO3]] at 20 °C is 3.0 $\\text{mol/dm}^3$. What mass of [[KNO3]] is in 200 $\\text{cm}^3$ of its saturated solution at 20 °C? (N = 14, O = 16, K = 39)",
     "60.6 g", ["303 g", "101 g", "20.2 g"], "D", r"""
Moles $= 3.0 \times 0.2 = 0.6$

Mass $= 0.6 \times 101 = 60.6$ g

Option 303 g is the mass in a whole 1 $\text{dm}^3$. Option 101 g is the mass of 1 mole. Option 20.2 g takes the solubility as 1 $\text{mol/dm}^3$.
""", g(F("0.6") * Mr("KNO3")), [g(303), g(101), g(F("20.2"))])

idea("medium", S, "Two salts have very different solubility curves. Which method uses this difference to **separate** them?",
     "Fractional crystallisation", ["Fractional distillation", "Sublimation", "Chromatography"], "A", r"""
When a hot solution of both salts cools, the one whose solubility falls most crystallises **first** and can be filtered off.

Option Fractional distillation separates liquids with different boiling points. Option Sublimation needs a solid that turns straight into a gas. Option Chromatography separates substances that move at different speeds in a solvent.
""", "Page 271")

idea("medium", S, "What is the effect of dissolving common salt in water on its **boiling point** and **freezing point**?",
     "The boiling point rises and the freezing point falls", ["The boiling point falls and the freezing point rises", "Both of them rise", "Both of them fall"], "B", r"""
The salt particles make it harder for water molecules to escape as vapour and also harder for them to form ice. So the solution boils **above** 100 °C and freezes **below** 0 °C.

Option The boiling point falls and the freezing point rises is the opposite. Option Both of them rise is wrong for the freezing point. Option Both of them fall is wrong for the boiling point.
""", "Pages 272-273")

idea("medium", K, "Which list is in order of **increasing** size of particles?",
     "Sugar solution, starch solution, muddy water", ["Muddy water, starch solution, sugar solution", "Starch solution, sugar solution, muddy water", "Sugar solution, muddy water, starch solution"], "C", r"""
A true solution (sugar) has the smallest particles, a **colloid** (starch) has larger ones, and a suspension (mud) has the largest.

Option Muddy water, starch solution, sugar solution is the order of decreasing size. Option Starch solution, sugar solution, muddy water puts the colloid before the true solution. Option Sugar solution, muddy water, starch solution puts the suspension before the colloid.
""", "Pages 267-268")

# ======================= HARD =======================
calc("hard", S, "The solubility of a salt is 80 g in 100 g of water at 60 °C and 30 g in 100 g of water at 20 °C. **90 g** of the saturated **solution** at 60 °C is cooled to 20 °C. What mass of crystals forms?",
     "25 g", ["50 g", "45 g", "27 g"], "D", r"""
At 60 °C, $100 + 80 = 180$ g of solution contains 100 g of water. So 90 g of solution contains 50 g of water and 40 g of salt.

At 20 °C, 50 g of water holds only 15 g of salt.

Crystals $= 40 - 15 = 25$ g

Option 50 g is the answer for 180 g of solution. Option 45 g takes the 90 g to be all water. Option 27 g takes 30% of 90 g.
""", g(90 * F(80 - 30, 180)), [g(50), g(F(90, 100) * 50), g(27)])

calc("hard", S, "An evaporating dish weighs 20.0 g. With a saturated solution in it, it weighs 48.0 g. After all the water has evaporated, it weighs 28.0 g. What is the solubility of the salt in **g per 100 g of water**?",
     "40 g", ["28.6 g", "16.7 g", "140 g"], "A", r"""
Mass of salt $= 28.0 - 20.0 = 8.0$ g

Mass of water $= 48.0 - 28.0 = 20.0$ g

Solubility $= \dfrac{8.0}{20.0} \times 100 = 40$ g

Option 28.6 g divides by the mass of the solution, 28.0 g. Option 16.7 g divides by 48.0 g, the mass with the dish. Option 140 g divides the 28.0 g of dish and salt by 20.0 g.
""", g(F(8, 20) * 100), [g(F(800, 28)), g(F(800, 48)), g(F(2800, 20))], rounded=True)

calc("hard", S, "1 $\\text{dm}^3$ of a saturated solution holds 2.0 moles of a salt at 60 °C, but only 0.8 mole at 25 °C. The molar mass of the salt is 85 g. What mass of salt crystallises when **500 $\\text{cm}^3$** of the solution is cooled from 60 °C to 25 °C?",
     "51 g", ["102 g", "34 g", "85 g"], "B", r"""
From 1 $\text{dm}^3$: $2.0 - 0.8 = 1.2$ moles

From 500 $\text{cm}^3$: $0.6$ mole

Mass $= 0.6 \times 85 = 51$ g

Option 102 g is the answer for 1 $\text{dm}^3$. Option 34 g is the mass that stays dissolved in 500 $\text{cm}^3$. Option 85 g is the mass dissolved in 500 $\text{cm}^3$ at 60 °C.
""", g(F("1.2") / 2 * 85), [g(102), g(F("0.4") * 85), g(85)])

calc("hard", S, "A salt has a solubility of 50 g in 100 g of water at 25 °C. **40 g** of the salt is stirred with **60 g** of water at 25 °C. What mass of salt is left **undissolved**?",
     "10 g", ["30 g", "20 g", "0 g"], "C", r"""
60 g of water can dissolve $\dfrac{50}{100} \times 60 = 30$ g

Undissolved $= 40 - 30 = 10$ g

Option 30 g is the mass that dissolves. Option 20 g uses $60 - 40$, which leaves out the solubility. Option 0 g compares 40 g with 50 g and forgets that there is only 60 g of water.
""", g(40 - 30), [g(30), g(20), g(0)])

calc("hard", S, "At 30 °C, the solubility of [[NaCl]] is 6.0 $\\text{mol/dm}^3$ and that of [[KCl]] is 5.0 $\\text{mol/dm}^3$. How many more **grams** of [[KCl]] than [[NaCl]] dissolve in 1 $\\text{dm}^3$ of solution? (Na = 23, Cl = 35.5, K = 39)",
     "21.5 g", ["1 g", "16 g", "96 g"], "D", r"""
[[KCl]]: $5.0 \times 74.5 = 372.5$ g

[[NaCl]]: $6.0 \times 58.5 = 351$ g

Difference $= 372.5 - 351 = 21.5$ g

Option 1 g is the difference in **moles**, and there it is [[NaCl]] that is larger. Option 16 g is the difference between the molar masses. Option 96 g uses 6.0 moles of both salts.
""", g(5 * Mr("KCl") - 6 * Mr("NaCl")), [g(1), g(16), g(6 * 16)])

idea("hard", K, "Bright light is seen as a **beam** when the sun shines through dusty harmattan air. Why is no beam seen in clean, dry air?",
     "Gas molecules are too small to scatter the light", ["Clean air contains no particles at all", "Clean air takes in all the light", "Dust gives out its own light"], "A", r"""
Dust particles are large enough to **scatter light** to the eye. This is the Tyndall effect. The molecules of clean air are far too small to do this so that it can be seen in a beam.

Option Clean air contains no particles at all is wrong because it is full of gas molecules. Option Clean air takes in all the light is wrong because light passes through it. Option Dust gives out its own light is wrong because it only reflects light from the sun.
""", "Pages 267-268")

idea("hard", S, "**Henry's law** says that the mass of a gas that dissolves is proportional to its pressure. Why does ammonia **not** obey this law in water?",
     "It reacts with the water", ["It does not dissolve in water", "It is lighter than air", "It is a compound, not an element"], "B", r"""
The law holds only when the gas does **not react** with the solvent. Ammonia forms ions:

[[NH3(g) + H2O(l) <=> NH4^+(aq) + OH^-(aq)]]

Option It does not dissolve in water is wrong because it is extremely soluble. Option It is lighter than air is true, but it has nothing to do with the law. Option It is a compound, not an element is wrong because some compounds, such as methane, do obey the law.
""", "Page 272")

paper.write(sys.argv[1])
