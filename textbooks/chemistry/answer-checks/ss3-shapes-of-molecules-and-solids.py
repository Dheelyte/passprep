r"""SS3 Shapes of molecules and solids questions (Essential Chemistry, Chapter 35, pages 639-647).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss3-shapes-of-molecules-and-solids.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Chemical Bonding")
calc, idea = paper.calc, paper.idea
P, T = "Shapes of molecules", "Types of solids and their properties"

# ======================= EASY =======================
idea("easy", P, "What is the shape of a **methane** molecule, [[CH4]]?",
     "Tetrahedral", ["Linear", "Flat and square", "V-shaped"], "A", r"""
The four pairs of electrons push each other as far apart as possible, towards the corners of a **tetrahedron**.

Option Linear is the shape of carbon (IV) oxide. Option Flat and square would put the electron pairs closer together. Option V-shaped is the shape of a water molecule.
""", "Page 643")

idea("easy", P, "What is the shape of a **carbon (IV) oxide** molecule?",
     "Linear", ["Tetrahedral", "V-shaped", "Pyramidal"], "B", r"""
The atoms are in a straight line, O=C=O, with a bond angle of **180°**.

Option Tetrahedral is the shape of methane. Option V-shaped is the shape of water. Option Pyramidal is the shape of ammonia.
""", "Page 643")

idea("easy", T, "Which of these is an **ionic** solid?",
     "Potassium chloride", ["Diamond", "Iodine", "Copper"], "C", r"""
It is made of $\mathrm{K^+}$ and $\mathrm{Cl^-}$ **ions** in a regular pattern.

Option Diamond is a giant covalent solid. Option Iodine is a molecular solid. Option Copper is a metallic solid.
""", "Page 646")

idea("easy", T, "Which type of solid is **dry ice** (solid carbon (IV) oxide)?",
     "Molecular", ["Ionic", "Metallic", "Giant covalent"], "D", r"""
It is made of separate [[CO2]] **molecules** held together by weak forces.

Option Ionic solids are made of ions. Option Metallic solids are made of metal atoms. Option Giant covalent solids, such as diamond, have covalent bonds all through the crystal.
""", "Page 646")

idea("easy", T, "What is the regular, repeating arrangement of particles in a crystal **called**?",
     "A lattice", ["A mixture", "A solution", "A suspension"], "A", r"""
The **lattice** gives a crystal its flat faces and fixed shape.

Option A mixture is two or more substances that are not chemically joined. Option A solution is a solid, liquid or gas dissolved in another substance. Option A suspension has solid particles spread through a liquid.
""", "Page 644")

idea("easy", P, "What is the shape of a **water** molecule?",
     "V-shaped", ["Linear", "Tetrahedral", "Flat and triangular"], "B", r"""
The oxygen atom has two **lone pairs**, which push the two O–H bonds towards each other. The angle is about 105°.

Option Linear would be right if there were no lone pairs. Option Tetrahedral needs four atoms around the central atom. Option Flat and triangular is the shape of boron trifluoride.
""", "Page 643")

idea("easy", T, "Which of these solids is likely to have the **lowest** melting point?",
     "Naphthalene (camphor balls)", ["Sodium chloride", "Iron", "Diamond"], "C", r"""
Naphthalene is a **molecular** solid, so only weak forces hold its molecules together. It melts at 80 °C.

Option Sodium chloride melts at about 800 °C. Option Iron melts at about 1,530 °C. Option Diamond stays solid at more than 3,500 °C.
""", "Page 646")

idea("easy", P, "What is the shape of an **ammonia** molecule, [[NH3]]?",
     "Pyramidal", ["Linear", "Flat and triangular", "V-shaped"], "D", r"""
The three hydrogen atoms form the base of a **pyramid**, with the nitrogen atom above them. There is one lone pair on the nitrogen atom.

Option Linear is wrong because there are three N–H bonds. Option Flat and triangular would be right if there were no lone pair. Option V-shaped needs only two bonds, as in water.
""", "Page 644")

# ======================= MEDIUM =======================
idea("medium", P, "What decides the **shape** of a simple molecule?",
     "Electron pairs around the central atom repel each other", ["The nuclei of the atoms attract each other", "The mass of the central atom", "The colour of the compound"], "A", r"""
All the pairs, **bonding** and lone, move as far apart as they can.

Option The nuclei of the atoms attract each other is wrong because nuclei are positive and repel. Option The mass of the central atom does not set the angles. Option The colour of the compound has nothing to do with shape.
""", "Page 642")

idea("medium", P, "Boron trifluoride, [[BF3]], has **three** bonding pairs and no lone pairs around the boron atom. What are its shape and bond angle?",
     "Flat and triangular, 120°", ["Pyramidal, 107°", "Tetrahedral, 109.5°", "Linear, 180°"], "B", r"""
Three pairs are furthest apart when they point to the corners of a flat **triangle**: $\dfrac{360°}{3} = 120°$.

Option Pyramidal, 107° is ammonia, which also has a lone pair. Option Tetrahedral, 109.5° needs four bonding pairs. Option Linear, 180° needs only two groups of electrons.
""", "Page 640")

idea("medium", T, "Solid sodium chloride **breaks** when it is hit with a hammer. Why?",
     "Ions of the same charge come next to each other and repel", ["Its ions turn into atoms", "Its electrons are free to move", "Its molecules are far apart"], "C", r"""
The blow shifts a **layer** of ions. Positive ions now face positive ions, and the crystal splits.

Option Its ions turn into atoms is wrong because hitting does not move electrons between them. Option Its electrons are free to move is true of metals, which bend instead. Option Its molecules are far apart is wrong because it contains ions, not molecules.
""", "Page 646")

idea("medium", T, "Solid Z melts at 1,085 °C and conducts electricity **both** when solid and when molten. Which type of solid is it?",
     "Metallic", ["Ionic", "Molecular", "Giant covalent, like diamond"], "D", r"""
Only a metal has **free electrons** in both states. Z is copper.

Option Ionic solids conduct only when molten or dissolved. Option Molecular solids have low melting points and do not conduct. Option Giant covalent, like diamond is wrong because diamond has no free electrons.
""", "Page 646")

idea("medium", P, "Which of these molecules is **linear**?",
     "[[BeCl2]]", ["[[H2O]]", "[[NH3]]", "[[CCl4]]"], "A", r"""
Beryllium has only **two** pairs of electrons around it in [[BeCl2]] vapour, so they point in opposite directions.

Option [[H2O]] is V-shaped because of its two lone pairs. Option [[NH3]] is pyramidal because of its one lone pair. Option [[CCl4]] is tetrahedral.
""", "Pages 639-640")

idea("medium", T, "Iodine crystals are easily turned into **vapour** by gentle heat. What is overcome when this happens?",
     "Weak forces between the molecules", ["Covalent bonds inside the molecules", "Attraction between ions", "Metallic bonds"], "B", r"""
The vapour still contains $\mathrm{I_2}$ molecules, so the covalent bonds have not broken. Only the **van der Waals** forces are overcome.

Option Covalent bonds inside the molecules are strong and stay unbroken. Option Attraction between ions is wrong because iodine has no ions. Option Metallic bonds are wrong because iodine is a non-metal.
""", "Page 646")

idea("medium", T, "Silicon (IV) oxide (sand) melts at about 1,700 °C, but carbon (IV) oxide is a **gas**. What is the reason?",
     "Silicon (IV) oxide has a giant covalent structure", ["Silicon (IV) oxide is made of ions", "Carbon (IV) oxide has weak covalent bonds", "Silicon (IV) oxide is a metal"], "C", r"""
In sand, strong **covalent bonds** join every atom to its neighbours throughout the solid. Carbon (IV) oxide is made of small separate molecules.

Option Silicon (IV) oxide is made of ions is wrong because both elements are non-metals and share electrons. Option Carbon (IV) oxide has weak covalent bonds is wrong because its C=O bonds are strong. Option Silicon (IV) oxide is a metal is wrong because it is a compound of two non-metals.
""", "Page 645; WAEC syllabus (types of solids)")

calc("medium", P, "How many **lone pairs** are on the central atom of [[NH3]]? (Atomic number of nitrogen = 7)",
     "1", ["2", "3", "0"], "D", r"""
Nitrogen has 5 outer electrons. Three are shared with hydrogen atoms, and the other two form **one** lone pair.

Option 2 is the number of electrons in the lone pair, and also the number of lone pairs on oxygen in water. Option 3 is the number of bonding pairs. Option 0 is the number on carbon in methane.
""", (5 - 3) // 2, [5 - 3, 3, (4 - 4) // 2])

idea("medium", T, "Which substance does **not** conduct electricity as a solid but conducts when it is melted?",
     "Magnesium chloride", ["Magnesium", "Sulphur", "Graphite"], "A", r"""
Its ions are fixed in the solid. When it melts, the **ions** are free to move.

Option Magnesium is a metal and conducts as a solid too. Option Sulphur is a molecular solid and never conducts. Option Graphite conducts as a solid because it has free electrons.
""", "Page 646")

idea("medium", P, "Which pair of molecules has the **same** shape?",
     r"$\mathrm{CH_4}$ and $\mathrm{SiCl_4}$", [r"$\mathrm{CO_2}$ and $\mathrm{H_2O}$", r"$\mathrm{NH_3}$ and $\mathrm{BF_3}$", r"$\mathrm{CH_4}$ and $\mathrm{NH_3}$"], "B", r"""
Carbon and silicon are both in Group 4. Each has four bonding pairs and no lone pairs, so both molecules are **tetrahedral**.

Option $\mathrm{CO_2}$ and $\mathrm{H_2O}$ are linear and V-shaped. Option $\mathrm{NH_3}$ and $\mathrm{BF_3}$ are pyramidal and flat. Option $\mathrm{CH_4}$ and $\mathrm{NH_3}$ are tetrahedral and pyramidal.
""", "Pages 643-644")

idea("medium", T, "In **ice**, which forces hold the water molecules to one another?",
     "Hydrogen bonds", ["Ionic bonds", "Metallic bonds", "Covalent bonds between molecules"], "C", r"""
Ice is a molecular solid. **Hydrogen bonds** are stronger than other forces between molecules, but much weaker than covalent bonds.

Option Ionic bonds are wrong because water is not made of ions. Option Metallic bonds are found only in metals. Option Covalent bonds between molecules is wrong because covalent bonds are inside each molecule.
""", "Page 646")

# ======================= HARD =======================
idea("hard", P, "Methane, ammonia and water each have **four** electron pairs around the central atom. Their bond angles are 109.5°, 107° and 105°. Why do the angles get smaller?",
     "Lone pairs repel more strongly than bonding pairs", ["Bonding pairs repel more strongly than lone pairs", "The hydrogen atoms get heavier", "Oxygen atoms are bigger than carbon atoms"], "D", r"""
There are 0, 1 and 2 **lone pairs**. Each one pushes the bonds a little closer together.

Option Bonding pairs repel more strongly than lone pairs would make the angles larger. Option The hydrogen atoms get heavier is wrong because the hydrogen atoms are the same. Option Oxygen atoms are bigger than carbon atoms is wrong because they are smaller.
""", "Pages 641-644")

idea("hard", P, "What is the shape of the **ammonium** ion, [[NH4^+]]?",
     "Tetrahedral", ["Pyramidal", "Flat and square", "Flat and triangular"], "A", r"""
The lone pair of ammonia now forms a bond with a hydrogen ion. The nitrogen atom has **four bonding pairs** and no lone pairs, as carbon has in methane.

Option Pyramidal is the shape of ammonia, before the lone pair is used. Option Flat and square would put the pairs only 90° apart. Option Flat and triangular needs only three pairs.
""", "Page 644")

idea("hard", P, "A C=O bond is polar, but a **carbon (IV) oxide** molecule is not polar. Why?",
     "The two equal bonds point in opposite directions and cancel", ["Oxygen and carbon attract electrons equally", "The molecule is V-shaped", "The molecule contains no electrons"], "B", r"""
The molecule is **linear**, so the pull of one oxygen atom balances the pull of the other.

Option Oxygen and carbon attract electrons equally is wrong because oxygen is more electronegative. Option The molecule is V-shaped is wrong, and that shape would make it polar, as in water. Option The molecule contains no electrons is wrong because it has 22.
""", "Page 643")

idea("hard", T, "Four solids were tested. Which one is a **giant covalent** solid?\n\n| Solid | Melting point (°C) | Conducts when solid | Conducts when molten |\n|---|---|---|---|\n| A1 | 114 | No | No |\n| A2 | 1,610 | No | No |\n| A3 | 801 | No | Yes |\n| A4 | 660 | Yes | Yes |",
     "A2", ["A1", "A3", "A4"], "C", r"""
A very **high** melting point with no conduction in either state means strong covalent bonds all through the solid and no free charges.

Option A1 melts at a low temperature, so it is a molecular solid. Option A3 conducts only when molten, so it is ionic. Option A4 conducts as a solid, so it is a metal.
""", "Pages 645-646")

idea("hard", T, "Magnesium oxide melts at about 2,850 °C, but sodium chloride melts at about 800 °C. Both are **ionic**. What is the best explanation?",
     "The ions in magnesium oxide have bigger charges", ["Magnesium oxide is made of molecules", "Magnesium oxide has free electrons", "The ions in magnesium oxide are much larger"], "D", r"""
$\mathrm{Mg^{2+}}$ and $\mathrm{O^{2-}}$ attract each other much more **strongly** than $\mathrm{Na^+}$ and $\mathrm{Cl^-}$. The ions are also smaller, which brings them closer.

Option Magnesium oxide is made of molecules is wrong because it is a giant ionic lattice. Option Magnesium oxide has free electrons is wrong because it does not conduct as a solid. Option The ions in magnesium oxide are much larger is wrong because they are smaller.
""", "Page 646")

idea("hard", T, "In **graphite**, why can the layers slide over each other, although the solid melts only at a very high temperature?",
     "Bonds inside the layers are strong, but forces between the layers are weak", ["Bonds inside the layers are weak, but forces between the layers are strong", "All its bonds are equally weak", "Its layers are made of ions"], "A", r"""
Each carbon atom has three strong covalent bonds **within** its layer. Only van der Waals forces hold one layer to the next.

Option Bonds inside the layers are weak, but forces between the layers are strong is the wrong way round. Option All its bonds are equally weak would give a low melting point. Option Its layers are made of ions is wrong because graphite is pure carbon.
""", "Pages 645-646")

idea("hard", P, "Which molecule has the **largest** bond angle?",
     "[[CO2]]", ["[[CH4]]", "[[BF3]]", "[[H2O]]"], "B", r"""
[[CO2]] is linear, so its bond angle is **180°**, the largest possible.

Option [[CH4]] has angles of 109.5°. Option [[BF3]] has angles of 120°. Option [[H2O]] has an angle of about 105°.
""", "Pages 640-643")

paper.write(sys.argv[1])
