r"""SS3 Orbitals and electron configuration questions (Essential Chemistry, Chapter 33, pages 600-612).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss3-orbitals-and-electron-configuration.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Atomic Structure")
calc, idea = paper.calc, paper.idea
O, C, M = "Orbitals", "Electron configuration", "Models of the atom"

def conf(z, promote=()):
    """Configuration of a neutral atom up to zinc, as LaTeX, listed in shell order."""
    n, filled = z, {}
    for sub, cap in (("1s", 2), ("2s", 2), ("2p", 6), ("3s", 2), ("3p", 6), ("4s", 2), ("3d", 10)):
        take = min(n, cap); n -= take
        if take: filled[sub] = take
    if z in (24, 29): filled["4s"] -= 1; filled["3d"] += 1
    order = [s for s in ("1s", "2s", "2p", "3s", "3p", "3d", "4s") if s in filled]
    return r"$\mathrm{" + r"\,".join(f"{s}^{{{filled[s]}}}" for s in order) + "}$"

def unpaired(e, orbitals): return e if e <= orbitals else 2 * orbitals - e

# ======================= EASY =======================
idea("easy", O, "What is an **orbital**?",
     "A region where an electron is most likely to be found", ["A fixed circular path that an electron follows", "The centre of the atom", "The space between two atoms"], "A", r"""
We can't say exactly where an electron is. We can only say where it is **likely** to be.

Option A fixed circular path that an electron follows describes an orbit in Bohr's model. Option The centre of the atom is the nucleus. Option The space between two atoms is not an orbital of one atom.
""", "Page 607")

idea("easy", O, "What is the **shape** of an s orbital?",
     "A sphere", ["A dumb-bell", "A cube", "A flat ring"], "B", r"""
An s orbital is the same in every direction, like a **ball** with the nucleus at the centre.

Option A dumb-bell is the shape of a p orbital. Option A cube is not the shape of any orbital. Option A flat ring looks like an orbit in Bohr's model, not an s orbital.
""", "Page 608")

calc("easy", O, "What is the **greatest** number of electrons that one orbital can hold?",
     "2", ["1", "6", "8"], "C", r"""
Two electrons can share an orbital if they have **opposite spins**.

Option 1 is the number in a half-filled orbital. Option 6 is the number that a whole p sub-shell can hold. Option 8 is the number that the whole second shell can hold.
""", 2, [1, 2 * 3, 2 * 2 ** 2])

calc("easy", O, "How many **orbitals** are in a p sub-shell?",
     "3", ["6", "1", "5"], "D", r"""
They are called $\mathrm{p}_x$, $\mathrm{p}_y$ and $\mathrm{p}_z$, and they point at **right angles** to one another.

Option 6 is the number of electrons that they can hold. Option 1 is the number of orbitals in an s sub-shell. Option 5 is the number in a d sub-shell.
""", 2 * 1 + 1, [2 * 3, 2 * 0 + 1, 2 * 2 + 1])

idea("easy", C, "The atomic number of nitrogen is 7. What is its electron configuration?",
     conf(7), [conf(6), r"$\mathrm{1s^{2}\,2s^{2}\,2p^{5}}$", r"$\mathrm{1s^{2}\,2p^{5}}$"], "A", r"""
Add up the small numbers: $2 + 2 + 3 = 7$.

Option """ + conf(6) + r""" adds up to 6, which is carbon. Option $\mathrm{1s^{2}\,2s^{2}\,2p^{5}}$ adds up to 9, which is fluorine. Option $\mathrm{1s^{2}\,2p^{5}}$ leaves out the 2s sub-shell, which is filled before 2p.
""", "Page 610")

idea("easy", M, "Which scientist showed in 1897 that **cathode rays** are streams of negative particles, now called electrons?",
     "J.J. Thomson", ["James Chadwick", "John Dalton", "Dmitri Mendeleev"], "B", r"""
**Thomson** found that the rays bend towards a positive plate, so they are negatively charged.

Option James Chadwick discovered the neutron. Option John Dalton stated the first modern atomic theory. Option Dmitri Mendeleev arranged the elements in a periodic table.
""", "Page 600")

idea("easy", O, "Which **sub-shells** are in the second shell of an atom?",
     "2s and 2p", ["2s only", "2s, 2p and 2d", "2p and 2d"], "C", r"""
The second shell has **two** sub-shells.

Option 2s only leaves out 2p. Option 2s, 2p and 2d is wrong because d sub-shells begin in the third shell. Option 2p and 2d leaves out 2s and adds a sub-shell that does not exist.
""", "Page 608")

idea("easy", M, "Which particle did James **Chadwick** discover in 1932?",
     "The neutron", ["The electron", "The proton", "The alpha particle"], "D", r"""
The **neutron** was the last of the three to be found, because it has no charge.

Option The electron was discovered by J.J. Thomson. Option The proton was already known from work on positive rays. Option The alpha particle was used by Rutherford years before.
""", "Page 602")

# ======================= MEDIUM =======================
idea("medium", O, "Which rule says that electrons fill the orbitals of a sub-shell **one at a time** before they pair up?",
     "Hund's rule", ["Pauli exclusion principle", "Aufbau principle", "Periodic law"], "A", r"""
Electrons repel each other, so they stay in **separate** orbitals of the same energy when they can.

Option Pauli exclusion principle says that two electrons in one orbital must have opposite spins. Option Aufbau principle says that orbitals of the lowest energy are filled first. Option Periodic law is about the repeating properties of the elements.
""", "Page 609")

calc("medium", O, "The atomic number of oxygen is 8. How many **unpaired** electrons does an oxygen atom have?",
     "2", ["4", "0", "6"], "B", r"""
The configuration is $\mathrm{1s^2\,2s^2\,2p^4}$. Four electrons go into three 2p orbitals, so one orbital has a pair and **two** have one electron each.

Option 4 is the number of 2p electrons. Option 0 would mean that two 2p orbitals were full and one was empty, which breaks Hund's rule. Option 6 is the number of electrons in the outer shell.
""", unpaired(4, 3), [4, 0, 2 + 4])

idea("medium", C, "The atomic number of calcium is 20. What is its electron configuration?",
     conf(20), [r"$\mathrm{1s^{2}\,2s^{2}\,2p^{6}\,3s^{2}\,3p^{6}\,3d^{2}}$", r"$\mathrm{1s^{2}\,2s^{2}\,2p^{6}\,3s^{2}\,3p^{8}}$", conf(19)], "C", r"""
The **4s** sub-shell has a lower energy than 3d, so it is filled first.

Option $\mathrm{1s^{2}\,2s^{2}\,2p^{6}\,3s^{2}\,3p^{6}\,3d^{2}}$ fills 3d before 4s. Option $\mathrm{1s^{2}\,2s^{2}\,2p^{6}\,3s^{2}\,3p^{8}}$ puts eight electrons in a p sub-shell, which holds only six. Option """ + conf(19) + r""" is potassium, with 19 electrons.
""", "Page 611")

idea("medium", O, "Which list shows the sub-shells in order of **increasing** energy?",
     "3s, 3p, 4s, 3d", ["3s, 3p, 3d, 4s", "4s, 3s, 3p, 3d", "3d, 4s, 3p, 3s"], "D", r"""
In an atom such as potassium or calcium, the **4s** sub-shell is a little lower than 3d, so it fills first.

Option 3s, 3p, 3d, 4s follows the shell numbers only. Option 4s, 3s, 3p, 3d puts 4s below 3s. Option 3d, 4s, 3p, 3s is the order of decreasing energy.
""", "Pages 609, 611")

calc("medium", O, "How many electrons can the **third** shell hold when it is full?",
     "18", ["8", "9", "32"], "A", r"""
It has 3s, 3p and 3d sub-shells: $2 + 6 + 10 = 18$. The formula $2n^2$ gives the same answer.

Option 8 counts only 3s and 3p. Option 9 is the number of orbitals. Option 32 is the number for the fourth shell.
""", 2 * 3 ** 2, [2 * 2 ** 2, 3 ** 2, 2 * 4 ** 2])

calc("medium", C, "An atom has the configuration $\\mathrm{1s^2\\,2s^2\\,2p^6\\,3s^2\\,3p^5}$. In which **group** of the periodic table is it?",
     "7", ["5", "3", "2"], "B", r"""
The outer shell is the third shell. It has $2 + 5 = 7$ electrons, so the element is in **Group 7**. It is chlorine.

Option 5 counts only the 3p electrons. Option 3 is the period, because three shells are used. Option 2 counts only the 3s electrons.
""", 2 + 5, [5, 3, 2])

idea("medium", M, "Hydrogen gives a **line** spectrum, with only certain colours of light. What does this show about its electron?",
     "It can have only certain amounts of energy", ["It can have any amount of energy", "It has no energy", "It is inside the nucleus"], "C", r"""
Each line is light given out when the electron **falls** from one fixed energy level to a lower one.

Option It can have any amount of energy would give all colours, a continuous spectrum. Option It has no energy is wrong because it gives out energy as light. Option It is inside the nucleus is wrong because electrons are outside the nucleus.
""", "Pages 605-606")

idea("medium", O, "How does a **2s** orbital differ from a 1s orbital?",
     "It is larger and has a higher energy", ["It is smaller and has a lower energy", "It has a dumb-bell shape", "It can hold more electrons"], "D", r"""
Both are **spheres**, but an electron in 2s is, on average, further from the nucleus.

Option It is smaller and has a lower energy is the wrong way round. Option It has a dumb-bell shape describes a p orbital. Option It can hold more electrons is wrong because every orbital holds at most two.
""", "Page 608")

idea("medium", C, "Which **ion** has the electron configuration $\\mathrm{1s^2\\,2s^2\\,2p^6}$? (Atomic numbers: Li = 3, Al = 13, Cl = 17, K = 19)",
     "[[Al^3+]]", ["[[Li^+]]", "[[Cl^-]]", "[[K^+]]"], "A", r"""
The configuration has 10 electrons. $\mathrm{Al^{3+}}$ has $13 - 3 = 10$.

Option [[Li^+]] has only 2 electrons. Option [[Cl^-]] has 18 electrons. Option [[K^+]] has 18 electrons too.
""", "Pages 610-611")

idea("medium", O, "Why can two electrons in the **same** orbital not have the same spin?",
     "It would break the Pauli exclusion principle", ["It would break Hund's rule", "It would break the law of conservation of mass", "Electrons have no spin"], "B", r"""
No two electrons in an atom can be **exactly** alike. In one orbital they can differ only in spin.

Option It would break Hund's rule is wrong because that rule is about spreading electrons over orbitals of equal energy. Option It would break the law of conservation of mass has nothing to do with spin. Option Electrons have no spin is wrong because each has one of two kinds of spin.
""", "Page 609")

idea("medium", M, "Why was **Thomson's** model of the atom given up?",
     "Some alpha particles bounced back from thin gold foil", ["Atoms were found to have no electrons", "Atoms were found to have no mass", "Gold foil was found to be a liquid"], "C", r"""
In his model the positive charge was **spread out**, so it could not push back a fast alpha particle. Rutherford's result needs a small, heavy, positive nucleus.

Option Atoms were found to have no electrons is wrong because they have electrons. Option Atoms were found to have no mass is wrong because atoms have mass. Option Gold foil was found to be a liquid is not true.
""", "Pages 601-602")

# ======================= HARD =======================
idea("hard", C, "The atomic number of chromium is 24. Its outer sub-shells are $\\mathrm{3d^5\\,4s^1}$, not $\\mathrm{3d^4\\,4s^2}$. What is the reason?",
     "A half-filled 3d sub-shell is especially stable", ["The 4s sub-shell can hold only one electron", "Chromium has lost one electron", "The 3d sub-shell can hold only five electrons"], "D", r"""
With $\mathrm{3d^5}$, each 3d orbital has **one** electron, which gives a lower energy.

Option The 4s sub-shell can hold only one electron is wrong because it can hold two. Option Chromium has lost one electron is wrong because both forms have six electrons. Option The 3d sub-shell can hold only five electrons is wrong because it can hold ten.
""", "Pages 611-612")

idea("hard", C, "The atomic number of copper is 29. What is the configuration of the **[[Cu^2+]]** ion? ([Ar] stands for the 18 electrons of argon.)",
     r"$\mathrm{[Ar]\,3d^{9}}$", [r"$\mathrm{[Ar]\,3d^{10}\,4s^{1}}$", r"$\mathrm{[Ar]\,3d^{10}}$", r"$\mathrm{[Ar]\,3d^{7}\,4s^{2}}$"], "A", r"""
The atom is $\mathrm{[Ar]\,3d^{10}\,4s^{1}}$. It loses the 4s electron first and then **one** 3d electron. That leaves $27 - 18 = 9$ electrons in 3d.

Option $\mathrm{[Ar]\,3d^{10}\,4s^{1}}$ is the copper atom. Option $\mathrm{[Ar]\,3d^{10}}$ is the $\mathrm{Cu^{+}}$ ion. Option $\mathrm{[Ar]\,3d^{7}\,4s^{2}}$ takes both electrons from 3d.
""", "Page 612")

calc("hard", O, "The atomic number of sulphur is 16. How many orbitals in a sulphur atom contain **at least one** electron?",
     "9", ["8", "7", "16"], "B", r"""
$\mathrm{1s^2\,2s^2\,2p^6\,3s^2\,3p^4}$ uses $1 + 1 + 3 + 1 + 3 = 9$ orbitals. By Hund's rule, all **three** 3p orbitals are used.

Option 8 pairs all the electrons, which leaves one 3p orbital empty. Option 7 counts only the full orbitals. Option 16 is the number of electrons.
""", 1 + 1 + 3 + 1 + 3, [16 // 2, 1 + 1 + 3 + 1 + 1, 16])

idea("hard", O, "A student writes the configuration of carbon (atomic number 6) with **both** 2p electrons in the same orbital and the other two 2p orbitals empty. Which rule is broken?",
     "Hund's rule", ["Pauli exclusion principle", "Aufbau principle", "None of them"], "C", r"""
The two 2p electrons should be in **different** 2p orbitals, because these have the same energy.

Option Pauli exclusion principle is not broken if the two electrons have opposite spins. Option Aufbau principle is not broken because 1s and 2s are still filled before 2p. Option None of them is wrong because the electrons paired up too early.
""", "Page 609")

calc("hard", C, "An element has **four** electrons in its 3p sub-shell, and this is its outermost sub-shell. What is its atomic number?",
     "16", ["14", "10", "8"], "D", r"""
All the sub-shells below 3p are full: $\mathrm{1s^2\,2s^2\,2p^6\,3s^2\,3p^4}$

$2 + 2 + 6 + 2 + 4 = 16$, which is **sulphur**.

Option 14 leaves out the two 3s electrons. Option 10 leaves out the six 2p electrons. Option 8 adds only the two 1s, two 2s and four p electrons.
""", 2 + 2 + 6 + 2 + 4, [2 + 2 + 6 + 4, 2 + 2 + 2 + 4, 2 + 2 + 4])

idea("hard", M, "In a hydrogen atom, which electron jump gives out light of the **highest** energy?",
     "From the 2nd level to the 1st level", ["From the 3rd level to the 2nd level", "From the 1st level to the 3rd level", "From the 5th level to the 4th level"], "A", r"""
The energy levels get **closer together** further from the nucleus. The gap between levels 1 and 2 is much bigger than the gap between 2 and 3 or between 4 and 5.

Option From the 3rd level to the 2nd level gives visible red light, which has less energy. Option From the 1st level to the 3rd level takes in energy instead of giving it out. Option From the 5th level to the 4th level is a small gap and gives infrared.
""", "Page 606")

calc("hard", O, "The atomic number of manganese is 25. How many **unpaired** electrons does a manganese atom have?",
     "5", ["7", "3", "2"], "B", r"""
The configuration is $\mathrm{[Ar]\,3d^5\,4s^2}$. The five 3d electrons are in **five** separate orbitals, and the two 4s electrons are paired.

Option 7 counts the paired 4s electrons too. Option 3 comes from putting all seven outer electrons into the five 3d orbitals. Option 2 is the number of 4s electrons.
""", unpaired(5, 5), [5 + 2, unpaired(7, 5), 2])

paper.write(sys.argv[1])
