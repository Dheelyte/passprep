r"""SS2 Newton's laws and momentum questions (New School Physics, Book 2, Chapter 6, pages 180-190).

Original questions that follow the chapter. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss2-newtons-laws-and-momentum.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q  # also puts mcq.py on the path
from mcq import Ratio

paper = Paper("Forces and Equilibrium")
calc, idea = paper.calc, paper.idea
N = "Newton's laws and momentum"

# ======================= EASY =======================
calc("easy", N, "A goat of mass 25 kg runs at 6 m/s. What is its momentum?",
     "150 kg m/s", ["450 kg m/s", "4.2 kg m/s", "31 kg m/s"], "A", r"""
$p = mv = 25 \times 6 = 150\text{ kg m/s}$

Option 450 kg m/s has the number for the **kinetic energy**, $\dfrac{1}{2}mv^2 = 450\text{ J}$. Option 4.2 kg m/s divides the mass by the speed. Option 31 kg m/s adds them.
""", Q(150, "kg m/s"), [Q(450, "kg m/s"), Q(F(25, 6), "kg m/s"), Q(31, "kg m/s")], rounded=True)

calc("easy", N, "What resultant force gives a 12 kg trolley an acceleration of $2.5\\text{ m/s}^2$?",
     "30 N", ["4.8 N", "14.5 N", "300 N"], "B", r"""
$F = ma = 12 \times 2.5 = 30\text{ N}$

Option 4.8 N divides the mass by the acceleration. Option 14.5 N adds them. Option 300 N multiplies by $g$ as well.
""", Q(30, "N"), [Q(4.8, "N"), Q(14.5, "N"), Q(300, "N")])

idea("easy", N, "A bus stops suddenly and the standing passengers fall **forward**. Which idea explains this best?",
     "Inertia: their bodies tend to keep moving", ["The bus pushes them forward as it stops", "Their weight increases when the bus stops", "The air in the bus pushes them forward"], "C", r"""
By Newton's **first law**, a moving body keeps moving at the same velocity unless a force acts on it. The feet stop with the bus, but the upper part of the body tends to keep moving.

Option The bus pushes them forward as it stops is wrong because the floor pulls their feet **backward**. Option Their weight increases when the bus stops is wrong because weight does not depend on the motion of the bus. Option The air in the bus pushes them forward is wrong because the air has almost no effect.
""", "Book 2, page 181")

idea("easy", N, "A book rests on a table. The Earth pulls the book down. By Newton's **third law**, what is the reaction to this pull?",
     "The book pulls the Earth up", ["The table pushes the book up", "The book pushes the table down", "The table pushes the floor down"], "D", r"""
Action and reaction are the same kind of force and act on **two different bodies**. If the Earth pulls the book, the reaction is that the **book pulls the Earth**.

Option The table pushes the book up balances the weight, but it acts on the **same** body, the book, so it is not the reaction. Option The book pushes the table down is the partner of the table's push on the book. Option The table pushes the floor down is the partner of the floor's push on the table.
""", "applies Book 2, page 183")

calc("easy", N, "A hammer hits a nail with an average force of 600 N for 0.005 s. What is the impulse on the nail?",
     "3 N s", ["120,000 N s", "30 N s", "0.3 N s"], "A", r"""
$I = Ft = 600 \times 0.005 = 3\text{ N s}$

Option 120,000 N s divides the force by the time. Option 30 N s and Option 0.3 N s put the decimal point in the wrong place.
""", Q(3, "N s"), [Q(120000, "N s"), Q(30, "N s"), Q(.3, "N s")])

idea("easy", N, "What is conserved in **every** collision between two bodies when no outside force acts on them?",
     "Their total momentum", ["Their total kinetic energy", "The speed of each body", "The momentum of each body"], "B", r"""
The bodies push each other with equal and opposite forces for the same time. So the momentum lost by one is gained by the other, and the **total momentum** stays the same.

Option Their total kinetic energy is conserved only in a perfectly **elastic** collision. Option The speed of each body usually changes in a collision. Option The momentum of each body also changes. Only the total stays the same.
""", "Book 2, pages 183-185")

idea("easy", N, "Which of these units is the same as the **newton second** (N s)?",
     "kg m/s", ["kg m/s²", "kg m²/s²", "kg m²/s"], "C", r"""
$1\text{ N} = 1\text{ kg m/s}^2$, so $1\text{ N s} = 1\text{ kg m/s}^2 \times 1\text{ s} = 1\text{ kg m/s}$

This is the unit of momentum, because impulse equals change in momentum.

Option kg m/s² is the newton, the unit of force. Option kg m²/s² is the joule, the unit of energy. Option kg m²/s is a newton metre second, which is a different quantity.
""", "Book 2, page 181")

idea("easy", N, "How does a **rocket** move forward in space, where there is no air?",
     "It pushes hot gas backward, and the gas pushes it forward", ["Its hot gas pushes against the air behind it", "Its hot gas pushes against the ground", "Gravity pushes it away from the Earth"], "D", r"""
The rocket throws gas out backward at high speed. By Newton's **third law**, the gas pushes the rocket forward with an equal force. No air is needed.

Option Its hot gas pushes against the air behind it is wrong because there is no air in space. Option Its hot gas pushes against the ground cannot be true far from the ground. Option Gravity pushes it away from the Earth is wrong because gravity **pulls** it towards the Earth.
""", "Book 2, pages 186-187")

# ======================= MEDIUM =======================
calc("medium", N, r"A girl of mass 40 kg stands in a lift that is **accelerating upwards** at $1.5\text{ m/s}^2$. What is the force of the floor on her? (Take $g = 10\text{ m/s}^2$)",
     "460 N", ["400 N", "340 N", "60 N"], "A", r"""
The floor must hold up her weight **and** give her the upward acceleration:

$R - mg = ma$

$R = m(g + a) = 40 \times 11.5 = 460\text{ N}$

Option 400 N is her true weight. The floor pushes with this force only when the lift is at rest or moving at a steady speed. Option 340 N is for a lift that accelerates **downwards**. Option 60 N is only $ma$.
""", Q(40 * 11.5, "N"), [Q(400, "N"), Q(40 * 8.5, "N"), Q(60, "N")])

calc("medium", N, "A railway truck of mass 6000 kg moves at 4 m/s and hits a truck of mass 2000 kg that is at rest. They join together. What is their speed after the collision?",
     "3 m/s", ["4 m/s", "2 m/s", "1 m/s"], "B", r"""
The total momentum does not change:

$6000 \times 4 = (6000 + 2000) \times v$

$v = \dfrac{24\,000}{8000} = 3\text{ m/s}$

Option 4 m/s forgets that the moving mass is now larger. Option 2 m/s is the average of the two speeds, which is right only for equal masses. Option 1 m/s takes 2000 kg instead of 6000 kg as the moving mass.
""", Q(3, "m/s"), [Q(4, "m/s"), Q(2, "m/s"), Q(1, "m/s")])

calc("medium", N, "A gun of mass 4 kg fires a bullet of mass 10 g at 480 m/s. What is the speed of recoil of the gun?",
     "1.2 m/s", ["1200 m/s", "0.12 m/s", "120 m/s"], "C", r"""
The total momentum is zero before firing, so the momenta afterwards are equal and opposite:

$4 \times V = 0.010 \times 480 = 4.8$

$V = 1.2\text{ m/s}$

Option 1200 m/s uses 10 kg for the mass of the bullet. Option 0.12 m/s uses 0.001 kg. Option 120 m/s divides the speed of the bullet by 4 and leaves out its mass.
""", Q(4.8 / 4, "m/s"), [Q(1200, "m/s"), Q(.12, "m/s"), Q(120, "m/s")])

calc("medium", N, "A ball of mass 0.2 kg hits a wall at 15 m/s and bounces straight back at 10 m/s. What is the size of its change in momentum?",
     "5 kg m/s", ["1 kg m/s", "3 kg m/s", "2 kg m/s"], "D", r"""
Momentum is a vector. Take the first direction as positive, so the final velocity is $-10\text{ m/s}$:

$\text{Change} = 0.2 \times (-10) - 0.2 \times 15 = -2 - 3 = -5\text{ kg m/s}$

Its size is 5 kg m/s.

Option 1 kg m/s subtracts the speeds and forgets that the direction has changed. Option 3 kg m/s is only the momentum before the collision. Option 2 kg m/s is only the momentum after it.
""", Q(5, "kg m/s"), [Q(1, "kg m/s"), Q(3, "kg m/s"), Q(2, "kg m/s")])

calc("medium", N, "A footballer kicks a ball of mass 0.45 kg from rest. The boot is in contact with the ball for 0.03 s, and the ball leaves at 20 m/s. What is the average force on the ball?",
     "300 N", ["9 N", "0.27 N", "667 N"], "A", r"""
$F = \dfrac{mv - mu}{t} = \dfrac{0.45 \times 20 - 0}{0.03} = \dfrac{9}{0.03} = 300\text{ N}$

Option 9 N has the number for the change in momentum, 9 kg m/s. Option 0.27 N multiplies by the time instead of dividing. Option 667 N leaves out the mass: $\dfrac{20}{0.03}$.
""", Q(300, "N"), [Q(9, "N"), Q(.27, "N"), Q(20 / .03, "N")], rounded=True)

idea("medium", N, "A cricketer moves the hands **backward** while catching a fast ball. How does this help?",
     "The momentum changes over a longer time, so the force is smaller", ["The change in momentum of the ball is smaller", "The momentum changes over a shorter time, so the force is smaller", "The ball loses mass, so the force is smaller"], "B", r"""
The ball must lose all its momentum, whatever the cricketer does. $F = \dfrac{\text{change in momentum}}{\text{time}}$, so a **longer time** means a smaller force on the hands.

Option The change in momentum of the ball is smaller is wrong because the ball comes to rest in both cases. Option The momentum changes over a shorter time, so the force is smaller is wrong because a shorter time gives a **larger** force. Option The ball loses mass, so the force is smaller is wrong because the mass does not change.
""", "applies Book 2, page 181")

calc("medium", N, "A car of mass 900 kg is pushed forward by a force of 2500 N. Friction and air resistance together are 700 N. What is its acceleration?",
     r"$2\text{ m/s}^2$", [r"$2.8\text{ m/s}^2$", r"$3.6\text{ m/s}^2$", r"$0.5\text{ m/s}^2$"], "C", r"""
1. Resultant force: $2500 - 700 = 1800\text{ N}$
2. $a = \dfrac{F}{m} = \dfrac{1800}{900} = 2\text{ m/s}^2$

Option $2.8\text{ m/s}^2$ ignores the friction. Option $3.6\text{ m/s}^2$ adds the friction instead of subtracting it. Option $0.5\text{ m/s}^2$ divides the mass by the force.
""", Q(2.0, "m/s^2"), [Q(F(25, 9), "m/s^2"), Q(F(32, 9), "m/s^2"), Q(.5, "m/s^2")], rounded=True)

idea("medium", N, "The cable of a lift breaks and the lift falls freely. What does a weighing scale read if a man is standing on it inside the lift?",
     "Zero", ["His true weight", "Twice his true weight", "Half his true weight"], "D", r"""
The man, the scale and the lift all fall with the same acceleration, $g$. The man does not press on the scale, because $R = m(g - g) = 0$. He seems to be weightless.

Option His true weight is the reading when the lift is at rest or moves at a steady speed. Option Twice his true weight would need the lift to accelerate **upwards** at $g$. Option Half his true weight would need it to accelerate downwards at $\dfrac{g}{2}$.
""", "Book 2, page 188")

calc("medium", N, "Two skaters stand at rest on smooth ice and push each other apart. The one of mass 60 kg moves off at 2 m/s. The other has a mass of 40 kg. What is the speed of the other skater?",
     "3 m/s", ["1.33 m/s", "2 m/s", "6 m/s"], "A", r"""
The total momentum was zero, so the two momenta must be equal and opposite:

$40 \times v = 60 \times 2 = 120$

$v = 3\text{ m/s}$

Option 1.33 m/s mixes up the two masses, but the **lighter** skater must move faster. Option 2 m/s would need equal masses. Option 6 m/s divides 120 by the difference of the masses.
""", Q(3, "m/s"), [Q(F(80, 60), "m/s"), Q(2, "m/s"), Q(6, "m/s")], rounded=True)

calc("medium", N, "A force changes with time as shown below while it acts on a body that is at rest at first.\n\n| Time interval | Force (N) |\n|---|---|\n| First 2 s | 10 |\n| Next 3 s | 4 |\n\nThe mass of the body is 8 kg. What is its speed after the 5 s?",
     "4 m/s", ["8.75 m/s", "2.5 m/s", "32 m/s"], "B", r"""
1. Total impulse: $10 \times 2 + 4 \times 3 = 20 + 12 = 32\text{ N s}$
2. Impulse equals change in momentum: $32 = 8v$, so $v = 4\text{ m/s}$

Option 8.75 m/s adds the forces and multiplies by the whole 5 s. Option 2.5 m/s uses only the first 2 s. Option 32 m/s has the number for the impulse.
""", Q(4, "m/s"), [Q(F(70, 8), "m/s"), Q(2.5, "m/s"), Q(32, "m/s")])

idea("medium", N, "In a **perfectly elastic** collision, which quantities are conserved?",
     "Both total momentum and total kinetic energy", ["Total momentum only", "Total kinetic energy only", "Neither momentum nor kinetic energy"], "C", r"""
Total momentum is conserved in every collision when no outside force acts. A collision is called **elastic** when the total kinetic energy is conserved as well.

Option Total momentum only describes an **inelastic** collision, in which some kinetic energy becomes heat and sound. Option Total kinetic energy only is wrong because momentum is always conserved. Option Neither momentum nor kinetic energy is wrong for the same reason.
""", "Book 2, page 185")

# ======================= HARD =======================
calc("hard", N, r"Two masses, 3 kg and 2 kg, hang from the ends of a light string that passes over a smooth pulley. They are released. What is their acceleration? (Take $g = 10\text{ m/s}^2$)",
     r"$2\text{ m/s}^2$", [r"$10\text{ m/s}^2$", r"$5\text{ m/s}^2$", r"$3.3\text{ m/s}^2$"], "D", r"""
The resultant force is the **difference** of the weights, and it moves **both** masses:

$30 - 20 = (3 + 2)a$

$a = \dfrac{10}{5} = 2\text{ m/s}^2$

Option $10\text{ m/s}^2$ is the acceleration of a body in free fall, or the resultant force without dividing by the mass. Option $5\text{ m/s}^2$ divides by the 2 kg mass only. Option $3.3\text{ m/s}^2$ divides by the 3 kg mass only.
""", Q(2, "m/s^2"), [Q(10, "m/s^2"), Q(5, "m/s^2"), Q(F(10, 3), "m/s^2")], rounded=True)

calc("hard", N, "Trolley X, of mass 2 kg, moves east at 6 m/s. Trolley Y, of mass 3 kg, moves **west** at 2 m/s. They meet and stick together. Take east as positive. What is their velocity after the collision?",
     r"$1.2\text{ m/s}$", [r"$3.6\text{ m/s}$", r"$-1.2\text{ m/s}$", r"$2\text{ m/s}$"], "A", r"""
East is positive, so Y's velocity is $-2\text{ m/s}$:

$2 \times 6 + 3 \times (-2) = (2 + 3)v$

$12 - 6 = 5v$, so $v = 1.2\text{ m/s}$ (positive, so towards the east)

Option $3.6\text{ m/s}$ adds the momenta as if both trolleys moved east. Option $-1.2\text{ m/s}$ is towards the west, but X has the larger momentum, so they move east. Option $2\text{ m/s}$ divides by the 3 kg only.
""", Q(F(6, 5), "m/s"), [Q(F(18, 5), "m/s"), Q(F(-6, 5), "m/s"), Q(2, "m/s")])

calc("hard", N, "A trolley of mass 4 kg moving at 3 m/s hits a trolley of mass 2 kg at rest. They move on together. How much kinetic energy is **lost**?",
     "6 J", ["12 J", "18 J", "0 J"], "B", r"""
1. Speed after: $4 \times 3 = 6v$, so $v = 2\text{ m/s}$
2. Kinetic energy before: $\dfrac{1}{2} \times 4 \times 3^2 = 18\text{ J}$
3. Kinetic energy after: $\dfrac{1}{2} \times 6 \times 2^2 = 12\text{ J}$
4. Lost: $18 - 12 = 6\text{ J}$

Option 12 J is the kinetic energy that is left. Option 18 J is the kinetic energy at the start. Option 0 J would be right for an elastic collision, but bodies that stick together always lose some kinetic energy.
""", Q(18 - 12, "J"), [Q(12, "J"), Q(18, "J"), Q(0, "J")])

calc("hard", N, r"A hose sends out 5 kg of water every second at 20 m/s. The water hits a wall at right angles and does not bounce back. What is the force of the water on the wall?",
     "100 N", ["4 N", "1000 N", "200 N"], "C", r"""
Force is the change in momentum **per second**. Each second, 5 kg of water loses a speed of 20 m/s:

$F = 5 \times 20 = 100\text{ N}$

Option 4 N divides the speed by 5. Option 1000 N has the number for the kinetic energy per second, $\dfrac{1}{2} \times 5 \times 20^2$. Option 200 N would be right if the water bounced back at 20 m/s.
""", Q(100, "N"), [Q(4, "N"), Q(1000, "N"), Q(200, "N")])

calc("hard", N, r"A rocket of total mass 2000 kg burns fuel and sends gas straight down at 1500 m/s, at a rate of 20 kg every second. What is its acceleration at lift-off? (Take $g = 10\text{ m/s}^2$)",
     r"$5\text{ m/s}^2$", [r"$15\text{ m/s}^2$", r"$25\text{ m/s}^2$", r"$10\text{ m/s}^2$"], "D", r"""
1. Upward push of the gas: $20 \times 1500 = 30\,000\text{ N}$
2. Weight: $2000 \times 10 = 20\,000\text{ N}$
3. Resultant: $10\,000\text{ N}$ upwards
4. $a = \dfrac{10\,000}{2000} = 5\text{ m/s}^2$

Option $15\text{ m/s}^2$ forgets the weight of the rocket. Option $25\text{ m/s}^2$ adds the weight instead of subtracting it. Option $10\text{ m/s}^2$ is only the value of $g$.
""", Q(5, "m/s^2"), [Q(15, "m/s^2"), Q(25, "m/s^2"), Q(10, "m/s^2")])

calc("hard", N, r"A 6 kg block on a smooth table is joined by a light string over a smooth pulley to a 2 kg mass that hangs freely. The system is released. What is the tension in the string? (Take $g = 10\text{ m/s}^2$)",
     "15 N", ["20 N", "5 N", "60 N"], "A", r"""
1. For both masses together: $20 = (6 + 2)a$, so $a = 2.5\text{ m/s}^2$
2. For the block on the table, only the tension pulls it: $T = 6 \times 2.5 = 15\text{ N}$

Check with the hanging mass: $20 - 15 = 2 \times 2.5$.

Option 20 N is the weight of the hanging mass. The tension is less than this, because the mass accelerates downwards. Option 5 N is $2 \times 2.5$, the resultant force on the hanging mass. Option 60 N is the weight of the block.
""", Q(15, "N"), [Q(20, "N"), Q(5, "N"), Q(60, "N")])

calc("hard", N, "A bullet of mass 20 g is fired into a 1.98 kg block of wood that hangs at rest from long strings. The bullet stays in the block, and the block moves off at 3 m/s. What was the speed of the bullet?",
     "300 m/s", ["297 m/s", "150 m/s", "30 m/s"], "B", r"""
The momentum of the bullet equals the momentum of the block **and** bullet together:

$0.020 \times u = (1.98 + 0.020) \times 3 = 6$

$u = \dfrac{6}{0.020} = 300\text{ m/s}$

Option 297 m/s leaves out the mass of the bullet after the collision. Option 150 m/s halves the answer. Option 30 m/s uses 0.2 kg for the mass of the bullet.
""", Q(300, "m/s"), [Q(1.98 * 3 / .02, "m/s"), Q(150, "m/s"), Q(30, "m/s")])

paper.write(sys.argv[1])
