r"""SS2 Equilibrium and moments questions (New School Physics, Book 2, Chapter 4, sections 4.1-4.8, pages 141-155).

Original questions that follow the chapter. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss2-equilibrium-and-moments.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q  # also puts mcq.py on the path
from mcq import Ratio

paper = Paper("Forces and Equilibrium")
calc, idea = paper.calc, paper.idea
EQ, MO, CG = "Equilibrium of forces", "Moments and couples", "Centre of gravity and stability"
sin, cos = (lambda d: math.sin(math.radians(d))), (lambda d: math.cos(math.radians(d)))
deg = math.degrees

# ======================= EASY =======================
idea("easy", EQ, "Which of these bodies is in **dynamic** equilibrium?",
     "A car moving at a steady speed on a straight road", ["A car speeding up on a straight road", "A stone falling freely", "A car going round a bend at a steady speed"], "A", r"""
A moving body is in equilibrium when its velocity is constant. A **steady speed in a straight line** means no acceleration and no resultant force.

Option A car speeding up on a straight road has an acceleration. Option A stone falling freely has an acceleration $g$. Option A car going round a bend at a steady speed changes direction, so it has an acceleration towards the centre of the bend.
""", "Book 2, page 141")

calc("easy", MO, "A mechanic pushes at right angles on the end of a spanner 0.25 m long with a force of 30 N. What is the moment of the force about the nut?",
     "7.5 N m", ["120 N m", "3.75 N m", "30.25 N m"], "B", r"""
$\text{Moment} = \text{force} \times \text{perpendicular distance} = 30 \times 0.25 = 7.5\text{ N m}$

Option 120 N m divides the force by the distance. Option 3.75 N m puts in an extra $\dfrac{1}{2}$. Option 30.25 N m adds the force and the distance.
""", Q(7.5, "N m"), [Q(120, "N m"), Q(3.75, "N m"), Q(30.25, "N m")])

idea("easy", EQ, "What is the **equilibrant** of a set of forces?",
     "The single force that balances them", ["The single force that can replace them", "The largest of the forces", "The average of the forces"], "C", r"""
The equilibrant **balances** the other forces. It has the same size as their resultant but acts in the opposite direction.

Option The single force that can replace them is the **resultant**. Option The largest of the forces does not balance the others, in general. Option The average of the forces has no special meaning here, because forces have directions.
""", "Book 2, page 142")

idea("easy", CG, "Where is the centre of gravity of a thin uniform **rectangular** sheet?",
     "Where its diagonals cross", ["At one of its corners", "At the middle of its longest side", "One-third of the way along a diagonal"], "D", r"""
The sheet is uniform, so its weight acts at its exact middle. This is where the two **diagonals cross**.

Option At one of its corners is wrong because the sheet does not balance there. Option At the middle of its longest side is on the edge, but the weight is spread evenly on both sides of the middle. Option One-third of the way along a diagonal is not the middle. "One-third" belongs to a **triangle**, one-third of the way up a median from the base.
""", "Book 2, page 151")

idea("easy", MO, "Which of these is a **couple**?",
     "Two equal and opposite parallel forces that are not in line", ["Two equal forces in the same direction", "Two equal and opposite forces along the same line", "Two forces at right angles to each other"], "A", r"""
A couple turns a body without moving it along. This needs two **equal, opposite and parallel** forces with a distance between them, such as two hands on a steering wheel.

Option Two equal forces in the same direction have a resultant, so they move the body along. Option Two equal and opposite forces along the same line cancel completely and have no turning effect. Option Two forces at right angles to each other also have a resultant.
""", "Book 2, page 148")

calc("easy", MO, "A girl of weight 300 N sits 2 m from the pivot of a see-saw. How far from the pivot, on the other side, must a boy of weight 400 N sit to balance her?",
     "1.5 m", ["2.7 m", "2.0 m", "6.0 m"], "B", r"""
At balance, the two moments are equal:

$300 \times 2 = 400 \times d$

$d = \dfrac{600}{400} = 1.5\text{ m}$

Option 2.7 m uses $\dfrac{400 \times 2}{300}$, but the heavier child must sit **nearer** the pivot. Option 2.0 m would need equal weights. Option 6.0 m divides 600 by the difference of the weights.
""", Q(1.5, "m"), [Q(F(8, 3), "m"), Q(2, "m"), Q(6, "m")], rounded=True)

idea("easy", CG, "A bus is carrying many heavy bags. Where should the bags be put to make the bus **most stable**?",
     "In a compartment close to the ground", ["On the roof rack", "On the laps of the passengers", "On racks above the seats"], "C", r"""
Heavy loads close to the ground keep the **centre of gravity low**. The bus must then tilt much further before it overturns.

Option On the roof rack raises the centre of gravity the most, so the bus can overturn easily at a bend. Option On the laps of the passengers and Option On racks above the seats are also higher than a compartment under the floor.
""", "Book 2, page 154")

idea("easy", CG, "A ball rests on a level table. It is pushed a little and stops in its new position. What kind of equilibrium is it in?",
     "Neutral", ["Stable", "Unstable", "Thermal"], "D", r"""
When the ball moves, its centre of gravity stays at the **same height**. So it does not roll back or roll further. This is **neutral** equilibrium.

Option Stable is when a body returns to its first position, like a ball at the bottom of a bowl. Option Unstable is when a body moves further away, like a ball on top of an upturned bowl. Option Thermal equilibrium is about temperature.
""", "Book 2, page 153")

# ======================= MEDIUM =======================
calc("medium", MO, "A uniform metre rule is pivoted at the 50 cm mark. A 2 N weight hangs at the 20 cm mark. At which mark must a 3 N weight hang to balance the rule?",
     "70 cm", ["20 cm", "30 cm", "95 cm"], "A", r"""
The 2 N weight is $50 - 20 = 30\text{ cm}$ from the pivot:

$2 \times 30 = 3 \times d$, so $d = 20\text{ cm}$

This is on the other side, so the mark is $50 + 20 = 70\text{ cm}$.

Option 20 cm is the distance from the pivot, not the mark. Option 30 cm measures the 20 cm on the wrong side of the pivot. Option 95 cm uses $\dfrac{3}{2}$ instead of $\dfrac{2}{3}$.
""", Q(50 + F(60, 3), "cm"), [Q(20, "cm"), Q(50 - 20, "cm"), Q(50 + 45, "cm")])

calc("medium", EQ, "A lamp of weight 20 N hangs from a cord. It is pulled aside by a **horizontal** force of 15 N and stays at rest. What is the tension in the cord?",
     "25 N", ["35 N", "5 N", "13.2 N"], "B", r"""
The lamp is in equilibrium. The tension balances the resultant of the weight and the pull, which are at right angles:

$T = \sqrt{20^2 + 15^2} = \sqrt{625} = 25\text{ N}$

Option 35 N adds the two forces, but they are not in the same direction. Option 5 N subtracts them. Option 13.2 N uses $20^2 - 15^2$.
""", Q(math.hypot(20, 15), "N"), [Q(35, "N"), Q(5, "N"), Q(math.sqrt(175), "N")], rounded=True)

calc("medium", MO, "A driver turns a steering wheel of diameter 0.4 m. Each hand pushes with a force of 25 N on opposite sides of the rim, in opposite directions. What is the moment of this couple?",
     "10 N m", ["5 N m", "20 N m", "62.5 N m"], "C", r"""
$\text{Moment of a couple} = \text{one force} \times \text{distance between the forces}$

$25 \times 0.4 = 10\text{ N m}$

Option 5 N m uses the radius, which gives the moment of only one of the forces. Option 20 N m uses both forces **and** the whole diameter, so it counts the couple twice. Option 62.5 N m divides the force by the diameter.
""", Q(10, "N m"), [Q(5, "N m"), Q(20, "N m"), Q(62.5, "N m")])

idea("medium", MO, "Why is the handle of a door placed far from the hinges?",
     "A given force then has a larger moment about the hinges", ["The weight of the door is then smaller", "The force on the hinges is then zero", "A given force then has a smaller moment about the hinges"], "D", r"""
Moment = force × distance from the hinges. A larger distance gives a **larger moment**, so a small force can open the door.

Option The weight of the door is then smaller is wrong because the position of the handle does not change the weight. Option The force on the hinges is then zero is wrong because the hinges still hold up the door. Option A given force then has a smaller moment about the hinges is the opposite of what happens. It describes a push close to the hinges.
""", "applies Book 2, pages 144-145")

calc("medium", MO, "A uniform metre rule balances on a knife-edge at the 40 cm mark when a weight of 1.0 N hangs from the 15 cm mark. What is the weight of the rule?",
     "2.5 N", ["0.4 N", "1.5 N", "0.5 N"], "A", r"""
The weight of a uniform rule acts at the 50 cm mark, which is 10 cm from the knife-edge. The 1.0 N weight is $40 - 15 = 25\text{ cm}$ from it:

$W \times 10 = 1.0 \times 25$

$W = 2.5\text{ N}$

Option 0.4 N divides the wrong way round. Option 1.5 N uses the mark 15 cm instead of the distance 25 cm. Option 0.5 N uses the mark 50 cm instead of the distance 10 cm.
""", Q(F(25, 10), "N"), [Q(F(10, 25), "N"), Q(F(15, 10), "N"), Q(F(25, 50), "N")])

calc("medium", EQ, r"A shop sign of weight 60 N hangs from two equal cords. Each cord makes an angle of $45^\circ$ with the vertical. What is the tension in each cord? ($\cos 45^\circ = 0.7071$)",
     "42.4 N", ["30 N", "60 N", "84.9 N"], "B", r"""
The vertical components of the two tensions together hold up the sign:

$2T\cos 45^\circ = 60$

$T = \dfrac{60}{2 \times 0.7071} = 42.4\text{ N}$

Option 30 N is right only if both cords are vertical. Option 60 N puts the whole weight on each cord. Option 84.9 N forgets that there are two cords.
""", Q(30 / cos(45), "N"), [Q(30, "N"), Q(60, "N"), Q(60 / cos(45), "N")], rounded=True)

calc("medium", MO, "A uniform plank 4 m long and of weight 200 N rests on a support at each end. A man of weight 600 N stands 1 m from the **left** end. What is the force of the **right** support on the plank?",
     "250 N", ["400 N", "150 N", "550 N"], "C", r"""
Take moments about the left end. The weight of the plank acts at its middle, 2 m from the end:

$R \times 4 = 600 \times 1 + 200 \times 2 = 1000$

$R = 250\text{ N}$

Option 400 N shares the total weight equally, but the man is nearer the left end. Option 150 N forgets the weight of the plank. Option 550 N is the force of the **left** support.
""", Q(F(600 + 400, 4), "N"), [Q(400, "N"), Q(150, "N"), Q(800 - 250, "N")])

idea("medium", CG, "A tall box is slowly tilted. When does it topple over?",
     "When the vertical line through its centre of gravity falls outside its base", ["When its centre of gravity begins to rise", "When its base is no longer flat on the ground", "When its weight becomes larger"], "D", r"""
While the line of the weight falls inside the base, the weight turns the box **back**. When the line falls **outside** the base, the weight turns the box over.

Option When its centre of gravity begins to rise happens as soon as the box is tilted, but it can still fall back. Option When its base is no longer flat on the ground also happens at the start of any tilt. Option When its weight becomes larger is wrong because the weight does not change.
""", "Book 2, page 154")

calc("medium", EQ, "Three forces act at a point and are in equilibrium. Two of them are 7 N and 24 N, at right angles to each other. What is the size of the third force?",
     "25 N", ["31 N", "17 N", "0 N"], "A", r"""
The third force must be equal and opposite to the resultant of the other two:

$R = \sqrt{7^2 + 24^2} = \sqrt{625} = 25\text{ N}$

Option 31 N adds the two forces as if they acted in the same direction. Option 17 N subtracts them as if they were opposite. Option 0 N is the resultant of all **three** forces, not the size of the third.
""", Q(math.hypot(7, 24), "N"), [Q(31, "N"), Q(17, "N"), Q(0, "N")])

calc("medium", MO, r"A force of 40 N acts at the end of a rod 0.5 m long that is hinged at the other end. The force makes an angle of $30^\circ$ with the rod. What is its moment about the hinge? ($\sin 30^\circ = 0.5$, $\cos 30^\circ = 0.866$)",
     "10 N m", ["20 N m", "17.3 N m", "40 N m"], "B", r"""
Use the **perpendicular** distance from the hinge to the line of the force:

$d = 0.5 \times \sin 30^\circ = 0.25\text{ m}$

$\text{Moment} = 40 \times 0.25 = 10\text{ N m}$

Option 20 N m uses the whole length of the rod, which is right only for a force at right angles. Option 17.3 N m uses the cosine. Option 40 N m divides by 0.5 instead of multiplying.
""", Q(20 * sin(30), "N m"), [Q(20, "N m"), Q(20 * cos(30), "N m"), Q(40, "N m")], rounded=True)

calc("medium", CG, "A very light rod 80 cm long has a 2 kg mass at one end and a 6 kg mass at the other. How far from the **2 kg** mass is the centre of gravity?",
     "60 cm", ["20 cm", "40 cm", "26.7 cm"], "C", r"""
Take moments about the 2 kg end. If the centre of gravity is $x$ cm from it:

$(2 + 6) \times x = 6 \times 80$

$x = \dfrac{480}{8} = 60\text{ cm}$

It is nearer the heavier mass.

Option 20 cm is the distance from the **6 kg** mass. Option 40 cm is the middle of the rod, which would need equal masses. Option 26.7 cm takes $\dfrac{2}{6}$ of the length.
""", Q(F(480, 8), "cm"), [Q(20, "cm"), Q(40, "cm"), Q(F(160, 6), "cm")], rounded=True)

# ======================= HARD =======================
calc("hard", MO, "An uneven log lies on level ground. A vertical force of 120 N just lifts one end while the other end stays on the ground. A vertical force of 180 N just lifts the second end while the first stays on the ground. What is the weight of the log?",
     "300 N", ["150 N", "60 N", "216 N"], "D", r"""
Let the length be $L$ and the distance of the centre of gravity from the second end be $x$.

- Lifting the first end: $120L = Wx$
- Lifting the second end: $180L = W(L - x)$

Add them: $300L = WL$, so $W = 300\text{ N}$

Option 150 N is the average of the two forces. Option 60 N is their difference. Option 216 N uses Pythagoras' theorem, but the forces are parallel.
""", Q(120 + 180, "N"), [Q(150, "N"), Q(60, "N"), Q(math.hypot(120, 180), "N")], rounded=True)

calc("hard", MO, "A uniform plank 6 m long and of weight 400 N rests on two supports. One is at the left end and the other is 4 m from the left end. What is the greatest weight that can be put at the **right** end before the plank tips?",
     "200 N", ["800 N", "400 N", "600 N"], "A", r"""
When the plank is about to tip, it turns about the second support, and the left support pushes with no force.

- The plank's weight acts 3 m from the left end, which is 1 m to the left of the second support.
- The load is 2 m to the right of the second support.

$W \times 2 = 400 \times 1$, so $W = 200\text{ N}$

Option 800 N divides the wrong way round. Option 400 N would need equal distances. Option 600 N uses 3 m for the plank's weight, which is its distance from the left end.
""", Q(200, "N"), [Q(800, "N"), Q(400, "N"), Q(600, "N")])

calc("hard", EQ, r"A load of 100 N hangs from two cords that are at right angles to each other. The first cord makes an angle of $30^\circ$ with the vertical and the second makes $60^\circ$. What is the tension in the **first** cord? ($\cos 30^\circ = 0.866$, $\cos 60^\circ = 0.5$)",
     "86.6 N", ["50 N", "100 N", "57.7 N"], "B", r"""
The cords are at right angles, so resolve the forces **along the first cord**. The second cord has no component in this direction:

$T_1 = 100\cos 30^\circ = 86.6\text{ N}$

The steeper cord carries the larger tension.

Option 50 N is the tension in the second cord. Option 100 N is the weight of the load, which is shared by the two cords. Option 57.7 N uses $100\tan 30^\circ$.
""", Q(100 * cos(30), "N"), [Q(100 * cos(60), "N"), Q(100, "N"), Q(100 * math.tan(math.radians(30)), "N")], rounded=True)

calc("hard", CG, "A uniform rectangular block is 30 cm high and 20 cm wide. It stands on a rough board, which is slowly tilted so that the block does not slide. At what angle of the board does the block just begin to topple?",
     r"$33.7^\circ$", [r"$56.3^\circ$", r"$45.0^\circ$", r"$41.8^\circ$"], "C", r"""
The centre of gravity is 15 cm above the base and 10 cm from the lower edge. The block topples when the centre of gravity is directly above that edge:

$\tan\theta = \dfrac{10}{15}$, so $\theta = 33.7^\circ$

Option $56.3^\circ$ turns the fraction upside down. Option $45.0^\circ$ would be right for a block as wide as it is high. Option $41.8^\circ$ uses the sine instead of the tangent.
""", deg(math.atan(10 / 15)), [deg(math.atan(1.5)), 45.0, deg(math.asin(10 / 15))], rounded=True)

calc("hard", MO, r"A uniform shelf 2 m wide and of weight 50 N is hinged to a wall. A chain joins its outer edge to the wall above, at $30^\circ$ to the shelf, and keeps it level. What is the tension in the chain? ($\sin 30^\circ = 0.5$, $\cos 30^\circ = 0.866$)",
     "50 N", ["25 N", "28.9 N", "100 N"], "D", r"""
Take moments about the hinge. The weight acts 1 m from it. The perpendicular distance to the chain is $2\sin 30^\circ = 1\text{ m}$:

$T \times 1 = 50 \times 1$

$T = 50\text{ N}$

Option 25 N uses 2 m for the chain's distance, as if the chain were vertical. Option 28.9 N uses the cosine. Option 100 N puts the weight at the outer edge of the shelf.
""", Q(50 / (2 * sin(30)), "N"), [Q(25, "N"), Q(25 / cos(30), "N"), Q(100 / (2 * sin(30)), "N")], rounded=True)

calc("hard", EQ, r"A box of weight 80 N stays at rest on a rough slope at $30^\circ$ to the horizontal. What is the size of the **friction** on the box? ($\sin 30^\circ = 0.5$, $\cos 30^\circ = 0.866$)",
     "40 N", ["69.3 N", "80 N", "46.2 N"], "A", r"""
The box is in equilibrium, so the friction up the slope balances the component of the weight down the slope:

$80\sin 30^\circ = 40\text{ N}$

Option 69.3 N uses the cosine, which gives the **normal reaction**. Option 80 N is the whole weight. Option 46.2 N uses $80\tan 30^\circ$.
""", Q(80 * sin(30), "N"), [Q(80 * cos(30), "N"), Q(80, "N"), Q(80 * math.tan(math.radians(30)), "N")], rounded=True)

calc("hard", CG, "A uniform rod is 1 m long and has a mass of 200 g. A 50 g lump of clay is stuck to one end. How far from the **end with the clay** is the centre of gravity now?",
     "40 cm", ["50 cm", "60 cm", "12.5 cm"], "B", r"""
Take moments about the end with the clay. The rod's mass acts at 50 cm and the clay acts at 0 cm:

$(200 + 50) \times x = 200 \times 50 + 50 \times 0$

$x = \dfrac{10\,000}{250} = 40\text{ cm}$

Option 50 cm ignores the clay. Option 60 cm is the distance from the **other** end. Option 12.5 cm takes $\dfrac{50}{200}$ of 50 cm.
""", Q(F(10000, 250), "cm"), [Q(50, "cm"), Q(60, "cm"), Q(12.5, "cm")])

paper.write(sys.argv[1])
