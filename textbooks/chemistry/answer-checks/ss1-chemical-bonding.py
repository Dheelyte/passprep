r"""SS1 Chemical bonding and the first twenty elements questions (Essential Chemistry, Chapter 5, pages 88-99).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss1-chemical-bonding.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Chemical Bonding")
calc, idea = paper.calc, paper.idea
I, C, M, H = "Ionic bonding", "Covalent and coordinate bonding", "Metallic bonding", "Hydrogen bonds and van der Waals forces"
P = "Periodic Table / Periodic law, groups and periods"

# ======================= EASY =======================
idea("easy", I, "How is an **ionic** (electrovalent) bond formed?",
     "Electrons pass from a metal atom to a non-metal atom", ["Two atoms share a pair of electrons", "Metal ions are held together by free electrons", "Protons pass from one atom to another"], "A", r"""
The metal atom **gives** electrons and becomes a positive ion. The non-metal atom takes them and becomes a negative ion. The opposite charges attract.

Option Two atoms share a pair of electrons describes a covalent bond. Option Metal ions are held together by free electrons describes a metallic bond. Option Protons pass from one atom to another never happens in a chemical reaction.
""", "Page 90")

calc("easy", P, "The electron configuration of an element is 2, 8, 1. In which **period** of the periodic table is it?",
     "3", ["1", "2", "11"], "B", r"""
The period number is the number of **shells** that hold electrons. Here there are 3.

Option 1 is the group number, which is the number of outer electrons. Option 2 is the number of electrons in the first shell. Option 11 is the atomic number.
""", F(len(shells(11).split(", "))), [F(1), F(2), F(11)])

idea("easy", C, "Which type of bond joins the two atoms in a hydrogen molecule, [[H2]]?",
     "Covalent", ["Ionic", "Metallic", "Hydrogen bond"], "C", r"""
Each hydrogen atom has one electron. The two atoms **share** the pair, so both have a full first shell. This is a covalent bond.

Option Ionic is wrong because the atoms are the same, so neither takes the other's electron. Option Metallic is found only in metals. Option Hydrogen bond is a weak force **between** molecules such as water. It does not hold the atoms of [[H2]] together.
""", "Page 92")

idea("easy", P, "Why are neon and argon so **unreactive**?",
     "Their outer shells are full", ["They are gases", "They have no electrons", "They have one outer electron"], "D", r"""
Both have eight electrons in the outer shell, which is a very stable arrangement. They don't need to gain, lose or share electrons.

Option They are gases is not the reason, because chlorine is a gas and is very reactive. Option They have no electrons is wrong because every neutral atom has electrons. Option They have one outer electron describes the very reactive alkali metals.
""", "Pages 89-90")

calc("easy", C, "How many electrons are shared in one **double** covalent bond?",
     "4", ["2", "6", "8"], "A", r"""
One covalent bond is one shared pair, which is 2 electrons. A double bond is two shared pairs:

$2 \times 2 = 4$

Option 2 is the number in a single bond. Option 6 is the number in a triple bond. Option 8 is the number in a full outer shell.
""", F(4), [F(2), F(6), F(8)])

idea("easy", M, "In which of these substances are the particles held together by **metallic** bonds?",
     "Copper", ["Sodium chloride", "Water", "Diamond"], "B", r"""
**Copper** is a metal. Its positive ions are held together by a cloud of free electrons.

Option Sodium chloride has ionic bonds. Option Water has covalent bonds inside its molecules. Option Diamond has covalent bonds between its carbon atoms.
""", "Pages 97-98")

idea("easy", I, "Which of these compounds is **ionic**?",
     "[[MgO]]", ["[[CO2]]", "[[NH3]]", "[[CH4]]"], "C", r"""
Magnesium is a metal and oxygen is a non-metal, so electrons are transferred and ions are formed.

Option [[CO2]], Option [[NH3]] and Option [[CH4]] contain only non-metals, so their atoms share electrons. They are covalent.
""", "Pages 90-93")

idea("easy", P, "What is a **vertical column** of elements in the periodic table called?",
     "A group", ["A period", "A shell", "An isotope"], "D", r"""
Elements in the same **group** have the same number of outer electrons, so they have similar properties.

Option A period is a horizontal row. Option A shell is a layer of electrons in an atom. Option An isotope is an atom of the same element with a different mass number.
""", "Page 88")

# ======================= MEDIUM =======================
idea("medium", I, "Element X has atomic number 12 and element Y has atomic number 9. What is the formula of the compound they form?",
     r"$\mathrm{XY_2}$", [r"$\mathrm{XY}$", r"$\mathrm{X_2Y}$", r"$\mathrm{X_2Y_3}$"], "A", r"""
X is 2, 8, 2, so it loses **two** electrons. Y is 2, 7, so each atom gains only **one**. Two Y atoms are needed for each X.

Option $\mathrm{XY}$ leaves one of X's electrons with nowhere to go. Option $\mathrm{X_2Y}$ has the numbers the wrong way round. Option $\mathrm{X_2Y_3}$ would need X with a valency of 3 and Y with a valency of 2.
""", "Pages 90-91")

idea("medium", I, "Solid sodium chloride does not conduct electricity, but **molten** sodium chloride does. Why?",
     "The ions are free to move when it melts", ["The electrons are free to move when it melts", "The solid contains no ions", "It turns into sodium metal when it melts"], "B", r"""
In the solid, the ions are held in fixed places. When it melts, they are **free to move** and carry the current.

Option The electrons are free to move when it melts describes a metal. In molten salt, the ions carry the charge. Option The solid contains no ions is wrong because the solid is made of ions. Option It turns into sodium metal when it melts is wrong because melting is only a change of state.
""", "Page 92")

idea("medium", C, "An ammonia molecule joins with a hydrogen ion: [[NH3 + H^+ -> NH4^+]]. Which atom supplies the electrons for the **new** bond?",
     "The nitrogen atom supplies both", ["The nitrogen atom and the hydrogen ion supply one each", "The hydrogen ion supplies both", "Another ammonia molecule supplies both"], "C", r"""
The nitrogen atom has a **lone pair**. The ion [[H^+]] has no electrons at all, so nitrogen supplies both. This is a coordinate (dative) bond.

Option The nitrogen atom and the hydrogen ion supply one each describes an ordinary covalent bond. Option The hydrogen ion supplies both is wrong because it has none to give. Option Another ammonia molecule supplies both is wrong because only one ammonia molecule takes part.
""", "Page 95")

idea("medium", H, "Water boils at 100 °C, but hydrogen sulphide, [[H2S]], boils at about -60 °C. What is the main reason?",
     "Water molecules are held together by hydrogen bonds", ["Water molecules are heavier", "The bonds inside a water molecule are weak", "Water is an ionic compound"], "D", r"""
Oxygen attracts electrons strongly, so water molecules form **hydrogen bonds** with each other. These take extra energy to break. Sulphur does not attract electrons strongly enough to do this.

Option Water molecules are heavier is wrong because [[H2O]] is 18 and [[H2S]] is 34. Option The bonds inside a water molecule are weak is wrong because they are strong, and they don't break when water boils. Option Water is an ionic compound is wrong because it is covalent.
""", "Pages 96-97")

idea("medium", M, "Why do **metals** conduct electricity well?",
     "They contain electrons that are free to move", ["They contain protons that are free to move", "Their positive ions move from end to end", "Their atoms are joined by shared pairs of electrons"], "A", r"""
The outer electrons of metal atoms form a cloud that moves through the whole piece of metal. These **free electrons** carry the current.

Option They contain protons that are free to move is wrong because protons stay in the nucleus. Option Their positive ions move from end to end is wrong because the ions of a solid stay in place. Option Their atoms are joined by shared pairs of electrons describes covalent substances, and most of these don't conduct.
""", "Page 97")

calc("medium", C, "How many **lone pairs** of electrons are on the oxygen atom in a water molecule? (Atomic number of oxygen = 8)",
     "2", ["4", "1", "6"], "B", r"""
Oxygen is 2, 6. It uses 2 of its 6 outer electrons to bond with the two hydrogen atoms. The other 4 make **2** lone pairs.

Option 4 counts the electrons, not the pairs. Option 1 is the number in ammonia. Option 6 is the number of outer electrons of the oxygen atom.
""", F((6 - 2) // 2), [F(4), F(1), F(6)])

idea("medium", C, "Which of these molecules contains a **triple** bond?",
     "[[N2]]", ["[[O2]]", "[[Cl2]]", "[[H2]]"], "C", r"""
A nitrogen atom has 5 outer electrons and needs 3 more. Each atom shares **three**, giving three shared pairs.

Option [[O2]] has a double bond, because each oxygen atom needs 2 more electrons. Option [[Cl2]] has a single bond. Option [[H2]] also has a single bond.
""", "Page 94")

idea("medium", C, "Carbon (IV) oxide and methane are gases at room temperature. Why do simple covalent compounds like these have **low** boiling points?",
     "The forces between their molecules are weak", ["Their covalent bonds are weak", "They contain free electrons", "They are made of ions"], "D", r"""
To boil these substances, only the weak forces **between** the molecules have to be overcome. The molecules themselves don't break up.

Option Their covalent bonds are weak is wrong because the bonds inside the molecules are strong and don't break on boiling. Option They contain free electrons describes metals. Option They are made of ions describes ionic compounds, which have high boiling points.
""", "Page 94")

idea("medium", P, "How do the elements change from left to right **across** Period 3, from sodium to chlorine?",
     "From metals to non-metals", ["From non-metals to metals", "The number of shells increases", "The number of outer electrons decreases"], "A", r"""
Sodium, magnesium and aluminium are metals. Silicon is in between. Phosphorus, sulphur and chlorine are **non-metals**.

Option From non-metals to metals is the change in the wrong direction. Option The number of shells increases is what happens **down** a group. Across a period it stays the same. Option The number of outer electrons decreases is wrong because it goes up from 1 to 7.
""", "Page 88")

idea("medium", P, "An element has the electron configuration 2, 8, 6. Where is it in the periodic table?",
     "Group 6, Period 3", ["Group 3, Period 6", "Group 6, Period 2", "Group 2, Period 3"], "B", r"""
Outer electrons = 6, so it is in **Group 6**. Shells = 3, so it is in **Period 3**. The element is sulphur.

Option Group 3, Period 6 swaps the two. Option Group 6, Period 2 is oxygen, which is 2, 6. Option Group 2, Period 3 uses the electrons in the first shell for the group. It is magnesium.
""", "Pages 88-89")

idea("medium", M, "Why can a metal such as aluminium be hammered into thin sheets **without breaking**?",
     "Its layers of ions can slide while the electrons still hold them", ["Its ions are not attracted to anything", "Its molecules are held by weak forces", "Its ions have different charges that repel each other"], "C", r"""
When the metal is hit, the layers of positive ions **slide** over each other. The cloud of free electrons moves too and keeps holding them together.

Option Its ions are not attracted to anything is wrong because they are strongly attracted to the electrons. Option Its molecules are held by weak forces is wrong because metals are not made of molecules. Option Its ions have different charges that repel each other is wrong because the ions of a pure metal are all alike.
""", "Page 97")

# ======================= HARD =======================
idea("hard", H, "At room temperature, chlorine is a gas, bromine is a liquid and iodine is a solid. What is the best explanation?",
     "Van der Waals forces get stronger as the molecules get more electrons", ["The covalent bonds inside the molecules get stronger", "Hydrogen bonds form between the bigger molecules", "The bonding changes from covalent to ionic"], "D", r"""
All three are made of separate molecules held by van der Waals forces. The **more electrons** a molecule has, the stronger these forces are, so more heat is needed to separate the molecules.

Option The covalent bonds inside the molecules get stronger is wrong because they get weaker from chlorine to iodine, and they don't break on melting or boiling. Option Hydrogen bonds form between the bigger molecules is wrong because there is no hydrogen. Option The bonding changes from covalent to ionic is wrong because all three are covalent.
""", "Page 98")

idea("hard", I, "Solid W melts at about 2,800 °C. It does **not** conduct electricity when solid, but it conducts when molten. Which substance could W be?",
     "Magnesium oxide", ["Copper", "Iodine", "Diamond"], "A", r"""
A very high melting point, with conduction only when molten, shows an **ionic** compound. In magnesium oxide, the ions have charges of 2+ and 2−, so they attract each other very strongly.

Option Copper conducts when solid too. Option Iodine melts at only 114 °C and never conducts well. Option Diamond has a very high melting point but has no ions, so it does not conduct.
""", "Pages 92-98")

calc("hard", C, "How many electrons are **shared** altogether in one molecule of carbon (IV) oxide, [[CO2]]?",
     "8", ["4", "16", "6"], "B", r"""
Carbon has 4 outer electrons and needs 4 more. It forms a **double bond** with each oxygen atom, O=C=O.

Two double bonds are 4 shared pairs, or 8 electrons.

Option 4 is the number of shared pairs, or the electrons in one double bond. Option 16 is the number of all the outer electrons in the molecule ($4 + 6 + 6$). Option 6 is the number of outer electrons of one oxygen atom.
""", F(2 * 2 * 2), [F(4), F(4 + 6 + 6), F(6)])

idea("hard", C, "Which types of bond are present in solid **ammonium chloride**, [[NH4Cl]]?",
     "Ionic, covalent and coordinate", ["Ionic only", "Covalent only", "Ionic and metallic"], "C", r"""
The solid is made of [[NH4^+]] and [[Cl^-]] ions, held by **ionic** bonds. Inside each [[NH4^+]] ion, three hydrogen atoms are joined by **covalent** bonds and the fourth by a **coordinate** bond.

Option Ionic only forgets the bonds inside the ammonium ion. Option Covalent only forgets the attraction between the two ions. Option Ionic and metallic is wrong because no metal is present.
""", "Pages 95 and 98")

idea("hard", M, "Magnesium melts at 650 °C but sodium melts at only 98 °C. Which statement best explains this?",
     "Each magnesium atom gives two electrons to the electron cloud", ["Magnesium atoms are held by hydrogen bonds", "Magnesium atoms share pairs of electrons to form molecules", "Sodium is an ionic compound"], "D", r"""
Sodium gives one electron per atom and forms 1+ ions. Magnesium gives **two** and forms 2+ ions, so the attraction between its ions and the electron cloud is much stronger.

Option Magnesium atoms are held by hydrogen bonds is wrong because there is no hydrogen in the metal. Option Magnesium atoms share pairs of electrons to form molecules is wrong because metals don't form molecules. Option Sodium is an ionic compound is wrong because it is a metal and an element.
""", "Pages 97-98")

idea("hard", H, "Ice **floats** on water because it is less dense. What makes ice less dense?",
     "Hydrogen bonds hold the molecules in an open pattern", ["The molecules get lighter when water freezes", "The hydrogen bonds break when water freezes", "The atoms inside each molecule move far apart"], "A", r"""
In ice, each water molecule is held by hydrogen bonds to four others in an **open** pattern with empty spaces. In the liquid, the molecules pack more closely.

Option The molecules get lighter when water freezes is wrong because a water molecule always has the same mass. Option The hydrogen bonds break when water freezes is wrong because more of them form. Option The atoms inside each molecule move far apart is wrong because the molecules themselves don't change size.
""", "Pages 96-97")

idea("hard", P, "Rubidium (Rb) is just below potassium in Group 1. Which formula would you expect for **rubidium oxide**?",
     r"$\mathrm{Rb_2O}$", [r"$\mathrm{RbO}$", r"$\mathrm{RbO_2}$", r"$\mathrm{Rb_2O_3}$"], "B", r"""
Elements in the same group have the same number of outer electrons, so they form compounds with similar formulas. Potassium oxide is [[K2O]], so rubidium oxide is $\mathrm{Rb_2O}$.

Option $\mathrm{RbO}$ is the pattern for Group 2, such as [[MgO]]. Option $\mathrm{RbO_2}$ is the pattern for Group 4, such as [[CO2]]. Option $\mathrm{Rb_2O_3}$ is the pattern for Group 3, such as [[Al2O3]].
""", "Pages 88-89")

paper.write(sys.argv[1])
