r"""SS3 Aluminium and tin questions (Essential Chemistry, Chapter 29, pages 513-523).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss3-aluminium-and-tin.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Metals and Their Compounds")
calc, idea = paper.calc, paper.idea
A, T = "Aluminium", "Tin"
FC = 96500

# ======================= EASY =======================
idea("easy", A, "What is the main ore of **aluminium**?",
     "Bauxite", ["Haematite", "Cassiterite", "Limestone"], "A", r"""
**Bauxite** is hydrated aluminium oxide, with iron (III) oxide and other impurities.

Option Haematite is an ore of iron. Option Cassiterite is an ore of tin. Option Limestone is calcium trioxocarbonate (IV).
""", "Page 513")

idea("easy", T, "Where in Nigeria are the best-known deposits of **tin** ore?",
     "The Jos Plateau", ["Lagos Island", "The Niger Delta", "Lake Chad"], "B", r"""
Tin ore has been mined on the **Jos Plateau** for more than a hundred years.

Option Lagos Island is a business area, not a mining area. Option The Niger Delta is known for crude oil. Option Lake Chad is known for fishing and natural soda.
""", "Page 520")

idea("easy", A, "Why are aluminium alloys used to build **aeroplanes**?",
     "They are light but strong", ["They are heavy and soft", "They are magnetic", "They melt at room temperature"], "C", r"""
Aluminium has a **low density**. Small amounts of copper and magnesium make it much stronger.

Option They are heavy and soft is the opposite of what is needed. Option They are magnetic is wrong because aluminium is not. Option They melt at room temperature is wrong because aluminium melts at 660 °C.
""", "Page 516")

idea("easy", T, "What is the main ore of **tin** called?",
     "Cassiterite", ["Galena", "Bauxite", "Gypsum"], "D", r"""
**Cassiterite**, or tinstone, is tin (IV) oxide, [[SnO2]].

Option Galena is lead (II) sulphide. Option Bauxite is the main ore of aluminium. Option Gypsum is hydrated calcium tetraoxosulphate (VI).
""", "Page 520")

idea("easy", A, "What is the formula of **aluminium oxide**?",
     "[[Al2O3]]", ["[[AlO]]", "[[Al3O2]]", "[[AlO3]]"], "A", r"""
The ions are $\mathrm{Al^{3+}}$ and $\mathrm{O^{2-}}$. Two aluminium ions balance **three** oxide ions.

Option [[AlO]] does not balance the charges. Option [[Al3O2]] has the numbers the wrong way round. Option [[AlO3]] has only one aluminium ion for three oxide ions.
""", "Page 513")

idea("easy", T, "**Solder**, used to join wires, is a mixture of tin and which other metal?",
     "Lead", ["Gold", "Sodium", "Iron"], "B", r"""
Tin and **lead** form an alloy with a low melting point. Lead-free solders are now common, because lead is poisonous.

Option Gold is too expensive and is not in ordinary solder. Option Sodium is far too reactive. Option Iron would make the alloy hard to melt.
""", "Page 521")

idea("easy", A, "Why is aluminium used for overhead **electric cables**?",
     "It is light and conducts well", ["It does not conduct electricity", "It rusts quickly", "It is heavier than copper"], "C", r"""
Light cables put less weight on the poles, and aluminium is a **good conductor**.

Option It does not conduct electricity would make it useless as a cable. Option It rusts quickly is wrong because only iron rusts, and aluminium resists corrosion. Option It is heavier than copper is wrong because it is about three times lighter.
""", "Page 516")

idea("easy", T, "Steel food cans are coated with a thin layer of **tin**. Why?",
     "Tin does not corrode easily and is not poisonous", ["Tin makes the food taste sweet", "Tin is cheaper than air", "Tin reacts quickly with the food"], "D", r"""
The tin keeps air and water away from the steel, and it is **safe** to use with food.

Option Tin makes the food taste sweet is not true. Option Tin is cheaper than air makes no sense, because air is free. Option Tin reacts quickly with the food would spoil the food.
""", "Page 521")

# ======================= MEDIUM =======================
idea("medium", A, "In the extraction of aluminium, purified aluminium oxide is dissolved in molten **cryolite**. Why?",
     "The mixture melts at a much lower temperature than the oxide", ["Cryolite reduces the oxide to aluminium", "Cryolite removes the iron (III) oxide", "Cryolite stops the electric current"], "A", r"""
Pure aluminium oxide melts above 2,000 °C. Dissolved in cryolite, it can be electrolysed at about **1,000 °C**, which saves energy.

Option Cryolite reduces the oxide to aluminium is wrong because electricity does this. Option Cryolite removes the iron (III) oxide is wrong because sodium hydroxide is used for that, earlier on. Option Cryolite stops the electric current is wrong because the melt must conduct.
""", "Page 513")

idea("medium", A, "The **graphite anodes** in an aluminium cell must be replaced often. Why?",
     "They burn away in the oxygen that is formed there", ["They dissolve in the molten aluminium", "They melt at 1,000 °C", "They turn into diamond"], "B", r"""
Oxygen is given off at the anodes. At this high temperature it reacts with the graphite: [[C + O2 -> CO2]]

Option They dissolve in the molten aluminium is wrong because the aluminium collects at the cathode. Option They melt at 1,000 °C is wrong because graphite has a very high melting point. Option They turn into diamond does not happen in the cell.
""", "Page 514")

idea("medium", A, "Bauxite is heated with concentrated **sodium hydroxide** solution before electrolysis. How does this purify it?",
     "Aluminium oxide dissolves, but iron (III) oxide does not", ["Iron (III) oxide dissolves, but aluminium oxide does not", "Both oxides dissolve", "Both oxides are reduced to metals"], "C", r"""
Aluminium oxide is **amphoteric**, so it dissolves in the alkali. Iron (III) oxide is basic, so it stays as a solid and is filtered off.

Option Iron (III) oxide dissolves, but aluminium oxide does not has the two the wrong way round. Option Both oxides dissolve would not separate them. Option Both oxides are reduced to metals is wrong because sodium hydroxide is not a reducing agent.
""", "Page 513")

idea("medium", T, "How is tin obtained from **tin (IV) oxide**?",
     "By heating it with coke", ["By electrolysis of its solution", "By dissolving it in water", "By adding copper to it"], "D", r"""
Tin is below carbon in reactivity, so **carbon** can reduce its oxide: [[SnO2 + 2C -> Sn + 2CO]]

Option By electrolysis of its solution is wrong because the oxide does not dissolve in water. Option By dissolving it in water is wrong for the same reason. Option By adding copper to it is wrong because copper is less reactive than tin.
""", "Page 520")

idea("medium", A, "[[2Al + Fe2O3 -> Al2O3 + 2Fe]]\n\nThis reaction gives molten iron for **welding** railway lines. Why does it happen?",
     "Aluminium is more reactive than iron", ["Iron is more reactive than aluminium", "Aluminium is a catalyst", "Iron (III) oxide is a reducing agent"], "A", r"""
Aluminium holds oxygen **more strongly**, so it takes it from the iron (III) oxide. So much heat is given out that the iron melts.

Option Iron is more reactive than aluminium is the opposite of the truth. Option Aluminium is a catalyst is wrong because it is used up. Option Iron (III) oxide is a reducing agent is wrong because it is the oxidising agent.
""", "Pages 515-516")

idea("medium", T, "Before tin ore is reduced, it is **roasted** in air. What does this do?",
     "It removes sulphur and arsenic as gaseous oxides", ["It melts the tin (IV) oxide", "It turns the ore into tin chloride", "It adds carbon to the ore"], "B", r"""
The impurities burn and leave as **volatile oxides**. The tin (IV) oxide is not changed.

Option It melts the tin (IV) oxide is wrong because the oxide has a very high melting point. Option It turns the ore into tin chloride is wrong because no chlorine is present. Option It adds carbon to the ore is done in the next step, with coke.
""", "Page 520")

idea("medium", A, "Why should aluminium pots **not** be cleaned with caustic soda?",
     "Aluminium reacts with it and dissolves, giving off hydrogen", ["Caustic soda turns aluminium into iron", "Caustic soda makes aluminium magnetic", "Aluminium turns it into an acid"], "C", r"""
The alkali removes the oxide layer and then attacks the **metal**, giving soluble sodium aluminate (III) and hydrogen.

Option Caustic soda turns aluminium into iron is impossible, because one element can't turn into another in a chemical reaction. Option Caustic soda makes aluminium magnetic is not true. Option Aluminium turns it into an acid is wrong because the solution stays alkaline.
""", "Page 515")

idea("medium", T, "Which two **oxidation numbers** does tin usually show in its compounds?",
     "+2 and +4", ["+1 and +2", "+2 and +3", "+3 and +5"], "D", r"""
Tin is in Group 4. It can use two or all **four** of its outer electrons, as in [[SnCl2]] and [[SnCl4]].

Option +1 and +2 are shown by copper. Option +2 and +3 are shown by iron. Option +3 and +5 are shown by elements of Group 5, such as phosphorus.
""", "Pages 520-521")

idea("medium", A, "Aluminium hydroxide is **amphoteric**. What does this mean?",
     "It reacts with both acids and alkalis", ["It reacts with acids only", "It does not react with anything", "It dissolves easily in water"], "A", r"""
With an acid it acts as a base: [[Al(OH)3 + 3HCl -> AlCl3 + 3H2O]]. With an **alkali** it acts as an acid and forms an aluminate (III).

Option It reacts with acids only describes a basic hydroxide, such as that of iron (III). Option It does not react with anything is wrong. Option It dissolves easily in water is wrong because it is almost insoluble.
""", "Page 517")

idea("medium", T, "Impure tin is heated gently on a **sloping** surface. Pure tin runs down and leaves the impurities behind. Which property of tin makes this possible?",
     "Its low melting point", ["Its high density", "Its silvery colour", "Its reaction with water"], "B", r"""
Tin melts at about **232 °C**. The impurities do not melt at this temperature, or turn into solid oxides.

Option Its high density does not separate it from solids in this way. Option Its silvery colour does not help to separate it. Option Its reaction with water is not important, because tin does not react with cold water.
""", "Page 520")

calc("medium", A, "[[Al^3+ + 3e^- -> Al]]\n\nHow many moles of **electrons** are needed to make 54 g of aluminium? (Al = 27)",
     "6 mol", ["2 mol", "3 mol", "18 mol"], "C", r"""
$\dfrac{54}{27} = 2$ moles of aluminium, and each mole needs 3 moles of electrons.

$2 \times 3 = 6$ mol

Option 2 mol is the number of moles of aluminium. Option 3 mol is enough for 27 g. Option 18 mol multiplies by 3 twice.
""", Q(54 / Mr("Al") * 3, "mol"), [Q(54 / Mr("Al"), "mol"), Q(3, "mol"), Q(54 / Mr("Al") * 9, "mol")])

# ======================= HARD =======================
calc("hard", A, "[[2Al + Fe2O3 -> Al2O3 + 2Fe]]\n\nWhat mass of **iron** is made when 54 g of aluminium reacts with excess iron (III) oxide? (O = 16, Al = 27, Fe = 56)",
     "112 g", ["56 g", "102 g", "160 g"], "D", r"""
Moles of aluminium $= \dfrac{54}{27} = 2$, and 2 moles of aluminium give 2 moles of iron.

Mass $= 2 \times 56 = 112$ g

Option 56 g is the mass of 1 mole of iron. Option 102 g is the mass of aluminium oxide formed. Option 160 g is the mass of iron (III) oxide used.
""", Q(54 / Mr("Al") * Mr("Fe"), "g"), [Q(Mr("Fe"), "g"), Q(27 / Mr("Al") * Mr("Al2O3"), "g"), Q(27 / Mr("Al") * Mr("Fe2O3"), "g")])

calc("hard", A, "How long must a current of **9.65 A** flow through molten aluminium oxide to give 2.7 g of aluminium? (Al = 27, 1 F = 96,500 C)",
     "3,000 s", ["1,000 s", "9,000 s", "1,500 s"], "A", r"""
$\dfrac{2.7}{27} = 0.1$ mole of aluminium needs 0.3 mole of electrons.

$Q = 0.3 \times 96{,}500 = 28{,}950$ C

$t = \dfrac{Q}{I} = \dfrac{28{,}950}{9.65} = 3{,}000$ s

Option 1,000 s uses 1 electron for each ion. Option 9,000 s multiplies by 3 twice. Option 1,500 s halves the answer for no reason.
""", Q(F("2.7") / Mr("Al") * 3 * FC / F("9.65"), "s"), [Q(F("2.7") / Mr("Al") * FC / F("9.65"), "s"), Q(F("2.7") / Mr("Al") * 9 * FC / F("9.65"), "s"), Q(F("2.7") / Mr("Al") * 3 * FC / F("9.65") / 2, "s")])

idea("hard", T, "Tin (II) chloride solution is added to yellow **iron (III)** chloride solution, which turns pale green. What does tin (II) chloride do?",
     "It reduces iron (III) ions to iron (II) ions", ["It oxidises iron (III) ions to iron metal", "It neutralises the iron (III) chloride", "It acts as a catalyst only"], "B", r"""
[[Sn^2+ + 2Fe^3+ -> Sn^4+ + 2Fe^2+]]

Tin (II) ions easily **lose two more electrons**, so they are good reducing agents.

Option It oxidises iron (III) ions to iron metal is wrong because changing an ion to a metal is reduction. Option It neutralises the iron (III) chloride is wrong because no acid reacts with a base here. Option It acts as a catalyst only is wrong because tin (II) ions are used up.
""", "Page 522")

idea("hard", A, "Anhydrous aluminium chloride can **not** be made by heating its hydrated crystals, $\\mathrm{AlCl_3 \\cdot 6H_2O}$. Why?",
     "The salt reacts with its own water and gives off hydrogen chloride", ["The crystals contain no aluminium", "The crystals turn straight into chlorine and aluminium metal", "The water can't be removed by heating"], "C", r"""
The hot salt is **hydrolysed**, and aluminium oxide is left. The anhydrous chloride is made by passing dry chlorine over heated aluminium instead.

Option The crystals contain no aluminium is wrong, as the formula shows. Option The crystals turn straight into chlorine and aluminium metal is wrong because heat can't set free such a reactive metal. Option The water can't be removed by heating is wrong because water does leave, but the salt breaks down too.
""", "Page 518")

calc("hard", T, "What is the percentage by mass of **tin** in pure cassiterite, [[SnO2]]? (O = 16, Sn = 119)",
     "78.8%", ["88.1%", "33.3%", "21.2%"], "D", r"""
Relative molecular mass $= 119 + 32 = 151$

$\dfrac{119}{151} \times 100 = 78.8\%$

Option 88.1% counts only one oxygen atom. Option 33.3% counts atoms instead of masses. Option 21.2% is the percentage of oxygen.
""", Q(Mr("Sn") / Mr("SnO2") * 100, "%"), [Q(Mr("Sn") / Mr("SnO") * 100, "%"), Q(F(100, 3), "%"), Q(32 / Mr("SnO2") * 100, "%")], rounded=True)

idea("hard", A, "Recycling aluminium cans uses only about 5% of the energy needed to make new aluminium from bauxite. What is the best **explanation**?",
     "The metal only has to be melted, with no electrolysis", ["Recycled aluminium is a different element", "Cans contain cryolite, which burns", "Bauxite is a better conductor than aluminium"], "A", r"""
Getting aluminium from its oxide needs a very large amount of **electricity**. A used can is already the metal, and it melts at only 660 °C.

Option Recycled aluminium is a different element is not true. Option Cans contain cryolite, which burns is wrong because cans are made of metal, and cryolite does not burn. Option Bauxite is a better conductor than aluminium is wrong because solid bauxite does not conduct.
""", "Pages 513-514")

idea("hard", T, "Tin forms [[SnCl2]] with hydrochloric acid, but [[SnCl4]] when it is heated in dry chlorine. Why does **chlorine** give [[SnCl4]]?",
     "Chlorine is a stronger oxidising agent, so it removes more electrons", ["Chlorine is a stronger acid than hydrochloric acid", "Chlorine reduces the tin", "Hydrochloric acid contains no chlorine"], "B", r"""
Chlorine takes **four** electrons from each tin atom. Hydrogen ions in the acid are weaker oxidising agents and take only two.

Option Chlorine is a stronger acid than hydrochloric acid is wrong because dry chlorine is not an acid. Option Chlorine reduces the tin is wrong because the tin loses electrons. Option Hydrochloric acid contains no chlorine is wrong because its formula is HCl.
""", "Page 520")

paper.write(sys.argv[1])
