r"""SS1 Introduction to chemistry and chemical industries questions (Essential Chemistry, Chapters 1 and 9, pages 32-35 and 167-174).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss1-introduction-and-chemical-industries.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Introduction to Chemistry")
calc, idea = paper.calc, paper.idea
S, I = "Chemistry and the scientific method", "Industry and the Environment / Chemical industries and biotechnology"

# ======================= EASY =======================
idea("easy", S, "A student notices that nails near the sea rust faster. The student suggests that salt speeds up rusting, and plans to test this. What is the suggestion called?",
     "A hypothesis", ["A law", "An observation", "A conclusion"], "A", r"""
A **hypothesis** is a possible explanation that can be tested by experiment.

Option A law comes only after an idea has been tested many times and always holds. Option An observation is what the student saw: nails near the sea rust faster. Option A conclusion comes after the experiment, not before it.
""", "Page 33")

idea("easy", S, "Which branch of chemistry deals mainly with the compounds of **carbon**?",
     "Organic chemistry", ["Physical chemistry", "Inorganic chemistry", "Analytical chemistry"], "B", r"""
**Organic chemistry** is the study of carbon compounds, such as petrol, sugar and plastics.

Option Physical chemistry deals with energy, rates and the laws behind reactions. Option Inorganic chemistry deals with the other elements and their compounds. Option Analytical chemistry finds out what a substance contains, and how much.
""", "Page 32")

idea("easy", I, "What is the main raw material for making **nitrogen** and **oxygen** in industry?",
     "Air", ["Sea water", "Limestone", "Petroleum"], "C", r"""
Air is about 78% nitrogen and 21% oxygen. It is cooled to a liquid, and the two gases are then separated.

Option Sea water is a source of salt and bromine. Option Limestone gives quicklime and carbon (IV) oxide. Option Petroleum gives fuels and petrochemicals.
""", "Page 167")

idea("easy", I, "Which of these is a **heavy** chemical?",
     "Tetraoxosulphate (VI) acid", ["A perfume", "A food colouring", "Aspirin"], "D", r"""
Heavy chemicals are made in very large amounts because many industries need them. **Tetraoxosulphate (VI) acid** is the best-known example.

Option A perfume, Option A food colouring and Option Aspirin are all made in smaller amounts and to a high purity, for special uses. They are not heavy chemicals.
""", "Page 171")

idea("easy", I, "Which two materials are heated together to make **cement**?",
     "Limestone and clay", ["Sand and soda ash", "Fat and sodium hydroxide", "Iron ore and coke"], "A", r"""
Powdered **limestone** and **clay** are heated strongly in a kiln. The product is ground to make cement.

Option Sand and soda ash are used for glass. Option Fat and sodium hydroxide make soap. Option Iron ore and coke are used to make iron.
""", "Page 173")

idea("easy", I, "Bakers add a living thing to dough to make the bread rise. What is it?",
     "Yeast", ["Algae", "A virus", "Moss"], "B", r"""
**Yeast** ferments the sugar in the dough and gives off carbon (IV) oxide. The bubbles of gas make the dough rise.

Option Algae are simple plants that live in water. Option A virus can't ferment sugar. Option Moss is a small green plant and is not used in baking.
""", "WAEC syllabus 14(c)")

idea("easy", S, "Which is the usual order of steps in the **scientific method**?",
     "Observation, hypothesis, experiment, conclusion", ["Conclusion, experiment, hypothesis, observation", "Experiment, conclusion, observation, hypothesis", "Hypothesis, conclusion, experiment, observation"], "C", r"""
First you **observe** something. Then you suggest a reason (**hypothesis**), test it (**experiment**) and decide what the results show (**conclusion**).

Option Conclusion, experiment, hypothesis, observation is the order backwards. Option Experiment, conclusion, observation, hypothesis tests an idea before there is one. Option Hypothesis, conclusion, experiment, observation decides the answer before the test.
""", "Page 33")

idea("easy", I, "Which of these is a **harmful** effect of some chemical industries?",
     "Acid rain", ["Cheaper medicines", "Better crop yields", "More jobs"], "D", r"""
Some factories release sulphur (IV) oxide and oxides of nitrogen. These gases dissolve in rain and make it acidic. **Acid rain** damages plants, fish and buildings.

Option Cheaper medicines, Option Better crop yields and Option More jobs are all benefits of the chemical industry.
""", "Page 34")

# ======================= MEDIUM =======================
idea("medium", S, "What turns a **hypothesis** into a **theory**?",
     "Many experiments that support it", ["One successful experiment", "The approval of a government", "The passing of many years"], "A", r"""
A hypothesis becomes a theory when it has been tested **many times** and the results agree with it.

Option One successful experiment is not enough, because the result could be due to chance. Option The approval of a government has nothing to do with whether an idea is true. Option The passing of many years does not test an idea.
""", "Page 33")

calc("medium", I, "A 50 kg bag of fertiliser is marked **N.P.K. 15-15-15**, so 15% of its mass is nitrogen. What mass of nitrogen does the bag contain?",
     "7.5 kg", ["15 kg", "42.5 kg", "3.3 kg"], "B", r"""
$\dfrac{15}{100} \times 50 = 7.5\text{ kg}$

Option 15 kg takes the percentage as the mass. Option 42.5 kg is the mass of everything else in the bag. Option 3.3 kg divides 50 by 15.
""", Q(F(15, 100) * 50, "kg"), [Q(15, "kg"), Q(50 - 7.5, "kg"), Q(50 / 15, "kg")], rounded=True)

idea("medium", S, "A student wants to know whether sugar dissolves faster in **hot** water. Which plan is a fair test?",
     "Change only the temperature of the water", ["Change the temperature and the amount of sugar", "Use sugar in hot water and salt in cold water", "Stir the hot water but not the cold water"], "C", r"""
In a fair test, only **one** thing is changed. Here that is the temperature. The amounts of sugar and water, and the stirring, stay the same.

Option Change the temperature and the amount of sugar changes two things, so the cause is not clear. Option Use sugar in hot water and salt in cold water compares two different substances. Option Stir the hot water but not the cold water also changes the stirring, which speeds up dissolving.
""", "Page 33")

idea("medium", I, "In which process is **ammonia** made from nitrogen and hydrogen?",
     "The Haber process", ["The Solvay process", "The contact process", "Fractional distillation"], "D", r"""
In the **Haber process**, nitrogen and hydrogen combine over an iron catalyst:

[[N2(g) + 3H2(g) <=> 2NH3(g)]]

Option The Solvay process makes sodium trioxocarbonate (IV). Option The contact process makes tetraoxosulphate (VI) acid. Option Fractional distillation separates liquids. It does not make new substances.
""", "Pages 167-168")

idea("medium", I, "Why does 1 kg of a **fine** chemical usually cost much more than 1 kg of a **heavy** chemical?",
     "It is made in small amounts and must be very pure", ["It has a higher density", "It is always a poison", "It can only be made from gold"], "A", r"""
Fine chemicals, such as medicines and perfumes, are made in **small amounts** and purified with great care. Both of these raise the cost.

Option It has a higher density is wrong because "fine" and "heavy" describe the amount made, not the density. Option It is always a poison is wrong because medicines and food colourings are fine chemicals. Option It can only be made from gold is wrong because many fine chemicals come from petroleum or plants.
""", "Page 171")

idea("medium", I, "Grated cassava is left to **ferment** for a few days before it is fried to make gari. Why is this step important for health?",
     "It removes most of the cyanide compounds", ["It adds iodine to the gari", "It turns the starch into protein", "It removes all the starch"], "B", r"""
Raw cassava contains substances that give **cyanide**, which is a poison. Fermentation breaks them down, and pressing and frying remove most of what is left.

Option It adds iodine to the gari is wrong because fermentation can't make an element. Option It turns the starch into protein is wrong because starch contains no nitrogen, which every protein needs. Option It removes all the starch is wrong because gari is mostly starch.
""", "WAEC syllabus 14(c)")

idea("medium", I, "Concentrated salt solution (brine) is an important raw material. Which three products does its **electrolysis** give?",
     "Sodium hydroxide, hydrogen and chlorine", ["Sodium, oxygen and chlorine", "Sodium hydroxide, oxygen and bromine", "Sodium, hydrogen and nitrogen"], "C", r"""
[[2NaCl(aq) + 2H2O(l) -> 2NaOH(aq) + H2(g) + Cl2(g)]]

The **sodium hydroxide** is used for soap and paper, and the **chlorine** for plastics and for treating water.

Option Sodium, oxygen and chlorine is wrong because sodium metal can't form in water. It would react with the water at once. Option Sodium hydroxide, oxygen and bromine is wrong because salt contains no bromine. Option Sodium, hydrogen and nitrogen is wrong because neither salt nor water contains nitrogen.
""", "Page 169")

idea("medium", I, "Limestone is heated strongly to make quicklime. Which gas is given off?",
     "Carbon (IV) oxide", ["Oxygen", "Hydrogen", "Sulphur (IV) oxide"], "D", r"""
[[CaCO3(s) -> CaO(s) + CO2(g)]]

Limestone is calcium trioxocarbonate (IV). It breaks down to quicklime and **carbon (IV) oxide**.

Option Oxygen is wrong because all the oxygen stays in the two products. Option Hydrogen is wrong because limestone contains no hydrogen. Option Sulphur (IV) oxide is wrong because limestone contains no sulphur.
""", "Pages 168-169")

idea("medium", S, "The results of an experiment do **not** agree with a scientist's hypothesis. What should the scientist do next?",
     "Change the hypothesis and test it again", ["Change the results to fit", "Keep the hypothesis and hide the results", "Call the hypothesis a law"], "A", r"""
If the results do not support an idea, the idea must be **changed** or replaced, and then tested again. This is how science corrects itself.

Option Change the results to fit is dishonest and gives false knowledge. Option Keep the hypothesis and hide the results is also dishonest. Option Call the hypothesis a law is wrong because a law must agree with the results every time.
""", "Page 33")

idea("medium", I, "Many cement factories, such as the one at Obajana in Kogi State, are built close to **limestone** deposits. What is the main reason?",
     "Limestone is heavy and costly to carry far", ["Limestone goes bad quickly", "Cement can only be sold near limestone", "Limestone gives the factory electricity"], "B", r"""
A cement factory uses huge amounts of limestone. Building close to it **cuts the cost of transport**.

Option Limestone goes bad quickly is wrong because it is a rock, and it lasts for millions of years. Option Cement can only be sold near limestone is wrong because cement is sold all over the country. Option Limestone gives the factory electricity is wrong because limestone is not a fuel.
""", "WAEC syllabus 14(a)")

idea("medium", I, "Which group of raw materials is used to make ordinary **glass**?",
     "Sand, sodium trioxocarbonate (IV) and limestone", ["Clay, gypsum and iron ore", "Fats, sodium hydroxide and salt", "Coal, sulphur and air"], "C", r"""
**Sand**, soda ash (sodium trioxocarbonate (IV)) and **limestone** are melted together in a furnace. The melt is shaped and cooled slowly.

Option Clay, gypsum and iron ore are used in the cement industry. Option Fats, sodium hydroxide and salt are used to make soap. Option Coal, sulphur and air contain no silicon, which glass needs.
""", "Page 173")

# ======================= HARD =======================
calc("hard", I, "Heating 100 tonnes of **pure** calcium trioxocarbonate (IV) gives 56 tonnes of quicklime. How much quicklime can be made from 250 tonnes of limestone that is 80% calcium trioxocarbonate (IV)?",
     "112 tonnes", ["140 tonnes", "200 tonnes", "175 tonnes"], "D", r"""
Mass of pure calcium trioxocarbonate (IV) $= \dfrac{80}{100} \times 250 = 200$ tonnes

Mass of quicklime $= \dfrac{56}{100} \times 200 = 112$ tonnes

Option 140 tonnes takes the limestone as pure. Option 200 tonnes stops at the mass of pure calcium trioxocarbonate (IV). Option 175 tonnes divides by 0.8 instead of multiplying.
""", Q(250 * F(8, 10) * Mr("CaO") / Mr("CaCO3"), "tonnes"), [Q(250 * F(56, 100), "tonnes"), Q(200, "tonnes"), Q(250 * F(56, 100) / F(8, 10), "tonnes")])

idea("hard", I, "A student thinks that the gas from fermenting palm wine is **carbon (IV) oxide**. Which test would support this?",
     "The gas turns lime water milky", ["The gas relights a glowing splint", "The gas burns with a pop", "The gas turns damp red litmus paper blue"], "A", r"""
Carbon (IV) oxide forms a white solid with lime water, so the lime water turns **milky**:

[[Ca(OH)2(aq) + CO2(g) -> CaCO3(s) + H2O(l)]]

Option The gas relights a glowing splint is the test for oxygen. Option The gas burns with a pop is the test for hydrogen. Option The gas turns damp red litmus paper blue is a test for ammonia, which is alkaline.
""", "WAEC syllabus 14(c); page 157")

idea("hard", I, "In the **Solvay process**, washing soda is made from brine, limestone and one other substance that is recovered and used again. Which substance is it?",
     "Ammonia", ["Chlorine", "Sulphur", "Nitrogen"], "B", r"""
**Ammonia** is dissolved in the brine so that it can absorb carbon (IV) oxide. At the end it is set free again by slaked lime, so very little is lost.

Option Chlorine stays in the waste product, calcium chloride, as chloride ions. Option Sulphur takes no part in the process. Option Nitrogen is wrong because the gas used is ammonia, a compound of nitrogen and hydrogen, not nitrogen itself.
""", "Pages 168-169")

calc("hard", I, "An iron ore is 60% iron by mass. A plant treats 500 tonnes of the ore each day, but 10% of the iron is lost in the slag. What mass of iron does the plant get each day?",
     "270 tonnes", ["300 tonnes", "330 tonnes", "250 tonnes"], "C", r"""
Iron in the ore $= \dfrac{60}{100} \times 500 = 300$ tonnes

90% of this is recovered: $\dfrac{90}{100} \times 300 = 270$ tonnes

Option 300 tonnes forgets the loss. Option 330 tonnes adds the 10% instead of taking it away. Option 250 tonnes takes 10% from 60% to get 50%, but the loss is 10% **of the iron**, not of the ore.
""", Q(500 * F(6, 10) * F(9, 10), "tonnes"), [Q(300, "tonnes"), Q(330, "tonnes"), Q(500 * F(5, 10), "tonnes")])

idea("hard", S, "Three clean iron nails were left for a week. The nail in **dry air** did not rust. The nail in **boiled water covered with oil** did not rust. The nail in **water open to the air** rusted. What do these results show?",
     "Iron needs both air and water to rust", ["Iron needs only water to rust", "Iron needs only air to rust", "Oil makes iron rust"], "D", r"""
The first nail had air but no water. The second had water but no air, because boiling drives out dissolved air and oil keeps it out. Only the nail with **both** rusted.

Option Iron needs only water to rust is wrong because the nail in boiled water did not rust. Option Iron needs only air to rust is wrong because the nail in dry air did not rust. Option Oil makes iron rust is wrong because the nail under oil stayed clean.
""", "Pages 33-34")

idea("hard", S, "To test a new headache medicine, one group of patients takes the medicine and a similar group takes a tablet with **no medicine** in it. Why is the second group needed?",
     "To show that any change is caused by the medicine", ["To save money on the medicine", "To make the second group feel better faster", "To increase the number of side effects"], "A", r"""
Some headaches go away by themselves. The second group is a **control**. If the first group does better than the control, the medicine must be the cause.

Option To save money on the medicine is not the purpose of the test. Option To make the second group feel better faster is wrong because their tablet has no medicine in it. Option To increase the number of side effects would harm the patients and is never the aim.
""", "Page 33")

idea("hard", I, "A power station passes its waste gases through wet **limestone** to remove sulphur (IV) oxide. Why does this work?",
     "The gas is acidic and reacts with the limestone, which is basic", ["Limestone filters out the gas like a sieve", "Limestone turns the gas into oxygen", "The gas is alkaline and reacts with the limestone, which is acidic"], "B", r"""
Sulphur (IV) oxide is an **acidic** oxide. Limestone, calcium trioxocarbonate (IV), neutralises it:

[[CaCO3(s) + SO2(g) -> CaSO3(s) + CO2(g)]]

Option Limestone filters out the gas like a sieve is wrong because gas molecules are far too small to be sieved out. Option Limestone turns the gas into oxygen is wrong because the sulphur can't disappear. Option The gas is alkaline and reacts with the limestone, which is acidic has the two the wrong way round.
""", "Pages 34 and 170; WAEC syllabus 14(b)")

paper.write(sys.argv[1])
