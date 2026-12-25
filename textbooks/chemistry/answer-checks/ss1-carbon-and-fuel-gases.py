r"""SS1 Allotropes of carbon, coal and fuel gases questions (Essential Chemistry, Chapter 8, pages 146-154).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss1-carbon-and-fuel-gases.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Carbon and Its Compounds")
calc, idea = paper.calc, paper.idea
A, C = "Allotropes of carbon", "Coal, coke and fuel gases"
cc, dm = lambda v: Q(v, "cm^3"), lambda v: Q(v, "dm^3")

# ======================= EASY =======================
idea("easy", A, "Which form of carbon is hard enough to **cut glass**?",
     "Diamond", ["Graphite", "Soot", "Charcoal"], "A", r"""
**Diamond** is the hardest natural substance, so it is used in glass cutters and drills.

Option Graphite is soft and slippery. Option Soot is a fine black powder. Option Charcoal is light and breaks easily.
""", "Page 147")

idea("easy", A, "Diamond and graphite are both pure carbon in the solid state. What are they called?",
     "Allotropes", ["Isotopes", "Alloys", "Compounds"], "B", r"""
**Allotropes** are different forms of the same element in the same physical state. Their atoms are arranged differently.

Option Isotopes are atoms of one element with different numbers of neutrons. Option Alloys are mixtures of a metal with other elements. Option Compounds contain two or more elements joined together, but these contain only carbon.
""", "Page 147")

idea("easy", A, "Which of these solids lets an electric current pass through it **easily**?",
     "Graphite", ["Diamond", "Candle wax", "Sulphur"], "C", r"""
**Graphite** has electrons that are free to move, so it is used for electrodes.

Option Diamond has no free electrons. Option Candle wax is a covalent substance made of molecules. Option Sulphur is a non-metal that does not conduct.
""", "Page 148")

idea("easy", A, "What is the 'lead' in a pencil made of?",
     "Graphite and clay", ["Lead metal and clay", "Coal and wax", "Charcoal and sand"], "D", r"""
Pencil 'lead' is a mixture of **graphite** and **clay**. More clay makes the pencil harder.

Option Lead metal and clay is a common mistake that comes from the name. There is no lead in a pencil. Option Coal and wax is wrong because coal is used as a fuel. Option Charcoal and sand would be too rough and would break.
""", "Page 148")

idea("easy", C, "Coal is heated strongly **without air** to give coke, coal tar and coal gas. What is this process called?",
     "Destructive distillation", ["Combustion", "Fractional distillation", "Fermentation"], "A", r"""
In **destructive distillation**, heat breaks the coal down into new substances. There is no air, so the coal does not burn.

Option Combustion is burning, which needs air. Option Fractional distillation separates liquids that boil at different temperatures. Option Fermentation is the breaking down of sugar by yeast.
""", "Page 150")

idea("easy", C, "Which Nigerian city is well known for its **coal** mines?",
     "Enugu", ["Kano", "Warri", "Jos"], "B", r"""
Coal was found near **Enugu** in 1909, and the city is often called the Coal City.

Option Kano is known for groundnuts and leather. Option Warri is known for petroleum. Option Jos is known for tin.
""", "WAEC syllabus 12(c)")

idea("easy", C, "Which solid fuel is left behind after the destructive distillation of coal?",
     "Coke", ["Coal tar", "Peat", "Soda ash"], "C", r"""
**Coke** is nearly pure carbon. It burns with little smoke and is used to extract iron.

Option Coal tar is a thick black liquid. Option Peat is the first stage in the forming of coal, not a product of heating it. Option Soda ash is sodium trioxocarbonate (IV).
""", "Pages 150-151")

idea("easy", C, "Which two gases make up **water gas**?",
     "Carbon (II) oxide and hydrogen", ["Carbon (II) oxide and nitrogen", "Carbon (IV) oxide and hydrogen", "Oxygen and hydrogen"], "D", r"""
Water gas is made by passing steam over white-hot coke:

[[C(s) + H2O(g) -> CO(g) + H2(g)]]

Option Carbon (II) oxide and nitrogen is producer gas. Option Carbon (IV) oxide and hydrogen is wrong because the carbon is only oxidised to carbon (II) oxide. Option Oxygen and hydrogen is wrong because the oxygen of the steam combines with the carbon.
""", "Pages 152-153")

# ======================= MEDIUM =======================
idea("medium", A, "Why can **graphite** be used as a lubricant in machines?",
     "Its layers slide easily over each other", ["Its atoms are held only by weak forces", "It melts into an oil when it is warm", "It is made of small round molecules"], "A", r"""
Graphite is made of flat layers of carbon atoms. The forces **between** the layers are weak, so the layers slide.

Option Its atoms are held only by weak forces is wrong because the bonds **inside** each layer are strong covalent bonds. Option It melts into an oil when it is warm is wrong because graphite has a very high melting point. Option It is made of small round molecules is wrong because its layers are giant sheets.
""", "Pages 147-148")

idea("medium", A, "What makes **diamond** so hard?",
     "Each atom is joined to four others by strong covalent bonds", ["Its atoms are held together by free electrons", "It is made of positive and negative ions", "Its molecules are held together by hydrogen bonds"], "B", r"""
The strong bonds run in all directions through the whole crystal, so it is one **giant structure** with no weak places.

Option Its atoms are held together by free electrons describes a metal. Option It is made of positive and negative ions describes an ionic solid. Option Its molecules are held together by hydrogen bonds is wrong because diamond has no separate molecules and no hydrogen.
""", "Page 147")

calc("medium", A, "How many of its four outer electrons does each carbon atom in **graphite** use to bond with other atoms in its layer?",
     "3", ["4", "2", "1"], "C", r"""
Each atom in a layer is joined to **three** others. The fourth electron is free to move, and this is why graphite conducts electricity.

Option 4 is the number used in diamond. Option 2 is fewer than the three neighbours that each atom has. Option 1 is the number of electrons left **free**.
""", F(4 - 1), [F(4), F(2), F(1)])

idea("medium", C, "Which list shows the types of coal in order of **increasing** carbon content?",
     "Peat, lignite, bituminous, anthracite", ["Anthracite, bituminous, lignite, peat", "Lignite, peat, anthracite, bituminous", "Peat, bituminous, lignite, anthracite"], "D", r"""
The longer plant remains are buried under heat and pressure, the more carbon the coal has. Peat is the youngest and **anthracite** the oldest and purest.

Option Anthracite, bituminous, lignite, peat is the order backwards. Option Lignite, peat, anthracite, bituminous has both pairs the wrong way round. Option Peat, bituminous, lignite, anthracite puts bituminous coal before lignite, or brown coal.
""", "Page 150")

idea("medium", C, "Why does **producer gas** give less heat than the same volume of water gas?",
     "Most of it is nitrogen, which does not burn", ["It contains no carbon (II) oxide", "It contains too much hydrogen", "It is always cold when it is made"], "A", r"""
Producer gas is made by blowing air over hot coke. About two-thirds of it is **nitrogen** from the air, which does not burn. Both gases in water gas burn.

Option It contains no carbon (II) oxide is wrong because about a third of it is this gas. Option It contains too much hydrogen is wrong because hydrogen is a good fuel, and it is found in water gas. Option It is always cold when it is made is wrong because it leaves the furnace very hot.
""", "Pages 152-153")

idea("medium", A, "Gas masks contain **wood charcoal**. What does the charcoal do?",
     "It holds harmful gases on its surface", ["It turns harmful gases into oxygen", "It burns the harmful gases", "It cools the air until the gases freeze"], "B", r"""
Charcoal is full of tiny holes, so it has a very large surface. Many gases stick to it. This is called **adsorption**.

Option It turns harmful gases into oxygen is wrong because the gases are only held, not changed. Option It burns the harmful gases is wrong because nothing in the mask is lit. Option It cools the air until the gases freeze is wrong because the charcoal stays at the temperature of the air.
""", "Pages 148-149")

idea("medium", C, "When steam is passed over white-hot coke to make water gas, the steam must be **stopped** from time to time and air blown in. Why?",
     "The reaction with steam cools the coke", ["The steam makes the coke too hot", "The steam turns into ice", "Air is needed to supply the hydrogen"], "C", r"""
The reaction of coke with steam is **endothermic** (it takes in heat), so the coke cools and the reaction slows down. Blowing air makes some coke burn, which heats the rest again.

Option The steam makes the coke too hot is wrong because the reaction takes in heat. Option The steam turns into ice is wrong because the furnace is at about 1,000 °C. Option Air is needed to supply the hydrogen is wrong because the hydrogen comes from the steam.
""", "Page 153")

idea("medium", A, "How can it be shown that diamond and graphite are both pure **carbon**?",
     "Equal masses of them burn to give equal masses of carbon (IV) oxide only", ["Both of them leave a black mark on paper", "Both of them conduct electricity", "Both of them have the same density"], "D", r"""
If 1 g of each is burnt completely in oxygen, each gives the **same mass** of [[CO2]] and nothing else. So each contains only carbon.

Option Both of them leave a black mark on paper is wrong because only graphite does. Option Both of them conduct electricity is wrong because only graphite does. Option Both of them have the same density is wrong because diamond is denser, about 3.5 compared with 2.3 $\text{g/cm}^3$.
""", "Pages 147-148")

calc("medium", A, "What mass of carbon (IV) oxide is formed when 6 g of graphite burns completely? (C = 12, O = 16)\n\n[[C(s) + O2(g) -> CO2(g)]]",
     "22 g", ["44 g", "16 g", "11 g"], "A", r"""
12 g of carbon gives 44 g of [[CO2]], so 6 g gives

$\dfrac{6}{12} \times 44 = 22$ g

Option 44 g is the mass from 12 g of carbon. Option 16 g is the mass of oxygen used. Option 11 g halves the mass twice.
""", Q(F(6, 12) * 44, "g"), [Q(44, "g"), Q(16, "g"), Q(11, "g")])

idea("medium", A, "Concentrated tetraoxosulphate (VI) acid turns white sugar into a black solid. What does the acid do to the sugar?",
     "It removes hydrogen and oxygen from it as water", ["It adds carbon to it", "It neutralises it", "It dissolves it without changing it"], "B", r"""
The acid is a strong **dehydrating agent**. It takes the elements of water out of the sugar and leaves carbon, called sugar charcoal:

[[C12H22O11(s) -> 12C(s) + 11H2O(l)]]

Option It adds carbon to it is wrong because the acid contains no carbon. Option It neutralises it is wrong because sugar is not a base. Option It dissolves it without changing it is wrong because a new black substance is formed.
""", "Page 150")

idea("medium", A, "Carbon forms millions of compounds, far more than most other elements. What is the main reason?",
     "Its atoms can join to each other in long chains and rings", ["Its atoms easily form ions with a charge of 4+", "It is the most common element on Earth", "It reacts with every metal at room temperature"], "C", r"""
Carbon atoms form strong covalent bonds with **each other**, in chains, branches and rings of almost any length. This property is called catenation.

Option Its atoms easily form ions with a charge of 4+ is wrong because carbon shares its electrons instead. Option It is the most common element on Earth is wrong because oxygen and silicon are far more common in the crust. Option It reacts with every metal at room temperature is wrong because carbon is not very reactive.
""", "Page 146")

# ======================= HARD =======================
calc("hard", C, "A sample of coal is 80% carbon by mass. What volume of carbon (IV) oxide, measured at s.t.p., is formed when 1.5 kg of it burns completely? (C = 12; molar volume at s.t.p. = 22.4 $\\text{dm}^3$)",
     r"$2240\text{ dm}^3$", [r"$2800\text{ dm}^3$", r"$1120\text{ dm}^3$", r"$560\text{ dm}^3$"], "D", r"""
Mass of carbon $= \dfrac{80}{100} \times 1500 = 1200$ g, so moles of carbon $= \dfrac{1200}{12} = 100$

Each mole of carbon gives 1 mole of [[CO2]]: $100 \times 22.4 = 2240\text{ dm}^3$

Option $2800\text{ dm}^3$ takes the coal as pure carbon. Option $1120\text{ dm}^3$ divides by 24 instead of 12. Option $560\text{ dm}^3$ uses only the 20% that is **not** carbon.
""", dm(1500 * F(8, 10) / 12 * F("22.4")), [dm(1500 * F("22.4") / 12), dm(1200 * F("22.4") / 24), dm(300 * F("22.4") / 12)])

calc("hard", C, "Water gas contains equal volumes of carbon (II) oxide and hydrogen. What volume of oxygen is needed to burn 100 $\\text{cm}^3$ of water gas completely? All volumes are measured at the same temperature and pressure.\n\n[[2CO(g) + O2(g) -> 2CO2(g)]]\n\n[[2H2(g) + O2(g) -> 2H2O(g)]]",
     r"$50\text{ cm}^3$", [r"$25\text{ cm}^3$", r"$100\text{ cm}^3$", r"$200\text{ cm}^3$"], "A", r"""
The mixture has 50 $\text{cm}^3$ of each gas. Each gas needs **half** its own volume of oxygen:

$25 + 25 = 50\text{ cm}^3$

Option $25\text{ cm}^3$ is enough for only one of the two gases. Option $100\text{ cm}^3$ uses a ratio of 1 : 1. Option $200\text{ cm}^3$ doubles the volume instead of halving it.
""", cc(F(50, 2) + F(50, 2)), [cc(25), cc(100), cc(200)])

idea("hard", A, "Another allotrope of carbon is made of separate molecules with the formula [[C60]]. It turns to vapour at a much **lower** temperature than diamond. Why?",
     "Only weak forces between its molecules must be overcome", ["Its atoms are lighter than those in diamond", "Its atoms are joined by ionic bonds", "Its covalent bonds all break when it is warmed"], "B", r"""
The [[C60]] molecules are held to each other by weak **van der Waals forces**. In diamond, strong covalent bonds must be broken, because the whole crystal is one giant structure.

Option Its atoms are lighter than those in diamond is wrong because both are made of the same carbon atoms. Option Its atoms are joined by ionic bonds is wrong because carbon atoms share electrons with each other. Option Its covalent bonds all break when it is warmed is wrong because the molecules stay whole when they become a vapour.
""", "Pages 98 and 146-147")

idea("hard", C, "Zinc is extracted by heating its oxide with coke: [[ZnO(s) + C(s) -> Zn(g) + CO(g)]]. What is the part played by the **carbon**?",
     "It is a reducing agent", ["It is an oxidising agent", "It is a catalyst", "It is a drying agent"], "C", r"""
Carbon takes the oxygen away from zinc oxide, so the oxide is **reduced** to zinc. The carbon itself is oxidised to carbon (II) oxide.

Option It is an oxidising agent describes a substance that gives oxygen, which is the zinc oxide here. Option It is a catalyst is wrong because the carbon is used up. Option It is a drying agent is wrong because no water is present.
""", "Page 154")

calc("hard", C, "Air that is 80% nitrogen and 20% oxygen by volume is passed over red-hot coke until all the oxygen has changed to carbon (II) oxide. What percentage by volume of the producer gas is carbon (II) oxide?\n\n[[2C(s) + O2(g) -> 2CO(g)]]",
     r"$33.3\%$", [r"$20\%$", r"$40\%$", r"$50\%$"], "D", r"""
Start with 100 $\text{cm}^3$ of air. The 20 $\text{cm}^3$ of oxygen gives 40 $\text{cm}^3$ of [[CO]], and the 80 $\text{cm}^3$ of nitrogen does not change.

$\dfrac{40}{40 + 80} \times 100 = 33.3\%$

Option $20\%$ is the percentage of oxygen in the air. Option $40\%$ forgets that the total volume has grown to 120 $\text{cm}^3$. Option $50\%$ compares the carbon (II) oxide with the nitrogen, $\dfrac{40}{80}$.
""", Q(F(4000, 120), "%"), [Q(20, "%"), Q(40, "%"), Q(50, "%")], rounded=True)

idea("hard", A, "Diamond has a density of about 3.5 $\\text{g/cm}^3$ but graphite has only about 2.3 $\\text{g/cm}^3$. What is the best explanation?",
     "The layers in graphite are far apart", ["The atoms in graphite are lighter", "Graphite contains water between its atoms", "The bonds inside each layer of graphite are very long"], "A", r"""
In graphite, there is a wide gap **between the layers**, so there are fewer atoms in each $\text{cm}^3$. In diamond, the atoms are close together in all directions.

Option The atoms in graphite are lighter is wrong because both contain the same kind of atom. Option Graphite contains water between its atoms is wrong because graphite is pure carbon. Option The bonds inside each layer of graphite are very long is wrong because they are even shorter than the bonds in diamond.
""", "Pages 147-148")

idea("hard", C, "On a charcoal stove, a **blue flame** can sometimes be seen just above the glowing charcoal. What is burning?",
     "Carbon (II) oxide", ["Carbon (IV) oxide", "Nitrogen", "Steam"], "B", r"""
Deep in the stove, carbon (IV) oxide meets hot charcoal and is reduced: [[CO2(g) + C(s) -> 2CO(g)]]. At the top, this **carbon (II) oxide** meets fresh air and burns with a blue flame:

[[2CO(g) + O2(g) -> 2CO2(g)]]

Option Carbon (IV) oxide does not burn. Option Nitrogen does not burn at this temperature. Option Steam is already fully oxidised hydrogen, so it can't burn.
""", "Pages 153-154")

paper.write(sys.argv[1])
