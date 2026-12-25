r"""SS1 Electric current and circuits questions (New School Physics, Book 1, Chapter 7, sections 7.2-7.7, pages 75-88).

Original questions that follow the chapter: current, potential difference and e.m.f., simple cells, Ohm's law, resistors in
series and parallel, electrical energy and power, cost of electricity, and fuses. Resistivity is left for SS3.
Circuits are described in words, because the app cannot show pictures. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss1-electric-current-and-circuits.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q

paper = Paper("Current Electricity")
calc, idea = paper.calc, paper.idea
CELL, OHM, POWER = "Electric cells", "Ohm's law and electric circuits", "Electrical energy and power"
def par(*rs): return 1 / sum(F(1) / r for r in rs)

# ======================= EASY =======================
calc("easy", OHM, "A charge of 36 C flows through a lamp in 12 s. What is the current?",
     "3 A", ["432 A", "0.33 A", "24 A"], "A", r"""
Current is the charge that flows each second:

$I = \dfrac{Q}{t} = \dfrac{36}{12} = 3\text{ A}$

Option 432 A multiplies instead of dividing. Option 0.33 A divides the time by the charge. Option 24 A subtracts 12 from 36.
""", Q(F(36, 12), "A"), [Q(36 * 12, "A"), Q(F(12, 36), "A"), Q(36 - 12, "A")], rounded=True)

idea("easy", OHM, "How should an ammeter be connected to measure the current through a lamp?",
     "In series with the lamp", ["In parallel with the lamp", "Across the terminals of the battery", "Between the lamp and the Earth"], "B", r"""
All the current that goes through the lamp must also go through the ammeter, so it is connected **in series**. Its resistance is very small, so it hardly changes the current.

Option In parallel with the lamp is how a **voltmeter** is connected. Option Across the terminals of the battery would let a very large current through the ammeter and could damage it. Option Between the lamp and the Earth takes the current out of the circuit.
""", "Book 1, page 80")

calc("easy", OHM, r"A 9 V battery is connected across a $45\ \Omega$ resistor. What current flows? Ignore the resistance of the battery.",
     "0.2 A", ["5 A", "405 A", "36 A"], "C", r"""
Use Ohm's law, $V = IR$:

$I = \dfrac{V}{R} = \dfrac{9}{45} = 0.2\text{ A}$

Option 5 A divides the resistance by the voltage. Option 405 A multiplies them. Option 36 A subtracts 9 from 45.
""", Q(F(9, 45), "A"), [Q(F(45, 9), "A"), Q(9 * 45, "A"), Q(45 - 9, "A")])

idea("easy", CELL, "A simple cell is made of a copper plate and a zinc plate in dilute sulphuric acid. Which part is the **negative** terminal?",
     "The zinc plate", ["The copper plate", "The dilute acid", "The bubbles of hydrogen"], "D", r"""
The zinc slowly dissolves in the acid and leaves electrons behind on the plate. So the **zinc plate** is the negative terminal, and electrons flow from it through the wire to the copper.

Option The copper plate is the positive terminal. Option The dilute acid is the electrolyte, which carries charge inside the cell. Option The bubbles of hydrogen form on the copper plate and make the cell work less well.
""", "Book 1, page 77")

calc("easy", POWER, "An electric kettle takes a current of 8 A from a 240 V supply. What is its power?",
     "1920 W", ["30 W", "248 W", "960 W"], "A", r"""
$P = IV = 8 \times 240 = 1920\text{ W}$

Option 30 W divides the voltage by the current, which gives the resistance in ohms. Option 248 W adds the two numbers. Option 960 W puts in an extra $\dfrac{1}{2}$.
""", Q(8 * 240, "W"), [Q(F(240, 8), "W"), Q(240 + 8, "W"), Q(8 * 240 / 2, "W")])

calc("easy", OHM, r"Resistors of $4\ \Omega$, $6\ \Omega$ and $10\ \Omega$ are connected in **series**. What is their combined resistance?",
     r"$20\ \Omega$", [r"$1.9\ \Omega$", r"$6.7\ \Omega$", r"$240\ \Omega$"], "B", r"""
In series, the current goes through every resistor, one after the other, so **add** the resistances:

$R = 4 + 6 + 10 = 20\ \Omega$

Option $1.9\ \Omega$ is the combined resistance in **parallel**. Option $6.7\ \Omega$ is the average of the three. Option $240\ \Omega$ multiplies them.
""", Q(4 + 6 + 10, "Ω"), [Q(par(4, 6, 10), "Ω"), Q(F(20, 3), "Ω"), Q(240, "Ω")], rounded=True)

idea("easy", POWER, "What does a fuse do in an electric circuit?",
     "It melts and breaks the circuit when the current is too large", ["It increases the current when the supply is weak", "It stores charge for use when the supply goes off", "It changes alternating current to direct current"], "C", r"""
A fuse is a short piece of wire that melts easily. If the current is larger than its rating, the wire gets hot, **melts** and breaks the circuit. This protects the appliance and the wiring.

Option It increases the current when the supply is weak is wrong because a fuse cannot add energy to a circuit. Option It stores charge for use when the supply goes off is the job of a battery. Option It changes alternating current to direct current is the job of a rectifier.
""", "Book 1, page 85")

idea("easy", CELL, "Which device changes **heat** directly into electrical energy?",
     "Thermocouple", ["Dynamo", "Electric motor", "Dry cell"], "D", r"""
A **thermocouple** is two different metals joined at their ends. When one junction is hotter than the other, a small current flows.

Option Dynamo changes **mechanical** energy into electrical energy. Option Electric motor changes electrical energy into mechanical energy. Option Dry cell changes **chemical** energy into electrical energy.
""", "Book 1, page 78")

# ======================= MEDIUM =======================
calc("medium", OHM, r"A $6\ \Omega$ resistor and a $12\ \Omega$ resistor are connected in **parallel**. What is their combined resistance?",
     r"$4\ \Omega$", [r"$18\ \Omega$", r"$9\ \Omega$", r"$0.25\ \Omega$"], "A", r"""
$\dfrac{1}{R} = \dfrac{1}{6} + \dfrac{1}{12} = \dfrac{2 + 1}{12} = \dfrac{3}{12} = \dfrac{1}{4}$

So $R = 4\ \Omega$.

Check: the combined resistance in parallel is always **less** than the smallest resistor.

Option $18\ \Omega$ adds the resistances, which is right for series. Option $9\ \Omega$ is the average of the two. Option $0.25\ \Omega$ is $\dfrac{1}{R}$ and has not been turned upside down.
""", Q(par(6, 12), "Ω"), [Q(6 + 12, "Ω"), Q(F(18, 2), "Ω"), Q(1 / par(6, 12), "Ω")])

calc("medium", OHM, r"A $2\ \Omega$ resistor and a $4\ \Omega$ resistor are connected in series to a 12 V battery. The battery has no resistance of its own. What is the potential difference across the $4\ \Omega$ resistor?",
     "8 V", ["4 V", "12 V", "2 V"], "B", r"""
1. Total resistance: $2 + 4 = 6\ \Omega$
2. Current: $I = \dfrac{12}{6} = 2\text{ A}$
3. Across the $4\ \Omega$ resistor: $V = IR = 2 \times 4 = 8\text{ V}$

Option 4 V is the potential difference across the $2\ \Omega$ resistor. Option 12 V is the whole battery voltage, which is shared between the two resistors. Option 2 V is the value of the **current**, in amperes.
""", Q(F(12, 6) * 4, "V"), [Q(F(12, 6) * 2, "V"), Q(12, "V"), Q(F(12, 6), "V")])

calc("medium", POWER, "A 1500 W pressing iron is used for 2 hours a day. Electricity costs ₦60 per kWh. What does it cost to use the iron for 10 days?",
     "₦1,800", ["₦180", "₦900", "₦1,800,000"], "C", r"""
1. Power: $1500\text{ W} = 1.5\text{ kW}$
2. Energy in 10 days: $1.5 \times 2 \times 10 = 30\text{ kWh}$
3. Cost: $30 \times 60$ = ₦1,800

Option ₦180 is the cost for only one day. Option ₦900 uses 1 hour a day instead of 2. Option ₦1,800,000 forgets to change watts to kilowatts.
""", F(3, 2) * 2 * 10 * 60, [F(3, 2) * 2 * 60, F(3, 2) * 10 * 60, 1500 * 2 * 10 * 60])

idea("medium", CELL, "The current from a simple cell soon becomes weaker because of **polarization**. What causes polarization?",
     "Bubbles of hydrogen collect on the copper plate", ["Impurities in the zinc plate set up tiny cells", "The copper plate dissolves in the acid", "The zinc plate becomes coated with copper"], "D", r"""
Hydrogen is formed at the **copper plate**. The layer of bubbles increases the resistance of the cell and sets up an e.m.f. in the opposite direction, so the current falls. A depolarizer, such as manganese dioxide, removes the hydrogen.

Option Impurities in the zinc plate set up tiny cells is the cause of **local action**, which is a different defect. Option The copper plate dissolves in the acid is wrong because it is the zinc that dissolves. Option The zinc plate becomes coated with copper is wrong because there is no dissolved copper in this cell.
""", "Book 1, page 77")

calc("medium", OHM, """The table shows the potential difference across a wire and the current through it. The temperature of the wire is constant.

| Potential difference (V) | 2 | 4 | 6 |
|---|---|---|---|
| Current (A) | 0.25 | 0.50 | 0.75 |

What current will flow when the potential difference is 10 V?""",
     "1.25 A", ["1.00 A", "0.80 A", "80 A"], "A", r"""
$\dfrac{V}{I}$ is the same for every pair, so the wire obeys Ohm's law:

$R = \dfrac{2}{0.25} = 8\ \Omega$

$I = \dfrac{V}{R} = \dfrac{10}{8} = 1.25\text{ A}$

Option 1.00 A adds one more step of 0.25 A, but that gives the current at 8 V. Option 0.80 A divides the resistance by the voltage. Option 80 A multiplies the voltage by the resistance.
""", Q(10 / (F(2) / F(1, 4)), "A"), [Q(F(3, 4) + F(1, 4), "A"), Q(F(8, 10), "A"), Q(10 * 8, "A")])

calc("medium", POWER, "A car lamp is marked 12 V, 24 W. What is its resistance when it works normally?",
     r"$6\ \Omega$", [r"$2\ \Omega$", r"$0.5\ \Omega$", r"$288\ \Omega$"], "B", r"""
Use $P = \dfrac{V^2}{R}$ and make $R$ the subject:

$R = \dfrac{V^2}{P} = \dfrac{12^2}{24} = \dfrac{144}{24} = 6\ \Omega$

Option $2\ \Omega$ is $P \div V$, which gives the **current**, 2 A. Option $0.5\ \Omega$ is $V \div P$ and forgets to square the voltage. Option $288\ \Omega$ multiplies the voltage by the power.
""", Q(F(144, 24), "Ω"), [Q(F(24, 12), "Ω"), Q(F(12, 24), "Ω"), Q(12 * 24, "Ω")])

calc("medium", OHM, r"A current of 3 A reaches a junction and divides between a $4\ \Omega$ resistor and an $8\ \Omega$ resistor in parallel. What is the current through the $4\ \Omega$ resistor?",
     "2 A", ["1 A", "1.5 A", "3 A"], "C", r"""
The potential difference across both resistors is the same, so the smaller resistor takes the **larger** current.

- Combined resistance: $\dfrac{4 \times 8}{4 + 8} = \dfrac{8}{3}\ \Omega$
- Potential difference: $3 \times \dfrac{8}{3} = 8\text{ V}$
- Current in the $4\ \Omega$ resistor: $\dfrac{8}{4} = 2\text{ A}$

Option 1 A is the current in the $8\ \Omega$ resistor. Option 1.5 A shares the current equally, but the resistors are not equal. Option 3 A is the total current.
""", Q(3 * par(4, 8) / 4, "A"), [Q(3 * par(4, 8) / 8, "A"), Q(F(3, 2), "A"), Q(3, "A")])

calc("medium", CELL, "A cell has an e.m.f. of 1.5 V. How much energy does it supply when it drives 40 C of charge round a circuit?",
     "60 J", ["26.7 J", "41.5 J", "0.0375 J"], "D", r"""
The e.m.f. is the energy supplied to each **coulomb** of charge:

$W = QE = 40 \times 1.5 = 60\text{ J}$

Option 26.7 J divides the charge by the e.m.f. Option 41.5 J adds them. Option 0.0375 J divides the e.m.f. by the charge.
""", Q(40 * F(3, 2), "J"), [Q(40 / F(3, 2), "J"), Q(40 + F(3, 2), "J"), Q(F(3, 2) / 40, "J")], rounded=True)

idea("medium", OHM, "A graph of potential difference (vertical axis) against current (horizontal axis) is drawn for a metal wire at a constant temperature. What does the graph look like if the wire obeys Ohm's law?",
     "A straight line through the origin", ["A horizontal straight line", "A curve that gets steeper", "A straight line that does not pass through the origin"], "A", r"""
Ohm's law says that the current is **directly proportional** to the potential difference. Doubling one doubles the other, and both are zero together. The graph is a straight line through the origin, and its gradient is the resistance.

Option A horizontal straight line would mean that the potential difference never changes. Option A curve that gets steeper shows a resistance that increases, as in a filament lamp that gets hotter. Option A straight line that does not pass through the origin would mean that there is a potential difference even with no current.
""", "Book 1, page 82")

calc("medium", POWER, r"A current of 3 A flows through a $20\ \Omega$ coil for 2 minutes. How much heat is produced?",
     "21,600 J", ["360 J", "7200 J", "180 J"], "B", r"""
Change the time to seconds: $t = 2 \times 60 = 120\text{ s}$

$H = I^2Rt = 3^2 \times 20 \times 120 = 21{,}600\text{ J}$

Option 360 J leaves the time in minutes. Option 7200 J forgets to square the current. Option 180 J is $I^2R$, the heat produced in only one second.
""", Q(9 * 20 * 120, "J"), [Q(9 * 20 * 2, "J"), Q(3 * 20 * 120, "J"), Q(9 * 20, "J")])

idea("medium", CELL, "In a simple cell, the zinc plate is slowly eaten away even when the cell is not being used. How can this **local action** be reduced?",
     "Coat the zinc plate with mercury", ["Add manganese dioxide to the acid", "Use a larger copper plate", "Use a stronger acid"], "C", r"""
Local action is caused by impurities in the zinc, such as iron and carbon. A thin coat of **mercury** (amalgamation) keeps the impurities away from the acid, but still lets the zinc work.

Option Add manganese dioxide to the acid removes hydrogen, so it reduces **polarization**, not local action. Option Use a larger copper plate does not change the impurities in the zinc. Option Use a stronger acid would eat the zinc away faster.
""", "Book 1, page 78")

# ======================= HARD =======================
R = 3 + par(6, 12)
calc("hard", OHM, r"A $6\ \Omega$ resistor and a $12\ \Omega$ resistor are in parallel. This pair is in series with a $3\ \Omega$ resistor and a 14 V battery of no resistance. What current does the battery supply?",
     "2 A", ["0.67 A", "3.5 A", "4.67 A"], "D", r"""
1. Parallel pair: $\dfrac{1}{R} = \dfrac{1}{6} + \dfrac{1}{12} = \dfrac{1}{4}$, so $R = 4\ \Omega$
2. Total resistance: $4 + 3 = 7\ \Omega$
3. $I = \dfrac{14}{7} = 2\text{ A}$

Option 0.67 A treats all three resistors as if they were in series ($21\ \Omega$). Option 3.5 A leaves out the $3\ \Omega$ resistor. Option 4.67 A leaves out the parallel pair.
""", Q(14 / R, "A"), [Q(F(14, 21), "A"), Q(14 / par(6, 12), "A"), Q(F(14, 3), "A")], rounded=True)

calc("hard", POWER, "Lamps marked 240 V, 60 W are connected in parallel to a 240 V supply through a 5 A fuse. What is the greatest number of lamps that can be on without blowing the fuse?",
     "20 lamps", ["4 lamps", "12 lamps", "48 lamps"], "A", r"""
1. Current in one lamp: $I = \dfrac{P}{V} = \dfrac{60}{240} = 0.25\text{ A}$
2. In parallel, the currents add up: $\dfrac{5}{0.25} = 20$ lamps

Option 4 lamps divides 240 by 60. Option 12 lamps divides 60 by 5. Option 48 lamps divides 240 by 5.
""", F(5) / F(60, 240), [F(240, 60), F(60, 5), F(240, 5)])

calc("hard", POWER, "A heater is marked 240 V, 1000 W. What power does it give when it is connected to a 120 V supply? Assume that its resistance does not change.",
     "250 W", ["500 W", "1000 W", "2000 W"], "B", r"""
The resistance stays the same, and $P = \dfrac{V^2}{R}$. Halving the voltage makes the power $\left(\dfrac{1}{2}\right)^2 = \dfrac{1}{4}$ as large:

$P = \dfrac{1}{4} \times 1000 = 250\text{ W}$

Check: $R = \dfrac{240^2}{1000} = 57.6\ \Omega$, and $\dfrac{120^2}{57.6} = 250\text{ W}$.

Option 500 W halves the power, but forgets that the **current** is halved too. Option 1000 W is the power at 240 V only. Option 2000 W doubles the power, but a lower voltage gives less power.
""", Q(120 ** 2 / F(240 ** 2, 1000), "W"), [Q(500, "W"), Q(1000, "W"), Q(2000, "W")])

calc("hard", OHM, r"A $10\ \Omega$ resistor and an unknown resistor $R$ are connected in series to a 12 V battery of no resistance. An ammeter in the circuit reads 0.5 A. What is the value of $R$?",
     r"$14\ \Omega$", [r"$24\ \Omega$", r"$34\ \Omega$", r"$2\ \Omega$"], "C", r"""
1. Total resistance: $\dfrac{V}{I} = \dfrac{12}{0.5} = 24\ \Omega$
2. In series, $R + 10 = 24$, so $R = 14\ \Omega$

Option $24\ \Omega$ is the total resistance. Option $34\ \Omega$ adds the $10\ \Omega$ instead of subtracting it. Option $2\ \Omega$ subtracts 10 from the 12 **volts**.
""", Q(F(12) / F(1, 2) - 10, "Ω"), [Q(24, "Ω"), Q(24 + 10, "Ω"), Q(12 - 10, "Ω")])

ec = F("1.6e-19")
calc("hard", OHM, r"A wire carries a current of 320 mA. How much time does it take for $6.0 \times 10^{18}$ electrons to pass a point in the wire? (Charge on one electron $= 1.6 \times 10^{-19}\text{ C}$)",
     "3 s", ["0.003 s", "0.33 s", "0.96 s"], "D", r"""
1. Total charge: $Q = 6.0 \times 10^{18} \times 1.6 \times 10^{-19} = 0.96\text{ C}$
2. Current: $320\text{ mA} = 0.32\text{ A}$
3. $t = \dfrac{Q}{I} = \dfrac{0.96}{0.32} = 3\text{ s}$

Option 0.003 s forgets to change milliamperes to amperes. Option 0.33 s divides the current by the charge. Option 0.96 s is the value of the charge, in coulombs.
""", Q(6 * 10 ** 18 * ec / F("0.32"), "s"), [Q(6 * 10 ** 18 * ec / 320, "s"), Q(F("0.32") / (6 * 10 ** 18 * ec), "s"), Q(6 * 10 ** 18 * ec, "s")], rounded=True)

pair = par(8, 8)
calc("hard", OHM, r"Two $8\ \Omega$ resistors are in parallel. This pair is in series with a third $8\ \Omega$ resistor and a 24 V battery of no resistance. What is the potential difference across the **parallel pair**?",
     "8 V", ["12 V", "16 V", "24 V"], "A", r"""
1. Parallel pair: $\dfrac{8}{2} = 4\ \Omega$
2. Total resistance: $4 + 8 = 12\ \Omega$
3. Current: $\dfrac{24}{12} = 2\text{ A}$
4. Across the pair: $2 \times 4 = 8\text{ V}$

Option 12 V shares the 24 V equally between the pair and the third resistor, but their resistances are $4\ \Omega$ and $8\ \Omega$. Option 16 V is the potential difference across the third resistor. Option 24 V is the whole battery voltage.
""", Q(24 / (pair + 8) * pair, "V"), [Q(12, "V"), Q(24 / (pair + 8) * 8, "V"), Q(24, "V")])

calc("hard", POWER, "In a house, a 150 W refrigerator is plugged in all day, but its motor runs for only one-third of the time. Five 12 W lamps are on for 6 hours a day. How much energy do they use altogether in one day?",
     "1.56 kWh", ["3.96 kWh", "1.27 kWh", "1.2 kWh"], "B", r"""
- Refrigerator: it runs for $\dfrac{1}{3} \times 24 = 8\text{ h}$, so it uses $150 \times 8 = 1200\text{ Wh}$
- Lamps: $5 \times 12 \times 6 = 360\text{ Wh}$

$\text{Total} = 1200 + 360 = 1560\text{ Wh} = 1.56\text{ kWh}$

Option 3.96 kWh takes the refrigerator's motor to run for all 24 hours. Option 1.27 kWh counts only one lamp. Option 1.2 kWh leaves out the lamps.
""", Q(F(150 * 8 + 5 * 12 * 6, 1000), "kWh"), [Q(F(150 * 24 + 360, 1000), "kWh"), Q(F(150 * 8 + 72, 1000), "kWh"), Q(F(1200, 1000), "kWh")], rounded=True)

paper.write(sys.argv[1])
