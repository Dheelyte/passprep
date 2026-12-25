r"""SS2 Chlorine, the halogens and hydrogen chloride questions (Essential Chemistry, Chapter 19, pages 306-321).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss2-chlorine-and-the-halogens.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Non-Metals and Their Compounds")
calc, idea = paper.calc, paper.idea
X, H = "Chlorine and the halogens", "Hydrogen chloride and chlorides"

# ======================= EASY =======================
idea("easy", X, "What is the colour of **chlorine** gas?",
     "Greenish-yellow", ["Reddish-brown", "Purple", "Colourless"], "A", r"""
Chlorine is a **greenish-yellow**, poisonous gas with a choking smell.

Option Reddish-brown is the colour of bromine. Option Purple is the colour of iodine vapour. Option Colourless describes gases such as oxygen and hydrogen chloride.
""", "Page 309")

idea("easy", H, "What is a solution of **hydrogen chloride** in water called?",
     "Hydrochloric acid", ["Chlorine water", "Brine", "Bleach"], "B", r"""
Hydrogen chloride gas dissolves in water and forms ions. The solution is **hydrochloric acid**.

Option Chlorine water is a solution of chlorine. Option Brine is a concentrated solution of sodium chloride. Option Bleach contains sodium oxochlorate (I).
""", "Page 314")

idea("easy", X, "Which halogen turns **starch** solution blue-black?",
     "Iodine", ["Chlorine", "Bromine", "Fluorine"], "C", r"""
**Iodine** and starch form a blue-black substance. This is the test for iodine, and also for starch.

Option Chlorine does not give this colour with starch alone. Option Bromine gives an orange colour, not blue-black. Option Fluorine reacts with the water itself.
""", "Page 320")

idea("easy", X, "Chlorine is used to make which common **plastic**?",
     "P.V.C.", ["Rubber", "Glass", "Nylon"], "D", r"""
**P.V.C.** is poly(chloroethene). It is used for pipes and for covering electric wires.

Option Rubber comes from a tree, and natural rubber contains no chlorine. Option Glass is made from sand, sodium trioxocarbonate (IV) and limestone. Option Nylon is made from compounds that contain nitrogen.
""", "Page 312")

idea("easy", H, "Hydrogen chloride gas meets **ammonia** gas. What is seen?",
     "Dense white fumes", ["A brown gas", "A blue flame", "A yellow liquid"], "A", r"""
The two gases form tiny pieces of solid **ammonium chloride**:

[[NH3(g) + HCl(g) -> NH4Cl(s)]]

Option A brown gas would be nitrogen (IV) oxide or bromine vapour. Option A blue flame is wrong because nothing burns. Option A yellow liquid is wrong because the product is a white solid.
""", "Pages 313-315")

idea("easy", X, "**Damp** litmus paper is put into chlorine. What finally happens to it?",
     "It is bleached white", ["It turns green", "It turns purple", "It does not change"], "B", r"""
Chlorine reacts with the water on the paper to form an acid that takes the colour out of the dye. This **bleaching** is the test for chlorine.

Option It turns green is wrong because litmus has no green colour in this test. Option It turns purple is the colour of litmus in a neutral solution. Option It does not change is true only for dry paper in dry chlorine.
""", "Pages 311-312")

idea("easy", X, "Which element must be present in our food to prevent **goitre**?",
     "Iodine", ["Chlorine", "Bromine", "Fluorine"], "C", r"""
The body needs a little **iodine** for the thyroid gland in the neck. This is why it is added to table salt in Nigeria.

Option Chlorine is in table salt as chloride, but it does not prevent goitre. Option Bromine is poisonous as an element and is not added to food. Option Fluorine compounds are used in toothpaste to protect the teeth.
""", "Pages 308 and 320")

idea("easy", H, "Hydrogen chloride is made in the laboratory by adding concentrated tetraoxosulphate (VI) acid to which **solid**?",
     "Sodium chloride", ["Sodium hydroxide", "Marble", "Copper"], "D", r"""
Common salt reacts with the concentrated acid when warmed gently:

[[NaCl(s) + H2SO4(l) -> NaHSO4(s) + HCl(g)]]

Option Sodium hydroxide neutralises the acid and gives no gas. Option Marble gives carbon (IV) oxide. Option Copper gives sulphur (IV) oxide when heated with this acid.
""", "Page 313")

# ======================= MEDIUM =======================
idea("medium", X, "In this preparation of chlorine, what does the **manganese (IV) oxide** do?\n\n[[MnO2(s) + 4HCl(aq) -> MnCl2(aq) + 2H2O(l) + Cl2(g)]]",
     "It oxidises the hydrochloric acid", ["It acts as a catalyst", "It dries the gas", "It neutralises the chlorine"], "A", r"""
Chloride ions **lose electrons** to the manganese (IV) oxide and become chlorine: [[2Cl^- -> Cl2 + 2e^-]]

Option It acts as a catalyst is true when it breaks down hydrogen peroxide, but here it is used up. Option It dries the gas is the job of concentrated tetraoxosulphate (VI) acid. Option It neutralises the chlorine is wrong because the chlorine is the product.
""", "Page 308")

idea("medium", X, "Why is **dry** chlorine unable to bleach a dry coloured cloth?",
     "Bleaching needs the acid that chlorine forms with water", ["Dry chlorine is not poisonous", "Dry chlorine is colourless", "The dye reacts only with hydrogen"], "B", r"""
[[Cl2(g) + H2O(l) <=> HCl(aq) + HOCl(aq)]]

Oxochlorate (I) acid, [[HOCl]], gives up oxygen to the dye and makes it colourless. **Without water**, no [[HOCl]] is formed.

Option Dry chlorine is not poisonous is false, and it would not explain the result. Option Dry chlorine is colourless is wrong because it is greenish-yellow. Option The dye reacts only with hydrogen is wrong because the dye is bleached by oxidation.
""", "Page 311")

idea("medium", X, "Which of these mixtures shows a **reaction**?",
     "Chlorine and potassium iodide solution", ["Iodine and potassium chloride solution", "Bromine and potassium chloride solution", "Iodine and potassium bromide solution"], "C", r"""
A halogen displaces only the ones **below** it in Group 7. Chlorine is above iodine:

[[Cl2 + 2KI -> 2KCl + I2]]

Option Iodine and potassium chloride solution do not react, because iodine is below chlorine. Option Bromine and potassium chloride solution do not react, because bromine is below chlorine. Option Iodine and potassium bromide solution do not react, because iodine is below bromine.
""", "Pages 309-310")

idea("medium", H, "Silver trioxonitrate (V) solution is added to an acidified solution, and a **white** solid forms. It dissolves in ammonia solution. Which ion is present?",
     "$\\mathrm{Cl^-}$", ["$\\mathrm{I^-}$", "$\\mathrm{NO_3^-}$", "$\\mathrm{Na^+}$"], "D", r"""
[[Ag^+(aq) + Cl^-(aq) -> AgCl(s)]]

Silver chloride is white and **dissolves in ammonia** solution.

Option $\mathrm{I^-}$ gives a yellow solid that does not dissolve in ammonia. Option $\mathrm{NO_3^-}$ gives no solid, because all trioxonitrates (V) are soluble. Option $\mathrm{Na^+}$ does not react with silver ions.
""", "Pages 315-317")

idea("medium", H, "In the **fountain experiment**, water rushes up into a flask of hydrogen chloride. Why?",
     "The gas dissolves, so the pressure in the flask falls", ["The gas is lighter than water", "The gas pushes the water up", "The water boils in the flask"], "A", r"""
Hydrogen chloride is **extremely soluble**. The first drops of water dissolve most of it, so the pressure inside becomes much lower than the air pressure outside, which pushes the water in.

Option The gas is lighter than water is true of all gases, but it does not make water rise. Option The gas pushes the water up is wrong because the gas would push the water out, not in. Option The water boils in the flask is wrong because no heat is used.
""", "Page 314")

idea("medium", H, "How is **dry** hydrogen chloride gas collected?",
     "By letting it sink into an upright jar", ["Over water", "By letting it rise into an upside-down jar", "Over sodium hydroxide solution"], "B", r"""
Hydrogen chloride ($M_r$ = 36.5) is slightly **denser than air** (about 29), so it collects at the bottom of an upright jar.

Option Over water is wrong because the gas dissolves in water. Option By letting it rise into an upside-down jar is for gases lighter than air. Option Over sodium hydroxide solution is wrong because the alkali reacts with the gas.
""", "Page 313")

idea("medium", X, "Which products form when chlorine is bubbled into **cold, dilute** sodium hydroxide solution?",
     "Sodium chloride, sodium oxochlorate (I) and water", ["Sodium chloride, sodium trioxochlorate (V) and water", "Sodium chloride and hydrogen", "Sodium metal and hydrochloric acid"], "C", r"""
[[Cl2(g) + 2NaOH(aq) -> NaCl(aq) + NaOCl(aq) + H2O(l)]]

The mixture is used as household **bleach**.

Option Sodium chloride, sodium trioxochlorate (V) and water form with **hot, concentrated** alkali. Option Sodium chloride and hydrogen is wrong because no hydrogen is given off. Option Sodium metal and hydrochloric acid is wrong because these two would react with each other.
""", "Page 312")

idea("medium", X, "Hot iron wool burns in chlorine. Which chloride is formed, and what does this show about chlorine?",
     "Iron (III) chloride, because chlorine is a strong oxidising agent", ["Iron (II) chloride, because chlorine is a weak oxidising agent", "Iron (II) chloride, because chlorine is a reducing agent", "Iron (III) chloride, because chlorine is a reducing agent"], "D", r"""
[[2Fe(s) + 3Cl2(g) -> 2FeCl3(s)]]

Chlorine takes **three** electrons from each iron atom, so it is a strong oxidising agent.

Option Iron (II) chloride, because chlorine is a weak oxidising agent has the wrong salt and the wrong reason. Option Iron (II) chloride, because chlorine is a reducing agent is wrong because chlorine gains electrons. Option Iron (III) chloride, because chlorine is a reducing agent has the right salt but the wrong reason.
""", "Pages 310 and 317")

idea("medium", H, "Dilute hydrochloric acid is added to a mixture of **zinc** and **copper** powders. After the bubbling stops, the mixture is filtered. What is on the filter paper?",
     "Copper only", ["Zinc only", "Zinc and copper", "Copper (II) chloride"], "A", r"""
Zinc is above hydrogen in the activity series, so it dissolves in the acid. Copper is **below** hydrogen and does not react.

Option Zinc only is wrong because zinc is the metal that reacts. Option Zinc and copper would be there only if there was too little acid, but the bubbling stops when the zinc is used up. Option Copper (II) chloride is wrong because copper does not react with this acid, and this salt is soluble.
""", "Page 315")

calc("medium", X, "What volume of **chlorine**, at s.t.p., is needed to change 5.6 g of iron into iron (III) chloride? (Fe = 56; molar volume at s.t.p. = 22.4 $\\text{dm}^3$)\n\n[[2Fe + 3Cl2 -> 2FeCl3]]",
     r"$3.36\text{ dm}^3$", [r"$2.24\text{ dm}^3$", r"$1.49\text{ dm}^3$", r"$6.72\text{ dm}^3$"], "B", r"""
Moles of iron $= \dfrac{5.6}{56} = 0.1$

Moles of chlorine $= \dfrac{3}{2} \times 0.1 = 0.15$

Volume $= 0.15 \times 22.4 = 3.36\text{ dm}^3$

Option $2.24\text{ dm}^3$ uses a ratio of 1 : 1. Option $1.49\text{ dm}^3$ turns the ratio upside down. Option $6.72\text{ dm}^3$ uses 0.3 mole, as if each iron atom needed three chlorine **molecules**.
""", Q(F("0.15") * F("22.4"), "dm^3"), [Q(F("2.24"), "dm^3"), Q(F("0.2") / 3 * F("22.4"), "dm^3"), Q(F("6.72"), "dm^3")], rounded=True)

idea("medium", X, "Chlorine water is left in bright **sunlight** in an upside-down tube. A gas collects at the top. Which gas is it?",
     "Oxygen", ["Hydrogen", "Hydrogen chloride", "Ozone"], "C", r"""
Sunlight breaks down the oxochlorate (I) acid in chlorine water:

[[2HOCl(aq) -> 2HCl(aq) + O2(g)]]

Option Hydrogen is wrong because the hydrogen stays in the acid. Option Hydrogen chloride is formed, but it stays dissolved in the water. Option Ozone is made by passing electricity through oxygen.
""", "Page 311")

# ======================= HARD =======================
idea("hard", X, "**Hydrogen fluoride** boils at 19.5 °C, but hydrogen chloride boils at about -85 °C. What is the best explanation?",
     "Hydrogen fluoride molecules are held together by hydrogen bonds", ["Hydrogen fluoride molecules are heavier", "Hydrogen fluoride is an ionic compound", "The bond inside a hydrogen chloride molecule is weaker"], "D", r"""
Fluorine attracts electrons very strongly, so there are **hydrogen bonds** between HF molecules. Extra energy is needed to separate them.

Option Hydrogen fluoride molecules are heavier is wrong because 20 is less than 36.5. Option Hydrogen fluoride is an ionic compound is wrong because it is made of covalent molecules. Option The bond inside a hydrogen chloride molecule is weaker is true, but this bond does not break when the substance boils.
""", "Page 308")

idea("hard", X, "Concentrated tetraoxosulphate (VI) acid gives hydrogen chloride with sodium chloride. With sodium **iodide** it gives mostly iodine instead of hydrogen iodide. Why?",
     "Iodide ions are easily oxidised by the acid", ["Iodide ions are easily reduced by the acid", "Sodium iodide does not react with acids", "Hydrogen iodide is not a compound"], "A", r"""
Iodide ions lose electrons easily, and concentrated [[H2SO4]] is an **oxidising agent**: [[2I^- -> I2 + 2e^-]]. Chloride ions hold their electrons more tightly, so they are not oxidised by it.

Option Iodide ions are easily reduced by the acid is wrong because they **lose** electrons, which is oxidation. Option Sodium iodide does not react with acids is wrong because iodine is formed. Option Hydrogen iodide is not a compound is wrong because it exists as a gas.
""", "Pages 307-320; JAMB syllabus")

idea("hard", H, "A piece of cloth soaked in **turpentine**, [[C10H16]], catches fire in a jar of chlorine and gives off black smoke and misty fumes. What are the smoke and the fumes?",
     "Carbon and hydrogen chloride", ["Carbon and water", "Chlorine and carbon (IV) oxide", "Carbon (II) oxide and hydrogen"], "B", r"""
Chlorine pulls the **hydrogen** out of the turpentine and leaves carbon as soot:

[[C10H16(l) + 8Cl2(g) -> 10C(s) + 16HCl(g)]]

Option Carbon and water is wrong because there is no oxygen in the reactants to form water. Option Chlorine and carbon (IV) oxide is wrong because no oxygen takes part. Option Carbon (II) oxide and hydrogen is wrong because the hydrogen joins with chlorine.
""", "Page 311")

calc("hard", H, "Hydrogen chloride gas from 11.7 g of sodium chloride is dissolved in water to make 500 $\\text{cm}^3$ of solution. What is the concentration of the acid? (Na = 23, Cl = 35.5)\n\n[[NaCl + H2SO4 -> NaHSO4 + HCl]]",
     r"$0.4\text{ mol/dm}^3$", [r"$0.2\text{ mol/dm}^3$", r"$0.1\text{ mol/dm}^3$", r"$0.8\text{ mol/dm}^3$"], "C", r"""
Moles of [[NaCl]] $= \dfrac{11.7}{58.5} = 0.2$, so 0.2 mole of [[HCl]] is formed.

Concentration $= \dfrac{0.2}{0.5} = 0.4\text{ mol/dm}^3$

Option $0.2\text{ mol/dm}^3$ is the number of moles, not divided by the volume. Option $0.1\text{ mol/dm}^3$ multiplies by 0.5 instead of dividing. Option $0.8\text{ mol/dm}^3$ uses a mole ratio of 1 : 2.
""", Q(F("11.7") / Mr("NaCl") / F("0.5"), "mol/dm^3"), [Q(F("0.2"), "mol/dm^3"), Q(F("0.1"), "mol/dm^3"), Q(F("0.8"), "mol/dm^3")])

idea("hard", X, "In the laboratory preparation of chlorine from concentrated hydrochloric acid, the gas is passed through **water** and then through concentrated tetraoxosulphate (VI) acid. What does the water do?",
     "It removes hydrogen chloride gas", ["It dries the chlorine", "It turns the chlorine into a liquid", "It removes oxygen gas"], "D", r"""
Some **hydrogen chloride** comes off with the chlorine. It is very soluble, so water takes it out. Chlorine is much less soluble.

Option It dries the chlorine is the job of the concentrated tetraoxosulphate (VI) acid. Option It turns the chlorine into a liquid would need high pressure or strong cooling. Option It removes oxygen gas is wrong because oxygen is not formed and is hardly soluble.
""", "Page 309")

idea("hard", X, "Chlorine reacts with **hydrogen sulphide**: [[H2S(g) + Cl2(g) -> 2HCl(g) + S(s)]]. Which statement is true?",
     "Sulphur is oxidised from -2 to 0", ["Sulphur is reduced from 0 to -2", "Chlorine is oxidised from 0 to -1", "Hydrogen is reduced from +1 to 0"], "A", r"""
In [[H2S]], the oxidation number of sulphur is -2. In the element it is 0. An **increase** in oxidation number is oxidation.

Option Sulphur is reduced from 0 to -2 reads the change backwards. Option Chlorine is oxidised from 0 to -1 is wrong because a fall from 0 to -1 is reduction. Option Hydrogen is reduced from +1 to 0 is wrong because hydrogen stays at +1.
""", "Page 311")

idea("hard", H, "Lead (II) trioxonitrate (V) solution is added to a solution of a salt. A white solid forms, **dissolves on heating** and comes back on cooling. Which salt could it be?",
     "Sodium chloride", ["Sodium tetraoxosulphate (VI)", "Sodium trioxocarbonate (IV)", "Sodium trioxonitrate (V)"], "B", r"""
**Lead (II) chloride** is insoluble in cold water but dissolves in hot water:

[[Pb^2+(aq) + 2Cl^-(aq) -> PbCl2(s)]]

Option Sodium tetraoxosulphate (VI) gives white lead (II) tetraoxosulphate (VI), which does not dissolve on heating. Option Sodium trioxocarbonate (IV) gives a white solid that does not dissolve on heating either. Option Sodium trioxonitrate (V) gives no solid at all.
""", "Pages 316-317")

paper.write(sys.argv[1])
