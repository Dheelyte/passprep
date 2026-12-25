r"""SS2 Energy and machines questions (New School Physics, Book 2, Chapter 7, pages 191-206).

Original questions that follow the chapter. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss2-energy-and-machines.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q  # also puts mcq.py on the path
from mcq import Ratio

paper = Paper("Work Energy and Power")
calc, idea = paper.calc, paper.idea
W, E, M = "Work and power", "Kinetic and potential energy", "Simple machines"
sin, cos = (lambda d: math.sin(math.radians(d))), (lambda d: math.cos(math.radians(d)))

# ======================= EASY =======================
calc("easy", M, "A machine lifts a load of 240 N with an effort of 60 N. What is its mechanical advantage?",
     "4", ["0.25", "180", "300"], "A", r"""
$\text{M.A.} = \dfrac{\text{load}}{\text{effort}} = \dfrac{240}{60} = 4$

Option 0.25 divides the wrong way round. Option 180 subtracts the effort from the load. Option 300 adds them.
""", F(4), [F(1, 4), F(180), F(300)])

calc("easy", M, "The effort on a machine moves 3 m while the load moves 0.5 m. What is the velocity ratio?",
     "6", ["1.5", "0.17", "2.5"], "B", r"""
$\text{V.R.} = \dfrac{\text{distance moved by effort}}{\text{distance moved by load}} = \dfrac{3}{0.5} = 6$

Option 1.5 multiplies the distances. Option 0.17 divides the wrong way round. Option 2.5 subtracts them.
""", F(6), [F(3, 2), F(1, 6), F(5, 2)], rounded=True)

idea("easy", M, "Which of these is a lever with the **load between** the effort and the pivot?",
     "A wheelbarrow", ["A pair of scissors", "A pair of tongs", "A see-saw"], "C", r"""
In a **wheelbarrow**, the wheel is the pivot, the load is in the middle and the hands lift at the far end. This is a second-order lever.

Option A pair of scissors has the pivot between the load and the effort, so it is a first-order lever. Option A pair of tongs has the **effort** in the middle, so it is a third-order lever. Option A see-saw has the pivot in the middle, like scissors.
""", "Book 2, pages 197-198")

idea("easy", M, "Why is the efficiency of a real machine always **less than 100%**?",
     "Some of the work is used against friction and to lift moving parts", ["The load is always larger than the effort", "The effort moves further than the load", "The velocity ratio changes when the load changes"], "D", r"""
Part of the work put in is wasted. It turns into heat because of **friction**, or lifts parts of the machine itself, so the useful work is always less than the work put in.

Option The load is always larger than the effort is not always true, and it does not waste any work. Option The effort moves further than the load is true for many machines, but an ideal machine that does this would still be 100% efficient. Option The velocity ratio changes when the load changes is wrong because the velocity ratio depends only on how the machine is built.
""", "Book 2, pages 196 and 203")

calc("easy", E, "A spring of force constant 400 N/m is stretched by 0.1 m. How much elastic potential energy does it store?",
     "2 J", ["4 J", "20 J", "40 J"], "A", r"""
$E = \dfrac{1}{2}kx^2 = \dfrac{1}{2} \times 400 \times 0.1^2 = 2\text{ J}$

Option 4 J leaves out the $\dfrac{1}{2}$. Option 20 J forgets to square the extension. Option 40 J has the number for the **force**, $kx = 40\text{ N}$.
""", Q(2, "J"), [Q(4, "J"), Q(20, "J"), Q(40, "J")])

calc("easy", M, "A machine has a mechanical advantage of 3 and a velocity ratio of 5. What is its efficiency?",
     "60%", ["167%", "15%", "40%"], "B", r"""
$\text{Efficiency} = \dfrac{\text{M.A.}}{\text{V.R.}} \times 100\% = \dfrac{3}{5} \times 100\% = 60\%$

Option 167% divides the wrong way round, and no machine can be more than 100% efficient. Option 15% multiplies 3 by 5. Option 40% is the percentage of the work that is **wasted**.
""", Q(60, "%"), [Q(F(500, 3), "%"), Q(15, "%"), Q(40, "%")], rounded=True)

idea("easy", W, "A porter carries a bag on the head and walks along a level floor at a steady speed. How much work does the porter's **upward** force do on the bag?",
     "None, because the bag does not move upwards", ["The weight of the bag × the distance walked", "The mass of the bag × the distance walked", "Half the weight of the bag × the distance walked"], "C", r"""
Work is done only by a force with a component **in the direction of motion**. The upward force is at right angles to the motion, so $W = Fs\cos 90^\circ = 0$.

Option The weight of the bag × the distance walked would be right if the bag moved **upwards** by that distance. Option The mass of the bag × the distance walked is not work at all, because mass is not a force. Option Half the weight of the bag × the distance walked also forgets that the force and the motion are at right angles.
""", "Book 2, page 191")

calc("easy", M, "In a wheel and axle, the wheel has a radius of 30 cm and the axle has a radius of 5 cm. What is the velocity ratio?",
     "6", ["0.17", "25", "36"], "D", r"""
In one turn, the effort moves $2\pi R$ and the load moves $2\pi r$:

$\text{V.R.} = \dfrac{R}{r} = \dfrac{30}{5} = 6$

Option 0.17 divides the wrong way round. Option 25 subtracts the radii. Option 36 squares the ratio.
""", F(6), [F(1, 6), F(25), F(36)], rounded=True)

# ======================= MEDIUM =======================
calc("medium", W, r"A child pulls a toy cart 20 m along level ground with a force of 25 N. The rope makes an angle of $37^\circ$ with the ground. How much work does the force do? ($\cos 37^\circ = 0.8$, $\sin 37^\circ = 0.6$)",
     "400 J", ["500 J", "300 J", "625 J"], "A", r"""
Only the component along the ground does work:

$W = Fs\cos\theta = 25 \times 20 \times 0.8 = 400\text{ J}$

Option 500 J ignores the angle. Option 300 J uses $\sin 37^\circ$. Option 625 J divides by 0.8 instead of multiplying.
""", Q(400, "J"), [Q(500, "J"), Q(300, "J"), Q(625, "J")])

calc("medium", M, "A block and tackle has 6 pulleys and is 75% efficient. What effort is needed to lift a load of 900 N?",
     "200 N", ["150 N", "112.5 N", "675 N"], "B", r"""
1. V.R. = number of pulleys = 6
2. M.A. = $75\% \times 6 = 4.5$
3. Effort = $\dfrac{900}{4.5} = 200\text{ N}$

Option 150 N ignores the friction and divides by 6. Option 112.5 N multiplies 150 N by 0.75, but a real machine needs **more** effort, not less. Option 675 N takes 75% of the load.
""", Q(200, "N"), [Q(150, "N"), Q(112.5, "N"), Q(675, "N")])

calc("medium", M, r"A screw jack has a pitch of 5 mm and an arm 35 cm long. What is its velocity ratio? (Take $\pi = \dfrac{22}{7}$)",
     "440", ["70", "220", "44"], "C", r"""
In one turn, the end of the arm moves $2\pi r$ and the load rises by one pitch. Change 35 cm to 350 mm:

$\text{V.R.} = \dfrac{2\pi r}{p} = \dfrac{2 \times \frac{22}{7} \times 350}{5} = \dfrac{2200}{5} = 440$

Option 70 leaves out $2\pi$. Option 220 leaves out the 2. Option 44 makes a mistake in changing cm to mm.
""", 2 * F(22, 7) * 350 / 5, [F(350, 5), F(22, 7) * 70, F(44)])

calc("medium", M, "A box of weight 500 N is pushed up a plank 4 m long onto a platform 1 m high. The force along the plank is 200 N. What is the efficiency of the plank as a machine?",
     "62.5%", ["40%", "160%", "25%"], "D", r"""
1. Useful work: $500 \times 1 = 500\text{ J}$
2. Work put in: $200 \times 4 = 800\text{ J}$
3. Efficiency: $\dfrac{500}{800} \times 100\% = 62.5\%$

Option 40% is $\dfrac{200}{500}$, which leaves out the distances. Option 160% divides the wrong way round. Option 25% is $\dfrac{1}{4}$, which leaves out the forces.
""", Q(62.5, "%"), [Q(40, "%"), Q(160, "%"), Q(25, "%")])

calc("medium", M, "In a gear system, the driving wheel has 15 teeth and the driven wheel has 60 teeth. The driving wheel makes 80 turns every minute. How many turns does the driven wheel make every minute?",
     "20 turns", ["320 turns", "35 turns", "80 turns"], "A", r"""
The teeth of the two wheels pass at the same rate:

$15 \times 80 = 60 \times n$

$n = \dfrac{1200}{60} = 20$ turns

The larger wheel turns more slowly.

Option 320 turns multiplies by 4 instead of dividing. Option 35 turns subtracts the 45 extra teeth from 80. Option 80 turns would need wheels with the same number of teeth.
""", F(20), [F(320), F(35), F(80)])

idea("medium", M, "The moving parts of a pulley system are oiled. The load is not changed. What happens to the mechanical advantage and the velocity ratio?",
     "The mechanical advantage rises and the velocity ratio stays the same", ["Both of them rise", "The mechanical advantage stays the same and the velocity ratio rises", "Neither of them changes"], "B", r"""
Oil reduces **friction**, so a smaller effort lifts the same load, and $\text{M.A.} = \dfrac{\text{load}}{\text{effort}}$ rises. The velocity ratio depends only on how the machine is built, so it does not change.

Option Both of them rise is wrong because friction does not affect the velocity ratio. Option The mechanical advantage stays the same and the velocity ratio rises has the two the wrong way round. Option Neither of them changes would need a machine that had no friction at the start.
""", "Book 2, pages 195-196 and 204")

calc("medium", E, r"A boy of mass 50 kg slides from rest down a **smooth** slide that is 1.8 m high. What is his speed at the bottom? (Take $g = 10\text{ m/s}^2$)",
     "6 m/s", ["36 m/s", "18 m/s", "4.2 m/s"], "C", r"""
The potential energy lost becomes kinetic energy:

$mgh = \dfrac{1}{2}mv^2$

$v = \sqrt{2gh} = \sqrt{2 \times 10 \times 1.8} = \sqrt{36} = 6\text{ m/s}$

The mass cancels.

Option 36 m/s forgets the square root. Option 18 m/s multiplies $g$ by $h$. Option 4.2 m/s leaves out the 2.
""", Q(math.sqrt(36), "m/s"), [Q(36, "m/s"), Q(18, "m/s"), Q(math.sqrt(18), "m/s")], rounded=True)

calc("medium", M, "A lever 2.4 m long is used to lift a stone of weight 1000 N. The pivot is 0.4 m from the stone, and the effort is at the other end. What effort is needed? Ignore the weight of the lever.",
     "200 N", ["167 N", "5000 N", "400 N"], "D", r"""
The effort is $2.4 - 0.4 = 2.0\text{ m}$ from the pivot. Take moments about the pivot:

$E \times 2.0 = 1000 \times 0.4$

$E = 200\text{ N}$

Option 167 N uses 2.4 m, the whole length of the lever. Option 5000 N divides the wrong way round. Option 400 N has the number for the moment of the stone, 400 N m.
""", Q(200, "N"), [Q(400 / 2.4, "N"), Q(5000, "N"), Q(400, "N")], rounded=True)

calc("medium", M, r"A smooth slope makes an angle of $30^\circ$ with the horizontal. What is its velocity ratio as a machine? ($\sin 30^\circ = 0.5$, $\cos 30^\circ = 0.866$)",
     "2", ["0.5", "1.15", "30"], "A", r"""
The effort moves along the slope while the load rises vertically:

$\text{V.R.} = \dfrac{\text{length of slope}}{\text{height}} = \dfrac{1}{\sin 30^\circ} = \dfrac{1}{0.5} = 2$

Option 0.5 is $\sin 30^\circ$ itself. Option 1.15 uses the cosine. Option 30 is only the angle.
""", 1 / F(1, 2), [F(1, 2), 1 / cos(30), F(30)], rounded=True)

calc("medium", E, "A stretched catapult stores 0.9 J of energy. It is used to fire a stone of mass 50 g. What is the speed of the stone if all the energy is given to it?",
     "6 m/s", ["36 m/s", "0.19 m/s", "4.2 m/s"], "B", r"""
$\dfrac{1}{2}mv^2 = 0.9$

$v^2 = \dfrac{2 \times 0.9}{0.050} = 36$, so $v = 6\text{ m/s}$

Option 36 m/s forgets the square root. Option 0.19 m/s leaves the mass in grams. Option 4.2 m/s leaves out the 2.
""", Q(6, "m/s"), [Q(36, "m/s"), Q(math.sqrt(1.8 / 50), "m/s"), Q(math.sqrt(18), "m/s")], rounded=True)

calc("medium", W, r"A machine that is 80% efficient raises a load of 120 kg through 4 m. How much work must be **put into** the machine? (Take $g = 10\text{ m/s}^2$)",
     "6000 J", ["4800 J", "3840 J", "5760 J"], "C", r"""
1. Useful work: $mgh = 120 \times 10 \times 4 = 4800\text{ J}$
2. $\text{Work put in} = \dfrac{4800}{0.80} = 6000\text{ J}$

Option 4800 J is only the useful work. Option 3840 J multiplies by 0.80, but the work put in must be **more** than the useful work. Option 5760 J adds 20% of 4800 J, but the 20% wasted is a part of the work **put in**.
""", Q(4800 / F(4, 5), "J"), [Q(4800, "J"), Q(3840, "J"), Q(5760, "J")])

# ======================= HARD =======================
calc("hard", M, "A pulley system has a velocity ratio of 5. An effort of 100 N lifts a load of 350 N through 2 m. How much energy is **wasted**?",
     "300 J", ["700 J", "1000 J", "500 J"], "D", r"""
1. The effort moves $5 \times 2 = 10\text{ m}$
2. Work put in: $100 \times 10 = 1000\text{ J}$
3. Useful work: $350 \times 2 = 700\text{ J}$
4. Wasted: $1000 - 700 = 300\text{ J}$

Option 700 J is the useful work. Option 1000 J is the work put in. Option 500 J subtracts the forces first and then multiplies by 2 m: $(350 - 100) \times 2$.
""", Q(300, "J"), [Q(700, "J"), Q(1000, "J"), Q(500, "J")])

calc("hard", E, r"A block of mass 2 kg slides from rest down a rough slope from a height of 5 m. It reaches the bottom at 8 m/s. How much energy was used against friction? (Take $g = 10\text{ m/s}^2$)",
     "36 J", ["64 J", "100 J", "164 J"], "A", r"""
1. Potential energy at the top: $2 \times 10 \times 5 = 100\text{ J}$
2. Kinetic energy at the bottom: $\dfrac{1}{2} \times 2 \times 8^2 = 64\text{ J}$
3. Used against friction: $100 - 64 = 36\text{ J}$

Option 64 J is the kinetic energy at the bottom. Option 100 J is the potential energy at the top. Option 164 J adds the two.
""", Q(36, "J"), [Q(64, "J"), Q(100, "J"), Q(164, "J")])

calc("hard", M, r"A screw jack of pitch 4 mm and arm 28 cm has an efficiency of 25%. What effort lifts a load of 2200 N? (Take $\pi = \dfrac{22}{7}$)",
     "20 N", ["5 N", "80 N", "1.25 N"], "B", r"""
1. $\text{V.R.} = \dfrac{2\pi r}{p} = \dfrac{2 \times \frac{22}{7} \times 280}{4} = \dfrac{1760}{4} = 440$
2. $\text{M.A.} = 25\% \times 440 = 110$
3. $\text{Effort} = \dfrac{2200}{110} = 20\text{ N}$

Option 5 N ignores the friction and divides by 440. Option 80 N allows for the 25% twice. Option 1.25 N multiplies 5 N by 0.25 instead of dividing.
""", Q(2200 / (F(1, 4) * 2 * F(22, 7) * 280 / 4), "N"), [Q(5, "N"), Q(80, "N"), Q(1.25, "N")])

calc("hard", M, "A pulley system with a velocity ratio of 4 lifts a load of 300 N. The lower block of pulleys weighs 40 N, and friction can be ignored. What is the effort?",
     "85 N", ["75 N", "115 N", "65 N"], "C", r"""
The effort must lift the load **and** the lower block. The four parts of the rope share this weight equally:

$E = \dfrac{300 + 40}{4} = 85\text{ N}$

Option 75 N forgets the weight of the lower block. Option 115 N adds the whole 40 N to 75 N, but the rope shares this weight too. Option 65 N subtracts the 40 N from the load.
""", Q(85, "N"), [Q(75, "N"), Q(115, "N"), Q(65, "N")])

calc("hard", W, "A load of 1200 N must be raised through 6 m in 10 s. The machine that raises it is 60% efficient. What power must be supplied to the machine?",
     "1200 W", ["720 W", "432 W", "1008 W"], "D", r"""
1. Useful power: $\dfrac{1200 \times 6}{10} = 720\text{ W}$
2. Power supplied: $\dfrac{720}{0.60} = 1200\text{ W}$

Option 720 W is only the useful power. Option 432 W multiplies by 0.60, but the power supplied must be more than the useful power. Option 1008 W adds 40% of 720 W, but the 40% wasted is a part of the power **supplied**.
""", Q(720 / F(3, 5), "W"), [Q(720, "W"), Q(432, "W"), Q(1008, "W")])

calc("hard", E, "A toy gun has a spring of force constant 800 N/m. The spring is pushed in by 5 cm and fires a ball of mass 20 g straight up. How high does the ball rise above its starting point? (Take $g = 10\\text{ m/s}^2$)",
     "5 m", ["10 m", "100 m", "0.5 m"], "A", r"""
The energy stored in the spring becomes potential energy:

$\dfrac{1}{2}kx^2 = mgh$

$\dfrac{1}{2} \times 800 \times 0.05^2 = 0.020 \times 10 \times h$

$1 = 0.2h$, so $h = 5\text{ m}$

Option 10 m leaves out the $\dfrac{1}{2}$. Option 100 m forgets to square the 0.05. Option 0.5 m uses 0.2 kg for the mass of the ball.
""", Q(400 * F(5, 100) ** 2 / F(1, 5), "m"), [Q(10, "m"), Q(400 * F(5, 100) / F(1, 5), "m"), Q(F(1, 2), "m")])

calc("hard", W, "The force on a body changes evenly from 0 N to 60 N as the body moves 4 m along a straight line in the direction of the force. How much work is done?",
     "120 J", ["240 J", "15 J", "480 J"], "B", r"""
The force grows evenly, so use the **average** force:

$W = \dfrac{0 + 60}{2} \times 4 = 30 \times 4 = 120\text{ J}$

This is the area of the triangle under the force–distance graph.

Option 240 J uses the largest force for the whole distance. Option 15 J divides 60 by 4. Option 480 J squares the distance and halves: $\dfrac{1}{2} \times 60 \times 4^2$.
""", Q(120, "J"), [Q(240, "J"), Q(15, "J"), Q(480, "J")])

paper.write(sys.argv[1])
