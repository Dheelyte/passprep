r"""SS1 Motion questions (New School Physics, Book 1, Chapter 2, sections 2.1-2.3, pages 13-19).

Original questions that follow the chapter: types of motion, relative motion, distance and displacement, speed and velocity,
acceleration, and distance-time and velocity-time graphs (given as points or tables). None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss1-motion.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q

paper = Paper("Motion")
calc, idea = paper.calc, paper.idea
TYPE, SPEED, GRAPH, EQ = "Types of motion and relative motion", "Speed and velocity", "Graphs of motion", "Equations of motion"
PI = F(22, 7)

# ======================= EASY =======================
idea("easy", TYPE, "The needle of a sewing machine moves up and down again and again while cloth is being sewn. What type of motion does the needle have?",
     "Oscillatory motion", ["Random motion", "Rotational motion", "Circular motion"], "A", r"""
The needle moves to and fro over the same path and keeps repeating the movement. That is **oscillatory** (vibratory) motion.

Option Random motion has no fixed path or direction, like smoke particles in air. Option Rotational motion is turning about an axis, like the machine's hand wheel. Option Circular motion follows a circle, but the needle moves in a straight line.
""", "Book 1, pages 13-14")

calc("easy", TYPE, "Two cars travel in the **same** direction on a straight road, one at 90 km/h and the other at 65 km/h. What is the speed of the faster car relative to the slower one?",
     "25 km/h", ["155 km/h", "77.5 km/h", "90 km/h"], "B", r"""
When two bodies move in the same direction, **subtract** their speeds to get the relative speed:

$90 - 65 = 25\text{ km/h}$

To someone in the slower car, the faster car seems to move away at 25 km/h.

Option 155 km/h adds the speeds, which is right only when they move in opposite directions. Option 77.5 km/h is the average of the two speeds. Option 90 km/h is the faster car's speed relative to the ground.
""", Q(90 - 65, "km/h"), [Q(90 + 65, "km/h"), Q(F(90 + 65, 2), "km/h"), Q(90, "km/h")])

calc("easy", SPEED, "Amina walks 60 m due east, then turns round and walks 25 m due west. What is the size of her displacement?",
     "35 m", ["85 m", "60 m", "25 m"], "C", r"""
Displacement is how far she is from her starting point, in a straight line. East and west are opposite directions, so subtract:

$60 - 25 = 35\text{ m}$ (due east)

Option 85 m is the total **distance** she walks. Option 60 m counts only the first part. Option 25 m counts only the second part.
""", Q(60 - 25, "m"), [Q(60 + 25, "m"), Q(60, "m"), Q(25, "m")])

calc("easy", SPEED, "A cyclist covers 450 m in 90 s. What is the cyclist's average speed?",
     "5 m/s", ["0.2 m/s", "7.5 m/s", "360 m/s"], "D", r"""
$\text{Average speed} = \dfrac{\text{distance}}{\text{time}} = \dfrac{450}{90} = 5\text{ m/s}$

Option 0.2 m/s divides the time by the distance. Option 7.5 m/s divides by 60, as if the time were one minute. Option 360 m/s subtracts 90 from 450.
""", Q(F(450, 90), "m/s"), [Q(F(90, 450), "m/s"), Q(F(450, 60), "m/s"), Q(450 - 90, "m/s")])

idea("easy", GRAPH, "Part of a distance–time graph is a horizontal straight line. What is the body doing during that time?",
     "It is at rest", ["It is moving at a constant speed", "It is speeding up", "It is slowing down"], "A", r"""
On a horizontal line, the distance does not change as time passes. The gradient, which gives the speed, is zero. So the body is **at rest**.

Option It is moving at a constant speed gives a straight line that **slopes**. Option It is speeding up gives a curve that gets steeper. Option It is slowing down gives a curve that gets less steep.
""", "Book 1, page 17")

calc("easy", EQ, "A motorcycle speeds up uniformly from 8 m/s to 20 m/s in 4 s. What is its acceleration?",
     r"$3\text{ m/s}^2$", [r"$5\text{ m/s}^2$", r"$7\text{ m/s}^2$", r"$48\text{ m/s}^2$"], "B", r"""
Acceleration is the change in velocity divided by the time:

$a = \dfrac{v - u}{t} = \dfrac{20 - 8}{4} = 3\text{ m/s}^2$

Option $5\text{ m/s}^2$ divides the final velocity by the time and forgets the starting velocity. Option $7\text{ m/s}^2$ adds the two velocities. Option $48\text{ m/s}^2$ multiplies by the time instead of dividing.
""", Q(F(20 - 8, 4), "m/s^2"), [Q(F(20, 4), "m/s^2"), Q(F(20 + 8, 4), "m/s^2"), Q((20 - 8) * 4, "m/s^2")])

calc("easy", SPEED, "An athlete runs exactly **one** complete lap of a circular track of length 400 m and stops at the starting point. What is the size of the athlete's displacement?",
     "0 m", ["400 m", "200 m", "127 m"], "C", r"""
Displacement depends only on where the athlete starts and finishes. The two points are the same, so the displacement is **0 m**.

Option 400 m is the distance run. Option 200 m is the distance run after half a lap. Option 127 m is the diameter of the track, which is the size of the displacement after half a lap.
""", Q(0, "m"), [Q(400, "m"), Q(200, "m"), Q(F(400) / PI, "m")], rounded=True)

idea("easy", GRAPH, "What does the area under a velocity–time graph represent?",
     "Displacement", ["Acceleration", "Average velocity", "Change in velocity"], "D", r"""
The area is velocity × time, and velocity × time gives **displacement**.

Option Acceleration is the **gradient** of a velocity–time graph. Option Average velocity is the displacement divided by the time, so you need one more step after finding the area. Option Change in velocity is read from the velocity axis. It is the final velocity minus the initial velocity.
""", "Book 1, page 28 (summary, point 7)")

# ======================= MEDIUM =======================
calc("medium", TYPE, "Two trains on parallel tracks are 600 m apart and moving **towards** each other at 30 m/s and 20 m/s. How long does it take for the front of one to reach the front of the other?",
     "12 s", ["60 s", "20 s", "30 s"], "A", r"""
They move towards each other, so **add** the speeds to get the relative speed:

$30 + 20 = 50\text{ m/s}$

$t = \dfrac{\text{distance}}{\text{relative speed}} = \dfrac{600}{50} = 12\text{ s}$

Option 60 s subtracts the speeds, as if the trains moved in the same direction. Option 20 s uses only the 30 m/s train. Option 30 s uses only the 20 m/s train.
""", Q(F(600, 30 + 20), "s"), [Q(F(600, 30 - 20), "s"), Q(F(600, 30), "s"), Q(F(600, 20), "s")])

t1, t2 = F(60, 40), F(60, 60)
calc("medium", SPEED, "A bus travels 60 km at 40 km/h and then another 60 km at 60 km/h. What is its average speed for the whole journey?",
     "48 km/h", ["50 km/h", "100 km/h", "24 km/h"], "B", r"""
Average speed is **total distance ÷ total time**, so find each time first.

- First part: $\dfrac{60}{40} = 1.5\text{ h}$
- Second part: $\dfrac{60}{60} = 1\text{ h}$

$\text{Average speed} = \dfrac{60 + 60}{1.5 + 1} = \dfrac{120}{2.5} = 48\text{ km/h}$

Option 50 km/h is the average of the two speeds. That is wrong here because the bus spends more time at 40 km/h. Option 100 km/h adds the two speeds. Option 24 km/h uses the distance of only one part.
""", Q(120 / (t1 + t2), "km/h"), [Q(F(40 + 60, 2), "km/h"), Q(40 + 60, "km/h"), Q(60 / (t1 + t2), "km/h")])

calc("medium", SPEED, "A boy walks 120 m due north and then 50 m due east. The whole walk takes 100 s. What is the size of his average **velocity**?",
     "1.3 m/s", ["1.7 m/s", "0.7 m/s", "1.2 m/s"], "C", r"""
Velocity uses displacement, which is the straight line from start to finish. The two parts are at right angles, so use Pythagoras' theorem:

$s = \sqrt{120^2 + 50^2} = \sqrt{16{,}900} = 130\text{ m}$

$\text{Average velocity} = \dfrac{130}{100} = 1.3\text{ m/s}$

Option 1.7 m/s uses the total distance, 170 m, so it is the average speed. Option 0.7 m/s subtracts 50 from 120. Option 1.2 m/s uses only the walk to the north.
""", Q(math.hypot(120, 50) / 100, "m/s"), [Q(F(170, 100), "m/s"), Q(F(70, 100), "m/s"), Q(F(120, 100), "m/s")])

calc("medium", GRAPH, """The table gives points on the distance–time graph of a toy car. The graph is a straight line between each pair of points.

| Time (s) | 0 | 2 | 4 | 6 | 8 |
|---|---|---|---|---|---|
| Distance (m) | 0 | 10 | 20 | 20 | 35 |

What is the car's speed in the last 2 seconds?""",
     "7.5 m/s", ["4.4 m/s", "17.5 m/s", "15 m/s"], "D", r"""
Speed is the gradient of that part of the graph:

$\text{Speed} = \dfrac{35 - 20}{8 - 6} = \dfrac{15}{2} = 7.5\text{ m/s}$

Option 4.4 m/s is $35 \div 8$, the average speed for the whole time. Option 17.5 m/s divides the whole distance, 35 m, by 2 s. Option 15 m/s is the distance moved in the last 2 s, not yet divided by the time.
""", Q(F(35 - 20, 2), "m/s"), [Q(F(35, 8), "m/s"), Q(F(35, 2), "m/s"), Q(35 - 20, "m/s")], rounded=True)

calc("medium", GRAPH, "On a velocity–time graph, the velocity of a car rises along a straight line from 6 m/s to 18 m/s in 4 s. How far does the car travel in this time?",
     "48 m", ["72 m", "24 m", "96 m"], "A", r"""
The distance is the area under the line. The shape is a trapezium:

$\text{Area} = \dfrac{1}{2}(6 + 18) \times 4 = 48\text{ m}$

Option 72 m is $18 \times 4$, as if the car moved at 18 m/s all the time. Option 24 m is only the triangle above 6 m/s and leaves out the rectangle below it. Option 96 m forgets the $\dfrac{1}{2}$.
""", Q(F(6 + 18, 2) * 4, "m"), [Q(18 * 4, "m"), Q(F(18 - 6, 2) * 4, "m"), Q((6 + 18) * 4, "m")])

calc("medium", EQ, "A train slows down uniformly from 90 km/h to 36 km/h in 10 s. What is its retardation?",
     r"$1.5\text{ m/s}^2$", [r"$5.4\text{ m/s}^2$", r"$2.5\text{ m/s}^2$", r"$3.5\text{ m/s}^2$"], "B", r"""
First change to m/s by multiplying by $\dfrac{1000}{3600}$:

- $90\text{ km/h} = 25\text{ m/s}$
- $36\text{ km/h} = 10\text{ m/s}$

$\text{Retardation} = \dfrac{25 - 10}{10} = 1.5\text{ m/s}^2$

Option $5.4\text{ m/s}^2$ leaves the speeds in km/h. Option $2.5\text{ m/s}^2$ is the retardation if the train stopped completely. Option $3.5\text{ m/s}^2$ adds the two speeds instead of subtracting.
""", Q(F(90 - 36) * F(1000, 3600) / 10, "m/s^2"), [Q(F(90 - 36, 10), "m/s^2"), Q(F(25, 10), "m/s^2"), Q(F(25 + 10, 10), "m/s^2")])

idea("medium", SPEED, "Which of these has a constant speed but a **changing** velocity?",
     "A car going round a roundabout at a steady 20 km/h", ["A stone falling freely from a roof", "A train moving along a straight track at a steady 80 km/h", "A bus slowing down on a straight road as it reaches a bus stop"], "C", r"""
Velocity has size **and** direction. The car's speed stays at 20 km/h, but its direction keeps changing as it goes round, so its velocity changes.

Option A stone falling freely from a roof gets faster, so its speed is not constant. Option A train moving along a straight track at a steady 80 km/h keeps the same speed and direction, so its velocity is constant. Option A bus slowing down on a straight road as it reaches a bus stop has a changing speed.
""", "Book 1, pages 16-17")

idea("medium", TYPE, "A bicycle is ridden along a straight, level road. Which types of motion does its front **wheel** have?",
     "Translational and rotational", ["Rotational only", "Translational only", "Random and rotational"], "D", r"""
The wheel turns about its axle (**rotational**). At the same time, the whole wheel moves forward along the road (**translational**).

Option Rotational only would be right if the bicycle were on a stand and did not move forward. Option Translational only would mean that the wheel slides without turning. Option Random and rotational is wrong because the wheel follows a definite path, not an irregular one.
""", "Book 1, page 14")

calc("medium", EQ, r"A lorry moving at 5 m/s begins to accelerate uniformly at $3\text{ m/s}^2$. How long does it take to reach 26 m/s?",
     "7 s", ["8.7 s", "10.3 s", "63 s"], "A", r"""
Make $t$ the subject of $v = u + at$:

$t = \dfrac{v - u}{a} = \dfrac{26 - 5}{3} = 7\text{ s}$

Option 8.7 s divides 26 by 3 and forgets that the lorry was already moving. Option 10.3 s adds 5 to 26 instead of subtracting. Option 63 s multiplies by the acceleration instead of dividing.
""", Q(F(26 - 5, 3), "s"), [Q(F(26, 3), "s"), Q(F(26 + 5, 3), "s"), Q((26 - 5) * 3, "s")], rounded=True)

calc("medium", SPEED, "An ant on graph paper moves from the point $(1, 2)$ to the point $(7, 10)$. Each unit on the axes stands for 1 cm. What is the size of its displacement?",
     "10 cm", ["14 cm", "2 cm", "100 cm"], "B", r"""
- Change in $x$: $7 - 1 = 6\text{ cm}$
- Change in $y$: $10 - 2 = 8\text{ cm}$

These are at right angles, so:

$s = \sqrt{6^2 + 8^2} = \sqrt{100} = 10\text{ cm}$

Option 14 cm adds 6 and 8, which is the distance along the grid lines. Option 2 cm subtracts 6 from 8. Option 100 cm forgets to take the square root.
""", Q(math.hypot(6, 8), "cm"), [Q(6 + 8, "cm"), Q(8 - 6, "cm"), Q(6 ** 2 + 8 ** 2, "cm")])

calc("medium", SPEED, "A car moves at a constant speed of 20 m/s. How far does it travel in 5 minutes?",
     "6 km", ["0.1 km", "1.2 km", "100 km"], "C", r"""
1. Change the time to seconds: $5 \times 60 = 300\text{ s}$
2. $\text{Distance} = \text{speed} \times \text{time} = 20 \times 300 = 6000\text{ m} = 6\text{ km}$

Option 0.1 km takes the 5 minutes as 5 seconds. Option 1.2 km is the distance covered in only one minute. Option 100 km multiplies 20 by 5 without changing any units.
""", Q(20 * 300, "m"), [Q(20 * 5, "m"), Q(20 * 60, "m"), Q(20 * 5, "km")])

# ======================= HARD =======================
up, down = F(8 * 24, 2), F(4 * 24, 2)
calc("hard", GRAPH, "A car starts from rest and accelerates uniformly to 24 m/s in 8 s. It keeps this speed for some time, then slows down uniformly to rest in 4 s. The total distance is 360 m. For how long did it move at 24 m/s?",
     "9 s", ["15 s", "3 s", "11 s"], "D", r"""
The area under the velocity–time graph is 360 m. Take away the two triangles:

- Speeding up: $\dfrac{1}{2} \times 8 \times 24 = 96\text{ m}$
- Slowing down: $\dfrac{1}{2} \times 4 \times 24 = 48\text{ m}$

Distance at constant speed: $360 - 96 - 48 = 216\text{ m}$

$t = \dfrac{216}{24} = 9\text{ s}$

Option 15 s is $360 \div 24$, as if the car moved at 24 m/s all the way. Option 3 s subtracts 8 s and 4 s from 15 s, as if the car covered 24 m in every one of those seconds. Option 11 s forgets the slowing-down part.
""", Q((360 - up - down) / 24, "s"), [Q(F(360, 24), "s"), Q(F(360, 24) - 12, "s"), Q((360 - up) / 24, "s")])

lead = F("1.5") * 4 * 60
calc("hard", TYPE, "Ngozi leaves home and walks along a straight road at 1.5 m/s. Four minutes later, Emeka leaves the same home and cycles after Ngozi at 4.5 m/s. How long does Emeka take to catch up with Ngozi?",
     "120 s", ["80 s", "60 s", "240 s"], "A", r"""
1. Ngozi's lead when Emeka starts: $1.5 \times (4 \times 60) = 360\text{ m}$
2. They move in the same direction, so Emeka gains on Ngozi at $4.5 - 1.5 = 3\text{ m/s}$.
3. Time to close the gap: $\dfrac{360}{3} = 120\text{ s}$

Option 80 s divides by 4.5, which forgets that Ngozi keeps walking. Option 60 s adds the speeds instead of subtracting. Option 240 s divides by 1.5, Ngozi's own speed.
""", Q(lead / (F("4.5") - F("1.5")), "s"), [Q(lead / F("4.5"), "s"), Q(lead / 6, "s"), Q(lead / F("1.5"), "s")])

avg = F(2) / (F(1, 30) + F(1, 60))
calc("hard", SPEED, "A driver goes up a hill at 30 km/h and comes back down the same road to the starting point at 60 km/h. For the whole trip, what are the average speed and the size of the average velocity?",
     "40 km/h and 0 km/h", ["45 km/h and 0 km/h", "40 km/h and 40 km/h", "45 km/h and 45 km/h"], "B", r"""
**Average speed:** let the road be $d$ km long.

- Total distance: $2d$
- Total time: $\dfrac{d}{30} + \dfrac{d}{60} = \dfrac{3d}{60} = \dfrac{d}{20}$

$\text{Average speed} = 2d \div \dfrac{d}{20} = 40\text{ km/h}$

**Average velocity:** the driver finishes at the starting point, so the displacement is zero and the average velocity is 0 km/h.

Option 45 km/h and 0 km/h takes the average of 30 and 60, but the driver spends longer going up. Option 40 km/h and 40 km/h treats velocity as if it were speed. Option 45 km/h and 45 km/h makes both mistakes.
""", (Q(avg, "km/h"), Q(0, "km/h")), [(Q(45, "km/h"), Q(0, "km/h")), (Q(avg, "km/h"), Q(avg, "km/h")), (Q(45, "km/h"), Q(45, "km/h"))])

calc("hard", GRAPH, "A velocity–time graph shows that a trolley on a straight track moves at $+12$ m/s for 5 s and then at $-8$ m/s for 3 s. How far is the trolley from its starting point after the 8 s?",
     "36 m", ["84 m", "60 m", "32 m"], "C", r"""
A negative velocity means that the trolley moves **backwards**, so that area counts as negative:

$s = (12 \times 5) + (-8 \times 3) = 60 - 24 = 36\text{ m}$

Option 84 m adds the two areas, which gives the total distance moved. Option 60 m counts only the forward part. Option 32 m multiplies $12 - 8 = 4$ by 8 s, but the two parts last for different times.
""", Q(12 * 5 - 8 * 3, "m"), [Q(12 * 5 + 8 * 3, "m"), Q(12 * 5, "m"), Q((12 - 8) * 8, "m")])

decel = F(30 - 15, 6)
calc("hard", EQ, """The table shows the velocity of a car that is braking uniformly.

| Time (s) | 0 | 2 | 4 | 6 |
|---|---|---|---|---|
| Velocity (m/s) | 30 | 25 | 20 | 15 |

If it keeps braking in the same way, at what time on the table will the car stop?""",
     "12 s", ["6 s", "75 s", "18 s"], "D", r"""
The velocity falls by 5 m/s every 2 s, so the retardation is $\dfrac{5}{2} = 2.5\text{ m/s}^2$.

$t = \dfrac{\text{velocity to lose}}{\text{retardation}} = \dfrac{30}{2.5} = 12\text{ s}$

Option 6 s uses 5 m/s² as the retardation, but the velocity falls by 5 m/s every **2** seconds. Option 75 s multiplies 30 by 2.5. Option 18 s adds the 6 s in the table again, but the 12 s is already counted from time 0.
""", Q(30 / decel, "s"), [Q(F(30, 5), "s"), Q(30 * decel, "s"), Q(30 / decel + 6, "s")])

calc("hard", TYPE, "A train 120 m long moves at 15 m/s. It overtakes another train 180 m long, which is moving at 10 m/s in the same direction on the next track. How long does it take to pass the other train completely?",
     "60 s", ["12 s", "24 s", "36 s"], "A", r"""
From the moment the fast train's front reaches the slow train's back until its own back passes the slow train's front, it must gain **both** lengths:

$120 + 180 = 300\text{ m}$

Relative speed (same direction): $15 - 10 = 5\text{ m/s}$

$t = \dfrac{300}{5} = 60\text{ s}$

Option 12 s adds the speeds, as if the trains moved in opposite directions. Option 24 s uses only the length of the fast train. Option 36 s uses only the length of the slow train.
""", Q(F(300, 15 - 10), "s"), [Q(F(300, 15 + 10), "s"), Q(F(120, 5), "s"), Q(F(180, 5), "s")])

calc("hard", GRAPH, "The displacement–time graph of a ball rolling down a slope is a **curve**. At 4 s, its displacement is 13 m. The tangent to the curve at 4 s passes through the points (2 s, 3 m) and (6 s, 23 m). What is the velocity of the ball at 4 s?",
     "5 m/s", ["3.25 m/s", "3.83 m/s", "20 m/s"], "B", r"""
On a curved graph, the velocity at one instant is the gradient of the **tangent** at that point:

$v = \dfrac{23 - 3}{6 - 2} = \dfrac{20}{4} = 5\text{ m/s}$

Option 3.25 m/s is $13 \div 4$, the average velocity over the first 4 s. Option 3.83 m/s is $23 \div 6$, which uses only one point on the tangent. Option 20 m/s is the change in displacement along the tangent, not yet divided by the time.
""", Q(F(23 - 3, 6 - 2), "m/s"), [Q(F(13, 4), "m/s"), Q(F(23, 6), "m/s"), Q(23 - 3, "m/s")], rounded=True)

paper.write(sys.argv[1])
