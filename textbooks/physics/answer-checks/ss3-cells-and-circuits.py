r"""SS3 Cells and circuits questions (New School Physics, Book 3, sections 4.1-4.2, pages 393-400 and 407-409).

Original questions that follow the chapter. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss3-cells-and-circuits.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q  # also puts mcq.py on the path
from mcq import Ratio

paper = Paper("Current Electricity")
calc, idea = paper.calc, paper.idea
L, O, W = "Electric cells", "Ohm's law and electric circuits", "Electrical energy and power"

# ======================= EASY =======================
idea("easy", L, "Which of these can be **recharged**?",
     "A lead-acid accumulator", ["A simple cell", "A Daniell cell", "A dry Leclanché cell"], "A", r"""
The chemical change in an **accumulator** (secondary cell) can be reversed. A current is passed through it in the opposite direction.

Option A simple cell, Option A Daniell cell and Option A dry Leclanché cell are primary cells. Their chemical changes can't be reversed in this way.
""", "Book 3, page 393")

idea("easy", L, "In a dry Leclanché cell (a torch battery), which part is the **negative** terminal?",
     "The zinc container", ["The carbon rod", "The brass cap", "The manganese dioxide"], "B", r"""
The **zinc** container gives up electrons and is the negative terminal.

Option The carbon rod is the positive terminal. Option The brass cap sits on the carbon rod, so it is also positive. Option The manganese dioxide is the depolarizer, which removes hydrogen.
""", "Book 3, page 394")

calc("easy", L, "Three dry cells, each of e.m.f. 1.5 V, are connected in **series** in a torch. What is their total e.m.f.?",
     "4.5 V", ["1.5 V", "0.5 V", "3.0 V"], "C", r"""
In series, the e.m.f.s **add**:

$3 \times 1.5 = 4.5\text{ V}$

Option 1.5 V is the total if the cells are in **parallel**. Option 0.5 V divides by 3. Option 3.0 V adds only two cells.
""", Q(4.5, "V"), [Q(1.5, "V"), Q(.5, "V"), Q(3, "V")])

idea("easy", O, "When is the potential difference across the terminals of a cell equal to its **e.m.f.**?",
     "When the cell supplies no current", ["When the cell supplies its largest current", "When the cell is short-circuited", "When the cell lights a lamp"], "D", r"""
$V = E - Ir$. If $I = 0$, no voltage is lost inside the cell, so $V = E$.

Option When the cell supplies its largest current is when the most voltage is lost inside. Option When the cell is short-circuited makes the terminal p.d. zero. Option When the cell lights a lamp means that a current flows, so the terminal p.d. is less than the e.m.f.
""", "Book 3, page 398")

calc("easy", L, "Four cells, each of e.m.f. 1.5 V, are connected in **parallel**. What is the e.m.f. of the combination?",
     "1.5 V", ["6.0 V", "0.4 V", "3.0 V"], "A", r"""
In parallel, all the positive terminals are joined together and so are all the negative ones. The e.m.f. is the same as for **one cell**: 1.5 V.

Option 6.0 V adds the four, which is right for **series**. Option 0.4 V divides by 4. Option 3.0 V adds only two of them.
""", Q(1.5, "V"), [Q(6, "V"), Q(.375, "V"), Q(3, "V")], rounded=True)

calc("easy", O, r"A cell has an e.m.f. of 1.5 V and an internal resistance of $0.5\ \Omega$. What is the **largest** current it can supply?",
     "3.00 A", ["0.75 A", "0.33 A", "2.00 A"], "B", r"""
The current is largest when there is no resistance outside the cell:

$I = \dfrac{E}{r} = \dfrac{1.5}{0.5} = 3.00\text{ A}$

Option 0.75 A multiplies the e.m.f. by the resistance. Option 0.33 A turns the fraction upside down. Option 2.00 A adds the two numbers.
""", Q(3, "A"), [Q(.75, "A"), Q(F(1, 3), "A"), Q(2, "A")], rounded=True)

idea("easy", L, "What is the work of the **manganese dioxide** in a Leclanché cell?",
     "To remove the hydrogen that collects on the carbon rod", ["To carry the current out of the cell", "To make the zinc dissolve faster", "To keep the electrolyte cool"], "C", r"""
Hydrogen on the carbon rod weakens the current. This is polarization. Manganese dioxide is the **depolarizer**: it changes the hydrogen to water.

Option To carry the current out of the cell is the work of the carbon rod. Option To make the zinc dissolve faster would only use up the cell sooner. Option To keep the electrolyte cool is wrong because the cell needs no cooling.
""", "Book 3, page 394")

idea("easy", L, "What is the electrolyte in an ordinary car battery (lead-acid accumulator)?",
     "Dilute sulphuric acid", ["Ammonium chloride paste", "Copper sulphate solution", "Potassium hydroxide solution"], "D", r"""
A lead-acid cell has a lead peroxide plate and a lead plate in **dilute sulphuric acid**.

Option Ammonium chloride paste is used in a dry cell. Option Copper sulphate solution is the depolarizer of a Daniell cell. Option Potassium hydroxide solution is used in a nickel-iron (NiFe) accumulator.
""", "Book 3, pages 395-396")

# ======================= MEDIUM =======================
calc("medium", O, r"A battery has an e.m.f. of 12 V and an internal resistance of $1\ \Omega$. It is connected to a $5\ \Omega$ resistor. What current flows?",
     "2.0 A", ["2.4 A", "12.0 A", "3.0 A"], "A", r"""
$I = \dfrac{E}{R + r} = \dfrac{12}{5 + 1} = 2.0\text{ A}$

Option 2.4 A forgets the internal resistance. Option 12.0 A uses only the internal resistance. Option 3.0 A subtracts the internal resistance instead of adding it.
""", Q(2, "A"), [Q(2.4, "A"), Q(12, "A"), Q(3, "A")])

calc("medium", O, "The e.m.f. of a battery is 9 V. When it supplies a current of 2 A, the p.d. across its terminals is 8 V. What is its internal resistance?",
     r"$0.5\ \Omega$", [r"$4.0\ \Omega$", r"$4.5\ \Omega$", r"$2.0\ \Omega$"], "B", r"""
The voltage lost inside the battery is $9 - 8 = 1\text{ V}$.

$r = \dfrac{1}{2} = 0.5\ \Omega$

Option $4.0\ \Omega$ is $\dfrac{8}{2}$, the resistance **outside** the battery. Option $4.5\ \Omega$ is $\dfrac{9}{2}$, the total resistance. Option $2.0\ \Omega$ multiplies the lost voltage by the current.
""", Q(.5, "Ω"), [Q(4, "Ω"), Q(4.5, "Ω"), Q(2, "Ω")])

calc("medium", O, r"A cell of e.m.f. 6 V and internal resistance $0.4\ \Omega$ supplies a current of 2.5 A. What are the **lost volts**?",
     "1.00 V", ["5.00 V", "6.25 V", "0.16 V"], "C", r"""
The lost volts are the p.d. across the internal resistance:

$Ir = 2.5 \times 0.4 = 1.00\text{ V}$

Option 5.00 V is the **terminal** p.d., $6 - 1$. Option 6.25 V divides the current by the resistance. Option 0.16 V divides the resistance by the current.
""", Q(1, "V"), [Q(5, "V"), Q(6.25, "V"), Q(.16, "V")])

calc("medium", O, r"Two cells, each of e.m.f. 2 V and internal resistance $1\ \Omega$, are connected in **parallel** to a $1.5\ \Omega$ resistor. What current flows through the resistor?",
     "1.0 A", ["0.8 A", "2.0 A", "1.6 A"], "D", r"""
1. The e.m.f. in parallel is 2 V.
2. The internal resistances are also in parallel: $\dfrac{1 \times 1}{1 + 1} = 0.5\ \Omega$
3. $I = \dfrac{2}{1.5 + 0.5} = 1.0\text{ A}$

Option 0.8 A uses the internal resistance of only one cell. Option 2.0 A adds the e.m.f.s, which is right only for series. Option 1.6 A adds the e.m.f.s and also uses the internal resistance of only one cell.
""", Q(1, "A"), [Q(.8, "A"), Q(2, "A"), Q(1.6, "A")])

idea("medium", L, "A car battery can supply more than 100 A to start an engine. Eight torch cells in series also give 12 V, but they can't start the car. Why?",
     "The car battery has a much smaller internal resistance", ["The car battery has a much larger e.m.f.", "The torch cells give alternating current", "The torch cells have no e.m.f. when they are in series"], "A", r"""
The largest current is $\dfrac{E}{r}$. An accumulator has a **very small internal resistance**, so it can give a very large current.

Option The car battery has a much larger e.m.f. is wrong because both give 12 V. Option The torch cells give alternating current is wrong because all cells give direct current. Option The torch cells have no e.m.f. when they are in series is wrong because e.m.f.s in series add up.
""", "Book 3, pages 393 and 398")

idea("medium", O, "A voltmeter across a battery reads 6.0 V. A lamp is then connected to the battery, and the reading falls to 5.6 V. Why?",
     "Some voltage is now used to drive the current through the battery itself", ["The lamp uses up some of the current", "The e.m.f. of the battery has fallen to 5.6 V", "The voltmeter now has a smaller resistance"], "B", r"""
The battery has **internal resistance**. When a current flows, 0.4 V is lost in driving it through the battery. This leaves 5.6 V for the lamp.

Option The lamp uses up some of the current is wrong because the same current flows into and out of the lamp. Option The e.m.f. of the battery has fallen to 5.6 V is wrong because the reading goes back to 6.0 V when the lamp is taken away. Option The voltmeter now has a smaller resistance is wrong because the voltmeter has not changed.
""", "Book 3, page 398")

calc("medium", O, r"Resistors of $2\text{ k}\Omega$ and $4\text{ k}\Omega$ are connected in series across a 9 V battery of no internal resistance. What is the p.d. across the $4\text{ k}\Omega$ resistor?",
     "6.0 V", ["3.0 V", "4.5 V", "9.0 V"], "C", r"""
The voltage divides in the ratio of the resistances:

$\dfrac{4}{2 + 4} \times 9 = 6.0\text{ V}$

Option 3.0 V is the p.d. across the $2\text{ k}\Omega$ resistor. Option 4.5 V shares the voltage equally. Option 9.0 V is the p.d. across both together.
""", Q(6, "V"), [Q(3, "V"), Q(4.5, "V"), Q(9, "V")])

idea("medium", L, "How can a mechanic check whether a lead-acid battery is **fully charged**?",
     "Measure the relative density of the acid with a hydrometer", ["Measure the temperature of the acid with a thermometer", "Weigh the battery on a spring balance", "Measure the humidity of the air above the acid"], "D", r"""
As the battery is used, the acid becomes weaker and less dense. The relative density is about 1.25 when it is fully charged and about 1.15 when it is discharged. A **hydrometer** shows this.

Option Measure the temperature of the acid with a thermometer is wrong because the temperature depends mainly on the weather. Option Weigh the battery on a spring balance is wrong because charging does not change its weight in any useful way. Option Measure the humidity of the air above the acid is wrong because humidity is about water vapour, not charge.
""", "Book 3, pages 395-396")

calc("medium", W, r"A battery of e.m.f. 12 V and internal resistance $0.5\ \Omega$ supplies a current of 4 A. How much power does it deliver to the **outside** circuit?",
     "40 W", ["48 W", "8 W", "46 W"], "A", r"""
1. Terminal p.d.: $V = E - Ir = 12 - 4 \times 0.5 = 10\text{ V}$
2. Power outside: $VI = 10 \times 4 = 40\text{ W}$

Option 48 W is the **total** power, $EI$. Option 8 W is the power wasted inside the battery, $I^2r$. Option 46 W takes away the lost volts, 2 V, from the power.
""", Q(40, "W"), [Q(48, "W"), Q(8, "W"), Q(46, "W")])

calc("medium", W, r"A cell of internal resistance $1\ \Omega$ supplies current to a $4\ \Omega$ resistor. What percentage of the energy from the cell reaches the resistor?",
     "80%", ["25%", "20%", "75%"], "B", r"""
The current is the same in both resistances, so the energy divides in the ratio of the resistances:

$\dfrac{R}{R + r} = \dfrac{4}{5} = 80\%$

Option 25% is $\dfrac{r}{R}$. Option 20% is the part **wasted** inside the cell. Option 75% is $\dfrac{R - r}{R}$.
""", Q(80, "%"), [Q(25, "%"), Q(20, "%"), Q(75, "%")])

calc("medium", L, "A phone battery is marked 4000 mAh. For how long can it supply a steady current of 250 mA?",
     "16.00 hours", ["0.06 hours", "4.00 hours", "160.00 hours"], "C", r"""
The marking gives current × time:

$t = \dfrac{4000\text{ mAh}}{250\text{ mA}} = 16.00\text{ hours}$

Option 0.06 hours turns the fraction upside down. Option 4.00 hours is right for a current of 1000 mA. Option 160.00 hours takes the current as 25 mA.
""", Q(16, "hours"), [Q(.0625, "hours"), Q(4, "hours"), Q(160, "hours")], rounded=True)

# ======================= HARD =======================
calc("hard", O, r"A cell drives a current of 0.5 A through a $4\ \Omega$ resistor. It drives 0.2 A through a $13\ \Omega$ resistor. What is the **e.m.f.** of the cell?",
     "3.0 V", ["2.0 V", "2.6 V", "4.6 V"], "D", r"""
Use $E = I(R + r)$ twice:

1. $E = 0.5(4 + r) = 2 + 0.5r$
2. $E = 0.2(13 + r) = 2.6 + 0.2r$
3. $2 + 0.5r = 2.6 + 0.2r$, so $r = 2\ \Omega$
4. $E = 2 + 0.5 \times 2 = 3.0\text{ V}$

Option 2.0 V is only the p.d. across the $4\ \Omega$ resistor. Option 2.6 V is only the p.d. across the $13\ \Omega$ resistor. Option 4.6 V adds these two.
""", Q(3, "V"), [Q(2, "V"), Q(2.6, "V"), Q(4.6, "V")])

calc("hard", L, r"Each cell in a box has an e.m.f. of 1.5 V and an internal resistance of $0.5\ \Omega$. How many of them, in **series**, drive a current of 1.5 A through a $3\ \Omega$ resistor?",
     "6", ["3", "4", "5"], "A", r"""
With $n$ cells, the e.m.f. is $1.5n$ and the total resistance is $3 + 0.5n$:

$1.5n = 1.5(3 + 0.5n)$

$n = 3 + 0.5n$, so $n = 6$

Option 3 forgets the internal resistances. Option 4 counts the internal resistance of only one cell and gives 3.5, which rounds up to 4. Option 5 counts the internal resistance of only three cells and gives 4.5, which rounds up to 5.
""", F(3) / (1 - F(1, 2)), [F(3), F(math.ceil(3 + .5)), F(math.ceil(3 + 1.5))])

calc("hard", O, r"A 12 V accumulator of internal resistance $0.5\ \Omega$ is charged from a 15 V d.c. supply. The charging current must be 4 A. What resistance must be put in **series** with it?",
     r"$0.25\ \Omega$", [r"$0.75\ \Omega$", r"$3.25\ \Omega$", r"$6.25\ \Omega$"], "B", r"""
The supply works **against** the e.m.f. of the accumulator:

1. Voltage left to drive the current: $15 - 12 = 3\text{ V}$
2. Total resistance: $\dfrac{3}{4} = 0.75\ \Omega$
3. Extra resistance: $0.75 - 0.5 = 0.25\ \Omega$

Option $0.75\ \Omega$ forgets the internal resistance. Option $3.25\ \Omega$ forgets the e.m.f. of the accumulator. Option $6.25\ \Omega$ adds the two voltages.
""", Q(.25, "Ω"), [Q(.75, "Ω"), Q(3.25, "Ω"), Q(6.25, "Ω")])

calc("hard", O, r"A 6 V battery and a 2 V cell are in the same circuit, but the 2 V cell is connected the **wrong way round**. The total resistance is $8\ \Omega$. What current flows?",
     "0.50 A", ["1.00 A", "0.75 A", "0.25 A"], "C", r"""
The two e.m.f.s act against each other:

$I = \dfrac{6 - 2}{8} = 0.50\text{ A}$

Option 1.00 A adds the e.m.f.s, as if both pushed the same way. Option 0.75 A counts only the 6 V battery. Option 0.25 A counts only the 2 V cell.
""", Q(.5, "A"), [Q(1, "A"), Q(.75, "A"), Q(.25, "A")])

calc("hard", O, r"Two $1000\ \Omega$ resistors are in series across a 12 V supply. A voltmeter of resistance $1000\ \Omega$ is connected across **one** of them. What does it read?",
     "4 V", ["6 V", "12 V", "3 V"], "D", r"""
1. The voltmeter is in parallel with one resistor: $\dfrac{1000 \times 1000}{2000} = 500\ \Omega$
2. The voltage divides between $500\ \Omega$ and $1000\ \Omega$:

$\dfrac{500}{1500} \times 12 = 4\text{ V}$

Option 6 V is the p.d. **before** the voltmeter is connected. This is why a good voltmeter has a very high resistance. Option 12 V is the supply voltage. Option 3 V halves 6 V and forgets that the total resistance has also changed.
""", Q(4, "V"), [Q(6, "V"), Q(12, "V"), Q(3, "V")])

calc("hard", W, r"A cell of e.m.f. 2 V and internal resistance $0.5\ \Omega$ is connected to two $3\ \Omega$ resistors in parallel. How much power is wasted **inside** the cell?",
     "0.5 W", ["2.0 W", "1.5 W", "8.0 W"], "A", r"""
1. Outside resistance: $\dfrac{3 \times 3}{3 + 3} = 1.5\ \Omega$
2. Current: $I = \dfrac{2}{1.5 + 0.5} = 1\text{ A}$
3. Power inside: $I^2r = 1^2 \times 0.5 = 0.5\text{ W}$

Option 2.0 W is the total power, $EI$. Option 1.5 W is the power in the two resistors. Option 8.0 W is $\dfrac{E^2}{r}$, which is right only for a short circuit.
""", Q(.5, "W"), [Q(2, "W"), Q(1.5, "W"), Q(8, "W")])

idea("hard", O, "Two identical lamps, X and Y, are in parallel. This pair is in series with a third identical lamp, Z, and a battery. The filament of X **breaks**. What happens to the brightness of Y and Z?",
     "Y becomes brighter and Z becomes dimmer", ["Both become brighter", "Both become dimmer", "Y becomes dimmer and Z becomes brighter"], "B", r"""
Let each lamp have resistance $R$ and the battery a voltage $V$.

- **Before:** the total is $1.5R$. Z carries $\dfrac{V}{1.5R} = \dfrac{0.67V}{R}$, and Y carries half of it, $\dfrac{0.33V}{R}$.
- **After:** the total is $2R$. Y and Z both carry $\dfrac{0.5V}{R}$.

So the current in Y **rises** and the current in Z **falls**.

Option Both become brighter is wrong because the total resistance has gone up, so the current in Z is smaller. Option Both become dimmer forgets that Y now carries the whole current. Option Y becomes dimmer and Z becomes brighter has the lamps the wrong way round.
""", "applies Book 3, pages 396-397")

paper.write(sys.argv[1])
