r"""SS2 Equations of motion questions (New School Physics, Book 2, Chapter 2, pages 125-133).

Original questions that follow the chapter. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss2-equations-of-motion.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q  # also puts mcq.py on the path
from mcq import Ratio

paper = Paper("Motion")
calc, idea = paper.calc, paper.idea
E, G = "Equations of motion", "Graphs of motion"

# ======================= EASY =======================
calc("easy", E, r"A cyclist moving at 4 m/s accelerates uniformly at $3\text{ m/s}^2$ for 6 s. What is the final speed?",
     "22 m/s", ["42 m/s", "18 m/s", "13 m/s"], "A", r"""
$v = u + at = 4 + 3 \times 6 = 4 + 18 = 22\text{ m/s}$

Option 42 m/s adds first: $(4 + 3) \times 6$. Option 18 m/s is only the **increase** in speed. Option 13 m/s adds all three numbers.
""", Q(4 + 18, "m/s"), [Q(42, "m/s"), Q(18, "m/s"), Q(13, "m/s")])

calc("easy", E, r"A coconut falls from rest. What is its speed after 3 s? Ignore air resistance. (Take $g = 10\text{ m/s}^2$)",
     "30 m/s", ["45 m/s", "13 m/s", "3.3 m/s"], "B", r"""
$v = u + gt = 0 + 10 \times 3 = 30\text{ m/s}$

Option 45 m/s has the number for the **distance** fallen, $\dfrac{1}{2}gt^2 = 45\text{ m}$. Option 13 m/s adds 10 and 3. Option 3.3 m/s divides 10 by 3.
""", Q(30, "m/s"), [Q(45, "m/s"), Q(13, "m/s"), Q(F(10, 3), "m/s")], rounded=True)

idea("easy", E, r"A ball is thrown straight up. What is its acceleration at the **highest point** of its flight? Ignore air resistance. (Take $g = 10\text{ m/s}^2$)",
     r"$10\text{ m/s}^2$ downwards", ["Zero", r"$10\text{ m/s}^2$ upwards", r"$5\text{ m/s}^2$ downwards"], "C", r"""
Gravity pulls on the ball all the time, so its acceleration is always $10\text{ m/s}^2$ downwards. This is true going up, coming down and at the top.

Option Zero is the **velocity** at the top, not the acceleration. If both were zero, the ball would stay there. Option $10\text{ m/s}^2$ upwards is wrong because gravity acts downwards. Option $5\text{ m/s}^2$ downwards is wrong because $g$ does not change on the way.
""", "Book 2, page 130")

calc("easy", E, "A bus speeds up uniformly from 6 m/s to 14 m/s in 5 s. How far does it travel in this time?",
     "50 m", ["100 m", "40 m", "70 m"], "D", r"""
$s = \dfrac{1}{2}(u + v)t = \dfrac{1}{2}(6 + 14) \times 5 = 10 \times 5 = 50\text{ m}$

Option 100 m leaves out the $\dfrac{1}{2}$. Option 40 m uses the **difference** of the speeds. Option 70 m uses the final speed for the whole time.
""", Q(F(6 + 14, 2) * 5, "m"), [Q(100, "m"), Q(8 * 5, "m"), Q(14 * 5, "m")])

idea("easy", G, "What does the **gradient** of a velocity–time graph give?",
     "Acceleration", ["Displacement", "Average speed", "Total distance"], "A", r"""
The gradient is the change in velocity divided by the time taken, which is the **acceleration**.

Option Displacement is the **area** under the graph. Option Average speed is the total distance divided by the total time. Option Total distance also comes from the area, not from the gradient.
""", "Book 2, page 126")

calc("easy", E, r"A car starts from rest and accelerates at $6\text{ m/s}^2$ over a distance of 12 m. What is its final speed?",
     "12 m/s", ["144 m/s", "8.5 m/s", "72 m/s"], "B", r"""
The time is not given, so use:

$v^2 = u^2 + 2as = 0 + 2 \times 6 \times 12 = 144$

$v = 12\text{ m/s}$

Option 144 m/s forgets the square root. Option 8.5 m/s leaves out the 2 in $2as$. Option 72 m/s multiplies the acceleration by the distance.
""", Q(math.sqrt(144), "m/s"), [Q(144, "m/s"), Q(math.sqrt(72), "m/s"), Q(72, "m/s")], rounded=True)

calc("easy", E, r"A stone is dropped from rest into a deep dry well and hits the bottom after 4 s. How deep is the well? (Take $g = 10\text{ m/s}^2$)",
     "80 m", ["40 m", "160 m", "20 m"], "C", r"""
$h = \dfrac{1}{2}gt^2 = \dfrac{1}{2} \times 10 \times 4^2 = 80\text{ m}$

Option 40 m has the number for the final **speed**, $gt$. Option 160 m leaves out the $\dfrac{1}{2}$. Option 20 m forgets to square the time.
""", Q(5 * 16, "m"), [Q(40, "m"), Q(160, "m"), Q(20, "m")])

calc("easy", E, r"A ball is thrown straight up at 30 m/s. How long does it take to reach its highest point? (Take $g = 10\text{ m/s}^2$)",
     "3 s", ["6 s", "300 s", "0.33 s"], "D", r"""
At the highest point, $v = 0$:

$0 = 30 - 10t$, so $t = 3\text{ s}$

Option 6 s is the time to go up **and** come back down. Option 300 s multiplies the speed by $g$. Option 0.33 s divides $g$ by the speed.
""", Q(3, "s"), [Q(6, "s"), Q(300, "s"), Q(F(1, 3), "s")], rounded=True)

# ======================= MEDIUM =======================
calc("medium", E, r"The brakes of a car moving at 20 m/s give it a uniform retardation of $4\text{ m/s}^2$. How far does the car travel before it stops?",
     "50 m", ["100 m", "5 m", "2.5 m"], "A", r"""
At the end $v = 0$, and the acceleration is $-4\text{ m/s}^2$:

$0 = 20^2 - 2 \times 4 \times s$

$s = \dfrac{400}{8} = 50\text{ m}$

Option 100 m leaves out the 2 in $2as$. Option 5 m has the number for the **time** to stop, $\dfrac{20}{4} = 5\text{ s}$. Option 2.5 m forgets to square the speed.
""", Q(F(400, 8), "m"), [Q(100, "m"), Q(5, "m"), Q(F(20, 8), "m")])

calc("medium", E, r"A stone is thrown straight **down** at 5 m/s from a bridge and hits the water 2 s later. How high is the bridge above the water? (Take $g = 10\text{ m/s}^2$)",
     "30 m", ["20 m", "50 m", "10 m"], "B", r"""
$h = ut + \dfrac{1}{2}gt^2 = 5 \times 2 + \dfrac{1}{2} \times 10 \times 2^2 = 10 + 20 = 30\text{ m}$

Option 20 m leaves out $ut$, as if the stone were dropped. Option 50 m leaves out the $\dfrac{1}{2}$. Option 10 m leaves out the effect of gravity.
""", Q(10 + 20, "m"), [Q(20, "m"), Q(50, "m"), Q(10, "m")])

calc("medium", E, r"A train moving at 54 km/h accelerates uniformly at $0.5\text{ m/s}^2$ for 20 s. What is its final speed?",
     "25 m/s", ["64 m/s", "10 m/s", "37 m/s"], "C", r"""
1. Change the units: $54\text{ km/h} = \dfrac{54}{3.6} = 15\text{ m/s}$
2. $v = u + at = 15 + 0.5 \times 20 = 25\text{ m/s}$

Option 64 m/s adds 10 to 54 without changing km/h to m/s. Option 10 m/s is only the increase in speed. Option 37 m/s halves 54 instead of dividing it by 3.6.
""", Q(15 + 10, "m/s"), [Q(64, "m/s"), Q(10, "m/s"), Q(27 + 10, "m/s")])

calc("medium", E, "A ball is thrown straight up and reaches a certain height. It is then thrown again with **twice** the speed. How many times as high does it go? Ignore air resistance.",
     "4 times", ["2 times", "1.4 times", "8 times"], "D", r"""
At the top $v = 0$, so $h = \dfrac{u^2}{2g}$. The height depends on the **square** of the speed:

$2^2 = 4$ times

Option 2 times forgets to square the speed. Option 1.4 times takes the square root of 2. Option 8 times cubes the 2.
""", F(4), [F(2), F(math.isqrt(2 * 10 ** 12), 10 ** 6), F(8)], rounded=True)

calc("medium", E, "A sprinter starts from rest and covers 100 m in 10 s with uniform acceleration. What is the acceleration?",
     r"$2\text{ m/s}^2$", [r"$1\text{ m/s}^2$", r"$10\text{ m/s}^2$", r"$20\text{ m/s}^2$"], "A", r"""
$s = ut + \dfrac{1}{2}at^2$ with $u = 0$:

$100 = \dfrac{1}{2} \times a \times 10^2 = 50a$

$a = 2\text{ m/s}^2$

Option $1\text{ m/s}^2$ leaves out the $\dfrac{1}{2}$. Option $10\text{ m/s}^2$ has the number for the average speed, $\dfrac{100}{10}$. Option $20\text{ m/s}^2$ forgets to square the time.
""", Q(2, "m/s^2"), [Q(1, "m/s^2"), Q(10, "m/s^2"), Q(20, "m/s^2")])

calc("medium", G, "A lift starts from rest and reaches 3 m/s in 2 s. It moves at this speed for 8 s and then slows uniformly to rest in 3 s. What total distance does it travel?",
     "31.5 m", ["39 m", "24 m", "27 m"], "B", r"""
The distance is the area under the velocity–time graph, which is a trapezium:

- Speeding up: $\dfrac{1}{2} \times 2 \times 3 = 3\text{ m}$
- Steady speed: $8 \times 3 = 24\text{ m}$
- Slowing down: $\dfrac{1}{2} \times 3 \times 3 = 4.5\text{ m}$

$\text{Total} = 31.5\text{ m}$

Option 39 m uses 3 m/s for all 13 s. Option 24 m counts only the steady part. Option 27 m leaves out the slowing down.
""", Q(3 + 24 + F(9, 2), "m"), [Q(39, "m"), Q(24, "m"), Q(27, "m")])

calc("medium", E, r"A block slides from rest down a smooth slope at $30^\circ$ to the horizontal. How far does it slide in 4 s? (Take $g = 10\text{ m/s}^2$, $\sin 30^\circ = 0.5$, $\cos 30^\circ = 0.866$)",
     "40 m", ["80 m", "20 m", "69.3 m"], "C", r"""
1. Acceleration down the slope: $g\sin 30^\circ = 5\text{ m/s}^2$
2. $s = \dfrac{1}{2}at^2 = \dfrac{1}{2} \times 5 \times 4^2 = 40\text{ m}$

Option 80 m uses the full value of $g$, as if the block fell freely. Option 20 m has the number for the final speed, $at$. Option 69.3 m uses $g\cos 30^\circ$.
""", Q(F(5, 2) * 16, "m"), [Q(80, "m"), Q(20, "m"), Q(5 * math.cos(math.radians(30)) * 16, "m")], rounded=True)

calc("medium", E, "A girl throws a ball straight up at 15 m/s and catches it at the same height. What is its speed just before she catches it? Ignore air resistance.",
     "15 m/s", ["0 m/s", "30 m/s", "7.5 m/s"], "D", r"""
The way down is the exact reverse of the way up. The ball gains on the way down the same speed that it lost on the way up, so it returns at **15 m/s**.

From $v^2 = u^2 - 2gh$ with $h = 0$: $v^2 = u^2$.

Option 0 m/s is the speed at the **top**. Option 30 m/s doubles the speed, but the ball falls only the height that it climbed. Option 7.5 m/s halves it, but no energy is lost.
""", Q(math.sqrt(15 ** 2 - 2 * 10 * 0), "m/s"), [Q(0, "m/s"), Q(30, "m/s"), Q(7.5, "m/s")])

calc("medium", E, r"An arrow is shot straight up at 25 m/s. How high above its starting point is it after 3 s? (Take $g = 10\text{ m/s}^2$)",
     "30 m", ["120 m", "75 m", "45 m"], "A", r"""
$h = ut - \dfrac{1}{2}gt^2 = 25 \times 3 - \dfrac{1}{2} \times 10 \times 3^2 = 75 - 45 = 30\text{ m}$

Option 120 m adds the 45, but gravity acts against the upward motion. Option 75 m ignores gravity. Option 45 m is only $\dfrac{1}{2}gt^2$.
""", Q(75 - 45, "m"), [Q(120, "m"), Q(75, "m"), Q(45, "m")])

calc("medium", E, r"A ball is thrown straight up from the ground at 20 m/s. At what two times is it **15 m** above the ground? (Take $g = 10\text{ m/s}^2$)",
     "1 s and 3 s", ["1 s and 4 s", "2 s and 4 s", "1 s and 2 s"], "B", r"""
$h = ut - \dfrac{1}{2}gt^2$

$15 = 20t - 5t^2$

$t^2 - 4t + 3 = 0$, so $(t - 1)(t - 3) = 0$

It passes 15 m at **1 s** on the way up and at **3 s** on the way down.

Option 1 s and 4 s uses 4 s, when the ball is back on the ground. Option 2 s and 4 s gives the times at the top and at the ground. Option 1 s and 2 s uses 2 s, when the ball is at its highest point, 20 m.
""", tuple(Q(2 + s, "s") for s in (-1, 1)), [(Q(1, "s"), Q(4, "s")), (Q(2, "s"), Q(4, "s")), (Q(1, "s"), Q(2, "s"))])

calc("medium", E, r"A trolley starts from rest with a uniform acceleration of $4\text{ m/s}^2$. How far does it travel **during the third second**?",
     "10 m", ["18 m", "12 m", "6 m"], "C", r"""
The third second is from $t = 2\text{ s}$ to $t = 3\text{ s}$. With $s = \dfrac{1}{2}at^2 = 2t^2$:

- In 3 s: $2 \times 3^2 = 18\text{ m}$
- In 2 s: $2 \times 2^2 = 8\text{ m}$

$18 - 8 = 10\text{ m}$

Option 18 m is the distance in all three seconds. Option 12 m has the number for the speed at 3 s. Option 6 m shares the 18 m equally, but the trolley covers more in each second than in the one before.
""", Q(2 * 9 - 2 * 4, "m"), [Q(18, "m"), Q(12, "m"), Q(6, "m")])

# ======================= HARD =======================
calc("hard", E, r"A balloon is rising steadily at 10 m/s. When it is 75 m above the ground, a sandbag is released from it. How long does the sandbag take to reach the ground? (Take $g = 10\text{ m/s}^2$)",
     "5 s", ["3.9 s", "3 s", "7.5 s"], "D", r"""
The sandbag starts with the balloon's velocity, 10 m/s **upwards**. Take up as positive. The ground is at $-75\text{ m}$:

$-75 = 10t - 5t^2$

$t^2 - 2t - 15 = 0$, so $(t - 5)(t + 3) = 0$

$t = 5\text{ s}$ (the time cannot be negative)

Option 3.9 s takes the starting velocity as zero. Option 3 s takes the starting velocity as 10 m/s downwards. Option 7.5 s divides 75 m by 10 m/s.
""", Q(1 + math.sqrt(1 + 15), "s"), [Q(math.sqrt(15), "s"), Q(-1 + math.sqrt(1 + 15), "s"), Q(7.5, "s")], rounded=True)

calc("hard", E, r"A driver travelling at 25 m/s sees a cow on the road. It takes the driver 0.6 s to put on the brakes. The car then slows down at $5\text{ m/s}^2$. How far does the car travel from the moment the driver sees the cow?",
     "77.5 m", ["62.5 m", "140 m", "47.5 m"], "A", r"""
1. Before braking, the speed is constant: $25 \times 0.6 = 15\text{ m}$
2. While braking: $s = \dfrac{u^2}{2a} = \dfrac{25^2}{2 \times 5} = 62.5\text{ m}$
3. Total: $15 + 62.5 = 77.5\text{ m}$

Option 62.5 m forgets the distance before the brakes are on. Option 140 m leaves out the 2 in $2as$. Option 47.5 m subtracts the 15 m instead of adding it.
""", Q(15 + F(625, 10), "m"), [Q(62.5, "m"), Q(140, "m"), Q(47.5, "m")])

calc("hard", E, r"A stone is dropped from the top of a building 80 m high. Two seconds later, a second stone is thrown straight down from the same place. Both reach the ground at the same moment. At what speed was the second stone thrown? (Take $g = 10\text{ m/s}^2$)",
     "30 m/s", ["40 m/s", "20 m/s", "60 m/s"], "B", r"""
1. First stone: $80 = 5t^2$, so $t = 4\text{ s}$
2. The second stone has only $4 - 2 = 2\text{ s}$:

$80 = u \times 2 + 5 \times 2^2 = 2u + 20$

$u = 30\text{ m/s}$

Option 40 m/s divides 80 m by 2 s and ignores gravity. Option 20 m/s divides 80 m by the 4 s of the first stone. Option 60 m/s forgets to divide by 2 at the end.
""", Q(F(80 - 20, 2), "m/s"), [Q(40, "m/s"), Q(20, "m/s"), Q(60, "m/s")])

calc("hard", E, r"A car passes a police motorcycle at a steady 20 m/s. At that moment, the motorcycle starts from rest and follows with a uniform acceleration of $4\text{ m/s}^2$. How long does it take to catch the car?",
     "10 s", ["5 s", "80 s", "0.2 s"], "C", r"""
When the motorcycle catches the car, both have travelled the same **distance**:

$20t = \dfrac{1}{2} \times 4 \times t^2 = 2t^2$

$t = 10\text{ s}$

Option 5 s is when the two have the same **speed**. At that time the car is still 50 m ahead. Option 80 s multiplies 20 by 4. Option 0.2 s divides 4 by 20.
""", Q(F(20, 2), "s"), [Q(5, "s"), Q(80, "s"), Q(F(4, 20), "s")])

calc("hard", G, r"A train starts from rest and accelerates at $0.5\text{ m/s}^2$. As soon as it reaches its greatest speed, it slows down at $1.0\text{ m/s}^2$ until it stops. The whole trip takes 60 s. What is its greatest speed?",
     "20 m/s", ["30 m/s", "60 m/s", "15 m/s"], "D", r"""
Let the greatest speed be $v$. The velocity–time graph is a triangle.

- Time to speed up: $\dfrac{v}{0.5} = 2v$
- Time to slow down: $\dfrac{v}{1.0} = v$

$2v + v = 60$, so $v = 20\text{ m/s}$

Option 30 m/s lets the train speed up for all 60 s. Option 60 m/s uses $1.0\text{ m/s}^2$ for all 60 s. Option 15 m/s shares the time equally, but speeding up takes longer than slowing down.
""", Q(60 / (1 / F(1, 2) + 1), "m/s"), [Q(30, "m/s"), Q(60, "m/s"), Q(15, "m/s")])

calc("hard", E, "A car accelerates uniformly along a straight road from A to B. Its speed is 10 m/s at A and 26 m/s at B. What is its speed at the point **halfway in distance** between A and B?",
     "19.7 m/s", ["18 m/s", "27.9 m/s", "16 m/s"], "A", r"""
$v^2$ increases evenly with distance, because $v^2 = u^2 + 2as$. So halfway along, $v^2$ is halfway between $10^2$ and $26^2$:

$v^2 = \dfrac{100 + 676}{2} = 388$, so $v = 19.7\text{ m/s}$

Option 18 m/s is the average of the speeds. It is the speed halfway in **time**. Option 27.9 m/s forgets to halve the sum. Option 16 m/s is the difference between the two speeds.
""", Q(math.sqrt(388), "m/s"), [Q(18, "m/s"), Q(math.sqrt(776), "m/s"), Q(16, "m/s")], rounded=True)

calc("hard", E, r"A stone is dropped from the top of a tower. It falls 35 m during its **last** second. How high is the tower? (Take $g = 10\text{ m/s}^2$)",
     "80 m", ["45 m", "125 m", "61 m"], "B", r"""
Let the whole fall take $t$ seconds:

$5t^2 - 5(t - 1)^2 = 35$

$10t - 5 = 35$, so $t = 4\text{ s}$

$h = 5 \times 4^2 = 80\text{ m}$

Option 45 m is the height fallen **before** the last second. Option 125 m takes the time as 5 s. Option 61 m takes 35 m/s as the final speed, but 35 m/s is the **average** speed in the last second.
""", Q(5 * F(35 + 5, 10) ** 2, "m"), [Q(5 * 9, "m"), Q(5 * 25, "m"), Q(F(35 ** 2, 20), "m")], rounded=True)

paper.write(sys.argv[1])
