"""SS1 Mensuration (2) questions (New General Mathematics SS1, Chapter 15: Solid shapes).

Original questions that follow the chapter: surface areas and volumes of cubes, cuboids, prisms,
cylinders, pyramids and cones; a sector bent into a cone; composite solids; hollow shapes; and
frustums. Solids are described in words, because the app shows no diagrams.
None copy the book's examples or exercises, and none repeat the seed questions.

Checks: see mcq.py. pi is 22/7 (exact fractions) or left as pi, as each question says.
Usage: python3 ss1-solid-shapes.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from mcq import Paper

paper = Paper("Mathematics", "Mensuration")
def q(diff, *rest, **kw): paper.q(diff, "Surface areas and volumes of solids", *rest, **kw)
P7, pi = F(22, 7), math.pi
TAKE = r" (Take $\pi = \frac{22}{7}$.)"
cone = lambda r, h: F(1, 3) * r * r * h     # volume without pi
cyl = lambda r, h: F(r) * r * h             # volume without pi

# ======================= EASY =======================
q("easy", "Find the total surface area of a cube of edge 5 cm.",
  "$150$ cm²", ["$125$ cm²", "$25$ cm²", "$100$ cm²"], "A", r"""
A cube has $6$ equal square faces, each of area $5 \times 5 = 25$ cm².

Total surface area $= 6 \times 25 = 150$ cm²

Option $125$ is the **volume**, $5^3$, in cm³. Option $25$ cm² is one face only. Option $100$ cm² counts the four side faces and leaves out the top and bottom.
""", 6 * 25, [5 ** 3, 25, 4 * 25])

q("easy", "A box is a cuboid 9 cm long, 6 cm wide and 4 cm high. Find its volume.",
  "$216$ cm³", ["$228$ cm³", "$19$ cm³", "$114$ cm³"], "B", r"""
Volume of a cuboid $=$ length $\times$ breadth $\times$ height

$V = 9 \times 6 \times 4 = 216$ cm³

Option $228$ is the total surface area, $2(54 + 36 + 24)$, in cm². Option $19$ adds the three lengths. Option $114$ adds the areas of three different faces, $54 + 36 + 24$.
""", 9 * 6 * 4, [2 * (54 + 36 + 24), 9 + 6 + 4, 54 + 36 + 24])

q("easy", "Find the volume of a cylinder of base radius 7 cm and height 10 cm." + TAKE,
  "1,540 cm³", ["440 cm³", "220 cm³", "6,160 cm³"], "C", r"""
Volume of a cylinder $= \pi r^2 h$

$V = \dfrac{22}{7} \times 7 \times 7 \times 10 = 154 \times 10 = 1\,540$ cm³

Option 440 is the curved surface area, $2\pi r h$, in cm². Option 220 uses $\pi r h$ and forgets to square the radius. Option 6,160 uses the diameter ($14$ cm) in place of the radius.
""", P7 * cyl(7, 10), [2 * P7 * 70, P7 * 70, P7 * cyl(14, 10)])

q("easy", "The cross-section of a prism is a right-angled triangle. The two sides that meet at the right angle are 6 cm and 9 cm. The prism is 10 cm long. Find its volume.",
  "$270$ cm³", ["$540$ cm³", "$27$ cm³", "$25$ cm³"], "D", r"""
Volume of a prism $=$ area of cross-section $\times$ length

Area of the triangle $= \frac{1}{2} \times 6 \times 9 = 27$ cm²

$V = 27 \times 10 = 270$ cm³

Option $540$ cm³ forgets the $\frac{1}{2}$ in the area of the triangle. Option $27$ is only the area of the cross-section. Option $25$ adds the three lengths.
""", F(1, 2) * 6 * 9 * 10, [6 * 9 * 10, F(1, 2) * 6 * 9, 6 + 9 + 10])

q("easy", "A pyramid has a square base of side 9 cm and a vertical height of 10 cm. Find its volume.",
  "$270$ cm³", ["$810$ cm³", "$405$ cm³", "$30$ cm³"], "A", r"""
Volume of a pyramid $= \frac{1}{3} \times$ base area $\times$ height

$V = \frac{1}{3} \times 9 \times 9 \times 10 = \frac{1}{3} \times 810 = 270$ cm³

Option $810$ cm³ forgets the $\frac{1}{3}$; that is a cuboid with the same base and height. Option $405$ cm³ uses $\frac{1}{2}$ instead of $\frac{1}{3}$. Option $30$ uses the side of the base, $9$, instead of the base area, $81$.
""", F(1, 3) * 81 * 10, [810, F(1, 2) * 810, F(1, 3) * 9 * 10])

q("easy", "A cone has a base radius of 7 cm and a slant height of 20 cm. Find its curved surface area." + TAKE,
  "$440$ cm²", ["$880$ cm²", "$594$ cm²", "$140$ cm²"], "B", r"""
Curved surface area of a cone $= \pi r l$, where $l$ is the slant height.

$\dfrac{22}{7} \times 7 \times 20 = 22 \times 20 = 440$ cm²

Option $880$ cm² uses $2\pi r l$. Option $594$ cm² adds the circular base, $\pi r^2 = 154$ cm², which gives the **total** surface area. Option $140$ cm² leaves out $\pi$.
""", P7 * 140, [2 * P7 * 140, P7 * 140 + P7 * 49, 140])

q("easy", "A rectangular tank is 60 cm long, 40 cm wide and 35 cm deep. How many litres of water does it hold when full?",
  "$84$ litres", ["$840$ litres", "$8.4$ litres", r"$84\,000$ litres"], "C", r"""
Volume $= 60 \times 40 \times 35 = 84\,000$ cm³

$1$ litre $= 1\,000$ cm³, so the tank holds

$84\,000 \div 1\,000 = 84$ litres

Option $840$ litres divides by $100$. Option $8.4$ litres divides by $10\,000$. Option $84\,000$ is the volume in cm³, not litres.
""", F(60 * 40 * 35, 1000), [F(84000, 100), F(84000, 10000), 60 * 40 * 35])

q("easy", r"Find, in terms of $\pi$, the total surface area of a solid cylinder of radius 5 cm and height 6 cm.",
  r"$110\pi$ cm²", [r"$60\pi$ cm²", r"$85\pi$ cm²", r"$150\pi$ cm²"], "D", r"""
A solid cylinder has a curved surface and **two** circular ends:

- curved surface: $2\pi r h = 2 \times \pi \times 5 \times 6 = 60\pi$
- two ends: $2\pi r^2 = 2 \times \pi \times 25 = 50\pi$

Total $= 60\pi + 50\pi = 110\pi$ cm²

Option $60\pi$ cm² is the curved surface only. Option $85\pi$ cm² includes only one end. Option $150\pi$ is the volume, $\pi r^2 h$.
""", 110 * pi, [2 * pi * 30, 2 * pi * 30 + 25 * pi, pi * 25 * 6])

# ======================= MEDIUM =======================
q("medium", "Find the volume of a cone of base radius 6 cm and vertical height 7 cm." + TAKE,
  "$264$ cm³", ["$792$ cm³", "$396$ cm³", "$132$ cm³"], "A", r"""
Volume of a cone $= \frac{1}{3}\pi r^2 h$

$V = \dfrac{1}{3} \times \dfrac{22}{7} \times 6 \times 6 \times 7 = \dfrac{1}{3} \times 22 \times 36 = 264$ cm³

Option $792$ cm³ forgets the $\frac{1}{3}$; that is the volume of a cylinder. Option $396$ cm³ uses $\frac{1}{2}$ instead of $\frac{1}{3}$. Option $132$ uses $\pi r h$, which does not square the radius.
""", P7 * cone(6, 7), [P7 * cyl(6, 7), P7 * cyl(6, 7) / 2, P7 * 42])

q("medium", r"A cone has a base radius of 9 cm and a vertical height of 12 cm. Find its curved surface area in terms of $\pi$.",
  r"$135\pi$ cm²", [r"$108\pi$ cm²", r"$324\pi$ cm²", r"$216\pi$ cm²"], "B", r"""
The formula $\pi r l$ needs the **slant** height $l$. By Pythagoras:

$l^2 = 9^2 + 12^2 = 81 + 144 = 225$, so $l = 15$ cm

Curved surface area $= \pi \times 9 \times 15 = 135\pi$ cm²

Option $108\pi$ cm² uses the vertical height, $\pi \times 9 \times 12$. Option $324\pi$ is the volume, $\frac{1}{3}\pi r^2 h$. Option $216\pi$ cm² includes the base, $81\pi$, so it is the total surface area.
""", pi * 9 * math.hypot(9, 12), [pi * 108, pi * float(cone(9, 12)), pi * (135 + 81)])

q("medium", r"A metal pipe is 100 cm long. Its external radius is 5 cm and its internal radius is 4 cm. Find the volume of the metal in terms of $\pi$.",
  r"$900\pi$ cm³", [r"$100\pi$ cm³", r"$2500\pi$ cm³", r"$4100\pi$ cm³"], "C", r"""
Volume of metal $=$ outside cylinder $-$ space inside

$\pi \times 5^2 \times 100 - \pi \times 4^2 \times 100 = 2500\pi - 1600\pi = 900\pi$ cm³

Option $100\pi$ cm³ squares the thickness, $(5 - 4)^2$; square each radius first, then subtract. Option $2500\pi$ cm³ is a solid cylinder with no hole. Option $4100\pi$ cm³ adds the two volumes instead of subtracting.
""", pi * (25 - 16) * 100, [pi * 100, pi * 2500, pi * 4100])

q("medium", r"A solid is made of a cylinder of radius 6 cm and height 10 cm, with a cone of the same radius and height 4 cm on top. Find the volume of the solid in terms of $\pi$.",
  r"$408\pi$ cm³", [r"$504\pi$ cm³", r"$360\pi$ cm³", r"$312\pi$ cm³"], "D", r"""
- Cylinder: $\pi \times 6^2 \times 10 = 360\pi$
- Cone: $\frac{1}{3} \times \pi \times 6^2 \times 4 = 48\pi$

Total volume $= 360\pi + 48\pi = 408\pi$ cm³

Option $504\pi$ cm³ treats the whole solid as a cylinder $14$ cm high. Option $360\pi$ cm³ leaves out the cone. Option $312\pi$ cm³ subtracts the cone, as if it had been cut out.
""", pi * float(cyl(6, 10) + cone(6, 4)), [pi * 36 * 14, pi * 360, pi * (360 - 48)])

q("medium", "An open wooden box (no lid) has external measurements 30 cm long, 20 cm wide and 11 cm deep. The wood is 1 cm thick. Find the volume of the wood.",
  "1,560 cm³", ["2,064 cm³", "1,090 cm³", "5,040 cm³"], "A", r"""
The wood takes $1$ cm off **both** ends of the length and the width, but only the bottom of the depth, because there is no lid.

Inside: $28$ cm by $18$ cm by $10$ cm

- External volume: $30 \times 20 \times 11 = 6\,600$ cm³
- Internal volume: $28 \times 18 \times 10 = 5\,040$ cm³

Wood $= 6\,600 - 5\,040 = 1\,560$ cm³

Option 2,064 takes $2$ cm off the depth, as if the box had a lid. Option 1,090 takes only $1$ cm off the length and the width. Option 5,040 is the space inside the box.
""", 6600 - 28 * 18 * 10, [6600 - 28 * 18 * 9, 6600 - 29 * 19 * 10, 28 * 18 * 10])

q("medium", "A solid metal cube of edge 12 cm is melted down and made into small cubes of edge 3 cm. How many small cubes are made, if no metal is lost?",
  "$64$", ["$4$", "$16$", "$576$"], "B", r"""
The volume of metal stays the same:

- Large cube: $12^3 = 1\,728$ cm³
- Small cube: $3^3 = 27$ cm³

Number of small cubes $= 1\,728 \div 27 = 64$

**Check:** $4$ small cubes fit along each edge, and $4 \times 4 \times 4 = 64$ ✓

Option $4$ compares the edges only. Option $16$ compares the areas of the faces. Option $576$ divides the volume by the edge, $3$, instead of by the volume of a small cube.
""", F(12 ** 3, 3 ** 3), [F(12, 3), F(12 ** 2, 3 ** 2), F(12 ** 3, 3)])

q("medium", "A pyramid has a square base of side 6 cm and a volume of 96 cm³. Find its height.",
  "$8$ cm", [r"$\frac{8}{3}$ cm", "$48$ cm", r"$\frac{16}{3}$ cm"], "C", r"""
$V = \frac{1}{3} \times$ base area $\times h$

$96 = \frac{1}{3} \times 36 \times h = 12h$

$h = 8$ cm

**Check:** $\frac{1}{3} \times 36 \times 8 = 96$ ✓

Option $\frac{8}{3}$ cm forgets the $\frac{1}{3}$: $96 \div 36$. Option $48$ cm uses the side $6$ instead of the base area $36$. Option $\frac{16}{3}$ cm uses $\frac{1}{2}$ instead of $\frac{1}{3}$.
""", F(3 * 96, 36), [F(96, 36), F(3 * 96, 6), F(2 * 96, 36)])

q("medium", "6.16 litres of oil are poured into an empty cylindrical tin of radius 14 cm. How deep is the oil?" + TAKE,
  "$10$ cm", ["$70$ cm", "$2.5$ cm", "$100$ cm"], "D", r"""
Change litres to cm³: $6.16 \times 1\,000 = 6\,160$ cm³

Base area $= \dfrac{22}{7} \times 14 \times 14 = 616$ cm²

Depth $=$ volume $\div$ base area $= 6\,160 \div 616 = 10$ cm

Option $70$ cm divides by the circumference ($88$ cm) instead of the base area. Option $2.5$ cm uses $28$ cm, the diameter, as the radius. Option $100$ cm changes $6.16$ litres to $61\,600$ cm³.
""", 6160 / (P7 * 196), [6160 / (2 * P7 * 14), 6160 / (P7 * 784), 61600 / (P7 * 196)])

q("medium", "A solid metal block is a cuboid 10 cm by 5 cm by 4 cm. The density of the metal is 8 g/cm³. Find the mass of the block in kilograms.",
  "$1.6$ kg", ["$0.025$ kg", "$0.2$ kg", "$16$ kg"], "A", r"""
Volume $= 10 \times 5 \times 4 = 200$ cm³

Each cm³ has a mass of $8$ g, so mass $= 200 \times 8 = 1\,600$ g

$1\,600 \div 1\,000 = 1.6$ kg

Option $0.025$ kg divides the volume by the density. Option $0.2$ kg uses only the volume, as if the density were $1$ g/cm³. Option $16$ kg divides by $100$ to change grams to kilograms.
""", F(200 * 8, 1000), [F(200, 8) / 1000, F(200, 1000), F(1600, 100)])

q("medium", "The cross-section of a concrete beam is a trapezium. Its parallel sides are 5 cm and 9 cm, and they are 4 cm apart. The beam is 20 cm long. Find its volume.",
  "$560$ cm³", ["1,120 cm³", "$28$ cm³", "3,600 cm³"], "B", r"""
The beam is a prism, so volume $=$ area of cross-section $\times$ length.

Area of the trapezium $= \frac{1}{2}(5 + 9) \times 4 = 28$ cm²

Volume $= 28 \times 20 = 560$ cm³

Option 1,120 cm³ forgets the $\frac{1}{2}$. Option $28$ is only the area of the cross-section. Option 3,600 cm³ multiplies all four lengths together.
""", F(1, 2) * 14 * 4 * 20, [14 * 4 * 20, F(1, 2) * 14 * 4, 5 * 9 * 4 * 20])

q("medium", r"A sector of a circle has a radius of 12 cm and an angle of $150^\circ$. It is bent to form a cone. Find the radius of the base of the cone.",
  "$5$ cm", ["$12$ cm", "$10$ cm", "$7$ cm"], "C", r"""
The **arc** of the sector becomes the circumference of the base:

$2\pi r = \dfrac{150}{360} \times 2\pi \times 12$

$r = \dfrac{150}{360} \times 12 = 5$ cm

Option $12$ cm is the radius of the sector, which becomes the **slant height** of the cone. Option $10$ cm is the diameter of the base. Option $7$ cm uses the angle that is left over, $360^\circ - 150^\circ = 210^\circ$.
""", F(150, 360) * 12, [12, 2 * F(150, 360) * 12, F(210, 360) * 12])

# ======================= HARD =======================
big = F(6 * 8, 8 - 4)   # height of the full pyramid, from x/4 = (x+6)/8
frus = F(1, 3) * 64 * big - F(1, 3) * 16 * (big - 6)
assert frus == F(6, 3) * (64 + 16 + 32)  # h/3 (A + B + sqrt(AB))
q("hard", "A frustum of a pyramid has a square base of side 8 cm, a square top of side 4 cm, and a height of 6 cm. Find its volume.",
  "$224$ cm³", ["$256$ cm³", "$240$ cm³", "$128$ cm³"], "D", r"""
Complete the pyramid. Let the small pyramid that was cut off have height $x$ cm. By similar triangles:

$\dfrac{x}{4} = \dfrac{x + 6}{8}$

$8x = 4x + 24$, so $x = 6$

The full pyramid is $12$ cm high.

- Full pyramid: $\frac{1}{3} \times 8^2 \times 12 = 256$ cm³
- Small pyramid: $\frac{1}{3} \times 4^2 \times 6 = 32$ cm³

Frustum $= 256 - 32 = 224$ cm³

Option $256$ cm³ is the full pyramid. Option $240$ cm³ uses the average of the two square areas, $\frac{64 + 16}{2} \times 6$. Option $128$ cm³ is a pyramid on the base with height $6$ cm.
""", frus, [F(1, 3) * 64 * big, F(64 + 16, 2) * 6, F(1, 3) * 64 * 6])

H = F(8 * 6, 6 - 3)
buck = cone(6, H) - cone(3, H - 8)
assert buck == F(8, 3) * (36 + 9 + 18)
q("hard", r"A bucket is 8 cm deep. Its circular top has a radius of 6 cm and its circular bottom has a radius of 3 cm. Find its volume in terms of $\pi$.",
  r"$168\pi$ cm³", [r"$192\pi$ cm³", r"$180\pi$ cm³", r"$162\pi$ cm³"], "A", r"""
The bucket is a frustum of a cone. Add a small cone of height $x$ cm and radius $3$ cm below it to complete the cone:

$\dfrac{x}{3} = \dfrac{x + 8}{6}$

$6x = 3x + 24$, so $x = 8$, and the full cone is $16$ cm high.

- Full cone: $\frac{1}{3} \times \pi \times 6^2 \times 16 = 192\pi$
- Small cone: $\frac{1}{3} \times \pi \times 3^2 \times 8 = 24\pi$

Bucket $= 192\pi - 24\pi = 168\pi$ cm³

Option $192\pi$ cm³ is the full cone. Option $180\pi$ cm³ uses the average of the two circular areas. Option $162\pi$ cm³ treats the bucket as a cylinder with the average radius, $4.5$ cm.
""", pi * float(buck), [pi * float(cone(6, H)), pi * F(36 + 9, 2) * 8, pi * 4.5 ** 2 * 8])

q("hard", "A cone is cut by a plane parallel to its base, half-way up its height. The small cone at the top is removed. What fraction of the volume of the original cone is left?",
  r"$\frac{7}{8}$", [r"$\frac{1}{8}$", r"$\frac{1}{2}$", r"$\frac{3}{4}$"], "B", r"""
The small cone has half the height, and by similar triangles it also has half the radius.

Volume of small cone $= \frac{1}{3}\pi \left(\frac{r}{2}\right)^2 \left(\frac{h}{2}\right) = \frac{1}{8} \times \frac{1}{3}\pi r^2 h$

So $\frac{1}{8}$ is removed and $1 - \frac{1}{8} = \frac{7}{8}$ is left.

Option $\frac{1}{8}$ is the part that was **removed**. Option $\frac{1}{2}$ compares the heights only. Option $\frac{3}{4}$ is $1 - \frac{1}{4}$, which halves the radius of the small cone but not its height.
""", 1 - cone(F(1, 2), F(1, 2)) / cone(1, 1), [cone(F(1, 2), F(1, 2)) / cone(1, 1), F(1, 2), 1 - F(1, 4)])

q("hard", "A solid metal cone of base radius 6 cm and height 10 cm is placed in a cylindrical tank of radius 10 cm, and is completely covered by the water in it. No water spills. By how much does the water level rise?",
  "$1.2$ cm", ["$3.6$ cm", "$2$ cm", "$6$ cm"], "C", r"""
The water rises by enough to make room for the volume of the cone.

Volume of cone $= \frac{1}{3} \times \pi \times 6^2 \times 10 = 120\pi$ cm³

If the level rises $x$ cm, the extra volume in the tank is $\pi \times 10^2 \times x = 100\pi x$.

$100\pi x = 120\pi$, so $x = 1.2$ cm

Option $3.6$ cm forgets the $\frac{1}{3}$. Option $2$ cm does not square the radii: $\frac{1}{3} \times 6 \times 10 \div 10$. Option $6$ cm forgets the $\frac{1}{3}$ and does not square the radii.
""", cone(6, 10) / 100, [cyl(6, 10) / 100, F(1, 3) * 60 / 10, F(60, 10)])

q("hard", "A solid prism is 10 cm long. Its ends are right-angled triangles with sides 5 cm, 12 cm and 13 cm. Find the total surface area of the prism.",
  "$360$ cm²", ["$300$ cm²", "$330$ cm²", "$420$ cm²"], "D", r"""
The prism has two triangular ends and three rectangular faces.

- Two ends: $2 \times \frac{1}{2} \times 5 \times 12 = 60$ cm²
- Three rectangles, each $10$ cm long: $(5 + 12 + 13) \times 10 = 300$ cm²

Total $= 60 + 300 = 360$ cm²

Option $300$ cm² leaves out the two ends. Option $330$ cm² includes only one end. Option $420$ cm² forgets the $\frac{1}{2}$ in the area of each triangle.
""", 60 + 300, [30 * 10, 300 + 30, 300 + 2 * 60])

rate = P7 * 2 ** 2 * 35
q("hard", "Water flows at 35 cm per second through a pipe of internal radius 2 cm. How many minutes will it take to fill a 132-litre tank?" + TAKE,
  "$5$ minutes", ["$300$ minutes", "$1.25$ minutes", "$3$ minutes"], "A", r"""
In one second, a cylinder of water $35$ cm long comes out of the pipe:

$\dfrac{22}{7} \times 2^2 \times 35 = 440$ cm³ per second

The tank holds $132 \times 1\,000 = 132\,000$ cm³.

Time $= \dfrac{132\,000}{440} = 300$ seconds $= 5$ minutes

Option $300$ is the time in seconds. Option $1.25$ minutes uses $4$ cm, the diameter, as the radius. Option $3$ minutes takes $100$ seconds as one minute.
""", 132000 / rate / 60, [132000 / rate, 132000 / (P7 * 16 * 35) / 60, 132000 / rate / 100])

r_ = 60 // 10; h_ = math.isqrt(100 - r_ * r_)
assert r_ ** 2 + h_ ** 2 == 100
q("hard", r"A cone has a slant height of 10 cm and a curved surface area of $60\pi$ cm². Find its volume in terms of $\pi$.",
  r"$96\pi$ cm³", [r"$120\pi$ cm³", r"$288\pi$ cm³", r"$160\pi$ cm³"], "B", r"""
**Radius:** $\pi r l = 60\pi$, so $10r = 60$ and $r = 6$ cm

**Height:** $h^2 = 10^2 - 6^2 = 64$, so $h = 8$ cm

**Volume:** $\frac{1}{3}\pi r^2 h = \frac{1}{3} \times \pi \times 36 \times 8 = 96\pi$ cm³

Option $120\pi$ cm³ uses the slant height, $10$ cm, as the height. Option $288\pi$ cm³ forgets the $\frac{1}{3}$. Option $160\pi$ cm³ uses the curved surface area, $60\pi$, in place of the base area, $36\pi$.
""", pi * float(cone(r_, h_)), [pi * float(cone(6, 10)), pi * 288, pi * 60 * 8 / 3])

paper.write(sys.argv[1])
