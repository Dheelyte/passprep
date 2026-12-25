r"""SS1 Matter and separation of mixtures questions (Essential Chemistry, Chapter 2, pages 38-49).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss1-separation-of-mixtures.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Matter and Separation Techniques")
calc, idea = paper.calc, paper.idea
P, C, T, U = "Physical and chemical changes", "Elements, compounds and mixtures", "Separation techniques", "Pure and impure substances"

# ======================= EASY =======================
idea("easy", P, "Which of these is a **chemical** change?",
     "Milk turning sour", ["Ice melting", "Sugar dissolving in tea", "A glass cup breaking"], "A", r"""
When milk turns sour, bacteria turn its sugar into an acid. A **new substance** is formed, and the change can't easily be reversed.

Option Ice melting only changes the state of the water. Option Sugar dissolving in tea gives no new substance, and the sugar can be got back. Option A glass cup breaking changes the shape, but it is still glass.
""", "Pages 39-40")

idea("easy", C, "Which of these is an **element**?",
     "Copper", ["Brass", "Water", "Air"], "B", r"""
An element can't be split into simpler substances by chemical means. **Copper** contains only copper atoms.

Option Brass is a mixture (alloy) of copper and zinc. Option Water is a compound of hydrogen and oxygen. Option Air is a mixture of gases.
""", "Pages 41-42")

idea("easy", T, "Which method is best for getting clear water from **muddy** water?",
     "Filtration", ["Chromatography", "Sublimation", "Magnetic separation"], "C", r"""
Mud does not dissolve in water. The filter paper holds back the solid (the **residue**), and clear water (the **filtrate**) passes through.

Option Chromatography separates small amounts of dissolved substances, such as dyes. Option Sublimation is for solids that change straight to gas when heated. Option Magnetic separation works only when one substance is attracted by a magnet.
""", "Page 43")

idea("easy", T, "Salt makers on the coast want the **salt** in sea water, not the water. Which method is the simplest?",
     "Evaporation", ["Filtration", "Decantation", "Use of a separating funnel"], "D", r"""
In **evaporation**, the water turns to vapour and escapes, and the salt is left behind.

Option Filtration does not work because dissolved salt passes through filter paper. Option Decantation pours a liquid off a solid that has settled, but dissolved salt does not settle. Option Use of a separating funnel is for two liquids that don't mix.
""", "Pages 43-44")

idea("easy", T, "What is the easiest way to separate **iron filings** from dry sand?",
     "Use a magnet", ["Add water and filter", "Heat the mixture", "Use a separating funnel"], "A", r"""
Iron is attracted by a **magnet**, but sand is not.

Option Add water and filter does not help because neither iron nor sand dissolves in water. Option Heat the mixture does not help because neither of them melts or sublimes easily. Option Use a separating funnel is for liquids that don't mix.
""", "Page 48")

idea("easy", T, "Black ink is a mixture of dyes. Which method can **separate** the dyes?",
     "Paper chromatography", ["Filtration", "Evaporation", "Decantation"], "B", r"""
The dyes move up the paper at **different speeds** as the solvent rises, so they separate into spots of different colours.

Option Filtration does not work because all the dyes are dissolved and pass through together. Option Evaporation would leave all the dyes mixed together. Option Decantation is for a solid that has settled at the bottom of a liquid.
""", "Page 47")

idea("easy", T, "Which of these solids **sublimes** when it is heated gently?",
     "Iodine", ["Sodium chloride", "Sugar", "Copper"], "C", r"""
A solid that sublimes changes straight into a gas. **Iodine** gives a purple vapour, which turns back to solid on a cool surface.

Option Sodium chloride melts at about 800 °C and does not sublime. Option Sugar melts and then chars. Option Copper is a metal and melts at about 1,085 °C.
""", "Page 46")

idea("easy", U, "At normal atmospheric pressure, which result shows that a liquid is **pure water**?",
     "It boils at exactly 100 °C", ["It is colourless", "It has no smell", "It freezes at -2 °C"], "D", r"""
A pure substance has a **fixed boiling point**. For water at normal pressure, it is 100 °C.

Option It is colourless is not enough, because salt solution is colourless too. Option It has no smell is also true of sugar solution. Option It freezes at -2 °C shows that something is dissolved in it, because pure water freezes at 0 °C.
""", "Page 48")

# ======================= MEDIUM =======================
idea("medium", T, "Groundnut oil and water have been shaken together and left to stand. Which piece of apparatus is best for separating them?",
     "A separating funnel", ["A filter funnel and paper", "A fractionating column", "An evaporating dish"], "A", r"""
Oil and water **don't mix**, and oil is less dense, so it floats. The water is run off through the tap at the bottom.

Option A filter funnel and paper does not work because both liquids can pass through the paper. Option A fractionating column is for liquids that mix and boil at different temperatures. Option An evaporating dish would lose the water and need a lot of heat.
""", "Page 48")

calc("medium", T, "In a chromatography test, the solvent rose 8 cm above the starting line and a blue dye rose 6 cm. What fraction of the solvent's distance did the dye travel?",
     "0.75", ["1.33", "2", "0.43"], "B", r"""
$\dfrac{\text{distance moved by the dye}}{\text{distance moved by the solvent}} = \dfrac{6}{8} = 0.75$

This number is called the $R_f$ value. It helps to identify the dye.

Option 1.33 is the fraction upside down. A dye can't travel farther than the solvent. Option 2 subtracts the distances. Option 0.43 divides 6 by the total, 14.
""", F(6, 8), [F(8, 6), F(2), F(6, 14)], rounded=True)

idea("medium", T, "A beaker contains **sand** mixed with **common salt**. Which steps give you both of them, dry?",
     "Add water, stir, filter, then dry the sand and evaporate the filtrate", ["Heat the mixture until the salt melts away", "Add water, stir, then evaporate to dryness", "Use a magnet, then filter"], "C", r"""
Salt dissolves in water and sand does not. **Filtering** keeps the sand on the paper. **Evaporating** the filtrate gives the salt.

Option Heat the mixture until the salt melts away is wrong because salt melts only at about 800 °C, and it would still be mixed with the sand. Option Add water, stir, then evaporate to dryness brings back the same mixture. Option Use a magnet, then filter is wrong because neither sand nor salt is magnetic.
""", "Pages 43-44")

idea("medium", T, "A mixture of ethanol (boiling point 78 °C) and water (boiling point 100 °C) is distilled through a **fractionating column**. Which liquid is collected first?",
     "Ethanol, because it has the lower boiling point", ["Water, because it has the higher boiling point", "Water, because it is denser", "Both together, because they mix"], "D", r"""
The liquid with the **lower boiling point** turns to vapour more easily and reaches the top of the column first. That is ethanol.

Option Water, because it has the higher boiling point is wrong because a higher boiling point means that it comes over later. Water vapour condenses in the column and runs back. Option Water, because it is denser is wrong because distillation depends on boiling points, not densities. Option Both together, because they mix is wrong because the column separates them.
""", "Pages 44-45")

idea("medium", C, "Iron filings and sulphur are **mixed**. Another sample is **heated** until they react to form iron (II) sulphide. Which test shows the difference?",
     "A magnet picks out iron from the mixture but not from the compound", ["The mixture is solid but the compound is a gas", "Only the compound contains iron", "The compound can be separated by filtration"], "A", r"""
In a mixture, each substance **keeps its own properties**, so the iron is still magnetic. In iron (II) sulphide, the iron is combined with sulphur and has lost that property.

Option The mixture is solid but the compound is a gas is wrong because both are solids. Option Only the compound contains iron is wrong because both contain iron. Option The compound can be separated by filtration is wrong because a compound can only be split by a chemical change.
""", "Page 42")

idea("medium", U, "How does an **impurity** usually affect the melting point of a solid?",
     "It lowers it and spreads it over a range", ["It raises it", "It does not change it", "It makes the solid melt at exactly 0 °C"], "B", r"""
A pure solid melts sharply at one temperature. An impure solid starts to melt at a **lower** temperature and goes on melting over a **range**.

Option It raises it is what happens to the **boiling** point of a liquid with a solid dissolved in it. Option It does not change it is wrong, and this is why melting points are used to test purity. Option It makes the solid melt at exactly 0 °C is true only of pure ice.
""", "Page 48")

idea("medium", C, "Which of these mixtures is **homogeneous** (the same all through)?",
     "Brass", ["Granite", "Garden soil", "Chalk powder in water"], "C", r"""
A homogeneous mixture has only one phase. **Brass** is a solid solution of zinc in copper, so every part of it is alike.

Option Granite shows crystals of different colours. Option Garden soil contains sand, clay and dead leaves that can be seen. Option Chalk powder in water is a suspension, and the chalk settles at the bottom.
""", "Pages 39-42")

idea("medium", T, r"Why are crystals of [[CuSO4.5H2O]] made by cooling a hot, concentrated solution, and **not** by heating the solution to dryness?",
     "Strong heating would drive off the water of crystallisation", ["The salt does not dissolve in hot water", "The salt would turn into copper metal", "Heating would make the solution freeze"], "D", r"""
The blue crystals contain water. If they are heated strongly, they lose it and turn to a **white powder**:

[[CuSO4.5H2O(s) -> CuSO4(s) + 5H2O(g)]]

Option The salt does not dissolve in hot water is wrong because it dissolves better in hot water. Option The salt would turn into copper metal is wrong because gentle heating does not remove the rest of the salt from the copper. Option Heating would make the solution freeze is wrong because freezing needs cooling.
""", "Pages 45-46")

idea("medium", T, "A mixture of **ammonium chloride** and **sodium chloride** is heated gently in a dish covered with an upside-down funnel. What is left in the dish?",
     "Sodium chloride", ["Ammonium chloride", "Both salts", "Neither salt"], "A", r"""
Ammonium chloride goes straight from solid to gas and turns back to a solid on the cool funnel. **Sodium chloride** does not, so it stays in the dish.

Option Ammonium chloride is the one that collects on the funnel. Option Both salts would mean that nothing had been separated. Option Neither salt is wrong because sodium chloride needs about 800 °C even to melt.
""", "Page 46")

idea("medium", P, "A strip of magnesium burns with a bright flame and leaves a white ash. Which fact best shows that this is a **chemical** change?",
     "The white ash is a new substance", ["The magnesium became hot", "The magnesium is a metal", "The flame gave out light"], "B", r"""
A chemical change always makes a **new substance**. Here it is magnesium oxide:

[[2Mg(s) + O2(g) -> 2MgO(s)]]

Option The magnesium became hot is not enough, because metals also get hot without changing. Option The magnesium is a metal is true before and after a physical change too. Option The flame gave out light is not proof, because a glowing bulb also gives out light with no chemical change.
""", "Page 40")

calc("medium", U, "A 25 g sample of rock salt is dissolved in water and filtered. The dry residue has a mass of 4 g. What is the percentage of **salt** in the sample?",
     r"$84\%$", [r"$16\%$", r"$19\%$", r"$96\%$"], "C", r"""
Mass of salt $= 25 - 4 = 21$ g

Percentage of salt $= \dfrac{21}{25} \times 100 = 84\%$

Option $16\%$ is the percentage of the residue. Option $19\%$ divides the residue by the salt. Option $96\%$ takes 4 away from 100 without finding a percentage.
""", Q(84, "%"), [Q(16, "%"), Q(400 / 21, "%"), Q(96, "%")], rounded=True)

# ======================= HARD =======================
idea("hard", T, "A dry mixture contains **iodine**, **sodium chloride** and **sand**. In which order should these steps be done to separate all three?",
     "Heat gently, add water, filter, evaporate the filtrate", ["Filter, add water, heat gently, evaporate the filtrate", "Evaporate, filter, add water, heat gently", "Heat strongly to dryness, then filter"], "D", r"""
Gentle heat makes the **iodine** sublime. Water then dissolves the **salt**. Filtering keeps back the **sand**, and evaporating the filtrate gives the salt.

Option Filter, add water, heat gently, evaporate the filtrate starts by filtering a dry solid, which does nothing. Option Evaporate, filter, add water, heat gently starts with an evaporation, but there is no liquid yet. Option Heat strongly to dryness, then filter never separates the salt from the sand, because no water is added.
""", "Pages 43-46")

idea("hard", T, "Liquid air is warmed slowly. The boiling points are nitrogen -196 °C, argon -186 °C and oxygen -183 °C. In which order do the gases boil off?",
     "Nitrogen, argon, oxygen", ["Oxygen, argon, nitrogen", "Argon, oxygen, nitrogen", "Oxygen, nitrogen, argon"], "A", r"""
The liquid with the **lowest** boiling point boils off first. With negative temperatures, the biggest number after the minus sign is the coldest, so -196 °C comes first, then -186 °C, then -183 °C.

Option Oxygen, argon, nitrogen reads -183 °C as the lowest temperature. Option Argon, oxygen, nitrogen puts the lowest boiling point last. Option Oxygen, nitrogen, argon starts with the gas that has the highest boiling point.
""", "Page 45")

calc("hard", T, "At 60 °C, 100 g of water can dissolve 110 g of potassium trioxonitrate (V). At 20 °C, it can dissolve only 32 g. A solution that is saturated at 60 °C, with 100 g of water, is cooled to 20 °C. What mass of crystals forms?",
     "78 g", ["32 g", "142 g", "110 g"], "B", r"""
The solution holds 110 g at 60 °C, but only 32 g can stay dissolved at 20 °C. The rest comes out as crystals:

$110 - 32 = 78$ g

Option 32 g is the mass that **stays** in the solution. Option 142 g adds the two masses. Option 110 g would mean that nothing stays dissolved at 20 °C.
""", Q(110 - 32, "g"), [Q(32, "g"), Q(142, "g"), Q(110, "g")])

idea("hard", T, "In paper chromatography, the starting line is drawn in **pencil**, not in ink. Why?",
     "Ink would dissolve in the solvent and spread up the paper", ["Pencil makes the solvent rise faster", "Ink makes the paper waterproof", "Pencil marks move with the solvent"], "C", r"""
Ink is itself a mixture of dyes. It would **dissolve and separate**, and its spots would be confused with those of the sample. Pencil lead is graphite, which does not dissolve.

Option Pencil makes the solvent rise faster is wrong because a pencil line has no effect on the solvent. Option Ink makes the paper waterproof is wrong because the paper still soaks up the solvent. Option Pencil marks move with the solvent is wrong because they stay where they are, and that is why pencil is used.
""", "Page 47")

idea("hard", T, "In distillation, the bulb of the thermometer is placed level with the **side arm** of the flask, not in the boiling liquid. Why?",
     "To measure the temperature of the vapour that is being collected", ["To stop the thermometer from getting wet", "To make the liquid boil at a lower temperature", "To help the vapour to condense in the flask"], "D", r"""
The temperature at the side arm is that of the **vapour going into the condenser**. It tells you which liquid is being collected. The boiling mixture itself can be hotter.

Option To stop the thermometer from getting wet is not the reason, because vapour condenses on it anyway. Option To make the liquid boil at a lower temperature is wrong because a thermometer does not change the boiling point. Option To help the vapour to condense in the flask is wrong because the vapour should condense in the condenser.
""", "Pages 44-45")

idea("hard", U, "A clear, colourless liquid boils at **103 °C** at normal pressure. When it is evaporated completely, a white solid is left. What is the liquid most likely to be?",
     "Water with a solid dissolved in it", ["Pure water", "Pure ethanol", "Water with ethanol dissolved in it"], "A", r"""
A dissolved solid **raises** the boiling point above 100 °C, and it is left behind when the water evaporates. Both facts fit a solution of a solid in water.

Option Pure water boils at 100 °C and leaves nothing. Option Pure ethanol boils at 78 °C. Option Water with ethanol dissolved in it starts to boil below 100 °C and leaves no solid.
""", "Page 48")

idea("hard", C, "When 5.6 g of iron and 3.2 g of sulphur are heated together, 8.8 g of a black solid forms. A magnet attracts none of it. When 6.6 g of iron and 3.2 g of sulphur are used, 1 g of iron is left over. What does this show about the black solid?",
     "It is a compound with a fixed composition", ["It is a mixture of iron and sulphur", "It is a new element", "It is an alloy of iron"], "B", r"""
Iron and sulphur always combine in the **same ratio by mass**, 5.6 to 3.2, and any extra iron is left over. A fixed composition and new properties are the marks of a **compound**.

Option It is a mixture of iron and sulphur is wrong because a mixture can have any composition, and its iron would still be magnetic. Option It is a new element is wrong because it is made from two elements. Option It is an alloy of iron is wrong because alloys are mixtures, and their composition can vary.
""", "Page 42")

paper.write(sys.argv[1])
