r"""SS1 Elasticity questions (New School Physics, Book 1, Chapter 9, pages 95-100).

Original questions that follow the chapter: Hooke's law, elastic limit and yield point, stress, strain, Young's modulus,
and energy stored in springs. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss1-elasticity.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q  # also puts mcq.py on the path
from mcq import Ratio

paper = Paper("Properties of Matter")
calc, idea = paper.calc, paper.idea
ELA = "Elasticity"

# ======================= EASY =======================
idea("easy", ELA, "A rubber band is stretched and released, and it goes back to its first shape and size. What is this property called?",
     "Elasticity", ["Plasticity", "Viscosity", "Density"], "A", r"""
**Elasticity** is the ability of a material to go back to its first shape and size when the force on it is removed.

Option Plasticity is the opposite: the material keeps its new shape, as wet clay does. Option Viscosity is the friction between the layers of a liquid or gas. Option Density is the mass of each unit of volume.
""", "Book 1, page 95")

calc("easy", ELA, "A force of 12 N stretches a spring by 0.04 m. What is the force constant of the spring?",
     "300 N/m", ["0.48 N/m", "3 N/m", "0.0033 N/m"], "B", r"""
From Hooke's law, $F = ke$:

$k = \dfrac{F}{e} = \dfrac{12}{0.04} = 300\text{ N/m}$

Option 0.48 N/m multiplies the force by the extension. Option 3 N/m uses 4 cm for the extension without changing it to metres. Option 0.0033 N/m divides the extension by the force.
""", Q(12 / F(4, 100), "N/m"), [Q(12 * F(4, 100), "N/m"), Q(F(12, 4), "N/m"), Q(F(4, 100) / 12, "N/m")], rounded=True)

idea("easy", ELA, "What is the SI unit of **stress**?",
     r"$\text{N/m}^2$", [r"$\text{N/m}$", r"$\text{N m}$", r"$\text{N}$"], "C", r"""
Stress is force divided by area, so its unit is the newton per **square metre**. This unit is also called the pascal.

Option $\text{N/m}$ is the unit of the force constant of a spring. Option $\text{N m}$ is the unit of the moment of a force. Option $\text{N}$ is the unit of force alone.
""", "Book 1, page 97")

calc("easy", ELA, "The force constant of a spring is 50 N/m. By how much does a force of 10 N stretch it?",
     "0.2 m", ["5 m", "500 m", "0.1 m"], "D", r"""
$e = \dfrac{F}{k} = \dfrac{10}{50} = 0.2\text{ m}$

Option 5 m divides the force constant by the force. Option 500 m multiplies them. Option 0.1 m puts in an extra $\dfrac{1}{2}$, which belongs to the formula for the **energy** stored.
""", Q(F(10, 50), "m"), [Q(F(50, 10), "m"), Q(500, "m"), Q(F(10, 50) / 2, "m")])

idea("easy", ELA, "Which of these quantities has **no** unit?",
     "Strain", ["Stress", "Young's modulus", "Force constant"], "A", r"""
**Strain** is extension divided by original length. Both are lengths, so the units cancel.

Option Stress is measured in $\text{N/m}^2$. Option Young's modulus is stress divided by strain, so it is also measured in $\text{N/m}^2$. Option Force constant is measured in $\text{N/m}$.
""", "Book 1, page 98")

calc("easy", ELA, "A spring is 15 cm long. When a load hangs from it, the length becomes 19 cm. What is the extension?",
     "4 cm", ["34 cm", "19 cm", "17 cm"], "B", r"""
The extension is the **increase** in length:

$e = 19 - 15 = 4\text{ cm}$

Option 34 cm adds the two lengths. Option 19 cm is the new length, not the increase. Option 17 cm is the average of the two lengths.
""", Q(19 - 15, "cm"), [Q(19 + 15, "cm"), Q(19, "cm"), Q(F(19 + 15, 2), "cm")])

idea("easy", ELA, "A wire is stretched beyond its elastic limit, but it does not break. What happens when the load is removed?",
     "The wire stays longer than it was at first", ["The wire goes back to its first length", "The wire becomes shorter than it was at first", "The wire goes on stretching"], "C", r"""
Beyond the elastic limit, the wire is stretched **permanently**. It may shrink a little when the load is removed, but it does not go back to its first length.

Option The wire goes back to its first length is true only **below** the elastic limit. Option The wire becomes shorter than it was at first is wrong because stretching does not shorten a wire. Option The wire goes on stretching is wrong because there is no longer a force to stretch it.
""", "Book 1, page 97")

idea("easy", ELA, "A market trader hangs a bag of beans from a spring balance and reads its weight. On which law does the spring balance depend?",
     "Hooke's law", ["Ohm's law", "Boyle's law", "Snell's law"], "D", r"""
By **Hooke's law**, the extension of the spring is proportional to the load. So equal steps on the scale show equal increases in weight.

Option Ohm's law is about electric current and potential difference. Option Boyle's law is about the pressure and volume of a gas. Option Snell's law is about the bending of light.
""", "Book 1, page 97")

# ======================= MEDIUM =======================
calc("medium", ELA, "A force of 6 N stretches a spring by 2.4 cm. What extension does a force of 15 N produce? The elastic limit is not passed.",
     "6 cm", ["11.4 cm", "0.96 cm", "2.5 cm"], "A", r"""
The extension is proportional to the force:

$e = \dfrac{15}{6} \times 2.4 = 2.5 \times 2.4 = 6\text{ cm}$

Option 11.4 cm adds the extra 9 N to 2.4. Option 0.96 cm multiplies by $\dfrac{6}{15}$, but a larger force must give a larger extension. Option 2.5 cm is only the number of times the force has increased.
""", Q(F(15, 6) * F("2.4"), "cm"), [Q(F("2.4") + 9, "cm"), Q(F(6, 15) * F("2.4"), "cm"), Q(F(15, 6), "cm")])

A = F("2.0e-6")
calc("medium", ELA, r"A steel wire has a cross-sectional area of $2.0 \times 10^{-6}\text{ m}^2$. It holds up a load of 440 N. What is the stress in the wire?",
     r"$2.2 \times 10^{8}\text{ N/m}^2$", [r"$8.8 \times 10^{-4}\text{ N/m}^2$", r"$4.5 \times 10^{-9}\text{ N/m}^2$", r"$1.1 \times 10^{8}\text{ N/m}^2$"], "B", r"""
$\text{Stress} = \dfrac{F}{A} = \dfrac{440}{2.0 \times 10^{-6}} = 2.2 \times 10^{8}\text{ N/m}^2$

Option $8.8 \times 10^{-4}\text{ N/m}^2$ multiplies the force by the area. Option $4.5 \times 10^{-9}\text{ N/m}^2$ divides the area by the force. Option $1.1 \times 10^{8}\text{ N/m}^2$ puts in an extra $\dfrac{1}{2}$.
""", Q(440 / A, "N/m^2"), [Q(440 * A, "N/m^2"), Q(A / 440, "N/m^2"), Q(220 / A, "N/m^2")], rounded=True)

calc("medium", ELA, "A wire 2.5 m long stretches by 1.0 mm when it is loaded. What is the strain?",
     r"$4.0 \times 10^{-4}$", [r"$0.4$", r"$2500$", r"$2.5 \times 10^{-3}$"], "C", r"""
Use the same unit for both lengths: $1.0\text{ mm} = 1.0 \times 10^{-3}\text{ m}$

$\text{Strain} = \dfrac{e}{l} = \dfrac{1.0 \times 10^{-3}}{2.5} = 4.0 \times 10^{-4}$

Option $0.4$ divides millimetres by metres. Option $2500$ divides the length by the extension. Option $2.5 \times 10^{-3}$ multiplies the two lengths.
""", F(1, 1000) / F(5, 2), [F(2, 5), F(5, 2) * 1000, F(5, 2) / 1000])

calc("medium", ELA, "A spring with a force constant of 800 N/m is compressed by 5 cm. How much energy is stored in it?",
     "1 J", ["2 J", "20 J", "10,000 J"], "D", r"""
Change the compression to metres: $5\text{ cm} = 0.05\text{ m}$

$W = \dfrac{1}{2}ke^2 = \dfrac{1}{2} \times 800 \times 0.05^2 = \dfrac{1}{2} \times 800 \times 0.0025 = 1\text{ J}$

Option 2 J leaves out the $\dfrac{1}{2}$. Option 20 J forgets to square the compression. Option 10,000 J leaves the compression in centimetres.
""", Q(400 * F(1, 20) ** 2, "J"), [Q(800 * F(1, 20) ** 2, "J"), Q(400 * F(1, 20), "J"), Q(400 * 25, "J")])

calc("medium", ELA, """The table shows the length of a spring with different loads. The elastic limit is not passed.

| Load (N) | 2 | 4 | 6 |
|---|---|---|---|
| Length (cm) | 12 | 15 | 18 |

How long is the spring with **no** load?""",
     "9 cm", ["12 cm", "10.5 cm", "6 cm"], "A", r"""
Each extra 2 N adds 3 cm. So take away 2 N and 3 cm from the first reading:

$12 - 3 = 9\text{ cm}$

Option 12 cm is the length with a load of 2 N. Option 10.5 cm takes away the stretch for only 1 N. Option 6 cm takes away 3 cm twice.
""", Q(12 - F(15 - 12, 2) * 2, "cm"), [Q(12, "cm"), Q(12 - F(3, 2), "cm"), Q(12 - 6, "cm")])

calc("medium", ELA, "Two identical springs hang side by side. Each has a force constant of 200 N/m. They share a load of 20 N equally. By how much does each spring stretch?",
     "0.05 m", ["0.1 m", "0.2 m", "10 m"], "B", r"""
Each spring holds half of the load: $\dfrac{20}{2} = 10\text{ N}$

$e = \dfrac{F}{k} = \dfrac{10}{200} = 0.05\text{ m}$

Option 0.1 m puts the whole load on each spring. Option 0.2 m is the total stretch if the springs hang one **below** the other. Option 10 m divides the force constant by the load.
""", Q(F(10, 200), "m"), [Q(F(20, 200), "m"), Q(F(20, 200) * 2, "m"), Q(F(200, 20), "m")])

idea("medium", ELA, "A rubber cord and a steel wire have the same length and thickness. The same force stretches the rubber much more than the steel. What does this show?",
     "Steel has the larger Young's modulus", ["Rubber has the larger Young's modulus", "Both have the same Young's modulus", "The stress in the rubber is larger"], "C", r"""
The force and the area are the same, so the **stress is the same**. The steel has a much smaller strain. Since Young's modulus = stress ÷ strain, steel has the **larger** Young's modulus.

Option Rubber has the larger Young's modulus is a common mistake. A large modulus means that a material is **hard** to stretch. Option Both have the same Young's modulus would need equal strains. Option The stress in the rubber is larger is wrong because stress is force ÷ area, and both are the same here.
""", "follows from Book 1, page 98")

idea("medium", ELA, "A load on a wire is increased little by little. What happens at the **yield point**?",
     "The wire begins to stretch a lot for only a small increase in load", ["The wire breaks into two pieces", "The extension first becomes proportional to the load", "The wire goes back to its first length"], "D", r"""
At the yield point, the wire has become plastic. A small extra load now gives a **sudden large extension**, and the wire will not go back to its first length.

Option The wire breaks into two pieces happens later, at the breaking point. Option The extension first becomes proportional to the load is wrong because this is true from the start, up to the proportional limit. Option The wire goes back to its first length happens only when the load is removed **before** the elastic limit.
""", "Book 1, page 97")

calc("medium", ELA, "A spring is 20 cm long. A mass of 500 g hung from it makes it 24 cm long. What mass would make it 27 cm long? The elastic limit is not passed.",
     "875 g", ["562.5 g", "675 g", "3375 g"], "A", r"""
Work with the **extensions**, not the lengths:

- 500 g gives $24 - 20 = 4\text{ cm}$
- We need $27 - 20 = 7\text{ cm}$

$m = \dfrac{7}{4} \times 500 = 875\text{ g}$

Option 562.5 g uses the lengths 27 and 24 instead of the extensions. Option 675 g uses the lengths 27 and 20. Option 3375 g mixes the length 27 with the extension 4.
""", Q(F(7, 4) * 500, "g"), [Q(F(27, 24) * 500, "g"), Q(F(27, 20) * 500, "g"), Q(F(27, 4) * 500, "g")])

calc("medium", ELA, "The force on an elastic cord is increased from 0 to 60 N, and the cord stretches by 0.15 m. How much work is done? The cord obeys Hooke's law.",
     "4.5 J", ["9 J", "400 J", "0.675 J"], "B", r"""
The force grows from 0 to 60 N, so use the **average** force:

$W = \dfrac{1}{2}Fe = \dfrac{1}{2} \times 60 \times 0.15 = 4.5\text{ J}$

Option 9 J uses 60 N all the way and forgets the $\dfrac{1}{2}$. Option 400 J divides the force by the extension, which gives the force constant in N/m. Option 0.675 J squares the extension, but that belongs to $\dfrac{1}{2}ke^2$.
""", Q(30 * F(15, 100), "J"), [Q(60 * F(15, 100), "J"), Q(60 / F(15, 100), "J"), Q(30 * F(15, 100) ** 2, "J")])

idea("medium", ELA, "A wire is replaced by one of the same material with **twice the diameter**. The load stays the same. What happens to the stress in the wire?",
     "It becomes one-quarter as large", ["It becomes half as large", "It stays the same", "It becomes four times as large"], "C", r"""
The area of a circle depends on the **square** of the diameter. Twice the diameter gives $2^2 = 4$ times the area. Stress = force ÷ area, so the stress is **one-quarter** as large.

Option It becomes half as large forgets to square the diameter. Option It stays the same would need the same area. Option It becomes four times as large is wrong because a thicker wire has **less** stress for the same load.
""", "follows from Book 1, page 97 (stress = F/A)")

# ======================= HARD =======================
calc("hard", ELA, r"A wire is 2.0 m long and has a cross-sectional area of $1.0 \times 10^{-6}\text{ m}^2$. A load of 100 N stretches it by 1.0 mm. What is the Young's modulus of the material?",
     r"$2.0 \times 10^{11}\text{ N/m}^2$", [r"$1.0 \times 10^{8}\text{ N/m}^2$", r"$2.0 \times 10^{8}\text{ N/m}^2$", r"$5.0 \times 10^{4}\text{ N/m}^2$"], "D", r"""
1. Stress: $\dfrac{F}{A} = \dfrac{100}{1.0 \times 10^{-6}} = 1.0 \times 10^{8}\text{ N/m}^2$
2. Strain: $\dfrac{e}{l} = \dfrac{1.0 \times 10^{-3}}{2.0} = 5.0 \times 10^{-4}$
3. Young's modulus: $\dfrac{1.0 \times 10^{8}}{5.0 \times 10^{-4}} = 2.0 \times 10^{11}\text{ N/m}^2$

Option $1.0 \times 10^{8}\text{ N/m}^2$ is only the stress. Option $2.0 \times 10^{8}\text{ N/m}^2$ leaves the extension in millimetres. Option $5.0 \times 10^{4}\text{ N/m}^2$ multiplies the stress by the strain instead of dividing.
""", Q(10 ** 8 / F(1, 2000), "N/m^2"), [Q(10 ** 8, "N/m^2"), Q(10 ** 8 / F(1, 2), "N/m^2"), Q(10 ** 8 * F(1, 2000), "N/m^2")])

calc("hard", ELA, "A spring with a force constant of 180 N/m is compressed by 10 cm. It then pushes a toy car of mass 0.2 kg along a smooth level track. What is the greatest speed of the car?",
     "3 m/s", ["9 m/s", "2.1 m/s", "0.9 m/s"], "A", r"""
On a smooth track, all the energy stored in the spring becomes kinetic energy:

$\dfrac{1}{2}ke^2 = \dfrac{1}{2}mv^2$

$v^2 = \dfrac{ke^2}{m} = \dfrac{180 \times 0.1^2}{0.2} = 9$

$v = 3\text{ m/s}$

Option 9 m/s is $v^2$ and forgets the square root. Option 2.1 m/s leaves out the $\dfrac{1}{2}$ in the kinetic energy only. Option 0.9 m/s is the value of the energy, 0.9 J.
""", Q(3 if 180 * F(1, 100) / F(1, 5) == 9 else 0, "m/s"), [Q(180 * F(1, 100) / F(1, 5), "m/s"), Q(math.sqrt(0.9 / 0.2), "m/s"), Q(90 * F(1, 100), "m/s")], rounded=True)

calc("hard", ELA, "A spring has a force constant of 500 N/m and is already stretched by 4 cm. How much **more** work is needed to stretch it to 8 cm?",
     "1.2 J", ["0.4 J", "1.6 J", "0.8 J"], "B", r"""
Subtract the energy already stored from the energy at 8 cm:

- At 8 cm: $\dfrac{1}{2} \times 500 \times 0.08^2 = 1.6\text{ J}$
- At 4 cm: $\dfrac{1}{2} \times 500 \times 0.04^2 = 0.4\text{ J}$

$\text{Extra work} = 1.6 - 0.4 = 1.2\text{ J}$

Option 0.4 J uses only the extra 4 cm, but the second 4 cm needs more work than the first. Option 1.6 J is the total work from the start. Option 0.8 J doubles the first 0.4 J, but the energy depends on the **square** of the extension.
""", Q(250 * (F(8, 100) ** 2 - F(4, 100) ** 2), "J"), [Q(250 * F(4, 100) ** 2, "J"), Q(250 * F(8, 100) ** 2, "J"), Q(500 * F(4, 100) ** 2, "J")])

calc("hard", ELA, r"A steel rope breaks if the stress in it is more than $3.0 \times 10^{8}\text{ N/m}^2$. What is the **smallest** cross-sectional area that can hold a load of 6000 N?",
     r"$2.0 \times 10^{-5}\text{ m}^2$", [r"$5.0 \times 10^{4}\text{ m}^2$", r"$1.8 \times 10^{12}\text{ m}^2$", r"$1.0 \times 10^{-5}\text{ m}^2$"], "C", r"""
Make $A$ the subject of stress $= \dfrac{F}{A}$:

$A = \dfrac{F}{\text{stress}} = \dfrac{6000}{3.0 \times 10^{8}} = 2.0 \times 10^{-5}\text{ m}^2$

A thinner rope would have a greater stress and would break.

Option $5.0 \times 10^{4}\text{ m}^2$ divides the stress by the force. That is bigger than several football fields! Option $1.8 \times 10^{12}\text{ m}^2$ multiplies them. Option $1.0 \times 10^{-5}\text{ m}^2$ halves the area, but this would **double** the stress.
""", Q(6000 / F(3 * 10 ** 8), "m^2"), [Q(F(3 * 10 ** 8, 6000), "m^2"), Q(6000 * 3 * 10 ** 8, "m^2"), Q(3000 / F(3 * 10 ** 8), "m^2")])

AY = F("1.5e-6") * 2 * 10 ** 11
calc("hard", ELA, r"A wire is 3.0 m long and has a cross-sectional area of $1.5 \times 10^{-6}\text{ m}^2$. Its Young's modulus is $2.0 \times 10^{11}\text{ N/m}^2$. By how much does a load of 50 N stretch it?",
     "0.50 mm", ["0.17 mm", "0.056 mm", "0.25 mm"], "D", r"""
From $Y = \dfrac{F/A}{e/l}$:

$e = \dfrac{Fl}{AY} = \dfrac{50 \times 3.0}{1.5 \times 10^{-6} \times 2.0 \times 10^{11}} = \dfrac{150}{3.0 \times 10^{5}} = 5.0 \times 10^{-4}\text{ m} = 0.50\text{ mm}$

Option 0.17 mm leaves out the length of the wire. Option 0.056 mm divides by the length instead of multiplying. Option 0.25 mm puts in an extra $\dfrac{1}{2}$.
""", Q(150 / AY * 1000, "mm"), [Q(50 / AY * 1000, "mm"), Q(F(50, 3) / AY * 1000, "mm"), Q(75 / AY * 1000, "mm")], rounded=True)

calc("hard", ELA, "Wires X and Y are made of the same material and hold equal loads. X is twice as long as Y and has twice the diameter. What is the ratio of the extension of X to the extension of Y?",
     "$1 : 2$", ["$1 : 1$", "$2 : 1$", "$8 : 1$"], "A", r"""
From $e = \dfrac{Fl}{AY}$, the extension is proportional to $\dfrac{l}{A}$.

- Twice the length makes the extension **2 times** as large.
- Twice the diameter gives 4 times the area, so the extension is **4 times smaller**.

$\text{Ratio} = \dfrac{2}{4} = \dfrac{1}{2}$, or $1 : 2$

Option $1 : 1$ makes the area only 2 times as large and forgets to square the diameter. Option $2 : 1$ uses the length and ignores the area, or gives the ratio the wrong way round. Option $8 : 1$ multiplies by 4 for the area instead of dividing.
""", Ratio(1, 2), [Ratio(1, 1), Ratio(2, 1), Ratio(8, 1)])

load, ext = [10, 20, 30, 40, 50], [4, 8, 12, 17, 25]
calc("hard", ELA, """The table shows the extension of a wire as the load on it is increased.

| Load (N) | 10 | 20 | 30 | 40 | 50 |
|---|---|---|---|---|---|
| Extension (mm) | 4 | 8 | 12 | 17 | 25 |

What is the largest load in the table for which the wire obeys Hooke's law?""",
     "30 N", ["20 N", "40 N", "50 N"], "B", r"""
While the wire obeys Hooke's law, every extra 10 N adds the same extension.

- 10 N, 20 N and 30 N: 4 mm more each time
- 40 N: 5 mm more
- 50 N: 8 mm more

The law holds up to **30 N**.

Option 20 N stops too early, since 30 N still gives $3 \times 4 = 12\text{ mm}$. Option 40 N would need an extension of 16 mm, not 17 mm. Option 50 N would need 20 mm, not 25 mm.
""", Q(max(l for l, e in zip(load, ext) if F(e, l) == F(4, 10)), "N"), [Q(20, "N"), Q(40, "N"), Q(50, "N")])

paper.write(sys.argv[1])
