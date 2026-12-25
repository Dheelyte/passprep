r"""SS3 Models of the atom and wave-particle duality questions (New School Physics, Book 3, Chapters 9 and 12, pages 470-475 and 494-496).

Original questions that follow the chapter. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss3-models-of-the-atom.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q  # also puts mcq.py on the path
from mcq import Ratio

paper = Paper("Atomic and Nuclear Physics")
calc, idea = paper.calc, paper.idea
M, W = "Models of the atom", "Wave-particle duality"
h, me, e = 6.6e-34, 9.1e-31, 1.6e-19

# ======================= EASY =======================
idea("easy", M, "How did J. J. **Thomson** picture the atom?",
     "A ball of positive charge with electrons stuck in it", ["A tiny nucleus with electrons moving round it", "A solid ball that can't be divided", "A nucleus inside a cloud of electrons"], "A", r"""
Thomson thought that the positive charge fills the **whole atom**, with the small negative electrons stuck in it.

Option A tiny nucleus with electrons moving round it is Rutherford's model. Option A solid ball that can't be divided is Dalton's idea. Option A nucleus inside a cloud of electrons is the modern electron-cloud model.
""", "Book 3, page 470")

idea("easy", M, "Where is almost all the **mass** of an atom?",
     "In the nucleus", ["In the electrons", "Spread evenly through the atom", "In the space between the nucleus and the electrons"], "B", r"""
The protons and neutrons are in the **nucleus**. Each of them is about 1840 times as heavy as an electron.

Option In the electrons is wrong because electrons are very light. Option Spread evenly through the atom was Thomson's idea, and Rutherford's experiment showed that it is wrong. Option In the space between the nucleus and the electrons is wrong because this space is empty.
""", "Book 3, pages 471 and 473")

calc("easy", M, r"How many **neutrons** are there in the nucleus of an atom of iron, $^{56}_{26}\text{Fe}$?",
     "30", ["26", "56", "82"], "C", r"""
The top number is the nucleon number (protons + neutrons). The bottom number is the proton number.

$56 - 26 = 30$

Option 26 is the number of protons. Option 56 is the total number of nucleons. Option 82 adds the two numbers.
""", F(30), [F(26), F(56), F(82)])

idea("easy", W, "A beam of electrons passes through a very thin sheet of metal and makes a pattern of **bright and dark rings** on a screen. What does this show?",
     "Electrons can behave as waves", ["Electrons have a positive charge", "Electrons have no mass", "Electrons are larger than atoms"], "D", r"""
Rings like these are a **diffraction** pattern, and only waves can be diffracted. So electrons have wave properties.

Option Electrons have a positive charge is wrong because their charge is negative, and the rings don't show the charge. Option Electrons have no mass is wrong because they have a small mass. Option Electrons are larger than atoms is wrong because electrons are parts of atoms.
""", "Book 3, page 494")

idea("easy", M, "In Bohr's model of the atom, what happens while an electron stays in **one** of its allowed orbits?",
     "It gives out no energy", ["It gives out light all the time", "It slowly falls into the nucleus", "It gains energy all the time"], "A", r"""
Bohr said that an electron can move in certain orbits **without** giving out energy. It gives out or takes in energy only when it jumps from one orbit to another.

Option It gives out light all the time and Option It slowly falls into the nucleus are what older physics says should happen, but atoms are stable. Option It gains energy all the time is wrong because its energy is fixed in each orbit.
""", "Book 3, pages 471-472")

idea("easy", M, "Two atoms have the same number of protons but **different** numbers of neutrons. What are they called?",
     "Isotopes", ["Ions", "Molecules", "Crystals"], "B", r"""
**Isotopes** are atoms of the same element, because they have the same number of protons. Their masses are different because their numbers of neutrons are different.

Option Ions are atoms that have lost or gained electrons. Option Molecules are groups of atoms joined together. Option Crystals are solids whose particles are arranged in a regular pattern.
""", "Book 3, page 474")

idea("easy", W, "Which of these shows that light can behave as a stream of **particles**?",
     "The photoelectric effect", ["Interference", "Diffraction", "Polarization"], "C", r"""
In the photoelectric effect, light gives its energy to electrons in separate packets called **photons**.

Option Interference, Option Diffraction and Option Polarization are explained by treating light as a **wave**.
""", "Book 3, page 495")

idea("easy", M, "Which of these particles has the **smallest** mass?",
     "Electron", ["Proton", "Neutron", "Alpha particle"], "D", r"""
The mass of an **electron** is only $9.1 \times 10^{-31}\text{ kg}$.

Option Proton and Option Neutron each have a mass of about $1.67 \times 10^{-27}\text{ kg}$. Option Alpha particle has two protons and two neutrons, so it is the heaviest of the four.
""", "Book 3, page 473")

# ======================= MEDIUM =======================
idea("medium", M, "In Rutherford's experiment, alpha particles were sent at a very thin gold foil. **Most** of them went straight through. What does this show?",
     "Most of an atom is empty space", ["Gold atoms have no charge at all", "Alpha particles have no charge", "Atoms are solid balls packed close together"], "A", r"""
Most of the alpha particles met nothing that could turn them. So most of the atom is **empty space**.

Option Gold atoms have no charge at all is wrong because some of the alpha particles were pushed off their path by charge inside the atom. Option Alpha particles have no charge is wrong because their charge is positive. Option Atoms are solid balls packed close together would stop the alpha particles.
""", "Book 3, page 471")

idea("medium", M, "In Rutherford's experiment, a very few alpha particles **bounced back** from the gold foil. What does this show about the positive charge of an atom?",
     "It is in a tiny, heavy nucleus", ["It is spread evenly through the atom", "It is carried by the electrons", "It is smaller than the charge of an alpha particle"], "B", r"""
Only a **very small and heavy** positive object can turn back a fast alpha particle. Because it is so small, only a few alpha particles come near it.

Option It is spread evenly through the atom is Thomson's idea. A spread-out charge is too weak to turn back an alpha particle. Option It is carried by the electrons is wrong because electrons are negative. Option It is smaller than the charge of an alpha particle is wrong because the charge of a gold nucleus is 79 units and that of an alpha particle is 2 units.
""", "Book 3, page 471")

calc("medium", W, r"An electron moves at $2.0 \times 10^6\text{ m/s}$. What is its wavelength? (Mass of electron $= 9.1 \times 10^{-31}\text{ kg}$, $h = 6.6 \times 10^{-34}\text{ J s}$)",
     r"$3.6 \times 10^{-10}\text{ m}$", [r"$7.3 \times 10^{-4}\text{ m}$", r"$2.8 \times 10^{9}\text{ m}$", r"$1.8 \times 10^{-10}\text{ m}$"], "C", r"""
$\lambda = \dfrac{h}{mv} = \dfrac{6.6 \times 10^{-34}}{9.1 \times 10^{-31} \times 2.0 \times 10^6} = 3.6 \times 10^{-10}\text{ m}$

Option $7.3 \times 10^{-4}\text{ m}$ leaves out the speed. Option $2.8 \times 10^{9}\text{ m}$ turns the fraction upside down. Option $1.8 \times 10^{-10}\text{ m}$ puts an extra 2 in the denominator.
""", Q(h / (me * 2e6), "m"), [Q(h / me, "m"), Q(me * 2e6 / h, "m"), Q(h / (2 * me * 2e6), "m")], rounded=True)

idea("medium", M, "Which problem did Rutherford's model of the atom **fail** to solve?",
     "Why the moving electrons do not lose energy and fall into the nucleus", ["Why most alpha particles pass through a thin foil", "Why a few alpha particles bounce back from a foil", "Why the nucleus must be positive"], "D", r"""
A charge that moves in a circle should give out energy all the time. The electrons should then **spiral into the nucleus**, but real atoms are stable. Bohr's model dealt with this problem.

Option Why most alpha particles pass through a thin foil, Option Why a few alpha particles bounce back from a foil and Option Why the nucleus must be positive are all explained by Rutherford's model.
""", "Book 3, page 471")

calc("medium", M, r"How many **electrons** are there in a magnesium ion, $\text{Mg}^{2+}$? (Proton number of magnesium $= 12$, nucleon number $= 24$)",
     "10", ["12", "14", "24"], "A", r"""
A neutral magnesium atom has 12 electrons. The charge 2+ means that it has **lost** 2 of them:

$12 - 2 = 10$

Option 12 is the number in a neutral atom. Option 14 adds 2 electrons, which would give a **negative** ion. Option 24 is the number of protons and neutrons together.
""", F(10), [F(12), F(14), F(24)])

calc("medium", M, r"In natural chlorine, 75% of the atoms are $^{35}\text{Cl}$ and 25% are $^{37}\text{Cl}$. What is the average nucleon number?",
     "35.5", ["36.0", "36.5", "35.0"], "B", r"""
Take 100 atoms:

$\dfrac{75 \times 35 + 25 \times 37}{100} = \dfrac{2625 + 925}{100} = 35.5$

Option 36.0 is the average if there are equal numbers of the two kinds. Option 36.5 exchanges the two percentages. Option 35.0 counts only the more common kind.
""", F(71, 2), [F(36), F(73, 2), F(35)])

idea("medium", W, "What does Heisenberg's **uncertainty principle** say about an electron?",
     "The more exactly we know its position, the less exactly we know its momentum", ["Its position and momentum can both be known exactly at the same time", "Its charge can never be measured", "Its mass becomes zero when it is at rest"], "C", r"""
The uncertainty in position and the uncertainty in momentum are linked: $\Delta x \times \Delta p$ can't be less than a certain value. So when one becomes **smaller**, the other becomes **larger**.

Option Its position and momentum can both be known exactly at the same time is the opposite of the principle. Option Its charge can never be measured is wrong because the charge is well known. Option Its mass becomes zero when it is at rest is wrong because an electron at rest has a mass of $9.1 \times 10^{-31}\text{ kg}$.
""", "Book 3, pages 495-496")

idea("medium", W, "In an electron diffraction tube, the accelerating voltage is **increased**. What happens to the rings on the screen, and why?",
     "They become smaller, because the wavelength of the electrons is shorter", ["They become larger, because the electrons move faster", "They stay the same, because electrons have only one wavelength", "They disappear, because fast electrons are not waves"], "D", r"""
A higher voltage gives a higher speed. Because $\lambda = \dfrac{h}{mv}$, the wavelength becomes **shorter**. A shorter wavelength is diffracted less, so the rings are smaller.

Option They become larger, because the electrons move faster forgets that a faster electron has a shorter wavelength. Option They stay the same, because electrons have only one wavelength is wrong because the wavelength depends on the speed. Option They disappear, because fast electrons are not waves is wrong because the rings can still be seen.
""", "Book 3, page 494")

calc("medium", W, r"A photon of green light has a wavelength of $5.5 \times 10^{-7}\text{ m}$. What is its **momentum**? ($h = 6.6 \times 10^{-34}\text{ J s}$)",
     r"$1.2 \times 10^{-27}\text{ kg m/s}$", [r"$8.3 \times 10^{26}\text{ kg m/s}$", r"$3.6 \times 10^{-40}\text{ kg m/s}$", r"$2.4 \times 10^{-27}\text{ kg m/s}$"], "A", r"""
From $\lambda = \dfrac{h}{p}$:

$p = \dfrac{h}{\lambda} = \dfrac{6.6 \times 10^{-34}}{5.5 \times 10^{-7}} = 1.2 \times 10^{-27}\text{ kg m/s}$

Option $8.3 \times 10^{26}\text{ kg m/s}$ turns the fraction upside down. Option $3.6 \times 10^{-40}\text{ kg m/s}$ multiplies instead of dividing. Option $2.4 \times 10^{-27}\text{ kg m/s}$ doubles the answer.
""", Q(h / 5.5e-7, "kg m/s"), [Q(5.5e-7 / h, "kg m/s"), Q(h * 5.5e-7, "kg m/s"), Q(2 * h / 5.5e-7, "kg m/s")], rounded=True)

idea("medium", M, "How does the **electron-cloud** model differ from Bohr's model?",
     "It gives only the chance of finding an electron at a place", ["It has no nucleus", "It puts the electrons inside the nucleus", "It says that electrons stand still"], "B", r"""
In Bohr's model, an electron moves in a fixed circle. In the electron-cloud model, we can only say how **likely** it is to be in each place. The cloud is dense where this chance is high.

Option It has no nucleus is wrong because both models have a nucleus. Option It puts the electrons inside the nucleus is wrong because the cloud is outside the nucleus. Option It says that electrons stand still is wrong because the electrons are in rapid motion.
""", "Book 3, page 473")

idea("medium", W, "A moving football also has a wavelength. Why do we **never** see it being diffracted?",
     "Its wavelength is far too short", ["Its wavelength is far too long", "A football has no momentum", "Only charged objects can be waves"], "C", r"""
$\lambda = \dfrac{h}{mv}$. The mass of a football is very large compared with that of an electron, so its wavelength is only about $10^{-34}\text{ m}$. No gap is small enough to show such a short wavelength.

Option Its wavelength is far too long is the opposite of the truth. Option A football has no momentum is wrong because it has mass and speed. Option Only charged objects can be waves is wrong because neutrons, which have no charge, are also diffracted.
""", "applies Book 3, pages 494 and 496")

# ======================= HARD =======================
calc("hard", W, r"The position of an electron is known to within $1.0 \times 10^{-10}\text{ m}$. What is the approximate **uncertainty** in its momentum? (Use $\Delta x \times \Delta p = h$, with $h = 6.6 \times 10^{-34}\text{ J s}$)",
     r"$6.6 \times 10^{-24}\text{ kg m/s}$", [r"$6.6 \times 10^{-44}\text{ kg m/s}$", r"$1.5 \times 10^{23}\text{ kg m/s}$", r"$6.6 \times 10^{-34}\text{ kg m/s}$"], "D", r"""
$\Delta p = \dfrac{h}{\Delta x} = \dfrac{6.6 \times 10^{-34}}{1.0 \times 10^{-10}} = 6.6 \times 10^{-24}\text{ kg m/s}$

Option $6.6 \times 10^{-44}\text{ kg m/s}$ multiplies instead of dividing. Option $1.5 \times 10^{23}\text{ kg m/s}$ turns the fraction upside down. Option $6.6 \times 10^{-34}\text{ kg m/s}$ has the number for $h$ itself and forgets $\Delta x$.
""", Q(6.6e-24, "kg m/s"), [Q(6.6e-44, "kg m/s"), Q(1e-10 / h, "kg m/s"), Q(6.6e-34, "kg m/s")], rounded=True)

calc("hard", W, "A proton has 1840 times the mass of an electron. The two move at the **same speed**. How many times as long as the proton's wavelength is the electron's wavelength?",
     "1840", ["1", "43", "920"], "A", r"""
$\lambda = \dfrac{h}{mv}$. The speed is the same, so the wavelength is inversely proportional to the mass. The electron has $\dfrac{1}{1840}$ of the mass, so its wavelength is **1840** times as long.

Option 1 takes the wavelengths as equal because the speeds are equal. Option 43 takes the square root of 1840, which is right if the two have the same **kinetic energy**. Option 920 divides by 2.
""", F(1840), [F(1), math.sqrt(1840), F(920)], rounded=True)

calc("hard", W, r"An electron starts from rest and is accelerated by a voltage of 150 V. What is its wavelength? (Mass of electron $= 9.1 \times 10^{-31}\text{ kg}$, charge $= 1.6 \times 10^{-19}\text{ C}$, $h = 6.6 \times 10^{-34}\text{ J s}$)",
     r"$1.0 \times 10^{-10}\text{ m}$", [r"$1.4 \times 10^{-10}\text{ m}$", r"$1.5 \times 10^{13}\text{ m}$", r"$7.1 \times 10^{-11}\text{ m}$"], "B", r"""
1. Kinetic energy: $\dfrac{1}{2}mv^2 = eV$, so the momentum is $mv = \sqrt{2meV}$
2. $mv = \sqrt{2 \times 9.1 \times 10^{-31} \times 1.6 \times 10^{-19} \times 150} = 6.6 \times 10^{-24}\text{ kg m/s}$
3. $\lambda = \dfrac{h}{mv} = \dfrac{6.6 \times 10^{-34}}{6.6 \times 10^{-24}} = 1.0 \times 10^{-10}\text{ m}$

Option $1.4 \times 10^{-10}\text{ m}$ leaves out the 2 under the square root. Option $1.5 \times 10^{13}\text{ m}$ forgets the square root. Option $7.1 \times 10^{-11}\text{ m}$ uses 4 instead of 2 under the square root.
""", Q(h / math.sqrt(2 * me * e * 150), "m"), [Q(h / math.sqrt(me * e * 150), "m"), Q(h / (2 * me * e * 150), "m"), Q(h / math.sqrt(4 * me * e * 150), "m")], rounded=True)

calc("hard", M, r"In Bohr's model, the angular momentum of the electron is $\dfrac{nh}{2\pi}$. What is it in the **third** orbit? ($h = 6.6 \times 10^{-34}\text{ J s}$, $\pi = 3.14$)",
     r"$3.15 \times 10^{-34}\text{ J s}$", [r"$1.05 \times 10^{-34}\text{ J s}$", r"$1.98 \times 10^{-33}\text{ J s}$", r"$9.46 \times 10^{-34}\text{ J s}$"], "C", r"""
For the third orbit, $n = 3$:

$\dfrac{3 \times 6.6 \times 10^{-34}}{2 \times 3.14} = 3.15 \times 10^{-34}\text{ J s}$

Option $1.05 \times 10^{-34}\text{ J s}$ is the value in the **first** orbit. Option $1.98 \times 10^{-33}\text{ J s}$ forgets to divide by $2\pi$. Option $9.46 \times 10^{-34}\text{ J s}$ uses $n^2 = 9$ in place of $n$.
""", Q(3 * h / 6.28, "J s"), [Q(h / 6.28, "J s"), Q(3 * h, "J s"), Q(9 * h / 6.28, "J s")], rounded=True)

calc("hard", M, "Atom X has 18 protons and 22 neutrons. Atom Y has the **same nucleon number** as X, but it has 20 protons. How many neutrons does Y have?",
     "20", ["22", "18", "40"], "D", r"""
1. Nucleon number of X: $18 + 22 = 40$
2. Neutrons in Y: $40 - 20 = 20$

Option 22 keeps the number of neutrons of X. Option 18 is the number of protons in X. Option 40 is the nucleon number.
""", F(20), [F(22), F(18), F(40)])

idea("hard", M, "Which observation can Bohr's model explain, but Rutherford's model **can't**?",
     "Hydrogen gives out light of only certain wavelengths", ["Most alpha particles pass straight through a foil", "A few alpha particles bounce back from a foil", "An atom as a whole has no charge"], "A", r"""
In Bohr's model, only certain energy levels are allowed. A jump between two levels gives a photon of a **fixed** energy, so the spectrum has separate lines. In Rutherford's model, the light would have a continuous range of wavelengths.

Option Most alpha particles pass straight through a foil, Option A few alpha particles bounce back from a foil and Option An atom as a whole has no charge are all explained by Rutherford's model as well.
""", "Book 3, pages 471-472")

calc("hard", W, r"What speed must a neutron have for its wavelength to be $1.32 \times 10^{-10}\text{ m}$? (Mass of neutron $= 1.67 \times 10^{-27}\text{ kg}$, $h = 6.6 \times 10^{-34}\text{ J s}$)",
     r"$3.0 \times 10^{3}\text{ m/s}$", [r"$5.0 \times 10^{-24}\text{ m/s}$", r"$6.0 \times 10^{3}\text{ m/s}$", r"$5.2 \times 10^{-17}\text{ m/s}$"], "B", r"""
From $\lambda = \dfrac{h}{mv}$:

$v = \dfrac{h}{m\lambda} = \dfrac{6.6 \times 10^{-34}}{1.67 \times 10^{-27} \times 1.32 \times 10^{-10}} = 3.0 \times 10^3\text{ m/s}$

Option $5.0 \times 10^{-24}\text{ m/s}$ has the number for the **momentum**, $\dfrac{h}{\lambda}$. Option $6.0 \times 10^{3}\text{ m/s}$ doubles the answer. Option $5.2 \times 10^{-17}\text{ m/s}$ multiplies by the wavelength instead of dividing.
""", Q(h / (1.67e-27 * 1.32e-10), "m/s"), [Q(h / 1.32e-10, "m/s"), Q(2 * h / (1.67e-27 * 1.32e-10), "m/s"), Q(h * 1.32e-10 / 1.67e-27, "m/s")], rounded=True)

paper.write(sys.argv[1])
