r"""SS2 Hydrogen, oxygen and oxides questions (Essential Chemistry, Chapters 17 and 18, pages 288-304).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss2-hydrogen-and-oxygen.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Non-Metals and Their Compounds")
calc, idea = paper.calc, paper.idea
H, O = "Hydrogen", "Oxygen and oxides"

# ======================= EASY =======================
idea("easy", H, "A lighted splint is put into a test tube of gas, and there is a **'pop'** sound. Which gas is it?",
     "Hydrogen", ["Oxygen", "Nitrogen", "Carbon (IV) oxide"], "A", r"""
Hydrogen mixed with air burns very quickly with a **pop**. This is the test for hydrogen.

Option Oxygen makes a glowing splint burst into flame. Option Nitrogen puts out the splint. Option Carbon (IV) oxide also puts out the splint, and it turns lime water milky.
""", "Page 293")

idea("easy", O, "Which test shows that a gas is **oxygen**?",
     "It makes a glowing splint burst into flame", ["It turns lime water milky", "It burns with a pop", "It bleaches damp litmus paper"], "B", r"""
Oxygen supports burning so well that a **glowing splint** catches fire again in it.

Option It turns lime water milky is the test for carbon (IV) oxide. Option It burns with a pop is the test for hydrogen. Option It bleaches damp litmus paper is the test for chlorine.
""", "Page 299")

idea("easy", H, "Which two substances are used to make **hydrogen** in the school laboratory?",
     "Zinc and dilute hydrochloric acid", ["Copper and dilute hydrochloric acid", "Marble and dilute hydrochloric acid", "Zinc and sodium chloride solution"], "C", r"""
[[Zn(s) + 2HCl(aq) -> ZnCl2(aq) + H2(g)]]

Option Copper and dilute hydrochloric acid do not react, because copper is below hydrogen in the activity series. Option Marble and dilute hydrochloric acid give carbon (IV) oxide. Option Zinc and sodium chloride solution do not react.
""", "Page 288")

idea("easy", H, "Hydrogen is used to change **vegetable oil** into which product?",
     "Margarine", ["Soap", "Petrol", "Starch"], "D", r"""
With a nickel catalyst, hydrogen adds to the liquid oil and turns it into a solid fat. This is used to make **margarine**.

Option Soap is made by heating oil with an alkali. Option Petrol comes from crude oil. Option Starch is made by plants.
""", "Page 293")

idea("easy", O, "Which of these oxides is **acidic**?",
     "Sulphur (IV) oxide", ["Sodium oxide", "Calcium oxide", "Copper (II) oxide"], "A", r"""
Oxides of **non-metals** are usually acidic. Sulphur (IV) oxide forms an acid with water:

[[SO2(g) + H2O(l) -> H2SO3(aq)]]

Option Sodium oxide is basic and forms an alkali with water. Option Calcium oxide is also basic. Option Copper (II) oxide is basic but does not dissolve in water.
""", "Page 300")

idea("easy", O, "Which of these oxides is **neutral**?",
     "Carbon (II) oxide", ["Carbon (IV) oxide", "Zinc oxide", "Magnesium oxide"], "B", r"""
**Carbon (II) oxide** reacts with neither acids nor alkalis under ordinary conditions.

Option Carbon (IV) oxide is acidic. Option Zinc oxide is amphoteric, because it reacts with both acids and alkalis. Option Magnesium oxide is basic.
""", "Page 300")

idea("easy", O, "What is **ozone**?",
     "An allotrope of oxygen", ["An isotope of oxygen", "A compound of oxygen and hydrogen", "A mixture of oxygen and nitrogen"], "C", r"""
Oxygen, [[O2]], and ozone, [[O3]], are two forms of the **same element** in the same state, so they are allotropes.

Option An isotope of oxygen has a different number of neutrons, but ozone differs in the number of atoms in its molecule. Option A compound of oxygen and hydrogen describes water. Option A mixture of oxygen and nitrogen describes air.
""", "Pages 303-304")

idea("easy", O, "Doctors give patients a gas to help them **breathe**. Which gas is it?",
     "Oxygen", ["Hydrogen", "Chlorine", "Nitrogen"], "D", r"""
Extra **oxygen** helps people whose lungs are not working well. Divers and mountain climbers also carry it.

Option Hydrogen does not help breathing and is explosive with air. Option Chlorine is poisonous. Option Nitrogen is breathed in with air but is not used by the body.
""", "Page 299")

# ======================= MEDIUM =======================
idea("medium", H, "Hydrogen is passed over heated **black copper (II) oxide**. What is seen?",
     "The solid turns reddish-brown", ["The solid turns white", "The solid turns green", "There is no change"], "A", r"""
Hydrogen takes away the oxygen and leaves **copper metal**:

[[CuO(s) + H2(g) -> Cu(s) + H2O(g)]]

Option The solid turns white is wrong because no white substance is formed. Option The solid turns green is wrong because copper metal is reddish-brown, and only some copper salts are green. Option There is no change is wrong because hydrogen is a good reducing agent.
""", "Page 292")

idea("medium", H, "How should **dry** hydrogen be collected?",
     "In an upside-down gas jar, because it is lighter than air", ["In an upright gas jar, because it is heavier than air", "Over water, because it does not dissolve", "Over an alkali, because it is acidic"], "B", r"""
Hydrogen is about 14 times less dense than air, so it rises into the upside-down jar and pushes the air **down** and out.

Option In an upright gas jar, because it is heavier than air is wrong because the gas would escape upwards. Option Over water, because it does not dissolve gives hydrogen that is wet. Option Over an alkali, because it is acidic is wrong because hydrogen is neutral, and the gas would be wet.
""", "Page 289")

idea("medium", H, "Which metal can **not** be used with dilute acid to make hydrogen?",
     "Silver", ["Magnesium", "Zinc", "Iron"], "C", r"""
Only metals **above hydrogen** in the activity series push it out of dilute acids. Silver is below hydrogen.

Option Magnesium is well above hydrogen and reacts fast. Option Zinc is above hydrogen and is the usual choice. Option Iron is above hydrogen and reacts slowly.
""", "Page 291")

idea("medium", H, "What is formed when sodium metal is heated in dry **hydrogen**?",
     "Sodium hydride, [[NaH]]", ["Sodium hydroxide, [[NaOH]]", "Sodium oxide, [[Na2O]]", "No new substance"], "D", r"""
[[2Na(s) + H2(g) -> 2NaH(s)]]

Here hydrogen **gains** an electron and forms the hydride ion, [[H^-]].

Option Sodium hydroxide, [[NaOH]] needs oxygen or water, and neither is present. Option Sodium oxide, [[Na2O]] needs oxygen. Option No new substance is wrong because active metals do combine with hydrogen.
""", "Pages 292-293")

idea("medium", O, "**Zinc oxide** reacts with hydrochloric acid and also with sodium hydroxide solution. What type of oxide is it?",
     "Amphoteric", ["Neutral", "Acidic", "A peroxide"], "A", r"""
An **amphoteric** oxide behaves as a base with acids and as an acid with alkalis.

Option Neutral oxides react with neither acids nor alkalis. Option Acidic oxides react only with alkalis. Option A peroxide gives hydrogen peroxide with a dilute acid.
""", "Page 300")

idea("medium", O, "What mass change is seen when **magnesium ribbon** burns in oxygen, if all the ash is kept?",
     "The mass increases, because oxygen is added", ["The mass decreases, because the metal is destroyed", "The mass stays the same", "The mass decreases, because a gas is given off"], "B", r"""
The magnesium combines with oxygen from outside:

[[2Mg(s) + O2(g) -> 2MgO(s)]]

The ash contains all the magnesium **and** the oxygen it took in.

Option The mass decreases, because the metal is destroyed is wrong because no atoms are destroyed. Option The mass stays the same forgets the oxygen from the air. Option The mass decreases, because a gas is given off is wrong because the only product is a solid.
""", "Page 298")

idea("medium", O, "Which metal gives a **peroxide** when it burns in plenty of oxygen?",
     "Sodium", ["Iron", "Copper", "Magnesium"], "C", r"""
Very reactive metals can take in extra oxygen:

[[2Na(s) + O2(g) -> Na2O2(s)]]

Option Iron forms tri-iron tetraoxide, [[Fe3O4]]. Option Copper forms black copper (II) oxide. Option Magnesium forms the ordinary oxide, [[MgO]].
""", "Page 299")

idea("medium", O, "Hydrogen peroxide solution is kept in a **dark** bottle in a cool place. Why?",
     "Light and heat make it break down", ["It evaporates to form ozone", "It reacts with clear glass", "It turns into hydrogen gas"], "D", r"""
[[2H2O2(aq) -> 2H2O(l) + O2(g)]]

Light and heat speed up this **decomposition**.

Option It evaporates to form ozone is wrong because the gas formed is oxygen. Option It reacts with clear glass is wrong because glass is not attacked. Option It turns into hydrogen gas is wrong because the products are water and oxygen.
""", "Page 302")

calc("medium", O, "[[2H2O2 -> 2H2O + O2]]\n\nWhat volume of **oxygen**, at s.t.p., is given off by 6.8 g of hydrogen peroxide? (H = 1, O = 16; molar volume at s.t.p. = 22.4 $\\text{dm}^3$)",
     r"$2.24\text{ dm}^3$", [r"$4.48\text{ dm}^3$", r"$22.4\text{ dm}^3$", r"$1.12\text{ dm}^3$"], "A", r"""
Moles of [[H2O2]] $= \dfrac{6.8}{34} = 0.2$

2 moles of [[H2O2]] give 1 mole of oxygen, so there is 0.1 mole of oxygen: $0.1 \times 22.4 = 2.24\text{ dm}^3$

Option $4.48\text{ dm}^3$ uses a ratio of 1 : 1. Option $22.4\text{ dm}^3$ is the volume of 1 mole. Option $1.12\text{ dm}^3$ halves the volume once too often.
""", Q(F("6.8") / Mr("H2O2") / 2 * F("22.4"), "dm^3"), [Q(F("4.48"), "dm^3"), Q(F("22.4"), "dm^3"), Q(F("1.12"), "dm^3")])

idea("medium", O, "Ozone is used to treat drinking water in some cities. Which property makes it useful?",
     "It is a strong oxidising agent that kills germs", ["It is an alkali that softens water", "It is a solid that settles the mud", "It is a salt that adds a good taste"], "B", r"""
Ozone gives up oxygen easily, and this **oxidises** and kills bacteria.

Option It is an alkali that softens water is wrong because ozone is not an alkali. Option It is a solid that settles the mud is wrong because ozone is a gas, and alum is used to settle mud. Option It is a salt that adds a good taste is wrong because it is a form of an element.
""", "Pages 303-304")

idea("medium", H, "Liquid hydrogen and liquid oxygen are used in some **space rockets**. Which is the best reason for choosing hydrogen as the fuel?",
     "It gives a lot of heat for its small mass", ["It is the heaviest gas", "It does not burn", "It is a good conductor of electricity"], "C", r"""
Hydrogen gives out **more heat per gram** than petrol or any other common fuel, and a rocket must be as light as possible.

Option It is the heaviest gas is wrong because it is the lightest. Option It does not burn is wrong because it burns very well in oxygen. Option It is a good conductor of electricity is wrong because hydrogen gas does not conduct.
""", "Pages 293 and 299")

# ======================= HARD =======================
idea("hard", O, "The gas **dinitrogen (I) oxide**, [[N2O]], also relights a glowing splint. How can it be told apart from oxygen?",
     "Oxygen gives brown fumes with nitrogen (II) oxide, but dinitrogen (I) oxide does not", ["Dinitrogen (I) oxide turns lime water milky, but oxygen does not", "Oxygen burns with a pop, but dinitrogen (I) oxide does not", "Oxygen turns red litmus blue, but dinitrogen (I) oxide does not"], "D", r"""
Oxygen joins with colourless nitrogen (II) oxide at once to form a **brown** gas:

[[2NO(g) + O2(g) -> 2NO2(g)]]

Option Dinitrogen (I) oxide turns lime water milky, but oxygen does not is wrong because only carbon (IV) oxide and sulphur (IV) oxide do this. Option Oxygen burns with a pop, but dinitrogen (I) oxide does not is wrong because oxygen does not burn. Option Oxygen turns red litmus blue, but dinitrogen (I) oxide does not is wrong because both gases are neutral.
""", "Page 299")

idea("hard", O, "Acidified potassium iodide solution turns **brown** when hydrogen peroxide is added. In this reaction, what does the hydrogen peroxide do?\n\n[[H2O2 + 2KI + H2SO4 -> K2SO4 + I2 + 2H2O]]",
     "It oxidises iodide ions to iodine", ["It reduces iodide ions to iodine", "It acts as a catalyst", "It neutralises the acid"], "A", r"""
The iodide ions **lose** electrons and become brown iodine: [[2I^- -> I2 + 2e^-]]. The hydrogen peroxide takes these electrons, so it is the oxidising agent.

Option It reduces iodide ions to iodine is wrong because losing electrons is oxidation. Option It acts as a catalyst is wrong because it is used up in the equation. Option It neutralises the acid is wrong because hydrogen peroxide is not a base.
""", "Page 302")

calc("hard", H, "[[Fe2O3 + 3H2 -> 2Fe + 3H2O]]\n\nWhat volume of **hydrogen**, at s.t.p., is needed to reduce 8 g of iron (III) oxide completely? (O = 16, Fe = 56; molar volume at s.t.p. = 22.4 $\\text{dm}^3$)",
     r"$3.36\text{ dm}^3$", [r"$1.12\text{ dm}^3$", r"$0.373\text{ dm}^3$", r"$6.72\text{ dm}^3$"], "B", r"""
Moles of [[Fe2O3]] $= \dfrac{8}{160} = 0.05$

Moles of hydrogen $= 3 \times 0.05 = 0.15$

Volume $= 0.15 \times 22.4 = 3.36\text{ dm}^3$

Option $1.12\text{ dm}^3$ uses a ratio of 1 : 1. Option $0.373\text{ dm}^3$ divides by 3 instead of multiplying. Option $6.72\text{ dm}^3$ doubles the answer because hydrogen has two atoms in a molecule.
""", Q(8 / Mr("Fe2O3") * 3 * F("22.4"), "dm^3"), [Q(F("1.12"), "dm^3"), Q(F("1.12") / 3, "dm^3"), Q(F("6.72"), "dm^3")], rounded=True)

idea("hard", O, "Red lead, [[Pb3O4]], behaves as if it is a mixture of two oxides. Which formula shows this correctly?",
     "$\\mathrm{2PbO \\cdot PbO_2}$", ["$\\mathrm{PbO \\cdot 2PbO_2}$", "$\\mathrm{Pb_2O \\cdot PbO_3}$", "$\\mathrm{3PbO \\cdot PbO}$"], "C", r"""
$\mathrm{2PbO \cdot PbO_2}$ has $2 + 1 = 3$ lead atoms and $2 + 2 = 4$ oxygen atoms, which is [[Pb3O4]]. Lead shows its usual oxidation numbers, +2 and +4.

Option $\mathrm{PbO \cdot 2PbO_2}$ has 3 lead atoms but 5 oxygen atoms. Option $\mathrm{Pb_2O \cdot PbO_3}$ has the right numbers of atoms, but lead does not form these two oxides. Option $\mathrm{3PbO \cdot PbO}$ has 4 lead atoms and 4 oxygen atoms.
""", "Page 301")

idea("hard", H, "Hydrogen has one outer electron, like the elements in Group 1. Why is it also said to be like the **halogens**?",
     "It needs one more electron to fill its outer shell", ["It has seven outer electrons", "It is a coloured gas", "It forms salts with every metal"], "D", r"""
Hydrogen has one electron, and its only shell holds two. Like a halogen, it is **one electron short** of a noble gas structure. It also exists as molecules of two atoms, [[H2]].

Option It has seven outer electrons is wrong because it has only one electron. Option It is a coloured gas is wrong because it is colourless. Option It forms salts with every metal is wrong because it combines only with the more active metals.
""", "Page 288")

idea("hard", O, "Three oxides are added to water with litmus. X turns red litmus blue, Y turns blue litmus red and Z does not dissolve. Z then reacts with acid and also with alkali. What could X, Y and Z be?",
     "X = [[Na2O]], Y = [[SO3]], Z = [[Al2O3]]", ["X = [[SO3]], Y = [[Na2O]], Z = [[Al2O3]]", "X = [[Na2O]], Y = [[Al2O3]], Z = [[SO3]]", "X = [[Al2O3]], Y = [[SO3]], Z = [[Na2O]]"], "A", r"""
X forms an **alkali**, so it is a basic oxide of an active metal. Y forms an **acid**, so it is the oxide of a non-metal. Z is **amphoteric** and insoluble, like aluminium oxide.

Option X = [[SO3]], Y = [[Na2O]], Z = [[Al2O3]] has the acidic and basic oxides the wrong way round. Option X = [[Na2O]], Y = [[Al2O3]], Z = [[SO3]] is wrong because sulphur (VI) oxide dissolves in water. Option X = [[Al2O3]], Y = [[SO3]], Z = [[Na2O]] is wrong because sodium oxide dissolves in water.
""", "Page 300")

idea("hard", H, "In industry, water gas ([[CO]] and [[H2]]) is mixed with **more steam** and passed over a hot catalyst. What is the purpose?",
     "To change the carbon (II) oxide and get more hydrogen", ["To cool the gases until they become liquid", "To change the hydrogen back into water", "To remove the hydrogen from the mixture"], "B", r"""
[[CO(g) + H2O(g) <=> CO2(g) + H2(g)]]

The carbon (II) oxide becomes carbon (IV) oxide, which is easy to remove, and **more hydrogen** is formed from the steam.

Option To cool the gases until they become liquid is wrong because the catalyst is hot. Option To change the hydrogen back into water would lose the product. Option To remove the hydrogen from the mixture is wrong because hydrogen is what is wanted.
""", "Page 290")

paper.write(sys.argv[1])
