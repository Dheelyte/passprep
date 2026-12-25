r"""SS3 Energy levels, photoelectric effect and X-rays questions (New School Physics, Book 3, Chapter 11, pages 484-493).

Original questions that follow the chapter. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss3-photoelectric-effect-and-x-rays.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q  # also puts mcq.py on the path
from mcq import Ratio

paper = Paper("Atomic and Nuclear Physics")
calc, idea = paper.calc, paper.idea
L, P, X = "Energy levels and spectra", "Photoelectric effect", "Thermionic emission and X-rays"
h, c, e = 6.6e-34, 3e8, 1.6e-19

# ======================= EASY =======================
idea("easy", L, "What is the **ground state** of an atom?",
     "The state in which it has the least energy", ["The state in which it has lost an electron", "The state in which it has the most energy", "The state in which it touches the ground"], "A", r"""
An atom in its **ground state** has the lowest possible energy and is most stable. It must take in energy to reach a higher level.

Option The state in which it has lost an electron describes an ionised atom. Option The state in which it has the most energy is wrong because an atom with extra energy is **excited**. Option The state in which it touches the ground is wrong because the name has nothing to do with the soil.
""", "Book 3, pages 484-485")

idea("easy", P, "Ultraviolet light shines on a clean zinc plate. What comes out of the plate?",
     "Electrons", ["Protons", "Neutrons", "Zinc nuclei"], "B", r"""
The light gives energy to **electrons** near the surface of the metal, and some of them escape. This is the photoelectric effect.

Option Protons, Option Neutrons and Option Zinc nuclei are held in place far too strongly for light to remove them.
""", "Book 3, page 487")

calc("easy", L, r"What is the energy of a photon of frequency $5.0 \times 10^{14}\text{ Hz}$? ($h = 6.6 \times 10^{-34}\text{ J s}$)",
     r"$3.3 \times 10^{-19}\text{ J}$", [r"$1.3 \times 10^{-48}\text{ J}$", r"$7.6 \times 10^{47}\text{ J}$", r"$9.9 \times 10^{-11}\text{ J}$"], "C", r"""
$E = hf = 6.6 \times 10^{-34} \times 5.0 \times 10^{14} = 3.3 \times 10^{-19}\text{ J}$

Option $1.3 \times 10^{-48}\text{ J}$ divides $h$ by $f$. Option $7.6 \times 10^{47}\text{ J}$ divides $f$ by $h$. Option $9.9 \times 10^{-11}\text{ J}$ multiplies by the speed of light as well, which is needed only with the wavelength.
""", Q(h * 5e14, "J"), [Q(h / 5e14, "J"), Q(5e14 / h, "J"), Q(h * 5e14 * c, "J")], rounded=True)

idea("easy", X, "Why is the target in an X-ray tube made of **tungsten**?",
     "It has a very high melting point", ["It is the lightest metal", "It is a good magnet", "It is an insulator"], "D", r"""
Most of the energy of the electrons changes into **heat** when they hit the target. Tungsten does not melt until about $3400^\circ\text{C}$.

Option It is the lightest metal is wrong because tungsten is one of the densest metals. Option It is a good magnet is wrong because tungsten is not magnetic like iron. Option It is an insulator is wrong because the target must conduct the current.
""", "Book 3, page 489")

calc("easy", L, r"What is 3 eV in joules? ($1\text{ eV} = 1.6 \times 10^{-19}\text{ J}$)",
     r"$4.8 \times 10^{-19}\text{ J}$", [r"$1.9 \times 10^{19}\text{ J}$", r"$5.3 \times 10^{-20}\text{ J}$", r"$1.6 \times 10^{-19}\text{ J}$"], "A", r"""
$3 \times 1.6 \times 10^{-19} = 4.8 \times 10^{-19}\text{ J}$

Option $1.9 \times 10^{19}\text{ J}$ divides 3 by $1.6 \times 10^{-19}$. Option $5.3 \times 10^{-20}\text{ J}$ divides $1.6 \times 10^{-19}$ by 3. Option $1.6 \times 10^{-19}\text{ J}$ is only 1 eV.
""", Q(4.8e-19, "J"), [Q(3 / e, "J"), Q(e / 3, "J"), Q(e, "J")], rounded=True)

idea("easy", P, "What is the least energy needed to free an electron from the surface of a metal called?",
     "The work function", ["The threshold frequency", "The stopping potential", "The kinetic energy"], "B", r"""
Each metal has its own **work function**, $W = hf_0$. A photon with less energy than this can't free an electron.

Option The threshold frequency is the lowest **frequency** of light that can free an electron. Option The stopping potential is the voltage that just stops the fastest electrons. Option The kinetic energy is what the electron has left after it has escaped.
""", "Book 3, page 488")

idea("easy", L, "A scientist studies the **line spectrum** of the light from a hot gas. What can they find out?",
     "Which elements are in the gas", ["The colour of the container", "The mass of the container", "The age of the scientist's lamp"], "C", r"""
The atoms of each element give out light of only certain wavelengths. So each element has its own set of lines, like a **fingerprint**.

Option The colour of the container, Option The mass of the container and Option The age of the scientist's lamp do not affect the lines of the gas.
""", "Book 3, page 486")

idea("easy", P, "Which of these uses a **photocell**?",
     "A street lamp that switches itself on at night", ["A mercury thermometer", "A simple pendulum", "A car battery"], "D", r"""
A photocell gives a current when light falls on it. When it gets dark, the current stops, and this switches on the **street lamp**.

Option A mercury thermometer works by expansion. Option A simple pendulum works by gravity. Option A car battery works by a chemical change.
""", "Book 3, page 487")

# ======================= MEDIUM =======================
calc("medium", P, "Photons of energy 5.0 eV fall on a metal whose work function is 2.3 eV. What is the greatest **kinetic energy** of the electrons that come out?",
     "2.7 eV", ["7.3 eV", "2.2 eV", "2.3 eV"], "A", r"""
Part of the photon's energy frees the electron, and the rest becomes kinetic energy:

$E = hf - W = 5.0 - 2.3 = 2.7\text{ eV}$

Option 7.3 eV adds the work function instead of taking it away. Option 2.2 eV divides 5.0 by 2.3. Option 2.3 eV is the work function itself.
""", Q(2.7, "eV"), [Q(7.3, "eV"), Q(5 / 2.3, "eV"), Q(2.3, "eV")], rounded=True)

idea("medium", P, "Light of one colour frees electrons from a metal. The light is made **brighter**, but the colour stays the same. What changes?",
     "More electrons come out each second, with the same greatest energy", ["The same number of electrons come out, with more energy", "More electrons come out each second, with more energy", "Nothing changes"], "B", r"""
Brighter light has **more photons** each second, so more electrons come out. The energy of each photon, $hf$, depends only on the colour, so the greatest energy of the electrons stays the same.

Option The same number of electrons come out, with more energy is what happens if the frequency is raised and the number of photons is kept the same. Option More electrons come out each second, with more energy would need more photons and a higher frequency. Option Nothing changes is wrong because the current increases.
""", "Book 3, page 487")

calc("medium", P, r"The work function of a metal is $3.3 \times 10^{-19}\text{ J}$. What is its **threshold frequency**? ($h = 6.6 \times 10^{-34}\text{ J s}$)",
     r"$5.0 \times 10^{14}\text{ Hz}$", [r"$2.0 \times 10^{-15}\text{ Hz}$", r"$2.2 \times 10^{-52}\text{ Hz}$", r"$1.0 \times 10^{15}\text{ Hz}$"], "C", r"""
$W = hf_0$, so

$f_0 = \dfrac{W}{h} = \dfrac{3.3 \times 10^{-19}}{6.6 \times 10^{-34}} = 5.0 \times 10^{14}\text{ Hz}$

Option $2.0 \times 10^{-15}\text{ Hz}$ turns the fraction upside down. Option $2.2 \times 10^{-52}\text{ Hz}$ multiplies the two numbers. Option $1.0 \times 10^{15}\text{ Hz}$ doubles the answer.
""", Q(3.3e-19 / h, "Hz"), [Q(h / 3.3e-19, "Hz"), Q(h * 3.3e-19, "Hz"), Q(2 * 3.3e-19 / h, "Hz")], rounded=True)

idea("medium", P, "Dim **red** light frees no electrons from a certain metal. A student then uses very bright red light of the same colour. What happens?",
     "Still no electrons come out, because each photon has too little energy", ["Electrons come out, because the total energy is now large", "Electrons come out slowly at first and then faster", "Positive ions come out, because the light is too bright"], "D", r"""
One electron takes the energy of **one photon**. If $hf$ is less than the work function, no photon can free an electron, however many photons there are.

Option Electrons come out, because the total energy is now large would be true if light gave its energy smoothly, as an ordinary wave does. Experiments show that it does not. Option Electrons come out slowly at first and then faster is wrong because none come out. Option Positive ions come out, because the light is too bright is wrong because light does not remove the heavy ions.
""", "Book 3, pages 487-488")

calc("medium", L, r"In a hydrogen atom, the energy of the first level is $-13.6\text{ eV}$ and that of the second level is $-3.4\text{ eV}$. An electron falls from the second level to the first. What is the energy of the photon?",
     "10.2 eV", ["17.0 eV", "4.0 eV", "13.6 eV"], "A", r"""
The photon takes the **difference** between the two levels:

$-3.4 - (-13.6) = 10.2\text{ eV}$

Option 17.0 eV adds the two numbers. Option 4.0 eV divides 13.6 by 3.4. Option 13.6 eV is the energy needed to remove the electron from the atom completely.
""", Q(10.2, "eV"), [Q(17, "eV"), Q(4, "eV"), Q(13.6, "eV")])

idea("medium", X, "The voltage across an X-ray tube is **increased**. What happens to the X-rays?",
     "They have a shorter wavelength and pass through matter more easily", ["They have a longer wavelength and pass through matter less easily", "They travel faster than before", "They become negatively charged"], "B", r"""
The electrons hit the target with more energy, so the X-ray photons have more energy too. They have a higher frequency and a **shorter wavelength**. These are called hard X-rays.

Option They have a longer wavelength and pass through matter less easily is what happens when the voltage is **lowered**. Option They travel faster than before is wrong because all X-rays travel at the speed of light. Option They become negatively charged is wrong because X-rays have no charge.
""", "Book 3, page 490")

calc("medium", L, r"An atom gives out a photon of energy $4.0 \times 10^{-19}\text{ J}$. What is the **wavelength** of the light? ($h = 6.6 \times 10^{-34}\text{ J s}$, $c = 3.0 \times 10^8\text{ m/s}$)",
     r"$4.95 \times 10^{-7}\text{ m}$", [r"$1.65 \times 10^{-15}\text{ m}$", r"$2.02 \times 10^{6}\text{ m}$", r"$6.06 \times 10^{14}\text{ m}$"], "C", r"""
$E = \dfrac{hc}{\lambda}$, so

$\lambda = \dfrac{hc}{E} = \dfrac{6.6 \times 10^{-34} \times 3.0 \times 10^8}{4.0 \times 10^{-19}} = 4.95 \times 10^{-7}\text{ m}$

Option $1.65 \times 10^{-15}\text{ m}$ leaves out the speed of light. Option $2.02 \times 10^{6}\text{ m}$ turns the fraction upside down. Option $6.06 \times 10^{14}\text{ m}$ has the number for the **frequency** in hertz.
""", Q(h * c / 4e-19, "m"), [Q(h / 4e-19, "m"), Q(4e-19 / (h * c), "m"), Q(4e-19 / h, "m")], rounded=True)

idea("medium", L, "The spectrum of sunlight has many thin **dark lines** across it. What causes them?",
     "Cooler gases round the Sun absorb light of these wavelengths", ["The Sun has dark spots that give no light", "Dust in the air blocks these colours", "The prism absorbs these colours"], "D", r"""
Atoms in the cooler outer gases **absorb** the same wavelengths that they give out when they are hot. So these wavelengths are weaker in the light that reaches us. This is an absorption spectrum.

Option The Sun has dark spots that give no light is wrong because a dark spot weakens all the colours, not single lines. Option Dust in the air blocks these colours is wrong because dust weakens a wide range of colours. Option The prism absorbs these colours is wrong because clear glass lets all the visible colours through.
""", "Book 3, pages 472 and 486")

idea("medium", X, "In an X-ray tube, the current in the hot **filament** is increased, but the tube voltage stays the same. What is the effect?",
     "More X-rays are produced each second", ["The X-rays have a shorter wavelength", "The X-rays have a longer wavelength", "No more X-rays are produced"], "A", r"""
A hotter filament gives out **more electrons** each second. More electrons hit the target, so the X-ray beam is more intense.

Option The X-rays have a shorter wavelength needs a higher tube voltage. Option The X-rays have a longer wavelength needs a lower tube voltage. Option No more X-rays are produced is wrong because more electrons now hit the target.
""", "Book 3, page 490")

calc("medium", P, r"The fastest electrons from a metal surface have a kinetic energy of $2.4 \times 10^{-19}\text{ J}$. What voltage just **stops** them? (Charge of electron $= 1.6 \times 10^{-19}\text{ C}$)",
     "1.5 V", ["0.7 V", "2.4 V", "3.0 V"], "B", r"""
The work done against the voltage equals the kinetic energy:

$eV = E$, so $V = \dfrac{2.4 \times 10^{-19}}{1.6 \times 10^{-19}} = 1.5\text{ V}$

Option 0.7 V turns the fraction upside down. Option 2.4 V forgets to divide by the charge. Option 3.0 V doubles the answer.
""", Q(1.5, "V"), [Q(1 / 1.5, "V"), Q(2.4, "V"), Q(3, "V")], rounded=True)

calc("medium", X, r"The voltage across an X-ray tube is 30 kV. What is the energy of each electron when it **hits** the target? (Charge of electron $= 1.6 \times 10^{-19}\text{ C}$)",
     r"$4.8 \times 10^{-15}\text{ J}$", [r"$4.8 \times 10^{-18}\text{ J}$", r"$1.9 \times 10^{23}\text{ J}$", r"$2.4 \times 10^{-15}\text{ J}$"], "C", r"""
$W = eV = 1.6 \times 10^{-19} \times 30\,000 = 4.8 \times 10^{-15}\text{ J}$

Option $4.8 \times 10^{-18}\text{ J}$ takes 30 kV as 30 V. Option $1.9 \times 10^{23}\text{ J}$ divides the voltage by the charge. Option $2.4 \times 10^{-15}\text{ J}$ multiplies by an extra $\dfrac{1}{2}$.
""", Q(4.8e-15, "J"), [Q(4.8e-18, "J"), Q(3e4 / e, "J"), Q(2.4e-15, "J")], rounded=True)

# ======================= HARD =======================
calc("hard", X, r"What is the **shortest** wavelength of the X-rays from a tube that works at 20 kV? ($h = 6.6 \times 10^{-34}\text{ J s}$, $c = 3.0 \times 10^8\text{ m/s}$, $e = 1.6 \times 10^{-19}\text{ C}$)",
     r"$6.2 \times 10^{-11}\text{ m}$", [r"$6.2 \times 10^{-8}\text{ m}$", r"$1.2 \times 10^{-10}\text{ m}$", r"$2.1 \times 10^{-19}\text{ m}$"], "D", r"""
The wavelength is shortest when **all** the energy of one electron goes to one photon:

$eV = \dfrac{hc}{\lambda}$

$\lambda = \dfrac{hc}{eV} = \dfrac{6.6 \times 10^{-34} \times 3.0 \times 10^8}{1.6 \times 10^{-19} \times 20\,000} = 6.2 \times 10^{-11}\text{ m}$

Option $6.2 \times 10^{-8}\text{ m}$ takes 20 kV as 20 V. Option $1.2 \times 10^{-10}\text{ m}$ gives only half the energy to the photon. Option $2.1 \times 10^{-19}\text{ m}$ leaves out the speed of light.
""", Q(h * c / (e * 2e4), "m"), [Q(h * c / (e * 20), "m"), Q(2 * h * c / (e * 2e4), "m"), Q(h / (e * 2e4), "m")], rounded=True)

calc("hard", P, r"Light of wavelength $2.5 \times 10^{-7}\text{ m}$ falls on a metal of work function 2.45 eV. What is the greatest kinetic energy of the electrons? ($h = 6.6 \times 10^{-34}\text{ J s}$, $c = 3.0 \times 10^8\text{ m/s}$, $1\text{ eV} = 1.6 \times 10^{-19}\text{ J}$)",
     "2.50 eV", ["7.40 eV", "4.95 eV", "2.02 eV"], "A", r"""
1. Energy of a photon: $\dfrac{hc}{\lambda} = \dfrac{6.6 \times 10^{-34} \times 3.0 \times 10^8}{2.5 \times 10^{-7}} = 7.92 \times 10^{-19}\text{ J}$
2. In eV: $\dfrac{7.92 \times 10^{-19}}{1.6 \times 10^{-19}} = 4.95\text{ eV}$
3. Kinetic energy: $4.95 - 2.45 = 2.50\text{ eV}$

Option 7.40 eV adds the work function. Option 4.95 eV is the energy of the photon. Option 2.02 eV divides 4.95 by 2.45.
""", Q(h * c / 2.5e-7 / e - 2.45, "eV"), [Q(h * c / 2.5e-7 / e + 2.45, "eV"), Q(h * c / 2.5e-7 / e, "eV"), Q(h * c / 2.5e-7 / e / 2.45, "eV")], rounded=True)

calc("hard", P, r"The fastest electrons from a metal have a kinetic energy of $1.82 \times 10^{-19}\text{ J}$. What is their **speed**? (Mass of electron $= 9.1 \times 10^{-31}\text{ kg}$)",
     r"$6.3 \times 10^{5}\text{ m/s}$", [r"$4.5 \times 10^{5}\text{ m/s}$", r"$4.0 \times 10^{11}\text{ m/s}$", r"$2.0 \times 10^{11}\text{ m/s}$"], "B", r"""
$\dfrac{1}{2}mv^2 = E$, so

$v = \sqrt{\dfrac{2E}{m}} = \sqrt{\dfrac{2 \times 1.82 \times 10^{-19}}{9.1 \times 10^{-31}}} = \sqrt{4.0 \times 10^{11}} = 6.3 \times 10^5\text{ m/s}$

Option $4.5 \times 10^{5}\text{ m/s}$ leaves out the 2. Option $4.0 \times 10^{11}\text{ m/s}$ forgets the square root, and it is faster than light, which is impossible. Option $2.0 \times 10^{11}\text{ m/s}$ leaves out both the 2 and the square root.
""", Q(math.sqrt(4e11), "m/s"), [Q(math.sqrt(2e11), "m/s"), Q(4e11, "m/s"), Q(2e11, "m/s")], rounded=True)

calc("hard", L, "The electrons of many hydrogen atoms are in the **fourth** energy level. They fall to the first level, some directly and some in steps. How many different wavelengths of light can be given out?",
     "6", ["3", "4", "12"], "C", r"""
Count every possible jump down:

- from level 4: to 3, 2 or 1 (3 jumps)
- from level 3: to 2 or 1 (2 jumps)
- from level 2: to 1 (1 jump)

Total: $3 + 2 + 1 = 6$

Option 3 counts only the jumps that start from level 4. Option 4 counts the levels, not the jumps. Option 12 counts each jump twice, both up and down.
""", F(math.comb(4, 2)), [F(3), F(4), F(12)])

calc("hard", P, r"""The table shows the greatest kinetic energy of the electrons freed from a metal by light of two frequencies.

| Frequency (Hz) | Greatest kinetic energy (eV) |
|---|---|
| $6.0 \times 10^{14}$ | 0.50 |
| $9.0 \times 10^{14}$ | 1.74 |

What value of **Planck's constant** do these results give? ($1\text{ eV} = 1.6 \times 10^{-19}\text{ J}$)""",
     r"$6.6 \times 10^{-34}\text{ J s}$", [r"$1.3 \times 10^{-34}\text{ J s}$", r"$3.1 \times 10^{-34}\text{ J s}$", r"$4.1 \times 10^{-15}\text{ J s}$"], "D", r"""
$E = hf - W$, and $W$ is the same both times. So $h$ is the change in $E$ divided by the change in $f$:

$h = \dfrac{(1.74 - 0.50) \times 1.6 \times 10^{-19}}{(9.0 - 6.0) \times 10^{14}} = \dfrac{1.984 \times 10^{-19}}{3.0 \times 10^{14}} = 6.6 \times 10^{-34}\text{ J s}$

Option $1.3 \times 10^{-34}\text{ J s}$ uses only the first row and forgets the work function. Option $3.1 \times 10^{-34}\text{ J s}$ does the same with the second row. Option $4.1 \times 10^{-15}\text{ J s}$ forgets to change eV to joules.
""", Q(1.24 * e / 3e14, "J s"), [Q(.5 * e / 6e14, "J s"), Q(1.74 * e / 9e14, "J s"), Q(1.24 / 3e14, "J s")], rounded=True)

calc("hard", L, r"A lamp gives out 30 W of red light of wavelength $6.6 \times 10^{-7}\text{ m}$. How many **photons** does it give out each second? ($h = 6.6 \times 10^{-34}\text{ J s}$, $c = 3.0 \times 10^8\text{ m/s}$)",
     r"$1.0 \times 10^{20}$", [r"$3.0 \times 10^{28}$", r"$1.0 \times 10^{23}$", r"$9.0 \times 10^{-18}$"], "A", r"""
1. Energy of one photon: $\dfrac{hc}{\lambda} = \dfrac{6.6 \times 10^{-34} \times 3.0 \times 10^8}{6.6 \times 10^{-7}} = 3.0 \times 10^{-19}\text{ J}$
2. Energy given out each second: 30 J
3. $\dfrac{30}{3.0 \times 10^{-19}} = 1.0 \times 10^{20}$

Option $3.0 \times 10^{28}$ leaves out the speed of light. Option $1.0 \times 10^{23}$ takes 30 W as 30 kW. Option $9.0 \times 10^{-18}$ multiplies 30 by the energy of one photon.
""", F(30) / F("3e-19"), [F(30) / F("1e-27"), F(30000) / F("3e-19"), F(30) * F("3e-19")])

idea("hard", L, "An atom needs 10 eV to go from its ground state to the next level, and 14 eV to lose an electron. A free electron of energy **12 eV** hits this atom. What can happen?",
     "The atom goes to the next level, and the free electron keeps 2 eV", ["The atom loses an electron, and the free electron keeps 2 eV", "The atom takes all 12 eV and stays between two levels", "Nothing, because the energy is not exactly 10 eV"], "B", r"""
The atom can take only the exact energy between two of its levels, 10 eV. A free electron can give **part** of its energy, so it keeps $12 - 10 = 2\text{ eV}$.

Option The atom loses an electron, and the free electron keeps 2 eV is wrong because this needs 14 eV. Option The atom takes all 12 eV and stays between two levels is wrong because no level exists there. Option Nothing, because the energy is not exactly 10 eV is true of a **photon**, which must give all its energy or none.
""", "applies Book 3, pages 485-486")

paper.write(sys.argv[1])
