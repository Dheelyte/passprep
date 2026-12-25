r"""SS2 Chemical equilibrium questions (Essential Chemistry, Chapter 13, pages 216-224).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss2-chemical-equilibrium.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Rates of Reaction and Equilibrium")
calc, idea = paper.calc, paper.idea
L, K = "Reversible reactions and Le Chatelier's principle", "Equilibrium constant"

# ======================= EASY =======================
idea("easy", L, "What does the sign $\\rightleftharpoons$ show in a chemical equation?",
     "The reaction can go in both directions", ["The reaction is very fast", "The reaction needs heat", "The equation is not balanced"], "A", r"""
The two half-arrows show a **reversible** reaction: the reactants form products, and the products can change back into the reactants.

Option The reaction is very fast is wrong because the sign says nothing about speed. Option The reaction needs heat is shown by the word 'heat' or $\Delta$ over the arrow. Option The equation is not balanced is wrong because a reversible equation must also be balanced.
""", "Page 216")

idea("easy", L, "A reversible reaction is at **equilibrium**. What is true of the forward and backward reactions?",
     "They go at the same rate", ["They have both stopped", "The forward reaction is faster", "The backward reaction is faster"], "B", r"""
Both reactions go on, but at **equal rates**, so the amounts of the substances stay the same. This is called dynamic equilibrium.

Option They have both stopped is wrong because the particles go on reacting. Option The forward reaction is faster would make the amount of product rise. Option The backward reaction is faster would make the amount of product fall.
""", "Page 217")

idea("easy", L, "Which principle tells us how an equilibrium shifts when the conditions are changed?",
     "Le Chatelier's principle", ["Archimedes' principle", "Hund's rule", "The law of definite proportions"], "C", r"""
**Le Chatelier's principle** says that when a condition is changed, the equilibrium shifts so as to oppose the change.

Option Archimedes' principle is about objects in a fluid. Option Hund's rule is about electrons in orbitals. Option The law of definite proportions is about the composition of compounds.
""", "Page 217")

idea("easy", L, "Which of these does **not** change the position of an equilibrium?",
     "Adding a catalyst", ["Changing the temperature", "Adding more of a reactant", "Removing a product"], "D", r"""
A **catalyst** speeds up the forward and backward reactions equally. Equilibrium is reached sooner, but its position is the same.

Option Changing the temperature favours either the endothermic or the exothermic reaction. Option Adding more of a reactant shifts the equilibrium to the right. Option Removing a product also shifts it to the right.
""", "Page 217")

idea("easy", L, "When ammonium chloride is heated, it breaks down into ammonia and hydrogen chloride. What happens when these gases **cool** together?",
     "They join to form ammonium chloride again", ["They turn into nitrogen and chlorine", "They stay as two separate gases", "They form ammonium hydroxide"], "A", r"""
The change is **reversible**:

[[NH4Cl(s) <=> NH3(g) + HCl(g)]]

A white solid forms on the cool part of the tube.

Option They turn into nitrogen and chlorine is wrong because no elements are formed on cooling. Option They stay as two separate gases is wrong because the gases react as soon as they are cool enough. Option They form ammonium hydroxide is wrong because that needs water, not hydrogen chloride.
""", "Page 217")

idea("easy", L, "Which kind of container is needed for a reaction that gives off a gas to reach **equilibrium**?",
     "A closed one", ["An open one", "A black one", "A metal one"], "B", r"""
In a **closed** container the gas can't escape, so it can take part in the backward reaction.

Option An open one lets the gas escape, so the reaction goes on until the reactant is used up. Option A black one is wrong because the colour makes no difference. Option A metal one is wrong because the material makes no difference if it does not react.
""", "Page 217")

idea("easy", K, "Which change alters the **value** of an equilibrium constant?",
     "A change in temperature", ["A change in pressure", "A change in concentration", "The use of a catalyst"], "C", r"""
For a given reaction, $K$ depends only on the **temperature**.

Option A change in pressure may shift the equilibrium, but $K$ stays the same. Option A change in concentration also shifts the equilibrium without changing $K$. Option The use of a catalyst changes only how fast equilibrium is reached.
""", "Pages 218-221")

idea("easy", K, "The equilibrium constant of a reaction is **very large**. What does this mean?",
     "At equilibrium there is mostly product", ["The reaction is very slow", "At equilibrium there is mostly reactant", "No reaction takes place"], "D", r"""
In $K$, the products are on **top** and the reactants are at the bottom. A large value means a lot of product and little reactant.

Option The reaction is very slow is wrong because $K$ says nothing about speed. Option At equilibrium there is mostly reactant is shown by a very small $K$. Option No reaction takes place would make $K$ almost zero.
""", "Pages 220-222")

# ======================= MEDIUM =======================
idea("medium", K, "What is the expression for the equilibrium constant $K_c$ of this reaction?\n\n[[N2(g) + 3H2(g) <=> 2NH3(g)]]",
     "$\\dfrac{[\\mathrm{NH_3}]^2}{[\\mathrm{N_2}][\\mathrm{H_2}]^3}$", ["$\\dfrac{[\\mathrm{N_2}][\\mathrm{H_2}]^3}{[\\mathrm{NH_3}]^2}$", "$\\dfrac{2[\\mathrm{NH_3}]}{3[\\mathrm{N_2}][\\mathrm{H_2}]}$", "$\\dfrac{[\\mathrm{NH_3}]}{[\\mathrm{N_2}][\\mathrm{H_2}]}$"], "A", r"""
The products go on top and the reactants at the bottom. Each number in the equation becomes a **power**.

Option $\dfrac{[\mathrm{N_2}][\mathrm{H_2}]^3}{[\mathrm{NH_3}]^2}$ is upside down. Option $\dfrac{2[\mathrm{NH_3}]}{3[\mathrm{N_2}][\mathrm{H_2}]}$ multiplies by the numbers instead of using them as powers. Option $\dfrac{[\mathrm{NH_3}]}{[\mathrm{N_2}][\mathrm{H_2}]}$ leaves out the powers.
""", "Pages 220-221")

idea("medium", L, "[[2SO2(g) + O2(g) <=> 2SO3(g)]]\n\nWhat happens when the **pressure** on this equilibrium is increased?",
     "It shifts to the right, where there are fewer gas molecules", ["It shifts to the left, where there are more gas molecules", "It does not shift, because all the substances are gases", "It shifts to the right, because $K$ gets larger"], "B", r"""
There are 3 molecules of gas on the left and 2 on the right. A higher pressure favours the side with **fewer** molecules, because this lowers the pressure.

Option It shifts to the left, where there are more gas molecules would raise the pressure even more. Option It does not shift, because all the substances are gases is wrong because pressure does affect gases. Option It shifts to the right, because $K$ gets larger is wrong because pressure does not change $K$.
""", "Pages 218-219")

idea("medium", L, "[[H2(g) + I2(g) <=> 2HI(g)]]\n\nWhat is the effect of increasing the **pressure** on the position of this equilibrium?",
     "There is no effect", ["It shifts to the right", "It shifts to the left", "All the gases turn into liquids"], "C", r"""
There are 2 molecules of gas on **each side**. A shift would not change the pressure, so the position stays the same. (Equilibrium is reached faster.)

Option It shifts to the right would need fewer molecules on the right. Option It shifts to the left would need fewer molecules on the left. Option All the gases turn into liquids is not what Le Chatelier's principle describes.
""", "Page 219")

idea("medium", L, "[[N2O4(g) <=> 2NO2(g)]], $\\Delta H$ is positive. [[N2O4]] is pale yellow and [[NO2]] is dark brown. What is seen when the sealed tube is put in **hot water**?",
     "The brown colour gets darker", ["The brown colour gets paler", "The colour does not change", "A brown solid is formed"], "D", r"""
The forward reaction is endothermic. Raising the temperature favours the reaction that **takes in heat**, so more brown [[NO2]] is formed.

Option The brown colour gets paler is what happens in ice. Option The colour does not change is wrong because temperature does shift this equilibrium. Option A brown solid is formed is wrong because both substances are gases here.
""", "Pages 218-219")

idea("medium", L, "Which conditions are used in the **Haber process**?",
     "About 450 °C, 200 atm and an iron catalyst", ["About 450 °C, 1 atm and a vanadium (V) oxide catalyst", "About 25 °C, 1 atm and an iron catalyst", "About 1,500 °C, 200 atm and no catalyst"], "A", r"""
[[N2(g) + 3H2(g) <=> 2NH3(g)]]

These conditions give a fair yield of ammonia at a good **speed** and a reasonable cost.

Option About 450 °C, 1 atm and a vanadium (V) oxide catalyst describes the contact process. Option About 25 °C, 1 atm and an iron catalyst would be far too slow. Option About 1,500 °C, 200 atm and no catalyst would give almost no ammonia, because the forward reaction is exothermic.
""", "Pages 223-224")

idea("medium", L, "In the Haber process, a **lower** temperature would give a higher yield of ammonia. Why is about 450 °C used instead?",
     "At a lower temperature the reaction is too slow", ["At a lower temperature the catalyst is used up", "Ammonia turns solid below 450 °C", "The reaction is endothermic"], "B", r"""
The temperature is a **compromise**. It is high enough for a good rate and low enough for a fair yield.

Option At a lower temperature the catalyst is used up is wrong because a catalyst is not used up. Option Ammonia turns solid below 450 °C is wrong because it is a gas even at room temperature. Option The reaction is endothermic is wrong because it gives out heat, and that is why a low temperature favours it.
""", "Page 223")

calc("medium", K, "[[CO(g) + H2O(g) <=> CO2(g) + H2(g)]]\n\nAt equilibrium the concentrations, in $\\text{mol/dm}^3$, are [[CO]] = 0.2, [[H2O]] = 0.3, [[CO2]] = 0.6 and [[H2]] = 0.5. What is $K_c$?",
     "5", ["0.2", "2.2", "0.6"], "C", r"""
$K_c = \dfrac{[\mathrm{CO_2}][\mathrm{H_2}]}{[\mathrm{CO}][\mathrm{H_2O}]} = \dfrac{0.6 \times 0.5}{0.2 \times 0.3} = \dfrac{0.30}{0.06} = 5$

Option 0.2 puts the reactants on top. Option 2.2 adds the concentrations instead of multiplying them. Option 0.6 is the concentration of carbon (IV) oxide alone.
""", F("0.3") / F("0.06"), [F("0.06") / F("0.3"), F("1.1") / F("0.5"), F("0.6")])

calc("medium", K, "The equilibrium constant for a reaction is **0.25** at a certain temperature. What is the constant for the **reverse** reaction at the same temperature?",
     "4", ["0.25", "$-0.25$", "0.0625"], "D", r"""
In the reverse reaction, products and reactants change places, so the new constant is the **reciprocal**:

$\dfrac{1}{0.25} = 4$

Option 0.25 is the constant of the forward reaction. Option $-0.25$ changes the sign, but an equilibrium constant is never negative. Option 0.0625 is the square of 0.25.
""", 1 / F("0.25"), [F("0.25"), F("-0.25"), F("0.0625")])

idea("medium", L, "[[3Fe(s) + 4H2O(g) <=> Fe3O4(s) + 4H2(g)]]\n\nSteam is passed **all the time** over red-hot iron in an open tube. Why does all the iron react in the end?",
     "The hydrogen is carried away, so the reverse reaction can't take place", ["The steam acts as a catalyst", "The iron oxide is a gas and escapes", "The pressure in the tube is very high"], "A", r"""
When a product is **removed**, the equilibrium keeps shifting to the right until a reactant is used up.

Option The steam acts as a catalyst is wrong because the steam is a reactant. Option The iron oxide is a gas and escapes is wrong because it is a solid. Option The pressure in the tube is very high is wrong because the tube is open, and pressure has no effect when both sides have 4 molecules of gas.
""", "Pages 217-220")

idea("medium", L, "[[Fe^3+(aq) + SCN^-(aq) <=> FeSCN^2+(aq)]]\n\nThe product is blood red. What happens when more **iron (III) chloride** is added to the mixture?",
     "The red colour gets darker", ["The red colour disappears", "The colour does not change", "The solution turns blue"], "B", r"""
Adding [[Fe^3+]] ions shifts the equilibrium to the **right**, to use up some of them. More of the red ion is formed.

Option The red colour disappears would need the equilibrium to shift far to the left. Option The colour does not change is wrong because concentration does affect the position. Option The solution turns blue is wrong because no blue substance is formed.
""", "Page 220")

idea("medium", K, "What is the expression for $K_c$ of this reaction?\n\n[[CaCO3(s) <=> CaO(s) + CO2(g)]]",
     "$[\\mathrm{CO_2}]$", ["$\\dfrac{[\\mathrm{CaO}][\\mathrm{CO_2}]}{[\\mathrm{CaCO_3}]}$", "$\\dfrac{1}{[\\mathrm{CO_2}]}$", "$\\dfrac{[\\mathrm{CaO}]}{[\\mathrm{CaCO_3}]}$"], "C", r"""
The concentration of a pure **solid** is constant, so solids are left out. Only the gas is in the expression.

Option $\dfrac{[\mathrm{CaO}][\mathrm{CO_2}]}{[\mathrm{CaCO_3}]}$ includes the two solids. Option $\dfrac{1}{[\mathrm{CO_2}]}$ puts the product at the bottom. Option $\dfrac{[\mathrm{CaO}]}{[\mathrm{CaCO_3}]}$ keeps the solids and leaves out the gas.
""", "Pages 220-221; WAEC syllabus")

# ======================= HARD =======================
calc("hard", K, "1 mole of hydrogen and 1 mole of iodine are put in a closed flask. At equilibrium there is **1.6 mole** of hydrogen iodide. What is $K_c$?\n\n[[H2(g) + I2(g) <=> 2HI(g)]]",
     "64", ["1.6", "2.56", "40"], "D", r"""
1.6 mole of [[HI]] is made from 0.8 mole of [[H2]] and 0.8 mole of [[I2]], so $1 - 0.8 = 0.2$ mole of each is left.

$K_c = \dfrac{(1.6)^2}{0.2 \times 0.2} = \dfrac{2.56}{0.04} = 64$

The volume cancels, because there are 2 molecules on each side.

Option 1.6 is the number of moles of hydrogen iodide. Option 2.56 uses 1 mole of each reactant, the starting amounts. Option 40 forgets to square the 1.6.
""", F("1.6") ** 2 / F("0.2") ** 2, [F("1.6"), F("2.56"), F("1.6") / F("0.04")])

idea("hard", L, "$\\mathrm{A(g) \\,+\\, 2B(g) \\rightleftharpoons C(g)}$, $\\Delta H = -90$ kJ/mol. Which conditions give the **highest yield** of C?",
     "High pressure and low temperature", ["High pressure and high temperature", "Low pressure and low temperature", "Low pressure and high temperature"], "A", r"""
There are 3 molecules of gas on the left and 1 on the right, so **high pressure** favours C. The forward reaction gives out heat, so a **low temperature** favours C.

Option High pressure and high temperature has the wrong temperature, because heating favours the endothermic, backward reaction. Option Low pressure and low temperature has the wrong pressure. Option Low pressure and high temperature has both conditions wrong.
""", "Pages 217-219")

calc("hard", K, "For the reaction [[N2O4(g) <=> 2NO2(g)]], $K_c = 0.2\\text{ mol/dm}^3$. At equilibrium, the concentration of [[N2O4]] is $0.8\\text{ mol/dm}^3$. What is the concentration of [[NO2]]?",
     r"$0.4\text{ mol/dm}^3$", [r"$0.16\text{ mol/dm}^3$", r"$4\text{ mol/dm}^3$", r"$0.08\text{ mol/dm}^3$"], "B", r"""
$K_c = \dfrac{[\mathrm{NO_2}]^2}{[\mathrm{N_2O_4}]}$

$[\mathrm{NO_2}]^2 = 0.2 \times 0.8 = 0.16$

$[\mathrm{NO_2}] = \sqrt{0.16} = 0.4\text{ mol/dm}^3$

Option $0.16\text{ mol/dm}^3$ forgets to take the square root. Option $4\text{ mol/dm}^3$ divides 0.8 by 0.2. Option $0.08\text{ mol/dm}^3$ halves 0.16 instead of taking the square root.
""", Q(float(F("0.16")) ** .5, "mol/dm^3"), [Q(F("0.16"), "mol/dm^3"), Q(4, "mol/dm^3"), Q(F("0.08"), "mol/dm^3")])

idea("hard", K, "For a certain reaction, $K_c$ is 50 at 400 K and 8 at 600 K. What can you say about the **forward** reaction?",
     "It is exothermic", ["It is endothermic", "It neither gives out nor takes in heat", "It is faster at 400 K than at 600 K"], "C", r"""
Raising the temperature makes $K_c$ **smaller**, so there is less product. Heating favours the endothermic reaction, which here must be the backward one. So the forward reaction is exothermic.

Option It is endothermic would make $K_c$ larger at 600 K. Option It neither gives out nor takes in heat would keep $K_c$ the same. Option It is faster at 400 K than at 600 K is wrong because reactions go faster at higher temperatures.
""", "Page 218")

idea("hard", L, "[[CaCO3(s) <=> CaO(s) + CO2(g)]]\n\nIn a **closed** container at equilibrium, more solid calcium trioxocarbonate (IV) is added. The temperature stays the same. What happens to the pressure of the carbon (IV) oxide?",
     "It stays the same", ["It doubles", "It rises a little", "It falls to zero"], "D", r"""
A solid does not appear in the equilibrium constant: $K_c = [\mathrm{CO_2}]$. At a fixed temperature, the concentration of the gas, and so its pressure, is **fixed**.

Option It doubles is wrong because the amount of solid does not affect the equilibrium. Option It rises a little is wrong for the same reason. Option It falls to zero would need the gas to be removed.
""", "Pages 219-221; WAEC syllabus")

calc("hard", K, "2 moles of ethanoic acid and 2 moles of ethanol are mixed. At equilibrium, **0.8 mole** of ethanoic acid is left. What is $K_c$?\n\n[[CH3COOH + C2H5OH <=> CH3COOC2H5 + H2O]]",
     "2.25", ["0.16", "0.44", "1.5"], "A", r"""
Acid used $= 2 - 0.8 = 1.2$ moles. So there is 1.2 moles of ester, 1.2 moles of water, 0.8 mole of acid and 0.8 mole of ethanol.

$K_c = \dfrac{1.2 \times 1.2}{0.8 \times 0.8} = \dfrac{1.44}{0.64} = 2.25$

Option 0.16 uses 0.8 mole for the products and 2 moles for the reactants. Option 0.44 puts the reactants on top. Option 1.5 is $\dfrac{1.2}{0.8}$, without squaring.
""", F("1.44") / F("0.64"), [F("0.64") / 4, F("0.64") / F("1.44"), F("1.5")], rounded=True)

idea("hard", L, "[[2SO2(g) + O2(g) <=> 2SO3(g)]]\n\nIn the contact process, **more air** than the equation needs is used. What is the main reason?",
     "It shifts the equilibrium so that more [[SO2]] is changed", ["It raises the value of $K_c$", "It cools the catalyst until it stops working", "It changes the nitrogen in the air into ammonia"], "B", r"""
Oxygen from air is cheap. Extra oxygen shifts the equilibrium to the **right**, so more of the costly [[SO2]] is used up.

Option It raises the value of $K_c$ is wrong because only temperature changes $K_c$. Option It cools the catalyst until it stops working would be a loss, not a reason. Option It changes the nitrogen in the air into ammonia is wrong because there is no hydrogen, and the nitrogen does not react.
""", "Page 224")

paper.write(sys.argv[1])
