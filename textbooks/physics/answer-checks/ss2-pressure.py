r"""SS2 Pressure in fluids questions (New School Physics, Book 2, Chapter 16, pages 356-367, and section 10.1).

Original questions that follow the chapter. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss2-pressure.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q  # also puts mcq.py on the path
from mcq import Ratio

paper = Paper("Pressure and Flotation")
calc, idea = paper.calc, paper.idea
L, A = "Pressure in liquids", "Atmospheric pressure"
G = 10

# ======================= EASY =======================
calc("easy", L, r"A box of weight 600 N stands on an area of $0.3\text{ m}^2$. What pressure does it exert on the floor?",
     "2000 Pa", ["180 Pa", "600 Pa", "0.0005 Pa"], "A", r"""
$P = \dfrac{F}{A} = \dfrac{600}{0.3} = 2000\text{ Pa}$

Option 180 Pa multiplies the force by the area. Option 600 Pa has the number for the force. Option 0.0005 Pa divides the area by the force.
""", Q(F(600 * 10, 3), "Pa"), [Q(180, "Pa"), Q(600, "Pa"), Q(F(3, 6000), "Pa")])

calc("easy", L, r"What is the pressure due to the **water** at a depth of 5 m in a swimming pool? (Density of water $= 1000\text{ kg/m}^3$, $g = 10\text{ m/s}^2$)",
     "50 kPa", ["5 kPa", "0.5 kPa", "500 kPa"], "B", r"""
$P = h\rho g = 5 \times 1000 \times 10 = 50\,000\text{ Pa} = 50\text{ kPa}$

Option 5 kPa leaves out $g$. Option 0.5 kPa divides by $g$ instead of multiplying. Option 500 kPa uses $g$ twice.
""", Q(5 * 1000 * G, "Pa"), [Q(5000, "Pa"), Q(500, "Pa"), Q(500000, "Pa")])

idea("easy", A, "How does a drinking straw work?",
     "The atmosphere pushes the drink up the straw", ["The mouth pulls the drink up by its heat", "The straw attracts the drink", "The drink becomes lighter in the straw"], "C", r"""
Sucking lowers the air pressure **inside** the straw. The atmosphere presses on the drink in the cup and pushes it up.

Option The mouth pulls the drink up by its heat is wrong because heat has nothing to do with it. Option The straw attracts the drink is wrong because the drink would then rise without sucking. Option The drink becomes lighter in the straw is wrong because its density does not change.
""", "applies Book 2, pages 359-360")

idea("easy", L, "Three jars, one narrow, one wide and one with sloping sides, hold water to the **same height**. How do the pressures at the bottom compare?",
     "They are the same in all three", ["It is greatest in the wide jar", "It is greatest in the narrow jar", "It is greatest in the jar with sloping sides"], "D", r"""
$P = h\rho g$. The pressure depends only on the **depth**, the density and $g$, so it is the same in all three jars.

Option It is greatest in the wide jar mixes up pressure with the total **weight** of the water. Option It is greatest in the narrow jar and Option It is greatest in the jar with sloping sides are wrong because the width and the shape are not in the formula.
""", "Book 2, page 358")

idea("easy", L, "Which device works by **Pascal's principle**?",
     "The hydraulic brakes of a car", ["A pulley block", "A see-saw", "A mercury thermometer"], "A", r"""
Pascal's principle says that pressure applied to an enclosed fluid is passed on equally to **every part** of it. The brake fluid carries the pressure from the pedal to all the wheels.

Option A pulley block uses ropes, not a fluid. Option A see-saw works by moments. Option A mercury thermometer works because a liquid expands when it is heated.
""", "Book 2, pages 362-363")

idea("easy", A, "Which instrument measures **atmospheric pressure**?",
     "A barometer", ["A hydrometer", "A hygrometer", "A thermometer"], "B", r"""
A **barometer** measures the pressure of the atmosphere.

Option A hydrometer measures the relative density of a liquid. Option A hygrometer measures the humidity of the air. Option A thermometer measures temperature. The names barometer, hydrometer and hygrometer are easy to mix up.
""", "Book 2, pages 241-242 and 360")

idea("easy", L, "Why does a tractor have very **wide** tyres?",
     "To reduce the pressure on soft ground", ["To increase the pressure on soft ground", "To reduce the weight of the tractor", "To increase the density of the tractor"], "C", r"""
$P = \dfrac{F}{A}$. A larger area gives a **smaller** pressure, so the tractor does not sink.

Option To increase the pressure on soft ground would make the tractor sink. Option To reduce the weight of the tractor is wrong because wide tyres add weight. Option To increase the density of the tractor is wrong because density has nothing to do with sinking into the soil here.
""", "applies Book 2, page 357")

idea("easy", A, "Why is the atmospheric pressure **lower** on top of a high mountain than at sea level?",
     "There is less air above the mountain", ["The mountain blocks the air", "The air there is moving faster", "Gravity does not act there"], "D", r"""
The atmosphere presses down because of the weight of the air above. On a mountain there is **less air above**, so the pressure is lower.

Option The mountain blocks the air is wrong because the air is above and around the mountain. Option The air there is moving faster is not the reason, because the pressure is lower on calm days as well. Option Gravity does not act there is wrong because gravity on a mountain is almost the same as at sea level.
""", "Book 2, page 359")

# ======================= MEDIUM =======================
calc("medium", L, r"The pistons of a hydraulic jack have areas of $5\text{ cm}^2$ and $200\text{ cm}^2$. A force of 30 N is applied to the small piston. What load can the large piston lift? Ignore friction.",
     "1200 N", ["0.75 N", "235 N", "6000 N"], "A", r"""
The pressure is the same in both cylinders:

$\dfrac{30}{5} = \dfrac{F}{200}$

$F = 30 \times \dfrac{200}{5} = 1200\text{ N}$

Option 0.75 N turns the areas the wrong way round. Option 235 N adds the numbers. Option 6000 N multiplies 30 by 200 and forgets the area of the small piston.
""", Q(1200, "N"), [Q(.75, "N"), Q(235, "N"), Q(6000, "N")])

calc("medium", A, r"What is the **total** pressure on a diver 15 m below the surface of a lake? (Atmospheric pressure = 100 kPa, density of water $= 1000\text{ kg/m}^3$, $g = 10\text{ m/s}^2$)",
     "250 kPa", ["150 kPa", "50 kPa", "115 kPa"], "B", r"""
1. Pressure of the water: $15 \times 1000 \times 10 = 150\,000\text{ Pa} = 150\text{ kPa}$
2. Add the atmosphere: $150 + 100 = 250\text{ kPa}$

Option 150 kPa forgets the atmosphere. Option 50 kPa subtracts it. Option 115 kPa adds the depth, 15, to 100.
""", Q(150000 + 100000, "Pa"), [Q(150, "kPa"), Q(50, "kPa"), Q(115, "kPa")])

calc("medium", L, "In a U-tube, a column of oil 25 cm high balances a column of water 20 cm high. What is the **relative density** of the oil?",
     "0.80", ["1.25", "0.45", "5.00"], "C", r"""
The two pressures are equal: $h_o\rho_o g = h_w\rho_w g$

$\text{Relative density} = \dfrac{h_w}{h_o} = \dfrac{20}{25} = 0.80$

The oil column is **taller**, so the oil is less dense than water.

Option 1.25 turns the fraction upside down. Option 0.45 divides the sum of the heights by 100. Option 5.00 subtracts the heights.
""", F(20, 25), [F(5, 4), F(45, 100), F(5)])

calc("medium", A, r"The reading of a mercury barometer is 750 mm. What is the atmospheric pressure? (Density of mercury $= 13\,600\text{ kg/m}^3$, $g = 10\text{ m/s}^2$)",
     "102 kPa", ["10 kPa", "75 kPa", "7.5 kPa"], "D", r"""
$P = h\rho g = 0.750 \times 13\,600 \times 10 = 102\,000\text{ Pa} = 102\text{ kPa}$

Option 10 kPa leaves out $g$. Option 75 kPa just moves the decimal point in the height. Option 7.5 kPa uses the density of water, 1000 kg/m³.
""", Q(102000, "Pa"), [Q(10200, "Pa"), Q(75, "kPa"), Q(7500, "Pa")], rounded=True)

calc("medium", A, "A mercury manometer is joined to a gas supply. The mercury in the **open** arm stands 12 cm higher than in the arm joined to the gas. The atmospheric pressure is 75 cmHg. What is the pressure of the gas, in cmHg?",
     "87", ["63", "12", "900"], "A", r"""
The gas pushes the mercury up in the open arm, so its pressure is **greater** than that of the atmosphere:

$P = 75 + 12 = 87\text{ cmHg}$

Option 63 subtracts 12, which is right when the open arm is **lower**. Option 12 is only the difference between the gas and the atmosphere. Option 900 multiplies the numbers.
""", F(75 + 12), [F(63), F(12), F(900)])

idea("medium", A, "Why does a **siphon** not work in a vacuum?",
     "There is no atmospheric pressure to push the liquid up the tube", ["The liquid has no weight in a vacuum", "The tube cannot bend in a vacuum", "The liquid becomes much denser in a vacuum"], "B", r"""
In a siphon, the **atmosphere** presses on the liquid in the upper vessel and pushes it up over the bend. Without air there is no push.

Option The liquid has no weight in a vacuum is wrong because gravity acts in a vacuum as well. Option The tube cannot bend in a vacuum is wrong because the shape of the tube does not depend on the air. Option The liquid becomes much denser in a vacuum is wrong because liquids are hardly changed by pressure.
""", "applies Book 2, page 360")

idea("medium", A, "The tube of a mercury barometer is **tilted**. What happens to the mercury in it?",
     "Its length along the tube increases, but its vertical height stays the same", ["Its vertical height falls, and its length stays the same", "Both its length and its vertical height stay the same", "All of it runs out of the tube"], "C", r"""
The pressure depends on the **vertical** height. The atmosphere has not changed, so this height stays the same. The mercury must fill a longer part of the sloping tube to reach it.

Option Its vertical height falls, and its length stays the same would mean that the atmospheric pressure had fallen. Option Both its length and its vertical height stay the same is not possible when the tube slopes. Option All of it runs out of the tube is wrong because the atmosphere still holds it up.
""", "applies P = hρg, Book 2, pages 241 and 358")

calc("medium", L, r"A water tank has a flat base 2 m long and 1.5 m wide. The water is 1.2 m deep. What is the force of the water on the base? (Density of water $= 1000\text{ kg/m}^3$, $g = 10\text{ m/s}^2$)",
     "36 kN", ["12 kN", "4 kN", "3.6 kN"], "D", r"""
1. Pressure: $1.2 \times 1000 \times 10 = 12\,000\text{ Pa}$
2. Area: $2 \times 1.5 = 3\text{ m}^2$
3. Force: $12\,000 \times 3 = 36\,000\text{ N} = 36\text{ kN}$

Option 12 kN has the number for the pressure in kPa. Option 4 kN divides the pressure by the area. Option 3.6 kN leaves out $g$.
""", Q(36000, "N"), [Q(12, "kN"), Q(4, "kN"), Q(3.6, "kN")])

calc("medium", L, "The large piston of a hydraulic press has 50 times the area of the small one. The small piston is pushed down 40 cm. How far does the large piston rise?",
     "0.8 cm", ["2000 cm", "40 cm", "1.25 cm"], "A", r"""
The **volume** of liquid that leaves one cylinder enters the other:

$A \times 40 = 50A \times d$

$d = \dfrac{40}{50} = 0.8\text{ cm}$

Option 2000 cm multiplies by 50, but the large piston gains force and loses distance. Option 40 cm takes the distances as equal. Option 1.25 cm divides 50 by 40.
""", Q(.8, "cm"), [Q(2000, "cm"), Q(40, "cm"), Q(1.25, "cm")])

idea("medium", A, "A rubber sucker is pressed on a clean window and stays there. What holds it?",
     "The atmosphere, because there is little air left under the sucker", ["The attraction of glass for rubber by gravity", "The air trapped under the sucker, which pulls it", "The weight of the sucker"], "B", r"""
Pressing the sucker drives out most of the air under it. The pressure inside is then low, and the **atmosphere** outside pushes the sucker on to the glass.

Option The attraction of glass for rubber by gravity is far too small to hold anything. Option The air trapped under the sucker, which pulls it is wrong because air can only **push**. Option The weight of the sucker pulls it down, off the window.
""", "applies Book 2, page 359")

calc("medium", L, r"A woman of weight 600 N rests for a moment on one shoe heel of area $1\text{ cm}^2$. An elephant of weight 50,000 N stands on four feet, each of area $1000\text{ cm}^2$. How many times as large is the pressure of the **heel** as the pressure of the elephant?",
     "48", ["12", "0.012", "83"], "C", r"""
1. Heel: $\dfrac{600}{1} = 600\text{ N/cm}^2$
2. Elephant: $\dfrac{50\,000}{4 \times 1000} = 12.5\text{ N/cm}^2$
3. $\dfrac{600}{12.5} = 48$

Option 12 puts the elephant on only one foot. Option 0.012 compares the **weights**, not the pressures. Option 83 divides the weight of the elephant by the weight of the woman.
""", F(600) / F(50000, 4000), [F(600) / 50, F(600, 50000), F(50000, 600)], rounded=True)

# ======================= HARD =======================
calc("hard", L, r"A tank holds a layer of oil 0.5 m thick on top of 1.5 m of water. What is the pressure due to the liquids at the bottom of the tank? (Density of oil $= 800\text{ kg/m}^3$, density of water $= 1000\text{ kg/m}^3$, $g = 10\text{ m/s}^2$)",
     "19 kPa", ["20 kPa", "15 kPa", "18 kPa"], "D", r"""
Add the pressures of the two layers:

1. Oil: $0.5 \times 800 \times 10 = 4000\text{ Pa}$
2. Water: $1.5 \times 1000 \times 10 = 15\,000\text{ Pa}$
3. Total: $19\,000\text{ Pa} = 19\text{ kPa}$

Option 20 kPa takes all 2 m as water. Option 15 kPa forgets the oil. Option 18 kPa uses the average density, $900\text{ kg/m}^3$, but the layers are not equally thick.
""", Q(19000, "Pa"), [Q(20, "kPa"), Q(15, "kPa"), Q(18, "kPa")])

calc("hard", L, r"The pistons of a hydraulic press have areas of $4\text{ cm}^2$ and $120\text{ cm}^2$. The press is **80% efficient**. What load does an effort of 50 N raise?",
     "1200 N", ["1500 N", "1875 N", "40 N"], "A", r"""
1. Velocity ratio: $\dfrac{120}{4} = 30$
2. Load without friction: $30 \times 50 = 1500\text{ N}$
3. With 80% efficiency: $0.80 \times 1500 = 1200\text{ N}$

Option 1500 N forgets the efficiency. Option 1875 N divides by 0.80, but friction makes the load **smaller**. Option 40 N takes 80% of the effort and forgets the areas.
""", Q(1200, "N"), [Q(1500, "N"), Q(1875, "N"), Q(40, "N")])

calc("hard", A, r"A barometer reads 760 mm at the foot of a hill and 640 mm at the top. How high is the hill? (Density of mercury $= 13\,600\text{ kg/m}^3$, average density of the air $= 1.2\text{ kg/m}^3$)",
     "1360 m", ["136 m", "7253 m", "8613 m"], "B", r"""
The **difference** in pressure is due to the air between the foot and the top:

$h \times 1.2 \times g = 0.120 \times 13\,600 \times g$

$h = \dfrac{0.120 \times 13\,600}{1.2} = 1360\text{ m}$

Option 136 m makes a mistake in changing 120 mm to metres. Option 7253 m uses the reading at the top, 640 mm. Option 8613 m uses the reading at the foot, 760 mm.
""", Q(.12 * 13600 / 1.2, "m"), [Q(136, "m"), Q(.64 * 13600 / 1.2, "m"), Q(.76 * 13600 / 1.2, "m")], rounded=True)

calc("hard", L, r"A submarine is 40 m below the surface of the sea. The air inside is at atmospheric pressure. What is the **resultant** force on a hatch of area $0.5\text{ m}^2$? (Density of sea water $= 1030\text{ kg/m}^3$, $g = 10\text{ m/s}^2$, atmospheric pressure = 100 kPa)",
     "206 kN", ["256 kN", "156 kN", "824 kN"], "C", r"""
The atmosphere presses on the sea and also acts inside the submarine, so the two effects **cancel**. Only the water counts:

1. $P = 40 \times 1030 \times 10 = 412\,000\text{ Pa}$
2. $F = 412\,000 \times 0.5 = 206\,000\text{ N} = 206\text{ kN}$

Option 256 kN adds the atmosphere outside but forgets the air inside. Option 156 kN subtracts the air inside but forgets the atmosphere outside. Option 824 kN divides the pressure by the area.
""", Q(206000, "N"), [Q(512000 * .5, "N"), Q(312000 * .5, "N"), Q(824000, "N")])

calc("hard", L, "The pistons of a hydraulic lift have **diameters** of 2 cm and 16 cm. What effort raises a load of 6400 N? Ignore friction.",
     "100 N", ["800 N", "400 N", "3200 N"], "D", r"""
The areas are in the ratio of the **squares** of the diameters:

$\dfrac{A_2}{A_1} = \left(\dfrac{16}{2}\right)^2 = 64$

$\text{Effort} = \dfrac{6400}{64} = 100\text{ N}$

Option 800 N uses the ratio of the diameters, 8, and forgets to square it. Option 400 N divides by 16. Option 3200 N divides by 2.
""", Q(100, "N"), [Q(800, "N"), Q(400, "N"), Q(3200, "N")])

calc("hard", L, "A U-tube with arms of equal area holds some mercury. Water is poured into one arm until the water column is 27.2 cm long. How far does the mercury **rise** in the other arm? (Relative density of mercury = 13.6)",
     "1.0 cm", ["2.0 cm", "13.6 cm", "27.2 cm"], "A", r"""
1. The difference in the mercury levels balances the water: $h \times 13.6 = 27.2 \times 1$, so $h = 2.0\text{ cm}$
2. The mercury goes down in one arm as much as it goes up in the other, so it rises by **half** of this: $1.0\text{ cm}$

Option 2.0 cm is the **difference** between the two levels. Option 13.6 cm takes half of the water column. Option 27.2 cm takes the mercury as rising as much as the water column.
""", Q(1, "cm"), [Q(2, "cm"), Q(13.6, "cm"), Q(27.2, "cm")])

idea("hard", A, "A tin of liquid milk has only **one** small hole in its lid. The milk comes out slowly and then stops. It flows well after a second hole is made. Why?",
     "Air enters by the second hole, so the pressure inside does not fall", ["The second hole makes the milk less dense", "The second hole lets the air inside escape and makes a vacuum", "The second hole raises the atmospheric pressure outside"], "B", r"""
When some milk leaves, the air inside fills a larger space and its pressure **falls**. The atmosphere outside then holds the milk in. The second hole lets air in, so the pressure inside stays equal to that of the atmosphere and the milk flows by its weight.

Option The second hole makes the milk less dense is wrong because a hole does not change the milk. Option The second hole lets the air inside escape and makes a vacuum is wrong because a low pressure inside is what **stops** the milk. Option The second hole raises the atmospheric pressure outside is wrong because a small hole cannot change the atmosphere.
""", "applies Book 2, pages 359-360")

paper.write(sys.argv[1])
