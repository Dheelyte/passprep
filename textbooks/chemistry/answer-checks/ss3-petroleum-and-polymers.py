r"""SS3 Petroleum and polymers questions (Essential Chemistry, Chapter 28, pages 478-484; WAEC syllabus for polymers).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss3-petroleum-and-polymers.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Hydrocarbons and Petroleum")
calc, idea = paper.calc, paper.idea
P, S = "Petroleum and natural gas", "Biochemistry and Polymers / Synthetic polymers and plastics"
PW = "WAEC syllabus (synthetic polymers)"

# ======================= EASY =======================
idea("easy", P, "What was **crude oil** formed from?",
     "The remains of tiny sea plants and animals", ["Melted rocks", "Rain water and salt", "Burnt wood"], "A", r"""
They were buried under mud and sand for **millions of years**. Heat and pressure, with little oxygen, changed them into oil and gas.

Option Melted rocks form igneous rocks when they cool. Option Rain water and salt contain no carbon. Option Burnt wood leaves charcoal and ash.
""", "Page 479")

idea("easy", P, "Which fraction of crude oil is used as fuel for **jet engines** and lamps?",
     "Kerosene", ["Bitumen", "Lubricating oil", "Paraffin wax"], "B", r"""
**Kerosene** burns well in lamps, stoves and jet engines.

Option Bitumen is used on roads and roofs. Option Lubricating oil is used to reduce friction in machines. Option Paraffin wax is a solid used for candles and polish.
""", "Pages 480-482")

idea("easy", S, "What are the small molecules that join together to make a **polymer** called?",
     "Monomers", ["Isomers", "Isotopes", "Ions"], "C", r"""
Many **monomers** join in a long chain. For example, ethene is the monomer of poly(ethene).

Option Isomers have the same molecular formula and different structures. Option Isotopes are atoms of one element with different numbers of neutrons. Option Ions are charged particles.
""", PW)

idea("easy", S, "Which polymer is used to coat **non-stick** frying pans?",
     "Poly(tetrafluoroethene)", ["Poly(ethene)", "Nylon", "Poly(phenylethene)"], "D", r"""
**Poly(tetrafluoroethene)**, or Teflon, is slippery, does not react easily and can stand high temperatures.

Option Poly(ethene) would melt in a hot pan. Option Nylon is used for ropes, nets and clothes. Option Poly(phenylethene), or polystyrene, is used for packaging and melts easily.
""", PW)

idea("easy", P, "Which of these Nigerian cities has an oil **refinery**?",
     "Port Harcourt", ["Jos", "Ilorin", "Enugu"], "A", r"""
There are refineries in **Port Harcourt**, Warri and Kaduna, and a newer one in Lagos.

Option Jos is known for tin. Option Ilorin has no oil refinery. Option Enugu is known for coal.
""", "Page 478")

idea("easy", P, "Which gases are in the cylinders sold as **cooking gas**?",
     "Propane and butane", ["Oxygen and nitrogen", "Hydrogen and helium", "Ethyne and chlorine"], "B", r"""
Propane and butane turn into **liquids** under pressure, so a lot of fuel fits in a cylinder. This is liquefied petroleum gas (L.P.G.).

Option Oxygen and nitrogen are the main gases in air and are not fuels. Option Hydrogen and helium are not used for cooking, and helium does not burn. Option Ethyne and chlorine react dangerously together.
""", "Page 480")

idea("easy", S, "What is the name for plastics that **soften when heated** and can be shaped again?",
     "Thermoplastics", ["Thermosetting plastics", "Catalysts", "Alloys"], "C", r"""
**Thermoplastics**, such as poly(ethene), can be melted and moulded many times.

Option Thermosetting plastics stay hard when heated and can't be shaped again. Option Catalysts change the rate of a reaction. Option Alloys are mixtures that contain metals.
""", PW)

idea("easy", P, "Which fraction is the usual fuel for **lorries** and large generators?",
     "Diesel oil", ["Petroleum gas", "Bitumen", "Paraffin wax"], "D", r"""
**Diesel oil** has bigger molecules than petrol and is burnt in diesel engines.

Option Petroleum gas is used for cooking and heating. Option Bitumen is used on roads. Option Paraffin wax is used for candles and polish.
""", "Pages 480-482")

# ======================= MEDIUM =======================
idea("medium", P, "In a fractionating tower, different fractions are collected at different **heights**. Which property causes this?",
     "They condense at different temperatures", ["They have different colours", "They react with the trays differently", "They dissolve in water by different amounts"], "A", r"""
The tower is hot at the bottom and cooler at the top. Each vapour rises until it is cool enough to **condense**, so fractions with low boiling points leave near the top.

Option They have different colours does not separate them. Option They react with the trays differently is wrong because no chemical reaction takes place. Option They dissolve in water by different amounts is wrong because hydrocarbons hardly dissolve in water.
""", "Page 480")

idea("medium", P, "What does **reforming** do in an oil refinery?",
     "It changes straight-chain molecules into branched or ring molecules", ["It changes small molecules back into crude oil", "It removes all the carbon from petrol", "It mixes petrol with water"], "B", r"""
Branched and ring molecules burn more **smoothly** in an engine, so reforming raises the octane number of petrol.

Option It changes small molecules back into crude oil is not done in a refinery. Option It removes all the carbon from petrol is not possible, because petrol is made of hydrocarbons. Option It mixes petrol with water is wrong because the two do not mix.
""", "Page 483")

idea("medium", S, "Nylon is made by **condensation** polymerisation. What is formed as well as the polymer?",
     "Small molecules, such as water", ["Only oxygen gas", "A metal", "Nothing else"], "C", r"""
In **condensation** polymerisation, a small molecule such as water or hydrogen chloride is lost each time two monomers join.

Option Only oxygen gas is not given off in this reaction. Option A metal can't form, because the monomers contain none. Option Nothing else is formed in **addition** polymerisation.
""", PW)

idea("medium", S, "Which monomer is used to make **P.V.C.**, poly(chloroethene)?",
     r"$\mathrm{CH_2{=}CHCl}$", [r"$\mathrm{CH_2{=}CH_2}$", r"$\mathrm{CF_2{=}CF_2}$", r"$\mathrm{CH_3CH_2Cl}$"], "D", r"""
The monomer is **chloroethene**. Its double bond opens so that the molecules can join.

Option $\mathrm{CH_2{=}CH_2}$ is ethene, which gives poly(ethene). Option $\mathrm{CF_2{=}CF_2}$ gives poly(tetrafluoroethene). Option $\mathrm{CH_3CH_2Cl}$ has no double bond, so it can't take part in addition polymerisation.
""", PW)

idea("medium", P, "Nigerian crude oil contains very little **sulphur**. Why is this an advantage?",
     "Its fuels give off less sulphur (IV) oxide when they burn", ["Its fuels do not contain carbon", "It needs no refining", "It is denser than water"], "A", r"""
Sulphur compounds burn to give **sulphur (IV) oxide**, which causes acid rain and corrodes engines. Removing them also costs money.

Option Its fuels do not contain carbon is wrong because all crude oil is made of hydrocarbons. Option It needs no refining is wrong because its fractions must still be separated. Option It is denser than water is wrong, because oil floats on water.
""", "Page 479")

idea("medium", S, "Bakelite, used for plugs and pan handles, does **not** soften when it is heated. Why?",
     "Strong covalent bonds link its chains together", ["Its chains are held by weak forces only", "It is made of ions", "It is a mixture of metals"], "B", r"""
The **cross-links** between the chains hold them in place. It is a thermosetting plastic.

Option Its chains are held by weak forces only describes a thermoplastic, which softens easily. Option It is made of ions is wrong because it is a covalent substance. Option It is a mixture of metals describes an alloy.
""", PW)

idea("medium", P, "How do the fractions of crude oil change as the number of **carbon atoms** in the molecules rises?",
     "They get thicker and harder to light", ["They get runnier and easier to light", "They boil at lower temperatures", "They get paler in colour"], "C", r"""
Bigger molecules attract each other more strongly. The fractions become more **viscous**, darker, less volatile and harder to burn.

Option They get runnier and easier to light is true as the number of carbon atoms falls. Option They boil at lower temperatures is the opposite of what happens. Option They get paler in colour is wrong because the heavy fractions are darker.
""", "Page 481")

idea("medium", S, "Why do poly(ethene) bags stay in the soil for **many years**?",
     "Bacteria can't break them down", ["They dissolve very slowly in rain water", "They react with the soil", "They are too heavy to move"], "D", r"""
Most plastics are **non-biodegradable**, so they block drains and harm animals. This is why reusing and recycling them is important.

Option They dissolve very slowly in rain water is wrong because they do not dissolve in water. Option They react with the soil is wrong because poly(ethene) is unreactive. Option They are too heavy to move is wrong because the bags are very light.
""", PW)

idea("medium", P, "Cracking gives petrol and also some smaller molecules. Which of these is an important raw material for **plastics**?",
     "Ethene", ["Methane", "Bitumen", "Sulphur"], "A", r"""
**Ethene** has a double bond, so its molecules can join together to make polymers.

Option Methane has no double bond, so it can't polymerise. Option Bitumen is what is left after fractional distillation, not a product of cracking. Option Sulphur is an impurity in crude oil.
""", "Page 483")

idea("medium", S, "**Natural rubber** is a polymer. Which monomer is it made from?",
     "2-methylbuta-1,3-diene", ["Ethene", "Chloroethene", "Glucose"], "B", r"""
The common name of **2-methylbuta-1,3-diene** is isoprene. The rubber tree joins many of these molecules in its latex.

Option Ethene is the monomer of poly(ethene). Option Chloroethene is the monomer of P.V.C. Option Glucose is the monomer of starch and cellulose.
""", PW)

idea("medium", P, "In oil fields, natural gas is often **flared** (burnt in the open). Why is this a problem?",
     "It wastes a fuel and adds carbon (IV) oxide to the air", ["It cools the area around it", "It fills the air with pure oxygen", "It turns crude oil into water"], "C", r"""
The gas could be used for cooking, electricity or making chemicals. Burning it gives **carbon (IV) oxide**, a greenhouse gas, and other pollutants.

Option It cools the area around it is wrong because burning gives out heat. Option It fills the air with pure oxygen is wrong because burning uses up oxygen. Option It turns crude oil into water is not possible.
""", "WAEC syllabus, 14.0 (chemistry and the environment)")

# ======================= HARD =======================
calc("hard", S, "A sample of **poly(ethene)** has a relative molecular mass of 56,000. About how many ethene molecules joined to make one polymer molecule? (H = 1, C = 12)",
     "2,000", ["4,000", "1,000", "28"], "D", r"""
Relative molecular mass of ethene $= (2 \times 12) + (4 \times 1) = 28$

$\dfrac{56{,}000}{28} = 2{,}000$

Option 4,000 divides by 14, the mass of one $\mathrm{CH_2}$ group. Option 1,000 divides by 56, the mass of two ethene molecules. Option 28 is the relative molecular mass of ethene.
""", 56000 / Mr("C2H4"), [56000 / Mr("CH2"), 56000 / (2 * Mr("C2H4")), Mr("C2H4")])

calc("hard", P, "2,2,4-trimethylpentane has an octane number of 100, and heptane has an octane number of 0. A test fuel is made from 60 $\\text{cm}^3$ of 2,2,4-trimethylpentane and 15 $\\text{cm}^3$ of heptane. What is its **octane number**?",
     "80", ["60", "75", "20"], "A", r"""
The octane number is the **percentage** of 2,2,4-trimethylpentane in the mixture:

$\dfrac{60}{60 + 15} \times 100 = 80$

Option 60 uses the volume without changing it to a percentage. Option 75 is the total volume. Option 20 is the percentage of heptane.
""", F(60, 75) * 100, [60, 60 + 15, F(15, 75) * 100])

idea("hard", P, "Three samples come from crude oil. X boils at 40–100 °C, Y boils at 250–350 °C and Z boils above 400 °C. Which statement is **correct**?",
     "X has the smallest molecules and lights most easily", ["Z has the smallest molecules and flows most easily", "Y evaporates more easily than X", "Z burns with the cleanest flame"], "B", r"""
A **low boiling point** goes with small molecules, a runny liquid, easy lighting and a clean flame.

Option Z has the smallest molecules and flows most easily is wrong because Z has the highest boiling point. Option Y evaporates more easily than X is wrong because Y has the higher boiling point. Option Z burns with the cleanest flame is wrong because heavy fractions burn with a sooty flame.
""", "Page 481")

idea("hard", S, "Which pair of substances could join by **condensation** polymerisation?",
     "Hexane-1,6-diamine and hexanedioic acid", ["Ethene and propene", "Chloroethene and phenylethene", "Ethane and butane"], "C", r"""
The $\mathrm{-NH_2}$ groups react with the $\mathrm{-COOH}$ groups and lose water. Each molecule has **two** such groups, so a long chain of **nylon** forms.

Option Ethene and propene join by addition, because they have double bonds. Option Chloroethene and phenylethene also join by addition. Option Ethane and butane are saturated and have no groups that can react in this way.
""", PW)

calc("hard", P, "How many moles of **oxygen** are needed to burn 1 mole of octane, [[C8H18]], completely to carbon (IV) oxide and water?",
     "12.5 mol", ["25 mol", "8 mol", "17 mol"], "D", r"""
8 moles of $\mathrm{CO_2}$ need 8 moles of $\mathrm{O_2}$. 9 moles of $\mathrm{H_2O}$ need 4.5 moles of $\mathrm{O_2}$.

$8 + 4.5 = 12.5$ mol

[[2C8H18 + 25O2 -> 16CO2 + 18H2O]]

Option 25 mol is for 2 moles of octane. Option 8 mol counts only the oxygen in the carbon (IV) oxide. Option 17 mol uses 9 moles of oxygen for the water instead of 4.5.
""", Q(8 + F(18, 4), "mol"), [Q(2 * (8 + F(18, 4)), "mol"), Q(8, "mol"), Q(8 + F(18, 2), "mol")])

idea("hard", S, "Why is it **more** dangerous to burn waste P.V.C. than waste poly(ethene)?",
     "P.V.C. also gives off hydrogen chloride gas", ["P.V.C. contains no carbon", "Poly(ethene) does not burn", "P.V.C. gives off pure oxygen"], "A", r"""
P.V.C. contains **chlorine**, so burning it gives choking, acidic hydrogen chloride. Poly(ethene) contains only carbon and hydrogen.

Option P.V.C. contains no carbon is wrong because its chain is made of carbon atoms. Option Poly(ethene) does not burn is wrong because it burns like a hydrocarbon. Option P.V.C. gives off pure oxygen is wrong because burning uses oxygen.
""", PW)

idea("hard", P, "Why is **catalytic** cracking used more for making petrol than thermal cracking?",
     "It works at a lower temperature and gives more branched molecules", ["It needs a much higher temperature", "It gives only bitumen", "It joins small molecules into bigger ones"], "B", r"""
The catalyst lowers the energy needed, so less fuel is used. The petrol has a **higher octane number** because it has more branched molecules.

Option It needs a much higher temperature describes thermal cracking. Option It gives only bitumen is wrong because cracking gives small molecules. Option It joins small molecules into bigger ones describes polymerisation.
""", "Pages 482-483")

paper.write(sys.argv[1])
