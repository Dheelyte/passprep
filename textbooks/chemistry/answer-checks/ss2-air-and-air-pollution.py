r"""SS2 Air, flames, noble gases and air pollution questions (Essential Chemistry, Chapter 16, pages 277-285).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss2-air-and-air-pollution.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Non-Metals and Their Compounds")
calc, idea = paper.calc, paper.idea
A, P = "Air and the noble gases", "Industry and the Environment / Air pollution"

# ======================= EASY =======================
idea("easy", A, "Which gas makes up about **78%** of the air by volume?",
     "Nitrogen", ["Oxygen", "Argon", "Carbon (IV) oxide"], "A", r"""
Air is mostly **nitrogen**.

Option Oxygen makes up about 21%. Option Argon makes up a little less than 1%. Option Carbon (IV) oxide makes up only about 0.04%.
""", "Page 277")

idea("easy", A, "Which part of the air is needed for **burning**?",
     "Oxygen", ["Nitrogen", "Water vapour", "Neon"], "B", r"""
When something burns in air, it combines with **oxygen**.

Option Nitrogen does not support burning and slows it down. Option Water vapour does not support burning. Option Neon is a noble gas and does not react.
""", "Pages 277-279")

idea("easy", A, "Which noble gas is used to fill **weather balloons** because it is light and does not burn?",
     "Helium", ["Argon", "Krypton", "Radon"], "C", r"""
**Helium** is much less dense than air and is not flammable.

Option Argon is denser than air. Option Krypton is much denser than air. Option Radon is very dense and is radioactive.
""", "Page 283")

idea("easy", P, "Which gas is mainly responsible for the **greenhouse effect** caused by burning fuels?",
     "Carbon (IV) oxide", ["Nitrogen", "Oxygen", "Argon"], "D", r"""
**Carbon (IV) oxide** takes in heat given out by the Earth and sends some of it back. More of it makes the Earth warmer.

Option Nitrogen does not trap this heat. Option Oxygen does not trap it either. Option Argon is a noble gas that also lets this heat pass.
""", "Page 284")

idea("easy", P, "Which gas in the upper air **protects** us from harmful ultraviolet rays?",
     "Ozone", ["Methane", "Hydrogen", "Neon"], "A", r"""
The **ozone** layer takes in most of the ultraviolet rays from the sun. Too many of these rays can cause skin cancer and eye damage.

Option Methane is a fuel and a greenhouse gas. Option Hydrogen is almost absent from the air. Option Neon does not take in these rays.
""", "Page 285")

idea("easy", P, "Which pair of gases is the main cause of **acid rain**?",
     "Oxides of sulphur and nitrogen", ["Oxygen and nitrogen", "Helium and argon", "Methane and hydrogen"], "B", r"""
These oxides dissolve in rain water and form **acids**.

Option Oxygen and nitrogen are the natural gases of the air, and they do not make rain acidic. Option Helium and argon do not react with water. Option Methane and hydrogen do not form acids with water.
""", "Page 284")

idea("easy", A, "Neon is used in advertising signs. What does it do there?",
     "It glows when electricity passes through it", ["It burns with a bright flame", "It reacts with the glass", "It reflects the light of the sun"], "C", r"""
At low pressure, neon gives out a bright red-orange **light** when a high voltage is applied.

Option It burns with a bright flame is wrong because noble gases do not burn. Option It reacts with the glass is wrong because neon does not react with other substances. Option It reflects the light of the sun is wrong because the signs shine at night.
""", "Page 283")

idea("easy", A, "Which method separates the gases of **liquid air** in industry?",
     "Fractional distillation", ["Filtration", "Evaporation to dryness", "Use of a magnet"], "D", r"""
The gases have **different boiling points**, so they boil off one after another as liquid air warms up.

Option Filtration separates a solid from a liquid. Option Evaporation to dryness is used to get a dissolved solid. Option Use of a magnet works for iron and similar metals.
""", "Pages 277 and 298")

# ======================= MEDIUM =======================
calc("medium", A, "200 $\\text{cm}^3$ of air is passed again and again over heated copper until there is no more change. About what volume of gas is **left**? (Take air as 21% oxygen.)",
     r"$158\text{ cm}^3$", [r"$42\text{ cm}^3$", r"$179\text{ cm}^3$", r"$200\text{ cm}^3$"], "A", r"""
The hot copper takes in the oxygen to form copper (II) oxide.

Oxygen $= \dfrac{21}{100} \times 200 = 42\text{ cm}^3$

Gas left $= 200 - 42 = 158\text{ cm}^3$

Option $42\text{ cm}^3$ is the volume of oxygen that is removed. Option $179\text{ cm}^3$ takes 21 away from 200, without finding the percentage. Option $200\text{ cm}^3$ would mean that nothing reacts.
""", Q(200 - F(21, 100) * 200, "cm^3"), [Q(42, "cm^3"), Q(179, "cm^3"), Q(200, "cm^3")])

idea("medium", A, "Which fact shows that air is a **mixture** and not a compound?",
     "Its gases can be separated by physical methods", ["It has no colour or smell", "It is needed for breathing", "It has a fixed formula"], "B", r"""
The parts of a **mixture** keep their own properties and can be separated physically. The gases in air are separated by distilling liquid air.

Option It has no colour or smell is also true of some compounds, such as water vapour. Option It is needed for breathing does not tell us whether it is a mixture. Option It has a fixed formula is wrong because air has no formula and its composition varies a little.
""", "Page 277")

idea("medium", A, "Why is **argon**, and not air, put inside electric light bulbs with a tungsten filament?",
     "It does not react with the hot filament", ["It makes the filament melt faster", "It is a better conductor than tungsten", "It burns to give extra light"], "C", r"""
In air, the oxygen would react with the very hot filament and destroy it. **Argon** is unreactive, so the bulb lasts longer.

Option It makes the filament melt faster would spoil the bulb. Option It is a better conductor than tungsten is wrong because gases are poor conductors. Option It burns to give extra light is wrong because argon does not burn.
""", "Page 283")

idea("medium", A, "A candle flame is **yellow and bright**. What gives out the yellow light?",
     "Hot particles of carbon", ["Burning nitrogen", "Drops of melted wax", "Water vapour"], "D", r"""
There is not enough oxygen in the middle of the flame, so some of the **carbon** in the wax is not burnt at once. The tiny solid particles glow yellow.

Option Burning nitrogen is wrong because nitrogen does not burn in a candle flame. Option Drops of melted wax stay near the wick and do not glow. Option Water vapour is formed in the flame, but it gives out no yellow light.
""", "Pages 279-280")

idea("medium", A, "How is the flame of a **Bunsen burner** made hot and non-luminous?",
     "By opening the air hole", ["By closing the air hole", "By adding wax to the gas", "By cooling the barrel"], "A", r"""
With the air hole **open**, the gas mixes with plenty of oxygen and burns completely. No carbon particles are left to glow.

Option By closing the air hole gives a cooler, yellow and smoky flame. Option By adding wax to the gas would add more carbon and make the flame smoky. Option By cooling the barrel does not bring in more oxygen.
""", "Pages 280-281")

idea("medium", P, "What are **chlorofluorocarbons** (CFCs) known to damage?",
     "The ozone layer", ["Limestone buildings", "The roots of plants", "Iron roofs"], "B", r"""
CFCs rise into the upper air. Ultraviolet light breaks them up into **chlorine atoms**, which destroy ozone.

Option Limestone buildings are damaged by acid rain. Option The roots of plants are harmed by acid soil. Option Iron roofs are damaged by rusting, which acid rain speeds up.
""", "Page 285")

idea("medium", A, "A burning candle is covered with a dry gas jar. Drops of a liquid form on the glass, and they turn blue **cobalt (II) chloride** paper pink. What does this show about candle wax?",
     "It contains hydrogen", ["It contains oxygen only", "It contains nitrogen", "It contains chlorine"], "C", r"""
The liquid is **water**. The hydrogen in the wax joins with oxygen from the air to form it.

Option It contains oxygen only is wrong because oxygen alone can't form water. Option It contains nitrogen is wrong because nitrogen compounds do not give this test. Option It contains chlorine is wrong because the chloride is in the test paper, not in the wax.
""", "Page 279")

idea("medium", P, "Why does burning **coal** often cause more acid rain than burning natural gas?",
     "Coal usually contains sulphur", ["Coal contains no carbon", "Coal burns without oxygen", "Coal gives off ammonia when it burns"], "D", r"""
The **sulphur** burns to form sulphur (IV) oxide, which makes rain acidic:

[[S(s) + O2(g) -> SO2(g)]]

Option Coal contains no carbon is wrong because coal is mostly carbon. Option Coal burns without oxygen is wrong because all ordinary burning needs oxygen. Option Coal gives off ammonia when it burns is wrong because ammonia is an alkaline gas, which would not make rain acidic.
""", "Page 284")

idea("medium", A, "Air that is **dissolved** in water contains about 33% oxygen, but ordinary air contains only 21%. Why?",
     "Oxygen is more soluble in water than nitrogen", ["Water breaks down to give oxygen", "Nitrogen reacts with water", "Fish give out oxygen"], "A", r"""
**More oxygen** than nitrogen dissolves for its share of the air, so the dissolved air is richer in oxygen. This helps fish to breathe.

Option Water breaks down to give oxygen is wrong because water does not break down by itself. Option Nitrogen reacts with water is wrong because it is very unreactive. Option Fish give out oxygen is wrong because they use oxygen up.
""", "Pages 283-285")

idea("medium", P, "Why was **lead** taken out of petrol in most countries?",
     "Lead compounds in exhaust gases are poisonous", ["Lead makes petrol too expensive to carry", "Lead puts out the spark in the engine", "Lead turns into carbon (II) oxide"], "B", r"""
Lead dust from car exhausts is breathed in. It harms the **nervous system**, especially in children.

Option Lead makes petrol too expensive to carry is wrong because only a tiny amount was added. Option Lead puts out the spark in the engine is wrong because it was added to make engines run smoothly. Option Lead turns into carbon (II) oxide is wrong because one element can't change into another in burning.
""", "Page 285")

idea("medium", A, "Iron wool is left in a test tube of **moist air** standing upside down in water. After some days, how has the water level in the tube changed?",
     "It has risen by about one fifth of the length of the tube", ["It has risen to fill the tube", "It has fallen", "It has not changed"], "C", r"""
Rusting uses up the **oxygen**, which is about one fifth of the air. Water rises to take its place.

Option It has risen to fill the tube is wrong because nitrogen, about four fifths of the air, is left. Option It has fallen would mean that a gas was given off. Option It has not changed would mean that no gas was used up.
""", "Pages 278 and 281")

# ======================= HARD =======================
idea("hard", P, "In the upper air, one chlorine atom can destroy **thousands** of ozone molecules. Why?\n\n[[Cl + O3 -> ClO + O2]]\n\n[[ClO + O -> Cl + O2]]",
     "The chlorine atom is formed again in the second step", ["Chlorine atoms split into many smaller atoms", "Each ozone molecule contains thousands of atoms", "The reaction makes more ozone each time"], "D", r"""
The chlorine atom is used in the first step and **given back** in the second, so it can start again. It acts as a catalyst.

Option Chlorine atoms split into many smaller atoms is wrong because atoms do not split in chemical reactions. Option Each ozone molecule contains thousands of atoms is wrong because it has only three. Option The reaction makes more ozone each time is wrong because it turns ozone into oxygen.
""", "Page 285")

calc("hard", P, "A power station burns 500 tonnes of coal that contains **1.6%** sulphur by mass. What mass of sulphur (IV) oxide is formed? (O = 16, S = 32)",
     "16 tonnes", ["8 tonnes", "12 tonnes", "1,000 tonnes"], "A", r"""
Mass of sulphur $= \dfrac{1.6}{100} \times 500 = 8$ tonnes

[[S + O2 -> SO2]]

32 g of sulphur gives 64 g of [[SO2]], so 8 tonnes gives $8 \times \dfrac{64}{32} = 16$ tonnes.

Option 8 tonnes is the mass of the sulphur. Option 12 tonnes adds only one oxygen atom (16) to each sulphur atom. Option 1,000 tonnes takes all the coal to be sulphur.
""", Q(F("1.6") / 100 * 500 * Mr("SO2") / 32, "tonnes"), [Q(8, "tonnes"), Q(12, "tonnes"), Q(1000, "tonnes")])

calc("hard", A, "50 $\\text{cm}^3$ of carbon (II) oxide is mixed with 200 $\\text{cm}^3$ of air (20% oxygen by volume) and sparked. What is the **total** volume of gas afterwards, at the same temperature and pressure?\n\n[[2CO(g) + O2(g) -> 2CO2(g)]]",
     r"$225\text{ cm}^3$", [r"$250\text{ cm}^3$", r"$200\text{ cm}^3$", r"$210\text{ cm}^3$"], "B", r"""
Oxygen in the air $= 40\text{ cm}^3$. Nitrogen $= 160\text{ cm}^3$.

50 $\text{cm}^3$ of [[CO]] uses 25 $\text{cm}^3$ of oxygen and gives 50 $\text{cm}^3$ of [[CO2]].

Gas at the end $= 50 + (40 - 25) + 160 = 225\text{ cm}^3$

Option $250\text{ cm}^3$ is the volume before the reaction. Option $200\text{ cm}^3$ takes 50 $\text{cm}^3$ of oxygen to be used up. Option $210\text{ cm}^3$ forgets the 15 $\text{cm}^3$ of oxygen left over.
""", Q(50 + 15 + 160, "cm^3"), [Q(250, "cm^3"), Q(200, "cm^3"), Q(210, "cm^3")])

idea("hard", A, "Nitrogen prepared from **air** is slightly denser than pure nitrogen made from its compounds. What is the reason?",
     "Nitrogen from the air contains some argon", ["Nitrogen from the air contains some hydrogen", "The atoms in the air are larger", "Nitrogen from compounds is a different element"], "C", r"""
After oxygen, carbon (IV) oxide and water vapour are removed from air, the noble gases are still there. Most of this is **argon**, which is denser than nitrogen (40 against 28). This is how argon was discovered.

Option Nitrogen from the air contains some hydrogen would make it less dense. Option The atoms in the air are larger is wrong because nitrogen atoms are the same everywhere. Option Nitrogen from compounds is a different element is wrong because it is the same element.
""", "Pages 282-283")

idea("hard", P, "A **catalytic converter** in a car's exhaust joins these two gases. What is the benefit?\n\n[[2CO(g) + 2NO(g) -> 2CO2(g) + N2(g)]]",
     "Two poisonous gases are changed into much less harmful ones", ["The car makes no carbon (IV) oxide", "The engine needs no oxygen", "The petrol is made again from the exhaust gases"], "D", r"""
Carbon (II) oxide and nitrogen (II) oxide are both **poisonous**. The products are carbon (IV) oxide and nitrogen, which are already in the air.

Option The car makes no carbon (IV) oxide is wrong because the equation shows it as a product, and it is still a greenhouse gas. Option The engine needs no oxygen is wrong because petrol can't burn without it. Option The petrol is made again from the exhaust gases is wrong because no hydrocarbon is formed.
""", "Pages 284-285; WAEC syllabus")

idea("hard", A, "**Xenon** forms a few compounds with fluorine, but helium forms none. What is the best explanation?",
     "The outer electrons of xenon are further from the nucleus and less tightly held", ["Xenon has only seven outer electrons", "Helium has more electrons than xenon", "Helium atoms are always joined in pairs"], "A", r"""
Xenon has a large atom with many shells. Fluorine attracts electrons very strongly and can use xenon's **loosely held** outer electrons to form bonds.

Option Xenon has only seven outer electrons is wrong because it has eight. Option Helium has more electrons than xenon is wrong because helium has 2 and xenon has 54. Option Helium atoms are always joined in pairs is wrong because helium exists as single atoms.
""", "Pages 186 and 283")

idea("hard", P, "Why is acid rain more harmful to a statue made of **marble** than to one made of **granite**?",
     "Marble is a trioxocarbonate (IV), which reacts with acids", ["Granite is a trioxocarbonate (IV), which neutralises acids", "Marble is a metal, which reacts with acids", "Granite melts in the rain and seals itself"], "B", r"""
Marble is mostly [[CaCO3]]. The acid slowly eats it away:

[[CaCO3(s) + 2H^+(aq) -> Ca^2+(aq) + H2O(l) + CO2(g)]]

Granite is made of silicon compounds, which acid rain hardly affects.

Option Granite is a trioxocarbonate (IV), which neutralises acids is wrong because granite is mostly quartz and other silicates. Option Marble is a metal, which reacts with acids is wrong because marble is a compound. Option Granite melts in the rain and seals itself is wrong because rock melts only at very high temperatures.
""", "Page 284")

paper.write(sys.argv[1])
