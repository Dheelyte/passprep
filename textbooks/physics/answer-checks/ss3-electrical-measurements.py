r"""SS3 Electrical measurements questions (New School Physics, Book 3, sections 4.3-4.6, pages 400-409).

Original questions that follow the chapter. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss3-electrical-measurements.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q  # also puts mcq.py on the path
from mcq import Ratio

paper = Paper("Current Electricity")
calc, idea = paper.calc, paper.idea
R, M = "Resistivity and conductivity", "Electrical measurements"

# ======================= EASY =======================
idea("easy", M, "How can a galvanometer be changed into an **ammeter**?",
     "Connect a very low resistance in parallel with it", ["Connect a very high resistance in series with it", "Connect a very low resistance in series with it", "Connect a very high resistance in parallel with it"], "A", r"""
The low resistance is called a **shunt**. It carries most of the current, so only a small, safe current passes through the galvanometer.

Option Connect a very high resistance in series with it makes a **voltmeter**. Option Connect a very low resistance in series with it hardly changes anything, so a large current would still damage the coil. Option Connect a very high resistance in parallel with it is wrong because almost no current would take that path.
""", "Book 3, page 401")

idea("easy", M, "What is the **multiplier** of a voltmeter?",
     "A high resistance in series with the coil", ["A low resistance in parallel with the coil", "A magnet that makes the pointer move faster", "A cell that raises the voltage"], "B", r"""
The multiplier is a **high resistance in series** with the coil. It takes most of the voltage, so the coil carries only a small current.

Option A low resistance in parallel with the coil is a **shunt**, which is used in an ammeter. Option A magnet that makes the pointer move faster is wrong because the multiplier is a resistor. Option A cell that raises the voltage is wrong because a voltmeter must not change the voltage that it measures.
""", "Book 3, page 402")

calc("easy", R, r"A wire 2 m long has a resistance of $6\ \Omega$. What is the resistance of 5 m of the same wire?",
     r"$15.0\ \Omega$", [r"$2.4\ \Omega$", r"$9.0\ \Omega$", r"$30.0\ \Omega$"], "C", r"""
Resistance is proportional to length. Each metre has a resistance of $\dfrac{6}{2} = 3\ \Omega$:

$5 \times 3 = 15.0\ \Omega$

Option $2.4\ \Omega$ turns the ratio of the lengths upside down, but a longer wire has **more** resistance. Option $9.0\ \Omega$ adds the extra 3 m to 6. Option $30.0\ \Omega$ takes $6\ \Omega$ as the resistance of 1 m.
""", Q(15, "Ω"), [Q(2.4, "Ω"), Q(9, "Ω"), Q(30, "Ω")])

idea("easy", R, "What is the unit of **resistivity**?",
     r"$\Omega\text{ m}$", [r"$\Omega$", r"$\Omega/\text{m}$", r"$\Omega/\text{m}^2$"], "D", r"""
$\rho = \dfrac{RA}{l}$, so the unit is $\dfrac{\Omega \times \text{m}^2}{\text{m}} = \Omega\text{ m}$.

Option $\Omega$ is the unit of resistance. Option $\Omega/\text{m}$ is the unit of resistance for each metre of a wire. Option $\Omega/\text{m}^2$ divides by the area instead of multiplying.
""", "Book 3, page 401")

calc("easy", M, r"In a balanced Wheatstone bridge, $\dfrac{P}{Q} = \dfrac{R}{S}$. If $P = 10\ \Omega$, $Q = 20\ \Omega$ and $R = 15\ \Omega$, what is $S$?",
     r"$30.0\ \Omega$", [r"$7.5\ \Omega$", r"$25.0\ \Omega$", r"$13.3\ \Omega$"], "A", r"""
$\dfrac{10}{20} = \dfrac{15}{S}$

$S = \dfrac{20 \times 15}{10} = 30.0\ \Omega$

Option $7.5\ \Omega$ takes half of 15, but $S$ must be **twice** $R$, as $Q$ is twice $P$. Option $25.0\ \Omega$ adds the difference of 10 to 15. Option $13.3\ \Omega$ is $\dfrac{10 \times 20}{15}$.
""", Q(30, "Ω"), [Q(7.5, "Ω"), Q(25, "Ω"), Q(F(200, 15), "Ω")], rounded=True)

calc("easy", R, r"The resistivity of a metal is $5.0 \times 10^{-7}\ \Omega\text{ m}$. What is its **conductivity**?",
     r"$2.0 \times 10^{6}\ \Omega^{-1}\text{ m}^{-1}$", [r"$5.0 \times 10^{7}\ \Omega^{-1}\text{ m}^{-1}$", r"$2.0 \times 10^{5}\ \Omega^{-1}\text{ m}^{-1}$", r"$5.0 \times 10^{-7}\ \Omega^{-1}\text{ m}^{-1}$"], "B", r"""
Conductivity is the **reciprocal** of resistivity:

$\sigma = \dfrac{1}{\rho} = \dfrac{1}{5.0 \times 10^{-7}} = 2.0 \times 10^6\ \Omega^{-1}\text{ m}^{-1}$

Option $5.0 \times 10^{7}\ \Omega^{-1}\text{ m}^{-1}$ changes only the sign of the power. Option $2.0 \times 10^{5}\ \Omega^{-1}\text{ m}^{-1}$ makes a mistake with the power of ten. Option $5.0 \times 10^{-7}\ \Omega^{-1}\text{ m}^{-1}$ keeps the number for the resistivity.
""", Q(2e6, "Ω^{-1} m^{-1}"), [Q(5e7, "Ω^{-1} m^{-1}"), Q(2e5, "Ω^{-1} m^{-1}"), Q(5e-7, "Ω^{-1} m^{-1}")])

idea("easy", M, "The galvanometer of a metre bridge shows **no deflection**. What does this mean?",
     "Its two ends are at the same potential", ["The battery is flat", "The wire has no resistance", "The two resistors must be equal"], "C", r"""
At the balance point there is no potential difference across the galvanometer, so **no current** passes through it.

Option The battery is flat is wrong because then there would be no deflection at any point of the wire. Option The wire has no resistance is wrong because the bridge compares the resistances of two parts of the wire. Option The two resistors must be equal is true only if the balance point is exactly in the middle.
""", "Book 3, page 404")

idea("easy", M, "Why does a **potentiometer** measure the e.m.f. of a cell better than an ordinary voltmeter does?",
     "At balance, it takes no current from the cell", ["It has a longer pointer", "It makes the cell stronger", "It works without any battery"], "D", r"""
When no current flows, there are no **lost volts** inside the cell, so the true e.m.f. is found. A voltmeter always takes a little current.

Option It has a longer pointer is wrong because the potentiometer uses the balance length, not a pointer reading. Option It makes the cell stronger is wrong because it doesn't change the cell. Option It works without any battery is wrong because an accumulator drives the steady current in the wire.
""", "Book 3, page 403")

# ======================= MEDIUM =======================
calc("medium", M, r"An unknown resistor is in the **left** gap of a metre bridge, and an $8\ \Omega$ resistor is in the right gap. The balance point is 60 cm from the left end. What is the unknown resistance?",
     r"$12.0\ \Omega$", [r"$5.3\ \Omega$", r"$4.8\ \Omega$", r"$13.3\ \Omega$"], "A", r"""
$\dfrac{X}{8} = \dfrac{60}{100 - 60} = \dfrac{60}{40}$

$X = 8 \times 1.5 = 12.0\ \Omega$

Option $5.3\ \Omega$ turns the ratio upside down. Option $4.8\ \Omega$ takes $\dfrac{60}{100}$ of 8. Option $13.3\ \Omega$ divides 8 by 0.60.
""", Q(12, "Ω"), [Q(F(16, 3), "Ω"), Q(4.8, "Ω"), Q(8 / .6, "Ω")], rounded=True)

calc("medium", R, r"A wire is 2.0 m long and has a cross-sectional area of $5.0 \times 10^{-7}\text{ m}^2$. Its resistivity is $1.1 \times 10^{-6}\ \Omega\text{ m}$. What is its resistance?",
     r"$4.4\ \Omega$", [r"$1.1\ \Omega$", r"$2.2\ \Omega$", r"$8.8\ \Omega$"], "B", r"""
$R = \dfrac{\rho l}{A} = \dfrac{1.1 \times 10^{-6} \times 2.0}{5.0 \times 10^{-7}} = 4.4\ \Omega$

Option $1.1\ \Omega$ divides by the length instead of multiplying. Option $2.2\ \Omega$ leaves out the length. Option $8.8\ \Omega$ multiplies by the length twice.
""", Q(4.4, "Ω"), [Q(1.1, "Ω"), Q(2.2, "Ω"), Q(8.8, "Ω")])

calc("medium", R, r"A wire of resistance $5\ \Omega$ is stretched evenly until it is **twice** as long. Its volume does not change. What is its resistance now?",
     r"$20.0\ \Omega$", [r"$10.0\ \Omega$", r"$5.0\ \Omega$", r"$2.5\ \Omega$"], "C", r"""
The length is doubled, so the cross-sectional area is **halved**. $R = \dfrac{\rho l}{A}$ becomes $2 \times 2 = 4$ times as large:

$4 \times 5 = 20.0\ \Omega$

Option $10.0\ \Omega$ forgets that the wire also becomes thinner. Option $5.0\ \Omega$ takes the resistance as unchanged. Option $2.5\ \Omega$ halves it, but a longer, thinner wire has more resistance.
""", Q(20, "Ω"), [Q(10, "Ω"), Q(5, "Ω"), Q(2.5, "Ω")])

calc("medium", M, r"A galvanometer has a resistance of $20\ \Omega$ and a full-scale deflection of 5 mA. What resistance must be put in series with it to make a voltmeter that reads up to **10 V**?",
     r"$1980\ \Omega$", [r"$2000\ \Omega$", r"$2020\ \Omega$", r"$1900\ \Omega$"], "D", r"""
1. Total resistance needed: $\dfrac{10}{0.005} = 2000\ \Omega$
2. The galvanometer already has $20\ \Omega$: $2000 - 20 = 1980\ \Omega$

Option $2000\ \Omega$ is the **total** resistance. Option $2020\ \Omega$ adds the galvanometer's resistance instead of taking it away. Option $1900\ \Omega$ takes away $100\ \Omega$, which is $20 \times 5$.
""", Q(1980, "Ω"), [Q(2000, "Ω"), Q(2020, "Ω"), Q(1900, "Ω")])

calc("medium", M, "On a potentiometer, a cell of e.m.f. 1.50 V balances at 60 cm. Another cell balances at 48 cm. What is its e.m.f.?",
     "1.20 V", ["1.88 V", "1.38 V", "0.72 V"], "A", r"""
The e.m.f. is proportional to the balance length:

$E = 1.50 \times \dfrac{48}{60} = 1.20\text{ V}$

Option 1.88 V turns the ratio upside down, but a shorter length means a **smaller** e.m.f. Option 1.38 V subtracts 0.12 V for the 12 cm. Option 0.72 V multiplies 1.50 by 0.48.
""", Q(1.2, "V"), [Q(1.875, "V"), Q(1.38, "V"), Q(.72, "V")], rounded=True)

calc("medium", M, r"A galvanometer of resistance $10\ \Omega$ gives a full-scale deflection for 20 mA. What **shunt** changes it into an ammeter that reads up to 1 A?",
     r"$0.204\ \Omega$", [r"$0.200\ \Omega$", r"$0.196\ \Omega$", r"$490.000\ \Omega$"], "B", r"""
1. Current through the shunt: $1 - 0.020 = 0.980\text{ A}$
2. The p.d. is the same across both: $0.020 \times 10 = 0.20\text{ V}$
3. $\text{Shunt} = \dfrac{0.20}{0.980} = 0.204\ \Omega$

Option $0.200\ \Omega$ takes the whole 1 A through the shunt. Option $0.196\ \Omega$ adds the 0.020 A instead of taking it away. Option $490.000\ \Omega$ turns the ratio of the currents upside down.
""", Q(.2 / .98, "Ω"), [Q(.2, "Ω"), Q(.2 / 1.02, "Ω"), Q(490, "Ω")], rounded=True)

idea("medium", M, "Why must the wire of a potentiometer have the **same thickness** all along its length?",
     "So that the p.d. along it is proportional to the length", ["So that the wire looks neat on the board", "So that no current flows in the wire", "So that the wire does not become magnetic"], "C", r"""
If the wire is uniform, each centimetre has the same resistance and so the same p.d. Then the **length** measures the voltage.

Option So that the wire looks neat on the board has nothing to do with the reading. Option So that no current flows in the wire is wrong because a steady current must flow in it. Option So that the wire does not become magnetic is wrong because the thickness does not affect this.
""", "Book 3, page 403")

idea("medium", R, "Why are standard resistors made of **constantan** or **manganin** and not of copper?",
     "Their resistance hardly changes with temperature", ["They have no resistance", "They are better conductors than copper", "They melt easily"], "D", r"""
A current warms the resistor. The resistance of copper rises as it gets hotter, but that of constantan or manganin stays **almost the same**, so its marked value stays correct.

Option They have no resistance is wrong because a resistor must have resistance. Option They are better conductors than copper is wrong because their resistivity is much higher than that of copper. Option They melt easily would make them useless.
""", "Book 3, page 399")

calc("medium", R, "Two wires, X and Y, are made of the same metal and have the same length. X has **twice** the diameter of Y. What is the ratio of the resistance of X to that of Y?",
     "$1 : 4$", ["$4 : 1$", "$1 : 2$", "$2 : 1$"], "A", r"""
$R \propto \dfrac{1}{A}$ and $A \propto d^2$. Twice the diameter gives 4 times the area, so X has **one-quarter** of the resistance of Y: $1 : 4$.

Option $4 : 1$ is the ratio of the areas, or of Y to X. Option $1 : 2$ forgets to square the diameter. Option $2 : 1$ takes the thicker wire as having more resistance.
""", Ratio(1, 4), [Ratio(4, 1), Ratio(1, 2), Ratio(2, 1)])

calc("medium", M, r"""The table shows the p.d. across the terminals of a cell when it supplies different currents.

| Current (A) | 0.5 | 1.0 | 1.5 | 2.0 |
|---|---|---|---|---|
| Terminal p.d. (V) | 1.35 | 1.20 | 1.05 | 0.90 |

What is the **internal resistance** of the cell?""",
     r"$0.30\ \Omega$", [r"$0.45\ \Omega$", r"$1.50\ \Omega$", r"$0.15\ \Omega$"], "B", r"""
$V = E - Ir$, so the fall in p.d. for each ampere gives $r$:

$r = \dfrac{1.35 - 0.90}{2.0 - 0.5} = \dfrac{0.45}{1.5} = 0.30\ \Omega$

Option $0.45\ \Omega$ divides 0.90 V by 2.0 A, which gives the resistance **outside** the cell. Option $1.50\ \Omega$ has the number for the e.m.f., $1.35 + 0.5 \times 0.30 = 1.50\text{ V}$. Option $0.15\ \Omega$ is the fall for each step of only 0.5 A.
""", Q(.45 / 1.5, "Ω"), [Q(.45, "Ω"), Q(1.5, "Ω"), Q(.15, "Ω")])

idea("medium", M, "After finding the balance point of a metre bridge, a student **interchanges** the two resistors and finds it again. What is the reason?",
     "To reduce errors due to the ends of the wire", ["To make the wire longer", "To give the battery a rest", "To make the galvanometer more sensitive"], "C", r"""
The joints at the two ends of the wire have a little resistance, and the scale may not start exactly at the end of the wire. The average of the two results **cancels** most of these errors.

Option To make the wire longer is wrong because the wire does not change. Option To give the battery a rest is done by opening the key, not by moving the resistors. Option To make the galvanometer more sensitive is wrong because the galvanometer is the same.
""", "Book 3, page 405")

# ======================= HARD =======================
calc("hard", R, r"What length of wire of diameter 0.50 mm and resistivity $4.9 \times 10^{-7}\ \Omega\text{ m}$ is needed to make a $10\ \Omega$ resistor? (Take $\pi = 3.14$)",
     "4.0 m", ["16.0 m", "1.3 m", "1.0 m"], "D", r"""
1. Radius $= 0.25\text{ mm} = 2.5 \times 10^{-4}\text{ m}$
2. Area $= \pi r^2 = 3.14 \times (2.5 \times 10^{-4})^2 = 1.96 \times 10^{-7}\text{ m}^2$
3. $l = \dfrac{RA}{\rho} = \dfrac{10 \times 1.96 \times 10^{-7}}{4.9 \times 10^{-7}} = 4.0\text{ m}$

Option 16.0 m uses the diameter as the radius. Option 1.3 m leaves out $\pi$. Option 1.0 m halves the radius a second time.
""", Q(10 * 3.14 * 6.25e-8 / 4.9e-7, "m"), [Q(10 * 3.14 * 25e-8 / 4.9e-7, "m"), Q(10 * 6.25e-8 / 4.9e-7, "m"), Q(10 * 3.14 * 6.25e-8 / 4 / 4.9e-7, "m")], rounded=True)

calc("hard", M, r"A voltmeter is made from a coil of resistance $50\ \Omega$ in series with $4950\ \Omega$. The coil gives a full-scale deflection for 2 mA. What is the greatest voltage that it can read?",
     "10.0 V", ["9.9 V", "0.1 V", "2.5 V"], "A", r"""
At full scale, 2 mA flows through **both** resistances:

$V = IR = 0.002 \times (50 + 4950) = 10.0\text{ V}$

Option 9.9 V is the p.d. across the series resistor only. Option 0.1 V is the p.d. across the coil only. Option 2.5 V divides $5\text{ k}\Omega$ by 2 mA instead of multiplying.
""", Q(10, "V"), [Q(9.9, "V"), Q(.1, "V"), Q(2.5, "V")])

calc("hard", M, r"A $10\ \Omega$ resistor in the left gap of a metre bridge and a $15\ \Omega$ resistor in the right gap give a balance at 40.0 cm. A second $10\ \Omega$ resistor is now joined in **parallel** with the one on the left. How far from the left end is the new balance point?",
     "25.0 cm", ["20.0 cm", "57.1 cm", "40.0 cm"], "B", r"""
1. The left gap is now $\dfrac{10 \times 10}{10 + 10} = 5\ \Omega$.
2. $\dfrac{l}{100 - l} = \dfrac{5}{15}$, so $l = \dfrac{5}{20} \times 100 = 25.0\text{ cm}$

Option 20.0 cm halves the first length, but the length is not proportional to the resistance on the left. Option 57.1 cm takes the two $10\ \Omega$ resistors in **series**. Option 40.0 cm takes the balance point as unchanged.
""", Q(25, "cm"), [Q(20, "cm"), Q(100 * 20 / 35, "cm"), Q(40, "cm")], rounded=True)

calc("hard", M, r"A cell balances at 75 cm on a potentiometer wire. When a $5\ \Omega$ resistor is connected across the cell, the balance length falls to 60 cm. What is the **internal resistance** of the cell?",
     r"$1.25\ \Omega$", [r"$4.00\ \Omega$", r"$6.25\ \Omega$", r"$1.00\ \Omega$"], "C", r"""
The first length measures the e.m.f. $E$, and the second measures the terminal p.d. $V$:

$\dfrac{E}{V} = \dfrac{75}{60} = 1.25$ and $\dfrac{E}{V} = \dfrac{R + r}{R}$

$5 + r = 1.25 \times 5 = 6.25$, so $r = 1.25\ \Omega$

Option $4.00\ \Omega$ is $\dfrac{60}{75} \times 5$. Option $6.25\ \Omega$ is the **total** resistance, $R + r$. Option $1.00\ \Omega$ divides the fall of 15 cm by 75 cm instead of 60 cm.
""", Q(1.25, "Ω"), [Q(4, "Ω"), Q(6.25, "Ω"), Q(1, "Ω")])

calc("hard", R, r"An overhead cable has 7 identical strands of aluminium in parallel. Each strand has a resistance of $1.5\ \Omega$ for each kilometre. What is the resistance of 14 km of the cable?",
     r"$3.0\ \Omega$", [r"$147.0\ \Omega$", r"$21.0\ \Omega$", r"$0.2\ \Omega$"], "D", r"""
1. One strand, 14 km long: $14 \times 1.5 = 21\ \Omega$
2. Seven equal strands in parallel: $\dfrac{21}{7} = 3.0\ \Omega$

Option $147.0\ \Omega$ multiplies by 7, as if the strands were in series. Option $21.0\ \Omega$ is the resistance of only one strand. Option $0.2\ \Omega$ is the resistance of only 1 km of the cable.
""", Q(3, "Ω"), [Q(147, "Ω"), Q(21, "Ω"), Q(1.5 / 7, "Ω")], rounded=True)

calc("hard", M, r"A Wheatstone bridge is balanced. One side has $2\ \Omega$ and $4\ \Omega$ in series, and the other side has $3\ \Omega$ and $6\ \Omega$ in series. A $5\ \Omega$ galvanometer joins the two middle points. The battery is 9 V and has no internal resistance. What current does the battery supply?",
     "2.5 A", ["0.6 A", "1.5 A", "1.0 A"], "A", r"""
The bridge is balanced, so **no** current passes through the galvanometer, and it can be left out.

1. The two sides are in parallel: $\dfrac{6 \times 9}{6 + 9} = 3.6\ \Omega$
2. $I = \dfrac{9}{3.6} = 2.5\text{ A}$

Option 0.6 A takes all four resistors in series. Option 1.5 A is the current in the $6\ \Omega$ side only. Option 1.0 A is the current in the $9\ \Omega$ side only.
""", Q(2.5, "A"), [Q(.6, "A"), Q(1.5, "A"), Q(1, "A")])

idea("hard", M, "A student slides the jockey along the whole potentiometer wire. The galvanometer always deflects to the **same side**, so there is no balance point. The cell is connected the right way round. What is the most likely reason?",
     "The e.m.f. of the cell is larger than the p.d. across the whole wire", ["The e.m.f. of the cell is much smaller than the p.d. across the whole wire", "The wire is too long", "The galvanometer is too sensitive"], "B", r"""
At balance, the p.d. along part of the wire must **equal** the e.m.f. of the cell. If the whole wire has a smaller p.d. than this, no point can balance it. The student should use a driver battery of larger e.m.f., or reduce the series resistance.

Option The e.m.f. of the cell is much smaller than the p.d. across the whole wire would give a balance point close to the start of the wire. Option The wire is too long is wrong because the balance would only be at a different length. Option The galvanometer is too sensitive is wrong because a sensitive galvanometer shows the balance point more clearly.
""", "applies Book 3, page 403")

paper.write(sys.argv[1])
