r"""SS3 Mensuration (revision) questions (New General Mathematics SS3, Chapter 20).

Original questions that follow the chapter: mixed exam-style questions on perimeters, arcs, areas, solids, similar shapes and
distances on the Earth.
None copy the book's examples or exercises, and none repeat earlier questions.

Checks: see mcq.py.
Usage: python3 ss3-mensuration.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from math import pi, sqrt
from mcq import Paper

paper = Paper("Mathematics", "Mensuration")
q = paper.q
AR, PL, SV, LL = "Arcs, sectors and perimeters", "Areas of plane figures", "Surface areas and volumes of solids", "Longitude and latitude"
PI = F(22, 7)

# ======================= EASY =======================
q("easy", AR, r"An arc is $\frac{1}{5}$ of the circumference of a circle. What angle does it subtend at the centre?",
  r"$72^\circ$", [r"$36^\circ$", r"$20^\circ$", r"$288^\circ$"], "A", r"""
The whole circumference subtends $360^\circ$ at the centre:

$\dfrac{1}{5} \times 360^\circ = 72^\circ$

Option $36^\circ$ takes $\frac{1}{5}$ of $180^\circ$. Option $20^\circ$ takes $\frac{1}{5}$ of $100$, as if it were a percentage. Option $288^\circ$ is the angle for the **rest** of the circle.
""", F(360, 5), [36, 20, 288])

q("easy", PL, "The area of a rectangle is $48$ cm², and its length is $8$ cm. Find its perimeter.",
  "$28$ cm", ["$14$ cm", "$6$ cm", "$40$ cm"], "B", r"""
Width: $48 \div 8 = 6$ cm

Perimeter: $2 \times (8 + 6) = 28$ cm

Option $14$ cm adds the length and the width only once. Option $6$ cm is the width. Option $40$ cm subtracts $8$ from $48$.
""", next(2 * (8 + w) for w in range(1, 50) if 8 * w == 48), [14, 6, 40])

q("easy", SV, "The volume of a cube is $64$ cm³. Find its total surface area.",
  "$96$ cm²", ["$16$ cm²", "$64$ cm²", "$384$ cm²"], "C", r"""
$4 \times 4 \times 4 = 64$, so each edge is $4$ cm.

One face: $4 \times 4 = 16$ cm²

All six faces: $6 \times 16 = 96$ cm²

Option $16$ cm² is the area of only one face. Option $64$ cm² is only the four faces round the sides. Option $384$ cm² multiplies the **volume** by $6$.
""", next(6 * a * a for a in range(1, 50) if a**3 == 64), [16, 4 * 16, 6 * 64])

q("easy", AR, r"Find the perimeter of a **quarter** of a circle of radius $14$ cm, including its two straight edges. (Take $\pi = \frac{22}{7}$.)",
  "$50$ cm", ["$22$ cm", "$36$ cm", "$182$ cm"], "D", r"""
Arc: $\dfrac{1}{4} \times 2 \times \dfrac{22}{7} \times 14 = 22$ cm

Two straight edges: $14 + 14 = 28$ cm

Perimeter: $22 + 28 = 50$ cm

Option $22$ cm is only the arc. Option $36$ cm adds only one straight edge. Option $182$ cm adds the **area**, $154$, to the two edges.
""", PI * 28 / 4 + 28, [22, 22 + 14, PI * 196 / 4 + 28])

q("easy", PL, r"The area of a circle is $616$ cm². Find its radius. (Take $\pi = \frac{22}{7}$.)",
  "$14$ cm", ["$28$ cm", "$196$ cm", "$98$ cm"], "A", r"""
$\pi r^2 = 616$

$r^2 = 616 \div \dfrac{22}{7} = 616 \times \dfrac{7}{22} = 196$

$r = \sqrt{196} = 14$ cm

Option $28$ cm is the diameter. Option $196$ cm forgets the square root. Option $98$ cm halves $196$ instead of finding its square root.
""", next(r for r in range(1, 100) if PI * r * r == 616), [28, 616 / PI, 616 / PI / 2])

q("easy", SV, r"A closed cylinder has a base radius of $3.5$ cm and a height of $10$ cm. Find its **curved** surface area. (Take $\pi = \frac{22}{7}$.)",
  "$220$ cm²", ["$385$ cm²", "$297$ cm²", "$110$ cm²"], "B", r"""
$2\pi rh = 2 \times \dfrac{22}{7} \times 3.5 \times 10 = 220$ cm²

Option $385$ cm² is the size of the volume, $\pi r^2h$. Option $297$ cm² is the **total** surface area; it adds the two circles. Option $110$ cm² forgets the $2$.
""", 2 * PI * F("3.5") * 10, [PI * F("3.5") ** 2 * 10, 220 + 2 * PI * F("3.5") ** 2, PI * F("3.5") * 10])

q("easy", PL, "Two similar rectangles have lengths in the ratio $2 : 3$. The area of the smaller one is $20$ cm². Find the area of the larger one.",
  "$45$ cm²", ["$30$ cm²", "$67.5$ cm²", "$60$ cm²"], "C", r"""
The ratio of the areas is the **square** of the ratio of the lengths: $2^2 : 3^2 = 4 : 9$

$20 \times \dfrac{9}{4} = 45$ cm²

Option $30$ cm² uses the ratio of the lengths. Option $67.5$ cm² uses the ratio $8 : 27$, which is for volumes. Option $60$ cm² multiplies by $3$.
""", F(5 * 3, 2) * F(4 * 3, 2) * F(1), [20 * F(3, 2), 20 * F(27, 8), 60])

q("easy", SV, "A rectangular tank has a base $2$ m long and $1.5$ m wide. It holds $4\\,500$ litres of water when it is full. How deep is the tank? ($1$ m³ $= 1\\,000$ litres)",
  "$1.5$ m", ["$3$ m", "$15$ m", "$13.5$ m"], "D", r"""
$4\,500$ litres $= 4.5$ m³

Area of the base: $2 \times 1.5 = 3$ m²

Depth: $4.5 \div 3 = 1.5$ m

Option $3$ m is the size of the area of the base. Option $15$ m takes $1$ m³ as $100$ litres. Option $13.5$ m multiplies $4.5$ by $3$ instead of dividing.
""", F(4500, 1000) / (2 * F("1.5")), [3, F(4500, 100) / 3, F("4.5") * 3])

# ======================= MEDIUM =======================
q("medium", AR, r"A piece of wire is bent to form a circle of radius $14$ cm. The same wire is then bent to form a **square**. Find the length of a side of the square. (Take $\pi = \frac{22}{7}$.)",
  "$22$ cm", ["$28$ cm", "$44$ cm", "$88$ cm"], "A", r"""
Length of the wire: $2 \times \dfrac{22}{7} \times 14 = 88$ cm

This is the perimeter of the square: $88 \div 4 = 22$ cm

Option $28$ cm is the diameter of the circle. Option $44$ cm divides by $2$ instead of $4$. Option $88$ cm is the whole length of the wire.
""", 2 * PI * 14 / 4, [28, 44, 88])

q("medium", PL, r"A flower bed is a rectangle $20$ m long and $14$ m wide, with a semicircle added on one of the $14$ m sides. Find its total area. (Take $\pi = \frac{22}{7}$.)",
  "$357$ m²", ["$434$ m²", "$203$ m²", "$302$ m²"], "B", r"""
- Rectangle: $20 \times 14 = 280$ m²
- The semicircle has a diameter of $14$ m, so its radius is $7$ m: $\dfrac{1}{2} \times \dfrac{22}{7} \times 7^2 = 77$ m²

Total: $280 + 77 = 357$ m²

Option $434$ m² adds a **whole** circle. Option $203$ m² subtracts the semicircle instead of adding it. Option $302$ m² adds the length of the arc, $22$, instead of the area.
""", 280 + PI * 49 / 2, [280 + 154, 280 - 77, 280 + 22])

q("medium", SV, "$5$ mm of rain falls on a flat roof that is $12$ m long and $7$ m wide. All the water is collected in a tank. How many **litres** are collected? ($1$ m³ $= 1\\,000$ litres)",
  "$420$ litres", ["$42$ litres", "$4\\,200$ litres", "$4.2$ litres"], "C", r"""
$5$ mm $= 0.005$ m

Volume: $12 \times 7 \times 0.005 = 0.42$ m³

$0.42 \times 1\,000 = 420$ litres

Option $42$ litres takes $1$ m³ as $100$ litres. Option $4\,200$ litres takes $5$ mm as $0.05$ m, which is $5$ cm. Option $4.2$ litres takes $5$ mm as $0.0005$ m and $1$ m³ as $100$ litres.
""", F(1200 * 700) * F(1, 2) / 1000, [12 * 7 * F("0.005") * 100, 12 * 7 * F("0.05") * 1000, 12 * 7 * F("0.0005") * 100])

q("medium", AR, r"A wheel of radius $35$ cm turns $300$ times a minute as a cart moves along a road. Find the speed of the cart in **km/h**. (Take $\pi = \frac{22}{7}$.)",
  "$39.6$ km/h", ["$11$ km/h", "$19.8$ km/h", "$0.66$ km/h"], "D", r"""
In one turn the cart moves $2 \times \dfrac{22}{7} \times 35 = 220$ cm $= 2.2$ m.

In one minute: $300 \times 2.2 = 660$ m

In one hour: $60 \times 660 = 39\,600$ m $= 39.6$ km

Option $11$ km/h is the speed in **metres per second**. Option $19.8$ km/h leaves out the $2$ in $2\pi r$. Option $0.66$ km/h is the distance in one **minute**.
""", 2 * PI * 35 * 300 * 60 / 100000, [F(660, 60), F("19.8"), F("0.66")])

q("medium", PL, "Find the exact area of an equilateral triangle with sides of $8$ cm.",
  r"$16\sqrt{3}$ cm²", ["$32$ cm²", r"$32\sqrt{3}$ cm²", r"$4\sqrt{3}$ cm²"], "A", r"""
Each angle is $60^\circ$, so use $\dfrac{1}{2}ab\sin C$:

$\dfrac{1}{2} \times 8 \times 8 \times \dfrac{\sqrt{3}}{2} = 16\sqrt{3}$ cm²

Option $32$ cm² takes the height as $8$ cm. Option $32\sqrt{3}$ cm² forgets the $\frac{1}{2}$. Option $4\sqrt{3}$ cm² is the size of the height.
""", 0.5 * 8 * sqrt(8**2 - 4**2), [32, 32 * sqrt(3), sqrt(48)])

q("medium", PL, r"A square is drawn inside a circle of radius $7$ cm so that its four corners are on the circle. Find the area that is inside the circle but **outside** the square. (Take $\pi = \frac{22}{7}$.)",
  "$56$ cm²", ["$42$ cm²", "$98$ cm²", "$105$ cm²"], "B", r"""
Circle: $\dfrac{22}{7} \times 7^2 = 154$ cm²

The diagonals of the square are diameters, so each is $14$ cm. The square is two triangles, each with a base of $14$ cm and a height of $7$ cm:

$2 \times \dfrac{1}{2} \times 14 \times 7 = 98$ cm²

Area left: $154 - 98 = 56$ cm²

Option $42$ cm² is for a square drawn **outside** the circle: $196 - 154$. Option $98$ cm² is the area of the square. Option $105$ cm² takes the side of the square as $7$ cm: $154 - 49$.
""", PI * 49 - F(14 * 14, 2), [196 - 154, 98, 154 - 49])

slant = math.isqrt(12**2 + 5**2)
q("medium", SV, "A solid pyramid has a square base with sides of $10$ cm. Its vertical height is $12$ cm. Find its **total** surface area.",
  "$360$ cm²", ["$340$ cm²", "$260$ cm²", "$400$ cm²"], "C", r"""
The height of each sloping face runs from the top to the middle of a side of the base. By Pythagoras, it is

$\sqrt{12^2 + 5^2} = \sqrt{169} = 13$ cm

- Four triangles: $4 \times \dfrac{1}{2} \times 10 \times 13 = 260$ cm²
- Base: $10 \times 10 = 100$ cm²

Total: $360$ cm²

Option $340$ cm² uses $12$ cm as the height of the triangles. Option $260$ cm² leaves out the base. Option $400$ cm² is the size of the **volume**.
""", 4 * F(10 * slant, 2) + 100, [4 * F(10 * 12, 2) + 100, 260, F(100 * 12, 3)])

q("medium", AR, "An arc of a circle is $22$ cm long, and the area of its sector is $154$ cm². Find the radius of the circle.",
  "$14$ cm", ["$7$ cm", "$28$ cm", "$3.5$ cm"], "D", r"""
$\dfrac{\text{sector}}{\text{arc}} = \dfrac{\frac{\theta}{360} \times \pi r^2}{\frac{\theta}{360} \times 2\pi r} = \dfrac{r}{2}$

$\dfrac{r}{2} = \dfrac{154}{22} = 7$, so $r = 14$ cm

Option $7$ cm is $\frac{r}{2}$. Option $28$ cm is the diameter. Option $3.5$ cm divides by $2$ instead of multiplying.
""", next(r for r in range(1, 200) for t in range(1, 361) if F(t, 360) * 2 * PI * r == 22 and F(t, 360) * PI * r * r == 154), [7, 28, F("3.5")])

q("medium", SV, "The volume of a solid wooden cylinder is $90$ cm³. The largest possible cone is cut out of it. Find the volume of the wood that is **wasted**.",
  "$60$ cm³", ["$30$ cm³", "$45$ cm³", "$270$ cm³"], "A", r"""
The largest cone has the same base and the same height as the cylinder. Its volume is $\dfrac{1}{3}$ of the cylinder:

$\dfrac{1}{3} \times 90 = 30$ cm³

Wasted: $90 - 30 = 60$ cm³

Option $30$ cm³ is the volume of the cone. Option $45$ cm³ takes the cone as half of the cylinder. Option $270$ cm³ multiplies by $3$ instead of dividing.
""", 90 - F(90, 3), [30, 45, 270])

q("medium", PL, "A rectangular farm is $250$ m long and $160$ m wide. Find its area in **hectares**. ($1$ hectare $= 10\\,000$ m²)",
  "$4$ hectares", ["$40$ hectares", "$0.4$ hectares", "$400$ hectares"], "B", r"""
$250 \times 160 = 40\,000$ m²

$40\,000 \div 10\,000 = 4$ hectares

Option $40$ hectares divides by $1\,000$. Option $0.4$ hectares divides by $100\,000$. Option $400$ hectares divides by $100$.
""", F(250 * 160, 100 * 100), [40, F("0.4"), 400])

q("medium", SV, "The volume of a sphere in cm³ and its surface area in cm² are the **same number**. Find the radius of the sphere.",
  "$3$ cm", [r"$\frac{1}{3}$ cm", r"$\frac{4}{3}$ cm", "$12$ cm"], "C", r"""
$\dfrac{4}{3}\pi r^3 = 4\pi r^2$

Divide both sides by $4\pi r^2$:

$\dfrac{r}{3} = 1$, so $r = 3$ cm

**Check:** both are $36\pi$ ✓

Option $\frac{1}{3}$ cm is upside down. Option $\frac{4}{3}$ cm forgets the $4$ in the surface area. Option $12$ cm multiplies $3$ by $4$ instead of cancelling the $4$s.
""", next(F(r, 3) for r in range(1, 100) if F(4, 3) * F(r, 3) ** 3 == 4 * F(r, 3) ** 2), [F(1, 3), F(4, 3), 12])

# ======================= HARD =======================
q("hard", AR, r"A belt is stretched tightly round two wheels, each of radius $7$ cm. The centres of the wheels are $30$ cm apart. Find the length of the belt. (Take $\pi = \frac{22}{7}$.)",
  "$104$ cm", ["$74$ cm", "$148$ cm", "$60$ cm"], "D", r"""
The belt has two straight parts, each $30$ cm long. It also goes round **half** of each wheel, and the two halves make one whole circle:

- Straight parts: $2 \times 30 = 60$ cm
- Curved parts: $2 \times \dfrac{22}{7} \times 7 = 44$ cm

Total: $60 + 44 = 104$ cm

Option $74$ cm counts only one straight part. Option $148$ cm goes round the whole of **both** wheels. Option $60$ cm leaves out the curved parts.
""", 2 * 30 + 2 * F(1, 2) * 2 * PI * 7, [30 + 44, 60 + 88, 60])

times = F(2) ** 2 * F(1, 2)
say = {F(2): "It is doubled.", F(1): "It stays the same.", F(4): "It becomes 4 times as large.", F(1, 2): "It is halved."}
q("hard", SV, "The radius of a cylinder is doubled, and its height is halved. What happens to its volume?",
  "It is doubled.", ["It stays the same.", "It becomes 4 times as large.", "It is halved."], "A", r"""
The volume is $\pi r^2h$. Put $2r$ in the place of $r$, and $\dfrac{h}{2}$ in the place of $h$:

$\pi \times (2r)^2 \times \dfrac{h}{2} = \pi \times 4r^2 \times \dfrac{h}{2} = 2\pi r^2h$

The volume is **doubled**.

Option "It stays the same." forgets that the radius is squared. Option "It becomes 4 times as large." forgets that the height is halved. Option "It is halved." forgets the change in the radius.
""", say[times], [say[F(2) * F(1, 2)], say[F(4)], say[F(1, 2)]])

q("hard", SV, "A solid metal sphere of radius $3$ cm is melted and made into a solid **cone** with a base radius of $3$ cm. Find the height of the cone.",
  "$12$ cm", ["$4$ cm", "$36$ cm", "$6$ cm"], "B", r"""
Sphere: $\dfrac{4}{3} \times \pi \times 3^3 = 36\pi$ cm³

Cone: $\dfrac{1}{3} \times \pi \times 3^2 \times h = 3\pi h$ cm³

$3\pi h = 36\pi$, so $h = 12$ cm

Option $4$ cm forgets the $\frac{1}{3}$; it is the height of a **cylinder**. Option $36$ cm forgets to divide by $3$. Option $6$ cm is the diameter of the sphere.
""", next(h for h in range(1, 200) if F(9 * h, 3) == F(4 * 27, 3)), [4, 36, 6])

q("hard", LL, r"Two towns are on the equator, $5\,000$ km apart. Find the difference between their local times. (Take the circumference of the Earth as $40\,000$ km.)",
  "$3$ hours", ["$8$ hours", "$1.5$ hours", "$45$ hours"], "C", r"""
The Earth turns through its whole circumference in $24$ hours. $5\,000$ km is

$\dfrac{5\,000}{40\,000} = \dfrac{1}{8}$ of the circumference

$\dfrac{1}{8} \times 24 = 3$ hours

(The same result from angles: $\dfrac{1}{8} \times 360^\circ = 45^\circ$, and $15^\circ$ is $1$ hour.)

Option $8$ hours is $40\,000 \div 5\,000$. Option $1.5$ hours takes a full turn as $12$ hours. Option $45$ hours is the difference in longitude, in degrees.
""", F(5000 * 360, 40000) / 15, [F(40000, 5000), F("1.5"), 45])

s = F(13 + 14 + 15, 2); area = math.isqrt(int(s * (s - 13) * (s - 14) * (s - 15)))
q("hard", PL, "The sides of a triangle are $13$ cm, $14$ cm and $15$ cm, and its area is $84$ cm². Find the **shortest** of its three perpendicular heights.",
  "$11.2$ cm", ["$12$ cm", "$5.6$ cm", "$22.4$ cm"], "D", r"""
$\dfrac{1}{2} \times \text{base} \times \text{height} = 84$, so height $= \dfrac{168}{\text{base}}$

The height is shortest when the base is **longest**:

$168 \div 15 = 11.2$ cm

Option $12$ cm is the height to the $14$ cm side. Option $5.6$ cm forgets the $\frac{1}{2}$: $84 \div 15$. Option $22.4$ cm multiplies by $2$ twice.
""", min(F(2 * area, b) for b in (13, 14, 15)), [F(2 * area, 14), F(area, 15), F(4 * area, 15)])

q("hard", SV, "Three solid metal spheres have radii of $3$ cm, $4$ cm and $5$ cm. They are melted and made into **one** solid sphere. Find its radius.",
  "$6$ cm", ["$12$ cm", "$4$ cm", r"$5\sqrt{2}$ cm"], "A", r"""
The volume doesn't change:

$\dfrac{4}{3}\pi R^3 = \dfrac{4}{3}\pi (3^3 + 4^3 + 5^3)$

$R^3 = 27 + 64 + 125 = 216$

$R = 6$ cm, because $6^3 = 216$

Option $12$ cm adds the radii. Option $4$ cm is the mean of the radii. Option $5\sqrt{2}$ cm adds the **squares** of the radii: $\sqrt{9 + 16 + 25}$.
""", next(r for r in range(1, 50) if r**3 == 3**3 + 4**3 + 5**3), [12, 4, sqrt(9 + 16 + 25)])

q("hard", AR, "Three equal circles of radius $5$ cm lie flat, and each one touches the other two. A string is stretched tightly round all three. Find the length of the string, in terms of $\\pi$.",
  r"$30 + 10\pi$ cm", [r"$30 + 30\pi$ cm", r"$10\pi$ cm", r"$60 + 10\pi$ cm"], "B", r"""
The centres form an equilateral triangle with sides of $5 + 5 = 10$ cm.

- The string has $3$ straight parts, each as long as a side of this triangle: $3 \times 10 = 30$ cm
- At each circle the string turns through $120^\circ$, which is $\dfrac{1}{3}$ of a circle. The three arcs make one whole circle: $2 \times \pi \times 5 = 10\pi$ cm

Total: $30 + 10\pi$ cm

Option $30 + 30\pi$ cm goes round the whole of all three circles. Option $10\pi$ cm leaves out the straight parts. Option $60 + 10\pi$ cm counts each straight part twice.
""", 3 * 10 + 3 * F(120, 360) * 2 * 5 * pi, [30 + 30 * pi, 10 * pi, 60 + 10 * pi])

paper.write(sys.argv[1])
