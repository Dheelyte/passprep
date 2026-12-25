r"""SS3 Latitude and longitude questions (New General Mathematics SS3, Chapter 7).

Original questions that follow the chapter: great and small circles, positions on the Earth, distances along
meridians, the equator and parallels of latitude, and the Earth's rotation.
None copy the book's examples or exercises, and none repeat earlier questions.

Checks: see mcq.py.
Usage: python3 ss3-latitude-and-longitude.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from math import pi, sqrt
from mcq import Paper

paper = Paper("Mathematics", "Mensuration")
def q(diff, *rest, **kw): paper.q(diff, "Longitude and latitude", *rest, **kw)
C = 40000  # km round a great circle, as given in the questions
def cos(d): return math.cos(math.radians(d))
def sin(d): return math.sin(math.radians(d))
def place(lat, lon): return [cos(lat) * cos(lon), cos(lat) * sin(lon), sin(lat)]  # north and east are positive
def apart(a, b): return math.degrees(math.acos(max(-1, min(1, sum(x * y for x, y in zip(place(*a), place(*b)))))))
def great(a, b): return round(apart(a, b) / 360 * C, 6)  # shortest distance, from coordinates in space
def ns(d): return f"{abs(d):g}°{'N' if d > 0 else 'S'}"
def ew(d): return f"{abs(d):g}°{'E' if d > 0 else 'W'}"
NOTE = "(Take the circumference of the Earth as $40\\,000$ km.)"

# ======================= EASY =======================
q("easy", "Town P is on longitude 20°E, and town Q is on longitude 65°E. What is the difference between their longitudes?",
  r"$45^\circ$", [r"$85^\circ$", r"$20^\circ$", r"$42.5^\circ$"], "A", r"""
Both towns are **east** of the Greenwich Meridian, so subtract:

$65^\circ - 20^\circ = 45^\circ$

Option $85^\circ$ adds the longitudes; do that only when one is east and the other is west. Option $20^\circ$ is the longitude of P. Option $42.5^\circ$ is half-way between the two longitudes.
""", round(apart((0, 20), (0, 65)), 6), [85, 20, 42.5])

q("easy", "What is the difference in longitude between a place on longitude 35°E and a place on longitude 50°W?",
  r"$85^\circ$", [r"$15^\circ$", r"$275^\circ$", r"$95^\circ$"], "B", r"""
The places are on **opposite** sides of the Greenwich Meridian ($0^\circ$), so add:

$35^\circ + 50^\circ = 85^\circ$

Option $15^\circ$ subtracts, which is right only when both are east or both are west. Option $275^\circ$ is the long way round, $360^\circ - 85^\circ$. Option $95^\circ$ is $180^\circ - 85^\circ$.
""", round(apart((0, 35), (0, -50)), 6), [15, 360 - 85, 180 - 85])

q("easy", "The radius of the Earth is $6\\,400$ km. Find the radius of the parallel of latitude 60°N.",
  "$3200$ km", ["$6400$ km", "$5543$ km", "$12800$ km"], "C", r"""
The radius of a parallel of latitude $\theta$ is $r = R\cos\theta$:

$r = 6\,400 \times \cos 60^\circ = 6\,400 \times \dfrac{1}{2} = 3\,200$ km

Option $6400$ km is the radius of the equator. Option $5543$ km uses $\sin 60^\circ$. Option $12800$ km divides by $\cos 60^\circ$ instead of multiplying.
""", 6400 * math.hypot(*place(60, 0)[:2]), [6400, 6400 * sin(60), 6400 / cos(60)], rounded=True)

q("easy", f"Two towns are on the same longitude. Their latitudes are 9°N and 54°N. Find the distance between them along the meridian. {NOTE}",
  "$5000$ km", ["$7000$ km", "$2500$ km", "$6000$ km"], "D", r"""
Both towns are north of the equator, so the angle between them at the centre of the Earth is $54^\circ - 9^\circ = 45^\circ$.

Distance $= \dfrac{45}{360} \times 40\,000 = 5\,000$ km

Option $7000$ km adds the latitudes, which gives $63^\circ$. Option $2500$ km uses only half of the circumference. Option $6000$ km is the distance of the northern town from the equator.
""", great((9, 0), (54, 0)), [F(63, 360) * C, 2500, F(54, 360) * C])

q("easy", "X and Y are at opposite ends of a diameter of the Earth. X is at (35°N, 40°E). What is the position of Y?",
  "(35°S, 140°W)", ["(35°S, 40°W)", "(55°S, 140°W)", "(35°N, 140°W)"], "A", r"""
- **Latitude:** the same number of degrees on the other side of the equator, 35°S.
- **Longitude:** half-way round the Earth, $180^\circ$ from 40°E. Going west, $180^\circ - 40^\circ = 140^\circ$, so 140°W.

Y is at (35°S, 140°W).

Option (35°S, 40°W) only changes east to west, but 40°E and 40°W are just $80^\circ$ apart. Option (55°S, 140°W) uses $90^\circ - 35^\circ$ for the latitude. Option (35°N, 140°W) stays on the same side of the equator.
""", next(f"({ns(a)}, {ew(o)})" for a in range(-90, 91, 5) for o in range(-175, 181, 5) if a and o and abs(a) < 90 and apart((35, 40), (a, o)) > 179.99), ["(35°S, 40°W)", "(55°S, 140°W)", "(35°N, 140°W)"])

q("easy", "Which of these is a **great circle** of the Earth?",
  "The equator", ["Latitude 45°N", "Latitude 60°S", "The Tropic of Cancer"], "B", r"""
A great circle has the same centre and the same radius as the Earth. The equator is the only line of latitude that is a great circle.

All the other lines of latitude are **small circles**: option "Latitude 45°N", option "Latitude 60°S" and option "The Tropic of Cancer" (about 23.5°N). They get smaller towards the poles.
""", "The equator", ["Latitude 45°N", "Latitude 60°S", "The Tropic of Cancer"], hand=True)

q("easy", f"How far is a place on the equator from the North Pole, along a meridian? {NOTE}",
  "$10000$ km", ["$20000$ km", "$40000$ km", "$6400$ km"], "C", r"""
The angle between the equator and the North Pole at the centre of the Earth is $90^\circ$:

$\dfrac{90}{360} \times 40\,000 = 10\,000$ km

Option $20000$ km is the distance from the North Pole to the South Pole. Option $40000$ km is all the way round. Option $6400$ km is the radius of the Earth.
""", great((0, 0), (90, 0)), [great((-90, 0), (90, 0)), C, 6400])

q("easy", f"The Earth turns round once in $24$ hours. Find the speed of a point on the equator, to the nearest km/h. {NOTE}",
  "$1667$ km/h", ["$833$ km/h", "$111$ km/h", "$267$ km/h"], "D", r"""
In $24$ hours a point on the equator travels all the way round, $40\,000$ km:

speed $= \dfrac{40\,000}{24} = 1\,667$ km/h, to the nearest km/h

Option $833$ km/h uses half of the circumference. Option $111$ km/h divides by $360$ instead of $24$. Option $267$ km/h divides the radius, $6\,400$ km, by $24$.
""", F(C, 24), [F(C, 48), F(C, 360), F(6400, 24)], rounded=True)

# ======================= MEDIUM =======================
q("medium", f"Two places on the equator have longitudes 45°E and 9°W. Find the shortest distance between them along the equator. {NOTE}",
  "$6000$ km", ["$4000$ km", "$34000$ km", "$3000$ km"], "A", r"""
One place is east and the other is west, so add the longitudes: $45^\circ + 9^\circ = 54^\circ$

Distance $= \dfrac{54}{360} \times 40\,000 = 6\,000$ km

Option $4000$ km subtracts the longitudes, which gives $36^\circ$. Option $34000$ km goes the long way round. Option $3000$ km uses only half of the circumference.
""", great((0, 45), (0, -9)), [F(36, 360) * C, C - 6000, 3000])

q("medium", f"P and Q are on the equator. Their longitudes are 171°E and 144°W. Find the **shortest** distance between them. {NOTE}",
  "$5000$ km", ["$35000$ km", "$3000$ km", "$2500$ km"], "B", r"""
Adding the longitudes gives $171^\circ + 144^\circ = 315^\circ$. This is more than $180^\circ$, so it is the long way round. The short way is

$360^\circ - 315^\circ = 45^\circ$

Distance $= \dfrac{45}{360} \times 40\,000 = 5\,000$ km

Option $35000$ km goes the long way round. Option $3000$ km subtracts the longitudes, which gives $27^\circ$. Option $2500$ km uses only half of the circumference.
""", great((0, 171), (0, -144)), [C - 5000, F(27, 360) * C, 2500])

q("medium", f"A plane leaves a town on latitude 15°N and flies $5\\,000$ km due north. On what latitude does it land? {NOTE}",
  "60°N", ["30°S", "45°N", "75°N"], "C", r"""
Find the angle for $5\,000$ km:

$\dfrac{5\,000}{40\,000} \times 360^\circ = 45^\circ$

Flying north **increases** a north latitude: $15^\circ + 45^\circ = 60^\circ$, so the plane lands on 60°N.

Option 30°S flies south instead of north. Option 45°N forgets the starting latitude. Option 75°N adds $15^\circ$ twice.
""", ns(next(a for a in range(16, 91) if great((15, 0), (a, 0)) == 5000)), ["30°S", "45°N", "75°N"])

q("medium", f"Two towns are on latitude 60°N. Their longitudes are 45°E and 27°W. Find the distance between them **along the parallel of latitude**. {NOTE}",
  "$4000$ km", ["$8000$ km", "$6928$ km", "$1000$ km"], "D", r"""
- Difference in longitude: $45^\circ + 27^\circ = 72^\circ$
- Length of the parallel: $40\,000 \times \cos 60^\circ = 20\,000$ km

Distance $= \dfrac{72}{360} \times 20\,000 = 4\,000$ km

Option $8000$ km uses the equator and forgets $\cos 60^\circ$. Option $6928$ km uses $\sin 60^\circ$. Option $1000$ km subtracts the longitudes, which gives $18^\circ$.
""", F(72, 360) * C * cos(60), [8000, 8000 * sin(60), F(18, 360) * C * cos(60)], rounded=True)

q("medium", r"Take the radius of the Earth as $6\,400$ km, $\sin 35^\circ = 0.5736$ and $\cos 35^\circ = 0.8192$. Find the radius of the parallel of latitude 35°S, to the nearest km.",
  "$5243$ km", ["$3671$ km", "$7813$ km", "$2240$ km"], "A", r"""
$r = R\cos\theta = 6\,400 \times 0.8192 = 5\,243$ km, to the nearest km

(It makes no difference that the latitude is south.)

Option $3671$ km uses $\sin 35^\circ$. Option $7813$ km divides by $\cos 35^\circ$; a parallel of latitude can't have a larger radius than the Earth. Option $2240$ km takes $35\%$ of $6\,400$.
""", 6400 * 0.8192, [6400 * 0.5736, 6400 / 0.8192, 2240], rounded=True)

q("medium", r"A parallel of latitude in the northern hemisphere has a radius of $5\,120$ km. Take the radius of the Earth as $6\,400$ km and $\sin 36.9^\circ = 0.6$. Find the latitude.",
  "36.9°N", ["53.1°N", "72°N", "80°N"], "B", r"""
$r = R\cos\theta$

$\cos\theta = \dfrac{5\,120}{6\,400} = 0.8$

If $\cos\theta = 0.8$, then $\sin\theta = 0.6$ (from the $3$, $4$, $5$ triangle). So $\theta = 36.9^\circ$, and the latitude is 36.9°N.

Option 53.1°N uses $\sin\theta = 0.8$. Option 72°N takes $0.8$ of $90^\circ$. Option 80°N reads $0.8$ as $80$.
""", ns(round(math.degrees(math.acos(5120 / 6400)), 1)), [ns(round(math.degrees(math.asin(0.8)), 1)), ns(0.8 * 90), "80°N"])

q("medium", f"Find the speed, due to the Earth's rotation, of a point on latitude 60°S, to the nearest km/h. {NOTE}",
  "$833$ km/h", ["$1667$ km/h", "$1443$ km/h", "$417$ km/h"], "C", r"""
In $24$ hours the point goes once round its parallel of latitude:

$40\,000 \times \cos 60^\circ = 20\,000$ km

Speed $= \dfrac{20\,000}{24} = 833$ km/h, to the nearest km/h

Option $1667$ km/h is the speed on the equator. Option $1443$ km/h uses $\sin 60^\circ$. Option $417$ km/h divides by $2$ twice.
""", C * cos(60) / 24, [C / 24, C * sin(60) / 24, C / 96], rounded=True)

q("medium", f"A plane flies due north from latitude 10°S to latitude 35°N in $8$ hours. Find its average speed. {NOTE}",
  "$625$ km/h", ["$347$ km/h", "$313$ km/h", "$5000$ km/h"], "D", r"""
The plane crosses the equator, so add the latitudes: $10^\circ + 35^\circ = 45^\circ$

Distance $= \dfrac{45}{360} \times 40\,000 = 5\,000$ km

Speed $= \dfrac{5\,000}{8} = 625$ km/h

Option $347$ km/h subtracts the latitudes, which gives $25^\circ$. Option $313$ km/h uses only half of the circumference. Option $5000$ km/h is the distance; it hasn't been divided by the time.
""", great((-10, 0), (35, 0)) / 8, [F(25, 360) * C / 8, F(2500, 8), 5000], rounded=True)

q("medium", r"P is at (28°N, 15°E) and Q is at (35°S, 15°E). Find the distance PQ along the meridian. (Take the radius of the Earth as $6\,400$ km and $\pi = \frac{22}{7}$.)",
  "$7040$ km", ["$782$ km", "$3520$ km", "$14080$ km"], "A", r"""
P and Q are on opposite sides of the equator, so the angle at the centre is $28^\circ + 35^\circ = 63^\circ$.

Distance $= \dfrac{63}{360} \times 2 \times \dfrac{22}{7} \times 6\,400 = 7\,040$ km

Option $782$ km subtracts the latitudes, which gives $7^\circ$. Option $3520$ km uses $\pi r$ instead of $2\pi r$. Option $14080$ km uses the diameter instead of the radius.
""", round(apart((28, 15), (-35, 15)), 6) / 360 * 2 * 22 / 7 * 6400, [F(7, 360) * 2 * F(22, 7) * 6400, 3520, 14080], rounded=True)

q("medium", r"A solid ball of radius $13$ cm is cut by a plane that is $5$ cm from its centre. Find the area of the circle that is formed, in terms of $\pi$.",
  r"$144\pi$ cm²", [r"$64\pi$ cm²", r"$194\pi$ cm²", r"$169\pi$ cm²"], "B", r"""
The radius of the ball, the distance to the plane and the radius of the small circle make a right-angled triangle:

$r^2 = 13^2 - 5^2 = 169 - 25 = 144$

Area $= \pi r^2 = 144\pi$ cm²

Option $64\pi$ cm² uses $13 - 5 = 8$ for the radius. Option $194\pi$ cm² adds the squares. Option $169\pi$ cm² is the area of a great circle.
""", (13**2 - 5**2) * pi, [64 * pi, 194 * pi, 169 * pi])

q("medium", f"A ship on the equator, at longitude 25°E, sails $6\\,000$ km due **west** along the equator. What is its new longitude? {NOTE}",
  "29°W", ["79°E", "54°W", "29°E"], "C", r"""
Find the angle for $6\,000$ km:

$\dfrac{6\,000}{40\,000} \times 360^\circ = 54^\circ$

Going west from 25°E, the first $25^\circ$ brings the ship to the Greenwich Meridian. It then goes $54^\circ - 25^\circ = 29^\circ$ further, to 29°W.

Option 79°E sails east instead of west. Option 54°W starts from the Greenwich Meridian. Option 29°E has the right number on the wrong side.
""", ew(25 - F(6000, C) * 360), ["79°E", "54°W", "29°E"])

# ======================= HARD =======================
q("hard", f"A plane leaves the point (60°N, 10°E) and flies $3\\,000$ km due east along the parallel of latitude. What is its new longitude? {NOTE}",
  "64°E", ["37°E", "44°W", "54°E"], "D", r"""
The parallel of latitude 60°N is $40\,000 \times \cos 60^\circ = 20\,000$ km long.

Angle turned: $\dfrac{3\,000}{20\,000} \times 360^\circ = 54^\circ$

Flying east from 10°E: $10^\circ + 54^\circ = 64^\circ$, so 64°E

Option 37°E uses the length of the equator, which gives $27^\circ$. Option 44°W flies west. Option 54°E forgets the starting longitude.
""", ew(10 + round(3000 / (C * cos(60)) * 360, 6)), [ew(10 + F(3000, C) * 360), ew(10 - 54), "54°E"])

q("hard", f"A is at (50°N, 20°E) and B is at (58°N, 160°W). Find the **shortest** distance between A and B on the Earth's surface. {NOTE}",
  "$8000$ km", ["$12000$ km", "$889$ km", "$20000$ km"], "A", r"""
The longitudes differ by $20^\circ + 160^\circ = 180^\circ$, so A and B are on the same great circle through the North Pole. The shortest way is over the Pole:

- A to the Pole: $90^\circ - 50^\circ = 40^\circ$
- the Pole to B: $90^\circ - 58^\circ = 32^\circ$

Total: $72^\circ$

Distance $= \dfrac{72}{360} \times 40\,000 = 8\,000$ km

Option $12000$ km adds the latitudes, $108^\circ$, instead of the angles from the Pole. Option $889$ km subtracts the latitudes, as if both places were on the same side of the Pole. Option $20000$ km is half-way round the Earth.
""", great((50, 20), (58, -160)), [F(108, 360) * C, F(8, 360) * C, 20000], rounded=True)

way = C * cos(60) / 2
q("hard", f"P is at (60°N, 40°E) and Q is at (60°N, 140°W). How much shorter is the great-circle route over the North Pole than the route along the parallel of latitude? Give your answer to the nearest km. {NOTE}",
  "$3333$ km", ["$6667$ km", "$10000$ km", "$13333$ km"], "B", r"""
The longitudes differ by $40^\circ + 140^\circ = 180^\circ$.

- **Along the parallel:** half of $40\,000 \cos 60^\circ = \dfrac{1}{2} \times 20\,000 = 10\,000$ km
- **Over the Pole:** the angle is $30^\circ + 30^\circ = 60^\circ$, so the distance is $\dfrac{60}{360} \times 40\,000 = 6\,667$ km

Difference: $10\,000 - 6\,667 = 3\,333$ km

Option $6667$ km is the great-circle route. Option $10000$ km is the route along the parallel. Option $13333$ km forgets $\cos 60^\circ$: $20\,000 - 6\,667$.
""", way - great((60, 40), (60, -140)), [great((60, 40), (60, -140)), way, 20000 - F(20000, 3)], rounded=True)

q("hard", f"A journey of $1\\,000$ km along a parallel of latitude changes the longitude by $18^\\circ$. Find the latitude, north or south. {NOTE}",
  r"$60^\circ$", [r"$30^\circ$", r"$45^\circ$", r"$18^\circ$"], "C", r"""
On the equator, $18^\circ$ would be $\dfrac{18}{360} \times 40\,000 = 2\,000$ km. On latitude $\theta$ it is $2\,000\cos\theta$:

$2\,000\cos\theta = 1\,000$

$\cos\theta = \dfrac{1}{2}$, so $\theta = 60^\circ$

Option $30^\circ$ uses $\sin\theta = \frac{1}{2}$. Option $45^\circ$ takes half of $90^\circ$, but the length doesn't fall evenly with the latitude. Option $18^\circ$ is the change in longitude.
""", next(d for d in range(1, 90) if abs(F(18, 360) * C * cos(d) - 1000) < 1e-6), [30, 45, 18])

q("hard", "The Earth's rotation carries a point on latitude 45°N at a certain speed. What fraction is this of the speed of a point on the equator?",
  r"$\frac{\sqrt{2}}{2}$", [r"$\frac{1}{2}$", r"$\frac{\sqrt{3}}{2}$", r"$\sqrt{2}$"], "D", r"""
Both points go round once in $24$ hours, so their speeds are in the ratio of the radii of their circles:

$\dfrac{R\cos 45^\circ}{R} = \cos 45^\circ = \dfrac{\sqrt{2}}{2}$

Option $\frac{1}{2}$ is for latitude $60^\circ$ ($45^\circ$ is half of $90^\circ$, but its cosine is not a half). Option $\frac{\sqrt{3}}{2}$ is for latitude $30^\circ$. Option $\sqrt{2}$ is upside down; no point moves faster than the equator.
""", math.hypot(*place(45, 0)[:2]), [cos(60), cos(30), 1 / cos(45)])

q("hard", "Two places on the equator differ in longitude by $60^\\circ$. The radius of the Earth is $6\\,400$ km. Find the length of a **straight** tunnel through the Earth from one place to the other.",
  "$6400$ km", ["$6702$ km", "$3200$ km", "$11085$ km"], "A", r"""
The tunnel is a **chord** of the equator. The two radii are equal and the angle between them is $60^\circ$, so the triangle is equilateral, and the chord is as long as the radius: $6\,400$ km

(Or: chord $= 2R\sin 30^\circ = 2 \times 6\,400 \times \dfrac{1}{2} = 6\,400$ km.)

Option $6702$ km is the distance along the surface, $\frac{60}{360} \times 2\pi R$. Option $3200$ km is only half of the chord. Option $11085$ km uses $2R\sin 60^\circ$.
""", 6400 * math.dist(place(0, 0), place(0, 60)), [2 * pi * 6400 / 6, 3200, 2 * 6400 * sin(60)], rounded=True)

q("hard", r"A planet is a sphere of radius $3\,500$ km. Find the length of its parallel of latitude 60°N. (Take $\pi = \frac{22}{7}$.)",
  "$11000$ km", ["$22000$ km", "$19053$ km", "$5500$ km"], "B", r"""
Radius of the parallel: $r = 3\,500 \times \cos 60^\circ = 1\,750$ km

Length: $2\pi r = 2 \times \dfrac{22}{7} \times 1\,750 = 11\,000$ km

Option $22000$ km is the length of the planet's equator. Option $19053$ km uses $\sin 60^\circ$. Option $5500$ km uses $\pi r$ instead of $2\pi r$.
""", 2 * 22 / 7 * 3500 * cos(60), [22000, 22000 * sin(60), 5500], rounded=True)

paper.write(sys.argv[1])
