r"""SS3 Electrolysis and gases questions (New School Physics, Book 3, Chapter 5, pages 410-422).

Original questions that follow the chapter. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss3-electrolysis-and-gases.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q  # also puts mcq.py on the path
from mcq import Ratio

paper = Paper("Current Electricity")
calc, idea = paper.calc, paper.idea
E, G, T = "Electrolysis", "Conduction through gases", "Atomic and Nuclear Physics / Thermionic emission and X-rays"

# ======================= EASY =======================
idea("easy", E, "What carries the electric current through a salt solution?",
     "Positive and negative ions", ["Free electrons only", "Neutral molecules", "Protons only"], "A", r"""
In a solution, salt splits into positive and negative **ions**. The positive ions move to the cathode, and the negative ions move to the anode.

Option Free electrons only is true of a metal wire. Option Neutral molecules have no charge, so they can't carry a current. Option Protons only is wrong because protons stay inside the nuclei of the ions.
""", "Book 3, page 410")

idea("easy", E, "Which of these is an **electrolyte**?",
     "Common salt solution", ["Paraffin", "Sugar solution", "Mercury"], "B", r"""
An electrolyte is a liquid that conducts and is **broken up** by the current. Salt solution contains ions, so it does both.

Option Paraffin has no ions and does not conduct. Option Sugar solution has whole sugar molecules, not ions, so it does not conduct. Option Mercury conducts very well, but it is a metal. The current does not break it up.
""", "Book 3, pages 410 and 421-422")

calc("easy", E, r"A current of 2 A flows through a copper voltameter for 500 s. What mass of copper is deposited? (Electrochemical equivalent of copper $= 3.3 \times 10^{-4}\text{ g/C}$)",
     "0.330 g", ["0.165 g", "0.001 g", "0.660 g"], "C", r"""
$m = ZIt = 3.3 \times 10^{-4} \times 2 \times 500 = 0.330\text{ g}$

Option 0.165 g leaves out the current. Option 0.001 g leaves out the time. Option 0.660 g multiplies by the current twice.
""", Q(.33, "g"), [Q(.165, "g"), Q(6.6e-4, "g"), Q(.66, "g")], rounded=True)

idea("easy", E, "A steel spoon is to be plated with silver. How must the **spoon** be connected?",
     "As the cathode", ["As the anode", "To both terminals", "To neither terminal"], "D", r"""
Silver ions are positive, so they move to the negative electrode, the **cathode**, and settle on it. So the spoon must be the cathode, and the anode is a rod of pure silver.

Option As the anode is wrong because the anode loses metal to the solution. Option To both terminals would be a short circuit. Option To neither terminal would give no current through the spoon.
""", "Book 3, page 412")

idea("easy", G, "In which conditions does a gas in a glass tube conduct electricity **best**?",
     "Low pressure and high voltage", ["High pressure and low voltage", "High pressure and high voltage", "Low pressure and low voltage"], "A", r"""
At **low pressure**, charged particles can travel far between collisions. A **high voltage** gives them enough energy to break other atoms into ions.

Option High pressure and low voltage is the worst case for conduction. Option High pressure and high voltage is less good because the particles are stopped too often. Option Low pressure and low voltage does not give the particles enough energy.
""", "Book 3, page 416")

idea("easy", G, "What are **cathode rays**?",
     "Streams of fast electrons", ["Streams of fast protons", "Invisible light waves", "Streams of neutral atoms"], "B", r"""
Cathode rays come from the negative electrode and carry negative charge. They are **fast electrons**.

Option Streams of fast protons is wrong because protons are positive and would go to the cathode. Option Invisible light waves is wrong because light is not bent by a magnet, but cathode rays are. Option Streams of neutral atoms is wrong because neutral atoms are not bent by electric or magnetic fields.
""", "Book 3, page 416")

idea("easy", T, "What is the work of the hot filament in a **cathode-ray tube**?",
     "To heat the cathode so that it gives out electrons", ["To light up the screen from behind", "To melt the glass at the end of the tube", "To pull the electrons to the screen"], "C", r"""
A hot metal gives out **electrons**. This is thermionic emission. The filament supplies the heat.

Option To light up the screen from behind is wrong because the screen glows where the electrons hit it. Option To melt the glass at the end of the tube would destroy the tube. Option To pull the electrons to the screen is the work of the positive anode.
""", "Book 3, pages 417-420")

idea("easy", G, "Advertising signs filled with different gases glow with different colours. What does the colour mainly depend on?",
     "The kind of gas in the tube", ["The length of the tube", "The thickness of the wires", "The time of day"], "D", r"""
Each **gas** gives out light of its own colours when a current passes through it. Neon, for example, gives orange-red.

Option The length of the tube changes the voltage needed, not the colour. Option The thickness of the wires has no effect on the light of the gas. Option The time of day only changes how bright the sign looks.
""", "Book 3, page 417")

# ======================= MEDIUM =======================
calc("medium", E, r"In 15 minutes, 2.016 g of silver is deposited in a silver voltameter. What is the current? (Electrochemical equivalent of silver $= 1.12 \times 10^{-3}\text{ g/C}$)",
     "2.0 A", ["120.0 A", "0.5 A", "1800.0 A"], "A", r"""
$t = 15 \times 60 = 900\text{ s}$

$I = \dfrac{m}{Zt} = \dfrac{2.016}{1.12 \times 10^{-3} \times 900} = 2.0\text{ A}$

Option 120.0 A leaves the time in minutes. Option 0.5 A turns the fraction upside down. Option 1800.0 A is the **charge** in coulombs, not yet divided by the time.
""", Q(2, "A"), [Q(120, "A"), Q(.5, "A"), Q(1800, "A")])

calc("medium", E, "A copper voltameter and a silver voltameter are in series. When 3.2 g of copper is deposited, how much silver is deposited? (Chemical equivalents: copper 32, silver 108)",
     "10.8 g", ["0.9 g", "3.2 g", "5.4 g"], "B", r"""
The same charge passes through both. By Faraday's second law, the masses are in the ratio of the **chemical equivalents**:

$m = 3.2 \times \dfrac{108}{32} = 10.8\text{ g}$

Option 0.9 g turns the ratio upside down. Option 3.2 g takes the masses as equal. Option 5.4 g halves the answer because a copper ion has two charges, but the chemical equivalent of 32 already allows for this.
""", Q(10.8, "g"), [Q(3.2 * 32 / 108, "g"), Q(3.2, "g"), Q(5.4, "g")], rounded=True)

idea("medium", E, "Copper sulphate solution is electrolysed with **copper** electrodes. The blue colour of the solution does not fade. Why?",
     "The anode dissolves as fast as copper is deposited on the cathode", ["No copper leaves the solution", "The water turns into copper sulphate", "The current does not pass through the solution"], "C", r"""
For every copper ion that settles on the cathode, one copper atom **leaves the anode** and goes into the solution. So the number of copper ions stays the same.

Option No copper leaves the solution is wrong because the cathode gains copper. Option The water turns into copper sulphate is wrong because water contains no copper. Option The current does not pass through the solution is wrong because then nothing would happen at the electrodes.
""", "Book 3, page 412")

calc("medium", E, r"Water with a little acid is electrolysed with platinum electrodes. $40\text{ cm}^3$ of gas collects above the **cathode**. How much gas collects above the anode?",
     r"$20\text{ cm}^3$", [r"$80\text{ cm}^3$", r"$40\text{ cm}^3$", r"$10\text{ cm}^3$"], "D", r"""
Hydrogen collects at the cathode and oxygen at the anode. Water has two hydrogen atoms for each oxygen atom, so the volume of oxygen is **half** the volume of hydrogen:

$\dfrac{40}{2} = 20\text{ cm}^3$

Option $80\text{ cm}^3$ takes the ratio the wrong way round. Option $40\text{ cm}^3$ takes the volumes as equal. Option $10\text{ cm}^3$ divides by 4.
""", Q(20, "cm^3"), [Q(80, "cm^3"), Q(40, "cm^3"), Q(10, "cm^3")])

idea("medium", G, "Cathode rays pass between two charged metal plates and bend towards the **positive** plate. What does this show?",
     "They carry negative charge", ["They carry positive charge", "They have no mass", "They are a kind of light"], "A", r"""
Unlike charges attract. The rays bend towards the positive plate, so they are **negatively charged**.

Option They carry positive charge would make them bend towards the negative plate. Option They have no mass is wrong because they can turn a small paddle wheel, which shows that they have momentum. Option They are a kind of light is wrong because light is not bent by charged plates.
""", "Book 3, page 416")

idea("medium", G, "In a **fluorescent lamp**, where does most of the visible light come from?",
     "The coating inside the tube, when ultraviolet rays strike it", ["The white-hot glass of the tube", "The red-hot wires at the ends", "A flame of burning mercury"], "B", r"""
The current makes the mercury vapour give out **ultraviolet** rays. The coating inside the glass absorbs them and gives out visible light.

Option The white-hot glass of the tube is wrong because the glass stays only warm. Option The red-hot wires at the ends give very little light. They only supply electrons. Option A flame of burning mercury is wrong because nothing burns in the tube. There is no oxygen in it.
""", "Book 3, page 417")

idea("medium", T, "When does a current flow through a **diode valve** with a hot cathode?",
     "When the anode is positive", ["When the anode is negative", "When the anode is not connected", "At all times"], "C", r"""
The hot cathode gives out electrons, which are negative. A **positive anode** attracts them, so a current flows.

Option When the anode is negative is wrong because the anode then pushes the electrons back. Option When the anode is not connected is wrong because there is no complete circuit. Option At all times is wrong because the diode lets current flow in one direction only. This is why it is used as a rectifier.
""", "Book 3, page 418")

idea("medium", T, "What do the **Y-plates** of a cathode-ray oscilloscope do?",
     "They move the spot up and down", ["They move the spot from side to side", "They heat the cathode", "They make the spot brighter"], "D", r"""
A voltage across the Y-plates bends the electron beam **vertically**, so the spot moves up or down.

Option They move the spot from side to side is the work of the X-plates. Option They heat the cathode is the work of the filament. Option They make the spot brighter is done by the grid, which controls how many electrons pass.
""", "Book 3, page 420")

calc("medium", E, "A current of 1.5 A deposits 1.2 g of a metal in 40 minutes. What mass does a current of 2.0 A deposit in 60 minutes?",
     "2.4 g", ["1.6 g", "1.8 g", "0.6 g"], "A", r"""
$m \propto It$:

$m = 1.2 \times \dfrac{2.0 \times 60}{1.5 \times 40} = 1.2 \times 2 = 2.4\text{ g}$

Option 1.6 g allows only for the larger current. Option 1.8 g allows only for the longer time. Option 0.6 g turns the ratio upside down.
""", Q(2.4, "g"), [Q(1.6, "g"), Q(1.8, "g"), Q(.6, "g")])

idea("medium", T, "The voltage of a diode valve is raised step by step. At first the current rises, but then it stays **constant**. Why?",
     "All the electrons that the cathode gives out are already reaching the anode", ["The cathode has run out of electrons for ever", "The anode has become negative", "The electrons have stopped moving"], "B", r"""
At a fixed temperature, the cathode gives out a fixed number of electrons each second. Once the anode collects **all of them**, a higher voltage can't give a larger current. This is the saturation current.

Option The cathode has run out of electrons for ever is wrong because the circuit keeps bringing electrons back to it. Option The anode has become negative is wrong because its positive voltage was raised. Option The electrons have stopped moving is wrong because a steady current still flows.
""", "Book 3, pages 418-419")

idea("medium", E, "Pure water hardly conducts electricity, but it conducts well after some salt is added. What does the salt do?",
     "It gives ions, which can move through the water", ["It makes the water colder", "It gives free electrons, as in copper", "It turns the water into a metal"], "C", r"""
Salt splits up in water into sodium ions and chloride ions. These **charged particles** move through the water and carry the current.

Option It makes the water colder is wrong because a small change of temperature does not make water conduct. Option It gives free electrons, as in copper is wrong because the charge in a solution is carried by ions. Option It turns the water into a metal is impossible.
""", "Book 3, pages 410-411")

# ======================= HARD =======================
calc("hard", E, r"A metal tray has a total surface area of $200\text{ cm}^2$. It is to be covered with a layer of copper 0.005 cm thick. The current is 3.0 A. How long does it take? (Density of copper $= 9.0\text{ g/cm}^3$, electrochemical equivalent $= 3.3 \times 10^{-4}\text{ g/C}$)",
     "152 minutes", ["455 minutes", "17 minutes", "303 minutes"], "D", r"""
1. Volume of copper: $200 \times 0.005 = 1.0\text{ cm}^3$
2. Mass: $1.0 \times 9.0 = 9.0\text{ g}$
3. Time: $t = \dfrac{m}{ZI} = \dfrac{9.0}{3.3 \times 10^{-4} \times 3.0} = 9091\text{ s} = 152\text{ minutes}$

Option 455 minutes leaves out the current. Option 17 minutes leaves out the density. Option 303 minutes doubles the area, but $200\text{ cm}^2$ is already the **total** surface.
""", Q(9 / (3.3e-4 * 3), "s"), [Q(9 / 3.3e-4, "s"), Q(1 / (3.3e-4 * 3), "s"), Q(18 / (3.3e-4 * 3), "s")], rounded=True)

calc("hard", E, r"Each copper ion ($\text{Cu}^{2+}$) needs 2 electrons to become an atom. How many copper **atoms** does a current of 3.2 A deposit in 100 s? (Charge of electron $= 1.6 \times 10^{-19}\text{ C}$)",
     r"$1.0 \times 10^{21}$", [r"$2.0 \times 10^{21}$", r"$1.0 \times 10^{19}$", r"$4.0 \times 10^{21}$"], "A", r"""
1. Charge: $Q = It = 3.2 \times 100 = 320\text{ C}$
2. Each atom needs $2 \times 1.6 \times 10^{-19} = 3.2 \times 10^{-19}\text{ C}$
3. $\dfrac{320}{3.2 \times 10^{-19}} = 1.0 \times 10^{21}$ atoms

Option $2.0 \times 10^{21}$ is the number of **electrons**. Option $1.0 \times 10^{19}$ leaves out the time. Option $4.0 \times 10^{21}$ multiplies the number of electrons by 2 instead of dividing.
""", F(320) / F("3.2e-19"), [F(320) / F("1.6e-19"), F("3.2") / F("3.2e-19"), F(640) / F("1.6e-19")])

calc("hard", E, r"A copper refinery uses a voltage of 12 V. How much electrical energy is needed to deposit **1 kg** of copper? (Electrochemical equivalent of copper $= 3.3 \times 10^{-7}\text{ kg/C}$)",
     "10.1 kWh", ["0.8 kWh", "36.4 kWh", "0.2 kWh"], "B", r"""
1. Charge: $Q = \dfrac{m}{Z} = \dfrac{1}{3.3 \times 10^{-7}} = 3.03 \times 10^6\text{ C}$
2. Energy: $W = QV = 3.03 \times 10^6 \times 12 = 3.64 \times 10^7\text{ J}$
3. $1\text{ kWh} = 3.6 \times 10^6\text{ J}$, so $\dfrac{3.64 \times 10^7}{3.6 \times 10^6} = 10.1\text{ kWh}$

Option 0.8 kWh forgets to multiply by the voltage. Option 36.4 kWh has the number of megajoules. Option 0.2 kWh divides by 60 as well, but no time is needed here.
""", Q(12 / 3.3e-7, "J"), [Q(1 / 3.3e-7, "J"), Q(36.36, "kWh"), Q(12 / 3.3e-7 / 60, "J")], rounded=True)

calc("hard", T, r"The saturation current of a diode valve is 4.8 mA. How many electrons leave the cathode each **second**? (Charge of electron $= 1.6 \times 10^{-19}\text{ C}$)",
     r"$3.0 \times 10^{16}$", [r"$3.0 \times 10^{19}$", r"$3.0 \times 10^{13}$", r"$1.8 \times 10^{18}$"], "C", r"""
In one second, the charge is $4.8 \times 10^{-3}\text{ C}$:

$n = \dfrac{4.8 \times 10^{-3}}{1.6 \times 10^{-19}} = 3.0 \times 10^{16}$

Option $3.0 \times 10^{19}$ takes the current as 4.8 A. Option $3.0 \times 10^{13}$ takes it as $4.8\ \mu\text{A}$. Option $1.8 \times 10^{18}$ is the number in one **minute**.
""", F("4.8e-3") / F("1.6e-19"), [F("4.8") / F("1.6e-19"), F("4.8e-6") / F("1.6e-19"), F("4.8e-3") * 60 / F("1.6e-19")])

calc("hard", T, r"In an oscilloscope, electrons are speeded up from rest by a voltage of 2 kV. What kinetic energy does each electron gain? (Charge of electron $= 1.6 \times 10^{-19}\text{ C}$)",
     r"$3.2 \times 10^{-16}\text{ J}$", [r"$3.2 \times 10^{-19}\text{ J}$", r"$1.6 \times 10^{-16}\text{ J}$", r"$8.0 \times 10^{-23}\text{ J}$"], "D", r"""
The work done by the voltage becomes kinetic energy:

$W = eV = 1.6 \times 10^{-19} \times 2000 = 3.2 \times 10^{-16}\text{ J}$

Option $3.2 \times 10^{-19}\text{ J}$ takes 2 kV as 2 V. Option $1.6 \times 10^{-16}\text{ J}$ multiplies by an extra $\dfrac{1}{2}$, but $\dfrac{1}{2}mv^2$ as a whole equals $eV$. Option $8.0 \times 10^{-23}\text{ J}$ divides the charge by the voltage.
""", Q(3.2e-16, "J"), [Q(3.2e-19, "J"), Q(1.6e-16, "J"), Q(8e-23, "J")])

idea("hard", G, "A metal cross is fixed inside a discharge tube, in front of the cathode. A sharp **shadow** of the cross appears on the glass behind it. What does this show about cathode rays?",
     "They travel in straight lines", ["They are bent by gravity", "They pass easily through thick metal", "They spread out in all directions like sound"], "A", r"""
A sharp shadow forms only if the rays go past the edges of the cross in **straight lines**, as light does.

Option They are bent by gravity is wrong because they are so fast that gravity has no effect we can see. Option They pass easily through thick metal would leave no shadow. Option They spread out in all directions like sound would give a blurred shadow or none.
""", "Book 3, page 416")

idea("hard", G, "The voltage across a tube of air is kept constant while the air is slowly pumped out. At first no current flows, but at a **low pressure** the air begins to conduct. Why?",
     "The few ions travel farther between collisions, so they gain enough energy to ionise other atoms", ["There are more ions in the tube when the pressure is low", "The glass of the tube begins to conduct", "The atoms of air become electrons at low pressure"], "B", r"""
Air always has a few ions. At ordinary pressure, they hit other atoms so often that they gain little speed. At low pressure they move **farther before each collision**, so they hit hard enough to knock electrons out of atoms, and the current grows.

Option There are more ions in the tube when the pressure is low is wrong because pumping takes particles out. Option The glass of the tube begins to conduct is wrong because glass is an insulator, and the current passes through the gas. Option The atoms of air become electrons at low pressure is wrong because an atom has a nucleus as well.
""", "Book 3, page 416")

paper.write(sys.argv[1])
