r"""SS1 Gas laws questions (Essential Chemistry, Chapter 6, pages 107-112).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss1-gas-laws.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("States of Matter and Gas Laws")
calc, idea = paper.calc, paper.idea
B, G, D = "Boyle's law and Charles' law", "General and ideal gas equations", "Dalton's law of partial pressures"
cc, dm = lambda v: Q(v, "cm^3"), lambda v: Q(v, "dm^3")

# ======================= EASY =======================
calc("easy", B, "A gas has a volume of 600 $\\text{cm}^3$ at a pressure of 1 atm. What is its volume at 3 atm, at the same temperature?",
     r"$200\text{ cm}^3$", [r"$1800\text{ cm}^3$", r"$400\text{ cm}^3$", r"$597\text{ cm}^3$"], "A", r"""
$P_1V_1 = P_2V_2$, so $1 \times 600 = 3 \times V_2$

$V_2 = 200\text{ cm}^3$

Option $1800\text{ cm}^3$ multiplies by 3, but a higher pressure gives a **smaller** volume. Option $400\text{ cm}^3$ is the drop in volume. Option $597\text{ cm}^3$ takes 3 away from 600.
""", cc(F(600, 3)), [cc(1800), cc(400), cc(597)])

calc("easy", B, "What is 27 °C on the **Kelvin** scale?",
     "300 K", ["246 K", "127 K", "373 K"], "B", r"""
$T = 27 + 273 = 300$ K

Option 246 K takes 27 away from 273. Option 127 K adds 100 instead of 273. Option 373 K is the boiling point of water, 100 °C.
""", Q(300, "K"), [Q(246, "K"), Q(127, "K"), Q(373, "K")])

idea("easy", B, "What does **Charles' law** say about a fixed mass of gas at constant pressure?",
     "Its volume is directly proportional to its Kelvin temperature", ["Its volume is inversely proportional to its Kelvin temperature", "Its volume is directly proportional to its Celsius temperature", "Its volume is inversely proportional to its pressure"], "C", r"""
At constant pressure, $\dfrac{V}{T}$ is constant, with $T$ in **kelvin**. If the Kelvin temperature doubles, the volume doubles.

Option Its volume is inversely proportional to its Kelvin temperature would mean that a gas shrinks when it is heated. Option Its volume is directly proportional to its Celsius temperature would give a volume of zero at 0 °C. Option Its volume is inversely proportional to its pressure is Boyle's law.
""", "Page 108")

calc("easy", D, "A container holds nitrogen at 300 mmHg, oxygen at 150 mmHg and argon at 50 mmHg. What is the **total** pressure?",
     "500 mmHg", ["300 mmHg", "100 mmHg", "450 mmHg"], "D", r"""
By Dalton's law, the total pressure is the **sum** of the partial pressures:

$300 + 150 + 50 = 500$ mmHg

Option 300 mmHg is only the largest partial pressure. Option 100 mmHg subtracts the other two from 300. Option 450 mmHg leaves out the argon.
""", Q(500, "mmHg"), [Q(300, "mmHg"), Q(100, "mmHg"), Q(450, "mmHg")])

idea("easy", G, "Which conditions are meant by **s.t.p.**?",
     "273 K and 760 mmHg", ["0 K and 760 mmHg", "298 K and 760 mmHg", "273 K and 1 mmHg"], "A", r"""
Standard temperature is 0 °C, which is **273 K**. Standard pressure is 1 atm, which is **760 mmHg**.

Option 0 K and 760 mmHg mixes up 0 °C with 0 K. Option 298 K and 760 mmHg is 25 °C, which is room temperature. Option 273 K and 1 mmHg mixes up 1 atm with 1 mmHg.
""", "Page 109")

idea("easy", B, "You close the end of a bicycle pump with your thumb and slowly push the handle in. The temperature stays the same. What happens to the air inside?",
     "Its volume falls and its pressure rises", ["Its volume and its pressure both fall", "Its volume falls and its pressure stays the same", "Its volume falls and its mass rises"], "B", r"""
By **Boyle's law**, the pressure of a fixed mass of gas goes up when its volume goes down, if the temperature is constant.

Option Its volume and its pressure both fall is wrong because the molecules are now packed into less space and hit the walls more often. Option Its volume falls and its pressure stays the same is wrong for the same reason. You feel the higher pressure on your thumb. Option Its volume falls and its mass rises is wrong because no air gets in.
""", "Page 107")

idea("easy", B, "What is the **lowest** temperature that is possible in theory?",
     "-273 °C", ["0 °C", "-100 °C", "-459 °C"], "C", r"""
At **-273 °C**, or 0 K, the volume of an ideal gas would become zero. This is called absolute zero.

Option 0 °C is only the freezing point of water. Option -100 °C is easily passed, because liquid nitrogen is at -196 °C. Option -459 °C uses the figure for absolute zero on the Fahrenheit scale.
""", "Page 108")

idea("easy", G, "In the ideal gas equation $PV = nRT$, what does $n$ stand for?",
     "The number of moles of gas", ["The number of molecules of gas", "The mass of the gas in grams", "The pressure of the gas"], "D", r"""
$n$ is the amount of gas in **moles**. $R$ is the molar gas constant.

Option The number of molecules of gas is $n$ multiplied by Avogadro's constant. Option The mass of the gas in grams must first be divided by the molar mass to give $n$. Option The pressure of the gas is $P$.
""", "Page 110")

# ======================= MEDIUM =======================
calc("medium", B, "A balloon holds 250 $\\text{cm}^3$ of air at 27 °C. What is its volume at 87 °C, if the pressure does not change?",
     r"$300\text{ cm}^3$", [r"$806\text{ cm}^3$", r"$208\text{ cm}^3$", r"$310\text{ cm}^3$"], "A", r"""
Change to kelvin: 27 °C = 300 K and 87 °C = 360 K.

$V_2 = \dfrac{250 \times 360}{300} = 300\text{ cm}^3$

Option $806\text{ cm}^3$ uses the Celsius temperatures. Option $208\text{ cm}^3$ turns the temperatures upside down, but a gas gets bigger when it is heated. Option $310\text{ cm}^3$ adds the 60 °C rise to the volume.
""", cc(F(250 * 360, 300)), [cc(F(250 * 87, 27)), cc(F(250 * 300, 360)), cc(310)], rounded=True)

calc("medium", G, "A gas has a volume of 600 $\\text{cm}^3$ at 27 °C and 1 atm. What is its volume at 177 °C and 3 atm?",
     r"$300\text{ cm}^3$", [r"$200\text{ cm}^3$", r"$2700\text{ cm}^3$", r"$133\text{ cm}^3$"], "B", r"""
$\dfrac{P_1V_1}{T_1} = \dfrac{P_2V_2}{T_2}$, with $T_1 = 300$ K and $T_2 = 450$ K

$V_2 = \dfrac{1 \times 600 \times 450}{300 \times 3} = 300\text{ cm}^3$

Option $200\text{ cm}^3$ leaves out the change in temperature. Option $2700\text{ cm}^3$ multiplies by the pressure instead of dividing. Option $133\text{ cm}^3$ turns the two temperatures upside down.
""", cc(F(600 * 450, 300 * 3)), [cc(200), cc(F(600 * 450 * 3, 300)), cc(F(600 * 300, 450 * 3))], rounded=True)

calc("medium", D, "Hydrogen is collected over water at a total pressure of 750 mmHg. The vapour pressure of water at that temperature is 24 mmHg. What is the pressure of the **dry** hydrogen?",
     "726 mmHg", ["774 mmHg", "750 mmHg", "24 mmHg"], "C", r"""
The gas collected is a mixture of hydrogen and water vapour.

$750 - 24 = 726$ mmHg

Option 774 mmHg adds the vapour pressure instead of taking it away. Option 750 mmHg ignores the water vapour. Option 24 mmHg is the pressure of the water vapour alone.
""", Q(726, "mmHg"), [Q(774, "mmHg"), Q(750, "mmHg"), Q(24, "mmHg")])

calc("medium", G, "The gas in a closed steel cylinder has a pressure of 2.0 atm at 7 °C. What is its pressure at 77 °C?",
     "2.5 atm", ["22 atm", "1.6 atm", "2.0 atm"], "D", r"""
The volume is fixed, so $\dfrac{P_1}{T_1} = \dfrac{P_2}{T_2}$, with $T_1 = 280$ K and $T_2 = 350$ K.

$P_2 = \dfrac{2.0 \times 350}{280} = 2.5$ atm

Option 22 atm uses the Celsius temperatures. Option 1.6 atm turns the temperatures upside down. Option 2.0 atm assumes that heating has no effect.
""", Q(F(2 * 350, 280), "atm"), [Q(22, "atm"), Q(F(2 * 280, 350), "atm"), Q(2, "atm")])

calc("medium", G, "How many moles of gas are in an 8.2 $\\text{dm}^3$ cylinder at 27 °C and 3.0 atm? ($R = 0.082\\text{ atm dm}^3\\text{ K}^{-1}\\text{ mol}^{-1}$)",
     "1.0 mol", ["11 mol", "0.33 mol", "9.0 mol"], "A", r"""
$n = \dfrac{PV}{RT} = \dfrac{3.0 \times 8.2}{0.082 \times 300} = 1.0$ mol

Option 11 mol uses 27 instead of 300 for the temperature. Option 0.33 mol leaves out the pressure. Option 9.0 mol multiplies by 3.0 twice.
""", Q(F("3") * F("8.2") / (F("0.082") * 300), "mol"), [Q(F(3) * F("8.2") / (F("0.082") * 27), "mol"), Q(F("8.2") / (F("0.082") * 300), "mol"), Q(9, "mol")], rounded=True)

calc("medium", D, "A flask contains 2 moles of carbon (IV) oxide and 3 moles of oxygen at a total pressure of 600 mmHg. What is the **partial pressure** of the carbon (IV) oxide?",
     "240 mmHg", ["360 mmHg", "400 mmHg", "300 mmHg"], "B", r"""
Mole fraction of carbon (IV) oxide $= \dfrac{2}{2 + 3} = \dfrac{2}{5}$

Partial pressure $= \dfrac{2}{5} \times 600 = 240$ mmHg

Option 360 mmHg is the partial pressure of the oxygen. Option 400 mmHg uses $\dfrac{2}{3}$, the ratio of the two gases. Option 300 mmHg shares the pressure equally.
""", Q(F(2, 5) * 600, "mmHg"), [Q(360, "mmHg"), Q(400, "mmHg"), Q(300, "mmHg")])

calc("medium", B, "In a Boyle's law experiment, a gas has these readings: 100 kPa at 24 $\\text{cm}^3$, 120 kPa at 20 $\\text{cm}^3$ and 150 kPa at 16 $\\text{cm}^3$. What should the volume be at **200 kPa**?",
     r"$12\text{ cm}^3$", [r"$48\text{ cm}^3$", r"$8\text{ cm}^3$", r"$10\text{ cm}^3$"], "C", r"""
In every reading, $PV$ has the same value: $100 \times 24 = 120 \times 20 = 150 \times 16 = 2400$

$V = \dfrac{2400}{200} = 12\text{ cm}^3$

Option $48\text{ cm}^3$ doubles the first volume because the pressure doubles, but the volume must halve. Option $8\text{ cm}^3$ takes away 4 $\text{cm}^3$ twice, as if the volume fell in equal steps. Option $10\text{ cm}^3$ halves the second volume, not the first.
""", cc(F(2400, 200)), [cc(48), cc(8), cc(10)])

idea("medium", B, "A gas is pressed into **half** its volume at constant temperature. How does the kinetic theory explain why its pressure doubles?",
     "The molecules hit the walls twice as often", ["The molecules move twice as fast", "The molecules become twice as heavy", "There are twice as many molecules"], "D", r"""
The same number of molecules is now in half the space, so there are **twice as many hits** on each part of the walls every second.

Option The molecules move twice as fast is wrong because their speed depends on the temperature, which has not changed. Option The molecules become twice as heavy is wrong because their mass is fixed. Option There are twice as many molecules is wrong because no gas was added.
""", "Page 107")

calc("medium", B, "A cylinder holds 12 $\\text{dm}^3$ of oxygen at 150 atm. What volume would **all** of this oxygen have at 1 atm and the same temperature?",
     r"$1800\text{ dm}^3$", [r"$12.5\text{ dm}^3$", r"$162\text{ dm}^3$", r"$1788\text{ dm}^3$"], "A", r"""
$P_1V_1 = P_2V_2$, so $150 \times 12 = 1 \times V_2$

$V_2 = 1800\text{ dm}^3$

Option $12.5\text{ dm}^3$ divides 150 by 12. Option $162\text{ dm}^3$ adds them. Option $1788\text{ dm}^3$ is the volume that would come out of the cylinder, because 12 $\text{dm}^3$ stays behind.
""", dm(1800), [dm(F(150, 12)), dm(162), dm(1788)])

calc("medium", B, "At constant pressure, a gas at 27 °C is heated until its volume **doubles**. What is its new temperature?",
     "327 °C", ["54 °C", "600 °C", "300 °C"], "B", r"""
The Kelvin temperature must double:

$2 \times 300 = 600$ K, and $600 - 273 = 327$ °C

Option 54 °C doubles the Celsius temperature. Option 600 °C forgets to change kelvin back to degrees Celsius. Option 300 °C is the **rise** in temperature, not the new temperature.
""", Q(2 * 300 - 273, "°C"), [Q(54, "°C"), Q(600, "°C"), Q(300, "°C")])

calc("medium", G, "What is the volume of 0.50 mole of an ideal gas at 27 °C and 1.5 atm? ($R = 0.082\\text{ atm dm}^3\\text{ K}^{-1}\\text{ mol}^{-1}$)",
     r"$8.2\text{ dm}^3$", [r"$12.3\text{ dm}^3$", r"$18.5\text{ dm}^3$", r"$0.74\text{ dm}^3$"], "C", r"""
$V = \dfrac{nRT}{P} = \dfrac{0.50 \times 0.082 \times 300}{1.5} = 8.2\text{ dm}^3$

Option $12.3\text{ dm}^3$ leaves out the pressure. Option $18.5\text{ dm}^3$ multiplies by the pressure instead of dividing. Option $0.74\text{ dm}^3$ uses 27 instead of 300 for the temperature.
""", dm(F("0.5") * F("0.082") * 300 / F("1.5")), [dm(F("0.5") * F("0.082") * 300), dm(F("0.5") * F("0.082") * 300 * F("1.5") + F(1, 1000)), dm(F("0.5") * F("0.082") * 27 / F("1.5"))], rounded=True)

# ======================= HARD =======================
calc("hard", D, "A 2 $\\text{dm}^3$ bulb of nitrogen at 3 atm is joined to a 4 $\\text{dm}^3$ bulb of oxygen at 1.5 atm. The gases mix at constant temperature. What is the final **total** pressure?",
     "2.0 atm", ["4.5 atm", "2.25 atm", "1.0 atm"], "D", r"""
Each gas spreads into the total volume of 6 $\text{dm}^3$.

Nitrogen: $\dfrac{3 \times 2}{6} = 1.0$ atm. Oxygen: $\dfrac{1.5 \times 4}{6} = 1.0$ atm

Total $= 1.0 + 1.0 = 2.0$ atm

Option 4.5 atm adds the first pressures and ignores the change in volume. Option 2.25 atm is their average, but the bulbs are not the same size. Option 1.0 atm is the partial pressure of only one gas.
""", Q(F(3 * 2, 6) + F("1.5") * 4 / 6, "atm"), [Q(F("4.5"), "atm"), Q(F("2.25"), "atm"), Q(1, "atm")])

calc("hard", D, "500 $\\text{cm}^3$ of oxygen is collected over water at 27 °C and 747 mmHg. The vapour pressure of water at 27 °C is 27 mmHg. What is the volume of the **dry** oxygen at s.t.p.?",
     r"$431\text{ cm}^3$", [r"$447\text{ cm}^3$", r"$463\text{ cm}^3$", r"$474\text{ cm}^3$"], "A", r"""
Pressure of the dry oxygen $= 747 - 27 = 720$ mmHg

$V_2 = \dfrac{720 \times 500 \times 273}{300 \times 760} = 431\text{ cm}^3$

Option $447\text{ cm}^3$ uses 747 mmHg and ignores the water vapour. Option $463\text{ cm}^3$ adds the vapour pressure to get 774 mmHg. Option $474\text{ cm}^3$ leaves out the change in temperature.
""", cc(F(720 * 500 * 273, 300 * 760)), [cc(F(747 * 500 * 273, 300 * 760)), cc(F(774 * 500 * 273, 300 * 760)), cc(F(720 * 500, 760))], rounded=True)

calc("hard", G, "2.2 g of a gas has a volume of 1.23 $\\text{dm}^3$ at 27 °C and 1 atm. What is its relative molecular mass? ($R = 0.082\\text{ atm dm}^3\\text{ K}^{-1}\\text{ mol}^{-1}$)",
     "44", ["40", "4", "22"], "B", r"""
$n = \dfrac{PV}{RT} = \dfrac{1 \times 1.23}{0.082 \times 300} = 0.05$ mole

$M_r = \dfrac{2.2}{0.05} = 44$

Option 40 uses 22.4 $\text{dm}^3$ for one mole, but the gas is at 27 °C and not at s.t.p. Option 4 uses 27 instead of 300 for the temperature. Option 22 halves the answer, which gives the vapour density.
""", F("2.2") * F("0.082") * 300 / F("1.23"), [F("2.2") * F("22.4") / F("1.23"), F("2.2") * F("0.082") * 27 / F("1.23"), F(22)], rounded=True)

calc("hard", G, "The pressure on a gas at 27 °C is made **three times** as big, and its volume falls to **half**. What is its new temperature?",
     "177 °C", ["450 °C", "40.5 °C", "1527 °C"], "C", r"""
$\dfrac{T_2}{T_1} = \dfrac{P_2V_2}{P_1V_1} = 3 \times \dfrac{1}{2} = 1.5$

$T_2 = 1.5 \times 300 = 450$ K, and $450 - 273 = 177$ °C

Option 450 °C forgets to change kelvin to degrees Celsius. Option 40.5 °C multiplies 27 by 1.5 without using kelvin. Option 1527 °C multiplies by 2 instead of by a half.
""", Q(300 * F(3, 2) - 273, "°C"), [Q(450, "°C"), Q(F("40.5"), "°C"), Q(300 * 6 - 273, "°C")])

calc("hard", B, "An **open** flask of air at 27 °C is heated to 127 °C. What fraction of the air that was in the flask at first is driven out?",
     r"$\dfrac{1}{4}$", [r"$\dfrac{3}{4}$", r"$\dfrac{1}{3}$", r"$\dfrac{100}{127}$"], "D", r"""
At constant pressure, the air expands from $V$ to $\dfrac{400}{300}V = \dfrac{4}{3}V$. Only $V$ can stay in the flask.

Fraction left in the flask $= \dfrac{V}{\frac{4}{3}V} = \dfrac{3}{4}$, so $\dfrac{1}{4}$ is driven out.

Option $\dfrac{3}{4}$ is the fraction that stays. Option $\dfrac{1}{3}$ compares the extra volume with the flask, not with **all** the expanded air. Option $\dfrac{100}{127}$ uses the Celsius temperatures.
""", 1 - F(300, 400), [F(3, 4), F(400, 300) - 1, F(100, 127)])

calc("hard", D, "Divers breathe safely when the partial pressure of oxygen is about 0.2 atm. At a depth where the total pressure is 4 atm, what percentage of the gas they breathe should be oxygen?",
     r"$5\%$", [r"$20\%$", r"$0.8\%$", r"$80\%$"], "A", r"""
$\dfrac{\text{partial pressure}}{\text{total pressure}} = \dfrac{0.2}{4} = 0.05 = 5\%$

Option $20\%$ is right only at a total pressure of 1 atm. Option $0.8\%$ multiplies 0.2 by 4 and calls the answer a percentage. Option $80\%$ multiplies 0.2 by 4 and turns 0.8 into a percentage.
""", Q(F("0.2") / 4 * 100, "%"), [Q(20, "%"), Q(F("0.8"), "%"), Q(80, "%")])

calc("hard", D, "A vessel contains 8 g of methane and 48 g of oxygen at a total pressure of 800 mmHg. What is the partial pressure of the **methane**? (H = 1, C = 12, O = 16)",
     "200 mmHg", ["114 mmHg", "600 mmHg", "400 mmHg"], "B", r"""
Moles of [[CH4]] $= \dfrac{8}{16} = 0.5$ and moles of [[O2]] $= \dfrac{48}{32} = 1.5$

Partial pressure of methane $= \dfrac{0.5}{2.0} \times 800 = 200$ mmHg

Option 114 mmHg uses the masses, $\dfrac{8}{56}$, instead of the moles. Option 600 mmHg is the partial pressure of the oxygen. Option 400 mmHg shares the pressure equally.
""", Q(F(1, 2) / 2 * 800, "mmHg"), [Q(F(8 * 800, 56), "mmHg"), Q(600, "mmHg"), Q(400, "mmHg")], rounded=True)

paper.write(sys.argv[1])
