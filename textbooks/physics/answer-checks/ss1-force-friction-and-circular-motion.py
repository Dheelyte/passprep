r"""SS1 Force, friction and circular motion questions (New School Physics, Book 1, Chapter 2, sections 2.4-2.6, pages 19-30).

Original questions that follow the chapter: contact and field forces, static and dynamic friction, its coefficient, uses and
reduction; centripetal force and acceleration, angular velocity, banking and skidding. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss1-force-friction-and-circular-motion.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q

paper = Paper("Forces and Equilibrium")
calc, idea = paper.calc, paper.idea
FRIC, CIRC = "Types of force and friction", "Motion / Circular motion"
PI, g = F(22, 7), 10

# ======================= EASY =======================
idea("easy", FRIC, "Which of these is a **contact** force?",
     "The tension in a rope pulling a cart", ["The weight of a stone", "The pull of a magnet on a nearby nail", "The push between two balloons with like charges"], "A", r"""
A contact force acts only when things touch. The rope is tied to the cart, so its **tension** is a contact force.

Option The weight of a stone is the pull of the Earth's gravity, which acts even when nothing touches the stone. Option The pull of a magnet on a nearby nail is a magnetic force, which acts across a gap. Option The push between two balloons with like charges is an electric force, which also acts across a gap. These three are field forces.
""", "Book 1, page 20; WAEC syllabus, topic 7(d)")

idea("easy", FRIC, "A box slides to the **right** across a level floor. In which direction does the friction from the floor act on the box?",
     "To the left", ["To the right", "Vertically upwards", "Vertically downwards"], "B", r"""
Friction always acts along the surfaces, **against** the sliding. The box slides to the right, so friction acts to the left.

Option To the right would help the motion instead of opposing it. Option Vertically upwards is the direction of the normal reaction from the floor. Option Vertically downwards is the direction of the weight of the box.
""", "Book 1, pages 20-21")

calc("easy", FRIC, "A wooden block of weight 50 N rests on a level table. A horizontal force of 20 N is just enough to make it start to slide. What is the coefficient of static friction?",
     "0.4", ["2.5", "0.6", "1000"], "C", r"""
On a level table, the normal reaction equals the weight, so $R = 50\text{ N}$.

$\mu = \dfrac{F}{R} = \dfrac{20}{50} = 0.4$

It has no unit, because it is one force divided by another.

Option 2.5 divides the weight by the friction. Option 0.6 subtracts 20 from 50 before dividing by 50. Option 1000 multiplies the two forces.
""", F(20, 50), [F(50, 20), F(50 - 20, 50), 20 * 50])

idea("easy", FRIC, "Which of these is the best way to **reduce** friction between a wheel and its axle?",
     "Fit ball bearings between them", ["Make the axle rougher", "Press the wheel harder against the axle", "Wipe off all the grease"], "D", r"""
With **ball bearings**, the surfaces roll over each other instead of sliding. Rolling friction is much smaller than sliding friction.

Option Make the axle rougher increases friction. Option Press the wheel harder against the axle increases the normal reaction, so friction increases too. Option Wipe off all the grease lets the metal surfaces rub directly on each other.
""", "Book 1, page 23")

idea("easy", CIRC, "A stone tied to a string is whirled in a horizontal circle. What provides most of the centripetal force on the stone?",
     "The tension in the string", ["The weight of the stone", "The air around the stone", "The speed of the stone"], "A", r"""
The centripetal force points **towards the centre** of the circle. Only the string pulls the stone that way, so its **tension** provides the force.

Option The weight of the stone acts vertically downwards, not towards the centre. Option The air around the stone pushes against the motion and slows the stone down. Option The speed of the stone is not a force.
""", "Book 1, page 25")

calc("easy", CIRC, "A wheel turns through an angle of 12 rad in 4 s. What is its average angular velocity?",
     "3 rad/s", ["48 rad/s", "0.33 rad/s", "0.48 rad/s"], "B", r"""
Angular velocity is the angle turned through divided by the time:

$\omega = \dfrac{\theta}{t} = \dfrac{12}{4} = 3\text{ rad/s}$

Option 48 rad/s multiplies instead of dividing. Option 0.33 rad/s divides the time by the angle. Option 0.48 rad/s also divides by $2\pi$, which gives revolutions per second, not radians per second.
""", Q(F(12, 4), "rad/s"), [Q(48, "rad/s"), Q(F(4, 12), "rad/s"), Q(3 / (2 * math.pi), "rad/s")], rounded=True)

idea("easy", CIRC, "A toy car moves round a circular track. At any moment, in which direction is its **velocity**?",
     "Along the tangent to the circle", ["Towards the centre of the circle", "Away from the centre of the circle", "Straight up, along the axis of the circle"], "C", r"""
At each point, the car is heading along the **tangent** to the circle. If nothing held it on the track, it would go straight on in that direction.

Option Towards the centre of the circle is the direction of the centripetal force and acceleration. Option Away from the centre of the circle is not the way the car moves, because its distance from the centre stays the same. Option Straight up, along the axis of the circle is at right angles to the track, and the car stays on the track.
""", "Book 1, page 24")

calc("easy", FRIC, r"A 12 kg box rests on a level floor. The coefficient of static friction is 0.25. What is the greatest friction that can act on the box before it slides? (Take $g = 10\text{ m/s}^2$.)",
     "30 N", ["3 N", "480 N", "120 N"], "D", r"""
1. Normal reaction: $R = mg = 12 \times 10 = 120\text{ N}$
2. Limiting friction: $F = \mu R = 0.25 \times 120 = 30\text{ N}$

Option 3 N uses the mass, 12, instead of the weight. Option 480 N divides 120 by 0.25. Option 120 N is the normal reaction, not the friction.
""", Q(F(1, 4) * 12 * g, "N"), [Q(F(1, 4) * 12, "N"), Q(12 * g / F(1, 4), "N"), Q(12 * g, "N")])

# ======================= MEDIUM =======================
calc("medium", FRIC, "A crate of weight 240 N stands on a level floor. A horizontal force of 90 N is needed to start it sliding, but only 72 N to keep it sliding at a steady speed. What is the coefficient of **dynamic** friction?",
     "0.3", ["0.375", "0.8", "0.075"], "A", r"""
At a steady speed, the pull just balances the dynamic (sliding) friction, so $F = 72\text{ N}$.

$\mu = \dfrac{F}{R} = \dfrac{72}{240} = 0.3$

Option 0.375 uses 90 N, which gives the coefficient of **static** friction. Option 0.8 divides 72 by 90. Option 0.075 divides the difference, 18 N, by 240 N.
""", F(72, 240), [F(90, 240), F(72, 90), F(90 - 72, 240)])

calc("medium", FRIC, "A heavy wardrobe starts to slide only when the horizontal push on it reaches 180 N. A student pushes it with a horizontal force of 110 N. What is the size of the friction on the wardrobe now?",
     "110 N", ["180 N", "70 N", "290 N"], "B", r"""
110 N is less than 180 N, so the wardrobe **does not move**. The forces on it must balance, so the friction is equal to the push: **110 N**.

Static friction grows with the push until it reaches its greatest value, 180 N.

Option 180 N is the limiting friction, which acts only when the wardrobe is about to slide. Option 70 N is the extra push still needed to start it moving. Option 290 N adds the two forces.
""", Q(min(110, 180), "N"), [Q(180, "N"), Q(180 - 110, "N"), Q(180 + 110, "N")])

idea("medium", FRIC, "Two identical bricks have equally rough faces. Brick P lies on its largest face and brick Q stands on its smallest face, both on the same level bench. Which brick needs the larger horizontal force to start sliding?",
     "Both need the same force", ["Brick P", "Brick Q", "Neither needs any force"], "C", r"""
Limiting friction depends on the kind of surfaces and on the normal reaction. It does **not** depend on the area in contact. The bricks have the same weight and the same surfaces, so they need the same force.

Option Brick P is a common guess because it touches more of the bench, but its weight is spread over that larger area. Option Brick Q presses harder on a smaller area, but its total normal reaction is the same. Option Neither needs any force is wrong because friction must be overcome before a brick slides.
""", "Book 1, page 21 (laws of friction 3-5)")

idea("medium", FRIC, "In which of these places is friction **useful**?",
     "Between the brake pads and the disc of a car wheel", ["Between a piston and its cylinder", "Between a ship and the water", "Between a door and its hinges"], "D", r"""
When the brake pads press on the disc, **friction** slows the wheel down. Without it, the brakes could not stop the car.

Option Between a piston and its cylinder, friction wastes energy and wears the metal, so oil is used there. Option Between a ship and the water, friction slows the ship, so ships are streamlined. Option Between a door and its hinges, friction makes the door stiff and noisy, so the hinges are oiled.
""", "Book 1, page 23")

calc("medium", CIRC, "A car goes round a bend of radius 80 m at a steady speed of 20 m/s. What is its centripetal acceleration?",
     r"$5\text{ m/s}^2$", [r"$0.25\text{ m/s}^2$", r"$1600\text{ m/s}^2$", r"$2.5\text{ m/s}^2$"], "A", r"""
$a = \dfrac{v^2}{r} = \dfrac{20^2}{80} = \dfrac{400}{80} = 5\text{ m/s}^2$

It points towards the centre of the bend.

Option $0.25\text{ m/s}^2$ forgets to square the speed. Option $1600\text{ m/s}^2$ multiplies the speed by the radius. Option $2.5\text{ m/s}^2$ puts in an extra $\dfrac{1}{2}$, as in the formula for kinetic energy.
""", Q(F(20 ** 2, 80), "m/s^2"), [Q(F(20, 80), "m/s^2"), Q(20 * 80, "m/s^2"), Q(F(20 ** 2, 2 * 80), "m/s^2")])

calc("medium", CIRC, "A ball of mass 0.2 kg moves in a circle of radius 0.5 m at a constant speed of 5 m/s. What centripetal force acts on it?",
     "10 N", ["2 N", "5 N", "2.5 N"], "B", r"""
$F = \dfrac{mv^2}{r} = \dfrac{0.2 \times 5^2}{0.5} = \dfrac{5}{0.5} = 10\text{ N}$

Option 2 N forgets to square the speed. Option 5 N finds $mv^2$ but does not divide by the radius. Option 2.5 N multiplies by the radius instead of dividing.
""", Q(F(1, 5) * 25 / F(1, 2), "N"), [Q(F(1, 5) * 5 / F(1, 2), "N"), Q(F(1, 5) * 25, "N"), Q(F(1, 5) * 25 * F(1, 2), "N")])

calc("medium", CIRC, r"The blades of a ceiling fan make 420 revolutions per minute. What is their angular velocity? (Take $\pi = \frac{22}{7}$.)",
     "44 rad/s", ["7 rad/s", "2640 rad/s", "22 rad/s"], "C", r"""
1. Revolutions per second: $\dfrac{420}{60} = 7$
2. One revolution is $2\pi$ radians, so $\omega = 7 \times 2 \times \dfrac{22}{7} = 44\text{ rad/s}$

Option 7 rad/s is the number of revolutions per second, not yet changed to radians. Option 2640 rad/s forgets to change minutes to seconds. Option 22 rad/s takes one revolution as $\pi$ radians instead of $2\pi$.
""", Q(F(420, 60) * 2 * PI, "rad/s"), [Q(F(420, 60), "rad/s"), Q(420 * 2 * PI, "rad/s"), Q(F(420, 60) * PI, "rad/s")])

idea("medium", CIRC, "Why are some roads **banked** (sloped) at sharp bends?",
     "So that part of the road's push on the car points towards the centre of the bend", ["So that the car no longer needs a centripetal force", "So that the car weighs less on the bend", "So that the tyres no longer touch the road"], "D", r"""
On a banked road, the normal reaction leans inwards. Part of it points **towards the centre** of the bend and helps to provide the centripetal force. The car then depends less on friction and is less likely to skid.

Option So that the car no longer needs a centripetal force is wrong because anything that moves in a circle needs one. Option So that the car weighs less on the bend is wrong because the slope of a road does not change the weight. Option So that the tyres no longer touch the road would make the car impossible to control.
""", "Book 1, page 25")

calc("medium", FRIC, r"A 10 kg block is pulled along a level floor by a horizontal force of 60 N. The coefficient of dynamic friction is 0.4. What is the resultant force on the block while it slides? (Take $g = 10\text{ m/s}^2$.)",
     "20 N", ["100 N", "40 N", "56 N"], "A", r"""
1. Normal reaction: $R = 10 \times 10 = 100\text{ N}$
2. Friction: $F = \mu R = 0.4 \times 100 = 40\text{ N}$, against the motion
3. Resultant: $60 - 40 = 20\text{ N}$, in the direction of the pull

Option 100 N adds the friction to the pull. Option 40 N is the friction alone. Option 56 N finds the friction from the mass ($0.4 \times 10 = 4$) instead of the weight.
""", Q(60 - F("0.4") * 10 * g, "N"), [Q(60 + F("0.4") * 10 * g, "N"), Q(F("0.4") * 10 * g, "N"), Q(60 - F("0.4") * 10, "N")])

calc("medium", CIRC, r"A child sits 2.5 m from the centre of a merry-go-round that turns once every 10 s. What is the child's speed? (Take $\pi = 3.14$.)",
     "1.57 m/s", ["0.25 m/s", "0.785 m/s", "15.7 m/s"], "B", r"""
In one turn, the child moves once round a circle of radius 2.5 m:

$v = \dfrac{2\pi r}{T} = \dfrac{2 \times 3.14 \times 2.5}{10} = 1.57\text{ m/s}$

Option 0.25 m/s divides the radius by the time and leaves out $2\pi$. Option 0.785 m/s uses $\pi r$, which is half of the circle. Option 15.7 m/s is the distance round the circle, not yet divided by the time.
""", Q(2 * F("3.14") * F("2.5") / 10, "m/s"), [Q(F("2.5") / 10, "m/s"), Q(F("3.14") * F("2.5") / 10, "m/s"), Q(2 * F("3.14") * F("2.5"), "m/s")])

idea("medium", FRIC, "In an experiment, different loads are placed on a block. Each time, the force $F$ that just makes the block slide is measured. A graph of $F$ (vertical axis) against the normal reaction $R$ (horizontal axis) is a straight line through the origin. What does its **gradient** give?",
     "The coefficient of static friction", ["The weight of the block", "The coefficient of dynamic friction", "The mass of the largest load"], "C", r"""
$F = \mu R$, so the gradient $\dfrac{F}{R}$ is $\mu$. The forces are measured when the block is **just** about to slide, so this is the coefficient of **static** friction.

Option The weight of the block is one part of $R$, not the gradient. Option The coefficient of dynamic friction would need the force that keeps the block moving at a steady speed. Option The mass of the largest load only decides how far the line goes.
""", "Book 1, pages 21-22")

# ======================= HARD =======================
mu = F(12, 30)
calc("hard", FRIC, "A block of weight 30 N on a level table just begins to slide when a horizontal force of 12 N acts on it. With a load on top of the block, a horizontal force of 22 N is needed. What is the weight of the load?",
     "25 N", ["55 N", "10 N", "4 N"], "D", r"""
1. Coefficient of friction: $\mu = \dfrac{12}{30} = 0.4$
2. With the load: $R = \dfrac{F}{\mu} = \dfrac{22}{0.4} = 55\text{ N}$
3. $R$ is the weight of the block **and** the load, so the load weighs $55 - 30 = 25\text{ N}$.

Option 55 N is the weight of the block and the load together. Option 10 N is the difference between the two forces, $22 - 12$. Option 4 N multiplies that difference by 0.4 instead of dividing.
""", Q(22 / mu - 30, "N"), [Q(22 / mu, "N"), Q(22 - 12, "N"), Q((22 - 12) * mu, "N")])

calc("hard", CIRC, r"A car goes round a level (unbanked) bend of radius 45 m. The coefficient of friction between the tyres and the road is 0.5. What is the greatest speed at which the car can go round without skidding? (Take $g = 10\text{ m/s}^2$.)",
     "15 m/s", ["225 m/s", "21.2 m/s", "4.7 m/s"], "A", r"""
Friction provides the centripetal force. At the greatest speed, the friction has its greatest value, $\mu mg$:

$\dfrac{mv^2}{r} = \mu mg$

The mass cancels:

$v = \sqrt{\mu gr} = \sqrt{0.5 \times 10 \times 45} = \sqrt{225} = 15\text{ m/s}$

Option 225 m/s forgets to take the square root. Option 21.2 m/s leaves out $\mu$. Option 4.7 m/s leaves out $g$.
""", Q(math.sqrt(F(1, 2) * g * 45), "m/s"), [Q(225, "m/s"), Q(math.sqrt(g * 45), "m/s"), Q(math.sqrt(F(1, 2) * 45), "m/s")], rounded=True)

calc("hard", CIRC, "A 0.5 kg ball on a smooth level table is tied to a string 1.6 m long and moves in a circle. The string breaks if the tension is more than 80 N. What is the greatest speed the ball can have?",
     "16 m/s", ["256 m/s", "10 m/s", "11.3 m/s"], "B", r"""
The tension provides the centripetal force: $T = \dfrac{mv^2}{r}$. Make $v$ the subject:

$v = \sqrt{\dfrac{Tr}{m}} = \sqrt{\dfrac{80 \times 1.6}{0.5}} = \sqrt{256} = 16\text{ m/s}$

Option 256 m/s forgets to take the square root. Option 10 m/s divides by the radius instead of multiplying by it. Option 11.3 m/s leaves out the mass.
""", Q(math.sqrt(80 * 1.6 / 0.5), "m/s"), [Q(256, "m/s"), Q(math.sqrt(80 / (0.5 * 1.6)), "m/s"), Q(math.sqrt(80 * 1.6), "m/s")], rounded=True)

calc("hard", FRIC, r"A 3.0 kg block on a level bench is joined by a string over a smooth pulley to a hanging scale pan of mass 0.2 kg. The block just begins to slide when 1.0 kg is placed in the pan. What is the coefficient of static friction? (Take $g = 10\text{ m/s}^2$.)",
     "0.40", ["0.33", "0.27", "2.50"], "C", r"""
1. The weight of the pan **and** the load in it pulls the block: $F = (1.0 + 0.2) \times 10 = 12\text{ N}$
2. Normal reaction on the block: $R = 3.0 \times 10 = 30\text{ N}$
3. $\mu = \dfrac{F}{R} = \dfrac{12}{30} = 0.40$

Option 0.33 leaves out the weight of the pan. Option 0.27 subtracts the weight of the pan instead of adding it. Option 2.50 divides $R$ by $F$.
""", F(12, 30), [F(10, 30), F(8, 30), F(30, 12)], rounded=True)

calc("hard", CIRC, "A stone moves in a circle at a constant speed. The speed is then doubled and the radius of the circle is halved. By how many times is the new centripetal force larger than the first one?",
     "8 times", ["4 times", "2 times", "16 times"], "D", r"""
$F = \dfrac{mv^2}{r}$

- Doubling $v$ makes $v^2$ **4** times as large.
- Halving $r$ makes $\dfrac{1}{r}$ **2** times as large.

So the force becomes $4 \times 2 = 8$ times as large.

Option 4 times changes only the speed, or forgets to square it. Option 2 times multiplies by $\dfrac{1}{2}$ for the radius, but a smaller radius needs a **larger** force. Option 16 times squares the change in the radius too.
""", F(2 ** 2) / F(1, 2), [F(2 ** 2), F(2 ** 2) * F(1, 2), F(2 ** 2) / F(1, 2) ** 2])

w = 2 * 2 * PI
calc("hard", CIRC, r"A wheel of radius 0.35 m makes 2 revolutions every second. What is the centripetal acceleration of a point on its rim? (Take $\pi = \frac{22}{7}$.)",
     r"$55.3\text{ m/s}^2$", [r"$4.4\text{ m/s}^2$", r"$13.8\text{ m/s}^2$", r"$1.4\text{ m/s}^2$"], "A", r"""
1. Angular velocity: $\omega = 2 \times 2\pi = 4 \times \dfrac{22}{7} = 12.57\text{ rad/s}$
2. Speed of the rim: $v = r\omega = 0.35 \times 12.57 = 4.4\text{ m/s}$
3. $a = \dfrac{v^2}{r} = \dfrac{4.4^2}{0.35} = 55.3\text{ m/s}^2$

Option $4.4\text{ m/s}^2$ stops at the speed, 4.4 m/s. Option $13.8\text{ m/s}^2$ uses only one revolution per second. Option $1.4\text{ m/s}^2$ uses 2 rad/s as the angular velocity.
""", Q(w ** 2 * F("0.35"), "m/s^2"), [Q(w * F("0.35"), "m/s^2"), Q((w / 2) ** 2 * F("0.35"), "m/s^2"), Q(4 * F("0.35"), "m/s^2")], rounded=True)

idea("hard", CIRC, "A car takes a level bend too fast on a wet road and skids off. Which statement explains this best?",
     "Friction is too small to provide the centripetal force the car needs", ["The centripetal force pushes the car outwards", "The car's weight is less on a wet road", "The centripetal force needed gets smaller as the speed increases"], "B", r"""
On a level bend, friction between the tyres and the road provides the centripetal force. At a high speed the car needs a **large** force, because $F = \dfrac{mv^2}{r}$. On a wet road, the friction available is **small**. The car cannot turn sharply enough, so it slides off in a straighter path.

Option The centripetal force pushes the car outwards is wrong because a centripetal force always acts towards the centre. Option The car's weight is less on a wet road is wrong because rain does not change the pull of gravity. Option The centripetal force needed gets smaller as the speed increases is the opposite of what happens.
""", "Book 1, pages 25-26")

paper.write(sys.argv[1])
