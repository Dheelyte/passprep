r"""SS3 Gravitation questions (New School Physics, Book 3, Chapter 2, pages 374-382).

Original questions that follow the chapter. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss3-gravitation.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q  # also puts mcq.py on the path
from mcq import Ratio

paper = Paper("Gravitational Field")
calc, idea = paper.calc, paper.idea
N, P, R = "Newton's law of gravitation", "Gravitational potential and escape velocity", "Rockets and satellites"
G = 6.67e-11

# ======================= EASY =======================
calc("easy", N, r"Two loaded lorries, each of mass $1.0 \times 10^4\text{ kg}$, stand with their centres 10 m apart. What is the gravitational force between them? ($G = 6.67 \times 10^{-11}\text{ N m}^2\text{ kg}^{-2}$)",
     r"$6.67 \times 10^{-5}\text{ N}$", [r"$6.67 \times 10^{-4}\text{ N}$", r"$6.67 \times 10^{-9}\text{ N}$", r"$6.67 \times 10^{-3}\text{ N}$"], "A", r"""
$F = \dfrac{Gm_1m_2}{r^2} = \dfrac{6.67 \times 10^{-11} \times 10^4 \times 10^4}{10^2} = 6.67 \times 10^{-5}\text{ N}$

This is far too small to notice.

Option $6.67 \times 10^{-4}\text{ N}$ forgets to square the distance. Option $6.67 \times 10^{-9}\text{ N}$ uses only one of the masses. Option $6.67 \times 10^{-3}\text{ N}$ forgets to divide by the distance.
""", Q(G * 1e8 / 100, "N"), [Q(G * 1e8 / 10, "N"), Q(G * 1e4 / 100, "N"), Q(G * 1e8, "N")])

idea("easy", N, "What kind of force does gravity exert between any two masses?",
     "Always an attraction", ["Always a repulsion", "An attraction or a repulsion", "No force unless they touch"], "B", r"""
Every mass **attracts** every other mass. Gravity never pushes masses apart.

Option Always a repulsion would make a mango fall upwards. Option An attraction or a repulsion is true of electric charges and of magnetic poles, but not of masses. Option No force unless they touch is wrong because the Sun pulls the Earth across empty space.
""", "Book 3, page 375")

calc("easy", N, "The gravitational force between two bodies is 36 N. What is the force when the distance between them is **doubled**?",
     "9 N", ["18 N", "72 N", "144 N"], "C", r"""
$F \propto \dfrac{1}{r^2}$, so twice the distance gives $\dfrac{1}{4}$ of the force:

$\dfrac{36}{4} = 9\text{ N}$

Option 18 N forgets to square the distance. Option 72 N doubles the force and Option 144 N multiplies it by 4, but the force gets **weaker** as the bodies move apart.
""", Q(9, "N"), [Q(18, "N"), Q(72, "N"), Q(144, "N")])

idea("easy", P, "Where is the gravitational potential of the Earth taken to be **zero**?",
     "At infinity", ["At the centre of the Earth", "At the North Pole", "At the surface of the Moon"], "D", r"""
Potential is the work done on each kilogram in bringing it **from infinity**. So the potential at infinity is zero, and it is negative everywhere nearer.

Option At the centre of the Earth is wrong because the potential is lowest there. Option At the North Pole and Option At the surface of the Moon are places inside the Earth's field, so the potential there is negative.
""", "Book 3, page 377")

idea("easy", R, "What is the shape of a planet's path round the Sun?",
     "An ellipse, with the Sun at one focus", ["A circle, with the Sun on its edge", "A parabola, with the Sun at its top", "A straight line through the Sun"], "A", r"""
Kepler's first law: each planet moves in an **ellipse** with the Sun at one focus.

Option A circle, with the Sun on its edge is wrong because the Sun is inside the path. Option A parabola, with the Sun at its top is an open curve, so the planet would never come back. Option A straight line through the Sun would take the planet into the Sun.
""", "Book 3, page 378")

idea("easy", N, "What is the unit of **gravitational field strength**?",
     "N/kg", ["N kg", "kg/N", r"$\text{N m}^2/\text{kg}^2$"], "B", r"""
Field strength is the force on each **unit mass**: $g = \dfrac{F}{m}$. So its unit is **N/kg**, which is the same as $\text{m/s}^2$.

Option N kg multiplies the force by the mass. Option kg/N turns the fraction upside down. Option $\text{N m}^2/\text{kg}^2$ is the unit of the constant $G$, not of $g$.
""", "Book 3, page 376")

idea("easy", R, "What keeps the Moon moving round the Earth instead of flying away in a straight line?",
     "The gravitational pull of the Earth", ["The light from the Sun", "The magnetism of the Earth", "The pull of the air round the Earth"], "C", r"""
The **gravitational pull of the Earth** acts towards the Earth and gives the centripetal force that the Moon needs.

Option The light from the Sun pushes far too weakly to hold the Moon. Option The magnetism of the Earth has almost no effect on the Moon. Option The pull of the air round the Earth is wrong because there is no air near the Moon.
""", "Book 3, page 375")

idea("easy", P, "On which of these does the escape velocity from the Earth **not** depend?",
     "The mass of the rocket", ["The mass of the Earth", "The radius of the Earth", "The constant $G$"], "D", r"""
$v = \sqrt{\dfrac{2GM}{R}}$, where $M$ and $R$ belong to the Earth. The mass of the rocket **cancels out**.

Option The mass of the Earth, Option The radius of the Earth and Option The constant $G$ are all in the formula.
""", "Book 3, page 380")

# ======================= MEDIUM =======================
calc("medium", N, r"A planet has **twice** the mass and **twice** the radius of the Earth. What is the acceleration due to gravity on its surface? (On the Earth, $g = 10\text{ m/s}^2$)",
     r"$5\text{ m/s}^2$", [r"$10\text{ m/s}^2$", r"$20\text{ m/s}^2$", r"$2.5\text{ m/s}^2$"], "A", r"""
$g = \dfrac{GM}{R^2}$, so $g$ changes by $\dfrac{2}{2^2} = \dfrac{1}{2}$:

$10 \times \dfrac{1}{2} = 5\text{ m/s}^2$

Option $10\text{ m/s}^2$ forgets to square the radius. Option $20\text{ m/s}^2$ counts only the mass. Option $2.5\text{ m/s}^2$ counts only the radius.
""", Q(5, "m/s^2"), [Q(10, "m/s^2"), Q(20, "m/s^2"), Q(2.5, "m/s^2")])

calc("medium", N, r"What is the acceleration due to gravity at a height above the ground **equal to the radius** of the Earth? (On the ground, $g = 10\text{ m/s}^2$)",
     r"$2.5\text{ m/s}^2$", [r"$5.0\text{ m/s}^2$", r"$10.0\text{ m/s}^2$", r"$0.0\text{ m/s}^2$"], "B", r"""
The distance from the **centre** is now $2R$. Since $g \propto \dfrac{1}{r^2}$:

$g = \dfrac{10}{2^2} = 2.5\text{ m/s}^2$

Option $5.0\text{ m/s}^2$ forgets to square the 2. Option $10.0\text{ m/s}^2$ takes $r = R$ and forgets the distance from the ground to the centre. Option $0.0\text{ m/s}^2$ is wrong because gravity gets weaker with height but does not stop.
""", Q(2.5, "m/s^2"), [Q(5, "m/s^2"), Q(10, "m/s^2"), Q(0, "m/s^2")])

calc("medium", P, r"A planet has a mass of $6.0 \times 10^{23}\text{ kg}$ and a radius of $3.0 \times 10^6\text{ m}$. What is the gravitational potential at its surface? ($G = 6.67 \times 10^{-11}\text{ N m}^2\text{ kg}^{-2}$)",
     r"$-1.33 \times 10^{7}\text{ J/kg}$", [r"$1.33 \times 10^{7}\text{ J/kg}$", r"$-4.45\text{ J/kg}$", r"$-4.00 \times 10^{13}\text{ J/kg}$"], "C", r"""
$V = -\dfrac{GM}{r} = -\dfrac{6.67 \times 10^{-11} \times 6.0 \times 10^{23}}{3.0 \times 10^6} = -1.33 \times 10^7\text{ J/kg}$

Option $1.33 \times 10^{7}\text{ J/kg}$ leaves out the **negative** sign. The potential is zero at infinity and lower everywhere nearer. Option $-4.45\text{ J/kg}$ divides by $r^2$, which gives the size of the field strength. Option $-4.00 \times 10^{13}\text{ J/kg}$ forgets to divide by $r$.
""", Q(-G * 6e23 / 3e6, "J/kg"), [Q(G * 6e23 / 3e6, "J/kg"), Q(-G * 6e23 / 9e12, "J/kg"), Q(-G * 6e23, "J/kg")], rounded=True)

calc("medium", P, r"On the surface of a small planet, $g = 5\text{ m/s}^2$. The radius of the planet is $3.6 \times 10^6\text{ m}$. What is the escape velocity?",
     "6.0 km/s", ["4.2 km/s", "8.5 km/s", "3.0 km/s"], "D", r"""
$v = \sqrt{2gR} = \sqrt{2 \times 5 \times 3.6 \times 10^6} = \sqrt{3.6 \times 10^7} = 6000\text{ m/s} = 6.0\text{ km/s}$

Option 4.2 km/s forgets the 2 under the root. This is the speed for an **orbit** near the surface. Option 8.5 km/s uses the diameter instead of the radius. Option 3.0 km/s halves the answer.
""", Q(math.sqrt(2 * 5 * 3.6e6), "m/s"), [Q(math.sqrt(5 * 3.6e6), "m/s"), Q(math.sqrt(4 * 5 * 3.6e6), "m/s"), Q(3, "km/s")], rounded=True)

idea("medium", N, "The mass of the Earth is about 81 times the mass of the Moon. How do the forces that they exert on each other compare?",
     "The two forces are equal", ["The Earth's force is 81 times as large", "The Moon's force is 81 times as large", "The Earth's force is 9 times as large"], "A", r"""
By Newton's third law, the pull of the Earth on the Moon and the pull of the Moon on the Earth are **equal and opposite**. Both are $\dfrac{GMm}{r^2}$.

Option The Earth's force is 81 times as large mixes up the force and the mass. It is the **acceleration** of the Moon that is 81 times as large. Option The Moon's force is 81 times as large has the same fault. Option The Earth's force is 9 times as large takes the square root of 81, but nothing here needs a root.
""", "Book 3, page 375")

calc("medium", N, r"The acceleration due to gravity on a planet is $4.0\text{ m/s}^2$, and its radius is $3.0 \times 10^6\text{ m}$. What is the mass of the planet? ($G = 6.67 \times 10^{-11}\text{ N m}^2\text{ kg}^{-2}$)",
     r"$5.4 \times 10^{23}\text{ kg}$", [r"$1.8 \times 10^{17}\text{ kg}$", r"$1.3 \times 10^{23}\text{ kg}$", r"$2.2 \times 10^{24}\text{ kg}$"], "B", r"""
$g = \dfrac{GM}{R^2}$, so $M = \dfrac{gR^2}{G}$:

$M = \dfrac{4.0 \times (3.0 \times 10^6)^2}{6.67 \times 10^{-11}} = 5.4 \times 10^{23}\text{ kg}$

Option $1.8 \times 10^{17}\text{ kg}$ forgets to square the radius. Option $1.3 \times 10^{23}\text{ kg}$ leaves out $g$. Option $2.2 \times 10^{24}\text{ kg}$ uses the diameter instead of the radius.
""", Q(4 * 9e12 / G, "kg"), [Q(4 * 3e6 / G, "kg"), Q(9e12 / G, "kg"), Q(4 * 36e12 / G, "kg")], rounded=True)

idea("medium", R, "At which point of its orbit does a planet move **fastest**?",
     "Where it is nearest to the Sun", ["Where it is farthest from the Sun", "Halfway between the nearest and farthest points", "Its speed is the same at every point"], "C", r"""
Kepler's second law: the line from the Sun to the planet sweeps out equal areas in equal times. When this line is **short**, the planet must move farther along its path in the same time, so it moves faster.

Option Where it is farthest from the Sun is where the planet is slowest. Option Halfway between the nearest and farthest points is where the speed is in between. Option Its speed is the same at every point is true only for a perfect circle.
""", "Book 3, page 378")

calc("medium", N, r"Two bodies attract each other with a force of $8.0 \times 10^{-9}\text{ N}$. The mass of **one** of them is made 3 times as large, and the distance between them is **halved**. What is the new force?",
     r"$9.6 \times 10^{-8}\text{ N}$", [r"$4.8 \times 10^{-8}\text{ N}$", r"$6.0 \times 10^{-9}\text{ N}$", r"$2.4 \times 10^{-8}\text{ N}$"], "D", r"""
1. Three times the mass makes the force 3 times as large.
2. Half the distance makes the force $2^2 = 4$ times as large.
3. $8.0 \times 10^{-9} \times 3 \times 4 = 9.6 \times 10^{-8}\text{ N}$

Option $4.8 \times 10^{-8}\text{ N}$ forgets to square the change in distance. Option $6.0 \times 10^{-9}\text{ N}$ divides by 4, but the force gets **stronger** when the bodies are nearer. Option $2.4 \times 10^{-8}\text{ N}$ counts only the mass.
""", Q(8e-9 * 12, "N"), [Q(8e-9 * 6, "N"), Q(8e-9 * 3 / 4, "N"), Q(8e-9 * 3, "N")])

calc("medium", R, r"A satellite moves in a circle of radius $1.0 \times 10^7\text{ m}$ round the Earth. What is its speed? (For the Earth, $GM = 4.0 \times 10^{14}\text{ N m}^2\text{ kg}^{-1}$)",
     "6.3 km/s", ["8.9 km/s", "40,000.0 km/s", "4.5 km/s"], "A", r"""
Gravity gives the centripetal force: $\dfrac{GMm}{r^2} = \dfrac{mv^2}{r}$

$v = \sqrt{\dfrac{GM}{r}} = \sqrt{\dfrac{4.0 \times 10^{14}}{1.0 \times 10^7}} = \sqrt{4.0 \times 10^7} = 6.3 \times 10^3\text{ m/s} = 6.3\text{ km/s}$

Option 8.9 km/s uses $\sqrt{\dfrac{2GM}{r}}$, which is the **escape** velocity from there. Option 40,000.0 km/s forgets the square root. Option 4.5 km/s uses the diameter instead of the radius.
""", Q(math.sqrt(4e7), "m/s"), [Q(math.sqrt(8e7), "m/s"), Q(4e7, "m/s"), Q(math.sqrt(2e7), "m/s")], rounded=True)

idea("medium", P, "Why does the Moon have almost **no atmosphere**?",
     "Its escape velocity is small, so gas molecules can leave it", ["It has no gravity to hold any gas", "The Earth has pulled all the gas to itself", "The gas has all frozen on the side facing the Sun"], "B", r"""
On the Moon, the escape velocity is only about 2.4 km/s. In sunlight, many gas molecules move **fast enough to escape**, so over a long time the gas has been lost.

Option It has no gravity to hold any gas is wrong because the Moon has gravity, about one-sixth of ours. Option The Earth has pulled all the gas to itself is wrong because, near the Moon, the Moon's own pull is much stronger. Option The gas has all frozen on the side facing the Sun is wrong because that side is very hot.
""", "applies escape velocity, Book 3, page 380")

calc("medium", P, r"A satellite of mass 500 kg is moved from a point where the gravitational potential is $-6.0 \times 10^7\text{ J/kg}$ to a point where it is $-2.0 \times 10^7\text{ J/kg}$. How much work is done against gravity?",
     r"$2.0 \times 10^{10}\text{ J}$", [r"$4.0 \times 10^{10}\text{ J}$", r"$4.0 \times 10^{7}\text{ J}$", r"$1.0 \times 10^{10}\text{ J}$"], "C", r"""
1. Rise in potential: $-2.0 \times 10^7 - (-6.0 \times 10^7) = 4.0 \times 10^7\text{ J/kg}$
2. Work: $500 \times 4.0 \times 10^7 = 2.0 \times 10^{10}\text{ J}$

Option $4.0 \times 10^{10}\text{ J}$ adds the two potentials. Option $4.0 \times 10^{7}\text{ J}$ is the work for only 1 kg. Option $1.0 \times 10^{10}\text{ J}$ uses only the second potential.
""", Q(500 * 4e7, "J"), [Q(500 * 8e7, "J"), Q(4e7, "J"), Q(500 * 2e7, "J")])

# ======================= HARD =======================
calc("hard", N, r"The centres of the Earth and the Moon are $3.80 \times 10^5\text{ km}$ apart. The Earth has 81 times the mass of the Moon. How far from the centre of the **Earth** do their pulls on a spacecraft cancel?",
     r"$3.42 \times 10^5\text{ km}$", [r"$0.38 \times 10^5\text{ km}$", r"$3.75 \times 10^5\text{ km}$", r"$1.90 \times 10^5\text{ km}$"], "D", r"""
Let the distances be $x$ from the Earth and $y$ from the Moon:

$\dfrac{81}{x^2} = \dfrac{1}{y^2}$, so $x = 9y$

Then $x$ is $\dfrac{9}{10}$ of the whole distance:

$x = 0.9 \times 3.80 \times 10^5 = 3.42 \times 10^5\text{ km}$

Option $0.38 \times 10^5\text{ km}$ is the distance from the **Moon**. Option $3.75 \times 10^5\text{ km}$ takes $\dfrac{81}{82}$ of the distance, without the square root. Option $1.90 \times 10^5\text{ km}$ is halfway, where the pull of the Earth is much stronger.
""", Q(3.42e5, "km"), [Q(.38e5, "km"), Q(3.8e5 * 81 / 82, "km"), Q(1.9e5, "km")], rounded=True)

calc("hard", R, "A planet is 4 times as far from the Sun as the Earth is. How many Earth years does it take to go once round the Sun?",
     "8 years", ["4 years", "16 years", "64 years"], "A", r"""
Kepler's third law: $T^2 \propto r^3$

$T^2 = 4^3 = 64$, so $T = \sqrt{64} = 8\text{ years}$

Option 4 years takes the time as proportional to the distance. Option 16 years squares the 4. Option 64 years forgets the square root.
""", Q(8, "years"), [Q(4, "years"), Q(16, "years"), Q(64, "years")])

calc("hard", P, "The escape velocity from the Earth is 11 km/s. A planet has **8 times** the mass of the Earth and **twice** its radius. What is the escape velocity from the planet?",
     "22 km/s", ["44 km/s", "88 km/s", "11 km/s"], "B", r"""
$v = \sqrt{\dfrac{2GM}{R}}$, so $v$ changes by $\sqrt{\dfrac{8}{2}} = \sqrt{4} = 2$:

$2 \times 11 = 22\text{ km/s}$

Option 44 km/s forgets the square root. Option 88 km/s multiplies by 8 and forgets both the radius and the root. Option 11 km/s takes the escape velocity as the same for every planet.
""", Q(22, "km/s"), [Q(44, "km/s"), Q(88, "km/s"), Q(11, "km/s")])

calc("hard", N, "A body weighs 900 N on the ground. At what height above the ground does the Earth pull it with a force of only 400 N? (Radius of the Earth = 6400 km)",
     "3200 km", ["9600 km", "8000 km", "2844 km"], "C", r"""
$F \propto \dfrac{1}{r^2}$, so $\left(\dfrac{r}{6400}\right)^2 = \dfrac{900}{400}$

$\dfrac{r}{6400} = \dfrac{30}{20} = 1.5$, so $r = 9600\text{ km}$ from the **centre**

Height $= 9600 - 6400 = 3200\text{ km}$

Option 9600 km is the distance from the centre. Option 8000 km forgets the square root and takes $r = 2.25 \times 6400$. Option 2844 km takes $\dfrac{4}{9}$ of the radius.
""", Q(3200, "km"), [Q(9600, "km"), Q(1.25 * 6400, "km"), Q(6400 * 4 / 9, "km")], rounded=True)

calc("hard", R, r"A satellite moves at 7.0 km/s in a circle of radius $8.0 \times 10^6\text{ m}$. How long does it take to go round the Earth once? (Take $\pi = 3.14$)",
     "120 minutes", ["60 minutes", "19 minutes", "239 minutes"], "D", r"""
$T = \dfrac{2\pi r}{v} = \dfrac{2 \times 3.14 \times 8.0 \times 10^6}{7000} = 7177\text{ s}$

$\dfrac{7177}{60} = 120\text{ minutes}$

Option 60 minutes covers only half of the circle, $\pi r$. Option 19 minutes divides the radius by the speed. Option 239 minutes uses the diameter as the radius.
""", Q(2 * 3.14 * 8e6 / 7000, "s"), [Q(3.14 * 8e6 / 7000, "s"), Q(8e6 / 7000, "s"), Q(4 * 3.14 * 8e6 / 7000, "s")], rounded=True)

calc("hard", P, r"A body is fired straight up from the ground. It rises to a height **equal to the radius** of the Earth and then falls back. At what speed was it fired? Ignore the air. ($g = 10\text{ m/s}^2$ on the ground, radius of the Earth $= 6.4 \times 10^6\text{ m}$)",
     "8.0 km/s", ["11.3 km/s", "5.7 km/s", "16.0 km/s"], "A", r"""
1. Rise in potential from $r = R$ to $r = 2R$: $\dfrac{GM}{R} - \dfrac{GM}{2R} = \dfrac{GM}{2R}$
2. Since $GM = gR^2$, this is $\dfrac{gR}{2}$
3. $\dfrac{1}{2}v^2 = \dfrac{gR}{2}$, so $v = \sqrt{gR} = \sqrt{10 \times 6.4 \times 10^6} = 8.0 \times 10^3\text{ m/s} = 8.0\text{ km/s}$

Option 11.3 km/s uses $v = \sqrt{2gh}$, but $g$ gets **smaller** with height, so this is right only for small heights. Option 5.7 km/s forgets the $\dfrac{1}{2}$ in the kinetic energy. Option 16.0 km/s doubles the answer.
""", Q(math.sqrt(6.4e7), "m/s"), [Q(math.sqrt(12.8e7), "m/s"), Q(math.sqrt(3.2e7), "m/s"), Q(16, "km/s")], rounded=True)

idea("hard", R, "Astronauts float about inside a spacecraft that is in orbit 400 km above the Earth. Why?",
     "They and the spacecraft fall towards the Earth with the same acceleration", ["There is no gravity at that height", "There is no air inside the spacecraft", "The pull of the Moon cancels the pull of the Earth there"], "B", r"""
At 400 km, gravity is still about 90% as strong as on the ground. The astronauts and the spacecraft **fall together**, so the floor does not press on their feet, and they feel weightless. Their sideways speed keeps them from getting nearer to the ground.

Option There is no gravity at that height is wrong because gravity keeps the spacecraft in its orbit. Option There is no air inside the spacecraft is wrong because the astronauts breathe air, and air does not hold people down. Option The pull of the Moon cancels the pull of the Earth there is wrong because that point is much nearer to the Moon.
""", "weightlessness, JAMB syllabus item 4 (vii); Book 3, pages 379-380")

paper.write(sys.argv[1])
