r"""SS3 Carbohydrates and proteins questions (Essential Chemistry, Chapter 31, pages 577-587).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss3-carbohydrates-and-proteins.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Biochemistry and Polymers")
calc, idea = paper.calc, paper.idea
C, P = "Carbohydrates", "Proteins and amino acids"

# ======================= EASY =======================
idea("easy", C, "Which **elements** are in all carbohydrates?",
     "Carbon, hydrogen and oxygen", ["Carbon, nitrogen and sulphur", "Carbon and hydrogen only", "Hydrogen, oxygen and iron"], "A", r"""
Glucose, for example, is [[C6H12O6]]. The hydrogen and oxygen are usually in the ratio **2 : 1**, as in water.

Option Carbon, nitrogen and sulphur leaves out hydrogen and oxygen. Option Carbon and hydrogen only describes hydrocarbons. Option Hydrogen, oxygen and iron leaves out carbon.
""", "Page 580")

idea("easy", C, "**Iodine** solution is dropped on a slice of yam. Which colour shows that starch is present?",
     "Blue-black", ["Brick red", "Yellow", "White"], "B", r"""
Starch gives a **blue-black** colour with iodine.

Option Brick red is the colour given by reducing sugars with Fehling's solution. Option Yellow is close to the colour of iodine solution itself, so no starch is present. Option White is the colour of the yam before the test.
""", "Page 585")

idea("easy", P, "What are the small molecules that join together to make **proteins**?",
     "Amino acids", ["Simple sugars", "Fatty acids", "Alkenes"], "C", r"""
About twenty different **amino acids** are found in proteins.

Option Simple sugars join to make starch and cellulose. Option Fatty acids join with glycerol to make fats and oils. Option Alkenes are the monomers of many plastics.
""", "Page 577")

idea("easy", P, "Which of these foods is **richest** in protein?",
     "Beans", ["Cassava", "Sugar", "Palm oil"], "D", r"""
**Beans**, fish, eggs and meat contain a lot of protein, which the body uses to grow and repair itself.

Option Cassava is mostly starch. Option Sugar is a pure carbohydrate. Option Palm oil is almost pure oil.
""", "Page 586")

idea("easy", C, "Which of these sugars is a **monosaccharide** (a single sugar)?",
     "Glucose", ["Sucrose", "Maltose", "Lactose"], "A", r"""
**Glucose** can't be broken down into simpler sugars by water.

Option Sucrose is made of glucose and fructose. Option Maltose is made of two glucose units. Option Lactose is made of glucose and galactose.
""", "Pages 580-581")

idea("easy", C, "**Cotton** is almost pure:",
     "cellulose", ["protein", "starch", "nylon"], "B", r"""
**Cellulose** makes up the cell walls and fibres of plants.

Option protein makes up wool and silk, which come from animals. Option starch is a food store in seeds and tubers. Option nylon is a synthetic fibre.
""", "Page 585")

idea("easy", P, "Which element is always in **proteins** but not in carbohydrates?",
     "Nitrogen", ["Carbon", "Hydrogen", "Oxygen"], "C", r"""
Every amino acid has an amino group, which contains **nitrogen**.

Option Carbon is in both. Option Hydrogen is in both. Option Oxygen is in both as well.
""", "Pages 577, 586")

idea("easy", C, "What is the name of the sugar in **milk**?",
     "Lactose", ["Fructose", "Sucrose", "Cellulose"], "D", r"""
**Lactose** is found in the milk of mammals.

Option Fructose is found in fruits and honey. Option Sucrose is found in sugar cane. Option Cellulose is not a sugar and is found in plant cell walls.
""", "Page 584")

# ======================= MEDIUM =======================
idea("medium", C, "Which two sugars are formed when **sucrose** is hydrolysed?",
     "Glucose and fructose", ["Glucose only", "Glucose and galactose", "Maltose and lactose"], "A", r"""
[[C12H22O11 + H2O -> C6H12O6 + C6H12O6]]

The two products have the same formula but **different structures**.

Option Glucose only is formed from maltose. Option Glucose and galactose are formed from lactose. Option Maltose and lactose are themselves double sugars.
""", "Page 583")

idea("medium", P, "Sodium hydroxide solution and then a little dilute **copper (II) tetraoxosulphate (VI)** are added to egg white. Which colour shows protein?",
     "Violet", ["Blue-black", "Brick red", "Green"], "B", r"""
This is the **biuret test**. The copper ions form a violet complex with the peptide links.

Option Blue-black is the colour of starch with iodine. Option Brick red is the colour of copper (I) oxide in the test for reducing sugars. Option Green is not the result of this test.
""", "Page 587")

idea("medium", P, "What is the name of the **link** between two amino acids in a protein?",
     "Peptide link", ["Ester link", "Hydrogen bond", "Ionic bond"], "C", r"""
The $\mathrm{-COOH}$ group of one amino acid reacts with the $\mathrm{-NH_2}$ group of the next, and water is lost. The **–CO–NH–** group is formed.

Option Ester link joins fatty acids to glycerol. Option Hydrogen bond is weaker and helps to fold the chain. Option Ionic bond can form between side groups, but it does not build the chain.
""", "Pages 580, 586")

idea("medium", C, "Which sugar does **not** give a red solid with Fehling's solution?",
     "Sucrose", ["Glucose", "Maltose", "Lactose"], "D", r"""
**Sucrose** has no free alkanal or alkanone group, so it is not a reducing sugar.

Option Glucose has an alkanal group and is a reducing sugar. Option Maltose is a reducing sugar. Option Lactose is a reducing sugar too.
""", "Pages 582-584")

idea("medium", C, "Cows can get energy from grass, but people can't. What is the reason?",
     "People have no enzyme that breaks down cellulose", ["Grass contains no carbohydrate", "Cellulose is poisonous to people", "Cellulose is a protein"], "A", r"""
Microbes in a cow's stomach make **cellulase**, which turns cellulose into sugar. In people, cellulose is roughage and helps food to move along.

Option Grass contains no carbohydrate is wrong because it is rich in cellulose. Option Cellulose is poisonous to people is wrong because we eat it in vegetables. Option Cellulose is a protein is wrong because it is a carbohydrate.
""", "Page 585")

idea("medium", P, "Egg white becomes **solid** and white when an egg is boiled. What has happened to the protein?",
     "Its shape has changed for good", ["It has turned into starch", "It has dissolved in the water", "It has become a sugar"], "B", r"""
Heat **denatures** the protein. The weak links that hold its folded shape break, and the change can't be reversed by cooling.

Option It has turned into starch is wrong because a protein can't become a carbohydrate in this way. Option It has dissolved in the water is wrong because it has become less soluble. Option It has become a sugar is wrong for the same reason as starch.
""", "Page 586")

idea("medium", C, "Malt contains the enzyme **diastase**. What does it change starch into?",
     "Maltose", ["Cellulose", "Ethanol", "Amino acids"], "C", r"""
Diastase hydrolyses starch to the double sugar **maltose**. Another enzyme, maltase, then turns maltose into glucose.

Option Cellulose is another large carbohydrate and is not made from starch in this way. Option Ethanol is formed later, when yeast ferments the sugar. Option Amino acids are formed from proteins.
""", "Page 584")

idea("medium", P, "Which two **functional groups** are in every amino acid?",
     r"$\mathrm{-NH_2}$ and $\mathrm{-COOH}$", [r"$\mathrm{-OH}$ and $\mathrm{-CHO}$", r"$\mathrm{-NH_2}$ and $\mathrm{-OH}$", r"$\mathrm{-COOH}$ and $\mathrm{-Cl}$"], "D", r"""
Because of these two groups, an amino acid can react both as a **base** and as an acid.

Option $\mathrm{-OH}$ and $\mathrm{-CHO}$ are in sugars such as glucose. Option $\mathrm{-NH_2}$ and $\mathrm{-OH}$ leaves out the acid group. Option $\mathrm{-COOH}$ and $\mathrm{-Cl}$ are in chloroethanoic acid.
""", "Page 577")

calc("medium", C, "Two molecules of glucose, [[C6H12O6]], join and lose **one** molecule of water. What is the formula of the sugar that forms?",
     "[[C12H22O11]]", ["[[C12H24O12]]", "[[C12H26O13]]", "[[C12H20O10]]"], "A", r"""
$2 \times \mathrm{C_6H_{12}O_6} = \mathrm{C_{12}H_{24}O_{12}}$

Take away $\mathrm{H_2O}$ to get $\mathrm{C_{12}H_{22}O_{11}}$. This is a **condensation** reaction.

Option [[C12H24O12]] forgets the water. Option [[C12H26O13]] adds water instead of taking it away. Option [[C12H20O10]] takes away two molecules of water.
""", Fm(f"C{2*6}H{2*12-2}O{2*6-1}"), [Fm(f"C{2*6}H{2*12}O{2*6}"), Fm(f"C{2*6}H{2*12+2}O{2*6+1}"), Fm(f"C{2*6}H{2*12-4}O{2*6-2}")])

idea("medium", P, "A protein is boiled for a long time with **hydrochloric acid**. What is formed?",
     "A mixture of amino acids", ["Glucose", "Fatty acids and glycerol", "Starch"], "B", r"""
Water breaks the **peptide links**. This is hydrolysis, and it also happens when food is digested.

Option Glucose is formed when starch is hydrolysed. Option Fatty acids and glycerol are formed when fats are hydrolysed. Option Starch is not formed from proteins.
""", "Page 587")

idea("medium", C, "Starch is a natural **polymer** of glucose. By which type of reaction does it form?",
     "Condensation polymerisation", ["Addition polymerisation", "Cracking", "Neutralisation"], "C", r"""
A molecule of **water** is lost each time a glucose unit joins the chain.

Option Addition polymerisation needs monomers with double bonds between carbon atoms, and nothing is lost. Option Cracking breaks large molecules into smaller ones. Option Neutralisation is a reaction between an acid and a base.
""", "Page 584")

# ======================= HARD =======================
idea("hard", P, "Aminoethanoic acid melts at a high temperature and dissolves well in water, like a **salt**. In which form is it mostly found in the solid and in neutral water?",
     r"$\mathrm{{}^+H_3NCH_2COO^-}$", [r"$\mathrm{H_2NCH_2COOH}$", r"$\mathrm{{}^+H_3NCH_2COOH}$", r"$\mathrm{H_2NCH_2COO^-}$"], "D", r"""
The $\mathrm{-COOH}$ group gives its proton to the $\mathrm{-NH_2}$ group. The result has a positive and a negative end and is called a **zwitterion**.

Option $\mathrm{H_2NCH_2COOH}$ has no charges, so it would not behave like a salt. Option $\mathrm{{}^+H_3NCH_2COOH}$ is the form in acid. Option $\mathrm{H_2NCH_2COO^-}$ is the form in alkali.
""", "Page 578")

calc("hard", C, "The formula of starch is $\\mathrm{(C_6H_{10}O_5)}_n$. A sample has a relative molecular mass of 162,000. What is the value of **n**? (H = 1, C = 12, O = 16)",
     "1,000", ["900", "500", "162"], "A", r"""
Mass of one unit $= 72 + 10 + 80 = 162$

$n = \dfrac{162{,}000}{162} = 1{,}000$

Option 900 divides by 180, the mass of glucose, and forgets the water that is lost. Option 500 divides by 324, the mass of two units. Option 162 is the mass of one unit.
""", 162000 / Mr("C6H10O5"), [162000 / Mr("C6H12O6"), 162000 / (2 * Mr("C6H10O5")), Mr("C6H10O5")])

calc("hard", C, "$\\mathrm{(C_6H_{10}O_5)}_n + n\\mathrm{H_2O} \\rightarrow n\\mathrm{C_6H_{12}O_6}$\n\nWhat mass of **glucose** can be made from 81 g of starch? (H = 1, C = 12, O = 16)",
     "90 g", ["81 g", "72.9 g", "180 g"], "B", r"""
Each unit of starch (162) gives one molecule of glucose (180).

$\dfrac{81}{162} \times 180 = 90$ g

Option 81 g forgets the water that is added. Option 72.9 g multiplies by $\dfrac{162}{180}$, which is upside down. Option 180 g is the mass of 1 mole of glucose.
""", Q(81 / Mr("C6H10O5") * Mr("C6H12O6"), "g"), [Q(81, "g"), Q(81 * Mr("C6H10O5") / Mr("C6H12O6"), "g"), Q(Mr("C6H12O6"), "g")])

idea("hard", P, "**One** molecule of aminoethanoic acid (glycine) joins with **one** molecule of 2-aminopropanoic acid (alanine). How many different dipeptides can form?",
     "2", ["1", "3", "4"], "C", r"""
Either amino acid can use its $\mathrm{-COOH}$ group while the other uses its $\mathrm{-NH_2}$ group. So glycine–alanine and alanine–glycine are **different** molecules.

Option 1 forgets that the order matters. Option 3 has no third way of joining them. Option 4 also counts glycine–glycine and alanine–alanine, which do not use one of each.
""", "Page 580")

idea("hard", C, "Sucrose solution gives no change with Fehling's solution. It is boiled with a little dilute acid, neutralised and tested again, and a **red** solid forms. Why?",
     "The acid hydrolysed the sucrose to glucose and fructose, which are reducing sugars", ["The acid itself reduced the Fehling's solution", "The sucrose turned into starch", "Boiling removed the oxygen from the sucrose"], "D", r"""
Both products can **reduce** copper (II) ions to red copper (I) oxide.

Option The acid itself reduced the Fehling's solution is wrong because dilute acids are not reducing agents, and it was neutralised. Option The sucrose turned into starch is wrong because starch does not reduce Fehling's solution. Option Boiling removed the oxygen from the sucrose is not possible.
""", "Page 583")

calc("hard", P, "Two molecules of aminoethanoic acid, [[C2H5NO2]], join to form a **dipeptide**. What is its relative molecular mass? (H = 1, C = 12, N = 14, O = 16)",
     "132", ["150", "114", "168"], "A", r"""
Relative molecular mass of the amino acid $= 24 + 5 + 14 + 32 = 75$

$2 \times 75 = 150$, and one molecule of water is lost: $150 - 18 = 132$.

Option 150 forgets the water. Option 114 takes away two molecules of water. Option 168 adds the water.
""", 2 * Mr("C2H5NO2") - 18, [2 * Mr("C2H5NO2"), 2 * Mr("C2H5NO2") - 36, 2 * Mr("C2H5NO2") + 18])

idea("hard", P, "An **enzyme** works well at 37 °C but does not work at all after it has been heated to 80 °C and cooled again. What is the best explanation?",
     "Its folded shape was destroyed, so it no longer fits the molecules it works on", ["It turned into a sugar at 80 °C", "It was used up at 37 °C", "Its particles stopped moving at 80 °C"], "B", r"""
Enzymes are **proteins**. Strong heating denatures them, and the shape does not come back on cooling.

Option It turned into a sugar at 80 °C is wrong because proteins do not become sugars. Option It was used up at 37 °C is wrong because enzymes are catalysts and are not used up. Option Its particles stopped moving at 80 °C is wrong because particles move faster when hot.
""", "Page 586")

paper.write(sys.argv[1])
