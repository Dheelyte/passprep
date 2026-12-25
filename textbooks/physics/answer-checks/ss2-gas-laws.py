r"""SS2 Gas laws questions (New School Physics, Book 2, Chapter 10, pages 240-253).

Original questions that follow the chapter. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss2-gas-laws.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q  # also puts mcq.py on the path
from mcq import Ratio

paper = Paper("Heat Energy")
calc, idea = paper.calc, paper.idea
G = "Gas laws"

# ======================= EASY =======================
calc("easy", G, r"A gas has a volume of $400\text{ cm}^3$ at a pressure of 100 kPa. The pressure is raised to 160 kPa, and the temperature does not change. What is the new volume?",
     r"$250\text{ cm}^3$", [r"$640\text{ cm}^3$", r"$340\text{ cm}^3$", r"$400\text{ cm}^3$"], "A", r"""
Boyle's law: $P_1V_1 = P_2V_2$

$V_2 = \dfrac{100 \times 400}{160} = 250\text{ cm}^3$

Option $640\text{ cm}^3$ turns the fraction upside down, but a higher pressure makes the volume **smaller**. Option $340\text{ cm}^3$ subtracts the rise of 60 from the volume. Option $400\text{ cm}^3$ forgets that the volume changes when the pressure changes.
""", Q(250, "cm^3"), [Q(640, "cm^3"), Q(340, "cm^3"), Q(400, "cm^3")])

idea("easy", G, "Which quantity must stay **constant** for Boyle's law to be used on a fixed mass of gas?",
     "Temperature", ["Pressure", "Volume", "Density"], "B", r"""
Boyle's law says that the pressure of a fixed mass of gas is inversely proportional to its volume at constant **temperature**.

Option Pressure is constant in Charles' law. Option Volume is constant in the pressure law. Option Density changes when the gas is squeezed, because the same mass fills a smaller volume.
""", "Book 2, page 243")

idea("easy", G, "Before the gas laws are used, how must every temperature be written?",
     "In kelvin", ["In degrees Celsius", "In degrees Fahrenheit", "In any unit, if both are the same"], "C", r"""
The volume and the pressure of a gas are proportional to the **absolute** temperature, which starts from absolute zero. So change every Celsius temperature to **kelvin** by adding 273.

Option In degrees Celsius gives wrong ratios, because $0^\circ\text{C}$ is not the true zero. Option In degrees Fahrenheit has the same fault. Option In any unit, if both are the same is wrong for the same reason, although any unit may be used for pressure or for volume.
""", "Book 2, page 247")

calc("easy", G, r"A gas has a volume of $300\text{ cm}^3$ at 300 K. What is its volume at 400 K, if the pressure does not change?",
     r"$400\text{ cm}^3$", [r"$225\text{ cm}^3$", r"$300\text{ cm}^3$", r"$500\text{ cm}^3$"], "D", r"""
Charles' law: $\dfrac{V_1}{T_1} = \dfrac{V_2}{T_2}$

$V_2 = \dfrac{300 \times 400}{300} = 400\text{ cm}^3$

Option $225\text{ cm}^3$ turns the fraction upside down, but a gas **expands** when it is heated. Option $300\text{ cm}^3$ is the first volume. Option $500\text{ cm}^3$ adds the rise in temperature twice.
""", Q(400, "cm^3"), [Q(225, "cm^3"), Q(300, "cm^3"), Q(500, "cm^3")])

idea("easy", G, "How does the kinetic theory explain the **pressure** of a gas on the walls of its container?",
     "Its molecules keep hitting the walls", ["Its molecules rest on the walls", "Its molecules attract the walls", "Its molecules expand against the walls"], "A", r"""
The molecules move about very fast. Each time one **hits a wall** and bounces back, its momentum changes, so it pushes on the wall. Millions of these hits every second make a steady pressure.

Option Its molecules rest on the walls is wrong because the molecules are always moving. Option Its molecules attract the walls would pull the walls inwards. Option Its molecules expand against the walls is wrong because the molecules themselves do not get bigger.
""", "Book 2, page 250")

idea("easy", G, "What are the values of **standard temperature and pressure** (s.t.p.)?",
     "273 K and 760 mmHg", ["298 K and 760 mmHg", "0 K and 760 mmHg", "273 K and 76 mmHg"], "B", r"""
Standard temperature is $0^\circ\text{C}$, or **273 K**. Standard pressure is **760 mmHg**, or 76 **cm**Hg.

Option 298 K and 760 mmHg uses $25^\circ\text{C}$, which is close to room temperature. Option 0 K and 760 mmHg mixes up $0^\circ\text{C}$ with absolute zero. Option 273 K and 76 mmHg mixes up mm and cm.
""", "Book 2, page 250")

idea("easy", G, "A sealed metal can of air is heated. Why does the pressure of the air inside rise?",
     "The molecules move faster and hit the walls harder and more often", ["The number of molecules increases", "The molecules become larger", "The molecules stick to the walls"], "C", r"""
Heating gives the molecules more kinetic energy. They hit the walls **harder and more often**, so the pressure rises.

Option The number of molecules increases is wrong because the can is sealed. Option The molecules become larger is wrong because the size of a molecule does not change. Option The molecules stick to the walls would make the pressure **fall**.
""", "Book 2, page 251")

calc("easy", G, "The pressure of a fixed mass of gas is 90 kPa at 270 K. The volume does not change. What is the pressure at 360 K?",
     "120 kPa", ["67.5 kPa", "180 kPa", "90 kPa"], "D", r"""
Pressure law: $\dfrac{P_1}{T_1} = \dfrac{P_2}{T_2}$

$P_2 = \dfrac{90 \times 360}{270} = 120\text{ kPa}$

Option 67.5 kPa turns the fraction upside down, but heating **raises** the pressure. Option 180 kPa adds the rise in temperature, 90, to the pressure. Option 90 kPa is the first pressure.
""", Q(120, "kPa"), [Q(67.5, "kPa"), Q(180, "kPa"), Q(90, "kPa")])

# ======================= MEDIUM =======================
calc("medium", G, r"A balloon holds 6 litres of air at $27^\circ\text{C}$. At what temperature is its volume 7 litres, if the pressure stays the same?",
     r"$77^\circ\text{C}$", [r"$31.5^\circ\text{C}$", r"$350^\circ\text{C}$", r"$28^\circ\text{C}$"], "A", r"""
1. $T_1 = 27 + 273 = 300\text{ K}$
2. $T_2 = \dfrac{V_2T_1}{V_1} = \dfrac{7 \times 300}{6} = 350\text{ K}$
3. $350 - 273 = 77^\circ\text{C}$

Option $31.5^\circ\text{C}$ uses the Celsius temperature in the formula. Option $350^\circ\text{C}$ forgets to change kelvin back to Celsius. Option $28^\circ\text{C}$ adds the extra 1 litre to the temperature.
""", Q(F(7 * 300, 6) - 273, "°C"), [Q(F(7 * 27, 6), "°C"), Q(350, "°C"), Q(28, "°C")])

calc("medium", G, r"A gas has a volume of $600\text{ cm}^3$ at $27^\circ\text{C}$ and 100 kPa. What is its volume at $127^\circ\text{C}$ and 200 kPa?",
     r"$400\text{ cm}^3$", [r"$1600\text{ cm}^3$", r"$1411\text{ cm}^3$", r"$225\text{ cm}^3$"], "B", r"""
General gas law: $\dfrac{P_1V_1}{T_1} = \dfrac{P_2V_2}{T_2}$, with $T_1 = 300\text{ K}$ and $T_2 = 400\text{ K}$

$V_2 = \dfrac{100 \times 600 \times 400}{300 \times 200} = 400\text{ cm}^3$

Option $1600\text{ cm}^3$ turns the pressures the wrong way round. Option $1411\text{ cm}^3$ uses the Celsius temperatures. Option $225\text{ cm}^3$ turns the temperatures the wrong way round.
""", Q(400, "cm^3"), [Q(1600, "cm^3"), Q(100 * 600 * 127 / (27 * 200), "cm^3"), Q(225, "cm^3")], rounded=True)

idea("medium", G, "Which graph for a fixed mass of gas at constant temperature is a **straight line through the origin**?",
     r"$P$ against $\dfrac{1}{V}$", [r"$P$ against $V$", r"$PV$ against $P$", r"$P$ against $V^2$"], "C", r"""
Boyle's law gives $P = k \times \dfrac{1}{V}$. So $P$ is directly proportional to $\dfrac{1}{V}$, and this graph is a straight line through the origin.

Option $P$ against $V$ is a **curve** that never touches the axes. Option $PV$ against $P$ is a straight line, but it is **level**, because $PV$ is constant. Option $P$ against $V^2$ is also a curve that falls.
""", "Book 2, page 244")

calc("medium", G, r"A bubble of gas has a volume of $2\text{ cm}^3$ at the bottom of a lake 20 m deep. What is its volume just below the surface? The temperature is the same everywhere. (The atmosphere presses as hard as 10 m of water.)",
     r"$6\text{ cm}^3$", [r"$4\text{ cm}^3$", r"$0.67\text{ cm}^3$", r"$40\text{ cm}^3$"], "D", r"""
1. Pressure at the bottom: $20 + 10 = 30\text{ m}$ of water
2. Pressure at the surface: $10\text{ m}$ of water
3. Boyle's law: $30 \times 2 = 10 \times V$, so $V = 6\text{ cm}^3$

Option $4\text{ cm}^3$ forgets the pressure of the atmosphere at the bottom. Option $0.67\text{ cm}^3$ turns the fraction upside down, but the bubble **grows** as it rises. Option $40\text{ cm}^3$ multiplies the volume by the depth.
""", Q(6, "cm^3"), [Q(4, "cm^3"), Q(F(2, 3), "cm^3"), Q(40, "cm^3")], rounded=True)

calc("medium", G, r"The air in a car tyre is at an absolute pressure of 300 kPa at $27^\circ\text{C}$. After a long drive, the air is at $57^\circ\text{C}$. What is the absolute pressure now? The volume of the tyre does not change.",
     "330 kPa", ["633 kPa", "273 kPa", "357 kPa"], "A", r"""
$T_1 = 300\text{ K}$ and $T_2 = 330\text{ K}$

$P_2 = \dfrac{300 \times 330}{300} = 330\text{ kPa}$

Option 633 kPa uses the Celsius temperatures. Option 273 kPa turns the fraction upside down, but the pressure must rise. Option 357 kPa adds 57 to the pressure.
""", Q(330, "kPa"), [Q(300 * 57 / 27, "kPa"), Q(300 * 300 / 330, "kPa"), Q(357, "kPa")], rounded=True)

calc("medium", G, r"A gas is at $27^\circ\text{C}$. To what temperature must it be heated at constant pressure to **double** its volume?",
     r"$327^\circ\text{C}$", [r"$54^\circ\text{C}$", r"$600^\circ\text{C}$", r"$300^\circ\text{C}$"], "B", r"""
At constant pressure, twice the volume needs twice the **absolute** temperature:

$T_2 = 2 \times (27 + 273) = 600\text{ K}$

$600 - 273 = 327^\circ\text{C}$

Option $54^\circ\text{C}$ doubles the Celsius temperature. Option $600^\circ\text{C}$ forgets to change kelvin back to Celsius. Option $300^\circ\text{C}$ is the **rise** in temperature.
""", Q(327, "°C"), [Q(54, "°C"), Q(600, "°C"), Q(300, "°C")])

idea("medium", G, "Air is trapped in a syringe and squeezed slowly at a constant temperature. Why does its pressure rise, by the kinetic theory?",
     "The molecules hit the walls more often", ["The molecules move faster", "The molecules become heavier", "Each molecule hits the walls harder"], "C", r"""
In a smaller space, the molecules have a shorter way to travel between the walls, so they hit the walls **more often**.

Option The molecules move faster is wrong because the speed depends on the temperature, which does not change. Option The molecules become heavier is wrong because their mass is fixed. Option Each molecule hits the walls harder would also need a higher speed.
""", "Book 2, pages 250-251")

calc("medium", G, r"A gas has a volume of $152\text{ cm}^3$ at $0^\circ\text{C}$ and 700 mmHg. What is its volume at s.t.p.?",
     r"$140\text{ cm}^3$", [r"$165\text{ cm}^3$", r"$152\text{ cm}^3$", r"$92\text{ cm}^3$"], "D", r"""
The gas is already at $0^\circ\text{C}$, so only the pressure changes, to 760 mmHg:

$V = \dfrac{700 \times 152}{760} = 140\text{ cm}^3$

Option $165\text{ cm}^3$ turns the fraction upside down. Option $152\text{ cm}^3$ forgets that the pressure must change. Option $92\text{ cm}^3$ subtracts the rise of 60 mmHg from the volume.
""", Q(140, "cm^3"), [Q(152 * 76 / 70, "cm^3"), Q(152, "cm^3"), Q(92, "cm^3")], rounded=True)

calc("medium", G, r"The volume of a fixed mass of gas is $546\text{ cm}^3$ at $0^\circ\text{C}$. By how much does the volume increase for **each** rise of $1^\circ\text{C}$ at constant pressure?",
     r"$2\text{ cm}^3$", [r"$1\text{ cm}^3$", r"$5.46\text{ cm}^3$", r"$273\text{ cm}^3$"], "A", r"""
At constant pressure, a gas expands by $\dfrac{1}{273}$ of its volume at $0^\circ\text{C}$ for each degree:

$\dfrac{546}{273} = 2\text{ cm}^3$

Option $1\text{ cm}^3$ forgets the size of the volume. Option $5.46\text{ cm}^3$ divides by 100. Option $273\text{ cm}^3$ halves the volume.
""", Q(F(546, 273), "cm^3"), [Q(1, "cm^3"), Q(5.46, "cm^3"), Q(273, "cm^3")])

idea("medium", G, "Real gases follow the gas laws closely only in some conditions. When does a real gas behave **most like** an ideal gas?",
     "At low pressure and high temperature", ["At high pressure and low temperature", "When it is about to turn into a liquid", "At any pressure, if it is cold enough"], "B", r"""
At **low pressure** the molecules are far apart, so their own size does not matter. At **high temperature** they move so fast that the attraction between them hardly matters.

Option At high pressure and low temperature is the worst case, because the molecules are close together and slow. Option When it is about to turn into a liquid is wrong because the attraction is then strong. Option At any pressure, if it is cold enough is wrong because cooling makes the gas closer to a liquid.
""", "Book 2, page 250")

calc("medium", G, "A thread of mercury 10 cm long traps a column of dry air in a narrow tube that is closed at one end. With the tube **horizontal**, the air column is 34.4 cm long. How long is it when the tube stands upright with its **open end at the top**? (Atmospheric pressure = 76 cmHg)",
     "30.4 cm", ["39.6 cm", "34.4 cm", "24.4 cm"], "C", r"""
- Horizontal: the pressure of the air is 76 cmHg.
- Upright, open end at the top: the mercury also presses down, so the pressure is $76 + 10 = 86\text{ cmHg}$.

Boyle's law: $76 \times 34.4 = 86 \times l$, so $l = 30.4\text{ cm}$

Option 39.6 cm uses $76 - 10$, which is right when the open end points **down**. Option 34.4 cm forgets the weight of the mercury. Option 24.4 cm subtracts 10 cm from the length.
""", Q(76 * 34.4 / 86, "cm"), [Q(76 * 34.4 / 66, "cm"), Q(34.4, "cm"), Q(24.4, "cm")], rounded=True)

# ======================= HARD =======================
calc("hard", G, r"The gas in a cylinder is at 8 atmospheres and has a volume of 15 litres. How many balloons of volume 5 litres can be filled at 1 atmosphere from it? The temperature is constant, and the cylinder stops filling balloons when its own pressure is 1 atmosphere.",
     "21", ["24", "3", "8"], "D", r"""
1. Volume of all the gas at 1 atmosphere: $\dfrac{8 \times 15}{1} = 120\text{ litres}$
2. 15 litres of this stays in the cylinder: $120 - 15 = 105\text{ litres}$
3. Number of balloons: $\dfrac{105}{5} = 21$

Option 24 forgets the 15 litres left in the cylinder. Option 3 divides 15 litres by 5 litres and ignores the pressure. Option 8 is the number of atmospheres.
""", F(120 - 15, 5), [F(24), F(3), F(8)])

calc("hard", G, r"A tyre gauge reads 200 kPa **above** atmospheric pressure when the air in the tyre is at $17^\circ\text{C}$. What does it read at $46^\circ\text{C}$? The volume does not change. (Atmospheric pressure = 100 kPa)",
     "230 kPa", ["220 kPa", "330 kPa", "541 kPa"], "A", r"""
The gas law needs the **absolute** pressure:

1. $P_1 = 200 + 100 = 300\text{ kPa}$, $T_1 = 290\text{ K}$, $T_2 = 319\text{ K}$
2. $P_2 = \dfrac{300 \times 319}{290} = 330\text{ kPa}$
3. Gauge reading: $330 - 100 = 230\text{ kPa}$

Option 220 kPa uses the gauge pressure, 200 kPa, in the gas law. Option 330 kPa is the absolute pressure, not the gauge reading. Option 541 kPa uses the Celsius temperatures.
""", Q(300 * F(319, 290) - 100, "kPa"), [Q(220, "kPa"), Q(330, "kPa"), Q(200 * 46 / 17, "kPa")], rounded=True)

calc("hard", G, r"The density of a gas is $1.2\text{ kg/m}^3$ at $27^\circ\text{C}$ and 100 kPa. What is its density at $87^\circ\text{C}$ and 150 kPa?",
     r"$1.5\text{ kg/m}^3$", [r"$2.2\text{ kg/m}^3$", r"$1.0\text{ kg/m}^3$", r"$1.8\text{ kg/m}^3$"], "B", r"""
For a fixed mass, density is $\dfrac{m}{V}$, so $\dfrac{P}{\rho T}$ is constant:

$\rho_2 = \rho_1 \times \dfrac{P_2}{P_1} \times \dfrac{T_1}{T_2} = 1.2 \times \dfrac{150}{100} \times \dfrac{300}{360} = 1.5\text{ kg/m}^3$

Option $2.2\text{ kg/m}^3$ turns the temperatures the wrong way round. Heating makes a gas **less** dense. Option $1.0\text{ kg/m}^3$ forgets the change in pressure. Option $1.8\text{ kg/m}^3$ forgets the change in temperature.
""", Q(1.5, "kg/m^3"), [Q(1.2 * 1.5 * 1.2, "kg/m^3"), Q(1, "kg/m^3"), Q(1.8, "kg/m^3")], rounded=True)

calc("hard", G, "A vessel of volume 2 litres holds a gas at 300 kPa. It is joined by a thin tube to an **empty** vessel of volume 4 litres, and the tap between them is opened. The temperature does not change. What is the final pressure?",
     "100 kPa", ["150 kPa", "600 kPa", "200 kPa"], "C", r"""
The gas spreads through both vessels, $2 + 4 = 6\text{ litres}$:

$300 \times 2 = P \times 6$

$P = 100\text{ kPa}$

Option 150 kPa uses only the 4 litres of the empty vessel, but gas also stays in the first one. Option 600 kPa turns the volumes the wrong way round. Option 200 kPa takes $\dfrac{4}{6}$ of the pressure instead of $\dfrac{2}{6}$.
""", Q(100, "kPa"), [Q(150, "kPa"), Q(600, "kPa"), Q(200, "kPa")])

calc("hard", G, r"An open flask holds air at $27^\circ\text{C}$. It is heated to $127^\circ\text{C}$ at constant pressure, so that some air escapes. What fraction of the air **escapes**? Ignore the expansion of the flask.",
     r"$\dfrac{1}{4}$", [r"$\dfrac{3}{4}$", r"$\dfrac{1}{3}$", r"$\dfrac{100}{127}$"], "D", r"""
At $400\text{ K}$, the first air would fill $\dfrac{400}{300} = \dfrac{4}{3}$ of the flask. Only 1 flask of this stays inside:

$\text{Fraction left} = \dfrac{1}{4/3} = \dfrac{3}{4}$, so $\dfrac{1}{4}$ escapes

Option $\dfrac{3}{4}$ is the fraction that **stays** in the flask. Option $\dfrac{1}{3}$ is the increase in volume compared with the first volume. Option $\dfrac{100}{127}$ uses the Celsius temperatures.
""", 1 - F(300, 400), [F(3, 4), F(1, 3), F(100, 127)])

calc("hard", G, r"A bubble of gas rises from the bottom of a lake, where the temperature is $7^\circ\text{C}$ and the pressure is 3 atmospheres, to the surface, where the temperature is $27^\circ\text{C}$ and the pressure is 1 atmosphere. Its volume at the bottom is $1.4\text{ cm}^3$. What is its volume at the surface?",
     r"$4.5\text{ cm}^3$", [r"$4.2\text{ cm}^3$", r"$3.9\text{ cm}^3$", r"$16.2\text{ cm}^3$"], "A", r"""
$V_2 = \dfrac{P_1V_1T_2}{P_2T_1} = \dfrac{3 \times 1.4 \times 300}{1 \times 280} = 4.5\text{ cm}^3$

Option $4.2\text{ cm}^3$ forgets the change in temperature. Option $3.9\text{ cm}^3$ turns the temperatures the wrong way round. Option $16.2\text{ cm}^3$ uses the Celsius temperatures.
""", Q(3 * 1.4 * 300 / 280, "cm^3"), [Q(4.2, "cm^3"), Q(4.2 * 280 / 300, "cm^3"), Q(4.2 * 27 / 7, "cm^3")], rounded=True)

calc("hard", G, r"A vertical cylinder is closed by a piston of area $0.01\text{ m}^2$ and mass 20 kg, which can move freely. The atmosphere presses on the piston at 100 kPa. A load of 40 kg is then put on the piston. The gas column was 28 cm high at first. How high is it now, at the same temperature? (Take $g = 10\text{ m/s}^2$)",
     "21 cm", ["24 cm", "20 cm", "14 cm"], "B", r"""
1. Pressure at first: $100\,000 + \dfrac{200}{0.01} = 120\,000\text{ Pa} = 120\text{ kPa}$
2. Pressure with the load: $100\,000 + \dfrac{600}{0.01} = 160\,000\text{ Pa} = 160\text{ kPa}$
3. Boyle's law: $120 \times 28 = 160 \times h$, so $h = 21\text{ cm}$

Option 24 cm uses $\dfrac{120}{140}$, which forgets the weight of the piston after the load is added. Option 20 cm forgets the weight of the piston before **and** after: $\dfrac{100}{140}$. Option 14 cm halves the height.
""", Q(28 * F(120, 160), "cm"), [Q(28 * F(120, 140), "cm"), Q(28 * F(100, 140), "cm"), Q(14, "cm")])

paper.write(sys.argv[1])
