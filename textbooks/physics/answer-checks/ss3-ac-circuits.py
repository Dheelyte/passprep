r"""SS3 A.C. circuits questions (New School Physics, Book 3, Chapter 8, pages 458-469).

Original questions that follow the chapter. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss3-ac-circuits.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q  # also puts mcq.py on the path
from mcq import Ratio

paper = Paper("Alternating Current Circuits")
calc, idea = paper.calc, paper.idea
P, X, R = "Peak and r.m.s. values", "Reactance and impedance", "Resonance and power in a.c. circuits"
r2 = math.sqrt(2)

def sind(a): return math.sin(math.radians(a))
def cosd(a): return math.cos(math.radians(a))
def tand(a): return math.tan(math.radians(a))



# ======================= EASY =======================
calc("easy", P, "The peak value of an alternating current is 20 A. What is its **r.m.s.** value?",
     "14.1 A", ["10.0 A", "28.3 A", "20.0 A"], "A", r"""
$I_{rms} = \dfrac{I_0}{\sqrt{2}} = \dfrac{20}{1.414} = 14.1\text{ A}$

Option 10.0 A divides by 2 instead of $\sqrt{2}$. Option 28.3 A multiplies by $\sqrt{2}$, but the r.m.s. value is **smaller** than the peak value. Option 20.0 A is the peak value.
""", Q(20 / r2, "A"), [Q(10, "A"), Q(20 * r2, "A"), Q(20, "A")], rounded=True)

idea("easy", X, "In which unit is the **impedance** of an a.c. circuit measured?",
     "Ohm", ["Henry", "Farad", "Watt"], "B", r"""
Impedance is the total opposition to an alternating current: $Z = \dfrac{V}{I}$. So its unit is the **ohm**, as for resistance.

Option Henry is the unit of inductance. Option Farad is the unit of capacitance. Option Watt is the unit of power.
""", "Book 3, page 461")

calc("easy", X, r"What is the reactance of a 0.1 H inductor at a frequency of 50 Hz? (Take $\pi = 3.14$)",
     r"$31.4\ \Omega$", [r"$5.0\ \Omega$", r"$15.7\ \Omega$", r"$314.0\ \Omega$"], "C", r"""
$X_L = 2\pi fL = 2 \times 3.14 \times 50 \times 0.1 = 31.4\ \Omega$

Option $5.0\ \Omega$ leaves out $2\pi$. Option $15.7\ \Omega$ leaves out the 2. Option $314.0\ \Omega$ leaves out the inductance.
""", Q(31.4, "Ω"), [Q(5, "Ω"), Q(15.7, "Ω"), Q(314, "Ω")])

idea("easy", X, "An alternating voltage is connected to a pure **resistor**. How do the current and the voltage compare?",
     "They reach their peaks at the same time", ["The current reaches its peak a quarter of a cycle earlier", "The current reaches its peak a quarter of a cycle later", "The current reaches its peak half a cycle later"], "D", r"""
In a resistor, $I = \dfrac{V}{R}$ at every moment. So the current and the voltage are **in phase**.

Option The current reaches its peak a quarter of a cycle earlier is true of a capacitor. Option The current reaches its peak a quarter of a cycle later is true of an inductor. Option The current reaches its peak half a cycle later is not true of any of the three.
""", "Book 3, page 459")

calc("easy", P, r"An alternating voltage is given by $V = 20\sin 100\pi t$, where $V$ is in volts and $t$ in seconds. What is its **peak** value?",
     "20.0 V", ["100.0 V", "50.0 V", "14.1 V"], "A", r"""
Compare with $V = V_0\sin 2\pi ft$. The number in front of the sine is the peak value, $V_0 = 20.0\text{ V}$.

Option 100.0 V takes the number inside the sine. Option 50.0 V has the number for the **frequency**, since $2\pi f = 100\pi$. Option 14.1 V is the r.m.s. value.
""", Q(20, "V"), [Q(100, "V"), Q(50, "V"), Q(20 / r2, "V")], rounded=True)

idea("easy", R, "A series circuit contains a resistor, an inductor and a capacitor. Which two quantities are **equal** at resonance?",
     "The two reactances", ["The resistance and the impedance of the capacitor", "The inductance and the capacitance", "The peak current and the r.m.s. current"], "B", r"""
At resonance, $X_L = X_C$. The two reactances **cancel**, so the impedance is just the resistance and the current is largest.

Option The resistance and the impedance of the capacitor need not be equal. Option The inductance and the capacitance have different units, so they can't be equal. Option The peak current and the r.m.s. current are never equal, because the peak is $\sqrt{2}$ times as large.
""", "Book 3, page 465")

idea("easy", P, "The mains supply in a house is marked **230 V a.c.** Which value of the voltage is this?",
     "The r.m.s. value", ["The peak value", "The average value over a cycle", "The lowest value"], "C", r"""
Supplies and a.c. meters are marked in **r.m.s.** values. This is the steady voltage that would give the same heating effect.

Option The peak value is larger, about 325 V. Option The average value over a cycle is zero, because the voltage is positive for half the time and negative for the other half. Option The lowest value is about $-325\text{ V}$.
""", "Book 3, pages 458-459")

idea("easy", X, "Which of these lets an **alternating** current flow in a circuit but blocks a steady direct current?",
     "A capacitor", ["A resistor", "An inductor", "A closed switch"], "D", r"""
There is an insulator between the plates of a **capacitor**, so a steady current can't flow. An alternating voltage charges and discharges it again and again, so a current keeps flowing in the wires.

Option A resistor and Option A closed switch let both kinds of current flow. Option An inductor does the opposite: it lets direct current flow easily and opposes alternating current.
""", "Book 3, pages 459-460")

# ======================= MEDIUM =======================
calc("medium", X, r"A resistance of $30\ \Omega$ and an inductor of reactance $40\ \Omega$ are in series. What is the **impedance**?",
     r"$50.0\ \Omega$", [r"$70.0\ \Omega$", r"$10.0\ \Omega$", r"$26.5\ \Omega$"], "A", r"""
$Z = \sqrt{R^2 + X_L^2} = \sqrt{30^2 + 40^2} = \sqrt{2500} = 50.0\ \Omega$

Option $70.0\ \Omega$ adds the two, but their voltages are not in phase. Option $10.0\ \Omega$ subtracts them. Option $26.5\ \Omega$ subtracts the squares instead of adding them.
""", Q(50, "Ω"), [Q(70, "Ω"), Q(10, "Ω"), Q(math.sqrt(700), "Ω")], rounded=True)

calc("medium", X, r"What is the reactance of a $4\ \mu\text{F}$ capacitor at a frequency of 100 Hz? (Take $\pi = 3.14$)",
     r"$398\ \Omega$", [r"$2500\ \Omega$", r"$796\ \Omega$", r"$199\ \Omega$"], "B", r"""
$X_C = \dfrac{1}{2\pi fC} = \dfrac{1}{2 \times 3.14 \times 100 \times 4 \times 10^{-6}} = 398\ \Omega$

Option $2500\ \Omega$ leaves out $2\pi$. Option $796\ \Omega$ leaves out the 2. Option $199\ \Omega$ divides by 2 twice.
""", Q(1 / (6.28 * 4e-4), "Ω"), [Q(2500, "Ω"), Q(1 / (3.14 * 4e-4), "Ω"), Q(1 / (12.56 * 4e-4), "Ω")], rounded=True)

idea("medium", X, "An alternating voltage is connected to a pure **capacitor**. How is the current related to the voltage?",
     r"The current leads the voltage by $90^\circ$", [r"The current lags behind the voltage by $90^\circ$", "The current is in phase with the voltage", r"The current leads the voltage by $180^\circ$"], "C", r"""
The current is largest when the capacitor begins to charge. At that moment its voltage is still zero. So the current is **ahead** by a quarter of a cycle, $90^\circ$.

Option The current lags behind the voltage by $90^\circ$ is true of an **inductor**. Option The current is in phase with the voltage is true of a resistor. Option The current leads the voltage by $180^\circ$ is half a cycle, which is too much.
""", "Book 3, page 460")

calc("medium", X, "In a series circuit, the r.m.s. voltages are 60 V across the resistor, 100 V across the inductor and 20 V across the capacitor. What is the voltage of the **supply**?",
     "100 V", ["180 V", "80 V", "140 V"], "D", r"""
The voltages across the inductor and the capacitor are in **opposite** phase, and their difference is at right angles to $V_R$:

$V = \sqrt{V_R^2 + (V_L - V_C)^2} = \sqrt{60^2 + 80^2} = 100\text{ V}$

Option 180 V adds all three. Option 80 V is only the difference $V_L - V_C$. Option 140 V adds 60 V to this difference.
""", Q(100, "V"), [Q(180, "V"), Q(80, "V"), Q(140, "V")])

calc("medium", R, r"An a.c. circuit has a resistance of $40\ \Omega$ and an impedance of $50\ \Omega$. What is its **power factor**?",
     "0.80", ["1.25", "0.60", "0.20"], "A", r"""
$\cos\phi = \dfrac{R}{Z} = \dfrac{40}{50} = 0.80$

Option 1.25 turns the fraction upside down, but a power factor can't be more than 1. Option 0.60 is the sine of the phase angle. Option 0.20 is $1 - 0.80$.
""", F(4, 5), [F(5, 4), F(3, 5), F(1, 5)])

calc("medium", R, "An a.c. motor takes an r.m.s. current of 2 A from a 100 V r.m.s. supply. Its power factor is 0.6. What average power does it use?",
     "120 W", ["200 W", "160 W", "333 W"], "B", r"""
$P = IV\cos\phi = 2 \times 100 \times 0.6 = 120\text{ W}$

Option 200 W leaves out the power factor. Option 160 W uses $\sin\phi = 0.8$. Option 333 W divides by the power factor instead of multiplying.
""", Q(120, "W"), [Q(200, "W"), Q(160, "W"), Q(200 / .6, "W")], rounded=True)

idea("medium", X, "The frequency of an a.c. supply is **increased**. What happens to the reactance of an inductor and to that of a capacitor?",
     "The inductor's reactance increases, and the capacitor's decreases", ["Both reactances increase", "Both reactances decrease", "The inductor's reactance decreases, and the capacitor's increases"], "C", r"""
$X_L = 2\pi fL$, so it is **proportional** to the frequency. $X_C = \dfrac{1}{2\pi fC}$, so it is **inversely** proportional to the frequency.

Option Both reactances increase is wrong for the capacitor. Option Both reactances decrease is wrong for the inductor. Option The inductor's reactance decreases, and the capacitor's increases happens when the frequency is lowered.
""", "Book 3, pages 460-461")

calc("medium", P, r"An alternating current is given by $I = 8\sin 100\pi t$, where $I$ is in amperes and $t$ in seconds. What is the current at $t = \dfrac{1}{600}\text{ s}$?",
     "4.0 A", ["8.0 A", "6.9 A", "5.7 A"], "D", r"""
$100\pi t = \dfrac{100\pi}{600} = \dfrac{\pi}{6}\text{ rad} = 30^\circ$

$I = 8\sin 30^\circ = 4.0\text{ A}$

Option 8.0 A is the peak value, which is reached at $90^\circ$. Option 6.9 A uses the cosine. Option 5.7 A is the r.m.s. value.
""", Q(8 * sind(30), "A"), [Q(8, "A"), Q(8 * cosd(30), "A"), Q(8 / r2, "A")], rounded=True)

calc("medium", X, r"A coil has a resistance of $80\ \Omega$ and a reactance of $60\ \Omega$. It is connected to a 200 V r.m.s. supply. What current flows?",
     "2.0 A", ["1.4 A", "2.5 A", "3.3 A"], "A", r"""
1. Impedance: $Z = \sqrt{80^2 + 60^2} = 100\ \Omega$
2. Current: $I = \dfrac{200}{100} = 2.0\text{ A}$

Option 1.4 A adds the resistance and the reactance to get $140\ \Omega$. Option 2.5 A uses only the resistance. Option 3.3 A uses only the reactance.
""", Q(2, "A"), [Q(F(200, 140), "A"), Q(2.5, "A"), Q(F(200, 60), "A")], rounded=True)

idea("medium", R, "An inductor is often used, instead of a resistor, to reduce the current in an a.c. circuit. What is the advantage?",
     "It wastes very little energy as heat", ["It gives a larger current", "It works better on direct current", "It has no effect on the voltage"], "B", r"""
In a pure inductor, the current and the voltage are $90^\circ$ out of phase, so the average power is **zero**. A resistor turns electrical energy into heat all the time.

Option It gives a larger current is wrong because the inductor is put there to reduce the current. Option It works better on direct current is wrong because its reactance to a steady current is zero. Option It has no effect on the voltage is wrong because part of the supply voltage is across it.
""", "applies Book 3, page 464")

calc("medium", P, "A heater uses 1150 W on a 230 V r.m.s. supply. What is the **peak** current in it?",
     "7.1 A", ["5.0 A", "3.5 A", "10.0 A"], "C", r"""
1. R.m.s. current: $\dfrac{1150}{230} = 5.0\text{ A}$
2. Peak current: $5.0 \times \sqrt{2} = 7.1\text{ A}$

Option 5.0 A is the r.m.s. value. Option 3.5 A divides by $\sqrt{2}$ instead of multiplying. Option 10.0 A multiplies by 2 instead of $\sqrt{2}$.
""", Q(5 * r2, "A"), [Q(5, "A"), Q(5 / r2, "A"), Q(10, "A")], rounded=True)

# ======================= HARD =======================
calc("hard", R, r"A 0.1 H inductor and a $10\ \mu\text{F}$ capacitor are in series with a resistor. What is the **resonant frequency**? (Take $\pi = 3.14$)",
     "159 Hz", ["1000 Hz", "318 Hz", "80 Hz"], "D", r"""
1. $LC = 0.1 \times 10 \times 10^{-6} = 10^{-6}$, so $\sqrt{LC} = 10^{-3}$
2. $f_0 = \dfrac{1}{2\pi\sqrt{LC}} = \dfrac{1}{2 \times 3.14 \times 10^{-3}} = 159\text{ Hz}$

Option 1000 Hz leaves out $2\pi$, so it is the angular frequency in rad/s. Option 318 Hz leaves out the 2. Option 80 Hz divides by 2 twice.
""", Q(1000 / 6.28, "Hz"), [Q(1000, "Hz"), Q(1000 / 3.14, "Hz"), Q(1000 / 12.56, "Hz")], rounded=True)

calc("hard", X, "A coil takes a current of 3.0 A from a 12 V **d.c.** supply. It takes only 2.4 A from a 12 V r.m.s. **a.c.** supply. What is the reactance of the coil on the a.c. supply?",
     r"$3.0\ \Omega$", [r"$1.0\ \Omega$", r"$9.0\ \Omega$", r"$6.4\ \Omega$"], "A", r"""
1. On d.c., only the resistance acts: $R = \dfrac{12}{3.0} = 4\ \Omega$
2. On a.c., the impedance acts: $Z = \dfrac{12}{2.4} = 5\ \Omega$
3. $X_L = \sqrt{Z^2 - R^2} = \sqrt{25 - 16} = 3.0\ \Omega$

Option $1.0\ \Omega$ just subtracts 4 from 5. Option $9.0\ \Omega$ forgets the square root, or adds 4 and 5. Option $6.4\ \Omega$ adds the squares instead of subtracting.
""", Q(3, "Ω"), [Q(1, "Ω"), Q(9, "Ω"), Q(math.sqrt(41), "Ω")], rounded=True)

calc("hard", R, r"A series circuit is at **resonance**. The resistance is $10\ \Omega$, and each reactance is $200\ \Omega$. The supply is 20 V r.m.s. What is the voltage across the capacitor?",
     "400 V", ["20 V", "19 V", "40 V"], "B", r"""
1. At resonance, the impedance equals the resistance, so $I = \dfrac{20}{10} = 2\text{ A}$.
2. $V_C = IX_C = 2 \times 200 = 400\text{ V}$

The voltages across the inductor and the capacitor are both large, but they are opposite and **cancel**.

Option 20 V is the voltage across the resistor. Option 19 V shares 20 V between $10\ \Omega$ and $200\ \Omega$, as in a d.c. circuit. Option 40 V multiplies the current by 20.
""", Q(400, "V"), [Q(20, "V"), Q(20 * 200 / 210, "V"), Q(40, "V")], rounded=True)

calc("hard", X, r"A series circuit has $R = 60\ \Omega$, $X_L = 100\ \Omega$ and $X_C = 40\ \Omega$. What is the **phase angle** between the supply voltage and the current?",
     r"$45.0^\circ$", [r"$66.8^\circ$", r"$59.0^\circ$", r"$33.7^\circ$"], "C", r"""
$\tan\phi = \dfrac{X_L - X_C}{R} = \dfrac{100 - 40}{60} = 1$, so $\phi = 45.0^\circ$

The current lags, because $X_L$ is larger than $X_C$.

Option $66.8^\circ$ **adds** the two reactances. Option $59.0^\circ$ uses only the inductor. Option $33.7^\circ$ uses only the capacitor.
""", 45.0, [math.degrees(math.atan(140 / 60)), math.degrees(math.atan(100 / 60)), math.degrees(math.atan(40 / 60))], rounded=True)

calc("hard", R, r"A series circuit has $R = 12\ \Omega$, $X_L = 20\ \Omega$ and $X_C = 4\ \Omega$. It is connected to a 40 V r.m.s. supply. What average power does it use?",
     "48 W", ["80 W", "64 W", "133 W"], "D", r"""
1. $Z = \sqrt{12^2 + (20 - 4)^2} = \sqrt{144 + 256} = 20\ \Omega$
2. $I = \dfrac{40}{20} = 2\text{ A}$
3. Only the resistor uses power: $P = I^2R = 2^2 \times 12 = 48\text{ W}$

Option 80 W is $IV$, without the power factor of 0.6. Option 64 W uses the reactance of $16\ \Omega$ in place of the resistance. Option 133 W is $\dfrac{40^2}{12}$, which forgets the reactances.
""", Q(48, "W"), [Q(80, "W"), Q(64, "W"), Q(F(1600, 12), "W")], rounded=True)

idea("hard", R, "A series circuit with a resistor, an inductor and a capacitor is at resonance. The frequency of the supply is then **raised** a little. What happens?",
     "The current becomes smaller and lags behind the voltage", ["The current becomes smaller and leads the voltage", "The current becomes larger and lags behind the voltage", "The current becomes larger and stays in phase with the voltage"], "A", r"""
Above the resonant frequency, $X_L$ is larger than $X_C$. The impedance goes up, so the current **falls**. The circuit now behaves like an inductor, so the current **lags**.

Option The current becomes smaller and leads the voltage happens when the frequency is **lowered**. Option The current becomes larger and lags behind the voltage and Option The current becomes larger and stays in phase with the voltage are wrong because the current is already largest at resonance.
""", "applies Book 3, pages 463-465")

calc("hard", R, r"What capacitance gives resonance at 50 Hz with an inductor of 1.0 H? (Take $\pi^2 = 10$)",
     r"$10.0\ \mu\text{F}$", [r"$400.0\ \mu\text{F}$", r"$40.0\ \mu\text{F}$", r"$100.0\ \mu\text{F}$"], "B", r"""
From $f = \dfrac{1}{2\pi\sqrt{LC}}$:

$C = \dfrac{1}{4\pi^2f^2L} = \dfrac{1}{4 \times 10 \times 2500 \times 1.0} = 1.0 \times 10^{-5}\text{ F} = 10.0\ \mu\text{F}$

Option $400.0\ \mu\text{F}$ leaves out $4\pi^2$. Option $40.0\ \mu\text{F}$ leaves out the 4. Option $100.0\ \mu\text{F}$ leaves out $\pi^2$.
""", Q(1e-5, "F"), [Q(4e-4, "F"), Q(4e-5, "F"), Q(1e-4, "F")])

paper.write(sys.argv[1])
