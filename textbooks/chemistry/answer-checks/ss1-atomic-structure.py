r"""SS1 Atomic structure questions (Essential Chemistry, Chapter 3, pages 53-60).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss1-atomic-structure.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Atomic Structure")
calc, idea = paper.calc, paper.idea
P, N, R, C, M = "Atoms, molecules and ions", "Atomic number, mass number and isotopes", "Relative atomic and molecular mass", "Electron configuration", "Models of the atom"
iso = lambda a, z, s: rf"$\mathrm{{^{{{a}}}_{{{z}}}{s}}}$"

# ======================= EASY =======================
idea("easy", P, "Which statement about **neutrons** is true?",
     "They have no electric charge", ["They have a positive charge", "They move round the nucleus in shells", "They have almost no mass"], "A", r"""
A neutron is **neutral**, which is how it got its name. It is found in the nucleus and has about the same mass as a proton.

Option They have a positive charge describes protons. Option They move round the nucleus in shells describes electrons. Option They have almost no mass also describes electrons.
""", "Page 56")

idea("easy", P, "The formula of ozone is [[O3]]. What is its **atomicity**?",
     "3", ["2", "1", "4"], "B", r"""
Atomicity is the number of atoms in **one molecule**. The small 3 in [[O3]] shows three atoms.

Option 2 is the atomicity of ordinary oxygen, [[O2]]. Option 1 is for gases such as helium, whose atoms stay single. Option 4 is the atomicity of phosphorus, [[P4]].
""", "Page 54")

idea("easy", P, "How does an atom become a **positive** ion?",
     "It loses one or more electrons", ["It gains one or more electrons", "It gains one or more protons", "It loses one or more neutrons"], "C", r"""
An atom has equal numbers of protons and electrons. When it **loses electrons**, it has more protons than electrons, so its charge is positive.

Option It gains one or more electrons makes a negative ion. Option It gains one or more protons would make it a different element, and this does not happen in chemical reactions. Option It loses one or more neutrons does not change the charge, because neutrons have none.
""", "Page 55")

calc("easy", N, "An atom of phosphorus has 15 protons, 16 neutrons and 15 electrons. What is its **atomic number**?",
     "15", ["16", "31", "46"], "D", r"""
The atomic number is the number of **protons**, which is 15.

Option 16 is the number of neutrons. Option 31 is the mass number (protons + neutrons). Option 46 adds all three kinds of particle.
""", F(15), [F(16), F(31), F(46)])

calc("easy", C, "The atomic number of magnesium is 12. What is its electron configuration?",
     "2, 8, 2", ["2, 10", "8, 4", "2, 6, 4"], "A", r"""
The first shell holds up to 2 electrons and the second up to 8. That uses 10, and the last 2 go into the third shell: **2, 8, 2**.

Option 2, 10 puts too many electrons into the second shell. Option 8, 4 puts too many into the first shell. Option 2, 6, 4 starts the third shell before the second is full.
""", shells(12), ["2, 10", "8, 4", "2, 6, 4"])

idea("easy", M, "How does the mass of an electron compare with the mass of a proton?",
     "It is about 1,840 times smaller", ["It is about 1,840 times bigger", "It is the same", "It is half as big"], "B", r"""
An electron has only about $\dfrac{1}{1840}$ of the mass of a proton. This is why almost all the mass of an atom is in its nucleus.

Option It is about 1,840 times bigger has the two particles the wrong way round. Option It is the same is true of the neutron, not the electron. Option It is half as big is wrong because electrons are far lighter than that.
""", "Pages 56-57")

idea("easy", N, "Isotopes of the same element have different numbers of what?",
     "Neutrons", ["Protons", "Electrons", "Shells"], "C", r"""
Isotopes have the same atomic number but different mass numbers. The difference is in the number of **neutrons**.

Option Protons must be the same, because the number of protons decides which element it is. Option Electrons are the same in neutral atoms of one element. Option Shells are the same, because the electrons are arranged in the same way.
""", "Page 58")

idea("easy", M, "Which scientist stated in 1808 that all matter is made of tiny particles called atoms that **can't be divided**?",
     "John Dalton", ["Ernest Rutherford", "Niels Bohr", "J. J. Thomson"], "D", r"""
**John Dalton** put forward the first modern atomic theory in 1808.

Option Ernest Rutherford found the nucleus. Option Niels Bohr showed that electrons move in fixed shells. Option J. J. Thomson discovered the electron, which showed that atoms do have smaller parts.
""", "Page 55")

# ======================= MEDIUM =======================
calc("medium", N, "How many **neutrons** are in one atom of " + iso(39, 19, "K") + "?",
     "20", ["39", "19", "58"], "A", r"""
Neutrons = mass number − atomic number $= 39 - 19 = 20$

Option 39 is the mass number. Option 19 is the number of protons. Option 58 adds the two numbers.
""", F(39 - Z["K"]), [F(39), F(19), F(58)])

calc("medium", P, "The atomic number of sulphur is 16. How many electrons are in a sulphide ion, [[S^2-]]?",
     "18", ["16", "14", "32"], "B", r"""
A sulphur atom has 16 electrons. The charge of 2− means that it has **gained** two:

$16 + 2 = 18$

Option 16 is the number in the neutral atom. Option 14 takes two away, which would give a charge of 2+. Option 32 is the relative atomic mass of sulphur.
""", F(Z["S"] + 2), [F(16), F(14), F(32)])

idea("medium", M, "Which of Dalton's statements was shown to be wrong by the discovery of **isotopes**?",
     "All atoms of an element are exactly alike", ["Atoms can't be divided", "Atoms combine in small whole-number ratios", "Atoms can't be created or destroyed"], "C", r"""
Isotopes are atoms of the **same element** with different masses, so atoms of one element are not all alike.

Option Atoms can't be divided was shown to be wrong by the discovery of electrons and protons. Option Atoms combine in small whole-number ratios still holds for simple compounds. Option Atoms can't be created or destroyed still holds for chemical reactions. Only nuclear reactions break it.
""", "Pages 55-56")

calc("medium", P, "A particle has 12 protons, 12 neutrons and 10 electrons. What is its charge?",
     "+2", ["-2", "0", "+12"], "D", r"""
Charge = protons − electrons $= 12 - 10 = +2$

This is the magnesium ion, [[Mg^2+]].

Option -2 takes the protons from the electrons. Option 0 compares the protons with the neutrons, which have no charge. Option +12 counts only the protons.
""", "+2", ["-2", "0", "+12"])

idea("medium", C, "Argon has the electron configuration 2, 8, 8. Which ion has the **same** configuration? (Atomic numbers: O = 8, Na = 11, Mg = 12, Ca = 20)",
     "[[Ca^2+]]", ["[[Mg^2+]]", "[[Na^+]]", "[[O^2-]]"], "A", r"""
A calcium atom is 2, 8, 8, 2. When it loses its two outer electrons, 2, 8, 8 is left.

Option [[Mg^2+]] is 2, 8, like neon. Option [[Na^+]] is also 2, 8. Option [[O^2-]] has gained two electrons and is 2, 8 too.
""", "Page 58")

idea("medium", M, "When Rutherford's team fired alpha particles at thin gold foil, most of them went **straight through**. What did this show?",
     "An atom is mostly empty space", ["An atom is a solid ball", "The nucleus has a negative charge", "Electrons are heavier than protons"], "B", r"""
Most particles met nothing in their way, so most of the atom must be **empty space**. The few that bounced back had met a tiny, heavy nucleus.

Option An atom is a solid ball is wrong because solid balls would have stopped the particles or thrown them back. Option The nucleus has a negative charge is wrong because it pushed the positive alpha particles away, so it is positive. Option Electrons are heavier than protons is wrong because they are much lighter.
""", "Page 56")

calc("medium", N, "How many particles are in the **nucleus** of " + iso(27, 13, "Al") + "?",
     "27", ["13", "14", "40"], "C", r"""
The nucleus holds the protons and the neutrons. The mass number, 27, counts both.

Option 13 counts only the protons. Option 14 counts only the neutrons. Option 40 adds the atomic number to the mass number, so it counts the protons twice.
""", F(27), [F(13), F(14), F(40)])

calc("medium", R, "Natural boron is 20% boron-10 and 80% boron-11. What is the relative atomic mass of boron?",
     "10.8", ["10.5", "10.2", "11"], "D", r"""
$\dfrac{(20 \times 10) + (80 \times 11)}{100} = \dfrac{200 + 880}{100} = 10.8$

Option 10.5 takes the plain average of 10 and 11. Option 10.2 swaps the two percentages. Option 11 uses only the more common isotope.
""", F(20 * 10 + 80 * 11, 100), [F(21, 2), F(80 * 10 + 20 * 11, 100), F(11)])

calc("medium", C, "The atomic number of phosphorus is 15. How many more electrons does a phosphorus atom need to have **eight** in its outer shell?",
     "3", ["5", "8", "2"], "A", r"""
The configuration is 2, 8, 5. The outer shell has 5 electrons, so it needs $8 - 5 = 3$ more.

Option 5 is the number already in the outer shell. Option 8 is the number in a full outer shell. Option 2 is the number in the first shell.
""", F(8 - int(shells(15).split(", ")[-1])), [F(5), F(8), F(2)])

idea("medium", N, "What are " + iso(14, 6, "C") + " and " + iso(14, 7, "N") + " to each other?",
     "Isobars", ["Isotopes", "Allotropes", "Ions"], "B", r"""
**Isobars** are atoms of different elements with the same mass number. Here both mass numbers are 14, but the atomic numbers are 6 and 7.

Option Isotopes have the same atomic number and different mass numbers, which is the other way round. Option Allotropes are different forms of one element, such as diamond and graphite. Option Ions carry a charge, and no charge is shown here.
""", "Page 60")

idea("medium", N, "Why do " + iso(35, 17, "Cl") + " and " + iso(37, 17, "Cl") + " take part in the **same** chemical reactions?",
     "They have the same electron configuration", ["They have the same mass", "They have the same number of neutrons", "They have the same density"], "C", r"""
Chemical reactions depend on the **electrons**. Both atoms have 17 electrons, arranged 2, 8, 7.

Option They have the same mass is wrong because the mass numbers are 35 and 37. Option They have the same number of neutrons is wrong because they have 18 and 20. Option They have the same density is wrong because the heavier isotope gives a slightly denser gas. Density is also a physical property, not a chemical one.
""", "Pages 58-59")

# ======================= HARD =======================
calc("hard", N, "The ion [[X^3+]]".replace("[[X^3+]]", r"$\mathrm{X^{3+}}$") + " contains 10 electrons and 14 neutrons. What is the **mass number** of X?",
     "27", ["24", "21", "37"], "D", r"""
The atom lost 3 electrons to form the ion, so it had $10 + 3 = 13$ electrons. It therefore has 13 protons.

Mass number $= 13 + 14 = 27$

Option 24 adds the electrons of the ion to the neutrons. Option 21 takes 3 away from 10 instead of adding it. Option 37 adds the electrons as well as the protons and neutrons.
""", F(10 + 3 + 14), [F(10 + 14), F(10 - 3 + 14), F(13 + 10 + 14)])

calc("hard", R, "An element has a relative atomic mass of 69.8. It has only two isotopes, with mass numbers 69 and 71. What percentage of its atoms are the **lighter** isotope?",
     r"$60\%$", [r"$40\%$", r"$80\%$", r"$50\%$"], "A", r"""
Let $x\%$ of the atoms have mass number 69.

$69x + 71(100 - x) = 69.8 \times 100$

$7{,}100 - 2x = 6{,}980$, so $x = 60$

Option $40\%$ is the share of the heavier isotope. Option $80\%$ is only a guess from the .8 in 69.8. Option $50\%$ would give a relative atomic mass of 70.
""", Q((7100 - 6980) / F(2), "%"), [Q(40, "%"), Q(80, "%"), Q(50, "%")])

calc("hard", C, "Element Y forms the ion " + r"$\mathrm{Y^{2+}}$" + ", which has the electron configuration 2, 8, 8. What is the configuration of a **neutral** atom of Y?",
     "2, 8, 8, 2", ["2, 8, 6", "2, 8, 8", "2, 8, 2"], "B", r"""
The charge of 2+ shows that the atom **lost** two electrons. Put them back in a new outer shell: 2, 8, 8, 2.

Option 2, 8, 6 takes two electrons away again. An atom like that would gain two electrons and form a 2− ion. Option 2, 8, 8 is the ion itself. Option 2, 8, 2 is magnesium, and its ion is 2, 8.
""", shells(20), [shells(16), shells(20, 2), shells(12)])

idea("hard", M, "In **Bohr's** model of the atom, when does an atom give out light?",
     "When an electron drops to a lower energy level", ["When an electron jumps to a higher energy level", "When an electron stays in the same energy level", "When a proton leaves the nucleus"], "C", r"""
An electron in a higher level has more energy. When it **drops** to a lower level, the atom gives out the difference as light.

Option When an electron jumps to a higher energy level is wrong because the atom must take in energy for this. Option When an electron stays in the same energy level is wrong because the energy does not change. Option When a proton leaves the nucleus is wrong because that is a nuclear change, not a move between shells.
""", "Page 57; WAEC syllabus 1(b)")

idea("hard", P, "Which of these is a **negative** ion with a mass number of 16?",
     "8 protons, 8 neutrons, 10 electrons", ["8 protons, 8 neutrons, 8 electrons", "10 protons, 6 neutrons, 8 electrons", "8 protons, 10 neutrons, 10 electrons"], "D", r"""
A negative ion has more electrons than protons. The mass number is protons + neutrons.

For 8 protons, 8 neutrons and 10 electrons, the charge is $8 - 10 = -2$ and the mass number is $8 + 8 = 16$. This is an oxide ion.

Option 8 protons, 8 neutrons, 8 electrons is a neutral atom. Option 10 protons, 6 neutrons, 8 electrons has a charge of +2. Option 8 protons, 10 neutrons, 10 electrons is a negative ion, but its mass number is 18.
""", "Pages 55-58")

calc("hard", P, "How many electrons are there **altogether** in one trioxonitrate (V) ion, [[NO3^-]]? (Atomic numbers: N = 7, O = 8)",
     "32", ["31", "30", "62"], "A", r"""
Nitrogen has 7 electrons and three oxygen atoms have $3 \times 8 = 24$. The single negative charge adds one more:

$7 + 24 + 1 = 32$

Option 31 leaves out the extra electron. Option 30 takes one away, as for a positive ion. Option 62 is the relative mass of the ion.
""", F(7 + 24 + 1), [F(31), F(30), F(Mr("NO3"))])

calc("hard", R, "One atom of an element is 4.5 times as heavy as one atom of **carbon-12**. What is the relative atomic mass of the element?",
     "54", ["4.5", "27", "16.5"], "B", r"""
On the scale used for relative atomic mass, one atom of carbon-12 is exactly 12.

$4.5 \times 12 = 54$

Option 4.5 compares the atom with a whole carbon atom, but relative atomic mass compares it with one-twelfth of a carbon atom. Option 27 multiplies by 6, the atomic number of carbon. Option 16.5 adds 12 instead of multiplying.
""", F("4.5") * 12, [F("4.5"), F(27), F("16.5")])

paper.write(sys.argv[1])
