r"""SS3 Nuclear chemistry questions (Essential Chemistry, Chapter 34, pages 616-630).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss3-nuclear-chemistry.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Nuclear Chemistry")
calc, idea = paper.calc, paper.idea
R, H, N = "Radioactivity and types of radiation", "Half-life", "Nuclear reactions and their uses"

def nuc(a, z, sym): return r"$\mathrm{^{%d}_{%d}%s}$" % (a, z, sym)

# ======================= EASY =======================
idea("easy", R, "What is **radioactivity**?",
     "The breakdown of unstable nuclei, which gives out radiation", ["The sharing of electrons between atoms", "The burning of a metal in air", "The change of a solid into a gas"], "A", r"""
It happens **by itself**, and heat or pressure can't change it.

Option The sharing of electrons between atoms is covalent bonding. Option The burning of a metal in air is a chemical reaction and does not change the nucleus. Option The change of a solid into a gas is sublimation.
""", "Page 616")

idea("easy", R, "Who discovered radioactivity in 1896, while working with **uranium** salts?",
     "Henri Becquerel", ["John Dalton", "Michael Faraday", "Antoine Lavoisier"], "B", r"""
**Becquerel** found that uranium salts blackened a photographic plate even in the dark.

Option John Dalton is known for his atomic theory. Option Michael Faraday is known for the laws of electrolysis. Option Antoine Lavoisier is known for the law of conservation of mass.
""", "Page 616")

idea("easy", R, "Which type of radiation has the **greatest** penetrating power?",
     "Gamma rays", ["Alpha particles", "Beta particles", "Positive ions"], "C", r"""
**Gamma rays** have no mass and no charge. Only thick lead or concrete reduces them greatly.

Option Alpha particles are stopped by paper or skin. Option Beta particles are stopped by a few millimetres of aluminium. Option Positive ions are charged, so they are stopped easily.
""", "Page 618")

idea("easy", H, "What is the **half-life** of a radioactive element?",
     "The time for half of its atoms to decay", ["Half of the time for all its atoms to decay", "The time for all its atoms to decay", "The time for one atom to decay"], "D", r"""
It is the **same** for any sample of the isotope, large or small.

Option Half of the time for all its atoms to decay is wrong because the decay never has a clear end. Option The time for all its atoms to decay is wrong for the same reason. Option The time for one atom to decay can't be predicted.
""", "Page 622")

idea("easy", N, "What is it called when two light nuclei **join** to make a heavier one?",
     "Nuclear fusion", ["Nuclear fission", "Beta decay", "Ionisation"], "A", r"""
**Fusion** of hydrogen nuclei gives the Sun and other stars their energy.

Option Nuclear fission is the splitting of a heavy nucleus. Option Beta decay is the loss of an electron from a nucleus. Option Ionisation is the loss or gain of electrons by an atom.
""", "Page 628")

idea("easy", R, "Which instrument is used to **detect** radiation?",
     "A Geiger-Müller counter", ["A barometer", "A burette", "A thermometer"], "B", r"""
Radiation ionises the gas in the tube, and the counter gives a **click** or a count.

Option A barometer measures atmospheric pressure. Option A burette measures the volume of a liquid. Option A thermometer measures temperature.
""", "Page 619")

idea("easy", N, "Which radioactive isotope is used to find the **age** of old wood and bones?",
     "Carbon-14", ["Cobalt-60", "Iodine-131", "Uranium-235"], "C", r"""
When a living thing dies, it stops taking in carbon, so its **carbon-14** slowly decreases.

Option Cobalt-60 is used to treat cancer and to check welds. Option Iodine-131 is used for the thyroid gland. Option Uranium-235 is a fuel for nuclear reactors.
""", "Page 630")

idea("easy", N, "How is **gamma** radiation used in hospitals?",
     "To kill cancer cells", ["To measure body temperature", "To test for sugar", "To set broken bones"], "D", r"""
A beam of gamma rays from cobalt-60 is aimed at the **tumour**. It is also used to sterilise instruments.

Option To measure body temperature needs a thermometer. Option To test for sugar needs a chemical test. Option To set broken bones is done with plaster.
""", "Page 629")

# ======================= MEDIUM =======================
idea("medium", R, "Radium-226, " + nuc(226, 88, "Ra") + ", gives out an **alpha** particle. Which nucleus is formed?",
     nuc(222, 86, "Rn"), [nuc(226, 89, "Ac"), nuc(222, 88, "Ra"), nuc(224, 84, "Po")], "A", r"""
An alpha particle is $\mathrm{^{4}_{2}He}$, so the mass number falls by **4** and the atomic number by **2**.

$226 - 4 = 222$ and $88 - 2 = 86$

Option """ + nuc(226, 89, "Ac") + r""" would be formed by losing a beta particle. Option """ + nuc(222, 88, "Ra") + r""" changes only the mass number. Option """ + nuc(224, 84, "Po") + r""" swaps the two changes.
""", "Page 621")

idea("medium", R, "What happens to a nucleus when it gives out a **beta** particle?",
     "A neutron changes into a proton", ["A proton changes into a neutron", "It loses two protons and two neutrons", "It loses one of the electrons in its shells"], "B", r"""
The **neutron** becomes a proton and an electron. The electron flies out as the beta particle, and the atomic number rises by one.

Option A proton changes into a neutron would lower the atomic number. Option It loses two protons and two neutrons is alpha decay. Option It loses one of the electrons in its shells is ionisation, not a nuclear change.
""", "Page 621")

calc("medium", H, "The half-life of iodine-131 is 8 days. What mass of a 48 g sample is left after **24 days**?",
     "6 g", ["16 g", "12 g", "42 g"], "C", r"""
Number of half-lives $= \dfrac{24}{8} = 3$

$48 \rightarrow 24 \rightarrow 12 \rightarrow 6$ g

Option 16 g divides by 3 instead of halving three times. Option 12 g halves only twice. Option 42 g is the mass that has decayed.
""", Q(F(48, 2 ** 3), "g"), [Q(F(48, 3), "g"), Q(F(48, 2 ** 2), "g"), Q(48 - F(48, 2 ** 3), "g")])

idea("medium", N, "How does a **nuclear** reaction differ from a chemical reaction?",
     "It changes the nucleus, so a new element can form", ["It only moves electrons from atom to atom", "It is always faster when heated", "It gives out no energy"], "D", r"""
In a chemical reaction the nuclei stay the same. In a nuclear reaction the number of **protons** can change.

Option It only moves electrons from atom to atom describes a chemical reaction. Option It is always faster when heated is true of most chemical reactions, but radioactive decay is not changed by heat. Option It gives out no energy is wrong because it gives out far more than a chemical reaction.
""", "Page 616")

idea("medium", R, "A beam of radiation passes between two charged plates and bends slightly towards the **negative** plate. Which radiation is it?",
     "Alpha", ["Beta", "Gamma", "X-rays"], "A", r"""
**Alpha** particles have a charge of +2, so the negative plate attracts them. They bend only slightly because they are heavy.

Option Beta particles are negative and bend towards the positive plate. Option Gamma rays have no charge and go straight on. Option X-rays also have no charge.
""", "Page 617")

idea("medium", N, "$\\mathrm{^{14}_{7}N + {}^{4}_{2}He \\rightarrow {}^{17}_{8}O + X}$\n\nWhat is **X** in this reaction?",
     nuc(1, 1, "H"), [r"$\mathrm{^{1}_{0}n}$", r"$\mathrm{^{0}_{-1}e}$", nuc(2, 1, "H")], "B", r"""
Mass numbers: $14 + 4 = 17 + 1$. Atomic numbers: $7 + 2 = 8 + 1$.

So X has a mass number of 1 and an atomic number of 1. It is a **proton**.

Option $\mathrm{^{1}_{0}n}$ has the right mass number, but its atomic number is 0. Option $\mathrm{^{0}_{-1}e}$ has the wrong mass number and charge. Option """ + nuc(2, 1, "H") + r""" would make the mass numbers add up to 19.
""", "Page 625")

calc("medium", H, "The mass of a radioactive isotope falls from 40 g to 5 g in **36 hours**. What is its half-life?",
     "12 hours", ["4.5 hours", "9 hours", "18 hours"], "C", r"""
$40 \rightarrow 20 \rightarrow 10 \rightarrow 5$, which is **3 half-lives**.

$\dfrac{36}{3} = 12$ hours

Option 4.5 hours divides by 8, the number of times that the mass has become smaller. Option 9 hours divides by 4, because it counts the four masses instead of the steps between them. Option 18 hours divides by 2.
""", Q(F(36, 3), "hours"), [Q(F(36, 8), "hours"), Q(F(36, 4), "hours"), Q(F(36, 2), "hours")])

idea("medium", N, "In a nuclear reactor, what is the job of the **moderator**, such as graphite?",
     "To slow down the neutrons", ["To make more uranium", "To turn the reactor off", "To change neutrons into protons"], "D", r"""
**Slow** neutrons are captured more easily by uranium-235, so the chain reaction can continue.

Option To make more uranium is not its job. Option To turn the reactor off is done with control rods. Option To change neutrons into protons is not done by graphite.
""", "Page 628")

idea("medium", H, "A radioactive metal is changed into its **chloride**. What happens to its half-life?",
     "It stays the same", ["It becomes shorter", "It becomes longer", "It becomes zero"], "A", r"""
Forming a compound changes only the outer electrons. Decay depends on the **nucleus**, which does not change.

Option It becomes shorter is wrong because chlorine does not affect the nucleus. Option It becomes longer is wrong for the same reason. Option It becomes zero is wrong because the atoms are still radioactive in the compound.
""", "Pages 616, 621")

idea("medium", R, "Which statement about **gamma** decay is true?",
     "The mass number and the atomic number do not change", ["The mass number falls by 4", "The atomic number rises by 1", "The nucleus becomes heavier"], "B", r"""
Gamma rays are electromagnetic **waves**. The nucleus only loses extra energy.

Option The mass number falls by 4 describes alpha decay. Option The atomic number rises by 1 describes beta decay. Option The nucleus becomes heavier is wrong because nothing is added to it.
""", "Page 620")

idea("medium", N, "Farmers can give plants a fertiliser that contains radioactive **phosphorus-32**. Why?",
     "To follow where the phosphorus goes in the plant", ["To make the plant glow at night", "To kill the plant quickly", "To raise the temperature of the soil"], "C", r"""
It behaves like ordinary phosphorus, but a counter can **trace** its radiation. It is called a tracer.

Option To make the plant glow at night is not true. Option To kill the plant quickly is wrong because only a tiny amount is used. Option To raise the temperature of the soil is not possible with such small amounts.
""", "Pages 629-630")

# ======================= HARD =======================
assert ((238 - 226) // 4, 88 - (92 - 2 * 3)) == (3, 2)
idea("hard", R, "Uranium-238, $\\mathrm{^{238}_{92}U}$, changes by several steps into radium-226, $\\mathrm{^{226}_{88}Ra}$. How many **alpha** and how many **beta** particles are given out?",
     "3 alpha and 2 beta", ["3 alpha and 4 beta", "2 alpha and 3 beta", "2 alpha and 0 beta"], "D", r"""
Only alpha particles change the mass number: $\dfrac{238 - 226}{4} = 3$ alpha.

These lower the atomic number to $92 - 6 = 86$. It must rise to 88, so there are **2 beta** particles.

Option 3 alpha and 4 beta uses the fall in atomic number, 4, as the number of beta particles. Option 2 alpha and 3 beta swaps the two numbers. Option 2 alpha and 0 beta explains the atomic number but not the mass number.
""", "Page 621")

calc("hard", H, "The half-life of a radioactive isotope is 15 minutes. What percentage of it has **decayed** after 1 hour?",
     "93.75%", ["6.25%", "75%", "87.5%"], "A", r"""
1 hour is 4 half-lives, so the part left is $\left(\dfrac{1}{2}\right)^4 = \dfrac{1}{16} = 6.25\%$.

Decayed: $100 - 6.25 = 93.75\%$

Option 6.25% is the percentage that is left. Option 75% is for two half-lives. Option 87.5% is for three half-lives.
""", Q(100 - F(100, 2 ** 4), "%"), [Q(F(100, 2 ** 4), "%"), Q(100 - F(100, 2 ** 2), "%"), Q(100 - F(100, 2 ** 3), "%")])

idea("hard", N, "$\\mathrm{^{235}_{92}U + {}^{1}_{0}n \\rightarrow {}^{144}_{56}Ba + {}^{89}_{36}Kr + }$ neutrons\n\nHow many **neutrons** are given out in this fission?",
     "3", ["2", "1", "4"], "B", r"""
Total mass number on the left: $235 + 1 = 236$

On the right: $144 + 89 = 233$, so $236 - 233 = 3$ neutrons.

Option 2 forgets the neutron on the left. Option 1 counts only the neutron that starts the fission. Option 4 adds the neutron on the left again.
""", "Page 626")

calc("hard", H, "After **four** half-lives, 2.5 g of a radioactive isotope is left. What was the mass at the start?",
     "40 g", ["10 g", "20 g", "80 g"], "C", r"""
Work backwards by **doubling** four times: $2.5 \rightarrow 5 \rightarrow 10 \rightarrow 20 \rightarrow 40$ g

Option 10 g multiplies by 4 instead of $2^4$. Option 20 g doubles only three times. Option 80 g doubles five times.
""", Q(F("2.5") * 2 ** 4, "g"), [Q(F("2.5") * 4, "g"), Q(F("2.5") * 2 ** 3, "g"), Q(F("2.5") * 2 ** 5, "g")])

idea("hard", N, "In nuclear fission, the products have slightly **less** mass than the starting materials. What has happened to the missing mass?",
     "It has changed into energy", ["It has changed into electrons", "It has escaped as smoke", "It has dissolved in the coolant"], "D", r"""
Einstein's equation, $E = mc^2$, shows that a very small mass gives a **huge** amount of energy, because $c$ is so large.

Option It has changed into electrons is wrong because electrons also have mass and would be counted. Option It has escaped as smoke is wrong because nothing burns. Option It has dissolved in the coolant is wrong because dissolving does not destroy mass.
""", "Pages 626-627")

calc("hard", H, "Two radioactive isotopes, P and Q, start with **equal** masses. The half-life of P is 3 hours and that of Q is 6 hours. After 12 hours, how many times as much Q as P is left?",
     "4", ["2", "8", "16"], "A", r"""
P: 4 half-lives, so $\dfrac{1}{16}$ is left. Q: 2 half-lives, so $\dfrac{1}{4}$ is left.

$\dfrac{1}{4} \div \dfrac{1}{16} = 4$

Option 2 compares the two half-lives only. Option 8 uses three half-lives as the difference instead of two. Option 16 compares the starting mass of P with what is left of it.
""", F(1, 2 ** (12 // 6)) / F(1, 2 ** (12 // 3)), [F(6, 3), 2 ** 3, 2 ** 4])

idea("hard", N, "Why must waste from nuclear power stations be stored **safely** for a very long time?",
     "Some of its isotopes have very long half-lives", ["It catches fire at room temperature", "Its isotopes become more radioactive every year", "It reacts with all metals"], "B", r"""
These isotopes give out harmful radiation for **thousands** of years, and nothing can speed up their decay.

Option It catches fire at room temperature is not the reason. Option Its isotopes become more radioactive every year is wrong because the amount falls as they decay. Option It reacts with all metals is wrong because it is stored in metal containers.
""", "Pages 622, 629")

paper.write(sys.argv[1])
