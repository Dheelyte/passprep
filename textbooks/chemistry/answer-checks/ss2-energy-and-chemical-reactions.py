r"""SS2 Energy and chemical reactions questions (Essential Chemistry, Chapter 12, pages 201-213).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss2-energy-and-chemical-reactions.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Energy and Chemical Reactions")
calc, idea = paper.calc, paper.idea
X, H, G = "Exothermic and endothermic reactions", "Heats of reaction", "Entropy and free energy"
kj = lambda v: Q(v, "kJ/mol")

# ======================= EASY =======================
idea("easy", X, "What is an **exothermic** reaction?",
     "One that gives out heat", ["One that takes in heat", "One that needs a catalyst", "One that can be reversed"], "A", r"""
In an **exothermic** reaction, heat passes from the reaction to its surroundings, so the surroundings get warmer.

Option One that takes in heat is an **endothermic** reaction. Option One that needs a catalyst describes a catalysed reaction. Option One that can be reversed describes a reversible reaction.
""", "Page 202")

idea("easy", X, "Which of these changes is **endothermic**?",
     "Melting of ice", ["Burning of kerosene", "Adding water to quicklime", "Neutralising an acid with an alkali"], "B", r"""
Ice must **take in heat** before it melts.

Option Burning of kerosene gives out heat, which is why it is used for cooking. Option Adding water to quicklime gives out so much heat that the mixture may boil. Option Neutralising an acid with an alkali makes the solution warmer.
""", "Page 202")

idea("easy", X, "The value of $\\Delta H$ for a reaction is **negative**. What does this show?",
     "Heat is given out", ["Heat is taken in", "The reaction is very slow", "The reaction does not happen"], "C", r"""
$\Delta H = H_{\text{products}} - H_{\text{reactants}}$

It is negative when the products have less energy than the reactants. The rest of the energy is **given out** as heat.

Option Heat is taken in is shown by a positive $\Delta H$. Option The reaction is very slow is wrong because $\Delta H$ says nothing about speed. Option The reaction does not happen is wrong because most reactions with a negative $\Delta H$ do happen.
""", "Page 202")

idea("easy", H, "What is the S.I. unit of **heat of reaction** for one mole?",
     "$\\text{J mol}^{-1}$", ["$\\text{K mol}^{-1}$", "$\\text{N mol}^{-1}$", "$\\text{g mol}^{-1}$"], "D", r"""
Heat is a form of energy, so it is measured in **joules**. For one mole the unit is $\text{J mol}^{-1}$, and kJ is often used for large values.

Option $\text{K mol}^{-1}$ uses the kelvin, the unit of temperature. Option $\text{N mol}^{-1}$ uses the newton, the unit of force. Option $\text{g mol}^{-1}$ is a unit of molar mass.
""", "Pages 202-203")

idea("easy", H, "One mole of ethanol is **burnt completely** in oxygen. What is the heat given out called?",
     "Heat of combustion", ["Heat of formation", "Heat of solution", "Heat of neutralisation"], "A", r"""
**Combustion** is burning. The heat of combustion is the heat given out when **one mole** of a substance burns completely in oxygen.

Option Heat of formation is for making one mole of a compound from its elements. Option Heat of solution is for dissolving one mole of a substance. Option Heat of neutralisation is for making one mole of water from an acid and an alkali.
""", "Page 205")

idea("easy", G, "**Entropy** is a measure of what?",
     "The disorder of a system", ["The speed of a reaction", "The heat given out", "The mass of the products"], "B", r"""
The more **disordered** the particles are, the higher the entropy. A gas has a higher entropy than a solid.

Option The speed of a reaction is its rate. Option The heat given out is shown by the enthalpy change. Option The mass of the products has nothing to do with disorder.
""", "Page 210")

idea("easy", X, "A solid is dissolved in water in a test tube, and the tube feels **cold**. What kind of change is this?",
     "Endothermic", ["Exothermic", "Nuclear", "Photochemical"], "C", r"""
The change **takes heat** from the water and the glass, so they become colder.

Option Exothermic changes make the tube feel warm. Option Nuclear changes take place in the nuclei of atoms, not when a solid dissolves. Option Photochemical changes are started by light.
""", "Pages 202 and 206-207")

idea("easy", H, "The heat of neutralisation is the heat change when an acid and an alkali form one mole of which substance?",
     "Water", ["Salt", "Hydrogen", "Oxygen"], "D", r"""
In every neutralisation, one mole of [[H^+]] joins one mole of [[OH^-]]:

[[H^+(aq) + OH^-(aq) -> H2O(l)]]

Option Salt is also formed, but the definition is based on one mole of water. Option Hydrogen is formed when an acid reacts with a metal. Option Oxygen is not formed in neutralisation.
""", "Page 203")

# ======================= MEDIUM =======================
calc("medium", H, "The heat of combustion of carbon is $-394$ kJ/mol. How much heat is given out when **3 g** of carbon burns completely? (C = 12)",
     "98.5 kJ", ["394 kJ", "1,182 kJ", "1,576 kJ"], "A", r"""
Moles of carbon $= \dfrac{3}{12} = 0.25$

Heat $= 0.25 \times 394 = 98.5$ kJ

Option 394 kJ is for 1 mole, or 12 g. Option 1,182 kJ multiplies by 3 g without finding the moles. Option 1,576 kJ divides by 0.25 instead of multiplying.
""", Q(F(3, 12) * 394, "kJ"), [Q(394, "kJ"), Q(3 * 394, "kJ"), Q(4 * 394, "kJ")])

calc("medium", H, "Burning a fuel raises the temperature of **200 g** of water from 25 °C to 45 °C. How much heat does the water take in? (Specific heat capacity of water = 4.2 J/(g K))",
     "16.8 kJ", ["37.8 kJ", "0.84 kJ", "84 kJ"], "B", r"""
Temperature rise $= 45 - 25 = 20$ K

$Q = mc\Delta T = 200 \times 4.2 \times 20 = 16{,}800$ J $= 16.8$ kJ

Option 37.8 kJ uses 45 °C, the final temperature, instead of the rise. Option 0.84 kJ leaves out the rise in temperature. Option 84 kJ multiplies by 100 °C, the boiling point of water.
""", Q(F("4.2") * 200 * 20, "J"), [Q(F("4.2") * 200 * 45, "J"), Q(F("4.2") * 200, "J"), Q(F("4.2") * 200 * 100, "J")])

calc("medium", H, "The heat contents of the reactants and the products of a reaction are 150 kJ and 90 kJ. What is $\\Delta H$?",
     r"$-60\text{ kJ}$", [r"$+60\text{ kJ}$", r"$+240\text{ kJ}$", r"$-240\text{ kJ}$"], "C", r"""
$\Delta H = H_{\text{products}} - H_{\text{reactants}} = 90 - 150 = -60$ kJ

The reaction is exothermic.

Option $+60\text{ kJ}$ takes the products away from the reactants. Option $+240\text{ kJ}$ adds the two values. Option $-240\text{ kJ}$ adds them and then puts a minus sign in front.
""", Q(90 - 150, "kJ"), [Q(60, "kJ"), Q(240, "kJ"), Q(-240, "kJ")])

idea("medium", H, "The heat of neutralisation is about $-57$ kJ/mol for **any** strong acid with any strong alkali. Why is it always the same?",
     "The only reaction is between hydrogen ions and hydroxide ions", ["All strong acids have the same formula", "The same salt is formed each time", "All strong acids have the same mass"], "D", r"""
Strong acids and alkalis are completely ionised in water. The other ions do not change, so each time the reaction is the same:

[[H^+(aq) + OH^-(aq) -> H2O(l)]]

Option All strong acids have the same formula is wrong because [[HCl]] and [[HNO3]] are different. Option The same salt is formed each time is wrong because the salt depends on the acid and the alkali. Option All strong acids have the same mass is wrong because their molar masses are different.
""", "Pages 203-204")

idea("medium", X, "In a chemical reaction, what happens to energy when bonds are **broken** and when new bonds are **formed**?",
     "It is taken in when bonds break and given out when bonds form", ["It is given out when bonds break and taken in when bonds form", "It is taken in at both stages", "It is given out at both stages"], "A", r"""
Atoms that are joined must be pulled apart, and this **needs** energy. When atoms join, energy is **released**. The difference between the two amounts is $\Delta H$.

Option It is given out when bonds break and taken in when bonds form has the two stages the wrong way round. Option It is taken in at both stages would make every reaction endothermic. Option It is given out at both stages would make every reaction exothermic.
""", "Pages 191 and 202; WAEC syllabus")

idea("medium", G, "Which of these changes has an **increase** in entropy?",
     "Water boiling to form steam", ["Steam condensing to form water", "Water freezing to form ice", "Ammonia and hydrogen chloride gases forming a solid"], "B", r"""
The molecules in steam are much more **disordered** than the molecules in liquid water.

Option Steam condensing to form water goes from a gas to a more ordered liquid. Option Water freezing to form ice goes from a liquid to an ordered solid. Option Ammonia and hydrogen chloride gases forming a solid goes from two gases to one ordered solid.
""", "Page 211")

idea("medium", G, "A reaction can happen by itself (it is **spontaneous**) when the free energy change $\\Delta G$ has which value?",
     "Negative", ["Positive", "Zero", "Equal to $T\\Delta S$"], "C", r"""
A reaction is spontaneous when the free energy **falls**, so $\Delta G$ is negative.

Option Positive means that the reaction can't happen without help from outside. Option Zero means that the system is in equilibrium. Option Equal to $T\Delta S$ is wrong because $T\Delta S$ can be positive or negative, so it doesn't decide the answer alone.
""", "Page 212")

calc("medium", G, "For a reaction at 300 K, $\\Delta H = +60$ kJ/mol and $\\Delta S = +150$ J/(K mol). What is $\\Delta G$?",
     r"$+15\text{ kJ/mol}$", [r"$+105\text{ kJ/mol}$", r"$-44940\text{ kJ/mol}$", r"$+59.5\text{ kJ/mol}$"], "D", r"""
Change $\Delta S$ to kJ: $150$ J/(K mol) $= 0.15$ kJ/(K mol)

$\Delta G = \Delta H - T\Delta S = 60 - (300 \times 0.15) = 60 - 45 = +15$ kJ/mol

Option $+105\text{ kJ/mol}$ adds $T\Delta S$ instead of subtracting it. Option $-44940\text{ kJ/mol}$ leaves $\Delta S$ in joules. Option $+59.5\text{ kJ/mol}$ divides 150 by 300 instead of multiplying.
""", kj(60 - 300 * F("0.15")), [kj(60 + 45), kj(60 - 300 * 150), kj(60 - F(150, 300))])

calc("medium", H, "When 0.05 mole of a salt dissolves in 100 g of water, the temperature **falls** by 3 K. What is the heat of solution? (Specific heat capacity of water = 4.2 J/(g K))",
     r"$+25.2\text{ kJ/mol}$", [r"$-25.2\text{ kJ/mol}$", r"$+1.26\text{ kJ/mol}$", r"$+0.063\text{ kJ/mol}$"], "A", r"""
Heat taken from the water $= 100 \times 4.2 \times 3 = 1{,}260$ J $= 1.26$ kJ

For 1 mole: $\dfrac{1.26}{0.05} = 25.2$ kJ

The water gets colder, so heat is taken **in** and the sign is positive.

Option $-25.2\text{ kJ/mol}$ has the sign of a change that gives out heat. Option $+1.26\text{ kJ/mol}$ is the heat for only 0.05 mole. Option $+0.063\text{ kJ/mol}$ multiplies by 0.05 instead of dividing.
""", kj(F("1.26") / F("0.05")), [kj(F("-25.2")), kj(F("1.26")), kj(F("0.063"))])

idea("medium", H, "In measuring the heat of combustion of ethanol with a spirit lamp and a tin of water, the result is usually too **low**. What is the main reason?",
     "Some heat is lost to the air and the tin", ["Ethanol does not burn in air", "The water takes in too much heat", "The specific heat capacity of water is too low"], "B", r"""
Only the heat that reaches the **water** is measured. Much of the heat goes into the air and the tin.

Option Ethanol does not burn in air is wrong because it burns easily. Option The water takes in too much heat would make the result too high. Option The specific heat capacity of water is too low is wrong because water has a high, well-known value of 4.2 J/(g K).
""", "Page 206")

calc("medium", H, "[[2H2(g) + O2(g) -> 2H2O(l)]], $\\Delta H = -572$ kJ. What is the heat of **formation** of water?",
     r"$-286\text{ kJ/mol}$", [r"$-572\text{ kJ/mol}$", r"$+286\text{ kJ/mol}$", r"$-1144\text{ kJ/mol}$"], "C", r"""
The heat of formation is for **one mole** of water, but the equation makes two moles:

$\dfrac{-572}{2} = -286$ kJ/mol

Option $-572\text{ kJ/mol}$ is for two moles of water. Option $+286\text{ kJ/mol}$ has the sign for splitting water into its elements. Option $-1144\text{ kJ/mol}$ multiplies by 2 instead of dividing.
""", kj(-286), [kj(-572), kj(286), kj(-1144)])

# ======================= HARD =======================
calc("hard", H, "Use these heats of formation to find $\\Delta H$ for the burning of methane, in kJ/mol: [[CH4]] = $-75$, [[CO2]] = $-394$, [[H2O]] = $-286$.\n\n[[CH4(g) + 2O2(g) -> CO2(g) + 2H2O(l)]]",
     r"$-891\text{ kJ/mol}$", [r"$-605\text{ kJ/mol}$", r"$-1041\text{ kJ/mol}$", r"$+891\text{ kJ/mol}$"], "D", r"""
Oxygen is an element, so its heat of formation is 0.

Products: $-394 + 2(-286) = -966$

$\Delta H = -966 - (-75) = -891$ kJ/mol

Option $-605\text{ kJ/mol}$ uses only one mole of water. Option $-1041\text{ kJ/mol}$ adds the $-75$ instead of subtracting it. Option $+891\text{ kJ/mol}$ takes the products away from the reactants.
""", kj(-394 - 2 * 286 + 75), [kj(-394 - 286 + 75), kj(-394 - 572 - 75), kj(891)])

calc("hard", H, "100 $\\text{cm}^3$ of 1.0 $\\text{mol/dm}^3$ [[HCl]] is mixed with 100 $\\text{cm}^3$ of 1.0 $\\text{mol/dm}^3$ [[NaOH]] in a plastic cup. The temperature rises by 6.5 K. What is the heat of neutralisation? (Take the density of the solution as 1 $\\text{g/cm}^3$ and its specific heat capacity as 4.2 J/(g K).)",
     r"$-54.6\text{ kJ/mol}$", [r"$-27.3\text{ kJ/mol}$", r"$-5.46\text{ kJ/mol}$", r"$-109.2\text{ kJ/mol}$"], "A", r"""
Total mass of solution $= 200$ g

Heat $= 200 \times 4.2 \times 6.5 = 5{,}460$ J $= 5.46$ kJ

Moles of water formed $= \dfrac{100 \times 1.0}{1000} = 0.1$

$\Delta H = -\dfrac{5.46}{0.1} = -54.6$ kJ/mol

Option $-27.3\text{ kJ/mol}$ uses 100 g, the mass of only one solution. Option $-5.46\text{ kJ/mol}$ forgets to divide by the number of moles. Option $-109.2\text{ kJ/mol}$ halves the number of moles.
""", kj(-F("5.46") / F("0.1")), [kj(-F("27.3")), kj(-F("5.46")), kj(-F("109.2"))])

calc("hard", H, "The bond energies, in kJ/mol, are H–H = 436, Cl–Cl = 242 and H–Cl = 431. What is $\\Delta H$ for this reaction?\n\n[[H2(g) + Cl2(g) -> 2HCl(g)]]",
     r"$-184\text{ kJ}$", [r"$+247\text{ kJ}$", r"$+184\text{ kJ}$", r"$-1540\text{ kJ}$"], "B", r"""
Energy taken in to break bonds: $436 + 242 = 678$ kJ

Energy given out when **two** H–Cl bonds form: $2 \times 431 = 862$ kJ

$\Delta H = 678 - 862 = -184$ kJ

Option $+247\text{ kJ}$ counts only one H–Cl bond. Option $+184\text{ kJ}$ takes the energy of the broken bonds away from the energy of the formed bonds. Option $-1540\text{ kJ}$ adds the two amounts.
""", Q(436 + 242 - 2 * 431, "kJ"), [Q(436 + 242 - 431, "kJ"), Q(184, "kJ"), Q(-1540, "kJ")])

calc("hard", G, "A reaction has $\\Delta H = +120$ kJ/mol and $\\Delta S = +160$ J/(K mol). **Above** what temperature is it spontaneous?",
     "750 K", ["0.75 K", "1,333 K", "280 K"], "C", r"""
At the changeover, $\Delta G = 0$, so $T = \dfrac{\Delta H}{\Delta S}$

$T = \dfrac{120{,}000}{160} = 750$ K

Above this temperature, $T\Delta S$ is larger than $\Delta H$ and $\Delta G$ is negative.

Option 0.75 K divides 120 kJ by 160 J without changing the units. Option 1,333 K divides $\Delta S$ by $\Delta H$, with a slip in the powers of ten. Option 280 K adds the two numbers.
""", Q(F(120000, 160), "K"), [Q(F(120, 160), "K"), Q(F(160 * 1000, 120), "K"), Q(280, "K")], rounded=True)

idea("hard", G, "Ammonium trioxonitrate (V) dissolves in water by itself, although the change is **endothermic**. How can this happen?",
     "The entropy rises, and $T\\Delta S$ is greater than $\\Delta H$", ["The entropy falls, and $\\Delta G$ is positive", "Dissolving always gives out heat in the end", "The enthalpy change does not depend on heat"], "D", r"""
$\Delta G = \Delta H - T\Delta S$

The ordered crystal breaks up into free ions, so the **disorder** increases a lot. $T\Delta S$ is then larger than $\Delta H$, and $\Delta G$ is negative.

Option The entropy falls, and $\Delta G$ is positive would mean that the salt does not dissolve. Option Dissolving always gives out heat in the end is wrong because this solution stays colder. Option The enthalpy change does not depend on heat is wrong because the enthalpy change **is** the heat taken in or given out.
""", "Pages 206-212")

calc("hard", H, "[[C(s) + O2(g) -> CO2(g)]], $\\Delta H = -394$ kJ\n\n[[2CO(g) + O2(g) -> 2CO2(g)]], $\\Delta H = -566$ kJ\n\nWhat is the heat of **formation** of carbon (II) oxide?",
     r"$-111\text{ kJ/mol}$", [r"$+172\text{ kJ/mol}$", r"$-677\text{ kJ/mol}$", r"$+111\text{ kJ/mol}$"], "A", r"""
By Hess's law, going from C to [[CO]] and then to [[CO2]] gives the same total heat as going straight to [[CO2]].

One mole of [[CO]] burns with $\dfrac{-566}{2} = -283$ kJ.

$\Delta H_f(\mathrm{CO}) = -394 - (-283) = -111$ kJ/mol

Option $+172\text{ kJ/mol}$ forgets that the second equation burns **two** moles of [[CO]]. Option $-677\text{ kJ/mol}$ adds $-283$ instead of subtracting it. Option $+111\text{ kJ/mol}$ has the wrong sign.
""", kj(-394 + F(566, 2)), [kj(-394 + 566), kj(-394 - 283), kj(111)])

calc("hard", H, "The heat of combustion of propane, [[C3H8]], is $-2220$ kJ/mol. What mass of propane must be burnt to heat **5 kg** of water from 30 °C to 100 °C, if no heat is lost? (H = 1, C = 12; specific heat capacity of water = 4.2 J/(g K))",
     "29.1 g", ["41.6 g", "0.66 g", "12.5 g"], "B", r"""
Heat needed $= 5{,}000 \times 4.2 \times 70 = 1{,}470{,}000$ J $= 1{,}470$ kJ

Moles of propane $= \dfrac{1{,}470}{2{,}220} = 0.662$

Mass $= 0.662 \times 44 = 29.1$ g

Option 41.6 g uses 100 °C instead of a rise of 70 °C. Option 0.66 g is the number of moles. Option 12.5 g uses a rise of 30 °C, the starting temperature.
""", Q(F(1470, 2220) * Mr("C3H8"), "g"), [Q(F(2100, 2220) * 44, "g"), Q(F(1470, 2220), "g"), Q(F(630, 2220) * 44, "g")], rounded=True)

paper.write(sys.argv[1])
