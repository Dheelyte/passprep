r"""SS2 Scalars and vectors questions (New School Physics, Book 2, Chapter 1, pages 115-124).

Original questions that follow the chapter. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss2-scalars-and-vectors.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q  # also puts mcq.py on the path
from mcq import Ratio

paper = Paper("Forces and Equilibrium")
calc, idea = paper.calc, paper.idea
S = "Scalars and vectors"
sin, cos, tan = (lambda d: math.sin(math.radians(d))), (lambda d: math.cos(math.radians(d))), (lambda d: math.tan(math.radians(d)))
deg = math.degrees

# ======================= EASY =======================
idea("easy", S, "Which list contains **only** vector quantities?",
     "Force, velocity, displacement", ["Force, speed, displacement", "Mass, weight, velocity", "Energy, momentum, acceleration"], "A", r"""
A vector has both size and direction. **Force, velocity and displacement** all have a direction.

Option Force, speed, displacement contains speed, which is a scalar. Option Mass, weight, velocity contains mass, which is a scalar. Option Energy, momentum, acceleration contains energy, which is a scalar.
""", "Book 2, page 115")

idea("easy", S, "Which of these quantities needs only a size, and no direction, to describe it fully?",
     "Energy", ["Momentum", "Weight", "Acceleration"], "B", r"""
**Energy** is a scalar. A value such as 50 J tells you everything about it.

Option Momentum is in the direction of the velocity, so it is a vector. Option Weight always acts towards the centre of the Earth. Option Acceleration is in the direction of the change in velocity.
""", "Book 2, page 115")

calc("easy", S, "A force of 15 N pulls a trolley to the east. At the same time, a force of 9 N pulls it to the west. What is the size of the resultant force?",
     "6 N", ["24 N", "12 N", "17.5 N"], "C", r"""
The forces are in **opposite** directions, so subtract:

$15 - 9 = 6\text{ N}$, towards the east

Option 24 N adds the forces, which is right only when they act in the same direction. Option 12 N is the average of the two. Option 17.5 N uses Pythagoras' theorem, which is for forces at right angles.
""", Q(15 - 9, "N"), [Q(24, "N"), Q(12, "N"), Q(math.hypot(15, 9), "N")], rounded=True)

calc("easy", S, "Two forces of 9 N and 12 N act on a body at **right angles** to each other. What is the size of their resultant?",
     "15 N", ["21 N", "3 N", "225 N"], "D", r"""
Use Pythagoras' theorem:

$R = \sqrt{9^2 + 12^2} = \sqrt{81 + 144} = \sqrt{225} = 15\text{ N}$

Option 21 N adds the forces as if they were in the same direction. Option 3 N subtracts them as if they were in opposite directions. Option 225 N forgets to take the square root.
""", Q(math.hypot(9, 12), "N"), [Q(21, "N"), Q(3, "N"), Q(225, "N")])

calc("easy", S, "A force is drawn to a scale of 1 cm to 25 N. How long is the line that represents a force of 150 N?",
     "6 cm", ["0.17 cm", "125 cm", "3750 cm"], "A", r"""
Each centimetre stands for 25 N:

$\dfrac{150}{25} = 6\text{ cm}$

Option 0.17 cm divides 25 by 150. Option 125 cm subtracts 25 from 150. Option 3750 cm multiplies them.
""", Q(F(150, 25), "cm"), [Q(F(25, 150), "cm"), Q(125, "cm"), Q(3750, "cm")], rounded=True)

idea("easy", S, "Two forces act at a point. At what angle between them is their resultant **smallest**?",
     r"$180^\circ$", [r"$0^\circ$", r"$45^\circ$", r"$90^\circ$"], "B", r"""
At $180^\circ$ the forces pull in **opposite** directions, so the resultant is only the difference between them.

Option $0^\circ$ gives the **largest** resultant, because the forces pull the same way. Option $45^\circ$ and Option $90^\circ$ give resultants between the largest and the smallest.
""", "Book 2, page 116")

calc("easy", S, r"A rope pulls a box with a force of 40 N at $60^\circ$ to the horizontal. What is the **horizontal** component of the force? ($\cos 60^\circ = 0.5$, $\sin 60^\circ = 0.866$)",
     "20 N", ["34.6 N", "80 N", "40 N"], "C", r"""
The horizontal component uses the cosine of the angle with the horizontal:

$F_x = 40\cos 60^\circ = 40 \times 0.5 = 20\text{ N}$

Option 34.6 N uses the sine, which gives the **vertical** component. Option 80 N divides by 0.5, but a component is never larger than the force. Option 40 N is the whole force.
""", Q(40 * cos(60), "N"), [Q(40 * sin(60), "N"), Q(40 / cos(60), "N"), Q(40, "N")], rounded=True)

idea("easy", S, "What is the **resultant** of several forces acting on a body?",
     "The single force that has the same effect as all of them together", ["The largest of the forces", "The single force that balances all of them", "The total of their sizes, whatever their directions"], "D", r"""
The resultant is **one force that can replace** all the others and have the same effect, in both size and direction.

Option The largest of the forces ignores all the other forces. Option The single force that balances all of them is called the **equilibrant**. It has the same size as the resultant but the opposite direction. Option The total of their sizes, whatever their directions is right only if they all act in the same direction.
""", "Book 2, page 117")

# ======================= MEDIUM =======================
calc("medium", S, r"A tractor pulls a log with a force of 200 N along a chain at $35^\circ$ to the horizontal. What is the **vertical** component of the force, to the nearest newton?",
     "115 N", ["164 N", "140 N", "78 N"], "A", r"""
$F_y = F\sin\theta = 200 \times \sin 35^\circ = 200 \times 0.5736 = 115\text{ N}$

Option 164 N uses $\cos 35^\circ$, which gives the horizontal component. Option 140 N uses $\tan 35^\circ$. Option 78 N takes $\dfrac{35}{90}$ of the force, but a component does not change evenly with the angle.
""", Q(200 * sin(35), "N"), [Q(200 * cos(35), "N"), Q(200 * tan(35), "N"), Q(200 * F(35, 90), "N")], rounded=True)

calc("medium", S, r"Two forces of 10 N and 6 N act at a point. The angle between them is $60^\circ$. What is the size of their resultant? ($\cos 60^\circ = 0.5$)",
     "14 N", ["16 N", "8.7 N", "11.7 N"], "B", r"""
$R^2 = P^2 + Q^2 + 2PQ\cos\theta$

$R^2 = 10^2 + 6^2 + 2 \times 10 \times 6 \times 0.5 = 100 + 36 + 60 = 196$

$R = 14\text{ N}$

Option 16 N adds the forces as if they acted in the same direction. Option 8.7 N **subtracts** $2PQ\cos\theta$. Option 11.7 N leaves out $2PQ\cos\theta$, which is right only for an angle of $90^\circ$.
""", Q(math.sqrt(100 + 36 + 120 * cos(60)), "N"), [Q(16, "N"), Q(math.sqrt(76), "N"), Q(math.sqrt(136), "N")], rounded=True)

calc("medium", S, "An aeroplane heads due north at 240 km/h through the air. A wind blows from west to east at 100 km/h. What is the speed of the aeroplane over the ground?",
     "260 km/h", ["340 km/h", "140 km/h", "218 km/h"], "C", r"""
The two velocities are at right angles:

$v = \sqrt{240^2 + 100^2} = \sqrt{67600} = 260\text{ km/h}$

Option 340 km/h adds the speeds, which is right only for a wind from behind. Option 140 km/h subtracts them, which is right only for a wind from in front. Option 218 km/h uses $240^2 - 100^2$.
""", Q(math.hypot(240, 100), "km/h"), [Q(340, "km/h"), Q(140, "km/h"), Q(math.sqrt(240 ** 2 - 100 ** 2), "km/h")], rounded=True)

calc("medium", S, "A force of 8 N acts due east and a force of 6 N acts due north at the same point. What angle does the resultant make with the **east**?",
     r"$36.9^\circ$", [r"$53.1^\circ$", r"$45.0^\circ$", r"$48.6^\circ$"], "D", r"""
The side opposite the angle is 6 N (north) and the side next to it is 8 N (east):

$\tan\theta = \dfrac{6}{8} = 0.75$, so $\theta = 36.9^\circ$

Option $53.1^\circ$ is the angle with the **north**. Option $45.0^\circ$ would need two equal forces. Option $48.6^\circ$ uses $\sin\theta = \dfrac{6}{8}$, but 8 N is not the hypotenuse.
""", deg(math.atan(6 / 8)), [deg(math.atan(8 / 6)), 45.0, deg(math.asin(6 / 8))], rounded=True)

calc("medium", S, "Two forces of 12 N and 7 N act at the same point. The angle between them can be changed. What are the smallest and the largest resultants they can have?",
     "5 N and 19 N", ["0 N and 19 N", "7 N and 12 N", "5 N and 84 N"], "A", r"""
- Smallest: the forces are opposite, $12 - 7 = 5\text{ N}$
- Largest: the forces are in the same direction, $12 + 7 = 19\text{ N}$

Option 0 N and 19 N is wrong because two forces can cancel out only if they are equal. Option 7 N and 12 N just repeats the two forces. Option 5 N and 84 N multiplies the forces for the largest value.
""", (Q(5, "N"), Q(19, "N")), [(Q(0, "N"), Q(19, "N")), (Q(7, "N"), Q(12, "N")), (Q(5, "N"), Q(84, "N"))])

calc("medium", S, r"A box of weight 50 N rests on a smooth slope at $30^\circ$ to the horizontal. What is the component of its weight **down** the slope? ($\sin 30^\circ = 0.5$, $\cos 30^\circ = 0.866$)",
     "25 N", ["43.3 N", "50 N", "100 N"], "B", r"""
The component of the weight along the slope is:

$W\sin\theta = 50 \times 0.5 = 25\text{ N}$

Option 43.3 N uses the cosine, which gives the component that presses the box **into** the slope. Option 50 N is the whole weight, which acts vertically. Option 100 N divides by 0.5, but a component cannot be larger than the weight.
""", Q(50 * sin(30), "N"), [Q(50 * cos(30), "N"), Q(50, "N"), Q(50 / sin(30), "N")], rounded=True)

calc("medium", S, "Two forces of 5 N and 8 N act at a point. Which of these **cannot** be the size of their resultant?",
     "2 N", ["3 N", "10 N", "13 N"], "C", r"""
The resultant must lie between $8 - 5 = 3\text{ N}$ and $8 + 5 = 13\text{ N}$. So **2 N** is too small.

Option 3 N is possible when the forces are opposite. Option 10 N lies between 3 N and 13 N, so it is possible at some angle. Option 13 N is possible when the forces act in the same direction.
""", Q([r for r in (2, 3, 10, 13) if not 8 - 5 <= r <= 8 + 5][0], "N"), [Q(3, "N"), Q(10, "N"), Q(13, "N")])

idea("medium", S, "A heavy garden roller has a sloping handle. On soft ground, it is easier to **pull** the roller than to push it. Why?",
     "Pulling has an upward component, which reduces the force on the ground", ["Pulling has a downward component, which helps the roller to grip", "Pushing has no horizontal component", "The roller has less mass when it is pulled"], "D", r"""
A pull along the handle has an **upward** component. It holds up part of the weight, so the roller sinks less and meets less resistance. A push has a downward component, which presses the roller into the ground.

Option Pulling has a downward component, which helps the roller to grip describes pushing, and more grip makes the roller harder to move. Option Pushing has no horizontal component is wrong because then a push could not move the roller at all. Option The roller has less mass when it is pulled is wrong because its mass does not change.
""", "applies resolution of forces, Book 2, page 120")

calc("medium", S, "A force of 13 N has a horizontal component of 5 N. What is its vertical component?",
     "12 N", ["8 N", "18 N", "13.9 N"], "A", r"""
The two components are at right angles, and the force is the hypotenuse:

$F_y = \sqrt{13^2 - 5^2} = \sqrt{169 - 25} = \sqrt{144} = 12\text{ N}$

Option 8 N subtracts 5 from 13. Option 18 N adds them. Option 13.9 N adds the squares, but then the component would be larger than the force itself.
""", Q(math.sqrt(144), "N"), [Q(8, "N"), Q(18, "N"), Q(math.sqrt(194), "N")], rounded=True)

calc("medium", S, "A fisherman points his canoe straight at the opposite bank of a river 120 m wide and paddles at 2 m/s. The river flows at 1.5 m/s. How far downstream does he land?",
     "90 m", ["160 m", "72 m", "150 m"], "B", r"""
The current does not change the time needed to cross:

1. Time to cross: $\dfrac{120}{2} = 60\text{ s}$
2. Distance carried downstream: $1.5 \times 60 = 90\text{ m}$

Option 160 m multiplies by $\dfrac{2}{1.5}$ instead of $\dfrac{1.5}{2}$. Option 72 m uses the resultant speed, 2.5 m/s, to find the time across, but only 2 m/s of it is across the river. Option 150 m is the total distance the canoe travels.
""", Q(F(3, 2) * 60, "m"), [Q(120 * 2 / F(3, 2), "m"), Q(120 / F(5, 2) * F(3, 2), "m"), Q(F(5, 2) * 60, "m")])

calc("medium", S, r"Two forces of 20 N each act at a point. The angle between them is $120^\circ$. What is the size of their resultant? ($\cos 120^\circ = -0.5$)",
     "20 N", ["40 N", "34.6 N", "0 N"], "C", r"""
$R^2 = 20^2 + 20^2 + 2 \times 20 \times 20 \times (-0.5) = 400 + 400 - 400 = 400$

$R = 20\text{ N}$

Option 40 N adds the forces as if they acted in the same direction. Option 34.6 N loses the minus sign of $\cos 120^\circ$. Option 0 N would need the forces to be exactly opposite, at $180^\circ$.
""", Q(math.sqrt(800 + 800 * cos(120)), "N"), [Q(40, "N"), Q(math.sqrt(1200), "N"), Q(0, "N")], rounded=True)

# ======================= HARD =======================
calc("hard", S, "Four forces act at a point: 10 N north, 4 N south, 12 N east and 4 N west. What is the size of their resultant?",
     "10 N", ["14 N", "30 N", "2 N"], "D", r"""
First combine the forces along each line:

- North–south: $10 - 4 = 6\text{ N}$ north
- East–west: $12 - 4 = 8\text{ N}$ east

These two are at right angles:

$R = \sqrt{6^2 + 8^2} = 10\text{ N}$

Option 14 N adds 6 and 8 instead of using Pythagoras' theorem. Option 30 N adds all four forces and ignores their directions. Option 2 N subtracts 6 from 8.
""", Q(math.hypot(10 - 4, 12 - 4), "N"), [Q(14, "N"), Q(30, "N"), Q(2, "N")])

calc("hard", S, "A river 0.8 km wide flows at 3 km/h. A boat travels at 5 km/h in still water. The boatman steers so that the boat goes **straight across** to the point exactly opposite. How long does the crossing take?",
     "12 minutes", ["9.6 minutes", "16 minutes", "8.2 minutes"], "A", r"""
The boat must point partly upstream. Part of its 5 km/h cancels the current, and the rest carries it across. The 5 km/h is the hypotenuse:

1. Speed across: $\sqrt{5^2 - 3^2} = 4\text{ km/h}$
2. Time: $\dfrac{0.8}{4} = 0.2\text{ h} = 12\text{ minutes}$

Option 9.6 minutes uses 5 km/h for the speed across, but then the current would carry the boat downstream. Option 16 minutes uses the speed of the river. Option 8.2 minutes uses $\sqrt{5^2 + 3^2}$.
""", Q(48 / 4, "minutes"), [Q(48 / 5, "minutes"), Q(48 / 3, "minutes"), Q(48 / math.hypot(5, 3), "minutes")], rounded=True)

calc("hard", S, "A small aeroplane flies at 200 km/h through still air. A wind of 100 km/h blows from west to east. At what angle **west of north** must the pilot point the aeroplane so that it travels due north?",
     r"$30^\circ$", [r"$26.6^\circ$", r"$60^\circ$", r"$45^\circ$"], "B", r"""
The aeroplane's velocity through the air (200 km/h) is the hypotenuse. Its westward component must cancel the wind:

$200\sin\theta = 100$

$\sin\theta = 0.5$, so $\theta = 30^\circ$

Option $26.6^\circ$ uses $\tan\theta = \dfrac{100}{200}$. That is how far off course the wind would carry it if the pilot pointed due north. Option $60^\circ$ uses the cosine instead of the sine. Option $45^\circ$ is too large: $200\sin 45^\circ$ is 141 km/h, more than the wind.
""", deg(math.asin(.5)), [deg(math.atan(.5)), deg(math.acos(.5)), 45.0], rounded=True)

calc("hard", S, r"Three forces act on a ring: 20 N at $30^\circ$ above the horizontal to the right, 20 N at $30^\circ$ above the horizontal to the left, and 5 N straight down. What is the size of the resultant? ($\sin 30^\circ = 0.5$, $\cos 30^\circ = 0.866$)",
     "15 N", ["35 N", "25 N", "29.6 N"], "C", r"""
- Horizontal: the two components $20\cos 30^\circ$ are equal and opposite, so they cancel.
- Vertical: $20\sin 30^\circ + 20\sin 30^\circ - 5 = 10 + 10 - 5 = 15\text{ N}$ upwards

Option 35 N adds the forces without resolving them: $20 + 20 - 5$. Option 25 N adds the 5 N instead of subtracting it. Option 29.6 N uses the cosine for the vertical components.
""", Q(40 * sin(30) - 5, "N"), [Q(35, "N"), Q(40 * sin(30) + 5, "N"), Q(40 * cos(30) - 5, "N")], rounded=True)

calc("hard", S, "Two forces act at right angles to each other. One is **twice** as large as the other. Their resultant is 50 N. What is the size of the smaller force?",
     "22.4 N", ["16.7 N", "25 N", "10 N"], "D", r"""
Let the forces be $F$ and $2F$:

$F^2 + (2F)^2 = 50^2$

$5F^2 = 2500$, so $F^2 = 500$ and $F = 22.4\text{ N}$

Option 16.7 N shares 50 N into 3 parts, as if the forces acted in the same direction. Option 25 N halves the resultant, but the resultant is not the larger force. Option 10 N divides 50 by 5 and forgets to square the 50.
""", Q(math.sqrt(500), "N"), [Q(F(50, 3), "N"), Q(25, "N"), Q(10, "N")], rounded=True)

calc("hard", S, "A car travelling due north at 20 m/s turns a corner and then travels due east at 20 m/s. What is the size of its **change in velocity**?",
     "28.3 m/s", ["0 m/s", "40 m/s", "20 m/s"], "A", r"""
Velocity is a vector, so subtract the velocities as vectors:

$\text{Change} = \text{final} - \text{first} = 20\text{ east} + 20\text{ south}$

$\sqrt{20^2 + 20^2} = 28.3\text{ m/s}$

Option 0 m/s is the change in **speed**, but the direction has changed. Option 40 m/s adds the sizes, which is right only if the car turned back the way it came. Option 20 m/s is only one of the two components.
""", Q(math.hypot(20, 20), "m/s"), [Q(0, "m/s"), Q(40, "m/s"), Q(20, "m/s")], rounded=True)

calc("hard", S, "Rain falls straight down at 5 m/s. Chidi walks along a level road at 2 m/s. At what angle to the **vertical** should Chidi hold an umbrella so that the rain hits it straight on?",
     r"$21.8^\circ$", [r"$23.6^\circ$", r"$68.2^\circ$", r"$66.4^\circ$"], "B", r"""
To Chidi, the rain also seems to move backwards at 2 m/s. So its velocity has a vertical part of 5 m/s and a horizontal part of 2 m/s:

$\tan\theta = \dfrac{2}{5} = 0.4$, so $\theta = 21.8^\circ$ to the vertical, tilted forwards

Option $23.6^\circ$ uses $\sin\theta = 0.4$, but 5 m/s is not the hypotenuse. Option $68.2^\circ$ is the angle to the **horizontal**. Option $66.4^\circ$ uses $\cos\theta = 0.4$.
""", deg(math.atan(.4)), [deg(math.asin(.4)), deg(math.atan(2.5)), deg(math.acos(.4))], rounded=True)

paper.write(sys.argv[1])
