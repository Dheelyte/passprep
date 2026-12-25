r"""SS3 Radioactivity and nuclear energy questions (New School Physics, Book 3, Chapter 10, pages 476-483).

Original questions that follow the chapter. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss3-radioactivity-and-nuclear-energy.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q  # also puts mcq.py on the path
from mcq import Ratio

paper = Paper("Atomic and Nuclear Physics")
calc, idea = paper.calc, paper.idea
R, N = "Radioactivity", "Nuclear reactions"

# ======================= EASY =======================
idea("easy", R, "Which radiation is stopped by a **sheet of paper**?",
     "Alpha particles", ["Beta particles", "Gamma rays", "X-rays"], "A", r"""
**Alpha particles** are heavy and strongly charged. They lose their energy very quickly, so a sheet of paper or a few centimetres of air stops them.

Option Beta particles pass through paper but are stopped by a few millimetres of aluminium. Option Gamma rays need thick lead or concrete. Option X-rays pass through paper easily.
""", "Book 3, page 477")

idea("easy", R, "Which radiation is **not** bent by a magnetic field?",
     "Gamma rays", ["Alpha particles", "Beta particles", "A beam of protons"], "B", r"""
Gamma rays are electromagnetic waves with **no charge**, so a magnetic field puts no force on them.

Option Alpha particles and Option A beam of protons have a positive charge, and Option Beta particles have a negative charge, so all of these are bent.
""", "Book 3, page 477")

calc("easy", R, "A radioactive substance has a half-life of 5 days. How much of an 80 g sample is left after **10 days**?",
     "20 g", ["40 g", "0 g", "16 g"], "C", r"""
10 days is **2** half-lives:

$80 \to 40 \to 20\text{ g}$

Option 40 g is left after only one half-life. Option 0 g takes all of it as gone after two half-lives, but only half of what is **left** decays each time. Option 16 g divides 80 by 5.
""", Q(20, "g"), [Q(40, "g"), Q(0, "g"), Q(16, "g")])

idea("easy", N, "Which process gives the **Sun** its energy?",
     "Nuclear fusion", ["Nuclear fission", "The burning of coal", "Radioactive decay of uranium"], "D", r"""
In the very hot centre of the Sun, light hydrogen nuclei join to form helium. This is **fusion**, and it gives out a very large amount of energy.

Option Nuclear fission is the splitting of heavy nuclei, as in a nuclear power station. Option The burning of coal needs oxygen and gives far too little energy. Option Radioactive decay of uranium gives heat inside the Earth, not in the Sun.
""", "Book 3, page 481")

idea("easy", R, "What is an **alpha particle** made of?",
     "Two protons and two neutrons", ["One fast electron", "One proton and one electron", "Four protons"], "A", r"""
An alpha particle is the nucleus of a helium atom, $^{4}_{2}\text{He}$. It has 2 protons and $4 - 2 = 2$ neutrons.

Option One fast electron is a beta particle. Option One proton and one electron make a hydrogen atom. Option Four protons would have a charge of 4 units, but an alpha particle has a charge of 2 units.
""", "Book 3, page 477")

idea("easy", R, "A sample of a radioactive substance is heated strongly. What happens to its **half-life**?",
     "It does not change", ["It becomes shorter", "It becomes longer", "It becomes zero"], "B", r"""
Radioactive decay takes place in the **nucleus**. Heat, pressure and chemical changes don't affect the nucleus, so the half-life stays the same.

Option It becomes shorter would mean that heat makes the decay faster. Option It becomes longer would mean that heat makes the decay slower. Option It becomes zero would mean that all the substance decays at once.
""", "Book 3, page 477")

idea("easy", N, "What is the **splitting** of a heavy nucleus into two smaller ones called?",
     "Nuclear fission", ["Nuclear fusion", "Ionisation", "Evaporation"], "C", r"""
In **fission**, a heavy nucleus such as uranium-235 splits into two smaller nuclei. It gives out energy and some neutrons.

Option Nuclear fusion is the joining of light nuclei. Option Ionisation is the removal of electrons from an atom. Option Evaporation is the change of a liquid into a vapour.
""", "Book 3, page 480")

idea("easy", R, "In which container should a school keep a source of **gamma rays**?",
     "A thick lead box", ["A glass bottle", "A cardboard box", "A plastic bag"], "D", r"""
Gamma rays pass through most materials. **Thick lead** absorbs them best.

Option A glass bottle, Option A cardboard box and Option A plastic bag let almost all the gamma rays through.
""", "Book 3, pages 477 and 480")

# ======================= MEDIUM =======================
calc("medium", R, r"A nucleus of polonium, $^{210}_{84}\text{Po}$, gives out an **alpha** particle. How many **neutrons** does the new nucleus have?",
     "124", ["126", "122", "125"], "A", r"""
An alpha particle, $^{4}_{2}\text{He}$, takes away 4 nucleons, and 2 of them are protons:

- new nucleon number: $210 - 4 = 206$
- new proton number: $84 - 2 = 82$
- neutrons: $206 - 82 = 124$

Option 126 is the number of neutrons **before** the decay. Option 122 takes away 4 neutrons, but an alpha particle has only 2. Option 125 is the number after a **beta** decay.
""", F((210 - 4) - (84 - 2)), [F(210 - 84), F(210 - 84 - 4), F(210 - 85)])

idea("medium", R, r"A nucleus of carbon-14, $^{14}_{6}\text{C}$, gives out a **beta** particle (an electron). Which nucleus is left?",
     r"$^{14}_{7}\text{N}$", [r"$^{14}_{5}\text{B}$", r"$^{13}_{6}\text{C}$", r"$^{10}_{4}\text{Be}$"], "B", r"""
In beta decay, a neutron changes into a proton and an electron. The number of nucleons stays the same, and there is **one more** proton:

- nucleon number: 14
- proton number: $6 + 1 = 7$

Option $^{14}_{5}\text{B}$ takes one from the proton number instead of adding one. Option $^{13}_{6}\text{C}$ takes one from the nucleon number. Option $^{10}_{4}\text{Be}$ is the result of an **alpha** decay.
""", "Book 3, page 479")

calc("medium", R, "The count rate from a radioactive source falls from 640 to 80 counts per minute in 12 hours. What is the half-life?",
     "4.0 hours", ["6.0 hours", "3.0 hours", "1.5 hours"], "C", r"""
$640 \to 320 \to 160 \to 80$ is **3** half-lives:

$\dfrac{12}{3} = 4.0\text{ hours}$

Option 6.0 hours halves the time. Option 3.0 hours counts 4 half-lives, because it counts the four numbers and not the three steps. Option 1.5 hours divides 12 by 8.
""", Q(4, "hours"), [Q(6, "hours"), Q(3, "hours"), Q(1.5, "hours")])

idea("medium", R, "Engineers put a radioactive tracer into an underground water pipe to find a leak. Why should the tracer have a **short** half-life?",
     "So that it does not stay radioactive for long afterwards", ["So that it gives out no radiation", "So that it moves through the pipe faster", "So that the pipe can absorb it"], "D", r"""
The tracer must last only long enough to find the leak. With a **short** half-life, the radiation soon becomes very weak, so it does little harm to people and to the water.

Option So that it gives out no radiation is wrong because a tracer must give out radiation to be detected. Option So that it moves through the pipe faster is wrong because it moves with the water. Option So that the pipe can absorb it is wrong because the half-life has nothing to do with this.
""", "applies Book 3, page 480")

calc("medium", R, r"The half-life of a radioactive gas is 30 s. What is its **decay constant**?",
     r"$0.0231\text{ s}^{-1}$", [r"$0.0333\text{ s}^{-1}$", r"$20.7900\text{ s}^{-1}$", r"$0.0116\text{ s}^{-1}$"], "A", r"""
$\lambda = \dfrac{0.693}{T} = \dfrac{0.693}{30} = 0.0231\text{ s}^{-1}$

Option $0.0333\text{ s}^{-1}$ uses 1 in place of 0.693. Option $20.7900\text{ s}^{-1}$ multiplies instead of dividing. Option $0.0116\text{ s}^{-1}$ divides by 2 again.
""", Q(.0231, "s^{-1}"), [Q(1 / 30, "s^{-1}"), Q(20.79, "s^{-1}"), Q(.01155, "s^{-1}")], rounded=True)

idea("medium", N, r"What is particle X in the reaction $^{27}_{13}\text{Al} + ^{1}_{0}\text{n} \to ^{24}_{11}\text{Na} + \text{X}$?",
     "An alpha particle", ["A proton", "A neutron", "A beta particle"], "B", r"""
The numbers must balance on the two sides:

- nucleon number of X: $27 + 1 - 24 = 4$
- proton number of X: $13 + 0 - 11 = 2$

So X is $^{4}_{2}\text{He}$, an **alpha particle**.

Option A proton has the numbers 1 and 1. Option A neutron has the numbers 1 and 0. Option A beta particle has the numbers 0 and $-1$.
""", "applies Book 3, page 479")

idea("medium", N, "What makes a **chain reaction** possible in uranium-235?",
     "Each fission gives out neutrons that can split more nuclei", ["Each fission gives out alpha particles that join nuclei together", "The uranium atoms burn in oxygen", "Uranium has a very short half-life"], "C", r"""
One neutron splits a nucleus, and this gives out 2 or 3 **new neutrons**. These can split other nuclei, and so on.

Option Each fission gives out alpha particles that join nuclei together is wrong because it is neutrons that carry the reaction on. Option The uranium atoms burn in oxygen is wrong because burning is a chemical change, not a nuclear one. Option Uranium has a very short half-life is wrong because the half-life of uranium-235 is about 700 million years.
""", "Book 3, pages 480-481")

calc("medium", N, r"In a nuclear reaction, the total mass falls by $2.0 \times 10^{-6}\text{ kg}$. How much energy is released? (Speed of light $= 3.0 \times 10^8\text{ m/s}$)",
     r"$1.8 \times 10^{11}\text{ J}$", [r"$6.0 \times 10^{2}\text{ J}$", r"$9.0 \times 10^{16}\text{ J}$", r"$9.0 \times 10^{10}\text{ J}$"], "D", r"""
$E = mc^2 = 2.0 \times 10^{-6} \times (3.0 \times 10^8)^2 = 1.8 \times 10^{11}\text{ J}$

Option $6.0 \times 10^{2}\text{ J}$ forgets to square the speed of light. Option $9.0 \times 10^{16}\text{ J}$ leaves out the mass. Option $9.0 \times 10^{10}\text{ J}$ uses $\dfrac{1}{2}mc^2$.
""", Q(1.8e11, "J"), [Q(600, "J"), Q(9e16, "J"), Q(9e10, "J")])

idea("medium", N, "What do the **control rods** in a nuclear reactor do?",
     "They absorb neutrons", ["They carry the heat away", "They supply the uranium", "They change heat into electricity"], "A", r"""
Control rods **absorb neutrons**. Pushing them in slows down the chain reaction, and pulling them out makes it faster.

Option They carry the heat away is the work of the coolant. Option They supply the uranium is the work of the fuel rods. Option They change heat into electricity is done outside the reactor by turbines and generators.
""", "applies Book 3, pages 480-481")

idea("medium", R, "Alpha and beta particles pass between two charged plates. The beta particles bend sharply towards the **positive** plate. What do the alpha particles do?",
     "They bend slightly towards the negative plate", ["They bend sharply towards the positive plate", "They go straight on", "They stop between the plates and fall"], "B", r"""
Alpha particles have a **positive** charge, so the negative plate attracts them. They are over 7000 times as heavy as beta particles, so their path bends much less.

Option They bend sharply towards the positive plate is wrong because this plate repels them. Option They go straight on is true of gamma rays, which have no charge. Option They stop between the plates and fall is wrong because the field only turns them.
""", "Book 3, pages 476-477")

calc("medium", R, "A counter near a source reads 460 counts per minute. With the source far away, it reads 60 counts per minute, because of background radiation. What does it read near the source after **two half-lives** of the source?",
     "160", ["100", "115", "260"], "C", r"""
1. Count rate from the source alone: $460 - 60 = 400$
2. After two half-lives: $400 \to 200 \to 100$
3. The background is still there: $100 + 60 = 160$

Option 100 forgets to add the background again. Option 115 divides 460 by 4, as if the background also decayed. Option 260 is the reading after only one half-life.
""", F(160), [F(100), F(115), F(260)])

# ======================= HARD =======================
calc("hard", R, r"Thorium, $^{232}_{90}\text{Th}$, changes into lead, $^{208}_{82}\text{Pb}$, by a series of alpha and beta decays. How many **beta** particles are given out?",
     "4", ["8", "12", "6"], "D", r"""
1. Only alpha decays change the nucleon number: $\dfrac{232 - 208}{4} = 6$ alpha particles
2. These lower the proton number by $6 \times 2 = 12$, to $90 - 12 = 78$
3. Each beta decay raises it by 1: $82 - 78 = 4$ beta particles

Option 8 is just the difference $90 - 82$. Option 12 is the fall in proton number due to the alpha particles. Option 6 is the number of **alpha** particles.
""", F(82 - (90 - 2 * (232 - 208) // 4)), [F(8), F(12), F(6)])

calc("hard", R, "Carbon-14 has a half-life of 5730 years. In a sample of old wood, the carbon-14 has fallen to **one-eighth** of its value in living wood. How old is the wood?",
     "17,190 years", ["11,460 years", "22,920 years", "45,840 years"], "A", r"""
$\dfrac{1}{8} = \left(\dfrac{1}{2}\right)^3$, so **3** half-lives have passed:

$3 \times 5730 = 17\,190\text{ years}$

Option 11,460 years counts only 2 half-lives, which leaves one-quarter. Option 22,920 years counts 4 half-lives. Option 45,840 years multiplies the half-life by 8.
""", Q(17190, "years"), [Q(11460, "years"), Q(22920, "years"), Q(45840, "years")])

calc("hard", R, "A radioactive substance has a half-life of 7 days. What fraction of it has **decayed** after 28 days?",
     r"$\dfrac{15}{16}$", [r"$\dfrac{1}{16}$", r"$\dfrac{1}{4}$", r"$\dfrac{3}{4}$"], "B", r"""
1. Number of half-lives: $\dfrac{28}{7} = 4$
2. Fraction left: $\left(\dfrac{1}{2}\right)^4 = \dfrac{1}{16}$
3. Fraction decayed: $1 - \dfrac{1}{16} = \dfrac{15}{16}$

Option $\dfrac{1}{16}$ is the fraction that is **left**. Option $\dfrac{1}{4}$ takes 4 half-lives as one-quarter. Option $\dfrac{3}{4}$ is the fraction decayed after only 2 half-lives.
""", F(15, 16), [F(1, 16), F(1, 4), F(3, 4)])

calc("hard", N, r"""The table shows the masses of the particles in the fusion reaction $^{2}_{1}\text{H} + ^{3}_{1}\text{H} \to ^{4}_{2}\text{He} + ^{1}_{0}\text{n}$.

| Particle | Mass (u) |
|---|---|
| $^{2}_{1}\text{H}$ | 2.0141 |
| $^{3}_{1}\text{H}$ | 3.0160 |
| $^{4}_{2}\text{He}$ | 4.0026 |
| $^{1}_{0}\text{n}$ | 1.0087 |

How much energy is released? (A mass of 1 u gives 931 MeV)""",
     "17.5 MeV", ["956.6 MeV", "35.0 MeV", "3.5 MeV"], "C", r"""
1. Mass before: $2.0141 + 3.0160 = 5.0301\text{ u}$
2. Mass after: $4.0026 + 1.0087 = 5.0113\text{ u}$
3. Loss of mass: $5.0301 - 5.0113 = 0.0188\text{ u}$
4. Energy: $0.0188 \times 931 = 17.5\text{ MeV}$

Option 956.6 MeV leaves out the neutron. Option 35.0 MeV doubles the answer. Option 3.5 MeV divides by the 5 nucleons, which gives the energy for each nucleon.
""", Q(.0188 * 931, "MeV"), [Q(1.0275 * 931, "MeV"), Q(2 * .0188 * 931, "MeV"), Q(.0188 * 931 / 5, "MeV")], rounded=True)

calc("hard", R, "Source P gives 800 counts per minute and has a half-life of 2 hours. Source Q gives 100 counts per minute and has a half-life of 4 hours. After how long do they give the **same** count rate?",
     "12 hours", ["6 hours", "3 hours", "9 hours"], "D", r"""
Find the rates every 4 hours. In 4 hours, P is halved **twice** and Q is halved **once**:

| Time | P | Q |
|---|---|---|
| 0 hours | 800 | 100 |
| 4 hours | 200 | 50 |
| 8 hours | 50 | 25 |
| 12 hours | 12.5 | 12.5 |

Option 6 hours is the time for P to fall to 100, but Q has also fallen by then. Option 3 hours has the number of half-lives in this fall. Option 9 hours uses 3 half-lives of 3 hours, the average of the two.
""", Q(4 * math.log2(8), "hours"), [Q(6, "hours"), Q(3, "hours"), Q(9, "hours")])

idea("hard", N, "Why does nuclear **fusion** need a temperature of many millions of degrees?",
     "The nuclei repel each other, so they must move very fast to come close enough to join", ["The nuclei must first melt before they can join", "The nuclei attract each other too strongly when they are cold", "Hydrogen does not exist at a low temperature"], "A", r"""
All nuclei are **positive**, so they repel each other. Only at a very high temperature do they move fast enough to come within reach of the strong nuclear force, which joins them.

Option The nuclei must first melt before they can join is wrong because melting is a change of whole solids, not of nuclei. Option The nuclei attract each other too strongly when they are cold is wrong because like charges repel at any temperature. Option Hydrogen does not exist at a low temperature is wrong because hydrogen is a gas at room temperature.
""", "Book 3, page 481")

calc("hard", N, r"Each fission of a uranium-235 nucleus releases 200 MeV. How many fissions are needed every **second** to give a power of 32 MW? ($1\text{ eV} = 1.6 \times 10^{-19}\text{ J}$)",
     r"$1.0 \times 10^{18}$", [r"$1.0 \times 10^{12}$", r"$1.0 \times 10^{24}$", r"$2.0 \times 10^{20}$"], "B", r"""
1. Energy of one fission: $200 \times 10^6 \times 1.6 \times 10^{-19} = 3.2 \times 10^{-11}\text{ J}$
2. Energy needed each second: $32 \times 10^6\text{ J}$
3. $\dfrac{32 \times 10^6}{3.2 \times 10^{-11}} = 1.0 \times 10^{18}$

Option $1.0 \times 10^{12}$ takes 32 MW as 32 W. Option $1.0 \times 10^{24}$ takes 200 MeV as 200 eV. Option $2.0 \times 10^{20}$ takes the energy of each fission as 1 MeV.
""", F(32 * 10**6) / (200 * 10**6 * F("1.6e-19")), [F(32) / (200 * 10**6 * F("1.6e-19")), F(32 * 10**6) / (200 * F("1.6e-19")), F(32 * 10**6) / (10**6 * F("1.6e-19"))])

paper.write(sys.argv[1])
