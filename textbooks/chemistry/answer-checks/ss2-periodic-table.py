r"""SS2 Periodic table questions (Essential Chemistry, Chapter 10, pages 178-187).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss2-periodic-table.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Periodic Table")
calc, idea = paper.calc, paper.idea
L, T, Fa = "Periodic law, groups and periods", "Trends in the periodic table", "Families of elements"

# ======================= EASY =======================
idea("easy", L, "In the **modern** periodic table, the elements are arranged in order of increasing what?",
     "Atomic number", ["Relative atomic mass", "Number of neutrons", "Density"], "A", r"""
The modern periodic law says that the properties of the elements repeat regularly with their **atomic number**, the number of protons.

Option Relative atomic mass was used by Mendeleev, before protons were discovered. Option Number of neutrons can differ between atoms of the same element. Option Density does not rise steadily from one element to the next.
""", "Page 178")

idea("easy", Fa, "What are the elements of **Group 7**, such as chlorine and iodine, called?",
     "Halogens", ["Alkali metals", "Noble gases", "Alkaline earth metals"], "B", r"""
Fluorine, chlorine, bromine and iodine are the **halogens**. The name means 'salt makers'.

Option Alkali metals are in Group 1. Option Noble gases are in Group 0. Option Alkaline earth metals are in Group 2.
""", "Page 185")

idea("easy", Fa, "Which of these elements is an **alkali metal**?",
     "Potassium", ["Calcium", "Aluminium", "Iron"], "C", r"""
The alkali metals are in Group 1: lithium, sodium, **potassium**, rubidium and caesium.

Option Calcium is in Group 2. Option Aluminium is in Group 3. Option Iron is a transition metal.
""", "Page 183")

idea("easy", L, "Which scientist left **gaps** in his periodic table for elements that had not been discovered?",
     "Mendeleev", ["Dalton", "Rutherford", "Boyle"], "D", r"""
Dmitri **Mendeleev** predicted the properties of the missing elements. Later, gallium and germanium were found, and they fitted his gaps.

Option Dalton is known for his atomic theory. Option Rutherford discovered the nucleus. Option Boyle is known for a gas law.
""", "Page 178")

idea("easy", L, "Where are the **transition elements** found in the periodic table?",
     "Between Group 2 and Group 3", ["Between Group 6 and Group 7", "To the left of Group 1", "To the right of Group 0"], "A", r"""
Metals such as iron, copper and zinc form a block **between Groups 2 and 3**.

Option Between Group 6 and Group 7 is wrong because these two groups are side by side. Option To the left of Group 1 is wrong because Group 1 is at the left edge. Option To the right of Group 0 is wrong because Group 0 is at the right edge.
""", "Page 179")

idea("easy", T, "What happens to the **size** of the atoms as you go down Group 1?",
     "It increases", ["It decreases", "It stays the same", "It increases, then decreases"], "B", r"""
Each element down the group has **one more electron shell**, so its atoms are bigger.

Option It decreases describes what happens across a period, not down a group. Option It stays the same is wrong because the number of shells changes. Option It increases, then decreases is wrong because a shell is added every time.
""", "Page 182")

idea("easy", Fa, "At room temperature, which halogen is a **liquid**?",
     "Bromine", ["Fluorine", "Chlorine", "Iodine"], "C", r"""
**Bromine** is a reddish-brown liquid. Going down Group 7, the halogens change from gases to a liquid and then to a solid.

Option Fluorine is a pale yellow gas. Option Chlorine is a greenish-yellow gas. Option Iodine is a dark solid.
""", "Page 185")

idea("easy", T, "What is meant by the **ionisation energy** of an element?",
     "The energy needed to remove an electron from its gaseous atom", ["The energy given out when its atom gains an electron", "The energy needed to melt one mole of it", "The energy needed to split its nucleus"], "D", r"""
Ionisation energy is the energy needed to take **one electron** away from an atom in the gas state:

[[Na(g) -> Na^+(g) + e^-]]

Option The energy given out when its atom gains an electron describes electron affinity. Option The energy needed to melt one mole of it is about melting, and no ions are formed. Option The energy needed to split its nucleus is about a nuclear change.
""", "Page 182")

# ======================= MEDIUM =======================
idea("medium", Fa, "Why do lithium, sodium and potassium have **similar** chemical properties?",
     "Their atoms each have one outer electron", ["Their atoms have the same number of shells", "Their atoms are the same size", "Their atoms have the same number of protons"], "A", r"""
Chemical reactions depend on the **outer electrons**. Each atom of these metals has one, and loses it to form a +1 ion.

Option Their atoms have the same number of shells is wrong because they have 2, 3 and 4 shells. Option Their atoms are the same size is wrong because the atoms get bigger down the group. Option Their atoms have the same number of protons is wrong because the atomic numbers are 3, 11 and 19.
""", "Page 183")

idea("medium", T, "Why does the ionisation energy **decrease** down a group?",
     "The outer electron is further from the nucleus", ["The nucleus has fewer protons", "The atoms have more outer electrons", "The atoms have fewer shells"], "B", r"""
Down a group, the outer electron is in a shell further from the nucleus, and the inner shells screen it. It is held **less tightly**, so it is easier to remove.

Option The nucleus has fewer protons is wrong because the number of protons goes up. Option The atoms have more outer electrons is wrong because the number is the same for the whole group. Option The atoms have fewer shells is wrong because a shell is added each time.
""", "Page 182")

idea("medium", Fa, "Which metal reacts **most violently** with cold water?",
     "Caesium", ["Lithium", "Sodium", "Potassium"], "C", r"""
In Group 1, the metals get **more** reactive down the group, because the outer electron is lost more easily. Caesium is the lowest of these four.

Option Lithium is at the top of the group and is the least reactive of the four. Option Sodium comes just below lithium. Option Potassium is more reactive than sodium but less reactive than caesium.
""", "Page 183")

idea("medium", Fa, "Which of these halogens is the strongest **oxidising agent**?",
     "Fluorine", ["Iodine", "Bromine", "Chlorine"], "D", r"""
A halogen oxidises other substances by taking electrons from them. This power gets **weaker down** the group, so fluorine, at the top, is the strongest:

$\mathrm{I_2 < Br_2 < Cl_2 < F_2}$

Option Iodine is the weakest of the four. Option Bromine is stronger than iodine only. Option Chlorine is strong, but it comes below fluorine.
""", "Page 185")

idea("medium", T, "Which of these elements has the **highest** first ionisation energy? (Atomic numbers: Ne = 10, Na = 11, Mg = 12, K = 19)",
     "Neon", ["Sodium", "Magnesium", "Potassium"], "A", r"""
Neon is a noble gas. Its outer shell is full and close to the nucleus, so its electrons are very **hard to remove**.

Option Sodium has a single outer electron that is easily lost. Option Magnesium holds its two outer electrons more tightly than sodium does, but far less tightly than neon. Option Potassium has the lowest value of the four, because its outer electron is furthest from the nucleus.
""", "Pages 181-182")

idea("medium", T, "Going from sodium to chlorine **across Period 3**, the atoms get smaller. Why?",
     "The nucleus has more protons and pulls the same shells in", ["The atoms lose electrons", "The number of shells decreases", "The atoms have fewer neutrons"], "B", r"""
All these atoms have three shells. Each step adds a proton, so the **pull of the nucleus** on the electrons is stronger and the atom is smaller.

Option The atoms lose electrons is wrong because each step adds an electron. Option The number of shells decreases is wrong because it stays at three. Option The atoms have fewer neutrons is wrong because the number of neutrons goes up, and neutrons have no charge to pull on electrons.
""", "Page 182")

idea("medium", Fa, "Which two properties are typical of **transition metals**?",
     "Coloured compounds and variable oxidation states", ["Low density and one outer electron", "Colourless compounds and one oxidation state", "Low melting points and no reaction with acids"], "C", r"""
Transition metals form **coloured** compounds, such as blue copper (II) salts. They also show **more than one** oxidation state, such as iron (II) and iron (III).

Option Low density and one outer electron describes the alkali metals. Option Colourless compounds and one oxidation state fits Groups 1 and 2. Option Low melting points and no reaction with acids is wrong because most of them melt at high temperatures, and iron, for example, reacts with dilute acids.
""", "Page 186")

idea("medium", Fa, "Chlorine is bubbled into a colourless solution of **potassium bromide**. The solution turns reddish-brown. Why?",
     "Chlorine displaces bromine from the solution", ["Chlorine dissolves without reacting", "Potassium metal is formed", "Bromide ions turn into chloride ions"], "D", r"""
Chlorine is above bromine in Group 7, so it is **more reactive** and takes electrons from the bromide ions:

[[Cl2(g) + 2KBr(aq) -> 2KCl(aq) + Br2(aq)]]

The reddish-brown colour is bromine.

Option Chlorine dissolves without reacting would give only a pale green solution. Option Potassium metal is formed is wrong because potassium stays as [[K^+]] ions. Option Bromide ions turn into chloride ions is wrong because one element can't change into another in a chemical reaction.
""", "Page 185")

idea("medium", L, "An element forms an ion $X^{2+}$ with the electron configuration 2, 8. Where is **X** in the periodic table?",
     "Group 2, Period 3", ["Group 0, Period 2", "Group 2, Period 2", "Group 6, Period 2"], "A", r"""
The atom has lost 2 electrons, so the neutral atom has $10 + 2 = 12$ electrons: 2, 8, 2.

It has 2 outer electrons (**Group 2**) and 3 shells (**Period 3**). It is magnesium.

Option Group 0, Period 2 is the place of neon, which has the same configuration as the ion, not the atom. Option Group 2, Period 2 counts only the shells left in the ion. Option Group 6, Period 2 takes 2 electrons away from the ion instead of adding them back.
""", "Pages 179-183")

idea("medium", T, "The oxides of Period 3 are [[Na2O]], [[MgO]], [[Al2O3]], [[SiO2]], [[P4O10]], [[SO3]] and [[Cl2O7]]. How do they change from **left to right**?",
     "From basic, through amphoteric, to acidic", ["From acidic, through amphoteric, to basic", "From basic to neutral only", "They are all acidic"], "B", r"""
Metals on the left form **basic** oxides. Aluminium oxide is **amphoteric**. Non-metals on the right form **acidic** oxides.

Option From acidic, through amphoteric, to basic is the wrong way round, because sodium oxide is a strong base. Option From basic to neutral only is wrong because [[SO3]] and water form a strong acid. Option They are all acidic is wrong because [[Na2O]] and [[MgO]] neutralise acids.
""", "Pages 183-185; WAEC syllabus")

idea("medium", L, "Why did Moseley's work lead to the periodic table being arranged by **atomic number**?",
     "It put every element in the group that fits its properties", ["It showed that all atoms have the same mass", "It proved that there are only 92 elements", "It showed that isotopes are different elements"], "C", r"""
With relative atomic mass, some elements were in the wrong place. For example, argon (40) is heavier than potassium (39), but it must come **before** it. Atomic numbers 18 and 19 put them right.

Option It showed that all atoms have the same mass is false. Option It proved that there are only 92 elements is wrong because heavier elements have been made. Option It showed that isotopes are different elements is wrong because isotopes have the same atomic number, so they share one place in the table.
""", "Pages 178-181")

# ======================= HARD =======================
idea("hard", T, "Three ions have the **same** electron configuration: [[O^2-]], [[Na^+]] and [[Mg^2+]]. What is the order of **increasing** size? (Atomic numbers: O = 8, Na = 11, Mg = 12)",
     "[[Mg^2+]], [[Na^+]], [[O^2-]]", ["[[O^2-]], [[Na^+]], [[Mg^2+]]", "[[Na^+]], [[Mg^2+]], [[O^2-]]", "[[Mg^2+]], [[O^2-]], [[Na^+]]"], "D", r"""
Each ion has 10 electrons (2, 8). The more **protons** there are, the more tightly the electrons are held and the smaller the ion. Magnesium has 12 protons, sodium 11 and oxygen 8.

Option [[O^2-]], [[Na^+]], [[Mg^2+]] is the order of **decreasing** size. Option [[Na^+]], [[Mg^2+]], [[O^2-]] puts [[Na^+]] first, but it has fewer protons than [[Mg^2+]]. Option [[Mg^2+]], [[O^2-]], [[Na^+]] puts [[O^2-]] in the middle, but it has the fewest protons.
""", "Page 182")

idea("hard", T, "The first four ionisation energies of element Q, in kJ/mol, are 578, 1,817, 2,745 and 11,577. Which **group** is Q in?",
     "Group 3", ["Group 1", "Group 2", "Group 4"], "A", r"""
There is a very big jump between the **third** and fourth values. The fourth electron comes from a full inner shell, so Q has 3 outer electrons.

Option Group 1 would need the big jump after the first value. Option Group 2 would need it after the second value. Option Group 4 would need it after the fourth value.
""", "Page 182; JAMB syllabus")

idea("hard", Fa, "**Astatine** is just below iodine in Group 7. What would you expect it to be like?",
     "A dark solid that is less reactive than iodine", ["A pale gas that is more reactive than iodine", "A reddish liquid that is as reactive as bromine", "A dark solid that displaces iodine from its salts"], "B", r"""
Down Group 7, the elements get **darker**, their melting points rise and they become **less reactive**. Astatine continues these trends.

Option A pale gas that is more reactive than iodine describes the top of the group. Option A reddish liquid that is as reactive as bromine describes bromine itself. Option A dark solid that displaces iodine from its salts is wrong because a less reactive halogen can't displace a more reactive one.
""", "Page 185")

idea("hard", T, "Silicon melts at 1,410 °C, but sulphur, in the same period, melts at only 115 °C. What is the best explanation?",
     "Silicon is a giant structure, but sulphur is made of small molecules", ["Silicon atoms are much heavier than sulphur atoms", "Silicon has ionic bonds, but sulphur has covalent bonds", "Sulphur atoms are held together by metallic bonds"], "C", r"""
To melt silicon, strong **covalent bonds** all through the structure must be broken. To melt sulphur, only the weak forces between its [[S8]] molecules are overcome.

Option Silicon atoms are much heavier than sulphur atoms is wrong because silicon is slightly lighter (28 and 32). Option Silicon has ionic bonds, but sulphur has covalent bonds is wrong because silicon is also covalent. Option Sulphur atoms are held together by metallic bonds is wrong because sulphur is a non-metal.
""", "Page 182")

idea("hard", Fa, "**Beryllium** is in Group 2, but its oxide reacts with acids and also with alkalis. Which element does it resemble in this way?",
     "Aluminium", ["Magnesium", "Lithium", "Sodium"], "D", r"""
Beryllium oxide is amphoteric, like [[Al2O3]]. This is a **diagonal relationship**: an element in Period 2 is like the one below it and one place to the right.

Option Magnesium is directly below beryllium, but its oxide is only basic. Option Lithium has the diagonal relationship with magnesium. Option Sodium is in Group 1, and its oxide is strongly basic.
""", "Pages 186-187")

idea("hard", L, "Element X is in Group 3 and element Y is in Group 6. What is the formula of the compound they form?",
     "$X_2Y_3$", ["$XY_2$", "$X_3Y_2$", "$X_3Y_6$"], "A", r"""
X loses 3 electrons and forms $X^{3+}$. Y gains $8 - 6 = 2$ electrons and forms $Y^{2-}$.

The charges balance with two $X^{3+}$ (+6) and three $Y^{2-}$ (-6): $X_2Y_3$.

Option $XY_2$ divides the group numbers and doesn't use the charges. Option $X_3Y_2$ has the numbers the wrong way round. Option $X_3Y_6$ just copies the group numbers.
""", "Page 179")

idea("hard", T, "Which of these atoms has the greatest attraction for the **shared electrons** in a covalent bond?",
     "Fluorine", ["Chlorine", "Oxygen", "Nitrogen"], "B", r"""
This attraction is called **electronegativity**. It increases across a period and decreases down a group, so it is highest at the top right of the table. Noble gases are left out because they rarely form bonds.

Option Chlorine is below fluorine, so its shared electrons are further from the nucleus. Option Oxygen is one place to the left of fluorine and has one proton fewer. Option Nitrogen is two places to the left of fluorine.
""", "Page 182")

paper.write(sys.argv[1])
