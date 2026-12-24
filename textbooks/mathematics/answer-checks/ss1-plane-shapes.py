"""SS1 Mensuration (1) questions (New General Mathematics SS1, Chapter 12: Plane shapes).

Original questions that follow the chapter: perimeters and areas of rectangles, squares, triangles
(including 1/2 ab sin C), parallelograms, trapeziums and rhombuses; composite shapes; triangles and
parallelograms between the same parallels; arc length, sector perimeter and area, and segments.
pi is 22/7 unless the question says otherwise. The app shows no diagrams, so shapes are described
in words. None copy the book's examples or exercises, and none repeat the seed questions.

Checks:
- `truth` is worked out from the question's data (exactly with fractions where pi = 22/7), and
  only the keyed option may equal it;
- `wrong` gives the value each distractor's stated mistake produces; each must match its option,
  so the explanations of wrong answers are checked too;
- the "between the same parallels" question is checked with coordinates at many positions of X.
Usage: python3 ss1-plane-shapes.py <out.csv>
"""
import csv, math, os, random, re, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from algebra_check import ev

S, T = "Mathematics", "Mensuration"
AREA, ARC = "Areas of plane figures", "Arcs, sectors and perimeters"
P7 = F(22, 7)
PI_NOTE = r"(Take $\pi = \frac{22}{7}$.)"

def sin(d): return math.sin(math.radians(d))
def cos(d): return math.cos(math.radians(d))

def num(opt):
    """The number an option shows: its $...$ part, with any degree sign dropped (pi is real pi)."""
    part = re.match(r"^(\$[^$]+\$)", opt).group(1).replace("^\\circ", "")
    return ev(part, {"π": math.pi})

def near(opt, x):
    v = num(opt)
    m = re.search(r"\d\.(\d+)", opt)
    if m:
        return round(float(x), len(m.group(1))) == float(v)
    return abs(float(v) - float(x)) <= 1e-9 * max(1, abs(float(x)))

Q = []

def q(diff, sub, stem, answer, distractors, letter, expl, truth, wrong):
    assert len(wrong) == len(distractors) == 3
    opts = list(distractors)
    opts.insert("ABCD".index(letter), answer)
    def check():
        ok = [near(o, truth) for o in opts] == [o == answer for o in opts]
        bad = [d for d, w in zip(distractors, wrong) if not near(d, w)]
        if bad:
            print("   distractor does not match its stated mistake:", bad)
        return ok and not bad
    Q.append((diff, sub, stem, opts, letter, expl.strip(), check, answer))

def arc(r, ang, pi=P7): return F(ang, 360) * 2 * pi * r if pi is P7 else ang / 360 * 2 * pi * r
def sector(r, ang, pi=P7): return F(ang, 360) * pi * r * r if pi is P7 else ang / 360 * pi * r * r

# ======================= EASY =======================
q("easy", AREA, "The parallel sides of a trapezium are 9 cm and 15 cm long, and the distance between them is 6 cm. Find the area of the trapezium.",
  "$72$ cm²", ["$144$ cm²", "$405$ cm²", "$18$ cm²"], "A", r"""
Area of a trapezium $= \frac{1}{2}(a + b)h$, where $a$ and $b$ are the parallel sides and $h$ is the distance between them.

$\text{Area} = \frac{1}{2}(9 + 15) \times 6 = \frac{1}{2} \times 24 \times 6 = 72$ cm²

Option $144$ cm² forgets the $\frac{1}{2}$. Option $405$ cm² multiplies all three lengths: $\frac{1}{2} \times 9 \times 15 \times 6$. Option $18$ cm² subtracts the parallel sides instead of adding them.
""", F(1, 2) * (9 + 15) * 6, [(9 + 15) * 6, F(1, 2) * 9 * 15 * 6, F(1, 2) * (15 - 9) * 6])

q("easy", AREA, "A parallelogram has a base of 12 cm and slanting sides of 7 cm. The perpendicular height from the base to the opposite side is 5 cm. Find its area.",
  "$60$ cm²", ["$84$ cm²", "$30$ cm²", "$38$ cm²"], "B", r"""
Area of a parallelogram $= \text{base} \times \text{perpendicular height}$

$\text{Area} = 12 \times 5 = 60$ cm²

The slanting side ($7$ cm) is not the height; the height is measured at right angles to the base.

Option $84$ cm² multiplies the base by the slanting side. Option $30$ cm² uses the triangle formula, $\frac{1}{2} \times 12 \times 5$. Option $38$ is the perimeter, $2(12 + 7)$, which is a length in cm, not an area.
""", 12 * 5, [12 * 7, F(1, 2) * 12 * 5, 2 * (12 + 7)])

q("easy", AREA, "A triangle has a base of 14 cm and a perpendicular height of 9 cm. Find its area.",
  "$63$ cm²", ["$126$ cm²", "$23$ cm²", "$31.5$ cm²"], "C", r"""
Area of a triangle $= \frac{1}{2} \times \text{base} \times \text{height}$

$\text{Area} = \frac{1}{2} \times 14 \times 9 = 7 \times 9 = 63$ cm²

A triangle is half of a rectangle with the same base and height.

Option $126$ cm² forgets the $\frac{1}{2}$. Option $23$ adds the base and height. Option $31.5$ cm² halves twice.
""", F(1, 2) * 14 * 9, [14 * 9, 14 + 9, F(1, 4) * 14 * 9])

q("easy", AREA, "A square has a perimeter of 36 cm. What is its area?",
  "$81$ cm²", ["$9$ cm²", "$324$ cm²", "$1296$ cm²"], "D", r"""
A square has $4$ equal sides, so each side is $36 \div 4 = 9$ cm.

$\text{Area} = 9 \times 9 = 81$ cm²

Option $9$ is the length of a side, not the area. Option $324$ cm² divides the perimeter by $2$ instead of $4$: $18^2$. Option $1296$ cm² squares the perimeter: $36^2$.
""", (F(36, 4)) ** 2, [9, (F(36, 2)) ** 2, 36 ** 2])

q("easy", ARC, "An arc of a circle of radius 14 cm subtends an angle of $45^\\circ$ at the centre. Find the length of the arc. " + PI_NOTE,
  "$11$ cm", ["$5.5$ cm", "$77$ cm", "$88$ cm"], "A", r"""
Arc length $= \dfrac{\theta}{360} \times 2\pi r$

$\text{Arc} = \dfrac{45}{360} \times 2 \times \dfrac{22}{7} \times 14 = \dfrac{1}{8} \times 88 = 11$ cm

$45^\circ$ is $\frac{1}{8}$ of a full turn, so the arc is $\frac{1}{8}$ of the circumference ($88$ cm).

Option $5.5$ cm uses $\pi r$ instead of $2\pi r$. Option $77$ is the **area** of the sector, $\frac{1}{8} \times \pi r^2$. Option $88$ cm is the whole circumference.
""", arc(14, 45), [F(45, 360) * P7 * 14, sector(14, 45), 2 * P7 * 14])

q("easy", ARC, "Find the circumference of a circle of diameter 21 cm. " + PI_NOTE,
  "$66$ cm", ["$132$ cm", "$346.5$ cm", "$33$ cm"], "B", r"""
Circumference $= \pi d$ (or $2\pi r$)

$C = \dfrac{22}{7} \times 21 = 22 \times 3 = 66$ cm

Option $132$ cm uses $21$ cm as the radius: $2 \times \frac{22}{7} \times 21$. Option $346.5$ is the **area**, $\pi r^2$ with $r = 10.5$. Option $33$ cm is $\pi r$, half the circumference.
""", P7 * 21, [2 * P7 * 21, P7 * F(21, 2) ** 2, P7 * F(21, 2)])

q("easy", ARC, "A sector of a circle of radius 6 m has an angle of $120^\\circ$. Find the area of the sector in terms of $\\pi$.",
  r"$12\pi$ m²", [r"$4\pi$ m²", r"$36\pi$ m²", r"$24\pi$ m²"], "C", r"""
Area of a sector $= \dfrac{\theta}{360} \times \pi r^2$

$\text{Area} = \dfrac{120}{360} \times \pi \times 6^2 = \dfrac{1}{3} \times 36\pi = 12\pi$ m²

Option $4\pi$ uses the arc-length formula, $\frac{1}{3} \times 2\pi r$. Option $36\pi$ m² is the whole circle. Option $24\pi$ m² divides by $180$ instead of $360$.
""", sector(6, 120, math.pi), [arc(6, 120, math.pi), math.pi * 36, 120 / 180 * math.pi * 36])

q("easy", ARC, "Find the perimeter of a semicircle of radius 7 cm, including its straight edge. " + PI_NOTE,
  "$36$ cm", ["$22$ cm", "$44$ cm", "$29$ cm"], "D", r"""
The perimeter is the curved part plus the straight edge (the diameter).

- Curved part: half the circumference $= \pi r = \dfrac{22}{7} \times 7 = 22$ cm
- Straight edge: the diameter $= 2 \times 7 = 14$ cm

$\text{Perimeter} = 22 + 14 = 36$ cm

Option $22$ cm leaves out the straight edge. Option $44$ cm is the whole circumference. Option $29$ cm adds the radius instead of the diameter.
""", P7 * 7 + 14, [P7 * 7, 2 * P7 * 7, P7 * 7 + 7])

# ======================= MEDIUM =======================
q("medium", AREA, "The area of a trapezium is 90 cm². Its parallel sides are 8 cm and 12 cm long. Find the distance between the parallel sides.",
  "$9$ cm", ["$4.5$ cm", "$45$ cm", "$7.5$ cm"], "A", r"""
$\text{Area} = \frac{1}{2}(a + b)h$

$90 = \frac{1}{2}(8 + 12) \times h = 10h$

$h = 9$ cm

**Check:** $\frac{1}{2} \times 20 \times 9 = 90$ ✓

Option $4.5$ cm forgets the $\frac{1}{2}$: $90 \div 20$. Option $45$ cm uses the difference of the parallel sides: $2 \times 90 \div 4$. Option $7.5$ cm divides by the longer side only: $90 \div 12$.
""", F(2 * 90, 8 + 12), [F(90, 8 + 12), F(2 * 90, 12 - 8), F(90, 12)])

q("medium", AREA, "A triangle has the same area as a rectangle measuring 12 cm by 8 cm. The base of the triangle is 16 cm. Find its height.",
  "$12$ cm", ["$6$ cm", "$3$ cm", "$8$ cm"], "B", r"""
Area of the rectangle $= 12 \times 8 = 96$ cm²

For the triangle: $\frac{1}{2} \times 16 \times h = 96$

$8h = 96$, so $h = 12$ cm

Option $6$ cm forgets the $\frac{1}{2}$: $96 \div 16$. Option $3$ cm halves again instead of doubling: $96 \div 16 \div 2$. Option $8$ cm copies the rectangle's width, but the triangle has a different base.
""", F(2 * 12 * 8, 16), [F(12 * 8, 16), F(12 * 8, 16 * 2), 8])

q("medium", AREA, "Two sides of a triangle are 8 cm and 10 cm long, and the angle between them is $30^\\circ$. Find the area of the triangle.",
  "$20$ cm²", ["$40$ cm²", "$80$ cm²", r"$20\sqrt{3}$ cm²"], "C", r"""
When two sides and the angle **between** them are known:

$\text{Area} = \frac{1}{2}ab\sin C$

$\text{Area} = \frac{1}{2} \times 8 \times 10 \times \sin 30^\circ = \frac{1}{2} \times 80 \times \frac{1}{2} = 20$ cm²

(This is $\frac{1}{2} \times \text{base} \times \text{height}$: with base $10$ cm, the height is $8 \sin 30^\circ = 4$ cm.)

Option $40$ cm² forgets the $\frac{1}{2}$. Option $80$ cm² multiplies the two sides only. Option $20\sqrt{3}$ cm² uses $\cos 30^\circ$ instead of $\sin 30^\circ$.
""", F(1, 2) * 8 * 10 * sin(30), [8 * 10 * sin(30), 8 * 10, F(1, 2) * 8 * 10 * cos(30)])

q("medium", AREA, "A parallelogram has sides of 6 cm and 10 cm, and one of its angles is $60^\\circ$. Find its area.",
  r"$30\sqrt{3}$ cm²", ["$60$ cm²", r"$15\sqrt{3}$ cm²", "$30$ cm²"], "D", r"""
Take the $10$ cm side as the base. The perpendicular height is $6 \sin 60^\circ = 6 \times \dfrac{\sqrt{3}}{2} = 3\sqrt{3}$ cm.

$\text{Area} = \text{base} \times \text{height} = 10 \times 3\sqrt{3} = 30\sqrt{3}$ cm² (about $52$ cm²)

This is the same as $ab\sin\theta = 6 \times 10 \times \sin 60^\circ$.

Option $60$ cm² multiplies the sides, as if the parallelogram were a rectangle. Option $15\sqrt{3}$ cm² includes a $\frac{1}{2}$, which belongs to the triangle formula. Option $30$ cm² uses $\cos 60^\circ$.
""", 6 * 10 * sin(60), [6 * 10, F(1, 2) * 6 * 10 * sin(60), 6 * 10 * cos(60)])

q("medium", AREA, "The diagonals of a rhombus are 10 cm and 16 cm long. Find the area of the rhombus.",
  "$80$ cm²", ["$160$ cm²", "$40$ cm²", "$26$ cm²"], "A", r"""
The diagonals of a rhombus cross at right angles and cut the rhombus into four equal right-angled triangles, each with sides $5$ cm and $8$ cm.

$\text{Area} = 4 \times \frac{1}{2} \times 5 \times 8 = 80$ cm²

In general, area of a rhombus $= \frac{1}{2} \times d_1 \times d_2 = \frac{1}{2} \times 10 \times 16 = 80$ cm².

Option $160$ cm² multiplies the diagonals but forgets the $\frac{1}{2}$. Option $40$ cm² multiplies the half-diagonals, $5 \times 8$, which is only two of the four triangles. Option $26$ adds the diagonals.
""", F(1, 2) * 10 * 16, [10 * 16, 5 * 8, 10 + 16])

q("medium", ARC, "Find the perimeter of a sector of a circle of radius 21 cm, if the angle of the sector is $60^\\circ$. " + PI_NOTE,
  "$64$ cm", ["$22$ cm", "$43$ cm", "$231$ cm"], "B", r"""
The perimeter of a sector is the arc **plus two radii**.

Arc $= \dfrac{60}{360} \times 2 \times \dfrac{22}{7} \times 21 = \dfrac{1}{6} \times 132 = 22$ cm

$\text{Perimeter} = 22 + 21 + 21 = 64$ cm

Option $22$ cm is the arc only. Option $43$ cm adds only one radius. Option $231$ is the **area** of the sector, $\frac{1}{6} \times \pi \times 21^2$.
""", arc(21, 60) + 42, [arc(21, 60), arc(21, 60) + 21, sector(21, 60)])

q("medium", ARC, "An arc 33 cm long is part of a circle of radius 21 cm. What angle does the arc subtend at the centre? " + PI_NOTE,
  r"$90^\circ$", [r"$45^\circ$", r"$180^\circ$", r"$270^\circ$"], "C", r"""
$\dfrac{\theta}{360} \times 2\pi r = \text{arc}$

The circumference is $2 \times \dfrac{22}{7} \times 21 = 132$ cm, so

$\dfrac{\theta}{360} \times 132 = 33$

$\theta = \dfrac{33 \times 360}{132} = 90^\circ$

The arc is $\frac{33}{132} = \frac{1}{4}$ of the circle.

Option $45^\circ$ uses $2\pi \times 42$, treating the diameter ($42$ cm) as the radius. Option $180^\circ$ uses $\pi r$ instead of $2\pi r$. Option $270^\circ$ is the angle of the rest of the circle.
""", F(33 * 360) / (2 * P7 * 21), [F(33 * 360) / (2 * P7 * 42), F(33 * 360) / (P7 * 21), 360 - F(33 * 360) / (2 * P7 * 21)])

q("medium", ARC, "An arc of length 44 cm subtends an angle of $120^\\circ$ at the centre of a circle. Find the radius of the circle. " + PI_NOTE,
  "$21$ cm", ["$42$ cm", "$7$ cm", r"$\frac{7}{3}$ cm"], "D", r"""
$\dfrac{120}{360} \times 2\pi r = 44$

$\dfrac{1}{3} \times 2\pi r = 44$, so the whole circumference is $2\pi r = 132$ cm

$r = \dfrac{132}{2 \times \frac{22}{7}} = \dfrac{132 \times 7}{44} = 21$ cm

**Check:** $\frac{1}{3} \times 2 \times \frac{22}{7} \times 21 = \frac{1}{3} \times 132 = 44$ ✓

Option $42$ cm is the diameter. Option $7$ cm ignores the angle, treating $44$ cm as the whole circumference. Option $\frac{7}{3}$ cm divides by $3$ instead of multiplying.
""", 44 * 3 / (2 * P7), [2 * 44 * 3 / (2 * P7), 44 / (2 * P7), F(44, 3) / (2 * P7)])

q("medium", ARC, "Find the area of a sector of angle $72^\\circ$ in a circle of radius 10 cm. (Take $\\pi = 3.14$.)",
  "$62.8$ cm²", ["$12.56$ cm²", "$314$ cm²", "$125.6$ cm²"], "A", r"""
$\text{Area} = \dfrac{72}{360} \times \pi r^2 = \dfrac{1}{5} \times 3.14 \times 100 = \dfrac{314}{5} = 62.8$ cm²

Option $12.56$ uses the arc-length formula, $\frac{1}{5} \times 2\pi r$. Option $314$ cm² is the whole circle. Option $125.6$ cm² uses $2\pi r^2$ instead of $\pi r^2$.
""", sector(10, 72, 3.14), [arc(10, 72, 3.14), 3.14 * 100, 72 / 360 * 2 * 3.14 * 100])

q("medium", ARC, "The circumference of a circle is 88 cm. Find its area. " + PI_NOTE,
  "$616$ cm²", ["$2464$ cm²", "$44$ cm²", "$196$ cm²"], "B", r"""
**Find the radius first:** $2\pi r = 88$

$r = \dfrac{88}{2 \times \frac{22}{7}} = \dfrac{88 \times 7}{44} = 14$ cm

**Then the area:** $\pi r^2 = \dfrac{22}{7} \times 14 \times 14 = 22 \times 28 = 616$ cm²

Option $2464$ cm² uses the diameter ($28$ cm) in place of the radius. Option $44$ is $\pi r$, half the circumference, which is a length. Option $196$ cm² is $r^2$ without the $\pi$.
""", P7 * (88 / (2 * P7)) ** 2, [P7 * 28 ** 2, P7 * 14, 14 ** 2])

q("medium", ARC, "The minute hand of a clock is 21 cm long. How far does its tip travel in 20 minutes? " + PI_NOTE,
  "$44$ cm", ["$132$ cm", "$22$ cm", "$462$ cm"], "C", r"""
In $60$ minutes the tip goes once round a circle of radius $21$ cm. In $20$ minutes it goes $\frac{20}{60} = \frac{1}{3}$ of the way round.

$\text{Distance} = \dfrac{1}{3} \times 2 \times \dfrac{22}{7} \times 21 = \dfrac{1}{3} \times 132 = 44$ cm

The angle turned is $\frac{1}{3} \times 360^\circ = 120^\circ$.

Option $132$ cm is the distance in a full hour. Option $22$ cm uses $\pi r$ instead of $2\pi r$. Option $462$ is the **area** swept out, $\frac{1}{3} \times \pi r^2$.
""", F(20, 60) * 2 * P7 * 21, [2 * P7 * 21, F(20, 60) * P7 * 21, F(20, 60) * P7 * 21 ** 2])

# ======================= HARD =======================
q("hard", AREA, "A rectangular garden measures 20 m by 15 m. A path 2 m wide runs all the way round the garden, just inside its edge. Find the area of the path.",
  "$124$ m²", ["$140$ m²", "$66$ m²", "$176$ m²"], "D", r"""
Subtract the inner rectangle from the whole garden.

The path takes $2$ m off **each** end, so the inner rectangle is $(20 - 4)$ m by $(15 - 4)$ m $= 16$ m by $11$ m.

$\text{Path} = 20 \times 15 - 16 \times 11 = 300 - 176 = 124$ m²

Option $140$ m² multiplies the perimeter ($70$ m) by the width ($2$ m); that counts each of the four $2 \times 2$ corners twice. Option $66$ m² takes off only $2$ m from each length: $300 - 18 \times 13$. Option $176$ m² is the inner rectangle, not the path.
""", 20 * 15 - 16 * 11, [2 * (20 + 15) * 2, 20 * 15 - 18 * 13, 16 * 11])

def between_parallels():
    """Parallelogram PQRS of area 84; for many points X on QR, area(PQX) + area(SRX) = 42."""
    rng = random.Random(12)
    def tri(a, b, c):
        return abs((b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])) / F(2)
    results = set()
    for _ in range(50):
        base, shift = F(rng.randint(3, 20)), F(rng.randint(-10, 10))
        h = F(84) / base
        P, S_ = (F(0), F(0)), (base, F(0))
        Q_, R = (shift, h), (shift + base, h)
        t = F(rng.randint(0, 100), 100)
        X = (Q_[0] + t * (R[0] - Q_[0]), h)
        results.add(tri(P, Q_, X) + tri(S_, R, X))
    assert len(results) == 1
    return results.pop()
q("hard", AREA, "PQRS is a parallelogram with an area of 84 cm². X is any point on the side QR. Find the total area of triangles PQX and SRX.",
  "$42$ cm²", ["$84$ cm²", "$21$ cm²", "$28$ cm²"], "A", r"""
Join P and S to X. Triangle PXS has base PS and its vertex X on QR, which is parallel to PS. So the triangle and the parallelogram are **on the same base and between the same parallels**.

A triangle on the same base and between the same parallels as a parallelogram has **half** its area:

$\text{Area of } \triangle PXS = \frac{1}{2} \times 84 = 42$ cm²

The parallelogram is made of the three triangles PQX, PXS and SRX, so

$\triangle PQX + \triangle SRX = 84 - 42 = 42$ cm²

This is true wherever X is on QR.

Option $84$ cm² is the whole parallelogram. Option $21$ cm² is a quarter of it; it would only be the area of **each** triangle if X were the midpoint. Option $28$ cm² assumes the three triangles are equal.
""", between_parallels(), [84, F(84, 4), F(84, 3)])

q("hard", AREA, "An isosceles triangle has sides of 13 cm, 13 cm and 10 cm. Find its area.",
  "$60$ cm²", ["$65$ cm²", "$120$ cm²", "$78$ cm²"], "B", r"""
The height from the top vertex meets the $10$ cm base at its midpoint, making two right-angled triangles with hypotenuse $13$ cm and base $5$ cm.

$h = \sqrt{13^2 - 5^2} = \sqrt{169 - 25} = \sqrt{144} = 12$ cm

$\text{Area} = \frac{1}{2} \times 10 \times 12 = 60$ cm²

Option $65$ cm² uses the slanting side as the height: $\frac{1}{2} \times 10 \times 13$. Option $120$ cm² forgets the $\frac{1}{2}$. Option $78$ cm² uses $13$ cm as the base: $\frac{1}{2} \times 13 \times 12$.
""", F(1, 2) * 10 * math.isqrt(13 ** 2 - 5 ** 2), [F(1, 2) * 10 * 13, 10 * 12, F(1, 2) * 13 * 12])

q("hard", ARC, "A sector of angle $45^\\circ$ is cut out of a circle of radius 14 cm. What is the area of the part of the circle that is left? " + PI_NOTE,
  "$539$ cm²", ["$77$ cm²", "$616$ cm²", "$605$ cm²"], "C", r"""
The angle left is $360^\circ - 45^\circ = 315^\circ$.

$\text{Area left} = \dfrac{315}{360} \times \dfrac{22}{7} \times 14^2 = \dfrac{7}{8} \times 616 = 539$ cm²

**Check:** the sector removed is $\frac{1}{8} \times 616 = 77$ cm², and $616 - 77 = 539$ ✓

Option $77$ cm² is the piece cut out. Option $616$ cm² is the whole circle. Option $605$ cm² subtracts the **arc length** ($11$ cm) instead of the sector's area.
""", sector(14, 315), [sector(14, 45), P7 * 196, P7 * 196 - arc(14, 45)])

q("hard", ARC, "A bicycle wheel has a diameter of 70 cm. How many complete turns does it make in travelling 1.1 km? " + PI_NOTE,
  "$500$", ["$250$", "$1000$", "$5$"], "D", r"""
**One turn** moves the bicycle forward by one circumference:

$C = \pi d = \dfrac{22}{7} \times 70 = 220$ cm

**Change the distance to cm:** $1.1$ km $= 1100$ m $= 110\,000$ cm

$\text{Turns} = \dfrac{110\,000}{220} = 500$

Option $250$ uses $70$ cm as the radius, so each turn is counted as $440$ cm. Option $1000$ uses $\pi r = 110$ cm for one turn. Option $5$ divides $1100$ (in metres) by $220$ (in cm) without changing the units.
""", F(110000) / (P7 * 70), [F(110000) / (2 * P7 * 70), F(110000) / (P7 * 35), F(1100) / (P7 * 70)])

q("hard", ARC, "A sector of a circle of radius 14 cm has an angle of $90^\\circ$. The chord joins the two ends of its arc. Find the area of the minor segment cut off by the chord. " + PI_NOTE,
  "$56$ cm²", ["$154$ cm²", "$98$ cm²", "$252$ cm²"], "A", r"""
**Segment = sector − triangle.**

- Sector: $\dfrac{90}{360} \times \dfrac{22}{7} \times 14^2 = \dfrac{1}{4} \times 616 = 154$ cm²
- Triangle: the two radii meet at $90^\circ$, so its area is $\frac{1}{2} \times 14 \times 14 = 98$ cm²

$\text{Segment} = 154 - 98 = 56$ cm²

Option $154$ cm² is the whole sector. Option $98$ cm² is the triangle. Option $252$ cm² adds them instead of subtracting.
""", sector(14, 90) - F(1, 2) * 14 * 14, [sector(14, 90), F(1, 2) * 14 * 14, sector(14, 90) + F(1, 2) * 14 * 14])

def angle_from_perimeter():
    arc_len = 25 - 2 * 7
    return F(arc_len * 360) / (2 * P7 * 7)
q("hard", ARC, "The perimeter of a sector of a circle of radius 7 cm is 25 cm. Find the angle of the sector. " + PI_NOTE,
  r"$90^\circ$", [r"$45^\circ$", r"$180^\circ$", r"$270^\circ$"], "B", r"""
The perimeter is the arc plus two radii:

$\text{arc} + 7 + 7 = 25$, so the arc is $11$ cm

The circumference is $2 \times \dfrac{22}{7} \times 7 = 44$ cm:

$\dfrac{\theta}{360} \times 44 = 11$, so $\theta = \dfrac{11 \times 360}{44} = 90^\circ$

**Check:** a quarter circle of radius $7$ cm has arc $11$ cm and perimeter $11 + 14 = 25$ cm ✓

Option $45^\circ$ uses $14$ cm as the radius in the circumference ($88$ cm). Option $180^\circ$ uses $\pi r = 22$ cm in place of $2\pi r$. Option $270^\circ$ is the angle of the rest of the circle.
""", angle_from_perimeter(), [F(11 * 360) / (2 * P7 * 14), F(11 * 360) / (P7 * 7), 360 - angle_from_perimeter()])

# ---------- checks + write ----------
fail = 0
for i, (diff, sub, stem, opts, letter, expl, check, key) in enumerate(Q, 1):
    if not check():
        print(f"Q{i} FAILED check: {stem[:70]}"); fail += 1
    if len(set(opts)) != len(opts):
        print(f"Q{i} duplicate options"); fail += 1
    if opts["ABCD".index(letter)] != key:
        print(f"Q{i} keyed option mismatch"); fail += 1
    if len({round(float(num(o)), 9) for o in opts}) != 4:
        print(f"Q{i} two options show the same value"); fail += 1
if fail:
    sys.exit(1)

out = sys.argv[1]
with open(out, "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["subject","topic","subtopic","difficulty","question","option_a","option_b","option_c","option_d","option_e","correct","explanation","video_url","video_free"])
    for diff, sub, stem, opts, letter, expl, *_ in Q:
        w.writerow([S, T, sub, diff, stem, *opts, "", letter, expl, "", "no"])

from collections import Counter
print(f"{len(Q)} questions written to {out}")
print("difficulty:", dict(Counter(x[0] for x in Q)))
print("subtopics:", dict(Counter(x[1] for x in Q)))
print("answers:", dict(sorted(Counter(x[4] for x in Q).items())))
for x in Q:
    print(f"  {x[4]} {x[7]:<22} {x[2][:62]}")
