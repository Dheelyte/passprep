r"""SS2 Sulphur, its compounds and tetraoxosulphate (VI) acid questions (Essential Chemistry, Chapter 21, pages 345-363).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss2-sulphur-and-its-compounds.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Non-Metals and Their Compounds")
calc, idea = paper.calc, paper.idea
S, H = "Sulphur and its compounds", "Tetraoxosulphate (VI) acid"

# ======================= EASY =======================
idea("easy", S, "What is the colour of solid **sulphur**?",
     "Yellow", ["Black", "Reddish-brown", "Silvery"], "A", r"""
Sulphur is a **yellow** non-metal.

Option Black is the colour of carbon and of iodine crystals. Option Reddish-brown is the colour of copper. Option Silvery is the colour of most metals.
""", "Page 348")

idea("easy", S, "Which gas smells of **rotten eggs**?",
     "Hydrogen sulphide", ["Sulphur (IV) oxide", "Ammonia", "Carbon (IV) oxide"], "B", r"""
**Hydrogen sulphide**, [[H2S]], is given off when eggs go bad. It is very poisonous.

Option Sulphur (IV) oxide has a sharp, choking smell. Option Ammonia has a sharp smell like some hair products and stale urine. Option Carbon (IV) oxide has no smell.
""", "Page 351")

idea("easy", H, "Which industrial process makes **tetraoxosulphate (VI) acid**?",
     "The Contact process", ["The Haber process", "The Solvay process", "The Bosch process"], "C", r"""
In the **Contact process**, sulphur (IV) oxide and oxygen react on the surface of a catalyst.

Option The Haber process makes ammonia. Option The Solvay process makes sodium trioxocarbonate (IV). Option The Bosch process makes hydrogen from water gas and steam.
""", "Page 359")

idea("easy", S, "Which gas forms when sulphur **burns** in air?",
     "Sulphur (IV) oxide", ["Hydrogen sulphide", "Sulphur (VI) oxide only", "Oxygen"], "D", r"""
[[S(s) + O2(g) -> SO2(g)]]

Sulphur burns with a blue flame.

Option Hydrogen sulphide needs hydrogen, which is not in sulphur. Option Sulphur (VI) oxide only is wrong because a catalyst is needed to make much of it. Option Oxygen is used up in the burning.
""", "Page 349")

idea("easy", S, "Heating natural rubber with sulphur makes it harder and stronger for **car tyres**. What is this process called?",
     "Vulcanisation", ["Galvanising", "Fermentation", "Sublimation"], "A", r"""
In **vulcanisation**, sulphur atoms join the long rubber molecules together.

Option Galvanising is coating iron with zinc. Option Fermentation is the action of yeast on sugar. Option Sublimation is the change of a solid straight into a gas.
""", "Page 350")

idea("easy", H, "What happens to white **sugar** when concentrated tetraoxosulphate (VI) acid is poured on it?",
     "It turns into a black mass of carbon", ["It melts into a clear liquid", "It turns into salt", "It does not change"], "B", r"""
The acid removes hydrogen and oxygen from the sugar as water and leaves black **carbon**. It is acting as a dehydrating agent.

Option It melts into a clear liquid is wrong because sugar chars instead. Option It turns into salt is wrong because no salt forms. Option It does not change is wrong because the reaction is violent.
""", "Pages 360-361")

idea("easy", H, "Which acid is found in a **car battery**?",
     "Tetraoxosulphate (VI) acid", ["Hydrochloric acid", "Ethanoic acid", "Trioxonitrate (V) acid"], "C", r"""
A lead-acid battery contains dilute **tetraoxosulphate (VI) acid** as the electrolyte.

Option Hydrochloric acid is found in the stomach. Option Ethanoic acid is found in vinegar. Option Trioxonitrate (V) acid would attack the lead plates.
""", "Page 361")

idea("easy", S, "Rhombic and monoclinic sulphur are two forms of the same element. What are such forms called?",
     "Allotropes", ["Isotopes", "Isomers", "Alloys"], "D", r"""
**Allotropes** are different forms of one element in the same physical state.

Option Isotopes are atoms of one element with different numbers of neutrons. Option Isomers are compounds with the same molecular formula but different structures. Option Alloys are mixtures that contain a metal.
""", "Page 346")

# ======================= MEDIUM =======================
idea("medium", S, "In the Frasch process, why is **superheated water** pumped down to the sulphur?",
     "To melt the sulphur", ["To dissolve the sulphur", "To burn the sulphur", "To react with the sulphur"], "A", r"""
Water under pressure at about 170 °C is hotter than the melting point of sulphur, which is about 115 °C. The sulphur **melts**, and hot air pushes it up.

Option To dissolve the sulphur is wrong because sulphur does not dissolve in water. Option To burn the sulphur is wrong because there is no oxygen in the water for burning. Option To react with the sulphur is wrong because the sulphur comes out unchanged.
""", "Page 345")

idea("medium", S, "Which substances are used to prepare **hydrogen sulphide** in the laboratory?",
     "Iron (II) sulphide and dilute hydrochloric acid", ["Sulphur and water", "Iron and dilute tetraoxosulphate (VI) acid", "Copper and concentrated tetraoxosulphate (VI) acid"], "B", r"""
[[FeS(s) + 2HCl(aq) -> FeCl2(aq) + H2S(g)]]

Option Sulphur and water do not react. Option Iron and dilute tetraoxosulphate (VI) acid give hydrogen. Option Copper and concentrated tetraoxosulphate (VI) acid give sulphur (IV) oxide when heated.
""", "Page 350")

idea("medium", S, "Filter paper dipped in **lead (II) ethanoate** solution is held in a gas and turns black. Which gas is it?",
     "Hydrogen sulphide", ["Sulphur (IV) oxide", "Hydrogen chloride", "Ammonia"], "C", r"""
The black solid is **lead (II) sulphide**: [[Pb^2+(aq) + H2S(g) -> PbS(s) + 2H^+(aq)]]

Option Sulphur (IV) oxide does not form a black solid here. Option Hydrogen chloride can form lead (II) chloride, which is white. Option Ammonia can form lead (II) hydroxide, which is also white.
""", "Page 352")

idea("medium", S, "Sulphur (IV) oxide is bubbled into **acidified potassium tetraoxomanganate (VII)** solution. What colour change is seen?",
     "Purple to colourless", ["Colourless to purple", "Orange to green", "Green to brown"], "D", r"""
Sulphur (IV) oxide is a **reducing agent**. It changes the purple $\mathrm{MnO_4^-}$ ions to almost colourless $\mathrm{Mn^{2+}}$ ions.

Option Colourless to purple is the change read backwards. Option Orange to green is seen with acidified potassium heptaoxodichromate (VI). Option Green to brown is seen when iron (II) salts are oxidised.
""", "Page 354")

idea("medium", S, "How does the bleaching action of **sulphur (IV) oxide** differ from that of chlorine?",
     "Sulphur (IV) oxide bleaches by reduction, but chlorine bleaches by oxidation", ["Sulphur (IV) oxide bleaches by oxidation, but chlorine bleaches by reduction", "Sulphur (IV) oxide needs no water, but chlorine does", "Sulphur (IV) oxide bleaches for ever, but chlorine does not"], "A", r"""
Sulphur (IV) oxide **removes oxygen** from the dye, so the colour may return slowly in air. Chlorine adds oxygen to the dye, and the change lasts.

Option Sulphur (IV) oxide bleaches by oxidation, but chlorine bleaches by reduction has the two the wrong way round. Option Sulphur (IV) oxide needs no water, but chlorine does is wrong because both need water. Option Sulphur (IV) oxide bleaches for ever, but chlorine does not is also the wrong way round.
""", "Page 355")

idea("medium", H, "What is the **catalyst** in the Contact process?",
     "Vanadium (V) oxide", ["Finely divided iron", "Nickel", "Manganese (IV) oxide"], "B", r"""
[[2SO2(g) + O2(g) <=> 2SO3(g)]]

**Vanadium (V) oxide**, $\mathrm{V_2O_5}$, is used at about 450 °C. It is cheaper than platinum and is not easily poisoned.

Option Finely divided iron is used in the Haber process. Option Nickel is used to harden vegetable oils. Option Manganese (IV) oxide is used to break down hydrogen peroxide.
""", "Page 359")

idea("medium", H, "How should concentrated tetraoxosulphate (VI) acid be **diluted** safely?",
     "Add the acid slowly to water, with stirring", ["Add water quickly to the acid", "Add water slowly to the acid", "Heat the acid and then add water"], "C", r"""
Mixing gives out a lot of heat. When a **little acid** goes into a lot of water, the water takes in the heat.

Option Add water quickly to the acid would make the water boil and throw out acid. Option Add water slowly to the acid is still dangerous, because the drops of water boil on the heavy acid. Option Heat the acid and then add water is more dangerous still.
""", "Pages 359-360; WAEC syllabus")

idea("medium", H, "Barium chloride solution and dilute hydrochloric acid are added to a solution. A white solid forms and **does not dissolve** in the acid. Which ion is present?",
     "$\\mathrm{SO_4^{2-}}$", ["$\\mathrm{CO_3^{2-}}$", "$\\mathrm{SO_3^{2-}}$", "$\\mathrm{NO_3^-}$"], "D", r"""
[[Ba^2+(aq) + SO4^2-(aq) -> BaSO4(s)]]

**Barium tetraoxosulphate (VI)** does not dissolve in dilute acid.

Option $\mathrm{CO_3^{2-}}$ gives a white solid with barium ions, but it dissolves in the acid with bubbles. Option $\mathrm{SO_3^{2-}}$ also gives a white solid that dissolves in the acid. Option $\mathrm{NO_3^-}$ gives no solid.
""", "Page 363")

idea("medium", H, "Hot **concentrated** tetraoxosulphate (VI) acid reacts with copper. Which gas is given off?",
     "Sulphur (IV) oxide", ["Hydrogen", "Hydrogen sulphide", "Oxygen"], "A", r"""
[[Cu(s) + 2H2SO4(l) -> CuSO4(aq) + 2H2O(l) + SO2(g)]]

The concentrated acid **oxidises** copper and is itself reduced to sulphur (IV) oxide.

Option Hydrogen is wrong because copper is below hydrogen and can't displace it. Option Hydrogen sulphide is made from a sulphide and a dilute acid. Option Oxygen is not given off in this reaction.
""", "Pages 354 and 360")

idea("medium", S, "Yellow sulphur is melted, heated until it is nearly boiling, and **poured into cold water**. What is formed?",
     "Plastic sulphur", ["Rhombic sulphur", "Monoclinic sulphur", "Hydrogen sulphide"], "B", r"""
The long chains of sulphur atoms are cooled so fast that they stay tangled. The result is soft and stretchy, and is called **plastic sulphur**.

Option Rhombic sulphur forms when a solution in carbon (IV) sulphide evaporates slowly. Option Monoclinic sulphur forms when molten sulphur cools slowly. Option Hydrogen sulphide is wrong because sulphur does not react with water.
""", "Pages 346-348")

calc("medium", H, "What mass of **tetraoxosulphate (VI) acid** could be made from 16 tonnes of sulphur, if none is lost? (H = 1, O = 16, S = 32)",
     "49 tonnes", ["32 tonnes", "98 tonnes", "40 tonnes"], "C", r"""
Each sulphur atom ends up in one molecule of [[H2SO4]].

32 tonnes of sulphur gives 98 tonnes of acid, so 16 tonnes gives $\dfrac{16}{32} \times 98 = 49$ tonnes.

Option 32 tonnes is the mass of sulphur (IV) oxide formed. Option 98 tonnes is the mass from 32 tonnes of sulphur. Option 40 tonnes is the mass of sulphur (VI) oxide formed.
""", Q(F(16, 32) * Mr("H2SO4"), "tonnes"), [Q(32, "tonnes"), Q(98, "tonnes"), Q(40, "tonnes")])

# ======================= HARD =======================
idea("hard", H, "In the Contact process, sulphur (VI) oxide is dissolved in **concentrated acid** and not directly in water. Why?",
     "With water it forms a mist of acid that is hard to collect", ["It does not react with water", "Water would turn it back into sulphur", "Water would destroy the catalyst in the tower"], "D", r"""
The reaction with water gives out so much heat that it makes a **mist** of tiny acid drops. With concentrated acid it forms oleum, which is then diluted with care:

[[SO3 + H2SO4 -> H2S2O7]]

[[H2S2O7 + H2O -> 2H2SO4]]

Option It does not react with water is wrong because it reacts violently. Option Water would turn it back into sulphur is wrong because water does not reduce it. Option Water would destroy the catalyst in the tower is wrong because the catalyst is in a different chamber.
""", "Page 359")

idea("hard", S, "Sulphur (IV) oxide is usually a reducing agent. In which reaction is it an **oxidising agent**?",
     "[[2H2S + SO2 -> 3S + 2H2O]]", ["[[SO2 + 2H2O + Cl2 -> H2SO4 + 2HCl]]", "[[2SO2 + O2 -> 2SO3]]", "[[SO2 + 2NaOH -> Na2SO3 + H2O]]"], "A", r"""
Here the sulphur in [[SO2]] goes from +4 to **0**, so it is reduced, and it oxidises the hydrogen sulphide.

Option [[SO2 + 2H2O + Cl2 -> H2SO4 + 2HCl]] has sulphur going from +4 to +6, so [[SO2]] is a reducing agent. Option [[2SO2 + O2 -> 2SO3]] also takes sulphur from +4 to +6. Option [[SO2 + 2NaOH -> Na2SO3 + H2O]] is not a redox reaction, because sulphur stays at +4.
""", "Page 356")

idea("hard", S, "**Rhombic** sulphur changes slowly into **monoclinic** sulphur when it is kept at 100 °C. What does this show?",
     "Monoclinic sulphur is the stable form above 96 °C", ["Rhombic sulphur is a different element", "Rhombic sulphur is stable at every temperature", "Monoclinic sulphur contains more kinds of atoms"], "B", r"""
Below about 96 °C the **rhombic** form is stable. Between 96 °C and the melting point, the monoclinic form is stable. 96 °C is the transition temperature.

Option Rhombic sulphur is a different element is wrong because both forms are sulphur. Option Rhombic sulphur is stable at every temperature is wrong because it changes at 100 °C. Option Monoclinic sulphur contains more kinds of atoms is wrong because both are made of $\mathrm{S_8}$ molecules.
""", "Pages 346-347")

calc("hard", H, "[[2SO2(g) + O2(g) -> 2SO3(g)]]\n\n100 $\\text{cm}^3$ of sulphur (IV) oxide is mixed with 100 $\\text{cm}^3$ of oxygen. If the reaction goes to **completion**, what is the total volume of gas left at the same temperature and pressure?",
     r"$150\text{ cm}^3$", [r"$100\text{ cm}^3$", r"$200\text{ cm}^3$", r"$50\text{ cm}^3$"], "C", r"""
100 $\text{cm}^3$ of [[SO2]] uses 50 $\text{cm}^3$ of oxygen and gives 100 $\text{cm}^3$ of [[SO3]].

Oxygen left $= 100 - 50 = 50\text{ cm}^3$

Total $= 100 + 50 = 150\text{ cm}^3$

Option $100\text{ cm}^3$ forgets the oxygen that is left. Option $200\text{ cm}^3$ takes the volume to stay the same. Option $50\text{ cm}^3$ is the unused oxygen only.
""", Q(100 + 100 - 50, "cm^3"), [Q(100, "cm^3"), Q(200, "cm^3"), Q(50, "cm^3")])

idea("hard", H, "Concentrated tetraoxosulphate (VI) acid turns **blue** copper (II) tetraoxosulphate (VI) crystals **white**. Which property does this show?",
     "It is a dehydrating agent", ["It is a strong acid", "It is an oxidising agent", "It is a volatile acid"], "D", r"""
The acid takes away the **water of crystallisation**:

[[CuSO4.5H2O(s) -> CuSO4(s) + 5H2O(l)]]

Option It is a strong acid is true, but no neutralisation happens here. Option It is an oxidising agent is also true, but no oxidation number changes here. Option It is a volatile acid is wrong because its boiling point is high.
""", "Page 361")

idea("hard", H, "Which gas can be **dried** by passing it through concentrated tetraoxosulphate (VI) acid?",
     "Sulphur (IV) oxide", ["Ammonia", "Hydrogen sulphide", "Both ammonia and hydrogen sulphide"], "A", r"""
A drying agent must not react with the gas. Sulphur (IV) oxide does **not react** with this acid.

Option Ammonia is alkaline and forms a salt with the acid. Option Hydrogen sulphide is oxidised by the acid to sulphur. Option Both ammonia and hydrogen sulphide are therefore unsuitable.
""", "Pages 350 and 354-361")

idea("hard", S, "Hydrogen sulphide burns in **too little** air and leaves a yellow solid. In plenty of air there is no solid. Which equation shows burning in **plenty** of air?",
     "[[2H2S + 3O2 -> 2H2O + 2SO2]]", ["[[2H2S + O2 -> 2H2O + 2S]]", "[[H2S + 2O2 -> H2SO4]]", "[[H2S -> H2 + S]]"], "B", r"""
With enough oxygen, both the hydrogen and the sulphur are **fully oxidised**, to water and sulphur (IV) oxide.

Option [[2H2S + O2 -> 2H2O + 2S]] is burning in too little air, which leaves yellow sulphur. Option [[H2S + 2O2 -> H2SO4]] is balanced, but burning does not give the acid. Option [[H2S -> H2 + S]] is breaking down by heat and uses no oxygen.
""", "Page 351")

paper.write(sys.argv[1])
