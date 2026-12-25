r"""SS1 Units and measurements questions (New School Physics, Book 1, Chapter 1, pages 3-12).

Original questions that follow the chapter: fundamental and derived quantities, instruments for length, volume, mass, weight
and time, and dimensions; plus errors and significant figures from the JAMB syllabus.
None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss1-units-and-measurements.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q, dim, unit
from mcq import Pair

paper = Paper("Measurements and Units")
calc, idea = paper.calc, paper.idea
UNIT, LENGTH, MASS = "Fundamental and derived quantities", "Measurement of length and volume", "Measurement of mass, weight and time"
DIM, ERR = "Dimensional analysis", "Errors and significant figures"
PI = F(22, 7)

# ======================= EASY =======================
idea("easy", UNIT, "Luminous intensity is one of the fundamental quantities. What is its S.I. unit?",
     "candela", ["lumen", "kelvin", "mole"], "A", r"""
Luminous intensity tells us how bright a light source is in a given direction. Its S.I. unit is the **candela (cd)**.

Option lumen is a real unit of light, but it measures the total light a source gives out, and it is a derived unit. Option kelvin is the unit of temperature. Option mole is the unit of amount of substance.
""", "WAEC syllabus, topic 2(a)")

idea("easy", MASS, "Which of these instruments measures the **weight** of an object directly?",
     "Spring balance", ["Beam balance", "Lever balance", "Measuring cylinder"], "B", r"""
Weight is a force: the pull of the Earth on an object. In a **spring balance**, this pull stretches a spring, and the stretch shows the weight in newtons.

Option Beam balance compares the object with standard masses, so it gives mass. Option Lever balance also measures mass. Option Measuring cylinder measures the volume of a liquid.
""", "Book 1, pages 8-9; WAEC syllabus, topic 4")

calc("easy", UNIT, "The current through a small torch bulb is 250 mA. What is this current in amperes?",
     "0.25 A", ["2.5 A", "25 A", "250,000 A"], "C", r"""
The prefix *milli* (m) means $\dfrac{1}{1000}$, so divide by 1000:

$250\text{ mA} = \dfrac{250}{1000}\text{ A} = 0.25\text{ A}$

Option 2.5 A divides by 100. Option 25 A divides by 10. Option 250,000 A multiplies by 1000 instead of dividing.
""", Q(250, "mA"), [Q(F(250, 100), "A"), Q(F(250, 10), "A"), Q(250 * 1000, "A")])

calc("easy", LENGTH, "The thimble of a micrometer screw gauge has 50 equal divisions. One full turn moves it 0.5 mm along the main scale. What length does **one** thimble division stand for?",
     "0.01 mm", ["0.02 mm", "0.1 mm", "25 mm"], "D", r"""
One full turn (50 divisions) is 0.5 mm, so:

$1\text{ division} = \dfrac{0.5\text{ mm}}{50} = 0.01\text{ mm}$

This is why a micrometer screw gauge can read to 0.01 mm.

Option 0.02 mm is $1 \div 50$, as if one turn moved the thimble 1 mm. Option 0.1 mm is the reading accuracy of vernier callipers. Option 25 mm multiplies 0.5 by 50 instead of dividing.
""", Q(F(1, 2) / 50, "mm"), [Q(F(1, 50), "mm"), Q(F(1, 10), "mm"), Q(F(1, 2) * 50, "mm")])

calc("easy", DIM, "What are the dimensions of density?",
     "$ML^{-3}$", ["$ML^{-2}$", "$ML^3$", "$MLT^{-2}$"], "A", r"""
$\text{Density} = \dfrac{\text{mass}}{\text{volume}}$

Mass has dimension $M$, and volume (length × length × length) has dimensions $L^3$:

$\text{Density} = \dfrac{M}{L^3} = ML^{-3}$

Option $ML^{-2}$ divides by area instead of volume. Option $ML^3$ multiplies mass by volume. Option $MLT^{-2}$ gives the dimensions of force.
""", dim("kg/m^3"), [dim("kg/m^2"), dim("kg m^3"), dim("N")])

calc("easy", LENGTH, r"A stone is tied to a thread and lowered into a measuring cylinder until it is fully under water. The water level rises from $42\text{ cm}^3$ to $67\text{ cm}^3$. What is the volume of the stone?",
     r"$25\text{ cm}^3$", [r"$67\text{ cm}^3$", r"$109\text{ cm}^3$", r"$54.5\text{ cm}^3$"], "B", r"""
The stone pushes aside its own volume of water, so its volume is the **rise** in level:

$67 - 42 = 25\text{ cm}^3$

Option $67\text{ cm}^3$ is the volume of the water and the stone together. Option $109\text{ cm}^3$ adds the two readings. Option $54.5\text{ cm}^3$ is the average of the two readings.
""", Q(67 - 42, "cm^3"), [Q(67, "cm^3"), Q(67 + 42, "cm^3"), Q(F(67 + 42, 2), "cm^3")])

idea("easy", LENGTH, "Water in a glass measuring cylinder has a curved surface (a meniscus). How should you read its level?",
     "At the bottom of the curve, with your eye level with it", ["At the top of the curve, with your eye level with it", "At the bottom of the curve, looking down from above", "Halfway between the top and bottom of the curve"], "C", r"""
Water curves **up** where it touches the glass, so the true level is at the **bottom** of the curve. Keep your eye level with it, so that there is no error due to parallax.

Option At the top of the curve, with your eye level with it reads the thin film of water that climbs the glass, so the volume is too large. Option At the bottom of the curve, looking down from above gives a parallax error. Option Halfway between the top and bottom of the curve also gives a volume that is too large.
""", "Book 1, page 8 and Fig. 1.7b")

calc("easy", ERR, "How many significant figures are there in the measurement 0.00470 m?",
     "3", ["2", "5", "6"], "D", r"""
Start counting at the first digit that is **not** zero.

- The zeros before the 4 only fix the decimal point, so they don't count.
- The 4 and the 7 count.
- The last zero comes after the decimal point and after other figures, so it counts. It shows how exactly the length was measured.

The significant figures are 4, 7 and 0, which makes 3.

Option 2 leaves out the last zero. Option 5 counts every digit after the decimal point. Option 6 counts every digit, including the first zero.
""", len("0.00470".replace(".", "").lstrip("0")), [len("0.0047".replace(".", "").lstrip("0")), len("00470"), len("000470")])

# ======================= MEDIUM =======================
calc("medium", LENGTH, "Vernier callipers are used to measure the diameter of a rod. The main scale reading just before the vernier zero is 3.4 cm, and the 7th vernier mark is in line with a main scale mark. What is the diameter?",
     "3.47 cm", ["4.1 cm", "3.407 cm", "3.33 cm"], "A", r"""
Each vernier mark stands for 0.01 cm, so the vernier adds $7 \times 0.01 = 0.07\text{ cm}$.

$\text{Diameter} = 3.4 + 0.07 = 3.47\text{ cm}$

Option 4.1 cm takes each vernier mark as 0.1 cm. Option 3.407 cm takes each vernier mark as 0.001 cm. Option 3.33 cm subtracts the vernier reading instead of adding it.
""", Q(F("3.4") + 7 * F(1, 100), "cm"), [Q(F("3.4") + 7 * F(1, 10), "cm"), Q(F("3.4") + 7 * F(1, 1000), "cm"), Q(F("3.4") - 7 * F(1, 100), "cm")])

calc("medium", LENGTH, "A micrometer screw gauge has a main scale (sleeve) reading of 5.5 mm. The 32nd thimble division is in line with the sleeve's centre line. Each thimble division is 0.01 mm. What is the full reading?",
     "5.82 mm", ["5.32 mm", "5.532 mm", "8.7 mm"], "B", r"""
Thimble reading: $32 \times 0.01 = 0.32\text{ mm}$

Full reading: $5.5 + 0.32 = 5.82\text{ mm}$

Option 5.32 mm misses the half-millimetre mark on the sleeve and starts from 5 mm. Option 5.532 mm takes each division as 0.001 mm. Option 8.7 mm takes each division as 0.1 mm.
""", Q(F("5.5") + 32 * F(1, 100), "mm"), [Q(5 + 32 * F(1, 100), "mm"), Q(F("5.5") + 32 * F(1, 1000), "mm"), Q(F("5.5") + 32 * F(1, 10), "mm")])

calc("medium", ERR, "When the jaws of some vernier callipers are closed, they read 0.03 cm instead of zero. The callipers then give the width of a block as 5.26 cm. What is the correct width?",
     "5.23 cm", ["5.29 cm", "5.26 cm", "4.96 cm"], "C", r"""
The callipers read 0.03 cm when they should read zero, so **every** reading is 0.03 cm too large. Subtract this zero error:

$5.26 - 0.03 = 5.23\text{ cm}$

Option 5.29 cm adds the zero error. Add it only when the closed jaws read *below* zero. Option 5.26 cm ignores the zero error. Option 4.96 cm subtracts 0.3 cm instead of 0.03 cm.
""", Q(F("5.26") - F("0.03"), "cm"), [Q(F("5.26") + F("0.03"), "cm"), Q(F("5.26"), "cm"), Q(F("5.26") - F("0.3"), "cm")])

calc("medium", UNIT, "The joule is the unit of work. What is the joule in terms of the fundamental units?",
     r"$\text{kg m}^2\text{ s}^{-2}$", [r"$\text{kg m s}^{-2}$", r"$\text{kg m}^{-1}\text{ s}^{-2}$", r"$\text{kg m}^2\text{ s}^{-3}$"], "D", r"""
1. Force = mass × acceleration, so $1\text{ N} = 1\text{ kg m s}^{-2}$.
2. Work = force × distance, so $1\text{ J} = 1\text{ N} \times 1\text{ m} = 1\text{ kg m}^2\text{ s}^{-2}$.

Option $\text{kg m s}^{-2}$ is the newton (force). Option $\text{kg m}^{-1}\text{ s}^{-2}$ is the pascal (pressure). Option $\text{kg m}^2\text{ s}^{-3}$ is the watt (power).
""", Q(1, "N m"), [Q(1, "N"), Q(1, "N/m^2"), Q(1, "J/s")])

pairs = {"Impulse and momentum": ("N s", "kg m/s"), "Force and pressure": ("N", "N/m^2"), "Work and power": ("N m", "J/s"), "Speed and acceleration": ("m/s", "m/s^2")}
assert [p for p, (a, b) in pairs.items() if dim(a) == dim(b)] == ["Impulse and momentum"]
idea("medium", DIM, "Which pair of quantities has the **same** dimensions?",
     "Impulse and momentum", ["Force and pressure", "Work and power", "Speed and acceleration"], "A", r"""
- Impulse = force × time: $MLT^{-2} \times T = MLT^{-1}$
- Momentum = mass × velocity: $M \times LT^{-1} = MLT^{-1}$

Both are $MLT^{-1}$, so their dimensions are the same.

Option Force and pressure is wrong because pressure is force divided by area: $MLT^{-2}$ and $ML^{-1}T^{-2}$. Option Work and power is wrong because power is work divided by time: $ML^2T^{-2}$ and $ML^2T^{-3}$. Option Speed and acceleration is wrong because acceleration is speed divided by time: $LT^{-1}$ and $LT^{-2}$.
""", "worked out by the script from the units of each pair")

calc("medium", LENGTH, "A pack of 500 sheets of paper is 5.2 cm thick. What is the average thickness of one sheet, in millimetres?",
     "0.104 mm", ["0.0104 mm", "1.04 mm", "9.62 mm"], "B", r"""
1. Change to millimetres: $5.2\text{ cm} = 52\text{ mm}$
2. Divide by the number of sheets: $\dfrac{52}{500} = 0.104\text{ mm}$

Measuring many sheets together and dividing is more accurate than measuring one thin sheet.

Option 0.0104 mm forgets to change centimetres to millimetres. Option 1.04 mm uses $1\text{ cm} = 100\text{ mm}$. Option 9.62 mm divides 500 by 52.
""", Q(F(52, 500), "mm"), [Q(F("5.2") / 500, "mm"), Q(F(520, 500), "mm"), Q(F(500, 52), "mm")], rounded=True)

idea("medium", LENGTH, "A copper wire is about 0.4 mm thick. Which instrument gives the most accurate value of its diameter?",
     "Micrometer screw gauge", ["Metre rule", "Vernier callipers", "Measuring tape"], "C", r"""
A **micrometer screw gauge** reads to 0.01 mm, so it can measure 0.4 mm well.

Option Metre rule reads only to 1 mm, which is more than the whole thickness of the wire. Option Vernier callipers read to 0.1 mm, which is a large error on a 0.4 mm wire. Option Measuring tape is for long distances, such as the length of a room.
""", "Book 1, pages 4-6")

m, g_earth, g_moon = 12, 10, F("1.6")
calc("medium", MASS, r"A tool box has a mass of 12 kg on the Earth. What are its mass and weight on the Moon? (Take $g$ on the Earth as $10\text{ m/s}^2$ and on the Moon as $1.6\text{ m/s}^2$.)",
     "12 kg and 19.2 N", ["12 kg and 120 N", "1.92 kg and 19.2 N", "1.92 kg and 120 N"], "D", r"""
**Mass** is the amount of matter in the box. It is the same everywhere: 12 kg.

**Weight** is the pull of gravity, $W = mg$. On the Moon:

$W = 12 \times 1.6 = 19.2\text{ N}$

Option 12 kg and 120 N gives the weight on the Earth ($12 \times 10$). Option 1.92 kg and 19.2 N makes the mass smaller on the Moon, but mass does not change. Option 1.92 kg and 120 N changes the mass and keeps the weight, which is the wrong way round.
""", (Q(m, "kg"), Q(m * g_moon, "N")), [(Q(m, "kg"), Q(m * g_earth, "N")), (Q(m * g_moon / g_earth, "kg"), Q(m * g_moon, "N")), (Q(m * g_moon / g_earth, "kg"), Q(m * g_earth, "N"))])

calc("medium", UNIT, r"The area of cross-section of an electric cable is $2.5\text{ mm}^2$. What is this area in square metres?",
     r"$2.5 \times 10^{-6}\text{ m}^2$", [r"$2.5 \times 10^{-3}\text{ m}^2$", r"$2.5 \times 10^{-4}\text{ m}^2$", r"$2.5 \times 10^{6}\text{ m}^2$"], "A", r"""
$1\text{ mm} = 10^{-3}\text{ m}$, so for an **area**, square it:

$1\text{ mm}^2 = (10^{-3})^2\text{ m}^2 = 10^{-6}\text{ m}^2$

$2.5\text{ mm}^2 = 2.5 \times 10^{-6}\text{ m}^2$

Option $2.5 \times 10^{-3}\text{ m}^2$ changes the length unit but forgets to square it. Option $2.5 \times 10^{-4}\text{ m}^2$ is the change from square **centimetres**. Option $2.5 \times 10^{6}\text{ m}^2$ multiplies instead of dividing.
""", Q(F("2.5"), "mm^2"), [Q(F("2.5") / 1000, "m^2"), Q(F("2.5"), "cm^2"), Q(F("2.5") * 10 ** 6, "m^2")])

idea("medium", MASS, "Which of these is a correct precaution when using a beam balance?",
     "Let a hot object cool before you weigh it", ["Pick up the standard masses with your fingers", "Add masses while the beam is raised and swinging", "Weigh objects while they are still wet"], "B", r"""
A hot object warms the air around it. The rising air pushes on the pan and disturbs the balance, so let the object **cool first**.

Option Pick up the standard masses with your fingers is wrong because sweat and dirt change the masses. Use forceps. Option Add masses while the beam is raised and swinging can damage the knife edge. Lower the beam first. Option Weigh objects while they are still wet adds the mass of the water. Wipe them dry first.
""", "Book 1, pages 8-9")

calc("medium", MASS, "A pendulum makes 20 complete swings in 36.0 s. What is the time for one complete swing?",
     "1.8 s", ["0.56 s", "0.9 s", "720 s"], "C", r"""
$\text{Time for one swing} = \dfrac{\text{total time}}{\text{number of swings}} = \dfrac{36.0}{20} = 1.8\text{ s}$

Timing 20 swings and dividing makes the error from starting and stopping the watch much smaller.

Option 0.56 s divides 20 by 36. Option 0.9 s is the time for half a swing, from one side to the other. Option 720 s multiplies instead of dividing.
""", Q(F(36, 20), "s"), [Q(F(20, 36), "s"), Q(F(36, 40), "s"), Q(36 * 20, "s")], rounded=True)

# ======================= HARD =======================
eqs = {"$v^2 = u^2 + 2as$": ("m^2/s^2", "m^2/s^2", "m s^{-2} m"),
       "$v = u + at^2$": ("m/s", "m/s", "m s^{-2} s^2"), "$s = ut + 2at$": ("m", "m s^{-1} s", "m s^{-2} s"), "$v^2 = u^2 + 2at$": ("m^2/s^2", "m^2/s^2", "m s^{-2} s")}
assert [e for e, ts in eqs.items() if len({unit(t)[1] for t in ts}) == 1] == ["$v^2 = u^2 + 2as$"]
idea("hard", DIM, "In these equations, $u$ and $v$ are velocities, $a$ is acceleration, $s$ is displacement and $t$ is time. Which equation is dimensionally correct?",
     "$v^2 = u^2 + 2as$", ["$v = u + at^2$", "$s = ut + 2at$", "$v^2 = u^2 + 2at$"], "D", r"""
Every term in a correct equation must have the same dimensions. Numbers such as 2 have none.

For $v^2 = u^2 + 2as$:

- $v^2$ and $u^2$: $(LT^{-1})^2 = L^2T^{-2}$
- $as$: $LT^{-2} \times L = L^2T^{-2}$

All the terms match.

Option $v = u + at^2$ fails because $at^2$ is $L$, but $v$ is $LT^{-1}$. Option $s = ut + 2at$ fails because $at$ is $LT^{-1}$, but $s$ is $L$. Option $v^2 = u^2 + 2at$ fails because $at$ is $LT^{-1}$, but $v^2$ is $L^2T^{-2}$.
""", "worked out by the script from the units of each term")

calc("hard", DIM, "The force $F$ needed to stretch a spring by a length $e$ is $F = ke$. What are the dimensions of the constant $k$?",
     "$MT^{-2}$", ["$MLT^{-2}$", "$ML^2T^{-2}$", "$ML^{-1}T^{-2}$"], "A", r"""
Make $k$ the subject: $k = \dfrac{F}{e}$

Force has dimensions $MLT^{-2}$, and $e$ is a length, $L$:

$k = \dfrac{MLT^{-2}}{L} = MT^{-2}$

Option $MLT^{-2}$ gives the dimensions of the force alone. Option $ML^2T^{-2}$ multiplies the force by the length. Option $ML^{-1}T^{-2}$ divides by an area ($L^2$), which gives pressure.
""", dim("N/m"), [dim("N"), dim("N m"), dim("N/m^2")])

# T = l^x g^y with g in L T^-2: L gives x + y = 0 and T gives -2y = 1
y = F(-1, 2); x = -y
assert unit("m")[1][1] * x + unit("m/s^2")[1][1] * y == 0 and unit("m/s^2")[1][2] * y == 1
calc("hard", DIM, "The period $T$ of a simple pendulum depends only on its length $l$ and the acceleration due to gravity $g$, so $T = kl^xg^y$, where $k$ is a number. Use dimensions to find $x$ and $y$.",
     r"$x = \frac{1}{2}, y = -\frac{1}{2}$", [r"$x = \frac{1}{2}, y = \frac{1}{2}$", r"$x = -\frac{1}{2}, y = \frac{1}{2}$", "$x = 1, y = -1$"], "B", r"""
Period is a time, $l$ is a length, and $g$ is $LT^{-2}$:

$T = L^x (LT^{-2})^y = L^{x + y}\,T^{-2y}$

Compare the powers on each side:

- For $T$: $1 = -2y$, so $y = -\frac{1}{2}$
- For $L$: $0 = x + y$, so $x = \frac{1}{2}$

This agrees with $T = 2\pi\sqrt{\dfrac{l}{g}}$.

Option $x = \frac{1}{2}, y = \frac{1}{2}$ loses the minus sign in $1 = -2y$. Option $x = -\frac{1}{2}, y = \frac{1}{2}$ gives $\sqrt{\frac{g}{l}}$, which is the wrong way up. Option $x = 1, y = -1$ gives $\frac{l}{g}$, which has dimensions $T^2$, not $T$.
""", Pair((x, y)), [Pair((x, -y)), Pair((-x, -y)), Pair((1, -1))])

e1, e2 = F("0.1") / 8 * 100, F("0.1") / 5 * 100
calc("hard", ERR, "A rectangular plate measures 8.0 cm by 5.0 cm. Each length has a possible error of 0.1 cm. Estimate the greatest percentage error in the calculated area.",
     "3.25%", ["0.25%", "0.75%", "2.5%"], "C", r"""
Percentage error in each length:

- $\dfrac{0.1}{8.0} \times 100 = 1.25\%$
- $\dfrac{0.1}{5.0} \times 100 = 2\%$

When quantities are **multiplied**, add their percentage errors:

$1.25\% + 2\% = 3.25\%$

Option 0.25% divides 0.1 by the area, 40. Option 0.75% subtracts the two errors. Option 2.5% multiplies the two errors.
""", Q(e1 + e2, "%"), [Q(F("0.1") / 40 * 100, "%"), Q(e2 - e1, "%"), Q(e1 * e2, "%")])

calc("hard", LENGTH, r"A copper wire is 2.0 m long and has a diameter of 1.4 mm. Find its volume. (Take $\pi = \frac{22}{7}$.)",
     r"$3.08\text{ cm}^3$", [r"$12.32\text{ cm}^3$", r"$308\text{ cm}^3$", r"$0.0308\text{ cm}^3$"], "D", r"""
Work in centimetres:

- Length: $l = 2.0\text{ m} = 200\text{ cm}$
- Radius: $r = \dfrac{1.4}{2} = 0.7\text{ mm} = 0.07\text{ cm}$

$V = \pi r^2 l = \dfrac{22}{7} \times 0.07^2 \times 200 = 3.08\text{ cm}^3$

Option $12.32\text{ cm}^3$ uses the diameter in place of the radius. Option $308\text{ cm}^3$ takes the radius as 0.7 cm instead of 0.07 cm. Option $0.0308\text{ cm}^3$ leaves the length as 2.0 instead of 200 cm.
""", Q(PI * F("0.0007") ** 2 * 2, "m^3"), [Q(PI * F("0.14") ** 2 * 200, "cm^3"), Q(PI * F("0.7") ** 2 * 200, "cm^3"), Q(PI * F("0.07") ** 2 * 2, "cm^3")])

calc("hard", UNIT, r"The force between two masses $m_1$ and $m_2$ at a distance $r$ apart is $F = \dfrac{Gm_1m_2}{r^2}$. What is the unit of the constant $G$ in terms of the fundamental units?",
     r"$\text{m}^3\text{ kg}^{-1}\text{ s}^{-2}$", [r"$\text{m kg}^{-1}\text{ s}^{-2}$", r"$\text{m}^2\text{ kg}^{-1}\text{ s}^{-2}$", r"$\text{m}^3\text{ kg}^3\text{ s}^{-2}$"], "A", r"""
Make $G$ the subject: $G = \dfrac{Fr^2}{m_1m_2}$

Put in the units, with $1\text{ N} = 1\text{ kg m s}^{-2}$:

$\dfrac{\text{kg m s}^{-2} \times \text{m}^2}{\text{kg}^2} = \text{m}^3\text{ kg}^{-1}\text{ s}^{-2}$

Option $\text{m kg}^{-1}\text{ s}^{-2}$ leaves out $r^2$. Option $\text{m}^2\text{ kg}^{-1}\text{ s}^{-2}$ uses $r$ instead of $r^2$. Option $\text{m}^3\text{ kg}^3\text{ s}^{-2}$ multiplies by the masses instead of dividing.
""", Q(1, "N m^2 kg^{-2}"), [Q(1, "N kg^{-2}"), Q(1, "N m kg^{-2}"), Q(1, "N m^2 kg^2")])

n, rise, mass = 30, 62 - 50, F("93.6")
calc("hard", LENGTH, r"Thirty identical steel pins have a total mass of 93.6 g. When they are all put into a measuring cylinder, the water level rises from $50.0\text{ cm}^3$ to $62.0\text{ cm}^3$. What is the density of the steel?",
     r"$7.8\text{ g/cm}^3$", [r"$1.5\text{ g/cm}^3$", r"$234\text{ g/cm}^3$", r"$0.26\text{ g/cm}^3$"], "B", r"""
Volume of the 30 pins: $62.0 - 50.0 = 12.0\text{ cm}^3$

$\text{Density} = \dfrac{\text{mass}}{\text{volume}} = \dfrac{93.6}{12.0} = 7.8\text{ g/cm}^3$

Use the mass **and** the volume of the same number of pins.

Option $1.5\text{ g/cm}^3$ divides by the final reading, 62.0. Option $234\text{ g/cm}^3$ divides the mass of 30 pins by the volume of one pin. Option $0.26\text{ g/cm}^3$ divides the mass of one pin by the volume of 30 pins.
""", Q(mass / rise, "g/cm^3"), [Q(mass / 62, "g/cm^3"), Q(mass / (F(rise) / n), "g/cm^3"), Q(mass / n / rise, "g/cm^3")], rounded=True)

paper.write(sys.argv[1])
