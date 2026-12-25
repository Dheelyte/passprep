r"""SS1 Surface tension, capillarity and viscosity questions (New School Physics, Book 1, Chapter 11, pages 104-109).

Original questions that follow the chapter. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss1-surface-tension-and-viscosity.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q

paper = Paper("Properties of Matter")
calc, idea = paper.calc, paper.idea
SURF, VISC = "Surface tension and capillarity", "Viscosity"

# ======================= EASY =======================
idea("easy", SURF, "Some insects can walk on the surface of a pond without sinking. Which property of water makes this possible?",
     "Surface tension", ["Viscosity", "Diffusion", "Capillarity"], "A", r"""
**Surface tension** makes the surface of the water act like a stretched elastic skin. It can support a small weight.

Option Viscosity is the friction inside a moving liquid. Option Diffusion is the spreading of molecules from one place to another. Option Capillarity is the rise or fall of a liquid in a narrow tube.
""", "Book 1, page 104")

idea("easy", VISC, "Which of these liquids is the **most** viscous at room temperature?",
     "Honey", ["Water", "Kerosene", "Petrol"], "B", r"""
A viscous liquid flows slowly. **Honey** pours much more slowly than the others.

Option Water flows easily, so its viscosity is low. Option Kerosene also pours easily. Option Petrol flows even more easily than water.
""", "Book 1, page 107")

idea("easy", SURF, "What is the force of attraction between molecules of the **same** kind called?",
     "Cohesion", ["Adhesion", "Friction", "Upthrust"], "C", r"""
**Cohesion** is the attraction between molecules of the same kind, such as water and water.

Option Adhesion is the attraction between molecules of **different** kinds, such as water and glass. Option Friction opposes the sliding of one surface over another. Option Upthrust is the upward force of a fluid on a body in it.
""", "Book 1, page 106")

idea("easy", SURF, "The bottom edge of a dry paper towel is dipped in water. The water climbs up the towel. What is this effect called?",
     "Capillarity", ["Evaporation", "Osmosis", "Viscosity"], "D", r"""
The paper has many tiny spaces that act like narrow tubes. Water rises in them by **capillarity**.

Option Evaporation is a liquid changing to vapour. Option Osmosis is the movement of a solvent through a membrane that lets only some molecules pass. Option Viscosity is the friction inside a fluid. It slows the water down and does not make it rise.
""", "Book 1, pages 106-107")

idea("easy", SURF, "Which of these **lowers** the surface tension of water when it is added?",
     "Soap", ["Common salt", "Sand", "Ice cubes"], "A", r"""
**Soap** weakens the pull between the molecules at the surface, so the water spreads and wets things more easily.

Option Common salt does not lower the surface tension. It raises it slightly. Option Sand does not dissolve, so it has no such effect. Option Ice cubes cool the water, and cooler water has a **higher** surface tension.
""", "Book 1, page 105")

idea("easy", VISC, "Engine oil forms a layer that keeps moving metal parts apart. Which property of the oil makes it good for this?",
     "Its viscosity", ["Its colour", "Its smell", "Its low boiling point"], "B", r"""
Because of its **viscosity**, the oil is not easily squeezed out from between the parts. It stays there and stops them from rubbing together.

Option Its colour and Option Its smell do not affect how the oil flows. Option Its low boiling point is wrong because engine oil has a **high** boiling point. If it boiled easily, it would be useless in a hot engine.
""", "Book 1, page 108")

idea("easy", SURF, "Why does a very small drop of water take the shape of a sphere?",
     "Surface tension pulls its surface to the smallest possible area", ["Gravity pulls it equally in all directions", "Viscosity stops it from changing shape", "Air pushes only on its sides"], "C", r"""
Surface tension makes the surface shrink as much as it can. For a given volume, a **sphere has the smallest surface area**.

Option Gravity pulls it equally in all directions is wrong because gravity pulls only downwards. It makes **large** drops flatter. Option Viscosity stops it from changing shape is wrong because viscosity only slows down flow. Option Air pushes only on its sides is wrong because air pushes on every part of the drop.
""", "Book 1, pages 104-105")

idea("easy", VISC, "A stone falling through deep oil speeds up at first and then falls at a constant velocity. What is this constant velocity called?",
     "Terminal velocity", ["Average velocity", "Initial velocity", "Relative velocity"], "D", r"""
The constant velocity reached when the forces on a falling body balance is its **terminal velocity**.

Option Average velocity is the total displacement divided by the total time. Option Initial velocity is the velocity at the start. Option Relative velocity is the velocity of one body as seen from another.
""", "Book 1, page 107")

# ======================= MEDIUM =======================
idea("medium", VISC, "Groundnut oil pours more easily when it has been warmed. Why?",
     "The viscosity of a liquid falls when its temperature rises", ["The viscosity of a liquid rises when its temperature rises", "Warm oil has a smaller mass than cold oil", "Warm oil is pulled down by a stronger force of gravity"], "A", r"""
When the oil is warmed, its molecules move faster and slide past one another more easily. So its **viscosity falls**.

Option The viscosity of a liquid rises when its temperature rises would make the warm oil pour more slowly. Option Warm oil has a smaller mass than cold oil is wrong because heating makes the oil expand but does not change its mass. Option Warm oil is pulled down by a stronger force of gravity is wrong because gravity does not depend on temperature.
""", "Book 1, page 108")

calc("medium", VISC, "A steel ball of weight 0.50 N falls through oil at its terminal velocity. The upthrust on it is 0.06 N. What is the viscous force on the ball?",
     "0.44 N", ["0.56 N", "0.50 N", "0.06 N"], "B", r"""
At terminal velocity, the forces balance. The weight acts down, and the upthrust and viscous force act up:

$W = U + V$

$V = 0.50 - 0.06 = 0.44\text{ N}$

Option 0.56 N adds the upthrust to the weight. Option 0.50 N forgets the upthrust. Option 0.06 N is the upthrust itself.
""", Q(F("0.50") - F("0.06"), "N"), [Q(F("0.56"), "N"), Q(F("0.50"), "N"), Q(F("0.06"), "N")])

idea("medium", SURF, "Three clean glass tubes stand in a dish of water. Their inner radii are 0.2 mm, 0.5 mm and 1.0 mm. In which tube does the water rise highest?",
     "The 0.2 mm tube", ["The 1.0 mm tube", "The 0.5 mm tube", "It rises to the same height in all three"], "C", r"""
The **narrower** the tube, the higher the water rises, because there is less water to hold up at each height.

Option The 1.0 mm tube is the widest, so its water rises the least. Option The 0.5 mm tube comes between the other two. Option It rises to the same height in all three is true for wide connected vessels, but not for narrow tubes.
""", "Book 1, page 105")

idea("medium", SURF, "A narrow glass tube is dipped in **mercury**. How does the mercury inside the tube look?",
     "Lower than outside, with a surface that bulges upwards", ["Higher than outside, with a surface that curves downwards", "Higher than outside, with a surface that bulges upwards", "Level with the outside, with a flat surface"], "D", r"""
The cohesion between mercury molecules is stronger than their adhesion to glass. So the mercury pulls away from the glass. Its level is **lower**, and its surface **bulges upwards** (convex).

Option Higher than outside, with a surface that curves downwards describes **water** in glass, where adhesion is stronger. Option Higher than outside, with a surface that bulges upwards is wrong because a liquid that does not wet the glass is pushed down. Option Level with the outside, with a flat surface ignores capillarity.
""", "Book 1, pages 105-106")

idea("medium", VISC, """Identical steel balls are dropped into equal depths of four liquids. The table shows the time each ball takes to reach the bottom.

| Liquid | P | Q | R | S |
|---|---|---|---|---|
| Time (s) | 2.1 | 9.5 | 4.0 | 0.8 |

Which liquid is the most viscous? Assume that the liquids have the same density.""",
     "Liquid Q", ["Liquid P", "Liquid R", "Liquid S"], "A", r"""
A more viscous liquid opposes the ball more, so the ball takes **longer**. The longest time is 9.5 s, in liquid Q.

Option Liquid P takes only 2.1 s. Option Liquid R takes 4.0 s, so it is the second most viscous. Option Liquid S has the shortest time, so it is the **least** viscous.
""", "same idea as Activity 11.2, Book 1, page 108")

idea("medium", VISC, "Which statement is true of the viscous force in a liquid, but **not** of the sliding friction between two solids?",
     "It depends on the area of contact", ["It opposes motion", "It depends on the materials used", "It increases with the normal reaction"], "B", r"""
The viscous force is larger when the **area** between the layers is larger. Sliding friction between solids does not depend on the area of contact.

Option It opposes motion is true of both. Option It depends on the materials used is also true of both. Option It increases with the normal reaction is true of solid friction, but not of viscosity.
""", "Book 1, page 108")

idea("medium", VISC, "A stone is released from rest at the top of a tall jar of thick oil. What happens to its **acceleration** before it reaches its terminal velocity?",
     "It decreases to zero", ["It stays the same", "It increases steadily", "It is zero from the start"], "C", r"""
As the stone gets faster, the viscous force on it grows. The resultant downward force gets smaller, so the acceleration **decreases**. At terminal velocity it is zero.

Option It stays the same is true only when there is no resistance. Option It increases steadily describes the **velocity** more than the acceleration, but the velocity also stops increasing in the end. Option It is zero from the start is wrong because the stone would then never start to move.
""", "Book 1, page 107")

idea("medium", SURF, "A molecule at the surface of a liquid is pulled inwards, but a molecule deep inside has no resultant pull on it. Why is there a difference?",
     "The surface molecule has few molecules above it to pull it up", ["The surface molecule is heavier than the others", "The surface molecule has a different charge", "Molecules deep inside do not attract one another"], "D", r"""
Deep inside, a molecule is attracted equally from all sides. At the surface there are many liquid molecules below but **very few above**, so the resultant pull is inwards. This is the cause of surface tension.

Option The surface molecule is heavier than the others is wrong because all the molecules of the liquid are alike. Option The surface molecule has a different charge is wrong for the same reason. Option Molecules deep inside do not attract one another is wrong because they do. Their pulls just balance.
""", "Book 1, page 104")

calc("medium", VISC, "A ball falls through glycerine at its terminal velocity. It takes 1.5 s to pass between two marks that are 45 cm apart. What is its terminal velocity?",
     "0.30 m/s", ["30 m/s", "0.675 m/s", "3.3 m/s"], "A", r"""
The velocity is constant. Change the distance to metres: $45\text{ cm} = 0.45\text{ m}$

$v = \dfrac{0.45}{1.5} = 0.30\text{ m/s}$

Option 30 m/s is the answer in **centimetres** per second. Option 0.675 m/s multiplies the distance by the time. Option 3.3 m/s divides the time by the distance.
""", Q(F(45, 100) / F(3, 2), "m/s"), [Q(45 / F(3, 2), "m/s"), Q(F(45, 100) * F(3, 2), "m/s"), Q(F(3, 2) / F(45, 100), "m/s")], rounded=True)

idea("medium", VISC, "Why does an open parachute give a person a much **lower** terminal velocity?",
     "Its large area gives a large air resistance, even at a low speed", ["It makes the person's weight much smaller", "It removes the air below the person", "It makes the force of gravity act upwards"], "B", r"""
At terminal velocity, the upward forces balance the weight. A parachute has a large area, so the **air resistance** is large enough to balance the weight at a much lower speed.

Option It makes the person's weight much smaller is wrong because the weight does not change. Option It removes the air below the person is wrong because without air there would be no resistance at all. Option It makes the force of gravity act upwards is wrong because gravity always acts downwards.
""", "applies Book 1, pages 107-108")

idea("medium", SURF, "After rain, water stands in round beads on a newly waxed car instead of spreading out. What is the reason?",
     "Cohesion in water is stronger than its adhesion to wax", ["Adhesion of water to wax is stronger than cohesion in water", "Wax makes the water more viscous", "Wax takes away the surface tension of the water"], "C", r"""
Water molecules attract **each other** more than they are attracted to wax. So the water pulls itself into beads and does not wet the surface.

Option Adhesion of water to wax is stronger than cohesion in water would make the water spread out, as it does on clean glass. Option Wax makes the water more viscous is wrong because the wax does not mix with the water. Option Wax takes away the surface tension of the water is wrong because it is surface tension that gives the beads their round shape.
""", "applies Book 1, page 106")

# ======================= HARD =======================
U = 800 * F(5, 10 ** 6) * 10
calc("hard", VISC, r"A metal ball has a mass of 40 g and a volume of $5\text{ cm}^3$. It falls at its terminal velocity through oil of density $800\text{ kg/m}^3$. What is the viscous force on the ball? (Take $g = 10\text{ m/s}^2$)",
     "0.36 N", ["0.44 N", "0.40 N", "0.04 N"], "D", r"""
1. Weight: $W = 0.04 \times 10 = 0.40\text{ N}$
2. Upthrust = weight of oil pushed aside: $800 \times 5 \times 10^{-6} \times 10 = 0.04\text{ N}$
3. At terminal velocity: $V = W - U = 0.40 - 0.04 = 0.36\text{ N}$

Option 0.44 N adds the upthrust to the weight. Option 0.40 N is the weight and forgets the upthrust. Option 0.04 N is the upthrust.
""", Q(F(4, 10) - U, "N"), [Q(F(4, 10) + U, "N"), Q(F(4, 10), "N"), Q(U, "N")])

calc("hard", VISC, r"A ball of mass 0.2 kg is released from rest inside a tank of oil. The upthrust on it is 0.5 N. What is its acceleration at the moment it is **released**? (Take $g = 10\text{ m/s}^2$)",
     r"$7.5\text{ m/s}^2$", [r"$10\text{ m/s}^2$", r"$12.5\text{ m/s}^2$", r"$2.5\text{ m/s}^2$"], "A", r"""
At the moment of release, the ball is not yet moving, so the **viscous force is zero**. Only the weight and the upthrust act:

$a = \dfrac{W - U}{m} = \dfrac{2.0 - 0.5}{0.2} = 7.5\text{ m/s}^2$

Option $10\text{ m/s}^2$ forgets the upthrust. Option $12.5\text{ m/s}^2$ adds the upthrust to the weight. Option $2.5\text{ m/s}^2$ divides the upthrust alone by the mass.
""", Q((2 - F(1, 2)) / F(1, 5), "m/s^2"), [Q(10, "m/s^2"), Q((2 + F(1, 2)) / F(1, 5), "m/s^2"), Q(F(1, 2) / F(1, 5), "m/s^2")])

calc("hard", SURF, "The height to which water rises in a narrow glass tube is inversely proportional to the radius of the tube. Water rises 4.5 cm in a tube of radius 0.30 mm. How high will it rise in a tube of radius 0.90 mm?",
     "1.5 cm", ["13.5 cm", "0.5 cm", "5.1 cm"], "B", r"""
The height × radius is constant:

$h = \dfrac{4.5 \times 0.30}{0.90} = 1.5\text{ cm}$

The tube is 3 times as wide, so the water rises $\dfrac{1}{3}$ as high.

Option 13.5 cm multiplies by 3, but water rises **less** in a wider tube. Option 0.5 cm divides by $3^2$ instead of 3. Option 5.1 cm adds the 0.60 mm increase in radius to the height.
""", Q(F("4.5") / 3, "cm"), [Q(F("4.5") * 3, "cm"), Q(F("4.5") / 9, "cm"), Q(F("4.5") + F("0.6"), "cm")])

idea("hard", SURF, "Water can rise 6 cm in a certain narrow glass tube. The tube is pushed down until only 4 cm of it is above the water in the dish. What happens?",
     "The water rises to the top of the tube and stops there", ["The water rises to the top and flows out like a fountain", "The water rises to only 2 cm above the dish", "The water in the tube falls to the level in the dish"], "C", r"""
The water rises to the top, 4 cm up, and **stops**. At the top its surface becomes less curved, so the upward pull becomes just enough to hold up 4 cm of water.

Option The water rises to the top and flows out like a fountain is wrong because water that flowed for ever would give energy from nothing. Option The water rises to only 2 cm above the dish subtracts 4 from 6, but nothing makes the water stop below the top. Option The water in the tube falls to the level in the dish is wrong because surface tension still pulls the water up.
""", "standard result; extends Book 1, page 106")

W, Up = F(1, 2), F(1, 10)
calc("hard", VISC, r"A ball of mass 0.05 kg falls through oil. The upthrust on it is 0.1 N, and the viscous force is proportional to its speed. What is its acceleration when its speed is **half** of its terminal velocity? (Take $g = 10\text{ m/s}^2$)",
     r"$4\text{ m/s}^2$", [r"$8\text{ m/s}^2$", r"$0\text{ m/s}^2$", r"$6\text{ m/s}^2$"], "D", r"""
1. Weight: $0.05 \times 10 = 0.5\text{ N}$
2. At terminal velocity: $V = 0.5 - 0.1 = 0.4\text{ N}$
3. At half the speed, the viscous force is halved: $V = 0.2\text{ N}$
4. Resultant force: $0.5 - 0.1 - 0.2 = 0.2\text{ N}$
5. $a = \dfrac{0.2}{0.05} = 4\text{ m/s}^2$

Option $8\text{ m/s}^2$ leaves out the viscous force. Option $0\text{ m/s}^2$ is the acceleration at the **full** terminal velocity. Option $6\text{ m/s}^2$ leaves out the upthrust in step 4.
""", Q((W - Up - (W - Up) / 2) / F(5, 100), "m/s^2"), [Q((W - Up) / F(5, 100), "m/s^2"), Q(0, "m/s^2"), Q((W - (W - Up) / 2) / F(5, 100), "m/s^2")])

idea("hard", VISC, "Two balls have the same size and smoothness, but one is made of lead and the other of aluminium. They fall through the same deep oil. Which has the greater terminal velocity, and why?",
     "Lead, because a larger viscous force is needed to balance its weight", ["Aluminium, because a lighter ball meets less resistance", "Lead, because the oil gives it a smaller upthrust", "Neither, because the balls have the same size"], "A", r"""
The two balls have the same size, so the **upthrust is the same**. Lead is heavier, so a larger viscous force is needed to balance it. The viscous force grows with speed, so the lead ball must fall **faster** before the forces balance.

Option Aluminium, because a lighter ball meets less resistance is wrong because, at the same speed, the resistance depends on size and not on weight. Option Lead, because the oil gives it a smaller upthrust is wrong because the upthrust depends on the volume, which is the same. Option Neither, because the balls have the same size forgets that their weights are different.
""", "follows from Book 1, page 107 (V = W - U)")

idea("hard", SURF, "A loop of thin thread lies on a soap film in a wire ring. The film **inside** the loop is broken with a pin. What shape does the thread take, and why?",
     "A circle, because the film outside pulls it equally all round", ["A circle, because air pushes it outwards from inside the loop", "A straight line, because the film pulls it from one side only", "No change, because the thread is not part of the film"], "B", r"""
Before the pin is used, the film pulls the thread equally on both sides, so it can have any shape. When the inside film is gone, only the film **outside** pulls, equally all round. The outside film shrinks to the smallest area it can, and this leaves a **circular** hole.

Option A circle, because air pushes it outwards from inside the loop gives the wrong reason, because the air is on both sides of the film and pushes equally. Option A straight line, because the film pulls it from one side only would need a thread that is not a closed loop. Option No change, because the thread is not part of the film is wrong because the film touches the thread and pulls on it.
""", "Book 1, page 105")

paper.write(sys.argv[1])
