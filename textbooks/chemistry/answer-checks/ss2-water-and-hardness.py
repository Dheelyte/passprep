r"""SS2 Water, hardness, treatment and water pollution questions (Essential Chemistry, Chapter 15, pages 258-266).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss2-water-and-hardness.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Water and Solutions")
calc, idea = paper.calc, paper.idea
W, H, T, P = "Composition and properties of water", "Hard and soft water", "Water treatment", "Industry and the Environment / Water and soil pollution"

# ======================= EASY =======================
idea("easy", W, "Which two elements are combined in **water**?",
     "Hydrogen and oxygen", ["Hydrogen and nitrogen", "Oxygen and carbon", "Oxygen and nitrogen"], "A", r"""
Water is an oxide of hydrogen, [[H2O]]. It forms when hydrogen burns in air:

[[2H2(g) + O2(g) -> 2H2O(l)]]

Option Hydrogen and nitrogen are combined in ammonia. Option Oxygen and carbon are combined in the oxides of carbon. Option Oxygen and nitrogen are the main gases in air.
""", "Page 259")

idea("easy", H, "What is **hard water**?",
     "Water that does not easily form a lather with soap", ["Water that has turned to ice", "Water that contains no salts", "Water that has been boiled and cooled"], "B", r"""
Soap forms **scum** with hard water, so a lot of soap is used before a lather appears.

Option Water that has turned to ice is solid water, which has nothing to do with hardness. Option Water that contains no salts is soft. Option Water that has been boiled and cooled is often softer than before.
""", "Page 260")

idea("easy", T, "Why is **chlorine** added to the water in a treatment plant?",
     "To kill germs", ["To remove sand", "To make the water soft", "To give the water a colour"], "C", r"""
Small amounts of chlorine **kill** the bacteria that cause diseases such as cholera and typhoid.

Option To remove sand is done by settling and filtering. Option To make the water soft needs a softener such as washing soda. Option To give the water a colour is not wanted, because drinking water should be colourless.
""", "Pages 259-260")

idea("easy", W, "Which natural water is the **purest**?",
     "Rain water", ["Sea water", "River water", "Well water"], "D", r"""
**Rain** is formed when water vapour condenses in the air, so it contains no salts from the soil.

Option Sea water has the most dissolved salts, about 3.5%. Option River water contains mud, salts and germs. Option Well water contains mineral salts from the ground.
""", "Page 258")

idea("easy", T, "What is added to river water to make the fine particles of mud **clump together** and settle?",
     "Alum", ["Common salt", "Chlorine", "Sugar"], "A", r"""
**Alum** makes the tiny particles stick together. The larger clumps then sink. This is called coagulation.

Option Common salt would only make the water salty. Option Chlorine kills germs. Option Sugar dissolves and does not act on the mud.
""", "Page 259")

idea("easy", H, "Which of these is a simple way to remove **temporary** hardness?",
     "Boiling", ["Filtering through cloth", "Freezing", "Adding common salt"], "B", r"""
Boiling breaks down the dissolved calcium hydrogen trioxocarbonate (IV):

[[Ca(HCO3)2(aq) -> CaCO3(s) + H2O(l) + CO2(g)]]

The calcium leaves the water as a solid.

Option Filtering through cloth can't remove dissolved salts. Option Freezing does not break down the salt. Option Adding common salt does not take out the calcium ions.
""", "Page 261")

idea("easy", P, "Which of these is a cause of **water pollution**?",
     "Pouring sewage into a river", ["Boiling water before drinking it", "Planting trees by a river", "Collecting rain water in a tank"], "C", r"""
**Sewage** contains germs and waste that uses up the oxygen in the river.

Option Boiling water before drinking it kills germs. Option Planting trees by a river helps to hold the soil. Option Collecting rain water in a tank does no harm to the water.
""", "Pages 264-265")

idea("easy", W, "Water is added to blue **cobalt (II) chloride** paper. What colour does it become?",
     "Pink", ["White", "Green", "Black"], "D", r"""
Dry cobalt (II) chloride is blue. With water it forms a **pink** hydrated salt. This is a test for water.

Option White is the colour of anhydrous copper (II) tetraoxosulphate (VI), which water turns blue. Option Green is not formed in this test. Option Black is not formed in this test either.
""", "Page 264")

# ======================= MEDIUM =======================
idea("medium", H, "Which compound causes **temporary** hardness of water?",
     "Calcium hydrogen trioxocarbonate (IV)", ["Calcium tetraoxosulphate (VI)", "Sodium trioxocarbonate (IV)", "Magnesium chloride"], "A", r"""
Calcium hydrogen trioxocarbonate (IV), [[Ca(HCO3)2]], is broken down by **boiling**, so the hardness it causes is temporary.

Option Calcium tetraoxosulphate (VI) causes permanent hardness. Option Sodium trioxocarbonate (IV) is used to **soften** water. Option Magnesium chloride causes permanent hardness.
""", "Pages 260-261")

idea("medium", H, "How does **washing soda** soften hard water?",
     "It removes the calcium ions as an insoluble solid", ["It dissolves the scum", "It turns calcium ions into calcium metal", "It makes the water boil at a lower temperature"], "B", r"""
[[Na2CO3(aq) + CaSO4(aq) -> CaCO3(s) + Na2SO4(aq)]]

The calcium ions leave the solution as solid [[CaCO3]], so they can't react with soap.

Option It dissolves the scum is wrong because it stops scum from forming. Option It turns calcium ions into calcium metal is wrong because the calcium stays combined. Option It makes the water boil at a lower temperature is wrong because no boiling is needed.
""", "Page 261")

idea("medium", H, "In an **ion-exchange** water softener, what happens to the calcium ions in the water?",
     "They are replaced by sodium ions", ["They are replaced by magnesium ions", "They turn into a gas", "They are killed by the resin"], "C", r"""
The resin holds sodium ions. When hard water flows through, the calcium ions stay on the resin and **sodium ions** go into the water. Sodium salts do not cause hardness.

Option They are replaced by magnesium ions is wrong because magnesium ions also make water hard. Option They turn into a gas is wrong because they stay on the resin. Option They are killed by the resin is wrong because ions are not living things.
""", "Pages 261-262")

idea("medium", H, "Which is an **advantage** of hard water?",
     "It supplies calcium for bones and teeth", ["It saves soap", "It keeps kettles clean", "It is best for dyeing cloth"], "D", r"""
The dissolved **calcium** is useful to the body.

Option It saves soap is wrong because hard water wastes soap. Option It keeps kettles clean is wrong because it leaves a hard deposit, called fur, inside them. Option It is best for dyeing cloth is wrong because its salts interfere with the dyes.
""", "Page 262")

idea("medium", T, "In which **order** do these steps take place in a town's water works?",
     "Coagulation, settling, filtration, chlorination", ["Chlorination, filtration, coagulation, settling", "Filtration, chlorination, settling, coagulation", "Settling, chlorination, coagulation, filtration"], "A", r"""
First alum makes the mud clump (**coagulation**), then the clumps sink (**settling**). A sand bed removes what is left (**filtration**), and chlorine kills the germs (**chlorination**).

Option Chlorination, filtration, coagulation, settling filters before the mud has clumped, so the filter would soon block. Option Filtration, chlorination, settling, coagulation has the settling before the clumps form. Option Settling, chlorination, coagulation, filtration adds chlorine to water that is still muddy.
""", "Pages 259-260")

idea("medium", W, "Which metal reacts with **steam** but hardly at all with cold water?",
     "Zinc", ["Sodium", "Copper", "Potassium"], "B", r"""
Hot zinc takes the oxygen from steam:

[[Zn(s) + H2O(g) -> ZnO(s) + H2(g)]]

Option Sodium reacts quickly with cold water. Option Copper does not react with water or steam. Option Potassium reacts violently with cold water.
""", "Page 263")

idea("medium", P, "Fertiliser is washed into a lake, and soon a thick layer of green **algae** covers the water. Later many fish die. What is the main reason?",
     "Decaying algae use up the oxygen in the water", ["The algae eat the fish", "The fertiliser freezes the water", "The algae give out too much oxygen"], "C", r"""
The algae grow fast and then die. Bacteria that break down the dead algae use up the **dissolved oxygen**, so the fish suffocate.

Option The algae eat the fish is wrong because algae make their own food. Option The fertiliser freezes the water is wrong because a little dissolved salt does not make water freeze in warm weather. Option The algae give out too much oxygen is wrong because the oxygen level falls.
""", "Page 265")

idea("medium", P, "Warm water from a power station is let into a river. How does this harm the fish?",
     "Less oxygen dissolves in warm water", ["Warm water is always acidic", "Warm water contains more salt", "Warm water makes the river harder"], "D", r"""
Gases are **less soluble** in warm water than in cold water, so there is less oxygen for the fish. This is called thermal pollution.

Option Warm water is always acidic is wrong because heating does not add an acid. Option Warm water contains more salt is wrong because heating does not add salt. Option Warm water makes the river harder is wrong because hardness comes from calcium and magnesium ions.
""", "Page 266")

idea("medium", W, "Oil spreads on top of water but does not dissolve in it. Common salt dissolves easily. What is the best explanation?",
     "Water molecules are polar, so they attract ions but not oil molecules", ["Water molecules are non-polar, so they attract ions", "Oil molecules are too light to dissolve", "Salt has a lower density than water"], "A", r"""
One side of a water molecule is slightly positive and the other is slightly negative. It is **polar**, so it pulls ions out of a crystal. Oil is non-polar.

Option Water molecules are non-polar, so they attract ions is wrong because non-polar molecules do not attract ions strongly. Option Oil molecules are too light to dissolve is wrong because solubility does not depend on how light the molecules are. Option Salt has a lower density than water is wrong because salt is denser.
""", "Pages 266-267")

idea("medium", H, "In a cave, water drips from the roof and leaves pillars called **stalactites**. What are they made of?",
     "Calcium trioxocarbonate (IV)", ["Calcium tetraoxosulphate (VI)", "Sodium chloride", "Silicon (IV) oxide"], "B", r"""
The water contains dissolved [[Ca(HCO3)2]]. As the drops lose carbon (IV) oxide and water, solid [[CaCO3]] is left:

[[Ca(HCO3)2(aq) -> CaCO3(s) + H2O(l) + CO2(g)]]

Option Calcium tetraoxosulphate (VI) causes permanent hardness and does not form in this way. Option Sodium chloride does not come from temporarily hard water. Option Silicon (IV) oxide is sand, which does not dissolve in water.
""", "Page 261")

idea("medium", P, "Why is **crude oil** on the surface of a river harmful to the living things in it?",
     "It stops oxygen from the air from dissolving in the water", ["It makes the water boil", "It turns the water into an acid", "It sinks and hardens the river bed"], "C", r"""
Oil floats and forms a layer on the water. The layer keeps out **oxygen** and light, and it coats the bodies of animals and plants.

Option It makes the water boil is wrong because oil gives out no heat unless it burns. Option It turns the water into an acid is wrong because crude oil does not dissolve in water. Option It sinks and hardens the river bed is wrong because crude oil is less dense than water.
""", "Page 265")

# ======================= HARD =======================
idea("hard", H, "A sample of water needs 20 $\\text{cm}^3$ of soap solution to form a lather. After boiling, it needs 8 $\\text{cm}^3$. The same volume of **distilled** water needs 1 $\\text{cm}^3$. What kind of hardness does the water have?",
     "Both temporary and permanent", ["Temporary only", "Permanent only", "None, because it is soft"], "D", r"""
Boiling cuts the soap from 20 to 8, so some hardness is **temporary**. But 8 is still more than 1, so some hardness is left that boiling can't remove. That part is **permanent**.

Option Temporary only would need about 1 $\text{cm}^3$ after boiling. Option Permanent only would still need 20 $\text{cm}^3$ after boiling. Option None, because it is soft would need about 1 $\text{cm}^3$ at the start.
""", "Pages 260-261; WAEC practical syllabus")

calc("hard", H, "[[Ca(HCO3)2 -> CaCO3 + H2O + CO2]]\n\n10 $\\text{dm}^3$ of hard water contains 1.62 g of [[Ca(HCO3)2]]. What mass of **fur** ([[CaCO3]]) forms when all of it is boiled? (H = 1, C = 12, O = 16, Ca = 40)",
     "1.0 g", ["1.62 g", "0.1 g", "10 g"], "A", r"""
Molar mass of [[Ca(HCO3)2]] $= 40 + 2(1 + 12 + 48) = 162$ g

Moles $= \dfrac{1.62}{162} = 0.01$

Mass of [[CaCO3]] $= 0.01 \times 100 = 1.0$ g

Option 1.62 g forgets that water and carbon (IV) oxide are lost. Option 0.1 g divides by the 10 $\text{dm}^3$, but the 1.62 g is already for the whole sample. Option 10 g multiplies by 10 for the same reason.
""", Q(F("1.62") / Mr("Ca(HCO3)2") * Mr("CaCO3"), "g"), [Q(F("1.62"), "g"), Q(F("0.1"), "g"), Q(10, "g")])

idea("hard", H, "Why must the amount of **slaked lime** added to temporarily hard water be measured carefully?",
     "Too much of it makes the water hard again", ["Too much of it makes the water boil", "It is an acid and would attack the pipes", "It turns the soap into fat"], "B", r"""
The right amount removes the hardness:

[[Ca(HCO3)2 + Ca(OH)2 -> 2CaCO3 + 2H2O]]

Extra [[Ca(OH)2]] dissolves a little and puts new **calcium ions** into the water.

Option Too much of it makes the water boil is wrong because the reaction gives out very little heat. Option It is an acid and would attack the pipes is wrong because slaked lime is an alkali. Option It turns the soap into fat is wrong because alkalis turn fat into soap.
""", "Page 261")

idea("hard", W, "Water boils at 100 °C, but hydrogen sulphide, [[H2S]], boils at -60 °C, although its molecules are **heavier**. What makes the difference?",
     "Hydrogen bonds between water molecules", ["Ionic bonds between water molecules", "The larger mass of water molecules", "Weaker covalent bonds inside water molecules"], "C", r"""
Water molecules attract one another by **hydrogen bonds**, which are much stronger than the forces between [[H2S]] molecules. More energy is needed to separate them.

Option Ionic bonds between water molecules is wrong because water is covalent. Option The larger mass of water molecules is wrong because 18 is smaller than 34. Option Weaker covalent bonds inside water molecules is wrong because these bonds are strong and do not break when water boils.
""", "Pages 262-263")

idea("hard", P, "The **biochemical oxygen demand** (B.O.D.) of river P is 2 mg/$\\text{dm}^3$ and that of river Q is 60 mg/$\\text{dm}^3$. What does this show?",
     "River Q contains more waste that bacteria break down", ["River Q contains more dissolved oxygen for fish", "River P is more polluted by sewage", "River P contains more bacteria"], "D", r"""
B.O.D. is the amount of oxygen that bacteria need to break down the **organic waste** in the water. A high value means a lot of waste, such as sewage.

Option River Q contains more dissolved oxygen for fish is wrong because the bacteria use the oxygen up. Option River P is more polluted by sewage is wrong because its value is low. Option River P contains more bacteria is wrong because it has little waste for them to feed on.
""", "Page 265")

idea("hard", H, "Three samples of water are shaken with soap. X lathers at once. Y lathers only after boiling. Z does not lather even after boiling. Which one could contain dissolved **[[MgSO4]]**?",
     "Z", ["X", "Y", "Both X and Y"], "A", r"""
[[MgSO4]] causes **permanent** hardness, which boiling can't remove. Only Z behaves like this.

Option X is soft water, so it has almost no magnesium or calcium ions. Option Y has temporary hardness, from [[Ca(HCO3)2]] for example. Option Both X and Y are wrong for the same two reasons.
""", "Pages 260-261")

idea("hard", H, "After an ion-exchange resin has been used for some time, it stops softening water. How can it be made to **work again**?",
     "By running concentrated sodium chloride solution through it", ["By running more hard water through it", "By boiling it with calcium chloride solution", "By washing it with distilled water only"], "B", r"""
The used resin is full of calcium ions. A **high concentration of sodium ions** pushes them off, and the resin is ready again.

Option By running more hard water through it would add even more calcium ions. Option By boiling it with calcium chloride solution would also add calcium ions. Option By washing it with distilled water only is wrong because no sodium ions are there to take the place of the calcium ions.
""", "Page 262")

paper.write(sys.argv[1])
