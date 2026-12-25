r"""SS3 Sodium and its compounds questions (Essential Chemistry, Chapter 29, pages 489-501).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss3-sodium-and-its-compounds.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Metals and Their Compounds")
calc, idea = paper.calc, paper.idea
N = "Sodium and its compounds"

# ======================= EASY =======================
idea("easy", N, "How is **sodium** metal stored in the laboratory?",
     "Under paraffin oil", ["Under water", "In an open dish", "In dilute acid"], "A", r"""
The oil keeps away **air and water**, which both react with sodium.

Option Under water is dangerous, because sodium reacts violently with it. Option In an open dish lets air turn it into its oxide. Option In dilute acid would cause an explosion.
""", "Page 493")

idea("easy", N, "What is the common name of **sodium hydroxide**?",
     "Caustic soda", ["Baking soda", "Washing soda", "Table salt"], "B", r"""
**Caustic** means that it burns the skin.

Option Baking soda is sodium hydrogen trioxocarbonate (IV). Option Washing soda is hydrated sodium trioxocarbonate (IV). Option Table salt is sodium chloride.
""", "Page 495")

idea("easy", N, "From which **molten** compound is sodium metal extracted?",
     "Sodium chloride", ["Sodium trioxonitrate (V)", "Sodium tetraoxosulphate (VI)", "Sodium oxide"], "C", r"""
In the Downs cell, molten **sodium chloride** is electrolysed to give sodium and chlorine.

Option Sodium trioxonitrate (V) breaks down when it is heated. Option Sodium tetraoxosulphate (VI) is not used, because sodium chloride is cheap and melts at a lower temperature. Option Sodium oxide does not occur naturally, because it reacts with water.
""", "Page 492")

idea("easy", N, "What is the name of the industrial process that makes **sodium trioxocarbonate (IV)**?",
     "The Solvay process", ["The Haber process", "The Contact process", "The Frasch process"], "D", r"""
The **Solvay** process uses salt solution, ammonia and carbon (IV) oxide.

Option The Haber process makes ammonia. Option The Contact process makes tetraoxosulphate (VI) acid. Option The Frasch process brings sulphur up from under the ground.
""", "Page 499")

idea("easy", N, "What is the chemical name of **baking soda**?",
     "Sodium hydrogen trioxocarbonate (IV)", ["Sodium trioxocarbonate (IV)", "Sodium chloride", "Sodium peroxide"], "A", r"""
Its formula is [[NaHCO3]]. It gives off carbon (IV) oxide when it is heated or mixed with an acid.

Option Sodium trioxocarbonate (IV) is soda ash, or washing soda when hydrated. Option Sodium chloride is common salt. Option Sodium peroxide is a pale yellow solid and is not safe in food.
""", "Page 501")

idea("easy", N, "Which **gas** is given off when sodium reacts with cold water?",
     "Hydrogen", ["Oxygen", "Chlorine", "Carbon (IV) oxide"], "B", r"""
[[2Na + 2H2O -> 2NaOH + H2]]

Option Oxygen is given off when sodium peroxide reacts with water. Option Chlorine can't form, because there is none in water or sodium. Option Carbon (IV) oxide can't form, because no carbon is present.
""", "Page 493")

idea("easy", N, "Which of these is a common use of **sodium chloride**?",
     "Preserving fish and meat", ["Filling weather balloons", "Making pencils", "Surfacing roads"], "C", r"""
Salt draws water out of food and out of **bacteria**, so the food keeps longer.

Option Filling weather balloons is done with helium or hydrogen. Option Making pencils uses graphite and clay. Option Surfacing roads is done with bitumen.
""", "Page 498")

idea("easy", N, "A piece of sodium is cut with a knife and left in the air. What happens to its **shiny surface**?",
     "It turns dull", ["It stays shiny", "It turns bright red", "It turns into a liquid"], "D", r"""
Sodium quickly reacts with **oxygen** in the air, and a layer of oxide covers the surface.

Option It stays shiny is true of metals such as gold. Option It turns bright red does not happen, because sodium compounds are white or pale yellow. Option It turns into a liquid is wrong because sodium melts at 98 °C.
""", "Page 493")

# ======================= MEDIUM =======================
idea("medium", N, "In the Downs cell, **calcium chloride** is mixed with the sodium chloride. What is the main reason?",
     "To lower the melting point of the mixture", ["To give more chlorine", "To stop the anode from burning", "To colour the sodium"], "A", r"""
Pure sodium chloride melts at about 800 °C. The mixture melts at about **600 °C**, so less energy is needed.

Option To give more chlorine is not the purpose. Option To stop the anode from burning is wrong because calcium chloride does not protect the graphite. Option To colour the sodium is not needed.
""", "Pages 492-493")

idea("medium", N, "What happens at the **cathode** of the Downs cell?",
     "[[Na^+ + e^- -> Na]]", ["[[Na -> Na^+ + e^-]]", "[[2Cl^- -> Cl2 + 2e^-]]", "[[2H^+ + 2e^- -> H2]]"], "B", r"""
Sodium ions **gain** electrons at the cathode and become sodium metal.

Option [[Na -> Na^+ + e^-]] is the opposite change. Option [[2Cl^- -> Cl2 + 2e^-]] happens at the anode. Option [[2H^+ + 2e^- -> H2]] can't happen, because the molten salt contains no water.
""", "Page 493")

idea("medium", N, "Pellets of sodium hydroxide are left in an open dish. What happens **first**, and why?",
     "They become wet, because they take in water from the air", ["They become smaller, because they turn into a gas", "They turn green, because they react with nitrogen", "They become a dry powder, because they lose water"], "C", r"""
Sodium hydroxide is **deliquescent**. Later, the solution takes in carbon (IV) oxide and slowly forms white sodium trioxocarbonate (IV).

Option They become smaller, because they turn into a gas is wrong because sodium hydroxide does not sublime. Option They turn green, because they react with nitrogen is wrong because there is no such reaction. Option They become a dry powder, because they lose water describes efflorescence, as in washing soda.
""", "Pages 496-497")

idea("medium", N, "Why are bottles of sodium hydroxide solution closed with **rubber** stoppers and not glass ones?",
     "The alkali reacts with glass and makes the stopper stick", ["Rubber neutralises the alkali", "Glass turns the solution blue", "Glass lets light into the solution"], "D", r"""
Glass contains silicon (IV) oxide, which is acidic: [[2NaOH + SiO2 -> Na2SiO3 + H2O]]. The product **seals** the stopper in the neck.

Option Rubber neutralises the alkali is wrong because rubber does not react with it. Option Glass turns the solution blue is not true. Option Glass lets light into the solution is not a problem, because light does not affect it.
""", "Page 498")

calc("medium", N, "[[2Na + 2H2O -> 2NaOH + H2]]\n\nWhat mass of **sodium hydroxide** forms when 4.6 g of sodium reacts completely with water? (H = 1, O = 16, Na = 23)",
     "8.0 g", ["4.0 g", "16.0 g", "9.2 g"], "A", r"""
Moles of sodium $= \dfrac{4.6}{23} = 0.2$, and this gives 0.2 mole of NaOH.

Mass $= 0.2 \times 40 = 8.0$ g

Option 4.0 g uses half as much sodium hydroxide as sodium. Option 16.0 g uses twice as much. Option 9.2 g only doubles the mass of sodium.
""", Q(F("4.6") / Mr("Na") * Mr("NaOH"), "g"), [Q(F("4.6") / Mr("Na") * Mr("NaOH") / 2, "g"), Q(F("4.6") / Mr("Na") * Mr("NaOH") * 2, "g"), Q(F("9.2"), "g")])

idea("medium", N, "Which two cheap raw materials are used up in the **Solvay process**?",
     "Sodium chloride and calcium trioxocarbonate (IV)", ["Sodium metal and chlorine", "Sodium hydroxide and coke", "Sulphur and air"], "B", r"""
Brine gives the sodium ions, and heated **limestone** gives the carbon (IV) oxide. Ammonia is also needed, but it is recovered and used again.

Option Sodium metal and chlorine are expensive to make and would only give salt. Option Sodium hydroxide and coke are not used in the process. Option Sulphur and air are used in the Contact process.
""", "Page 500")

idea("medium", N, "What is formed when **sodium hydrogen trioxocarbonate (IV)** is heated?",
     "Sodium trioxocarbonate (IV), water and carbon (IV) oxide", ["Sodium oxide and hydrogen", "Sodium metal and carbon (IV) oxide", "Sodium hydroxide and oxygen"], "C", r"""
[[2NaHCO3 -> Na2CO3 + H2O + CO2]]

Sodium trioxocarbonate (IV) does not break down any further in a Bunsen flame.

Option Sodium oxide and hydrogen is wrong because the hydrogen leaves as water. Option Sodium metal and carbon (IV) oxide is wrong because heat alone can't give the metal. Option Sodium hydroxide and oxygen is wrong because no oxygen gas is given off.
""", "Pages 500-501")

idea("medium", N, "What is formed when **sodium trioxonitrate (V)** is heated strongly?",
     "Sodium dioxonitrate (III) and oxygen", ["Sodium oxide, nitrogen (IV) oxide and oxygen", "Sodium metal and nitrogen", "Sodium hydroxide and ammonia"], "D", r"""
[[2NaNO3 -> 2NaNO2 + O2]]

Option Sodium oxide, nitrogen (IV) oxide and oxygen is the pattern for less reactive metals, such as copper and lead. Option Sodium metal and nitrogen is wrong because sodium is too reactive to be set free by heat. Option Sodium hydroxide and ammonia is wrong because the salt contains no hydrogen.
""", "Page 499")

idea("medium", N, "**Sodium peroxide** is used to keep the air fresh in submarines. What does it do?",
     "It takes in carbon (IV) oxide and gives out oxygen", ["It takes in oxygen and gives out nitrogen", "It turns nitrogen into water", "It gives out carbon (IV) oxide"], "A", r"""
[[2Na2O2 + 2CO2 -> 2Na2CO3 + O2]]

Option It takes in oxygen and gives out nitrogen would make the air unsafe. Option It turns nitrogen into water is not possible. Option It gives out carbon (IV) oxide is the opposite of what it does.
""", "Page 495")

idea("medium", N, "Chlorine is passed into **hot, concentrated** sodium hydroxide solution. Which products form?",
     "Sodium chloride, sodium trioxochlorate (V) and water", ["Sodium chloride, sodium oxochlorate (I) and water", "Sodium metal, chlorine and water", "Sodium hydride and oxygen"], "B", r"""
[[6NaOH + 3Cl2 -> 5NaCl + NaClO3 + 3H2O]]

Option Sodium chloride, sodium oxochlorate (I) and water form when the alkali is cold and dilute. Option Sodium metal, chlorine and water is wrong because sodium ions are not reduced. Option Sodium hydride and oxygen do not form in water.
""", "Page 497")

idea("medium", N, "Which substance in the Solvay process is **recovered** and used again?",
     "Ammonia", ["Sodium chloride", "Limestone", "Calcium chloride"], "C", r"""
Ammonium chloride from the tower is heated with calcium hydroxide to give back the **ammonia**:

[[2NH4Cl + Ca(OH)2 -> CaCl2 + 2NH3 + 2H2O]]

Option Sodium chloride is used up. Option Limestone is used up. Option Calcium chloride is a waste product.
""", "Page 500")

# ======================= HARD =======================
calc("hard", N, "[[2NaHCO3 -> Na2CO3 + H2O + CO2]]\n\n16.8 g of sodium hydrogen trioxocarbonate (IV) is heated until its mass stays the same. What mass of **solid** is left? (H = 1, C = 12, O = 16, Na = 23)",
     "10.6 g", ["21.2 g", "4.4 g", "12.4 g"], "D", r"""
Moles of $\mathrm{NaHCO_3} = \dfrac{16.8}{84} = 0.2$, which gives 0.1 mole of $\mathrm{Na_2CO_3}$.

Mass $= 0.1 \times 106 = 10.6$ g

Option 21.2 g uses a ratio of 1 : 1. Option 4.4 g is the mass of the carbon (IV) oxide. Option 12.4 g takes away the carbon (IV) oxide but forgets the water.
""", Q(F("16.8") / Mr("NaHCO3") / 2 * Mr("Na2CO3"), "g"), [Q(F("16.8") / Mr("NaHCO3") * Mr("Na2CO3"), "g"), Q(F("16.8") / Mr("NaHCO3") / 2 * Mr("CO2"), "g"), Q(F("16.8") - F("16.8") / Mr("NaHCO3") / 2 * Mr("CO2"), "g")])

_loss = F("3.1") / (Mr("CO2") + Mr("H2O"))
calc("hard", N, "10.0 g of a mixture of [[Na2CO3]] and [[NaHCO3]] loses 3.1 g when it is heated strongly. What percentage of the mixture is **[[NaHCO3]]**?\n\n[[2NaHCO3 -> Na2CO3 + H2O + CO2]]\n\n(H = 1, C = 12, O = 16, Na = 23)",
     "84%", ["31%", "42%", "16%"], "A", r"""
Only $\mathrm{NaHCO_3}$ breaks down. $2 \times 84 = 168$ g of it loses $18 + 44 = 62$ g.

Mass of $\mathrm{NaHCO_3} = \dfrac{3.1}{62} \times 168 = 8.4$ g, which is 84% of 10.0 g.

Option 31% is the percentage of mass that is lost. Option 42% uses 84 g instead of 168 g. Option 16% is the percentage of $\mathrm{Na_2CO_3}$.
""", Q(_loss * 2 * Mr("NaHCO3") * 10, "%"), [Q(31, "%"), Q(_loss * Mr("NaHCO3") * 10, "%"), Q(100 - _loss * 2 * Mr("NaHCO3") * 10, "%")])

idea("hard", N, "When brine is electrolysed to make sodium hydroxide, the cell must keep the **chlorine** away from the solution of alkali. Why?",
     "Chlorine reacts with the alkali, so some of the product is lost", ["Chlorine turns the alkali into sodium metal", "Chlorine stops the electric current", "Chlorine makes the alkali too concentrated"], "B", r"""
If they mix, bleach forms: [[2NaOH + Cl2 -> NaCl + NaClO + H2O]]. A **diaphragm** or a mercury cathode keeps them apart.

Option Chlorine turns the alkali into sodium metal is wrong because chlorine is an oxidising agent. Option Chlorine stops the electric current is not true. Option Chlorine makes the alkali too concentrated is wrong because it uses the alkali up.
""", "Pages 495-497")

idea("hard", N, "In the Solvay tower, sodium hydrogen trioxocarbonate (IV) **separates out** as a solid. What is the reason?",
     "It is only slightly soluble in the cold, concentrated solution", ["It melts at a low temperature", "It is a gas at that temperature", "It is the only salt that contains sodium"], "C", r"""
Of all the salts that could form in the tower, it is the **least soluble**, so it forms the solid and can be filtered off.

Option It melts at a low temperature is wrong because it breaks down before it melts. Option It is a gas at that temperature is wrong because it is a solid. Option It is the only salt that contains sodium is wrong because sodium chloride does too.
""", "Page 500")

idea("hard", N, "**Potassium** trioxocarbonate (IV) can't be made by the Solvay process. What is the best reason?",
     "Potassium hydrogen trioxocarbonate (IV) is too soluble to separate out", ["Potassium chloride does not dissolve in water", "Potassium does not form a trioxocarbonate (IV)", "Potassium compounds destroy ammonia"], "D", r"""
The process works only if the hydrogen trioxocarbonate (IV) comes out as a **solid**. The potassium salt stays dissolved.

Option Potassium chloride does not dissolve in water is wrong because it is very soluble. Option Potassium does not form a trioxocarbonate (IV) is wrong because [[K2CO3]] exists. Option Potassium compounds destroy ammonia is not true.
""", "Page 500")

calc("hard", N, "[[2NaCl -> 2Na + Cl2]]\n\nA Downs cell makes 46 kg of sodium. What mass of **chlorine** is made at the same time? (Na = 23, Cl = 35.5)",
     "71 kg", ["35.5 kg", "142 kg", "117 kg"], "A", r"""
2 moles of sodium (46 g) form with 1 mole of chlorine (71 g). So 46 kg of sodium forms with **71 kg** of chlorine.

Option 35.5 kg uses one chlorine atom for two sodium atoms. Option 142 kg uses one $\mathrm{Cl_2}$ molecule for each sodium atom. Option 117 kg is the mass of sodium chloride used.
""", Q(F(46) / (2 * Mr("Na")) * Mr("Cl2"), "kg"), [Q(F(46) / (2 * Mr("Na")) * Mr("Cl"), "kg"), Q(F(46) / Mr("Na") * Mr("Cl2"), "kg"), Q(F(46) / Mr("Na") * Mr("NaCl"), "kg")])

idea("hard", N, "A white solid gives a yellow flame. It dissolves in water to give an alkaline solution, and it fizzes with dilute acid. Its mass does **not** change when the dry solid is heated. What is it?",
     "Anhydrous sodium trioxocarbonate (IV)", ["Sodium hydrogen trioxocarbonate (IV)", "Calcium trioxocarbonate (IV)", "Sodium chloride"], "B", r"""
The flame shows **sodium**, the fizzing shows a trioxocarbonate (IV), and the solid is stable to heat.

Option Sodium hydrogen trioxocarbonate (IV) loses water and carbon (IV) oxide when heated. Option Calcium trioxocarbonate (IV) gives a brick-red flame and does not dissolve in water. Option Sodium chloride does not fizz with acid, and its solution is neutral.
""", "Page 501")

paper.write(sys.argv[1])
