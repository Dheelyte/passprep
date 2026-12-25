r"""SS2 Rates of reaction questions (Essential Chemistry, Chapter 11, pages 190-198).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss2-rates-of-reaction.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Rates of Reaction and Equilibrium")
calc, idea = paper.calc, paper.idea
R, C = "Factors affecting rate of reaction", "Collision theory and activation energy"

# ======================= EASY =======================
idea("easy", R, "Which of these reactions is the **slowest**?",
     "Rusting of an iron gate", ["Burning of petrol", "Magnesium reacting with dilute acid", "Silver chloride forming when two solutions are mixed"], "A", r"""
An iron gate takes months or years to **rust**.

Option Burning of petrol is over in seconds or less. Option Magnesium reacting with dilute acid takes only a minute or two. Option Silver chloride forming when two solutions are mixed happens at once, because the ions only have to meet.
""", "Page 190")

idea("easy", C, "What must particles do before they can **react** with each other?",
     "Collide", ["Melt", "Dissolve", "Stop moving"], "B", r"""
The **collision theory** says that particles must hit each other, with enough energy, before they can react.

Option Melt is not needed, because gases and solutions also react. Option Dissolve is not needed, because gases react without a solvent. Option Stop moving is wrong because particles that don't move can't meet.
""", "Page 191")

idea("easy", R, "What is a **catalyst**?",
     "A substance that changes the rate of a reaction but is not used up", ["A substance that is used up to give more product", "A substance that raises the temperature", "A substance that stops every reaction"], "C", r"""
At the end of the reaction, the catalyst is **chemically unchanged** and its mass is the same.

Option A substance that is used up to give more product describes a reactant. Option A substance that raises the temperature describes a heater, not a catalyst. Option A substance that stops every reaction is wrong because most catalysts are used to make reactions faster.
""", "Pages 195-197")

idea("easy", C, "What name is given to the **minimum energy** that colliding particles must have before they react?",
     "Activation energy", ["Ionisation energy", "Potential energy", "Lattice energy"], "D", r"""
Collisions with less than the **activation energy** don't lead to a reaction. The particles just bounce apart.

Option Ionisation energy is needed to remove an electron from an atom. Option Potential energy is any stored energy. Option Lattice energy is about the ions in a crystal.
""", "Page 191")

idea("easy", R, "Meat goes bad more **slowly** in a refrigerator than on a table. Which factor explains this?",
     "Temperature", ["Pressure", "Surface area", "Light"], "A", r"""
The reactions that spoil meat are slower at a **low temperature**, because the particles have less energy.

Option Pressure is the same inside and outside a refrigerator. Option Surface area does not change when the meat is moved. Option Light makes only a small difference here, because it is the cold that keeps the meat fresh.
""", "Page 194")

idea("easy", R, "Which form of calcium trioxocarbonate (IV) reacts **fastest** with dilute hydrochloric acid?",
     "Fine powder", ["One large lump", "Small chips", "Large chips"], "B", r"""
A **powder** has the largest surface area for the same mass, so more particles can meet the acid at the same time.

Option One large lump has the smallest surface area. Option Small chips have more surface than large ones, but much less than a powder. Option Large chips have a small surface area.
""", "Page 195")

idea("easy", R, "Which catalyst is used to make **oxygen** quickly from hydrogen peroxide?",
     "Manganese (IV) oxide", ["Iron", "Nickel", "Vanadium (V) oxide"], "C", r"""
[[2H2O2(aq) -> 2H2O(l) + O2(g)]]

The black powder **manganese (IV) oxide** makes this reaction much faster.

Option Iron is the catalyst for making ammonia. Option Nickel is the catalyst for making margarine from vegetable oil. Option Vanadium (V) oxide is the catalyst for making sulphur (VI) oxide.
""", "Pages 196-197")

idea("easy", R, "Zinc reacts with dilute acid, and the **volume of hydrogen** is measured every 30 seconds. What does this experiment find?",
     "The rate of the reaction", ["The boiling point of the acid", "The mass of one zinc atom", "The colour of the hydrogen"], "D", r"""
The rate of a reaction is how much product is formed, or reactant used up, **in a given time**.

Option The boiling point of the acid would need a thermometer and heating. Option The mass of one zinc atom can't be found by timing a reaction. Option The colour of the hydrogen is not measured, and hydrogen is colourless.
""", "Page 190")

# ======================= MEDIUM =======================
calc("medium", R, "In an experiment, 48 $\\text{cm}^3$ of hydrogen is collected in 2 minutes. What is the **average rate** of the reaction?",
     r"$0.4\text{ cm}^3\text{/s}$", [r"$24\text{ cm}^3\text{/s}$", r"$96\text{ cm}^3\text{/s}$", r"$2.5\text{ cm}^3\text{/s}$"], "A", r"""
$2 \text{ minutes} = 120$ s

Rate $= \dfrac{48}{120} = 0.4\text{ cm}^3\text{/s}$

Option $24\text{ cm}^3\text{/s}$ divides by 2, but that gives the rate for each **minute**. Option $96\text{ cm}^3\text{/s}$ multiplies by 2. Option $2.5\text{ cm}^3\text{/s}$ divides the time by the volume.
""", Q(F(48, 120), "cm^3/s"), [Q(24, "cm^3/s"), Q(96, "cm^3/s"), Q(F(120, 48), "cm^3/s")])

idea("medium", C, "Why does a reaction go faster when the **concentration** of a reactant is increased?",
     "The particles collide more often", ["The particles have more energy", "The activation energy is lower", "The particles become bigger"], "B", r"""
There are more particles in the same volume, so there are **more collisions** every second.

Option The particles have more energy is the effect of raising the temperature. Option The activation energy is lower is the effect of adding a catalyst. Option The particles become bigger is wrong because their size does not change.
""", "Page 192")

idea("medium", C, "A small rise in temperature makes a reaction **much** faster. What is the main reason?",
     "Many more collisions have at least the activation energy", ["The particles are much closer together", "The activation energy becomes zero", "The catalyst works without being used up"], "C", r"""
At a higher temperature the particles move faster, so they collide a little more often. More importantly, a much **bigger fraction** of the collisions have enough energy to cause a reaction.

Option The particles are much closer together is the effect of a higher pressure on gases. Option The activation energy becomes zero is wrong because temperature does not change the activation energy. Option The catalyst works without being used up says nothing about temperature.
""", "Page 194")

idea("medium", C, "How does a **catalyst** make a reaction faster?",
     "It provides a route with a lower activation energy", ["It gives the particles more energy", "It increases the concentration of the reactants", "It raises the energy of the products"], "D", r"""
With a **lower energy barrier**, more of the collisions have enough energy to lead to a reaction.

Option It gives the particles more energy is the effect of heating. Option It increases the concentration of the reactants would need more reactant in the same volume. Option It raises the energy of the products is wrong because the energies of the reactants and products stay the same.
""", "Pages 195-196")

idea("medium", R, "On a graph of the volume of gas formed against time, the curve finally becomes **flat**. What does this show?",
     "One of the reactants is used up", ["The reaction is at its fastest", "The catalyst is used up", "The gas has turned into a liquid"], "A", r"""
No more gas is being formed, so the reaction has **ended**. At least one reactant has run out.

Option The reaction is at its fastest is wrong because then the curve is steepest, usually at the start. Option The catalyst is used up is wrong because a catalyst is not used up. Option The gas has turned into a liquid would make the volume fall, not stay the same.
""", "Page 190")

idea("medium", R, "Magnesium ribbon reacts with dilute hydrochloric acid in an **open** beaker. Which change would **not** affect the rate?",
     "Increasing the air pressure above the acid", ["Warming the acid", "Using more concentrated acid", "Using magnesium powder instead of ribbon"], "B", r"""
Pressure affects the rate only when a **gas** is one of the reactants. Here the reactants are a solid and a solution.

Option Warming the acid gives the particles more energy. Option Using more concentrated acid gives more collisions every second. Option Using magnesium powder instead of ribbon gives a larger surface area.
""", "Page 192")

idea("medium", R, "Why is **silver bromide** kept in dark bottles?",
     "Light makes it break down", ["It melts in bright light", "It catches fire in air", "Light makes it dissolve"], "C", r"""
Light supplies the energy for this **photochemical** reaction:

[[2AgBr(s) -> 2Ag(s) + Br2(g)]]

This is why it was used in photographic film.

Option It melts in bright light is wrong because it turns grey as silver is formed, without melting. Option It catches fire in air is wrong because it does not burn. Option Light makes it dissolve is wrong because it is insoluble in water with or without light.
""", "Page 195")

idea("medium", R, "2 g of manganese (IV) oxide is used as a catalyst. It is then filtered off, washed, dried and weighed. What is its **mass**?",
     "2 g", ["0 g", "1 g", "4 g"], "D", r"""
A catalyst takes part in the reaction but is formed again, so its mass at the end is the **same** as at the start.

Option 0 g would mean that the catalyst was used up. Option 1 g would mean that half of it was used up. Option 4 g would mean that more of it was made.
""", "Pages 196-197")

idea("medium", R, "In the reaction between sodium thiosulphate and dilute acid, a cross under the flask disappears after a time $t$. Which quantity is used as a measure of the **rate**?",
     "$\\dfrac{1}{t}$", ["$t$", "$2t$", "$t + 1$"], "A", r"""
The faster the reaction, the **shorter** the time. So the rate is proportional to $\dfrac{1}{t}$.

Option $t$ is wrong because it gets smaller as the rate gets bigger. Option $2t$ has the same fault: it is large for a slow reaction. Option $t + 1$ is also large for a slow reaction.
""", "Page 194")

idea("medium", C, "In an energy diagram for an **exothermic** reaction, where are the products?",
     "Below the reactants", ["At the same level as the reactants", "Above the reactants", "At the top of the energy barrier"], "B", r"""
Energy is **given out**, so the products have less energy than the reactants and $\Delta H$ is negative.

Option At the same level as the reactants would mean that no heat is given out or taken in. Option Above the reactants describes an endothermic reaction. Option At the top of the energy barrier is the place of the activated complex.
""", "Page 191")

idea("medium", R, "Sparks in a **flour mill** can cause an explosion, but a bag of flour is hard to set on fire. What is the reason?",
     "Flour dust in the air has a very large surface area", ["Flour dust is a different substance from flour", "The air in a mill contains no oxygen", "The bag acts as a catalyst"], "C", r"""
Each tiny grain of dust is surrounded by oxygen, so all the flour can burn **almost at once**.

Option Flour dust is a different substance from flour is wrong because only the size of the pieces is different. Option The air in a mill contains no oxygen is wrong because nothing could burn without oxygen. Option The bag acts as a catalyst is wrong because the flour in the bag burns slowly, not faster.
""", "Page 195")

# ======================= HARD =======================
calc("hard", C, "A reaction has an activation energy of 90 kJ/mol and an enthalpy change of $-40$ kJ/mol. What is the activation energy of the **reverse** reaction?",
     "130 kJ/mol", ["50 kJ/mol", "90 kJ/mol", "40 kJ/mol"], "D", r"""
The products are 40 kJ/mol **below** the reactants. To go back, the particles must climb this 40 kJ/mol as well as the 90 kJ/mol barrier:

$90 + 40 = 130$ kJ/mol

Option 50 kJ/mol subtracts 40 from 90, which is right only when the forward reaction is endothermic. Option 90 kJ/mol is the activation energy of the forward reaction. Option 40 kJ/mol is the size of the enthalpy change.
""", Q(90 + 40, "kJ/mol"), [Q(50, "kJ/mol"), Q(90, "kJ/mol"), Q(40, "kJ/mol")])

calc("hard", R, "The rate of a certain reaction **doubles** for every rise of 10 °C. The reaction takes 64 minutes at 20 °C. How long does it take at 50 °C?",
     "8 minutes", ["32 minutes", "21.3 minutes", "512 minutes"], "A", r"""
From 20 °C to 50 °C is a rise of 30 °C, which is **three** steps of 10 °C.

The rate becomes $2 \times 2 \times 2 = 8$ times as fast, so the time is $\dfrac{64}{8} = 8$ minutes.

Option 32 minutes doubles the rate only once. Option 21.3 minutes divides by 3, the number of steps. Option 512 minutes multiplies by 8, but a faster reaction takes less time.
""", Q(F(64, 2 ** 3), "min"), [Q(32, "min"), Q(F(64, 3), "min"), Q(512, "min")], rounded=True)

calc("hard", R, "In the reaction between A and B, the rate is given by $\\text{rate} = k[A][B]^2$. The concentration of B is doubled and the concentration of A is **halved**. How many times as fast is the reaction?",
     "2", ["4", "1", "8"], "B", r"""
Halving [A] multiplies the rate by $\dfrac{1}{2}$. Doubling [B] multiplies it by $2^2 = 4$.

$\dfrac{1}{2} \times 4 = 2$

Option 4 forgets the change in A. Option 1 forgets that [B] is squared. Option 8 doubles A instead of halving it.
""", F(1, 2) * 2 ** 2, [F(4), F(1), F(8)])

idea("hard", R, "Excess hydrochloric acid is added to 5 g of zinc **granules**, and later to 5 g of zinc **powder**. How do the two graphs of hydrogen volume against time compare?",
     "The powder gives a steeper curve that ends at the same volume", ["The powder gives a steeper curve that ends at a larger volume", "The granules give a steeper curve that ends at the same volume", "The two curves are exactly the same"], "C", r"""
The powder has a larger surface area, so its reaction is **faster** and the curve is steeper. The mass of zinc is the same, so the **final volume** of hydrogen is the same.

Option The powder gives a steeper curve that ends at a larger volume is wrong because the same mass of zinc can't give more hydrogen. Option The granules give a steeper curve that ends at the same volume has the two forms the wrong way round. Option The two curves are exactly the same ignores the effect of surface area.
""", "Pages 190 and 195")

idea("hard", R, "A reaction takes place in two steps. Step 1 is slow and step 2 is fast. Which change makes the **whole** reaction faster?",
     "Making step 1 faster", ["Making step 2 faster", "Making step 2 slower", "Removing the products of step 2"], "D", r"""
The slowest step controls the overall rate. It is called the **rate-determining step**. Here it is step 1.

Option Making step 2 faster has almost no effect, because step 2 still has to wait for step 1. Option Making step 2 slower can't speed up the reaction. Option Removing the products of step 2 does not make step 1 any faster.
""", "Page 197")

calc("hard", R, "When the concentration of X is 0.1 $\\text{mol/dm}^3$, the rate is 0.02 $\\text{mol/dm}^3$ per second. When it is 0.3 $\\text{mol/dm}^3$, the rate is 0.18 $\\text{mol/dm}^3$ per second. Nothing else is changed. What is the **order** of the reaction with respect to X?",
     "2", ["1", "3", "9"], "A", r"""
The concentration is multiplied by $\dfrac{0.3}{0.1} = 3$. The rate is multiplied by $\dfrac{0.18}{0.02} = 9$.

$9 = 3^2$, so the order is **2**.

Option 1 would need the rate to be only 3 times as large. Option 3 is the number that the concentration is multiplied by. Option 9 is the number that the rate is multiplied by.
""", F(next(n for n in range(5) if F(3) ** n == F("0.18") / F("0.02"))), [F(1), F(3), F(9)])

idea("hard", C, "At room temperature, a mixture of hydrogen and oxygen can be kept for years **without reacting**. A small spark makes it explode. What is the best explanation?",
     "Few molecules have the activation energy until the spark supplies it", ["The molecules do not collide at room temperature", "The spark acts as a catalyst and is not used up", "The reaction takes in heat, so it can't start by itself"], "B", r"""
The activation energy is high, so at room temperature almost no collisions are effective. The spark gives some molecules enough energy. Their reaction gives out **heat**, which sets off the rest.

Option The molecules do not collide at room temperature is wrong because gas molecules collide all the time. Option The spark acts as a catalyst and is not used up is wrong because the spark supplies energy and is not a substance. Option The reaction takes in heat, so it can't start by itself is wrong because burning hydrogen gives out heat.
""", "Page 191")

paper.write(sys.argv[1])
