r"""SS1 Mole, molar volume, combining volumes, vapour density and diffusion questions (Essential Chemistry, Chapters 3 and 6, pages 61 and 112-120).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss1-mole-and-gas-volumes.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Mole Concept and Stoichiometry")
calc, idea = paper.calc, paper.idea
M, V = "The mole and Avogadro's constant", "Molar volume and vapour density"
A, D = "States of Matter and Gas Laws / Gay-Lussac's law and Avogadro's law", "States of Matter and Gas Laws / Diffusion and Graham's law"
cc, dm, g = lambda v: Q(v, "cm^3"), lambda v: Q(v, "dm^3"), lambda v: Q(v, "g")
NA = F("6.02e23")
from chem import atoms

# ======================= EASY =======================
calc("easy", V, "What volume does 0.5 mole of any gas have at s.t.p.? (Molar volume at s.t.p. = 22.4 $\\text{dm}^3$)",
     r"$11.2\text{ dm}^3$", [r"$22.4\text{ dm}^3$", r"$44.8\text{ dm}^3$", r"$5.6\text{ dm}^3$"], "A", r"""
$0.5 \times 22.4 = 11.2\text{ dm}^3$

Option $22.4\text{ dm}^3$ is the volume of 1 mole. Option $44.8\text{ dm}^3$ divides by 0.5 instead of multiplying. Option $5.6\text{ dm}^3$ halves the volume twice.
""", dm(F("11.2")), [dm(F("22.4")), dm(F("44.8")), dm(F("5.6"))])

calc("easy", M, "How many moles are in 36 g of water, [[H2O]]? (H = 1, O = 16)",
     "2", ["0.5", "18", "54"], "B", r"""
Molar mass of water $= 2 + 16 = 18$ g

Moles $= \dfrac{36}{18} = 2$

Option 0.5 divides 18 by 36. Option 18 is the mass of one mole. Option 54 adds 36 and 18.
""", 36 / Mr("H2O"), [F(1, 2), F(18), F(54)])

idea("easy", D, "Under the same conditions, which of these gases **diffuses** fastest? (H = 1, C = 12, O = 16, S = 32)",
     "[[H2]]", ["[[O2]]", "[[CO2]]", "[[SO2]]"], "C", r"""
The **lighter** the molecules, the faster a gas diffuses. The relative molecular mass of [[H2]] is only 2.

Option [[O2]] has a relative molecular mass of 32. Option [[CO2]] has one of 44. Option [[SO2]] has one of 64, so it is the slowest.
""", "Page 118")

calc("easy", V, "The vapour density of a gas is 22. What is its **relative molecular mass**?",
     "44", ["22", "11", "24"], "D", r"""
Relative molecular mass $= 2 \times \text{vapour density} = 2 \times 22 = 44$

Option 22 leaves the vapour density as it is. Option 11 divides by 2 instead of multiplying. Option 24 adds 2.
""", F(44), [F(22), F(11), F(24)])

idea("easy", A, "At the same temperature and pressure, 1 $\\text{dm}^3$ of hydrogen and 1 $\\text{dm}^3$ of oxygen contain equal numbers of what?",
     "Molecules", ["Grams", "Protons", "Neutrons"], "A", r"""
This is **Avogadro's law**: equal volumes of all gases, at the same temperature and pressure, contain equal numbers of molecules.

Option Grams is wrong because the oxygen is 16 times as heavy. Option Protons is wrong because an oxygen molecule has 16 protons and a hydrogen molecule has 2. Option Neutrons is wrong because ordinary hydrogen atoms have none.
""", "Page 113")

idea("easy", M, "How many atoms are in **one mole** of helium?",
     r"$6.02 \times 10^{23}$", [r"$2.41 \times 10^{24}$", r"$1.20 \times 10^{24}$", r"$1.51 \times 10^{23}$"], "B", r"""
One mole of any substance contains $6.02 \times 10^{23}$ particles. The particles of helium are single atoms.

Option $2.41 \times 10^{24}$ multiplies by 4, the relative atomic mass. Option $1.20 \times 10^{24}$ multiplies by 2, as if helium had two atoms in a molecule. Option $1.51 \times 10^{23}$ divides by 4, which gives the number of atoms in 1 g.
""", "Page 61")

idea("easy", D, "The smell of frying onions in the kitchen soon reaches the next room. Which process spreads the smell?",
     "Diffusion", ["Filtration", "Osmosis", "Crystallisation"], "C", r"""
In **diffusion**, the particles of a gas move from where there are many of them to where there are few, until they are spread out evenly.

Option Filtration separates a solid from a liquid. Option Osmosis is the movement of water through a thin membrane. Option Crystallisation is the forming of crystals from a solution.
""", "Pages 107 and 118")

calc("easy", A, "What volume of hydrogen reacts completely with 10 $\\text{cm}^3$ of nitrogen at the same temperature and pressure?\n\n[[N2(g) + 3H2(g) -> 2NH3(g)]]",
     r"$30\text{ cm}^3$", [r"$10\text{ cm}^3$", r"$20\text{ cm}^3$", r"$40\text{ cm}^3$"], "D", r"""
1 volume of nitrogen reacts with **3** volumes of hydrogen:

$3 \times 10 = 30\text{ cm}^3$

Option $10\text{ cm}^3$ uses a ratio of 1 : 1. Option $20\text{ cm}^3$ is the volume of ammonia formed. Option $40\text{ cm}^3$ is the total volume of the two gases that react.
""", cc(30), [cc(10), cc(20), cc(40)])

# ======================= MEDIUM =======================
calc("medium", M, "What is the mass of 0.25 mole of tetraoxosulphate (VI) acid, [[H2SO4]]? (H = 1, O = 16, S = 32)",
     "24.5 g", ["98 g", "392 g", "49 g"], "A", r"""
Molar mass $= 2 + 32 + 64 = 98$ g

Mass $= 0.25 \times 98 = 24.5$ g

Option 98 g is the mass of 1 mole. Option 392 g divides by 0.25 instead of multiplying. Option 49 g is the mass of half a mole.
""", g(Mr("H2SO4") / 4), [g(98), g(392), g(49)])

calc("medium", M, "How many **molecules** are in 11 g of carbon (IV) oxide? (C = 12, O = 16; Avogadro's constant = $6.02 \\times 10^{23}$)",
     r"$1.51 \times 10^{23}\text{ molecules}$", [r"$4.52 \times 10^{23}\text{ molecules}$", r"$2.41 \times 10^{24}\text{ molecules}$", r"$6.62 \times 10^{24}\text{ molecules}$"], "B", r"""
Moles $= \dfrac{11}{44} = 0.25$

Molecules $= 0.25 \times 6.02 \times 10^{23} = 1.51 \times 10^{23}$

Option $4.52 \times 10^{23}\text{ molecules}$ is the number of **atoms**, because each molecule has 3. Option $2.41 \times 10^{24}\text{ molecules}$ uses 4 moles, which is $\dfrac{44}{11}$. Option $6.62 \times 10^{24}\text{ molecules}$ multiplies by 11 g without finding the moles.
""", Q(NA / 4, "molecules"), [Q(3 * NA / 4, "molecules"), Q(4 * NA, "molecules"), Q(11 * NA, "molecules")], rounded=True)

calc("medium", A, "20 $\\text{cm}^3$ of methane is burnt in 60 $\\text{cm}^3$ of oxygen. The gases are cooled back to **room temperature**, and the water condenses. What volume of gas is left?\n\n[[CH4(g) + 2O2(g) -> CO2(g) + 2H2O(l)]]",
     r"$40\text{ cm}^3$", [r"$80\text{ cm}^3$", r"$20\text{ cm}^3$", r"$60\text{ cm}^3$"], "C", r"""
20 $\text{cm}^3$ of methane uses 40 $\text{cm}^3$ of oxygen and gives 20 $\text{cm}^3$ of carbon (IV) oxide.

Oxygen left $= 60 - 40 = 20\text{ cm}^3$

Total $= 20 + 20 = 40\text{ cm}^3$

Option $80\text{ cm}^3$ counts the water as a gas, but it is liquid at room temperature. Option $20\text{ cm}^3$ counts only the carbon (IV) oxide and forgets the oxygen left over. Option $60\text{ cm}^3$ takes the oxygen used as 20 $\text{cm}^3$.
""", cc(20 + 60 - 40), [cc(80), cc(20), cc(60)])

calc("medium", D, "How many times as fast as methane does **helium** diffuse, under the same conditions? (H = 1, He = 4, C = 12)",
     "2", ["4", "16", "0.5"], "D", r"""
By Graham's law:

$\dfrac{\text{rate of He}}{\text{rate of } \mathrm{CH_4}} = \sqrt{\dfrac{16}{4}} = \sqrt{4} = 2$

Option 4 forgets to take the square root. Option 16 is the relative molecular mass of methane. Option 0.5 compares methane with helium, the wrong way round.
""", F(2), [F(4), F(16), F(1, 2)])

calc("medium", V, "1.12 $\\text{dm}^3$ of a gas at s.t.p. has a mass of 3.2 g. What is its **vapour density**? (Molar volume at s.t.p. = 22.4 $\\text{dm}^3$)",
     "32", ["64", "16", "2.9"], "A", r"""
Mass of 22.4 $\text{dm}^3 = \dfrac{3.2 \times 22.4}{1.12} = 64$ g, so the relative molecular mass is 64.

Vapour density $= \dfrac{64}{2} = 32$

Option 64 is the relative molecular mass. Option 16 halves the answer once too often. Option 2.9 is the density of the gas in g/$\text{dm}^3$.
""", F("3.2") * F("22.4") / F("1.12") / 2, [F(64), F(16), F("3.2") / F("1.12")], rounded=True)

calc("medium", V, "What volume does 8.5 g of ammonia, [[NH3]], have at s.t.p.? (H = 1, N = 14; molar volume at s.t.p. = 22.4 $\\text{dm}^3$)",
     r"$11.2\text{ dm}^3$", [r"$190.4\text{ dm}^3$", r"$44.8\text{ dm}^3$", r"$22.4\text{ dm}^3$"], "B", r"""
Moles $= \dfrac{8.5}{17} = 0.5$

Volume $= 0.5 \times 22.4 = 11.2\text{ dm}^3$

Option $190.4\text{ dm}^3$ multiplies the mass by 22.4 without finding the moles. Option $44.8\text{ dm}^3$ uses 2 moles, which is $\dfrac{17}{8.5}$. Option $22.4\text{ dm}^3$ is the volume of 17 g.
""", dm(F("8.5") / Mr("NH3") * F("22.4")), [dm(F("190.4")), dm(F("44.8")), dm(F("22.4"))])

calc("medium", M, "0.1 mole of aluminium tetraoxosulphate (VI), [[Al2(SO4)3]], is dissolved in water. How many moles of **ions** are formed altogether?",
     "0.5", ["0.1", "0.2", "0.3"], "C", r"""
Each [[Al2(SO4)3]] gives 2 [[Al^3+]] ions and 3 [[SO4^2-]] ions, which is 5 ions.

$5 \times 0.1 = 0.5$ mole

Option 0.1 is the number of moles of the salt. Option 0.2 counts only the aluminium ions. Option 0.3 counts only the tetraoxosulphate (VI) ions.
""", 5 * F("0.1"), [F("0.1"), F("0.2"), F("0.3")])

idea("medium", M, "You have 10 g of each of these gases. Which sample contains the **most** molecules? (H = 1, He = 4, N = 14, O = 16)",
     "Hydrogen", ["Helium", "Nitrogen", "Oxygen"], "D", r"""
The number of molecules depends on the number of moles. For the same mass, the gas with the **smallest** molar mass has the most moles.

Hydrogen: $\dfrac{10}{2} = 5$ moles

Option Helium has $\dfrac{10}{4}$, or 2.5 moles. Option Nitrogen has $\dfrac{10}{28}$, or 0.36 mole. Option Oxygen has $\dfrac{10}{32}$, or 0.31 mole.
""", "Pages 61 and 114")

idea("medium", D, "A balloon filled with helium goes down faster than one filled with air. What is the best reason?",
     "Light helium particles escape through the rubber faster", ["Helium reacts with the rubber", "Helium particles are heavier than air molecules", "Helium turns to a liquid inside the balloon"], "A", r"""
There are tiny holes in the rubber. By Graham's law, a **lighter** gas passes through them faster.

Option Helium reacts with the rubber is wrong because helium is a noble gas and does not react. Option Helium particles are heavier than air molecules is wrong because they are much lighter, and that is why the balloon floats. Option Helium turns to a liquid inside the balloon is wrong because this happens only near -269 °C.
""", "Page 118")

calc("medium", V, "What is the density of carbon (IV) oxide at s.t.p.? (C = 12, O = 16; molar volume at s.t.p. = 22.4 $\\text{dm}^3$)",
     r"$1.96\text{ g/dm}^3$", [r"$0.51\text{ g/dm}^3$", r"$0.98\text{ g/dm}^3$", r"$986\text{ g/dm}^3$"], "B", r"""
Density $= \dfrac{\text{molar mass}}{\text{molar volume}} = \dfrac{44}{22.4} = 1.96\text{ g/dm}^3$

Option $0.51\text{ g/dm}^3$ divides 22.4 by 44. Option $0.98\text{ g/dm}^3$ uses the vapour density, 22, instead of 44. Option $986\text{ g/dm}^3$ multiplies 44 by 22.4.
""", Q(44 / F("22.4"), "g/dm^3"), [Q(F("22.4") / 44, "g/dm^3"), Q(22 / F("22.4"), "g/dm^3"), Q(44 * F("22.4"), "g/dm^3")], rounded=True)

calc("medium", A, "What volume of oxygen is needed to change 50 $\\text{cm}^3$ of sulphur (IV) oxide completely into sulphur (VI) oxide? All volumes are measured at the same temperature and pressure.\n\n[[2SO2(g) + O2(g) -> 2SO3(g)]]",
     r"$25\text{ cm}^3$", [r"$50\text{ cm}^3$", r"$100\text{ cm}^3$", r"$75\text{ cm}^3$"], "C", r"""
2 volumes of [[SO2]] react with 1 volume of [[O2]]:

$\dfrac{1}{2} \times 50 = 25\text{ cm}^3$

Option $50\text{ cm}^3$ is the volume of [[SO3]] formed. Option $100\text{ cm}^3$ doubles the volume instead of halving it. Option $75\text{ cm}^3$ is the total volume of the two gases that react.
""", cc(25), [cc(50), cc(100), cc(75)])

# ======================= HARD =======================
calc("hard", D, "A sample of methane takes 25 s to diffuse through a porous plug. The same volume of gas X takes 50 s under the same conditions. What is the relative molecular mass of X? (H = 1, C = 12)",
     "64", ["32", "4", "8"], "D", r"""
A longer time means a slower rate, so $\dfrac{t_X}{t_{\text{methane}}} = \sqrt{\dfrac{M_X}{16}}$

$\left(\dfrac{50}{25}\right)^2 = \dfrac{M_X}{16}$, so $M_X = 4 \times 16 = 64$

Option 32 forgets to square the ratio of the times. Option 4 turns the ratio upside down, but a slower gas must be heavier. Option 8 makes both of these mistakes.
""", F(50, 25) ** 2 * 16, [F(32), F(16, 4), F(16, 2)])

calc("hard", M, "How many **atoms** are there altogether in 9 g of water? (H = 1, O = 16; Avogadro's constant = $6.02 \\times 10^{23}$)",
     r"$9.03 \times 10^{23}\text{ atoms}$", [r"$3.01 \times 10^{23}\text{ atoms}$", r"$6.02 \times 10^{23}\text{ atoms}$", r"$1.81 \times 10^{24}\text{ atoms}$"], "A", r"""
Moles of water $= \dfrac{9}{18} = 0.5$

Molecules $= 0.5 \times 6.02 \times 10^{23} = 3.01 \times 10^{23}$

Each molecule has 3 atoms: $3 \times 3.01 \times 10^{23} = 9.03 \times 10^{23}$

Option $3.01 \times 10^{23}\text{ atoms}$ is the number of molecules. Option $6.02 \times 10^{23}\text{ atoms}$ counts only the hydrogen atoms. Option $1.81 \times 10^{24}\text{ atoms}$ is the number of atoms in one whole mole of water.
""", Q(NA / 2 * 3, "atoms"), [Q(NA / 2, "atoms"), Q(NA, "atoms"), Q(3 * NA, "atoms")], rounded=True)

_y = 4 * (F(50, 10) - 3)
calc("hard", A, r"10 $\text{cm}^3$ of a gaseous hydrocarbon needs exactly 50 $\text{cm}^3$ of oxygen to burn completely, and gives 30 $\text{cm}^3$ of carbon (IV) oxide. What is its formula? All volumes are measured at the same temperature and pressure.",
     "[[C3H8]]", ["[[C3H6]]", "[[C3H4]]", "[[CH4]]"], "B", r"""
1 volume of the hydrocarbon gives 3 volumes of [[CO2]], so each molecule has **3** carbon atoms.

It uses 5 volumes of [[O2]]. The carbon takes 3 of these, and 2 volumes are left to make water. Each [[O2]] makes [[2H2O]], which holds 4 hydrogen atoms, so there are $2 \times 4 = 8$ hydrogen atoms:

[[C3H8 + 5O2 -> 3CO2 + 4H2O]]

Option [[C3H6]] needs only 45 $\text{cm}^3$ of oxygen. Option [[C3H4]] needs only 40 $\text{cm}^3$. Option [[CH4]] gives only 10 $\text{cm}^3$ of carbon (IV) oxide.
""", Fm(f"C3H{_y}"), [Fm("C3H6"), Fm("C3H4"), Fm("CH4")])

_d = 100 * float(Mr("HCl")) ** .5 / (float(Mr("HCl")) ** .5 + 17 ** .5)
calc("hard", D, "Ammonia gas is let in at one end of a 100 cm tube and hydrogen chloride at the other end, at the same moment. White smoke forms where they meet. About how far from the **ammonia** end is this? (H = 1, N = 14, Cl = 35.5)",
     "59 cm", ["41 cm", "68 cm", "50 cm"], "C", r"""
$\dfrac{\text{distance moved by } \mathrm{NH_3}}{\text{distance moved by HCl}} = \sqrt{\dfrac{36.5}{17}} = 1.47$

Distance from the ammonia end $= \dfrac{1.47}{1.47 + 1} \times 100 = 59$ cm

Option 41 cm is the distance from the hydrogen chloride end. Option 68 cm forgets to take the square root. Option 50 cm would need two gases that diffuse at the same rate.
""", Q(_d, "cm"), [Q(100 - _d, "cm"), Q(100 * F("36.5") / F("53.5"), "cm"), Q(50, "cm")], rounded=True)

assert [sum(atoms(f).values()) * m / Mr(f) for f, m in (("CH4", 16), ("NH3", 17), ("CO2", 44), ("Ar", 40))] == [5, 4, 3, 1]
idea("hard", M, "Which sample contains the greatest number of **atoms**? (H = 1, C = 12, N = 14, O = 16, Ar = 40)",
     "16 g of methane, [[CH4]]", ["17 g of ammonia, [[NH3]]", "44 g of carbon (IV) oxide, [[CO2]]", "40 g of argon, [[Ar]]"], "D", r"""
Each sample is exactly **one mole**, so compare the number of atoms in one molecule. Methane has $1 + 4 = 5$ atoms.

Option 17 g of ammonia, [[NH3]] has 4 atoms in each molecule. Option 44 g of carbon (IV) oxide, [[CO2]] has the largest mass, but only 3 atoms in each molecule. Option 40 g of argon, [[Ar]] is made of single atoms.
""", "Pages 61 and 114")

assert F("5.5") * F("22.4") / F("2.8") == 44
idea("hard", V, "At s.t.p., 2.8 $\\text{dm}^3$ of a gas has a mass of 5.5 g. Which gas could it be? (C = 12, N = 14, O = 16, S = 32; molar volume at s.t.p. = 22.4 $\\text{dm}^3$)",
     "Carbon (IV) oxide", ["Sulphur (IV) oxide", "Oxygen", "Nitrogen"], "A", r"""
Mass of 22.4 $\text{dm}^3 = \dfrac{5.5 \times 22.4}{2.8} = 44$ g

[[CO2]] has a relative molecular mass of $12 + 32 = 44$.

Option Sulphur (IV) oxide has a relative molecular mass of 64. Option Oxygen has one of 32. Option Nitrogen has one of 28.
""", "Pages 114-115")

calc("hard", A, "60 $\\text{cm}^3$ of nitrogen is mixed with 90 $\\text{cm}^3$ of hydrogen. All the **hydrogen** reacts to form ammonia. What is the total volume of gas at the end, at the same temperature and pressure?\n\n[[N2(g) + 3H2(g) -> 2NH3(g)]]",
     r"$90\text{ cm}^3$", [r"$60\text{ cm}^3$", r"$150\text{ cm}^3$", r"$120\text{ cm}^3$"], "B", r"""
90 $\text{cm}^3$ of hydrogen reacts with $\dfrac{90}{3} = 30\text{ cm}^3$ of nitrogen and gives $\dfrac{2}{3} \times 90 = 60\text{ cm}^3$ of ammonia.

Nitrogen left $= 60 - 30 = 30\text{ cm}^3$

Total $= 60 + 30 = 90\text{ cm}^3$

Option $60\text{ cm}^3$ is the ammonia alone and forgets the nitrogen left over. Option $150\text{ cm}^3$ is the volume before the reaction. Option $120\text{ cm}^3$ is the volume of the two gases that reacted.
""", cc(60 + 30), [cc(60), cc(150), cc(120)])

paper.write(sys.argv[1])
