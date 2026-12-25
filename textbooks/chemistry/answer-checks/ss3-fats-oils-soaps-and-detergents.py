r"""SS3 Fats, oils, soaps and detergents questions (Essential Chemistry, Chapter 31, pages 565-569).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss3-fats-oils-soaps-and-detergents.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Biochemistry and Polymers")
calc, idea = paper.calc, paper.idea
O, D = "Fats and oils", "Soaps and detergents"

# ======================= EASY =======================
idea("easy", O, "How do **fats** differ from oils at room temperature?",
     "Fats are solids and oils are liquids", ["Fats are liquids and oils are solids", "Fats are gases and oils are liquids", "Fats dissolve in water and oils do not"], "A", r"""
Both are the same kind of compound, but fats have **higher melting points**.

Option Fats are liquids and oils are solids is the wrong way round. Option Fats are gases and oils are liquids is wrong because neither is a gas. Option Fats dissolve in water and oils do not is wrong because neither dissolves in water.
""", "Page 565")

idea("easy", D, "Soap is made by boiling a fat or oil with which substance?",
     "Sodium hydroxide", ["Sodium chloride", "Hydrochloric acid", "Ethanol"], "B", r"""
A strong **alkali** breaks the fat or oil into soap and glycerol.

Option Sodium chloride is added later, to separate the soap. Option Hydrochloric acid would give fatty acids, not soap. Option Ethanol does not turn a fat into soap.
""", "Page 566")

idea("easy", O, "Which of these is a good source of **vegetable oil**?",
     "Groundnuts", ["Oranges", "Lettuce", "Sugar cane"], "C", r"""
Groundnut seeds store a lot of **oil**. Palm fruits, soya beans and coconuts are other sources.

Option Oranges contain mostly water, sugar and citric acid. Option Lettuce is almost all water. Option Sugar cane is a source of sucrose.
""", "Pages 566-567")

idea("easy", D, "What forms when **soap** is used in hard water?",
     "Scum", ["Rust", "Margarine", "Glycerol"], "D", r"""
Calcium and magnesium ions react with soap to form an insoluble grey solid called **scum**, which wastes soap.

Option Rust is formed when iron corrodes. Option Margarine is made from hardened vegetable oil. Option Glycerol is formed when soap is made, not when it is used.
""", "Page 568")

idea("easy", O, "Fats and oils are esters of long-chain acids and which **alkanol**?",
     "Propane-1,2,3-triol", ["Methanol", "Ethanol", "Butan-1-ol"], "A", r"""
The common name of **propane-1,2,3-triol** is glycerol. Each molecule can join with three fatty acid molecules.

Option Methanol has only one $\mathrm{-OH}$ group. Option Ethanol also has only one. Option Butan-1-ol has only one too.
""", "Page 565")

idea("easy", D, "What is the reaction that makes soap from a fat or oil called?",
     "Saponification", ["Polymerisation", "Fermentation", "Vulcanisation"], "B", r"""
**Saponification** is the hydrolysis of an ester by an alkali.

Option Polymerisation joins small molecules into very large ones. Option Fermentation changes sugar into ethanol. Option Vulcanisation hardens rubber with sulphur.
""", "Page 566")

idea("easy", D, "Local **black soap** is made with ash from cocoa pods or plantain peels. What does the ash supply?",
     "An alkali", ["An acid", "A perfume", "An oil"], "C", r"""
The ash contains potassium trioxocarbonate (IV), which gives an **alkaline** solution in water. This reacts with the palm oil.

Option An acid would not make soap. Option A perfume may be added later, but it does not come from the ash. Option An oil comes from the palm fruit or palm kernel, not from the ash.
""", "Page 566")

idea("easy", O, "Which liquid **dissolves** a grease stain best?",
     "Petrol", ["Cold water", "Salt water", "Vinegar"], "D", r"""
Fats are non-polar, so they dissolve in **non-polar** organic solvents, such as petrol and trichloromethane.

Option Cold water is polar and does not dissolve fats. Option Salt water does not dissolve them either. Option Vinegar is mostly water.
""", "Page 565")

# ======================= MEDIUM =======================
idea("medium", O, "Which **catalyst** is used when vegetable oil is hardened with hydrogen?",
     "Nickel", ["Iron", "Vanadium (V) oxide", "Manganese (IV) oxide"], "A", r"""
Hydrogen is passed into the hot oil with finely divided **nickel**. It adds to the double bonds.

Option Iron is the catalyst in the Haber process. Option Vanadium (V) oxide is the catalyst in the Contact process. Option Manganese (IV) oxide is used to break down hydrogen peroxide.
""", "Page 566")

idea("medium", O, "Groundnut oil turns bromine water **colourless**, but candle wax does not. What does this show about groundnut oil?",
     "It contains carbon-carbon double bonds", ["It contains water", "It is an acid", "It contains no hydrogen"], "B", r"""
Bromine **adds** across double bonds, so the oil is unsaturated.

Option It contains water is wrong because oils do not contain water, and water does not remove the colour. Option It is an acid is wrong because an oil is an ester. Option It contains no hydrogen is wrong because its chains contain many hydrogen atoms.
""", "Page 565")

idea("medium", D, "In soap making, concentrated **sodium chloride** solution is added at the end. Why?",
     "To make the soap come out as a solid", ["To make the soap smell nice", "To turn the soap into a detergent", "To neutralise the soap"], "C", r"""
Soap is less soluble in salt solution, so it floats to the top as a hard cake. This is called **salting out**.

Option To make the soap smell nice is done with perfumes. Option To turn the soap into a detergent is not possible with salt. Option To neutralise the soap is wrong because sodium chloride is a neutral salt.
""", "Page 567")

idea("medium", D, "Which useful **by-product** is obtained when soap is made?",
     "Glycerol", ["Ethanoic acid", "Benzene", "Chlorine"], "D", r"""
Fat or oil + alkali → soap + **glycerol** (propane-1,2,3-triol). It is used in creams, medicines and explosives.

Option Ethanoic acid is not a part of common fats. Option Benzene comes from petroleum and coal tar. Option Chlorine is made by electrolysis of brine.
""", "Pages 566-567")

idea("medium", D, "Why do **soapless detergents** lather well in hard water?",
     "Their calcium and magnesium salts are soluble", ["They remove all the water", "They contain no sodium", "They turn calcium ions into a gas"], "A", r"""
No scum forms, because the salts stay **dissolved**.

Option They remove all the water is not possible in washing. Option They contain no sodium is wrong because many are sodium salts. Option They turn calcium ions into a gas is wrong because calcium ions can't become a gas in water.
""", "Pages 568-569")

idea("medium", D, "A soap particle has a long hydrocarbon **tail** and an ionic **head**. Where does each part go when soap meets grease in water?",
     "The tail goes into the grease and the head stays in the water", ["The head goes into the grease and the tail stays in the water", "Both parts go into the grease", "Both parts stay in the water"], "B", r"""
The tail is non-polar and **water-hating**. The head is charged and water-loving. Together they lift the grease off the cloth.

Option The head goes into the grease and the tail stays in the water is the wrong way round. Option Both parts go into the grease would not let the water carry the grease away. Option Both parts stay in the water would leave the grease on the cloth.
""", "Pages 567-568")

idea("medium", O, "Why do **oils** have lower melting points than fats?",
     "They have more double bonds, so their chains do not pack closely", ["They have shorter names", "They contain metal ions", "They have no carbon atoms"], "C", r"""
A double bond puts a **bend** in the chain. Bent chains can't lie close together, so the forces between them are weaker.

Option They have shorter names has nothing to do with melting. Option They contain metal ions is wrong because oils are covalent. Option They have no carbon atoms is wrong because they are organic compounds.
""", "Page 565")

idea("medium", D, "Older detergents had **branched** hydrocarbon chains. What problem did they cause in rivers?",
     "Bacteria could not break them down, so foam covered the water", ["They made the water boil", "They turned the water into soap", "They removed the salt from the water"], "D", r"""
They were **non-biodegradable**. Modern detergents have straight chains, which bacteria can break down.

Option They made the water boil is not possible. Option They turned the water into soap is wrong because soap is made from fats and alkali. Option They removed the salt from the water is wrong because detergents do not do this.
""", "Page 569")

idea("medium", O, "A drop of a food extract is rubbed on **paper** and left to dry. Which result shows that the food contains fat or oil?",
     "A clear, greasy mark that stays", ["A blue-black mark", "A violet mark", "A brick-red mark"], "A", r"""
Oil makes paper **translucent**. A water mark disappears when it dries, but an oil mark does not.

Option A blue-black mark is seen with iodine and starch. Option A violet mark is seen in the biuret test for proteins. Option A brick-red mark is the colour of copper (I) oxide in the test for reducing sugars.
""", "WAEC syllabus (test for fats and oils)")

idea("medium", O, "Palm oil left in an open bowl for months smells bad (it becomes **rancid**). What is the main cause?",
     "Oxygen in the air reacts with it", ["It dissolves in water vapour", "It turns into soap", "It loses all its carbon"], "B", r"""
Oxygen attacks the double bonds and forms smaller, **bad-smelling** molecules. Keeping the oil closed, cool and dark slows this down.

Option It dissolves in water vapour is wrong because oils do not mix with water. Option It turns into soap needs an alkali. Option It loses all its carbon is not possible in this way.
""", "WAEC syllabus (fats and oils)")

idea("medium", D, "Soap in water forms small balls called **micelles**. How are the soap particles arranged in a micelle?",
     "Tails point inwards and heads point outwards", ["Heads point inwards and tails point outwards", "Heads and tails point in any direction", "The tails break off from the heads"], "C", r"""
The water-hating **tails** stay away from the water, and the ionic heads touch it.

Option Heads point inwards and tails point outwards would put the tails in the water. Option Heads and tails point in any direction is wrong because the arrangement is regular. Option The tails break off from the heads is wrong because they are joined by covalent bonds.
""", "Page 568")

# ======================= HARD =======================
FAT, SOAP = "C57H110O6", "C18H35O2Na"
calc("hard", D, "One mole of a fat reacts with **3 moles** of sodium hydroxide. What mass of sodium hydroxide reacts with 89.0 g of a fat of relative molecular mass 890? (NaOH = 40)",
     "12.0 g", ["4.0 g", "40.0 g", "120 g"], "D", r"""
Moles of fat $= \dfrac{89.0}{890} = 0.1$, so 0.3 mole of NaOH is needed.

Mass $= 0.3 \times 40 = 12.0$ g

Option 4.0 g uses a ratio of 1 : 1. Option 40.0 g is the mass of 1 mole of NaOH. Option 120 g is the mass that reacts with 1 mole of the fat.
""", Q(89 / Mr(FAT) * 3 * Mr("NaOH"), "g"), [Q(89 / Mr(FAT) * Mr("NaOH"), "g"), Q(Mr("NaOH"), "g"), Q(3 * Mr("NaOH"), "g")])

calc("hard", D, "One mole of a certain fat (relative molecular mass 890) gives **3 moles** of the soap [[C17H35COONa]]. What mass of soap can be made from 44.5 g of the fat? (H = 1, C = 12, O = 16, Na = 23)",
     "45.9 g", ["15.3 g", "918 g", "44.5 g"], "A", r"""
Moles of fat $= \dfrac{44.5}{890} = 0.05$, which gives 0.15 mole of soap.

Relative molecular mass of the soap $= 306$

Mass $= 0.15 \times 306 = 45.9$ g

Option 15.3 g uses a ratio of 1 : 1. Option 918 g is the mass from 1 mole of the fat. Option 44.5 g assumes that the masses of fat and soap are the same.
""", Q(F("44.5") / Mr(FAT) * 3 * Mr(SOAP), "g"), [Q(F("44.5") / Mr(FAT) * Mr(SOAP), "g"), Q(3 * Mr(SOAP), "g"), Q(F("44.5"), "g")])

calc("hard", O, "Each molecule of an oil has **three** carbon-carbon double bonds. What volume of hydrogen, at s.t.p., is needed to harden 0.05 mole of the oil completely? (Molar volume = 22.4 $\\text{dm}^3$)",
     "$3.36\\text{ dm}^3$", ["$1.12\\text{ dm}^3$", "$6.72\\text{ dm}^3$", "$67.2\\text{ dm}^3$"], "B", r"""
Each double bond needs **one** molecule of $\mathrm{H_2}$, so 0.05 mole of oil needs $3 \times 0.05 = 0.15$ mole.

Volume $= 0.15 \times 22.4 = 3.36\text{ dm}^3$

Option $1.12\text{ dm}^3$ counts only one double bond. Option $6.72\text{ dm}^3$ uses two hydrogen molecules for each double bond. Option $67.2\text{ dm}^3$ is the volume for 1 mole of the oil.
""", Q(F("0.05") * 3 * F("22.4"), "dm^3"), [Q(F("0.05") * F("22.4"), "dm^3"), Q(F("0.05") * 6 * F("22.4"), "dm^3"), Q(3 * F("22.4"), "dm^3")])

idea("hard", D, "Soap does not clean well in water that is quite **acidic**, but most soapless detergents do. What is the reason?",
     "The acid turns soap into insoluble fatty acids", ["The acid turns soap into scum of calcium", "The acid makes soap boil", "The acid turns detergents into soap"], "C", r"""
Soap is the salt of a **weak acid**. Hydrogen ions join its $\mathrm{-COO^-}$ group and give the free fatty acid, which does not dissolve. Detergents are usually salts of strong acids.

Option The acid turns soap into scum of calcium needs calcium ions, not hydrogen ions. Option The acid makes soap boil is not true. Option The acid turns detergents into soap is wrong because the two have different ionic groups.
""", "Pages 568-569")

idea("hard", D, "Which formula is most likely to be a **soapless detergent**?",
     r"$\mathrm{C_{12}H_{25}C_6H_4SO_3Na}$", [r"$\mathrm{C_{17}H_{35}COONa}$", r"$\mathrm{C_{15}H_{31}COOK}$", r"$\mathrm{CH_3COONa}$"], "D", r"""
It has a long hydrocarbon tail and a **sulphonate** head, $\mathrm{-SO_3^-Na^+}$.

Option $\mathrm{C_{17}H_{35}COONa}$ is a soap, sodium octadecanoate. Option $\mathrm{C_{15}H_{31}COOK}$ is a potassium soap. Option $\mathrm{CH_3COONa}$ is sodium ethanoate, whose chain is too short to clean.
""", "Page 569")

idea("hard", O, "Which of these fatty acids turns bromine water **colourless**? A saturated fatty acid has the formula $\\mathrm{C}_n\\mathrm{H}_{2n+1}\\mathrm{COOH}$.",
     r"$\mathrm{C_{17}H_{33}COOH}$", [r"$\mathrm{C_{15}H_{31}COOH}$", r"$\mathrm{C_{17}H_{35}COOH}$", r"$\mathrm{C_{11}H_{23}COOH}$"], "A", r"""
With 17 carbon atoms in the chain, a saturated acid has $2(17) + 1 = 35$ hydrogen atoms there. This one has two fewer, so it has **one double bond**.

Option $\mathrm{C_{15}H_{31}COOH}$ is saturated, because $2(15) + 1 = 31$. Option $\mathrm{C_{17}H_{35}COOH}$ is saturated, because $2(17) + 1 = 35$. Option $\mathrm{C_{11}H_{23}COOH}$ is saturated, because $2(11) + 1 = 23$.
""", "Pages 565-567")

idea("hard", D, "Many washing powders contained **phosphates**. When the used water reaches a lake, why can the fish die?",
     "Phosphates make algae grow fast, and their decay uses up the oxygen", ["Phosphates turn the lake into soap", "Phosphates are gases that push out the water", "Phosphates make the lake too salty to freeze"], "B", r"""
Phosphates are plant **nutrients**. When the extra algae die, bacteria that feed on them use up the dissolved oxygen.

Option Phosphates turn the lake into soap is wrong because soap needs fats and alkali. Option Phosphates are gases that push out the water is wrong because they are dissolved salts. Option Phosphates make the lake too salty to freeze is not the reason, and the amounts are small.
""", "Page 569")

paper.write(sys.argv[1])
