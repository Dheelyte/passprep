r"""SS1 Oxides of carbon and trioxocarbonate (IV) salts questions (Essential Chemistry, Chapter 8, pages 154-164).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss1-oxides-of-carbon-and-trioxocarbonates.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Carbon and Its Compounds")
calc, idea = paper.calc, paper.idea
O, T = "Oxides of carbon", "Trioxocarbonate (IV) salts"
g, dm = lambda v: Q(v, "g"), lambda v: Q(v, "dm^3")

# ======================= EASY =======================
idea("easy", O, "Ice cream sellers sometimes use **solid carbon (IV) oxide** to keep ice cream cold. What is its common name?",
     "Dry ice", ["Soda ash", "Quicklime", "Washing soda"], "A", r"""
Solid carbon (IV) oxide is called **dry ice** because it changes straight to a gas and leaves no liquid.

Option Soda ash is anhydrous sodium trioxocarbonate (IV). Option Quicklime is calcium oxide. Option Washing soda is hydrated sodium trioxocarbonate (IV).
""", "Pages 156-157")

idea("easy", O, "Why is **carbon (II) oxide** so dangerous to breathe in?",
     "It joins with haemoglobin and stops it carrying oxygen", ["It burns the lungs like a strong acid", "It turns the blood into carbon", "It smells so bad that people faint"], "B", r"""
Carbon (II) oxide holds on to the **haemoglobin** in red blood cells much more strongly than oxygen does, so the body is starved of oxygen.

Option It burns the lungs like a strong acid is wrong because the gas is neutral. Option It turns the blood into carbon is wrong because no such change takes place. Option It smells so bad that people faint is wrong because it has **no smell**, which makes it even more dangerous.
""", "Page 159")

idea("easy", O, "About what percentage of the air by volume is **carbon (IV) oxide**?",
     r"$0.04\%$", [r"$4\%$", r"$21\%$", r"$78\%$"], "C", r"""
Air contains only about **0.04%** carbon (IV) oxide. Older books give 0.03%, because the amount has been rising.

Option $4\%$ is about the amount in the air that we breathe **out**. Option $21\%$ is the percentage of oxygen. Option $78\%$ is the percentage of nitrogen.
""", "Page 154")

idea("easy", T, "Limestone, marble and chalk are all forms of the same compound. Which compound is it?",
     "[[CaCO3]]", ["[[CaO]]", "[[Ca(OH)2]]", "[[CaSO4]]"], "D", r"""
All three are mostly **calcium trioxocarbonate (IV)**, [[CaCO3]].

Option [[CaO]] is quicklime, which is made by heating limestone. Option [[Ca(OH)2]] is slaked lime. Option [[CaSO4]] is found in gypsum and plaster of Paris.
""", "Pages 146 and 168")

idea("easy", O, "Which property makes carbon (IV) oxide good for putting out fires?",
     "It is denser than air and does not burn", ["It is lighter than air and does not burn", "It gives out oxygen", "It is a good fuel"], "A", r"""
The heavy gas settles over the fire like a **blanket** and keeps the air away.

Option It is lighter than air and does not burn is wrong because a lighter gas would float away from the fire. Option It gives out oxygen would make the fire burn better. Option It is a good fuel is wrong because carbon (IV) oxide can't burn.
""", "Page 156")

idea("easy", O, "A petrol generator is run in a closed room. Which **poisonous** gas builds up when the fuel does not get enough air?",
     "Carbon (II) oxide", ["Nitrogen", "Water vapour", "Oxygen"], "B", r"""
When fuel burns in too little air, its carbon is only partly oxidised and forms **carbon (II) oxide**. This gas has killed many families in Nigeria. A generator must always be kept outside.

Option Nitrogen is most of the ordinary air and is not poisonous. Option Water vapour is formed too, but it is harmless. Option Oxygen is used up, not made.
""", "Page 157")

idea("easy", T, "Which of these trioxocarbonates (IV) **dissolves** in water?",
     "[[Na2CO3]]", ["[[CaCO3]]", "[[ZnCO3]]", "[[CuCO3]]"], "C", r"""
Only the trioxocarbonates (IV) of sodium, potassium and ammonium are soluble. [[Na2CO3]] is one of these.

Option [[CaCO3]] is insoluble, and that is why limestone rocks last so long. Option [[ZnCO3]] is insoluble. Option [[CuCO3]] is insoluble too.
""", "Pages 159-162")

idea("easy", T, "**Baking powder** contains sodium hydrogen trioxocarbonate (IV). Which gas does it give off to make a cake rise?",
     "Carbon (IV) oxide", ["Oxygen", "Nitrogen", "Ammonia"], "D", r"""
In the hot oven, sodium hydrogen trioxocarbonate (IV) breaks down:

[[2NaHCO3(s) -> Na2CO3(s) + H2O(g) + CO2(g)]]

Bubbles of **carbon (IV) oxide** make the cake light.

Option Oxygen stays combined in the products. Option Nitrogen is wrong because the compound contains no nitrogen. Option Ammonia is wrong for the same reason.
""", "Page 163")

# ======================= MEDIUM =======================
idea("medium", O, "Carbon (IV) oxide is bubbled into lime water. It turns milky, but after a longer time it becomes **clear** again. Why?",
     "The solid changes into a soluble salt", ["The solid turns into a gas", "The solid sinks and can't be seen", "The lime water runs out of water"], "A", r"""
Extra carbon (IV) oxide changes the white [[CaCO3]] into calcium hydrogen trioxocarbonate (IV), which **dissolves**:

[[CaCO3(s) + H2O(l) + CO2(g) -> Ca(HCO3)2(aq)]]

Option The solid turns into a gas is wrong because calcium compounds are not gases. Option The solid sinks and can't be seen is wrong because a white layer would show at the bottom. Option The lime water runs out of water is wrong because bubbling a gas does not remove the water.
""", "Page 156")

idea("medium", O, "Dry carbon (IV) oxide can be collected in an **upright** open gas jar, with the delivery tube reaching the bottom. Why does this work?",
     "It is denser than air", ["It is lighter than air", "It does not dissolve in water", "It reacts with the air in the jar"], "B", r"""
The relative molecular mass of [[CO2]] is 44, and that of air is about 29. The **denser** gas fills the jar from the bottom and pushes the air out at the top.

Option It is lighter than air would need the jar to be upside down. Option It does not dissolve in water has nothing to do with this method, and the gas does dissolve slightly. Option It reacts with the air in the jar is wrong because it does not react with air.
""", "Page 155")

idea("medium", O, "A mixture of carbon (II) oxide and carbon (IV) oxide is bubbled through **concentrated sodium hydroxide** solution. What comes out?",
     "Carbon (II) oxide only", ["Carbon (IV) oxide only", "Both gases", "Neither gas"], "C", r"""
Carbon (IV) oxide is acidic, so the alkali absorbs it:

[[2NaOH(aq) + CO2(g) -> Na2CO3(aq) + H2O(l)]]

Carbon (II) oxide is **neutral**, so it passes through.

Option Carbon (IV) oxide only has the two the wrong way round. Option Both gases is wrong because the acidic gas is absorbed. Option Neither gas is wrong because the neutral gas does not react.
""", "Pages 157-159")

idea("medium", T, "The same mass of each solid is heated with a Bunsen burner. Which one gives off **no** carbon (IV) oxide?",
     "Sodium trioxocarbonate (IV)", ["Copper (II) trioxocarbonate (IV)", "Zinc trioxocarbonate (IV)", "Sodium hydrogen trioxocarbonate (IV)"], "D", r"""
The trioxocarbonates (IV) of the very reactive metals **sodium** and potassium are stable to heat.

Option Copper (II) trioxocarbonate (IV) breaks down easily to its oxide and carbon (IV) oxide. Option Zinc trioxocarbonate (IV) does the same. Option Sodium hydrogen trioxocarbonate (IV) breaks down to [[Na2CO3]], water and carbon (IV) oxide.
""", "Pages 161-163")

calc("medium", T, "4.2 g of sodium hydrogen trioxocarbonate (IV) is heated until its mass is constant. What mass is **lost**? (H = 1, C = 12, O = 16, Na = 23)\n\n[[2NaHCO3(s) -> Na2CO3(s) + H2O(g) + CO2(g)]]",
     "1.55 g", ["1.10 g", "2.65 g", "3.10 g"], "A", r"""
168 g of [[NaHCO3]] gives off $18 + 44 = 62$ g of water and carbon (IV) oxide.

$\dfrac{4.2}{168} \times 62 = 1.55$ g

Option 1.10 g counts the carbon (IV) oxide but forgets the water. Option 2.65 g is the mass of solid **left**. Option 3.10 g uses 84 g instead of 168 g, as if the equation had only one [[NaHCO3]].
""", g(F("4.2") / 168 * 62), [g(F("4.2") / 168 * 44), g(F("4.2") / 168 * 106), g(F("4.2") / 84 * 62)])

idea("medium", O, "Burning magnesium goes on burning in a jar of carbon (IV) oxide. A white ash and some **black specks** are formed. What are the black specks?",
     "Carbon", ["Magnesium oxide", "Unburnt magnesium", "Magnesium trioxocarbonate (IV)"], "B", r"""
Magnesium is so reactive that it takes the oxygen away from carbon (IV) oxide and leaves **carbon**:

[[2Mg(s) + CO2(g) -> 2MgO(s) + C(s)]]

Option Magnesium oxide is the white ash. Option Unburnt magnesium is silvery, not black. Option Magnesium trioxocarbonate (IV) is a white solid.
""", "Page 156")

idea("medium", O, "Look at this reaction: [[PbO(s) + CO(g) -> Pb(s) + CO2(g)]]. What happens to the **carbon (II) oxide**?",
     "It is oxidised", ["It is reduced", "It is neutralised", "It is not changed"], "C", r"""
Carbon (II) oxide **gains** oxygen and becomes carbon (IV) oxide, so it is oxidised. It is the reducing agent, because it takes the oxygen from the lead (II) oxide.

Option It is reduced describes the lead (II) oxide, which loses oxygen. Option It is neutralised is wrong because this is not a reaction between an acid and a base. Option It is not changed is wrong because a new substance, [[CO2]], is formed.
""", "Page 159")

idea("medium", T, "How would you show that a white powder contains the **trioxocarbonate (IV)** ion?",
     "Add dilute acid and pass the gas into lime water", ["Add dilute acid and hold a glowing splint in the gas", "Warm it with an alkali and test the gas with red litmus", "Dissolve it in water and add silver trioxonitrate (V)"], "D", r"""
With dilute acid, the powder fizzes and gives off carbon (IV) oxide, which turns **lime water milky**:

[[CO3^2-(aq) + 2H^+(aq) -> H2O(l) + CO2(g)]]

Option Add dilute acid and hold a glowing splint in the gas is the test for oxygen. Option Warm it with an alkali and test the gas with red litmus is the test for ammonium salts. Option Dissolve it in water and add silver trioxonitrate (V) is used to test for chlorides.
""", "Page 162")

idea("medium", T, "Green copper (II) trioxocarbonate (IV) is heated strongly in a test tube. What is the colour of the solid that is **left**?",
     "Black", ["Green", "Blue", "White"], "A", r"""
The compound breaks down to **black** copper (II) oxide:

[[CuCO3(s) -> CuO(s) + CO2(g)]]

Option Green is the colour before heating. Option Blue is the colour of hydrated copper (II) tetraoxosulphate (VI). Option White is the colour of the solid left by zinc trioxocarbonate (IV) after cooling.
""", "Pages 155 and 161")

calc("medium", O, "What volume of carbon (IV) oxide, measured at s.t.p., is given off when 5.0 g of pure marble reacts with excess hydrochloric acid? (C = 12, O = 16, Ca = 40; molar volume at s.t.p. = 22.4 $\\text{dm}^3$)\n\n[[CaCO3(s) + 2HCl(aq) -> CaCl2(aq) + H2O(l) + CO2(g)]]",
     r"$1.12\text{ dm}^3$", [r"$2.24\text{ dm}^3$", r"$0.56\text{ dm}^3$", r"$4.48\text{ dm}^3$"], "B", r"""
Moles of [[CaCO3]] $= \dfrac{5.0}{100} = 0.05$

1 mole of [[CaCO3]] gives 1 mole of [[CO2]]: $0.05 \times 22.4 = 1.12\text{ dm}^3$

Option $2.24\text{ dm}^3$ doubles the moles because of the 2 in front of [[HCl]]. Option $0.56\text{ dm}^3$ halves them for the same reason. Option $4.48\text{ dm}^3$ divides 22.4 by 5.0.
""", dm(F(5, 100) * F("22.4")), [dm(F("2.24")), dm(F("0.56")), dm(F("22.4") / 5)])

idea("medium", O, "Which process **removes** carbon (IV) oxide from the air?",
     "Photosynthesis", ["Respiration", "Burning of petrol", "Decay of dead leaves"], "C", r"""
In **photosynthesis**, green plants use carbon (IV) oxide, water and sunlight to make sugar:

[[6CO2(g) + 6H2O(l) -> C6H12O6(aq) + 6O2(g)]]

Option Respiration is the opposite. Living things break down sugar and give out carbon (IV) oxide. Option Burning of petrol turns its carbon into carbon (IV) oxide. Option Decay of dead leaves also gives out the gas.
""", "Pages 163-164")

# ======================= HARD =======================
idea("hard", T, "The Solvay process makes sodium trioxocarbonate (IV), but it can't be used in the same way to make **potassium** trioxocarbonate (IV). Why?",
     "Potassium hydrogen trioxocarbonate (IV) is too soluble to come out of the solution", ["Potassium chloride does not dissolve in water", "Potassium does not form a trioxocarbonate (IV)", "Potassium chloride reacts violently with ammonia"], "D", r"""
In the process, sodium hydrogen trioxocarbonate (IV) separates as a **solid**, because it is only slightly soluble in the cold solution. It is then filtered off and heated. The potassium salt would stay dissolved.

Option Potassium chloride does not dissolve in water is wrong because it is very soluble. Option Potassium does not form a trioxocarbonate (IV) is wrong because [[K2CO3]] is well known. Option Potassium chloride reacts violently with ammonia is wrong because the two do not react.
""", "Page 160; WAEC syllabus 12")

calc("hard", T, "10.0 g of a mixture of [[Na2CO3]] and [[NaHCO3]] is heated until its mass is constant. The loss in mass is 1.55 g. What percentage of the mixture is [[Na2CO3]]? (H = 1, C = 12, O = 16, Na = 23)\n\n[[2NaHCO3(s) -> Na2CO3(s) + H2O(g) + CO2(g)]]",
     r"$58\%$", [r"$42\%$", r"$84.5\%$", r"$79\%$"], "A", r"""
Only [[NaHCO3]] breaks down. 168 g of it loses 62 g, so a loss of 1.55 g comes from

$\dfrac{1.55}{62} \times 168 = 4.2$ g of [[NaHCO3]]

Mass of [[Na2CO3]] $= 10.0 - 4.2 = 5.8$ g, which is $58\%$.

Option $42\%$ is the percentage of [[NaHCO3]]. Option $84.5\%$ takes the loss, 1.55 g, as the mass of [[NaHCO3]]. Option $79\%$ uses 84 g instead of 168 g for the two [[NaHCO3]] in the equation.
""", Q((10 - F("1.55") / 62 * 168) * 10, "%"), [Q(42, "%"), Q((10 - F("1.55")) * 10, "%"), Q((10 - F("1.55") / 62 * 84) * 10, "%")])

calc("hard", O, "9.0 g of ethanedioic acid is heated with concentrated tetraoxosulphate (VI) acid. The gases are passed through excess potassium hydroxide solution. What volume of gas is left, measured dry at s.t.p.? (H = 1, C = 12, O = 16; molar volume at s.t.p. = 22.4 $\\text{dm}^3$)\n\n[[H2C2O4(s) -> CO(g) + CO2(g) + H2O(l)]]",
     r"$2.24\text{ dm}^3$", [r"$4.48\text{ dm}^3$", r"$1.12\text{ dm}^3$", r"$6.72\text{ dm}^3$"], "B", r"""
Moles of acid $= \dfrac{9.0}{90} = 0.1$, which gives 0.1 mole of [[CO]] and 0.1 mole of [[CO2]].

The alkali absorbs the [[CO2]]. Only the [[CO]] is left: $0.1 \times 22.4 = 2.24\text{ dm}^3$

Option $4.48\text{ dm}^3$ counts both gases. Option $1.12\text{ dm}^3$ shares 0.1 mole between the two gases. Option $6.72\text{ dm}^3$ counts all three products.
""", dm(9 / Mr("H2C2O4") * F("22.4")), [dm(F("4.48")), dm(F("1.12")), dm(F("6.72"))])

idea("hard", T, "You have two white powders. One is [[Na2CO3]] and the other is [[NaHCO3]]. A solution of each is made in cold water. Which test shows **which is which**?",
     "Add magnesium tetraoxosulphate (VI) solution", ["Add dilute hydrochloric acid", "Test with red litmus paper", "Do a flame test"], "C", r"""
[[Na2CO3]] gives a white precipitate at once, but [[NaHCO3]] gives none in the cold:

[[Mg^2+(aq) + CO3^2-(aq) -> MgCO3(s)]]

Option Add dilute hydrochloric acid makes **both** fizz. Option Test with red litmus paper turns it blue with both, because both solutions are alkaline. Option Do a flame test gives a yellow flame with both, because both contain sodium.
""", "Page 163")

calc("hard", T, r"8.4 g of a trioxocarbonate (IV), $\mathrm{XCO_3}$, reacts completely with acid and gives 4.4 g of carbon (IV) oxide. What is the relative atomic mass of the metal X? (C = 12, O = 16)",
     "24", ["84", "40", "12"], "D", r"""
Moles of [[CO2]] $= \dfrac{4.4}{44} = 0.1$, so there is 0.1 mole of $\mathrm{XCO_3}$.

Relative mass of $\mathrm{XCO_3} = \dfrac{8.4}{0.1} = 84$

$X = 84 - 60 = 24$ (magnesium)

Option 84 is the mass of the whole compound. Option 40 takes away 44, the mass of [[CO2]], instead of 60, the mass of [[CO3]]. Option 12 halves the answer, or gives the atomic number of magnesium.
""", F("8.4") / F("0.1") - 60, [F(84), F(40), F(12)])

calc("hard", O, "25 $\\text{cm}^3$ of carbon (IV) oxide is passed over red-hot charcoal. Only part of it reacts, and the volume of gas at the end is 40 $\\text{cm}^3$. How much carbon (IV) oxide did **not** react? All volumes are measured at the same temperature and pressure.\n\n[[CO2(g) + C(s) -> 2CO(g)]]",
     r"$10\text{ cm}^3$", [r"$15\text{ cm}^3$", r"$30\text{ cm}^3$", r"$5\text{ cm}^3$"], "A", r"""
Let $x\text{ cm}^3$ of carbon (IV) oxide react. It gives $2x\text{ cm}^3$ of carbon (II) oxide.

$(25 - x) + 2x = 40$, so $x = 15$

Left over: $25 - 15 = 10\text{ cm}^3$

Option $15\text{ cm}^3$ is the volume that **did** react. Option $30\text{ cm}^3$ is the volume of carbon (II) oxide formed. Option $5\text{ cm}^3$ takes the 40 $\text{cm}^3$ as all carbon (II) oxide, so that 20 $\text{cm}^3$ reacted.
""", Q(25 - (40 - 25), "cm^3"), [Q(15, "cm^3"), Q(30, "cm^3"), Q(25 - 20, "cm^3")])

idea("hard", T, "A cement factory gives off carbon (IV) oxide when it burns its fuel. What is the **other** main source of the gas in the factory?",
     "The limestone breaks down when it is heated", ["The clay burns in the kiln", "The quicklime reacts with water", "The cement sets hard"], "B", r"""
Heating limestone, [[CaCO3]], drives off a large amount of carbon (IV) oxide:

[[CaCO3(s) -> CaO(s) + CO2(g)]]

Option The clay burns in the kiln is wrong because clay is not a fuel and contains almost no carbon. Option The quicklime reacts with water gives slaked lime and heat, but no gas from carbon. Option The cement sets hard is a reaction with water that gives off no carbon (IV) oxide.
""", "Pages 154, 161 and 173")

paper.write(sys.argv[1])
