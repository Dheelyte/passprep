r"""SS2 Simple harmonic motion questions (New School Physics, Book 2, Chapter 5, pages 168-179).

Original questions that follow the chapter. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss2-simple-harmonic-motion.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q  # also puts mcq.py on the path
from mcq import Ratio

paper = Paper("Motion")
calc, idea = paper.calc, paper.idea
H = "Simple harmonic motion"
pi = math.pi

# ======================= EASY =======================
idea("easy", H, "What is the **amplitude** of a vibrating body?",
     "Its greatest distance from the rest position", ["The time for one complete vibration", "The number of vibrations in one second", "The distance from one end of its path to the other"], "A", r"""
The amplitude is the **maximum displacement** from the middle, or rest, position.

Option The time for one complete vibration is the period. Option The number of vibrations in one second is the frequency. Option The distance from one end of its path to the other is **twice** the amplitude.
""", "Book 2, page 170")

calc("easy", H, "A spring makes 40 complete vibrations in 20 s. What is its frequency?",
     "2 Hz", ["0.5 Hz", "20 Hz", "800 Hz"], "B", r"""
Frequency is the number of vibrations in one second:

$f = \dfrac{40}{20} = 2\text{ Hz}$

Option 0.5 Hz has the number for the **period**, $\dfrac{20}{40} = 0.5\text{ s}$. Option 20 Hz subtracts 20 from 40. Option 800 Hz multiplies them.
""", Q(2, "Hz"), [Q(.5, "Hz"), Q(20, "Hz"), Q(800, "Hz")])

calc("easy", H, "A body vibrates with a frequency of 5 Hz. What is its period?",
     "0.2 s", ["5 s", "2 s", "0.5 s"], "C", r"""
$T = \dfrac{1}{f} = \dfrac{1}{5} = 0.2\text{ s}$

Option 5 s uses the number for the frequency. Option 2 s and Option 0.5 s make mistakes with $\dfrac{1}{5}$, which is 0.2.
""", Q(F(1, 5), "s"), [Q(5, "s"), Q(2, "s"), Q(.5, "s")])

idea("easy", H, "A simple pendulum swings through a small angle. Which of these changes its **period**?",
     "The length of the string", ["The mass of the bob", "The colour of the bob", "The day of the week"], "D", r"""
$T = 2\pi\sqrt{\dfrac{l}{g}}$, so at one place the period depends only on the **length**. A longer pendulum swings more slowly.

Option The mass of the bob is not in the formula, so a heavy bob and a light bob swing in the same time. Option The colour of the bob and Option The day of the week have no effect on the motion.
""", "Book 2, page 174")

idea("easy", H, "Which of these moves with **simple harmonic motion**, at least very nearly?",
     "The end of a prong of a sounding tuning fork", ["A car moving along a straight road", "A stone falling from a roof", "The tip of the minute hand of a clock"], "A", r"""
The prong moves to and fro about a rest position, and a force always pulls it back towards that position.

Option A car moving along a straight road does not move to and fro. Option A stone falling from a roof moves in one direction with a constant acceleration. Option The tip of the minute hand of a clock moves in a circle at a steady speed.
""", "Book 2, page 168")

idea("easy", H, "In simple harmonic motion, in which direction is the **acceleration** at all times?",
     "Towards the rest position", ["Away from the rest position", "In the direction of the velocity", "Vertically downwards"], "B", r"""
The restoring force always pulls the body back to the middle of its path. So the acceleration is always **towards the rest position**.

Option Away from the rest position is the direction of the **displacement**. Option In the direction of the velocity is true only while the body moves towards the middle. Option Vertically downwards is wrong because the body may vibrate in any direction.
""", "Book 2, page 171")

idea("easy", H, "At which point of a simple harmonic motion is the size of the **acceleration** greatest?",
     "At each end of the path", ["At the middle of the path", "Halfway between the middle and one end", "It is the same at every point"], "C", r"""
The acceleration is $\omega^2 x$, so it is greatest where the displacement $x$ is greatest. This is at the **ends** of the path.

Option At the middle of the path is where the acceleration is **zero** and the speed is greatest. Option Halfway between the middle and one end has only half the greatest acceleration. Option It is the same at every point describes free fall, not simple harmonic motion.
""", "Book 2, pages 171 and 176")

calc("easy", H, "A piston moves with simple harmonic motion. The distance between the two ends of its path is 12 cm. What is the amplitude?",
     "6 cm", ["12 cm", "24 cm", "3 cm"], "D", r"""
The amplitude is measured from the **middle** of the path to one end:

$\dfrac{12}{2} = 6\text{ cm}$

Option 12 cm is the whole length of the path. Option 24 cm is the distance moved in one complete vibration. Option 3 cm halves the length twice.
""", Q(6, "cm"), [Q(12, "cm"), Q(24, "cm"), Q(3, "cm")])

# ======================= MEDIUM =======================
calc("medium", H, r"A body in simple harmonic motion has a period of 0.5 s. What is its angular speed? (Take $\pi = 3.14$)",
     "12.6 rad/s", ["3.14 rad/s", "0.08 rad/s", "2 rad/s"], "A", r"""
$\omega = \dfrac{2\pi}{T} = \dfrac{2 \times 3.14}{0.5} = 12.6\text{ rad/s}$

Option 3.14 rad/s multiplies $2\pi$ by 0.5 instead of dividing. Option 0.08 rad/s divides the wrong way round. Option 2 rad/s is the number for the frequency, $\dfrac{1}{T} = 2\text{ Hz}$, without the $2\pi$.
""", Q(4 * pi, "rad/s"), [Q(pi, "rad/s"), Q(.5 / (2 * pi), "rad/s"), Q(2, "rad/s")], rounded=True)

calc("medium", H, "A mass moves with simple harmonic motion of amplitude 0.05 m and angular speed 20 rad/s. What is its **greatest speed**?",
     "1 m/s", ["20 m/s", "400 m/s", "0.05 m/s"], "B", r"""
The speed is greatest at the middle of the path:

$v_{\text{max}} = \omega A = 20 \times 0.05 = 1\text{ m/s}$

Option 20 m/s has the number for the greatest **acceleration**, $\omega^2 A = 20\text{ m/s}^2$. Option 400 m/s divides the angular speed by the amplitude. Option 0.05 m/s has the number for $\omega A^2$.
""", Q(1, "m/s"), [Q(20, "m/s"), Q(400, "m/s"), Q(20 * F(25, 10000), "m/s")])

calc("medium", H, "A platform moves up and down with simple harmonic motion of amplitude 0.04 m and angular speed 10 rad/s. What is its **greatest acceleration**?",
     r"$4\text{ m/s}^2$", [r"$0.4\text{ m/s}^2$", r"$0.16\text{ m/s}^2$", r"$250\text{ m/s}^2$"], "C", r"""
The acceleration is greatest at the ends of the path:

$a_{\text{max}} = \omega^2 A = 10^2 \times 0.04 = 4\text{ m/s}^2$

Option $0.4\text{ m/s}^2$ forgets to square $\omega$. That gives the number for the greatest **speed**. Option $0.16\text{ m/s}^2$ squares the amplitude as well. Option $250\text{ m/s}^2$ divides $\omega$ by $A$.
""", Q(4, "m/s^2"), [Q(.4, "m/s^2"), Q(100 * F(4, 100) ** 2, "m/s^2"), Q(250, "m/s^2")])

idea("medium", H, "Soldiers are told to stop marching in step when they cross a light bridge. What is the danger if they stay in step?",
     "The bridge may be made to vibrate at its natural frequency", ["The soldiers weigh more when they march in step", "The bridge may stop vibrating completely", "The steps give the bridge too little energy"], "D", r"""
If the steps come at the bridge's own **natural frequency**, resonance occurs. The bridge takes in energy at every step and may swing so widely that it breaks.

Option The soldiers weigh more when they march in step is wrong because their weight does not change. Option The bridge may stop vibrating completely would not be a danger. Option The steps give the bridge too little energy is the opposite of what happens at resonance.
""", "applies resonance, Book 2, page 177")

calc("medium", H, r"A simple pendulum is 0.9 m long. What is its period? (Take $g = 10\text{ m/s}^2$, $\pi = 3.14$)",
     "1.88 s", ["0.30 s", "0.57 s", "0.94 s"], "A", r"""
$T = 2\pi\sqrt{\dfrac{l}{g}} = 2 \times 3.14 \times \sqrt{\dfrac{0.9}{10}} = 6.28 \times 0.3 = 1.88\text{ s}$

Option 0.30 s leaves out $2\pi$. Option 0.57 s forgets the square root: $6.28 \times 0.09$. Option 0.94 s leaves out the 2.
""", Q(2 * pi * .3, "s"), [Q(.3, "s"), Q(2 * pi * .09, "s"), Q(pi * .3, "s")], rounded=True)

calc("medium", H, "The length of a simple pendulum is made **4 times** as long. How many times as long is its period now?",
     "2 times", ["4 times", "16 times", "0.5 times"], "B", r"""
$T = 2\pi\sqrt{\dfrac{l}{g}}$, so the period depends on the **square root** of the length:

$\sqrt{4} = 2$ times

Option 4 times forgets the square root. Option 16 times squares the 4 instead. Option 0.5 times would mean that a longer pendulum swings faster, but it swings more slowly.
""", F(2), [F(4), F(16), F(1, 2)])

calc("medium", H, r"A mass of 0.5 kg hangs from a spring of force constant 50 N/m. What is the period of its vertical vibrations? (Take $\pi = 3.14$)",
     "0.63 s", ["62.8 s", "0.06 s", "0.10 s"], "C", r"""
$T = 2\pi\sqrt{\dfrac{m}{k}} = 2 \times 3.14 \times \sqrt{\dfrac{0.5}{50}} = 6.28 \times 0.1 = 0.63\text{ s}$

Option 62.8 s uses $\sqrt{\dfrac{k}{m}}$. Option 0.06 s forgets the square root. Option 0.10 s leaves out $2\pi$.
""", Q(2 * pi * .1, "s"), [Q(2 * pi * 10, "s"), Q(2 * pi * .01, "s"), Q(.1, "s")], rounded=True)

idea("medium", H, "A pendulum is left to swing in air. Each swing is a little smaller than the one before, until it stops. What is this kind of motion called?",
     "Damped vibration", ["Forced vibration", "Resonance", "Free vibration"], "D", r"""
Air resistance slowly takes energy away, so the amplitude gets smaller and smaller. This is **damped** vibration.

Option Forced vibration is kept going by a repeated force from outside. Option Resonance makes the amplitude **larger**, not smaller. Option Free vibration would keep the same amplitude for ever, because no energy would be lost.
""", "Book 2, pages 176-177")

calc("medium", H, "A body moves with simple harmonic motion of amplitude 10 cm and angular speed 5 rad/s. What is its speed when it is 6 cm from the middle of its path?",
     "40 cm/s", ["50 cm/s", "20 cm/s", "30 cm/s"], "A", r"""
$v = \omega\sqrt{A^2 - x^2} = 5 \times \sqrt{10^2 - 6^2} = 5 \times 8 = 40\text{ cm/s}$

Option 50 cm/s is $\omega A$, the speed at the **middle**. Option 20 cm/s uses $A - x$ instead of $\sqrt{A^2 - x^2}$. Option 30 cm/s is $\omega x$.
""", Q(5 * math.sqrt(64), "cm/s"), [Q(50, "cm/s"), Q(20, "cm/s"), Q(30, "cm/s")])

calc("medium", H, "A mass on a spring of force constant 200 N/m vibrates with an amplitude of 0.1 m. What is the total energy of the vibration?",
     "1 J", ["2 J", "10 J", "20 J"], "B", r"""
At the end of the path, all the energy is stored in the spring:

$E = \dfrac{1}{2}kA^2 = \dfrac{1}{2} \times 200 \times 0.1^2 = 1\text{ J}$

Option 2 J leaves out the $\dfrac{1}{2}$. Option 10 J forgets to square the amplitude. Option 20 J makes both mistakes.
""", Q(100 * F(1, 100), "J"), [Q(2, "J"), Q(10, "J"), Q(20, "J")])

idea("medium", H, "In a pendulum experiment, a graph of $T^2$ (vertical axis) is drawn against the length $l$ (horizontal axis). It is a straight line through the origin. What is its gradient equal to?",
     r"$\dfrac{4\pi^2}{g}$", [r"$\dfrac{g}{4\pi^2}$", r"$\dfrac{2\pi}{g}$", r"$4\pi^2 g$"], "C", r"""
Square both sides of $T = 2\pi\sqrt{\dfrac{l}{g}}$:

$T^2 = \dfrac{4\pi^2}{g} \times l$

So the gradient is $\dfrac{4\pi^2}{g}$, and $g$ can be found from it.

Option $\dfrac{g}{4\pi^2}$ is the gradient of $l$ against $T^2$. Option $\dfrac{2\pi}{g}$ forgets to square the $2\pi$. Option $4\pi^2 g$ multiplies by $g$ instead of dividing.
""", "Book 2, page 173")

# ======================= HARD =======================
calc("hard", H, r"A pendulum has a period of 2.0 s on the Earth. What is its period on the Moon, where $g$ is **one-sixth** as large?",
     "4.9 s", ["2.0 s", "12 s", "0.82 s"], "D", r"""
$T = 2\pi\sqrt{\dfrac{l}{g}}$, so when $g$ is divided by 6, the period is multiplied by $\sqrt{6}$:

$2.0 \times \sqrt{6} = 2.0 \times 2.45 = 4.9\text{ s}$

Option 2.0 s forgets that the period depends on $g$. Option 12 s multiplies by 6 and forgets the square root. Option 0.82 s **divides** by $\sqrt{6}$, but weaker gravity makes the pendulum swing more slowly.
""", Q(2 * math.sqrt(6), "s"), [Q(2, "s"), Q(12, "s"), Q(2 / math.sqrt(6), "s")], rounded=True)

calc("hard", H, r"A simple pendulum 0.81 m long makes 20 complete swings in 36 s. What value of $g$ does this give? (Take $\pi = 3.14$)",
     r"$9.86\text{ m/s}^2$", [r"$17.7\text{ m/s}^2$", r"$2.46\text{ m/s}^2$", r"$1.57\text{ m/s}^2$"], "A", r"""
1. Period: $T = \dfrac{36}{20} = 1.8\text{ s}$, so $T^2 = 3.24$
2. $g = \dfrac{4\pi^2 l}{T^2} = \dfrac{4 \times 3.14^2 \times 0.81}{3.24} = 9.86\text{ m/s}^2$

Option $17.7\text{ m/s}^2$ forgets to square the period. Option $2.46\text{ m/s}^2$ leaves out the 4. Option $1.57\text{ m/s}^2$ uses $2\pi$ and forgets to square it.
""", Q(3.14 ** 2, "m/s^2"), [Q(4 * 3.14 ** 2 * .81 / 1.8, "m/s^2"), Q(3.14 ** 2 / 4, "m/s^2"), Q(2 * 3.14 * .25, "m/s^2")], rounded=True)

calc("hard", H, "A mass on a spring vibrates with an amplitude of 10 cm. At what distance from the middle of its path is its kinetic energy **equal** to its potential energy?",
     "7.1 cm", ["5.0 cm", "2.5 cm", "8.7 cm"], "B", r"""
The potential energy must be half of the total energy:

$\dfrac{1}{2}kx^2 = \dfrac{1}{2} \times \dfrac{1}{2}kA^2$

$x^2 = \dfrac{A^2}{2} = 50$, so $x = 7.1\text{ cm}$

Option 5.0 cm is halfway along, but the potential energy there is only $\dfrac{1}{4}$ of the total. Option 2.5 cm takes a quarter of the amplitude. Option 8.7 cm is where the potential energy is $\dfrac{3}{4}$ of the total.
""", Q(math.sqrt(50), "cm"), [Q(5, "cm"), Q(2.5, "cm"), Q(math.sqrt(75), "cm")], rounded=True)

calc("hard", H, r"A body in simple harmonic motion has a greatest speed of 0.6 m/s and a greatest acceleration of $3\text{ m/s}^2$. What is its period? (Take $\pi = 3.14$)",
     "1.26 s", ["0.20 s", "3.49 s", "5.00 s"], "C", r"""
$v_{\text{max}} = \omega A$ and $a_{\text{max}} = \omega^2 A$. Divide them:

$\omega = \dfrac{a_{\text{max}}}{v_{\text{max}}} = \dfrac{3}{0.6} = 5\text{ rad/s}$

$T = \dfrac{2\pi}{\omega} = \dfrac{6.28}{5} = 1.26\text{ s}$

Option 0.20 s is $\dfrac{0.6}{3}$, which is $\dfrac{1}{\omega}$ without the $2\pi$. Option 3.49 s multiplies 3 by 0.6 to get $\omega$. Option 5.00 s has the number for $\omega$.
""", Q(2 * pi / 5, "s"), [Q(.2, "s"), Q(2 * pi / 1.8, "s"), Q(5, "s")], rounded=True)

calc("hard", H, r"The bob of a pendulum is pulled aside until it is 5 cm **higher** than its lowest point, and then released. What is its greatest speed? (Take $g = 10\text{ m/s}^2$)",
     "1 m/s", ["10 m/s", "0.71 m/s", "0.5 m/s"], "D", r"""
All the potential energy at the top becomes kinetic energy at the lowest point:

$mgh = \dfrac{1}{2}mv^2$

$v = \sqrt{2gh} = \sqrt{2 \times 10 \times 0.05} = \sqrt{1} = 1\text{ m/s}$

Option 10 m/s leaves the height in centimetres. Option 0.71 m/s leaves out the 2. Option 0.5 m/s multiplies $g$ by $h$.
""", Q(math.sqrt(1), "m/s"), [Q(10, "m/s"), Q(math.sqrt(.5), "m/s"), Q(.5, "m/s")], rounded=True)

calc("hard", H, "A body moves with simple harmonic motion of period 12 s. It starts from one **end** of its path. How long does it take to reach a point halfway between that end and the middle?",
     "2 s", ["1.5 s", "3 s", "1 s"], "A", r"""
Starting from an end, $x = A\cos\omega t$. Halfway to the middle, $x = \dfrac{A}{2}$:

$\cos\omega t = \dfrac{1}{2}$, so $\omega t = 60^\circ$

$60^\circ$ is $\dfrac{1}{6}$ of a complete cycle: $\dfrac{12}{6} = 2\text{ s}$

Option 1.5 s halves the 3 s taken from the end to the middle, but the body moves slowly near the end. Option 3 s is the time to reach the middle. Option 1 s is the time for the **second** half, from that point to the middle.
""", Q(12 * math.acos(.5) / (2 * pi), "s"), [Q(1.5, "s"), Q(3, "s"), Q(1, "s")])

calc("hard", H, "A mass $m$ on a spring vibrates with a period of 2 s. When 0.5 kg is added to it, the period becomes 3 s. What is $m$? Ignore the mass of the spring.",
     "0.40 kg", ["1.00 kg", "0.90 kg", "0.22 kg"], "B", r"""
$T = 2\pi\sqrt{\dfrac{m}{k}}$, so $T^2$ is proportional to the mass:

$\dfrac{m + 0.5}{m} = \dfrac{3^2}{2^2} = 2.25$

$m + 0.5 = 2.25m$, so $1.25m = 0.5$ and $m = 0.40\text{ kg}$

Option 1.00 kg uses $\dfrac{3}{2}$ and forgets to square it. Option 0.90 kg is the new total mass. Option 0.22 kg divides 0.5 by 2.25.
""", Q(.5 / 1.25, "kg"), [Q(1, "kg"), Q(.9, "kg"), Q(.5 / 2.25, "kg")], rounded=True)

paper.write(sys.argv[1])
