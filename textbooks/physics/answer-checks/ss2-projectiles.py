r"""SS2 Projectiles questions (New School Physics, Book 2, Chapter 3, pages 134-140).

Original questions that follow the chapter. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss2-projectiles.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q  # also puts mcq.py on the path
from mcq import Ratio

paper = Paper("Motion")
calc, idea = paper.calc, paper.idea
P = "Projectiles"
sin, cos = (lambda d: math.sin(math.radians(d))), (lambda d: math.cos(math.radians(d)))
deg = math.degrees

# ======================= EASY =======================
idea("easy", P, "A stone is thrown at an angle to the ground. Air resistance is very small. What is the shape of its path?",
     "A parabola", ["A straight line", "A circle", "A zig-zag"], "A", r"""
The stone moves forward at a constant speed while gravity changes its vertical speed. The two motions together give a curve called a **parabola**.

Option A straight line would need gravity to be absent. Option A circle would need a force that always points to a centre. Option A zig-zag would need sudden pushes from the side.
""", "Book 2, page 134")

idea("easy", P, "A ball is thrown at an angle into the air. Air resistance is very small. Which of these stays **constant** while the ball is in the air?",
     "Its horizontal velocity", ["Its vertical velocity", "Its height", "Its speed"], "B", r"""
Gravity acts only downwards. No force acts sideways, so the **horizontal velocity** does not change.

Option Its vertical velocity falls on the way up and grows on the way down. Option Its height rises and then falls. Option Its speed changes because the vertical part of the velocity changes.
""", "Book 2, page 135")

calc("easy", P, "A ball rolls off a high shelf with a horizontal velocity of 8 m/s. It reaches the floor 1.5 s later. How far does it travel **horizontally** in this time?",
     "12 m", ["11.25 m", "5.3 m", "9.5 m"], "C", r"""
The horizontal velocity is constant:

$x = 8 \times 1.5 = 12\text{ m}$

Option 11.25 m is $\dfrac{1}{2}gt^2$, the distance the ball **falls**. Option 5.3 m divides the velocity by the time. Option 9.5 m adds the two numbers.
""", Q(12, "m"), [Q(5 * F(9, 4), "m"), Q(8 / F(3, 2), "m"), Q(9.5, "m")], rounded=True)

calc("easy", P, r"An arrow is shot at 24 m/s at $30^\circ$ to the horizontal. What is the **vertical** component of its velocity at the start? ($\sin 30^\circ = 0.5$, $\cos 30^\circ = 0.866$)",
     "12 m/s", ["20.8 m/s", "24 m/s", "48 m/s"], "D", r"""
$u_y = u\sin\theta = 24 \times 0.5 = 12\text{ m/s}$

Option 20.8 m/s uses the cosine, which gives the horizontal component. Option 24 m/s is the whole velocity. Option 48 m/s divides by 0.5, but a component cannot be larger than the velocity.
""", Q(24 * sin(30), "m/s"), [Q(24 * cos(30), "m/s"), Q(24, "m/s"), Q(48, "m/s")], rounded=True)

idea("easy", P, "Which of these moves as a **projectile**?",
     "A football in the air after it is kicked", ["A car going down a hill", "An aeroplane flying with its engines on", "A lift going up in a tall building"], "A", r"""
A projectile is thrown or launched, and then moves freely under **gravity** alone, apart from air resistance.

Option A car going down a hill is held up by the road. Option An aeroplane flying with its engines on is pushed forward and held up by its wings. Option A lift going up in a tall building is pulled by a cable.
""", "Book 2, page 134")

idea("easy", P, "What is the **range** of a projectile on level ground?",
     "The horizontal distance from where it starts to where it lands", ["The greatest height that it reaches", "The length of its curved path", "The time that it spends in the air"], "B", r"""
The range is the **horizontal** distance from the starting point to the point where the projectile comes back to the same level.

Option The greatest height that it reaches is called the maximum height. Option The length of its curved path is longer than the range. Option The time that it spends in the air is called the time of flight.
""", "Book 2, page 137")

idea("easy", P, "A stone is thrown at an angle into the air. What is the **vertical** component of its velocity at the highest point?",
     "Zero", ["Equal to its horizontal velocity", "Its greatest value", "Equal to its vertical velocity at the start"], "C", r"""
At the highest point the stone has stopped rising and has not yet started to fall, so its vertical velocity is **zero**. It is still moving forward.

Option Equal to its horizontal velocity is wrong because only the horizontal velocity is left at the top. Option Its greatest value happens when the stone is thrown and when it lands. Option Equal to its vertical velocity at the start is wrong because gravity has taken all of it away.
""", "Book 2, page 136")

calc("easy", P, "A javelin takes 1.8 s to rise to its greatest height. It lands at the same level from which it was thrown. What is its total time of flight? Ignore air resistance.",
     "3.6 s", ["1.8 s", "0.9 s", "5.4 s"], "D", r"""
The time to come down is equal to the time to go up:

$T = 2 \times 1.8 = 3.6\text{ s}$

Option 1.8 s is only the time to go up. Option 0.9 s halves it instead of doubling it. Option 5.4 s multiplies by 3.
""", Q(3.6, "s"), [Q(1.8, "s"), Q(0.9, "s"), Q(5.4, "s")])

# ======================= MEDIUM =======================
calc("medium", P, r"A marble rolls off a table 1.25 m high with a horizontal velocity of 3 m/s. How far from the foot of the table does it land? (Take $g = 10\text{ m/s}^2$)",
     "1.5 m", ["3.75 m", "0.75 m", "1.06 m"], "A", r"""
1. Time to fall: $1.25 = \dfrac{1}{2} \times 10 \times t^2$, so $t^2 = 0.25$ and $t = 0.5\text{ s}$
2. Horizontal distance: $3 \times 0.5 = 1.5\text{ m}$

Option 3.75 m multiplies the velocity by the height. Option 0.75 m forgets the square root and uses 0.25 s. Option 1.06 m leaves out the $\dfrac{1}{2}$ when finding the time.
""", Q(3 * math.sqrt(.25), "m"), [Q(3.75, "m"), Q(.75, "m"), Q(3 * math.sqrt(.125), "m")], rounded=True)

calc("medium", P, r"A ball is kicked at 50 m/s at an angle $\theta$ to level ground, where $\sin\theta = 0.6$ and $\cos\theta = 0.8$. What is its time of flight? (Take $g = 10\text{ m/s}^2$)",
     "6 s", ["3 s", "8 s", "10 s"], "B", r"""
$T = \dfrac{2u\sin\theta}{g} = \dfrac{2 \times 50 \times 0.6}{10} = 6\text{ s}$

Option 3 s is only the time to reach the highest point. Option 8 s uses $\cos\theta$ instead of $\sin\theta$. Option 10 s leaves out $\sin\theta$, as if the ball were kicked straight up.
""", Q(6, "s"), [Q(3, "s"), Q(8, "s"), Q(10, "s")])

calc("medium", P, r"A jet of water leaves a hose at 40 m/s at $30^\circ$ to the horizontal. What is the greatest height it can reach above the nozzle? (Take $g = 10\text{ m/s}^2$, $\sin 30^\circ = 0.5$, $\cos 30^\circ = 0.866$)",
     "20 m", ["40 m", "80 m", "60 m"], "C", r"""
The vertical component at the start is $40 \times 0.5 = 20\text{ m/s}$.

$H = \dfrac{u^2\sin^2\theta}{2g} = \dfrac{20^2}{2 \times 10} = 20\text{ m}$

Option 40 m leaves out the 2 in $2g$. Option 80 m uses the full 40 m/s, as if the water were shot straight up. Option 60 m uses the cosine instead of the sine.
""", Q((40 * sin(30)) ** 2 / 20, "m"), [Q(40, "m"), Q(80, "m"), Q((40 * cos(30)) ** 2 / 20, "m")], rounded=True)

calc("medium", P, r"The greatest speed at which a boy can throw a ball is 30 m/s. What is the **greatest** range he can get on level ground? (Take $g = 10\text{ m/s}^2$ and ignore air resistance.)",
     "90 m", ["45 m", "180 m", "63.6 m"], "D", r"""
The range is $R = \dfrac{u^2\sin 2\theta}{g}$. It is greatest at $\theta = 45^\circ$, because $\sin 90^\circ = 1$:

$R = \dfrac{30^2}{10} = 90\text{ m}$

Option 45 m uses $2g$, which belongs to the formula for height. Option 180 m multiplies by 2 as well. Option 63.6 m uses $\sin 45^\circ$ instead of $\sin 90^\circ$.
""", Q(900 * sin(90) / 10, "m"), [Q(45, "m"), Q(180, "m"), Q(90 * sin(45), "m")], rounded=True)

idea("medium", P, "Two identical balls are at the same height. Ball X is dropped from rest. At the same moment, ball Y is thrown **horizontally**. Which ball hits the level ground first? Ignore air resistance.",
     "They hit the ground together", ["Ball X, because its path is shorter", "Ball Y, because it moves faster", "Ball X, because Y has a horizontal force on it"], "A", r"""
Both balls start with no **vertical** velocity, and both fall with the same acceleration $g$. So they take the same time to fall. The horizontal motion of Y does not change its vertical motion.

Option Ball X, because its path is shorter forgets that Y covers its longer path at a higher speed. Option Ball Y, because it moves faster is wrong because its extra speed is horizontal. Option Ball X, because Y has a horizontal force on it is wrong because, after Y is thrown, no horizontal force acts on it.
""", "Book 2, page 135")

idea("medium", P, "An aeroplane flies level at a constant velocity and releases a sack of food. Air resistance on the sack is very small. Where is the aeroplane when the sack hits the ground?",
     "Directly above the sack", ["Far ahead of the sack", "Far behind the sack", "Directly above the point of release"], "B", r"""
The sack leaves the aeroplane with the same **horizontal velocity** as the aeroplane, and it keeps this velocity as it falls. So the aeroplane stays directly above it.

Option Far ahead of the sack would need the sack to lose its horizontal velocity at once. Option Far behind the sack would need the sack to move forward faster than the aeroplane. Option Directly above the point of release would need the aeroplane to stop.
""", "Book 2, page 137")

calc("medium", P, r"A ball thrown at $25^\circ$ to the horizontal has a certain range on level ground. It is thrown again at the same speed. At what other angle will it have the **same** range?",
     r"$65^\circ$", [r"$50^\circ$", r"$20^\circ$", r"$75^\circ$"], "C", r"""
The range depends on $\sin 2\theta$. Two angles give the same range when they add up to $90^\circ$:

$90^\circ - 25^\circ = 65^\circ$

Check: $\sin 50^\circ = \sin 130^\circ$.

Option $50^\circ$ doubles the angle. Option $20^\circ$ subtracts 25 from 45. Option $75^\circ$ subtracts 25 from 100.
""", F(90 - 25), [F(50), F(20), F(75)])

calc("medium", P, r"A stone is thrown at 20 m/s at $60^\circ$ to the horizontal. What is its speed at the **highest point** of its path? ($\cos 60^\circ = 0.5$, $\sin 60^\circ = 0.866$)",
     "10 m/s", ["0 m/s", "17.3 m/s", "20 m/s"], "D", r"""
At the top the vertical velocity is zero. Only the horizontal velocity is left, and it never changes:

$u\cos\theta = 20 \times 0.5 = 10\text{ m/s}$

Option 0 m/s is only the **vertical** velocity at the top. Option 17.3 m/s is the vertical component at the start. Option 20 m/s is the speed at the start.
""", Q(20 * cos(60), "m/s"), [Q(0, "m/s"), Q(20 * sin(60), "m/s"), Q(20, "m/s")], rounded=True)

calc("medium", P, r"A stone is thrown horizontally at 12 m/s from a cliff and hits the sea 1.6 s later. What is its **speed** when it hits the sea? (Take $g = 10\text{ m/s}^2$)",
     "20 m/s", ["28 m/s", "16 m/s", "12 m/s"], "A", r"""
- Horizontal velocity: 12 m/s (constant)
- Vertical velocity: $gt = 10 \times 1.6 = 16\text{ m/s}$

These are at right angles:

$v = \sqrt{12^2 + 16^2} = \sqrt{400} = 20\text{ m/s}$

Option 28 m/s adds the two parts. Option 16 m/s is only the vertical part. Option 12 m/s is only the horizontal part.
""", Q(math.hypot(12, 16), "m/s"), [Q(28, "m/s"), Q(16, "m/s"), Q(12, "m/s")])

calc("medium", P, r"A golf ball is hit at 20 m/s at $15^\circ$ to level ground. What is its range? (Take $g = 10\text{ m/s}^2$ and ignore air resistance.)",
     "20 m", ["40 m", "10.4 m", "38.6 m"], "B", r"""
$R = \dfrac{u^2\sin 2\theta}{g} = \dfrac{20^2 \times \sin 30^\circ}{10} = \dfrac{400 \times 0.5}{10} = 20\text{ m}$

Option 40 m leaves out $\sin 2\theta$. Option 10.4 m uses $\sin 15^\circ$ and forgets to double the angle. Option 38.6 m uses $\cos 15^\circ$.
""", Q(40 * sin(30), "m"), [Q(40, "m"), Q(40 * sin(15), "m"), Q(40 * cos(15), "m")], rounded=True)

calc("medium", P, "A stone is thrown at a certain angle and speed. It is then thrown again at the same angle but at **twice** the speed. How many times as large is the range on level ground? Ignore air resistance.",
     "4 times", ["2 times", "3 times", "8 times"], "C", r"""
$R = \dfrac{u^2\sin 2\theta}{g}$, so the range depends on the **square** of the speed:

$2^2 = 4$ times

The stone has twice the horizontal velocity, and it also stays in the air for twice the time.

Option 2 times allows for only one of these two effects. Option 3 times adds $2 + 1$. Option 8 times cubes the 2.
""", F(2 ** 2), [F(2), F(3), F(8)])

# ======================= HARD =======================
calc("hard", P, r"A ball thrown at 40 m/s has a range of 80 m on level ground. What is the **smaller** possible angle at which it was thrown? (Take $g = 10\text{ m/s}^2$)",
     r"$15^\circ$", [r"$30^\circ$", r"$45^\circ$", r"$75^\circ$"], "D", r"""
$R = \dfrac{u^2\sin 2\theta}{g}$, so $\sin 2\theta = \dfrac{Rg}{u^2} = \dfrac{80 \times 10}{1600} = 0.5$

$2\theta = 30^\circ$ or $150^\circ$, so $\theta = 15^\circ$ or $75^\circ$. The smaller angle is $15^\circ$.

Option $30^\circ$ forgets to halve $2\theta$. Option $45^\circ$ gives the greatest range, which is 160 m. Option $75^\circ$ is the larger of the two angles.
""", deg(math.asin(.5)) / 2, [deg(math.asin(.5)), 45.0, 90 - deg(math.asin(.5)) / 2], rounded=True)

calc("hard", P, r"A ball is thrown on level ground. It is in the air for 4 s and lands 60 m away. At what speed was it thrown? (Take $g = 10\text{ m/s}^2$)",
     "25 m/s", ["35 m/s", "15 m/s", "20 m/s"], "A", r"""
- Horizontal velocity: $\dfrac{60}{4} = 15\text{ m/s}$
- The ball rises for half the time, 2 s, so its vertical velocity at the start is $10 \times 2 = 20\text{ m/s}$

$u = \sqrt{15^2 + 20^2} = 25\text{ m/s}$

Option 35 m/s adds the two components. Option 15 m/s is only the horizontal component. Option 20 m/s is only the vertical component.
""", Q(math.hypot(15, 20), "m/s"), [Q(35, "m/s"), Q(15, "m/s"), Q(20, "m/s")])

calc("hard", P, r"A stone is thrown at 40 m/s at $30^\circ$ **above** the horizontal from the top of a cliff 25 m high. How long is it in the air before it reaches the sea? (Take $g = 10\text{ m/s}^2$, $\sin 30^\circ = 0.5$)",
     "5 s", ["4 s", "1 s", "2.2 s"], "B", r"""
The vertical velocity at the start is $40 \times 0.5 = 20\text{ m/s}$ upwards. The sea is at $-25\text{ m}$:

$-25 = 20t - 5t^2$

$t^2 - 4t - 5 = 0$, so $(t - 5)(t + 1) = 0$

$t = 5\text{ s}$

Option 4 s is the time to come back to the level of the cliff top. Option 1 s is for a stone thrown at the same angle **below** the horizontal. Option 2.2 s is for a stone thrown horizontally.
""", Q(2 + math.sqrt(4 + 5), "s"), [Q(4, "s"), Q(-2 + math.sqrt(9), "s"), Q(math.sqrt(5), "s")], rounded=True)

calc("hard", P, r"A stone is thrown horizontally at 15 m/s from the top of a building 20 m high. At what angle to the **horizontal** is it moving when it hits the ground? (Take $g = 10\text{ m/s}^2$)",
     r"$53.1^\circ$", [r"$36.9^\circ$", r"$45.0^\circ$", r"$48.6^\circ$"], "C", r"""
1. Vertical velocity at the ground: $v_y^2 = 2gh = 2 \times 10 \times 20 = 400$, so $v_y = 20\text{ m/s}$
2. Horizontal velocity: 15 m/s
3. $\tan\theta = \dfrac{20}{15}$, so $\theta = 53.1^\circ$

Option $36.9^\circ$ is the angle to the **vertical**. Option $45.0^\circ$ would need the two velocities to be equal. Option $48.6^\circ$ uses $\sin\theta = \dfrac{15}{20}$, but 20 m/s is not the hypotenuse.
""", deg(math.atan(20 / 15)), [deg(math.atan(15 / 20)), 45.0, deg(math.asin(.75))], rounded=True)

calc("hard", P, r"A footballer kicks a ball at 20 m/s at $45^\circ$ towards a wall 10 m away. How high above the ground does the ball hit the wall? (Take $g = 10\text{ m/s}^2$)",
     "7.5 m", ["10 m", "2.5 m", "5 m"], "D", r"""
At $45^\circ$ both components are $20 \times 0.7071 = 14.14\text{ m/s}$.

1. Time to reach the wall: $\dfrac{10}{14.14} = 0.7071\text{ s}$
2. Height: $14.14 \times 0.7071 - \dfrac{1}{2} \times 10 \times 0.7071^2 = 10 - 2.5 = 7.5\text{ m}$

Option 10 m is the height the ball would reach without gravity. Option 2.5 m is only the distance that gravity pulls it down. Option 5 m leaves out the $\dfrac{1}{2}$ in $\dfrac{1}{2}gt^2$.
""", Q(10 - 5 * (10 / (20 * sin(45))) ** 2, "m"), [Q(10, "m"), Q(2.5, "m"), Q(5, "m")], rounded=True)

calc("hard", P, r"A ball is thrown at $45^\circ$ to level ground. What is the ratio of its range to its greatest height? Ignore air resistance.",
     "$4 : 1$", ["$2 : 1$", "$1 : 1$", "$1 : 4$"], "A", r"""
- Range: $\dfrac{u^2\sin 90^\circ}{g} = \dfrac{u^2}{g}$
- Greatest height: $\dfrac{u^2\sin^2 45^\circ}{2g} = \dfrac{u^2 \times 0.5}{2g} = \dfrac{u^2}{4g}$

$\text{Ratio} = \dfrac{u^2}{g} : \dfrac{u^2}{4g} = 4 : 1$

Option $2 : 1$ forgets $\sin^2 45^\circ = 0.5$ in the height. Option $1 : 1$ would need the ball to go as high as it goes far. Option $1 : 4$ gives the ratio the wrong way round.
""", Ratio(1, F(1, 4)), [Ratio(1, F(1, 2)), Ratio(1, 1), Ratio(F(1, 4), 1)])

calc("hard", P, r"A relief aeroplane flies level at 180 m/s, 720 m above the ground. How far **before** the target (measured along the ground) must it release a sack of rice? (Take $g = 10\text{ m/s}^2$ and ignore air resistance.)",
     "2160 m", ["25,920 m", "1527 m", "720 m"], "B", r"""
1. Time to fall: $720 = 5t^2$, so $t^2 = 144$ and $t = 12\text{ s}$
2. Horizontal distance in this time: $180 \times 12 = 2160\text{ m}$

Option 25,920 m forgets the square root and uses 144 s. Option 1527 m leaves out the $\dfrac{1}{2}$ in $\dfrac{1}{2}gt^2$. Option 720 m is the height, not the distance along the ground.
""", Q(180 * math.sqrt(144), "m"), [Q(180 * 144, "m"), Q(180 * math.sqrt(72), "m"), Q(720, "m")], rounded=True)

paper.write(sys.argv[1])
