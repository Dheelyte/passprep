r"""SS3 Mensuration: length, area and volume questions (New General Mathematics SS3, Chapter 4).

Original questions that follow the chapter: sectors and segments, the sphere, adding and subtracting
areas and volumes, change of shape, and similar shapes.
None copy the book's examples or exercises, and none repeat the SS1 and SS2 questions.

Checks: see mcq.py.
Usage: python3 ss3-length-area-volume.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from math import pi, sqrt
from mcq import Paper, Ratio

paper = Paper("Mathematics", "Mensuration")
q = paper.q
AR, PL, VO = "Arcs, sectors and perimeters", "Areas of plane figures", "Surface areas and volumes of solids"
T = F(22, 7)
def ball(r): return F(4, 3) * F(r) ** 3  # volume of a sphere, as a multiple of pi
# The sphere's volume, checked by adding thin discs
assert abs(sum(1 - ((i + 0.5) / 5000 - 1) ** 2 for i in range(10000)) / 5000 - 4 / 3) < 1e-6

# ======================= EASY =======================
q("easy", VO, r"Find the volume of a sphere of radius $6$ cm, in terms of $\pi$.",
  r"$288\pi$ cm³", [r"$144\pi$ cm³", r"$48\pi$ cm³", r"$864\pi$ cm³"], "A", r"""
$V = \dfrac{4}{3}\pi r^3 = \dfrac{4}{3} \times \pi \times 216 = 288\pi$ cm³

Option $144\pi$ cm³ uses $4\pi r^2$, which gives the surface area. Option $48\pi$ cm³ uses $r^2$ instead of $r^3$. Option $864\pi$ cm³ forgets to divide by $3$.
""", ball(6) * pi, [4 * 36 * pi, 48 * pi, 4 * 216 * pi])

q("easy", VO, r"Find the surface area of a sphere of radius $5$ cm, in terms of $\pi$.",
  r"$100\pi$ cm²", [r"$25\pi$ cm²", r"$20\pi$ cm²", r"$\frac{500}{3}\pi$ cm²"], "B", r"""
$A = 4\pi r^2 = 4 \times \pi \times 25 = 100\pi$ cm²

Option $25\pi$ cm² is the area of one circle, $\pi r^2$. Option $20\pi$ cm² forgets to square the radius. Option $\frac{500}{3}\pi$ cm² uses the formula for the volume, $\frac{4}{3}\pi r^3$.
""", 4 * 25 * pi, [25 * pi, 4 * 5 * pi, ball(5) * pi])

q("easy", VO, r"Find the **total** surface area of a solid hemisphere of radius $4$ cm, in terms of $\pi$.",
  r"$48\pi$ cm²", [r"$32\pi$ cm²", r"$64\pi$ cm²", r"$16\pi$ cm²"], "C", r"""
A solid hemisphere has a curved surface and a flat circular face:

- curved surface: $2\pi r^2 = 32\pi$
- flat face: $\pi r^2 = 16\pi$

Total: $48\pi$ cm²

Option $32\pi$ cm² leaves out the flat face. Option $64\pi$ cm² is for a whole sphere. Option $16\pi$ cm² is only the flat face.
""", 4 * 16 * pi / 2 + 16 * pi, [32 * pi, 64 * pi, 16 * pi])

q("easy", PL, "Two similar triangles have corresponding sides of $3$ cm and $5$ cm. What is the ratio of their areas, smaller to larger?",
  "$9 : 25$", ["$3 : 5$", "$27 : 125$", "$25 : 9$"], "D", r"""
For similar shapes, the ratio of the areas is the **square** of the ratio of the sides:

$3^2 : 5^2 = 9 : 25$

Option $3 : 5$ is the ratio of the sides. Option $27 : 125$ uses the cube, which is for volumes. Option $25 : 9$ is larger to smaller.
""", Ratio(9, 25), [Ratio(3, 5), Ratio(27, 125), Ratio(25, 9)])

q("easy", VO, "Two jugs are similar in shape, and their heights are in the ratio $2 : 3$. The smaller jug holds $400$ ml. How much does the larger jug hold?",
  "$1350$ ml", ["$600$ ml", "$900$ ml", "$1200$ ml"], "A", r"""
The ratio of the volumes is the **cube** of the ratio of the heights:

$2^3 : 3^3 = 8 : 27$

Larger jug: $400 \times \dfrac{27}{8} = 1350$ ml

Option $600$ ml uses the ratio of the heights, $\frac{3}{2}$. Option $900$ ml uses the square, $\frac{9}{4}$, which is for areas. Option $1200$ ml multiplies by $3$.
""", 400 * F(27, 8), [400 * F(3, 2), 400 * F(9, 4), 400 * 3])

q("easy", PL, r"A flat metal ring has an outer radius of $10$ cm and an inner radius of $6$ cm. Find the area of the metal, in terms of $\pi$.",
  r"$64\pi$ cm²", [r"$16\pi$ cm²", r"$136\pi$ cm²", r"$4\pi$ cm²"], "B", r"""
Subtract the area of the hole from the area of the large circle:

$\pi \times 10^2 - \pi \times 6^2 = 100\pi - 36\pi = 64\pi$ cm²

Option $16\pi$ cm² subtracts the radii first: $\pi(10 - 6)^2$. Option $136\pi$ cm² adds the two areas. Option $4\pi$ cm² subtracts the radii and doesn't square.
""", (100 - 36) * pi, [16 * pi, 136 * pi, 4 * pi])

q("easy", VO, "A block of wax $12$ cm long, $6$ cm wide and $3$ cm high is melted and made into a cube. Find the length of an edge of the cube.",
  "$6$ cm", ["$7$ cm", "$36$ cm", "$72$ cm"], "C", r"""
The volume doesn't change:

$12 \times 6 \times 3 = 216$ cm³

If the edge of the cube is $x$ cm, then $x^3 = 216$, so $x = 6$.

Option $7$ cm is the average of $12$, $6$ and $3$. Option $36$ cm divides the volume by $6$. Option $72$ cm divides the volume by $3$ instead of finding the cube root.
""", next(x for x in range(1, 99) if x**3 == 12 * 6 * 3), [F(12 + 6 + 3, 3), F(216, 6), F(216, 3)])

q("easy", AR, r"A sector of a circle of radius $9$ cm has an angle of $40^\circ$. Find the area of the sector, in terms of $\pi$.",
  r"$9\pi$ cm²", [r"$2\pi$ cm²", r"$81\pi$ cm²", r"$18\pi$ cm²"], "D", r"""
$\text{Area} = \dfrac{40}{360} \times \pi \times 9^2 = \dfrac{1}{9} \times 81\pi = 9\pi$ cm²

Option $2\pi$ cm² uses $2\pi r$, which gives the length of the arc. Option $81\pi$ cm² is the area of the whole circle. Option $18\pi$ cm² uses $2\pi r^2$ for the circle.
""", F(40, 360) * 81 * pi, [F(40, 360) * 18 * pi, 81 * pi, F(40, 360) * 162 * pi])

# ======================= MEDIUM =======================
q("medium", VO, r"The surface area of a sphere is $324\pi$ cm². Find its volume, in terms of $\pi$.",
  r"$972\pi$ cm³", [r"$2916\pi$ cm³", r"$108\pi$ cm³", r"$486\pi$ cm³"], "A", r"""
First find the radius:

$4\pi r^2 = 324\pi$

$r^2 = 81$, so $r = 9$

$V = \dfrac{4}{3}\pi \times 9^3 = \dfrac{4}{3} \times 729\pi = 972\pi$ cm³

Option $2916\pi$ cm³ forgets to divide by $3$. Option $108\pi$ cm³ uses $r^2$ instead of $r^3$. Option $486\pi$ cm³ is only half of the sphere.
""", ball(next(r for r in range(1, 99) if 4 * r * r == 324)) * pi, [4 * 729 * pi, F(4, 3) * 81 * pi, 486 * pi])

q("medium", VO, r"A solid metal hemisphere has a radius of $3$ cm. The density of the metal is $7$ g/cm³. Find the mass of the hemisphere. (Take $\pi = \frac{22}{7}$.)",
  "$396$ g", ["$792$ g", "$198$ g", "$1188$ g"], "B", r"""
Volume of a hemisphere: $\dfrac{2}{3}\pi r^3 = \dfrac{2}{3} \times \pi \times 27 = 18\pi$ cm³

Mass $=$ density $\times$ volume $= 7 \times 18 \times \dfrac{22}{7} = 396$ g

Option $792$ g uses a whole sphere. Option $198$ g uses $\frac{1}{3}\pi r^3$, which is for a cone. Option $1188$ g forgets to divide by $3$.
""", ball(3) / 2 * T * 7, [ball(3) * T * 7, F(27, 3) * T * 7, 2 * 27 * T * 7])

q("medium", VO, r"A toy is made of a cone fixed on top of a hemisphere. Both have a radius of $3$ cm, and the cone is $5$ cm high. Find the volume of the toy, in terms of $\pi$.",
  r"$33\pi$ cm³", [r"$51\pi$ cm³", r"$63\pi$ cm³", r"$15\pi$ cm³"], "C", r"""
- Cone: $\dfrac{1}{3}\pi r^2 h = \dfrac{1}{3} \times \pi \times 9 \times 5 = 15\pi$
- Hemisphere: $\dfrac{2}{3}\pi r^3 = \dfrac{2}{3} \times \pi \times 27 = 18\pi$

Total: $33\pi$ cm³

Option $51\pi$ cm³ uses a whole sphere, $36\pi$. Option $63\pi$ cm³ forgets the $\frac{1}{3}$ for the cone. Option $15\pi$ cm³ is only the cone.
""", (15 + ball(3) / 2) * pi, [(15 + ball(3)) * pi, (45 + ball(3) / 2) * pi, 15 * pi])

q("medium", VO, "A metal sphere of radius $6$ cm is melted and made into small balls of radius $2$ cm. How many balls are made, if no metal is lost?",
  "$27$", ["$3$", "$9$", "$108$"], "D", r"""
The radius of the large sphere is $3$ times the radius of a small ball. Volumes depend on the **cube** of the radius:

number of balls $= \left(\dfrac{6}{2}\right)^3 = 3^3 = 27$

There is no need to use a value for $\pi$.

Option $3$ divides the radii only. Option $9$ uses the square of $3$. Option $108$ divides $6^3 = 216$ by $2$ instead of by $2^3$.
""", ball(6) / ball(2), [F(6, 2), F(36, 4), F(216, 2)])

q("medium", PL, r"On a map drawn to a scale of $1 : 20\,000$, a lake has an area of $6$ cm². Find the true area of the lake in km².",
  "$0.24$ km²", ["$1.2$ km²", "$2.4$ km²", "$24$ km²"], "A", r"""
$1$ cm on the map stands for $20\,000$ cm $= 200$ m $= 0.2$ km.

So $1$ cm² stands for $0.2 \times 0.2 = 0.04$ km².

True area: $6 \times 0.04 = 0.24$ km²

Option $1.2$ km² multiplies by $0.2$ and forgets to square it. Option $2.4$ km² works out $0.2 \times 0.2$ as $0.4$. Option $24$ km² is the number of **hectares**.
""", 6 * F(20000, 100000) ** 2, [6 * F(1, 5), 6 * F(2, 5), 24])

q("medium", VO, "Two tins of milk are similar in shape. Their heights are $10$ cm and $15$ cm. The smaller tin costs ₦1,600. If the cost depends only on the volume of milk, how much does the larger tin cost?",
  "₦5,400", ["₦2,400", "₦3,600", "₦4,800"], "B", r"""
Ratio of heights: $10 : 15 = 2 : 3$

Ratio of volumes: $2^3 : 3^3 = 8 : 27$

Cost of the larger tin: $1\,600 \times \dfrac{27}{8} = 5\,400$

Option ₦2,400 uses the ratio of the heights. Option ₦3,600 uses the ratio of the areas, $\frac{9}{4}$. Option ₦4,800 multiplies by $3$.
""", 1600 * F(15, 10) ** 3, [1600 * F(3, 2), 1600 * F(9, 4), 1600 * 3])

q("medium", VO, "A cylindrical jar of radius $6$ cm contains some water. A solid metal ball of radius $3$ cm is put into the jar and is completely covered by the water. How far does the water level rise?",
  "$1$ cm", [r"$\frac{1}{3}$ cm", r"$\frac{1}{2}$ cm", "$3$ cm"], "C", r"""
The ball pushes up a cylinder of water with the same volume as the ball. Let the rise be $h$ cm:

$\pi \times 6^2 \times h = \dfrac{4}{3}\pi \times 3^3$

$36h = 36$, so $h = 1$

Option $\frac{1}{3}$ cm uses $3^2$ instead of $3^3$ for the ball. Option $\frac{1}{2}$ cm uses a hemisphere. Option $3$ cm forgets to divide by $3$ in $\frac{4}{3}$.
""", ball(3) / 36, [F(4, 3) * 9 / 36, ball(3) / 2 / 36, F(4 * 27, 36)])

q("medium", AR, r"A chord of a circle of radius $6$ cm subtends an angle of $60^\circ$ at the centre. Find the area of the minor segment, in terms of $\pi$ and $\sqrt{3}$.",
  r"$(6\pi - 9\sqrt{3})$ cm²", [r"$6\pi$ cm²", r"$(6\pi - 18)$ cm²", r"$(6\pi + 9\sqrt{3})$ cm²"], "D", r"""
Segment $=$ sector $-$ triangle

- Sector: $\dfrac{60}{360} \times \pi \times 6^2 = 6\pi$
- Triangle: $\dfrac{1}{2} \times 6 \times 6 \times \sin 60^\circ = 18 \times \dfrac{\sqrt{3}}{2} = 9\sqrt{3}$

Area of segment: $(6\pi - 9\sqrt{3})$ cm²

Option $6\pi$ cm² is the whole sector. Option $(6\pi - 18)$ cm² leaves out $\sin 60^\circ$. Option $(6\pi + 9\sqrt{3})$ cm² adds the triangle instead of subtracting it.
""", F(1, 6) * 36 * pi - 0.5 * 36 * math.sin(math.radians(60)), [6 * pi, 6 * pi - 18, 6 * pi + 9 * sqrt(3)])

q("medium", VO, r"A hemispherical wooden bowl has an external radius of $10$ cm, and the wood is $1$ cm thick. Find the volume of the wood, in terms of $\pi$.",
  r"$\frac{542}{3}\pi$ cm³", [r"$\frac{2}{3}\pi$ cm³", r"$\frac{1084}{3}\pi$ cm³", r"$\frac{38}{3}\pi$ cm³"], "A", r"""
The internal radius is $10 - 1 = 9$ cm. Subtract the inside hemisphere from the outside one:

$\dfrac{2}{3}\pi \times 10^3 - \dfrac{2}{3}\pi \times 9^3 = \dfrac{2}{3}\pi(1000 - 729) = \dfrac{2}{3}\pi \times 271 = \dfrac{542}{3}\pi$ cm³

Option $\frac{2}{3}\pi$ cm³ subtracts the radii first: $\frac{2}{3}\pi(10 - 9)^3$. Option $\frac{1084}{3}\pi$ cm³ uses whole spheres. Option $\frac{38}{3}\pi$ cm³ uses squares, $100 - 81$, instead of cubes.
""", (ball(10) - ball(9)) / 2 * pi, [F(2, 3) * pi, (ball(10) - ball(9)) * pi, F(2, 3) * 19 * pi])

q("medium", VO, "A sphere and a cylinder have the same radius, $6$ cm, and the same volume. Find the height of the cylinder.",
  "$8$ cm", ["$4.5$ cm", "$6$ cm", "$24$ cm"], "B", r"""
$\pi r^2 h = \dfrac{4}{3}\pi r^3$

Divide both sides by $\pi r^2$:

$h = \dfrac{4}{3}r = \dfrac{4}{3} \times 6 = 8$ cm

Option $4.5$ cm uses $\frac{3}{4}$ instead of $\frac{4}{3}$. Option $6$ cm takes the height as equal to the radius. Option $24$ cm forgets to divide by $3$.
""", ball(6) / 36, [F(3, 4) * 6, 6, 4 * 6])

q("medium", AR, "A bridge has an arch in the shape of an arc of a circle. The arch is $24$ m wide at its base, and its highest point is $6$ m above the middle of the base. Find the radius of the circle.",
  "$15$ m", ["$12$ m", "$9$ m", "$18$ m"], "C", r"""
Let the radius be $r$ m. The centre is below the arch, at a distance of $(r - 6)$ m from the middle of the base. Half of the base is $12$ m.

By Pythagoras' theorem:

$r^2 = 12^2 + (r - 6)^2$

$r^2 = 144 + r^2 - 12r + 36$

$12r = 180$, so $r = 15$

Option $12$ m is half of the width. Option $9$ m is the distance from the centre to the base, $15 - 6$. Option $18$ m adds $12$ and $6$.
""", next(r for r in range(6, 99) if r * r == 144 + (r - 6) ** 2), [12, 9, 18])

# ======================= HARD =======================
q("hard", VO, "Two solid statues are similar in shape and made of the same metal. Their masses are $250$ g and $686$ g. The surface area of the smaller statue is $75$ cm². Find the surface area of the larger one.",
  "$147$ cm²", ["$105$ cm²", "$205.8$ cm²", "$99$ cm²"], "D", r"""
The metal is the same, so the volumes are in the ratio of the masses:

$250 : 686 = 125 : 343 = 5^3 : 7^3$

So the lengths are in the ratio $5 : 7$, and the areas are in the ratio $5^2 : 7^2 = 25 : 49$.

Larger surface area: $75 \times \dfrac{49}{25} = 147$ cm²

Option $105$ cm² uses the ratio of the lengths, $\frac{7}{5}$. Option $205.8$ cm² uses the ratio of the masses. Option $99$ cm² adds the difference $49 - 25 = 24$ instead of multiplying.
""", next(75 * F(b, a) ** 2 for a in range(1, 20) for b in range(1, 20) if F(a, b) ** 3 == F(250, 686)), [75 * F(7, 5), 75 * F(686, 250), 75 + 24])

q("hard", VO, "A cylindrical tank of radius $10$ cm contains water to a depth of $6$ cm. A tall solid metal cylinder of radius $5$ cm is stood upright in the tank, on its base, and its top stays above the water. How far does the water level **rise**?",
  "$2$ cm", ["$8$ cm", "$1.5$ cm", "$6$ cm"], "A", r"""
The volume of water doesn't change, but now it fills only the ring around the metal cylinder. Let the new depth be $h$ cm:

$(\pi \times 10^2 - \pi \times 5^2)h = \pi \times 10^2 \times 6$

$75h = 600$, so $h = 8$

Rise: $8 - 6 = 2$ cm

Option $8$ cm is the new depth, not the rise. Option $1.5$ cm uses only the $6$ cm of metal below the **old** water level: $\frac{25 \times 6}{100}$. Option $6$ cm uses radii instead of their squares, which gives a new depth of $\frac{10 \times 6}{10 - 5} = 12$ cm.
""", F(100 * 6, 100 - 25) - 6, [8, F(25 * 6, 100), F(10 * 6, 5) - 6])

q("hard", VO, "A ball just fits inside a closed cylindrical tin, so that it touches the top, the bottom and the curved side. What fraction of the space in the tin is **not** filled by the ball?",
  r"$\frac{1}{3}$", [r"$\frac{2}{3}$", r"$\frac{1}{2}$", r"$\frac{5}{8}$"], "B", r"""
Let the radius of the ball be $r$. Then the tin has radius $r$ and height $2r$.

- Volume of tin: $\pi r^2 \times 2r = 2\pi r^3$
- Volume of ball: $\dfrac{4}{3}\pi r^3$

Fraction filled: $\dfrac{4}{3} \div 2 = \dfrac{2}{3}$

Fraction not filled: $1 - \dfrac{2}{3} = \dfrac{1}{3}$

Option $\frac{2}{3}$ is the fraction that **is** filled. Option $\frac{1}{2}$ uses $\pi r^3$ for the ball. Option $\frac{5}{8}$ uses $\frac{3}{4}\pi r^3$ for the ball.
""", 1 - ball(1) / 2, [ball(1) / 2, 1 - F(1, 2), 1 - F(3, 4) / 2])

q("hard", VO, r"A solid is made of a cylinder with a hemisphere of the same radius on top. The radius is $3$ cm, and the **total** height of the solid is $10$ cm. Find the total surface area of the solid, in terms of $\pi$.",
  r"$69\pi$ cm²", [r"$78\pi$ cm²", r"$87\pi$ cm²", r"$60\pi$ cm²"], "C", r"""
The hemisphere is $3$ cm high, so the cylinder is $10 - 3 = 7$ cm high. Three surfaces can be seen:

- base: $\pi r^2 = 9\pi$
- curved side of the cylinder: $2\pi rh = 2 \times \pi \times 3 \times 7 = 42\pi$
- curved surface of the hemisphere: $2\pi r^2 = 18\pi$

Total: $69\pi$ cm²

Option $78\pi$ cm² also counts the circle where the two parts join, which is hidden. Option $87\pi$ cm² uses $10$ cm for the height of the cylinder. Option $60\pi$ cm² leaves out the base.
""", (9 + 2 * 3 * (10 - 3) + 18) * pi, [(9 + 42 + 18 + 9) * pi, (9 + 60 + 18) * pi, (42 + 18) * pi])

q("hard", VO, "A solid metal sphere of radius $3$ cm is melted and made into a wire with a circular cross-section of **diameter** $2$ mm. Find the length of the wire in metres.",
  "$36$ m", ["$9$ m", "$3.6$ m", "$360$ m"], "D", r"""
Volume of the sphere: $\dfrac{4}{3}\pi \times 3^3 = 36\pi$ cm³

The radius of the wire is $1$ mm $= 0.1$ cm. Let its length be $L$ cm:

$\pi \times (0.1)^2 \times L = 36\pi$

$0.01L = 36$, so $L = 3600$ cm $= 36$ m

Option $9$ m uses the diameter, $0.2$ cm, as the radius. Option $3.6$ m forgets to square the $0.1$. Option $360$ m changes centimetres to metres wrongly; divide by $100$, not $10$.
""", ball(3) / F(1, 100) / 100, [ball(3) / F(4, 100) / 100, ball(3) / F(1, 10) / 100, ball(3) / F(1, 100) / 10])

q("hard", PL, r"A square has sides of $14$ cm. At each of its four corners, a quarter of a circle of radius $7$ cm is drawn inside the square and shaded. Find the area of the square that is **not** shaded. (Take $\pi = \frac{22}{7}$.)",
  "$42$ cm²", ["$154$ cm²", "$157.5$ cm²", "$119$ cm²"], "A", r"""
The four quarter-circles together make one whole circle of radius $7$ cm:

$\dfrac{22}{7} \times 7^2 = 154$ cm²

Area of the square: $14^2 = 196$ cm²

Not shaded: $196 - 154 = 42$ cm²

Option $154$ cm² is the shaded area. Option $157.5$ cm² takes away only one quarter-circle. Option $119$ cm² takes away only two of them.
""", 196 - 4 * T * 49 / 4, [T * 49, 196 - T * 49 / 4, 196 - T * 49 / 2])

q("hard", VO, r"Each edge of a cube is increased by $20\%$. By what percentage does the **volume** of the cube increase?",
  r"$72.8\%$", [r"$60\%$", r"$20\%$", r"$44\%$"], "B", r"""
Each edge is multiplied by $1.2$, so the volume is multiplied by

$1.2^3 = 1.728$

The volume increases by $0.728$ of its first value, which is $72.8\%$.

Option $60\%$ multiplies $20\%$ by $3$. Option $20\%$ is the increase in each edge. Option $44\%$ is the increase in the surface area, $1.2^2 = 1.44$.
""", (F(6, 5) ** 3 - 1) * 100, [60, 20, (F(6, 5) ** 2 - 1) * 100])

paper.write(sys.argv[1])
