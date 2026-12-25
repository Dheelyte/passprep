r"""SS1 Work, energy and power questions (New School Physics, Book 1, Chapter 3, pages 31-37).

Original questions that follow the chapter: work, power, kinetic and potential energy, conservation of energy and energy
resources; plus force-distance graphs from the JAMB syllabus. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss1-work-energy-and-power.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q
from mcq import Ratio

paper = Paper("Work Energy and Power")
calc, idea = paper.calc, paper.idea
WORK, KEPE, SOURCE = "Work and power", "Kinetic and potential energy", "Energy sources and society"
g = 10

# ======================= EASY =======================
idea("easy", WORK, "In physics, in which of these is work being done on the object?",
     "A porter lifts a bag onto a lorry", ["A guard stands still holding a heavy bag", "A boy pushes a wall that does not move", "A book rests on a shelf"], "A", r"""
Work is done when a force **moves** an object in the direction of the force. The porter's upward force moves the bag upwards, so work is done.

Option A guard stands still holding a heavy bag: there is a force, but the bag does not move. Option A boy pushes a wall that does not move: there is a force, but no movement. Option A book rests on a shelf: the shelf pushes up on the book, but the book does not move.
""", "Book 1, page 31")

calc("easy", WORK, "A horizontal force of 40 N pulls a crate 15 m along the floor in the direction of the force. How much work is done by the force?",
     "600 J", ["2.67 J", "55 J", "300 J"], "B", r"""
$W = F \times s = 40 \times 15 = 600\text{ J}$

Option 2.67 J divides the force by the distance. Option 55 J adds them. Option 300 J puts in an extra $\dfrac{1}{2}$, which belongs in the formula for kinetic energy.
""", Q(40 * 15, "J"), [Q(F(40, 15), "J"), Q(40 + 15, "J"), Q(F(40 * 15, 2), "J")], rounded=True)

idea("easy", KEPE, "A child winds up the spring of a toy car. Before the car is released, what kind of energy does the wound-up spring store?",
     "Elastic potential energy", ["Kinetic energy", "Gravitational potential energy", "Sound energy"], "C", r"""
A spring that is stretched, squeezed or wound up stores **elastic potential energy**. It can do work when it is released.

Option Kinetic energy is the energy of a moving body, but the spring is not moving yet. Option Gravitational potential energy depends on height, not on winding. Option Sound energy may be given out when the car runs, but it is not stored in the spring.
""", "Book 1, page 33")

calc("easy", KEPE, r"A pot of mass 3 kg is on a shelf 2.5 m above the floor. What is its potential energy relative to the floor? (Take $g = 10\text{ m/s}^2$.)",
     "75 J", ["7.5 J", "30 J", "12 J"], "D", r"""
$\text{P.E.} = mgh = 3 \times 10 \times 2.5 = 75\text{ J}$

Option 7.5 J leaves out $g$. Option 30 J is the weight, $mg$, not yet multiplied by the height. Option 12 J divides the weight by the height.
""", Q(3 * g * F(5, 2), "J"), [Q(3 * F(5, 2), "J"), Q(3 * g, "J"), Q(3 * g / F(5, 2), "J")])

calc("easy", WORK, "A machine does 1800 J of work in 1 minute. What is its power?",
     "30 W", ["1800 W", "108,000 W", "0.033 W"], "A", r"""
Power is the work done each **second**, and 1 minute is 60 s:

$P = \dfrac{W}{t} = \dfrac{1800}{60} = 30\text{ W}$

Option 1800 W forgets to change the minute to seconds. Option 108,000 W multiplies by 60 instead of dividing. Option 0.033 W divides the time by the work.
""", Q(F(1800, 60), "W"), [Q(1800, "W"), Q(1800 * 60, "W"), Q(F(60, 1800), "W")], rounded=True)

idea("easy", SOURCE, "Which of these is a **renewable** source of energy?",
     "Wind", ["Coal", "Petroleum", "Natural gas"], "B", r"""
A renewable source is replaced as fast as we use it. The Sun keeps heating the air, so there will always be **wind**.

Option Coal, Option Petroleum and Option Natural gas are fossil fuels. They took millions of years to form, so they are not replaced as we use them.
""", "Book 1, page 36; WAEC syllabus, topic 14(b)")

idea("easy", KEPE, "A ripe mango falls from a tree. What is the main energy change **before** it reaches the ground?",
     "Gravitational potential energy to kinetic energy", ["Kinetic energy to gravitational potential energy", "Chemical energy to kinetic energy", "Kinetic energy to elastic potential energy"], "C", r"""
On the tree, the mango has **gravitational potential energy** because of its height. As it falls, it loses height and gains speed, so this energy changes to **kinetic energy**.

Option Kinetic energy to gravitational potential energy happens when an object moves **upwards**. Option Chemical energy to kinetic energy happens when a fuel drives an engine. Option Kinetic energy to elastic potential energy happens when a moving object squeezes a spring.
""", "Book 1, page 35")

idea("easy", WORK, "The kilowatt-hour (kWh) is a unit of which quantity?",
     "Energy", ["Power", "Force", "Time"], "D", r"""
Energy = power × time, so kilowatt × hour gives a unit of **energy**. One kilowatt-hour is the energy used in one hour at a rate of one kilowatt.

Option Power is measured in watts or kilowatts, without the hour. Option Force is measured in newtons. Option Time is measured in seconds or hours alone.
""", "Book 1, page 34; WAEC syllabus, topic 15(b)")

# ======================= MEDIUM =======================
calc("medium", KEPE, "A car of mass 1200 kg moves at 54 km/h. What is its kinetic energy?",
     "135 kJ", ["1750 kJ", "270 kJ", "9 kJ"], "A", r"""
1. Change the speed to m/s: $54 \times \dfrac{1000}{3600} = 15\text{ m/s}$
2. $\text{K.E.} = \dfrac{1}{2}mv^2 = \dfrac{1}{2} \times 1200 \times 15^2 = 135{,}000\text{ J} = 135\text{ kJ}$

Option 1750 kJ leaves the speed in km/h. Option 270 kJ forgets the $\dfrac{1}{2}$. Option 9 kJ forgets to square the speed.
""", Q(F(1, 2) * 1200 * 15 ** 2, "J"), [Q(F(1, 2) * 1200 * 54 ** 2, "J"), Q(1200 * 15 ** 2, "J"), Q(F(1, 2) * 1200 * 15, "J")], rounded=True)

calc("medium", WORK, r"A pump lifts 200 kg of water every minute from a well 12 m deep. What is its useful power? (Take $g = 10\text{ m/s}^2$.)",
     "400 W", ["24,000 W", "40 W", "33.3 W"], "B", r"""
1. Work done in one minute: $W = mgh = 200 \times 10 \times 12 = 24{,}000\text{ J}$
2. $P = \dfrac{W}{t} = \dfrac{24{,}000}{60} = 400\text{ W}$

Option 24,000 W is the work done in one minute, not in one second. Option 40 W leaves out $g$. Option 33.3 W leaves out the depth of the well.
""", Q(F(200 * g * 12, 60), "W"), [Q(200 * g * 12, "W"), Q(F(200 * 12, 60), "W"), Q(F(200 * g, 60), "W")], rounded=True)

calc("medium", WORK, "A boat's engine gives a useful power of 6 kW when the boat moves at a steady 8 m/s. What is the total force resisting the motion of the boat?",
     "750 N", ["48,000 N", "0.75 N", "375 N"], "C", r"""
At a steady speed, the forward force equals the resisting force. Power = force × speed, so:

$F = \dfrac{P}{v} = \dfrac{6000}{8} = 750\text{ N}$

Option 48,000 N multiplies the power by the speed. Option 0.75 N forgets to change 6 kW to 6000 W. Option 375 N puts in an extra $\dfrac{1}{2}$.
""", Q(F(6000, 8), "N"), [Q(6000 * 8, "N"), Q(F(6, 8), "N"), Q(F(6000, 16), "N")])

calc("medium", KEPE, "The speed of a lorry rises from 10 m/s to 30 m/s. How many times as large as before is its kinetic energy now?",
     "9", ["3", "6", "4.5"], "D", r"""
$\text{K.E.} = \dfrac{1}{2}mv^2$, so the kinetic energy depends on the **square** of the speed. The speed becomes 3 times as large, so the kinetic energy becomes:

$3^2 = 9$ times as large

Option 3 forgets to square. Option 6 multiplies 3 by 2 instead of squaring it. Option 4.5 squares 3 and then halves it, but the $\dfrac{1}{2}$ is in both energies and cancels.
""", F(30 ** 2, 10 ** 2), [F(30, 10), F(30, 10) * 2, F(30 ** 2, 10 ** 2) / 2])

calc("medium", KEPE, r"A stone is dropped from rest at the top of a tower 20 m high. What is its speed just before it hits the ground? Ignore air resistance. (Take $g = 10\text{ m/s}^2$.)",
     "20 m/s", ["400 m/s", "14.1 m/s", "200 m/s"], "A", r"""
All the potential energy at the top becomes kinetic energy at the bottom:

$\dfrac{1}{2}mv^2 = mgh$, so $v = \sqrt{2gh}$

$v = \sqrt{2 \times 10 \times 20} = \sqrt{400} = 20\text{ m/s}$

The mass cancels, so you don't need to know it.

Option 400 m/s forgets to take the square root. Option 14.1 m/s uses $\sqrt{gh}$ and loses the 2. Option 200 m/s is just $gh$.
""", Q(math.sqrt(2 * g * 20), "m/s"), [Q(2 * g * 20, "m/s"), Q(math.sqrt(g * 20), "m/s"), Q(g * 20, "m/s")], rounded=True)

idea("medium", SOURCE, "Why is petroleum called a **non-renewable** source of energy?",
     "It takes millions of years to form, so it is not replaced as we use it", ["It produces smoke when it burns", "It is found in only some countries", "It must be refined before it is used"], "B", r"""
Petroleum formed from tiny sea plants and animals buried for **millions of years**. We use it much faster than new petroleum can form, so it will run out.

Option It produces smoke when it burns is true, but it is about pollution. Burning wood also makes smoke, and trees can be planted again. Option It is found in only some countries is true, but it is about where it is, not how it is replaced. Option It must be refined before it is used is true, but it is about how it is processed.
""", "Book 1, page 36; WAEC syllabus, topic 14(b)")

calc("medium", WORK, "The force on a trolley is 20 N for the first 4 m. It then falls steadily to zero over the next 6 m. The force always acts in the direction of motion. What is the total work done?",
     "140 J", ["200 J", "80 J", "60 J"], "C", r"""
The work done is the **area** under the force–distance graph:

- First 4 m (rectangle): $20 \times 4 = 80\text{ J}$
- Next 6 m (triangle): $\dfrac{1}{2} \times 20 \times 6 = 60\text{ J}$

$\text{Total} = 80 + 60 = 140\text{ J}$

Option 200 J takes the force as 20 N for all 10 m. Option 80 J counts only the rectangle. Option 60 J counts only the triangle.
""", Q(20 * 4 + F(20 * 6, 2), "J"), [Q(20 * 10, "J"), Q(20 * 4, "J"), Q(F(20 * 6, 2), "J")])

idea("medium", KEPE, "A simple pendulum swings from side to side. Where is its **kinetic** energy greatest?",
     "At its lowest point", ["At its highest points", "Halfway between its lowest and highest points", "It is the same at every point"], "D", r"""
At the **lowest point**, the bob has lost the most potential energy, so it has the most kinetic energy and moves fastest.

Option At its highest points the bob stops for an instant, so its kinetic energy is zero. Option Halfway between its lowest and highest points the bob has some kinetic energy and some potential energy. Option It is the same at every point describes the **total** energy, not the kinetic energy.
""", "Book 1, pages 35-36")

calc("medium", WORK, r"A man pushes a loaded wheelbarrow of mass 40 kg up a ramp 8 m long. The top of the ramp is 1.5 m above the ground. How much work is done **against gravity**? (Take $g = 10\text{ m/s}^2$.)",
     "600 J", ["3200 J", "60 J", "4800 J"], "A", r"""
Gravity acts vertically, so only the **vertical** height counts:

$W = mgh = 40 \times 10 \times 1.5 = 600\text{ J}$

Option 3200 J uses the length of the ramp, 8 m, as the height. Option 60 J leaves out $g$. Option 4800 J multiplies by both the height and the length.
""", Q(40 * g * F(3, 2), "J"), [Q(40 * g * 8, "J"), Q(40 * F(3, 2), "J"), Q(40 * g * 8 * F(3, 2), "J")])

calc("medium", KEPE, r"A 2 kg stone falls from rest at a height of 30 m. What is its kinetic energy when it is 12 m above the ground? Ignore air resistance. (Take $g = 10\text{ m/s}^2$.)",
     "360 J", ["240 J", "600 J", "36 J"], "B", r"""
The kinetic energy gained equals the potential energy **lost**. The stone has fallen $30 - 12 = 18\text{ m}$:

$\text{K.E.} = mgh = 2 \times 10 \times 18 = 360\text{ J}$

Option 240 J uses 12 m, which gives the potential energy that is left. Option 600 J uses 30 m, which gives the total energy. Option 36 J leaves out $g$.
""", Q(2 * g * (30 - 12), "J"), [Q(2 * g * 12, "J"), Q(2 * g * 30, "J"), Q(2 * (30 - 12), "J")])

calc("medium", SOURCE, "A family replaces a 60 W filament lamp with a 9 W LED lamp of the same brightness. The lamp is on for 5 hours a day. How much energy do they save in 30 days?",
     "7.65 kWh", ["9 kWh", "1.35 kWh", "7650 kWh"], "C", r"""
1. Power saved: $60 - 9 = 51\text{ W} = 0.051\text{ kW}$
2. Time: $5 \times 30 = 150\text{ h}$
3. Energy saved: $0.051 \times 150 = 7.65\text{ kWh}$

Option 9 kWh is the energy that the old lamp uses. Option 1.35 kWh is the energy that the new lamp uses. Option 7650 kWh forgets to change watts to kilowatts.
""", Q(F(51 * 150, 1000), "kWh"), [Q(F(60 * 150, 1000), "kWh"), Q(F(9 * 150, 1000), "kWh"), Q(51 * 150, "kWh")])

# ======================= HARD =======================
need = 800 * g * 15
calc("hard", WORK, r"The motor of a crane takes in 5 kW of electrical power. Only 80% of this is used to lift the load. How long does the crane take to lift 800 kg through 15 m at a steady speed? (Take $g = 10\text{ m/s}^2$.)",
     "30 s", ["24 s", "19.2 s", "3 s"], "D", r"""
1. Useful power: $80\%$ of $5000 = 4000\text{ W}$
2. Work needed: $mgh = 800 \times 10 \times 15 = 120{,}000\text{ J}$
3. $t = \dfrac{W}{P} = \dfrac{120{,}000}{4000} = 30\text{ s}$

Option 24 s uses the full 5000 W and ignores the wasted power. Option 19.2 s takes 80% of the time instead of 80% of the power. Option 3 s leaves out $g$.
""", Q(F(need, 4000), "s"), [Q(F(need, 5000), "s"), Q(F(need, 5000) * F(4, 5), "s"), Q(F(need, g * 4000), "s")])

ke = F(1, 2) * F(1, 50) * 300 ** 2
calc("hard", KEPE, "A bullet of mass 20 g moving at 300 m/s enters a block of wood and stops after travelling 15 cm into it. What average force does the wood exert on the bullet?",
     "6000 N", ["12,000 N", "20 N", "135 N"], "A", r"""
The wood does work to remove all of the bullet's kinetic energy: $F \times s = \dfrac{1}{2}mv^2$

1. $\text{K.E.} = \dfrac{1}{2} \times 0.02 \times 300^2 = 900\text{ J}$
2. $F = \dfrac{900}{0.15} = 6000\text{ N}$

Option 12,000 N forgets the $\dfrac{1}{2}$. Option 20 N forgets to square the speed. Option 135 N multiplies the energy by the distance instead of dividing.
""", Q(ke / F(15, 100), "N"), [Q(2 * ke / F(15, 100), "N"), Q(F(1, 2) * F(1, 50) * 300 / F(15, 100), "N"), Q(ke * F(15, 100), "N")])

calc("hard", KEPE, r"A pendulum bob hangs on a string 1.0 m long. It is pulled aside until the string makes $60^\circ$ with the vertical, and then released. What is its speed at the lowest point? Ignore air resistance. (Take $g = 10\text{ m/s}^2$.)",
     "3.2 m/s", ["4.5 m/s", "1.6 m/s", "10 m/s"], "B", r"""
1. Height of the bob above its lowest point: $h = 1.0 - 1.0\cos 60^\circ = 1.0 - 0.5 = 0.5\text{ m}$
2. Potential energy lost = kinetic energy gained, so $v = \sqrt{2gh}$

$v = \sqrt{2 \times 10 \times 0.5} = \sqrt{10} = 3.2\text{ m/s}$

Option 4.5 m/s takes the height as the whole length of the string, 1.0 m. Option 1.6 m/s uses $\sin 60^\circ$ instead of $\cos 60^\circ$. Option 10 m/s forgets to take the square root.
""", Q(math.sqrt(2 * g * (1 - math.cos(math.pi / 3))), "m/s"), [Q(math.sqrt(2 * g), "m/s"), Q(math.sqrt(2 * g * (1 - math.sin(math.pi / 3))), "m/s"), Q(10, "m/s")], rounded=True)

calc("hard", KEPE, "A rubber ball is dropped from a height of 8 m. Every time it hits the floor, it loses 40% of its energy. How high does it rise after the **second** bounce? Ignore air resistance.",
     "2.88 m", ["4.8 m", "1.28 m", "1.6 m"], "C", r"""
After each bounce, 60% of the energy is left. Height is proportional to potential energy, so 60% of the height is left too.

- After the first bounce: $0.6 \times 8 = 4.8\text{ m}$
- After the second bounce: $0.6 \times 4.8 = 2.88\text{ m}$

Option 4.8 m is the height after only one bounce. Option 1.28 m keeps 40% each time instead of 60%. Option 1.6 m takes off $2 \times 40\% = 80\%$ of the first height, but the second loss is 40% of a **smaller** energy.
""", Q(8 * F(6, 10) ** 2, "m"), [Q(8 * F(6, 10), "m"), Q(8 * F(4, 10) ** 2, "m"), Q(8 * (1 - F(8, 10)), "m")])

fall = 3000 * g * 40
calc("hard", SOURCE, r"At a small hydroelectric station, 3000 kg of water falls through 40 m every second. The generators change 75% of the energy of the falling water into electrical energy. What is the electrical power output? (Take $g = 10\text{ m/s}^2$.)",
     "900 kW", ["1200 kW", "90 kW", "1600 kW"], "D", r"""
1. Energy lost by the water each second: $mgh = 3000 \times 10 \times 40 = 1{,}200{,}000\text{ J}$, so its power is 1200 kW.
2. Electrical power: $75\%$ of $1200 = 900\text{ kW}$

Option 1200 kW ignores the 25% that is wasted. Option 90 kW leaves out $g$. Option 1600 kW divides by 0.75 instead of multiplying, which gives more power out than in.
""", Q(fall * F(3, 4), "W"), [Q(fall, "W"), Q(F(fall, g) * F(3, 4), "W"), Q(fall / F(3, 4), "W")])

slope = F(1200 * g, 20)
calc("hard", WORK, r"A car of mass 1200 kg climbs a straight road at a steady 15 m/s. The road rises 1 m for every 20 m travelled along it. Friction and air resistance total 400 N. What useful power does the engine supply? (Take $g = 10\text{ m/s}^2$.)",
     "15 kW", ["9 kW", "6 kW", "186 kW"], "A", r"""
The engine does work against the resistance **and** against gravity. In one second, the car travels 15 m along the road.

- Height gained in one second: $\dfrac{15}{20} = 0.75\text{ m}$
- Work against gravity: $1200 \times 10 \times 0.75 = 9000\text{ J}$
- Work against the resistance: $400 \times 15 = 6000\text{ J}$

$\text{Power} = 9000 + 6000 = 15{,}000\text{ W} = 15\text{ kW}$

Option 9 kW counts only gravity. Option 6 kW counts only the resistance. Option 186 kW multiplies the whole weight by 15 m/s, as if the car went straight up.
""", Q((slope + 400) * 15, "W"), [Q(slope * 15, "W"), Q(400 * 15, "W"), Q((1200 * g + 400) * 15, "W")])

calc("hard", KEPE, "Two bodies, P of mass 4 kg and Q of mass 9 kg, have the **same** kinetic energy. What is the ratio of the speed of P to the speed of Q?",
     "$3 : 2$", ["$9 : 4$", "$2 : 3$", "$4 : 9$"], "B", r"""
The kinetic energies are equal:

$\dfrac{1}{2} \times 4 \times v_P^2 = \dfrac{1}{2} \times 9 \times v_Q^2$

$\dfrac{v_P^2}{v_Q^2} = \dfrac{9}{4}$, so $\dfrac{v_P}{v_Q} = \dfrac{3}{2}$

The lighter body moves faster.

Option $9 : 4$ forgets to take the square root. Option $2 : 3$ makes the heavier body move faster. Option $4 : 9$ is the ratio of the masses.
""", Ratio(3, 2) if F(1, 2) * 4 * 3 ** 2 == F(1, 2) * 9 * 2 ** 2 else None, [Ratio(9, 4), Ratio(2, 3), Ratio(4, 9)])

paper.write(sys.argv[1])
