r"""SS2 Nitrogen, ammonia, the oxides of nitrogen and trioxonitrate (V) acid questions (Essential Chemistry, Chapter 20, pages 325-342).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss2-nitrogen-and-its-compounds.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Non-Metals and Their Compounds")
calc, idea = paper.calc, paper.idea
N, A, X = "Nitrogen and the nitrogen cycle", "Ammonia", "Oxides of nitrogen and trioxonitrate (V) acid"
dm = lambda v: Q(v, "dm^3")

# ======================= EASY =======================
idea("easy", A, "Which gas turns damp **red** litmus paper blue?",
     "Ammonia", ["Chlorine", "Sulphur (IV) oxide", "Nitrogen"], "A", r"""
**Ammonia** is the only common alkaline gas. This is a test for it.

Option Chlorine bleaches the paper. Option Sulphur (IV) oxide is acidic and turns blue litmus red. Option Nitrogen is neutral and has no effect.
""", "Pages 328-330")

idea("easy", N, "Why are bags of plantain chips often filled with **nitrogen** instead of air?",
     "Nitrogen does not make the food go bad", ["Nitrogen makes the chips heavier", "Nitrogen adds a sweet taste", "Nitrogen cooks the chips"], "B", r"""
Oxygen in air slowly reacts with the fat in food and gives it a bad taste. **Nitrogen** is unreactive, so the food stays fresh.

Option Nitrogen makes the chips heavier is wrong because the gas has very little mass. Option Nitrogen adds a sweet taste is wrong because it has no taste. Option Nitrogen cooks the chips is wrong because it gives out no heat.
""", "Page 327")

idea("easy", A, "Industry needs a lot of **nitrogen** to make ammonia. Where does it come from?",
     "The air", ["Sea water", "Natural gas", "Limestone"], "C", r"""
Air is about 78% **nitrogen**, and it costs nothing. The nitrogen is separated from liquid air.

Option Sea water contains mostly water and salts. Option Natural gas supplies the hydrogen, not the nitrogen. Option Limestone is calcium trioxocarbonate (IV), which contains no nitrogen.
""", "Page 328")

idea("easy", X, "What is the colour of **nitrogen (IV) oxide** gas?",
     "Reddish-brown", ["Colourless", "Green", "Purple"], "D", r"""
Nitrogen (IV) oxide, [[NO2]], is a poisonous **reddish-brown** gas.

Option Colourless describes nitrogen (II) oxide and dinitrogen (I) oxide. Option Green is close to the colour of chlorine. Option Purple is the colour of iodine vapour.
""", "Page 334")

idea("easy", N, "Bacteria in the root swellings of **beans and groundnuts** help the soil. What do they do?",
     "They turn nitrogen from the air into compounds", ["They remove water from the soil", "They kill all insects in the soil", "They turn soil into sand"], "A", r"""
These are **nitrogen-fixing** bacteria. The plant uses the nitrogen compounds to make protein, and some of them stay in the soil.

Option They remove water from the soil is not what these bacteria do. Option They kill all insects in the soil is wrong because they do not attack insects. Option They turn soil into sand is wrong because sand comes from broken rock.
""", "Page 341")

idea("easy", A, "Which of these is a major **use** of ammonia?",
     "Making fertilisers", ["Making glass", "Filling balloons", "Baking bread"], "B", r"""
Ammonia is changed into ammonium salts and urea, which give plants the **nitrogen** they need.

Option Making glass uses sand, limestone and sodium trioxocarbonate (IV). Option Filling balloons uses helium. Option Baking bread uses the carbon (IV) oxide made by yeast.
""", "Page 330")

idea("easy", X, "What is the formula of **trioxonitrate (V) acid**?",
     "[[HNO3]]", ["[[HNO2]]", "[[NH3]]", "[[H2SO4]]"], "C", r"""
'Trioxo' means three oxygen atoms, so the acid is [[HNO3]].

Option [[HNO2]] is dioxonitrate (III) acid. Option [[NH3]] is ammonia, which is alkaline. Option [[H2SO4]] is tetraoxosulphate (VI) acid.
""", "Page 335")

idea("easy", X, "Dinitrogen (I) oxide was once used by dentists to dull pain. What is its **common name**?",
     "Laughing gas", ["Marsh gas", "Water gas", "Tear gas"], "D", r"""
Breathing in a little [[N2O]] can make a person feel happy and laugh, so it is called **laughing gas**.

Option Marsh gas is methane. Option Water gas is a mixture of carbon (II) oxide and hydrogen. Option Tear gas is a different substance that hurts the eyes.
""", "Pages 331-333")

# ======================= MEDIUM =======================
idea("medium", A, "Which mixture gives **ammonia** when it is heated?",
     "Ammonium chloride and calcium hydroxide", ["Ammonium chloride and sodium chloride", "Sodium chloride and calcium hydroxide", "Ammonium chloride and dilute hydrochloric acid"], "A", r"""
An ammonium salt heated with an **alkali** gives off ammonia:

[[2NH4Cl(s) + Ca(OH)2(s) -> CaCl2(s) + 2NH3(g) + 2H2O(g)]]

Option Ammonium chloride and sodium chloride are two salts and do not react. Option Sodium chloride and calcium hydroxide contain no nitrogen. Option Ammonium chloride and dilute hydrochloric acid do not react, because an alkali is needed.
""", "Page 327")

idea("medium", A, "A white salt is warmed with sodium hydroxide solution. The gas given off turns damp red litmus paper blue. Which **ion** is in the salt?",
     "$\\mathrm{NH_4^+}$", ["$\\mathrm{Na^+}$", "$\\mathrm{SO_4^{2-}}$", "$\\mathrm{Cl^-}$"], "B", r"""
The gas is ammonia, which comes from an **ammonium** salt and an alkali:

[[NH4^+(aq) + OH^-(aq) -> NH3(g) + H2O(l)]]

Option $\mathrm{Na^+}$ does not react with sodium hydroxide. Option $\mathrm{SO_4^{2-}}$ gives no gas with an alkali. Option $\mathrm{Cl^-}$ gives no gas with an alkali either.
""", "Page 331")

idea("medium", N, "Nitrogen is **unreactive** at room temperature. What is the reason?",
     "A strong triple bond joins the two atoms in its molecule", ["It has a full outer shell of eight electrons in each separate atom", "It is a very heavy gas", "Its atoms are held together by weak ionic bonds"], "C", r"""
A lot of energy is needed to break the **triple bond** in [[N2]], so reactions are difficult to start.

Option It has a full outer shell of eight electrons in each separate atom is wrong because a separate nitrogen atom has five outer electrons. Option It is a very heavy gas is wrong because it is a little less dense than air. Option Its atoms are held together by weak ionic bonds is wrong because the bonds are covalent and strong.
""", "Page 326")

idea("medium", X, "A gas jar of colourless **nitrogen (II) oxide** is opened in air. What is seen, and why?",
     "Brown fumes, because it combines with oxygen", ["White fumes, because it combines with nitrogen", "Brown fumes, because it breaks down into its elements", "No change, because it is unreactive"], "D", r"""
[[2NO(g) + O2(g) -> 2NO2(g)]]

The brown gas is **nitrogen (IV) oxide**.

Option White fumes, because it combines with nitrogen is wrong because it does not react with nitrogen. Option Brown fumes, because it breaks down into its elements is wrong because nitrogen and oxygen are both colourless. Option No change, because it is unreactive is wrong because it reacts with oxygen at once.
""", "Pages 333-334")

idea("medium", X, "In the **brown ring test**, which ion is being tested for?",
     "$\\mathrm{NO_3^-}$", ["$\\mathrm{SO_4^{2-}}$", "$\\mathrm{Cl^-}$", "$\\mathrm{CO_3^{2-}}$"], "A", r"""
Fresh iron (II) tetraoxosulphate (VI) solution is mixed with the sample, and concentrated tetraoxosulphate (VI) acid is poured slowly down the side. A **brown ring** forms where the two liquids meet if a trioxonitrate (V) is present.

Option $\mathrm{SO_4^{2-}}$ is tested with barium chloride solution. Option $\mathrm{Cl^-}$ is tested with silver trioxonitrate (V) solution. Option $\mathrm{CO_3^{2-}}$ is tested with a dilute acid.
""", "Page 340")

idea("medium", X, "**Copper (II) trioxonitrate (V)** is heated strongly. What are the products?",
     "Copper (II) oxide, nitrogen (IV) oxide and oxygen", ["Copper (II) dioxonitrate (III) and oxygen", "Copper, nitrogen and oxygen", "Copper (II) oxide, ammonia and water"], "B", r"""
[[2Cu(NO3)2(s) -> 2CuO(s) + 4NO2(g) + O2(g)]]

Trioxonitrates (V) of metals from **calcium down to copper** break down to the oxide.

Option Copper (II) dioxonitrate (III) and oxygen follows the pattern of sodium and potassium salts. Option Copper, nitrogen and oxygen is wrong because only less reactive metals such as silver are left as the metal. Option Copper (II) oxide, ammonia and water is wrong because the salt contains no hydrogen.
""", "Page 339")

idea("medium", N, "Which process **removes** useful nitrogen compounds from the soil and returns nitrogen to the air?",
     "Denitrification", ["Nitrogen fixation", "Nitrification", "Decay of dead plants"], "C", r"""
**Denitrifying** bacteria change trioxonitrates (V) into nitrogen gas.

Option Nitrogen fixation takes nitrogen from the air and adds compounds to the soil. Option Nitrification changes ammonium compounds into trioxonitrates (V), which stay in the soil. Option Decay of dead plants adds ammonium compounds to the soil.
""", "Pages 341-342")

calc("medium", A, "[[N2(g) + 3H2(g) -> 2NH3(g)]]\n\nWhat volume of **ammonia** could be made from 60 $\\text{dm}^3$ of hydrogen and enough nitrogen, if all the hydrogen reacts? All volumes are measured at the same temperature and pressure.",
     r"$40\text{ dm}^3$", [r"$60\text{ dm}^3$", r"$90\text{ dm}^3$", r"$20\text{ dm}^3$"], "D", r"""
3 volumes of hydrogen give 2 volumes of ammonia.

$\dfrac{2}{3} \times 60 = 40\text{ dm}^3$

Option $60\text{ dm}^3$ uses a ratio of 1 : 1. Option $90\text{ dm}^3$ turns the ratio upside down. Option $20\text{ dm}^3$ is the volume of nitrogen that is used.
""", dm(F(2, 3) * 60), [dm(60), dm(90), dm(20)])

idea("medium", A, "Aqueous ammonia is added a little at a time to a **copper (II)** salt solution until there is plenty of it. What is seen?",
     "A pale blue solid that dissolves to give a deep blue solution", ["A white solid that dissolves to give a colourless solution", "A reddish-brown solid that does not dissolve", "A pale blue solid that does not dissolve"], "A", r"""
At first copper (II) hydroxide forms. With more ammonia it dissolves as the **deep blue** ion $\mathrm{[Cu(NH_3)_4]^{2+}}$.

Option A white solid that dissolves to give a colourless solution is the result for zinc ions. Option A reddish-brown solid that does not dissolve is the result for iron (III) ions. Option A pale blue solid that does not dissolve is what happens with sodium hydroxide, not ammonia.
""", "Pages 329-330")

idea("medium", X, "Why is concentrated trioxonitrate (V) acid sometimes **yellow**, although the pure acid is colourless?",
     "It contains dissolved nitrogen (IV) oxide", ["It contains dissolved chlorine", "It has reacted with the glass", "It has turned into ammonia"], "B", r"""
Light slowly breaks the acid down:

[[4HNO3 -> 4NO2 + 2H2O + O2]]

The brown **[[NO2]]** dissolves in the acid and makes it look yellow. This is why it is kept in dark bottles.

Option It contains dissolved chlorine is wrong because the acid contains no chlorine. Option It has reacted with the glass is wrong because glass is not attacked by it. Option It has turned into ammonia is wrong because ammonia would react with the acid.
""", "Pages 336-338")

idea("medium", X, "Why is **hydrogen** rarely given off when a metal reacts with trioxonitrate (V) acid?",
     "The acid oxidises the hydrogen to water", ["The acid contains no hydrogen", "The hydrogen dissolves in the acid", "The metal combines with the hydrogen"], "C", r"""
Trioxonitrate (V) acid is a strong **oxidising agent**. Oxides of nitrogen and water form instead of hydrogen. Only very dilute acid with a metal such as magnesium gives hydrogen.

Option The acid contains no hydrogen is wrong because its formula is [[HNO3]]. Option The hydrogen dissolves in the acid is wrong because hydrogen is almost insoluble. Option The metal combines with the hydrogen is wrong because hydrides do not form in this way.
""", "Page 337")

# ======================= HARD =======================
idea("hard", X, "Concentrated trioxonitrate (V) acid can be carried in **aluminium** tanks, although aluminium is a reactive metal. Why?",
     "A thin layer of oxide protects the metal", ["Aluminium is below hydrogen in the activity series", "The concentrated acid contains no oxygen", "The acid turns aluminium into gold"], "D", r"""
The acid oxidises the surface and forms a tough **oxide layer** that stops any further reaction. The metal is said to be passive.

Option Aluminium is below hydrogen in the activity series is wrong because it is well above hydrogen. Option The concentrated acid contains no oxygen is wrong because [[HNO3]] has three oxygen atoms. Option The acid turns aluminium into gold is wrong because one element can't change into another in this way.
""", "Page 337")

calc("hard", X, "[[3Cu + 8HNO3 -> 3Cu(NO3)2 + 4H2O + 2NO]]\n\nWhat volume of **nitrogen (II) oxide**, at s.t.p., is formed when 9.6 g of copper reacts with enough dilute acid? (Cu = 64; molar volume at s.t.p. = 22.4 $\\text{dm}^3$)",
     r"$2.24\text{ dm}^3$", [r"$3.36\text{ dm}^3$", r"$5.04\text{ dm}^3$", r"$6.72\text{ dm}^3$"], "A", r"""
Moles of copper $= \dfrac{9.6}{64} = 0.15$

Moles of [[NO]] $= \dfrac{2}{3} \times 0.15 = 0.1$

Volume $= 0.1 \times 22.4 = 2.24\text{ dm}^3$

Option $3.36\text{ dm}^3$ uses a ratio of 1 : 1. Option $5.04\text{ dm}^3$ turns the ratio upside down. Option $6.72\text{ dm}^3$ multiplies by 2 but forgets to divide by 3.
""", dm(F("0.15") * F(2, 3) * F("22.4")), [dm(F("3.36")), dm(F("5.04")), dm(F("6.72"))])

idea("hard", X, "A white solid is heated. It leaves **no solid at all** and gives off only a colourless gas that relights a glowing splint, and steam. What is the solid?",
     "Ammonium trioxonitrate (V)", ["Sodium trioxonitrate (V)", "Zinc trioxonitrate (V)", "Ammonium chloride"], "B", r"""
[[NH4NO3(s) -> N2O(g) + 2H2O(g)]]

Dinitrogen (I) oxide relights a brightly glowing splint, like oxygen. (This salt can explode, so it should not be heated in class.)

Option Sodium trioxonitrate (V) leaves solid sodium dioxonitrate (III). Option Zinc trioxonitrate (V) leaves zinc oxide and gives brown fumes. Option Ammonium chloride leaves the bottom of the tube too, but it forms a white solid again on the cool part and gives no gas that relights a splint.
""", "Pages 331 and 339")

idea("hard", A, "Ammonia is passed over heated **copper (II) oxide**. Which statement is correct?\n\n[[3CuO + 2NH3 -> 3Cu + 3H2O + N2]]",
     "Ammonia is oxidised to nitrogen", ["Ammonia is reduced to nitrogen", "Copper (II) oxide is a catalyst", "Ammonia acts as a base only"], "C", r"""
Ammonia loses hydrogen, and the oxidation number of nitrogen rises from -3 to 0. This is **oxidation**. Ammonia is the reducing agent.

Option Ammonia is reduced to nitrogen is wrong because the oxidation number goes up, not down. Option Copper (II) oxide is a catalyst is wrong because it is used up and changed into copper. Option Ammonia acts as a base only is wrong because no acid is neutralised here.
""", "Page 329")

calc("hard", A, "Which **percentage** of nitrogen, by mass, is in ammonium trioxonitrate (V), [[NH4NO3]]? (H = 1, N = 14, O = 16)",
     r"$35\%$", [r"$17.5\%$", r"$22.5\%$", r"$60\%$"], "D", r"""
Molar mass $= 14 + 4 + 14 + 48 = 80$ g

Mass of nitrogen $= 2 \times 14 = 28$ g

$\dfrac{28}{80} \times 100 = 35\%$

Option $17.5\%$ counts only one nitrogen atom. Option $22.5\%$ is the percentage of the [[NH4]] part. Option $60\%$ is the percentage of oxygen.
""", Q(F(28) / Mr("NH4NO3") * 100, "%"), [Q(F("17.5"), "%"), Q(F("22.5"), "%"), Q(60, "%")])

idea("hard", X, "Ammonia is changed into trioxonitrate (V) acid in three stages. What is the correct **order** of the nitrogen compounds?",
     "[[NH3]], [[NO]], [[NO2]], [[HNO3]]", ["[[NH3]], [[NO2]], [[NO]], [[HNO3]]", "[[NH3]], [[N2O]], [[NO]], [[HNO3]]", "[[NH3]], [[HNO3]], [[NO]], [[NO2]]"], "A", r"""
[[4NH3 + 5O2 -> 4NO + 6H2O]] (with a hot platinum catalyst)

[[2NO + O2 -> 2NO2]]

[[4NO2 + O2 + 2H2O -> 4HNO3]]

Option [[NH3]], [[NO2]], [[NO]], [[HNO3]] has the two oxides the wrong way round. Option [[NH3]], [[N2O]], [[NO]], [[HNO3]] includes an oxide that is not part of the process and leaves out [[NO2]]. Option [[NH3]], [[HNO3]], [[NO]], [[NO2]] puts the final product too early.
""", "Page 336")

idea("hard", N, "**Magnesium** burns in air to form mostly magnesium oxide and a little of another white solid. When water is added to the ash, there is a smell of ammonia. What is the other solid?",
     "Magnesium nitride", ["Magnesium trioxonitrate (V)", "Magnesium trioxocarbonate (IV)", "Ammonium oxide"], "B", r"""
Burning magnesium is so hot that it also combines with nitrogen:

[[3Mg(s) + N2(g) -> Mg3N2(s)]]

[[Mg3N2(s) + 6H2O(l) -> 3Mg(OH)2(s) + 2NH3(g)]]

Option Magnesium trioxonitrate (V) breaks down when heated and gives no ammonia with water. Option Magnesium trioxocarbonate (IV) contains no nitrogen. Option Ammonium oxide is wrong because no hydrogen is present when dry magnesium burns.
""", "Page 327")

paper.write(sys.argv[1])
