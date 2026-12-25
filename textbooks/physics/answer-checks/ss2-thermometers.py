r"""SS2 Thermometers questions (New School Physics, Book 2, Chapter 8, pages 207-216).

Original questions that follow the chapter. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss2-thermometers.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q  # also puts mcq.py on the path
from mcq import Ratio

paper = Paper("Heat Energy")
calc, idea = paper.calc, paper.idea
T = "Temperature and thermometers"

# ======================= EASY =======================
idea("easy", T, "What is the **lower fixed point** of a Celsius thermometer?",
     "The temperature of pure melting ice at standard pressure", ["The lowest temperature that anything can have", "The temperature at which mercury freezes", "The temperature of a mixture of ice and salt"], "A", r"""
The lower fixed point is the temperature of **pure melting ice** at standard atmospheric pressure. It is marked $0^\circ\text{C}$.

Option The lowest temperature that anything can have is absolute zero, about $-273^\circ\text{C}$. Option The temperature at which mercury freezes is about $-39^\circ\text{C}$. Option The temperature of a mixture of ice and salt is below $0^\circ\text{C}$, because salt lowers the melting point. This is why the ice must be pure.
""", "Book 2, page 208")

calc("easy", T, "The temperature of a room is $27^\\circ\\text{C}$. What is this on the **Kelvin** scale?",
     "300 K", ["246 K", "273 K", "127 K"], "B", r"""
$T = \theta + 273 = 27 + 273 = 300\text{ K}$

Option 246 K subtracts 27 from 273. Option 273 K is $0^\circ\text{C}$. Option 127 K adds 100 instead of 273.
""", Q(27 + 273, "K"), [Q(273 - 27, "K"), Q(273, "K"), Q(127, "K")])

idea("easy", T, "Which physical property is used in a **platinum resistance** thermometer?",
     "The change in electrical resistance of a wire", ["The change in volume of a liquid", "The change in pressure of a gas", "The change in length of a metal strip"], "C", r"""
The **electrical resistance** of a platinum wire rises steadily as it gets hotter, so the resistance shows the temperature.

Option The change in volume of a liquid is used in mercury and alcohol thermometers. Option The change in pressure of a gas is used in the constant-volume gas thermometer. Option The change in length of a metal strip is used in a bimetallic thermometer.
""", "Book 2, pages 207 and 214")

idea("easy", T, "What is the purpose of the **constriction** (narrow bend) near the bulb of a clinical thermometer?",
     "It stops the mercury from flowing back before the reading is taken", ["It makes the mercury expand faster", "It stops the glass from breaking", "It lets the thermometer measure very high temperatures"], "D", r"""
When the thermometer leaves the patient's mouth, the mercury in the bulb cools and shrinks. The thread **breaks at the constriction**, so the rest of the mercury stays in place and can be read.

Option It makes the mercury expand faster is wrong because the expansion depends on the mercury and the temperature. Option It stops the glass from breaking is wrong because it does not make the glass stronger. Option It lets the thermometer measure very high temperatures is wrong because the range is only about $35^\circ\text{C}$ to $43^\circ\text{C}$.
""", "Book 2, page 211")

idea("easy", T, "Which thermometer records the **highest and the lowest** temperatures of a day?",
     "Six's thermometer", ["A clinical thermometer", "A thermocouple", "A constant-volume gas thermometer"], "A", r"""
**Six's** maximum and minimum thermometer has two small steel markers. The mercury pushes them and leaves them behind at the highest and the lowest temperatures.

Option A clinical thermometer keeps only the highest reading, and only over a small range. Option A thermocouple shows the temperature at that moment. Option A constant-volume gas thermometer also shows only the present temperature.
""", "Book 2, pages 211-212")

idea("easy", T, "What is the temperature $0\\text{ K}$ called?",
     "Absolute zero", ["The ice point", "The lower fixed point", "The dew point"], "B", r"""
$0\text{ K}$, about $-273^\circ\text{C}$, is **absolute zero**. It is the lowest temperature possible, at which the pressure of an ideal gas would be zero.

Option The ice point is $273\text{ K}$. Option The lower fixed point is another name for the ice point. Option The dew point is the temperature at which the water vapour in the air just saturates it.
""", "Book 2, pages 208 and 213")

idea("easy", T, "Why must **alcohol** be coloured before it is used in a thermometer?",
     "It is hard to see in the glass", ["It would freeze too easily", "It would boil too easily", "It would not expand"], "C", r"""
Alcohol is clear like water, so a dye is added to make the thread **easy to see**. Mercury is silvery and does not need this.

Option It would freeze too easily is wrong because alcohol freezes at about $-115^\circ\text{C}$, and a dye would not change this much. Option It would boil too easily is a real weakness of alcohol, which boils at $78^\circ\text{C}$, but a dye does not cure it. Option It would not expand is wrong because alcohol expands about six times as much as mercury.
""", "Book 2, page 211")

calc("easy", T, "The temperature of some water rises from $20^\\circ\\text{C}$ to $65^\\circ\\text{C}$. What is the **rise** in temperature on the Kelvin scale?",
     "45 K", ["318 K", "228 K", "338 K"], "D", r"""
A change of $1^\circ\text{C}$ is the same as a change of 1 K:

$65 - 20 = 45^\circ\text{C} = 45\text{ K}$

Option 318 K adds 273 to the **change**, but 273 is added only to a temperature. Option 228 K subtracts 45 from 273. Option 338 K is the final temperature in kelvin.
""", Q((65 + 273) - (20 + 273), "K"), [Q(45 + 273, "K"), Q(273 - 45, "K"), Q(65 + 273, "K")])

# ======================= MEDIUM =======================
calc("medium", T, "The mercury thread of a thermometer without marks is 4 cm long in melting ice and 24 cm long in steam. What is the temperature when the thread is 11 cm long?",
     r"$35^\circ\text{C}$", [r"$55^\circ\text{C}$", r"$45.8^\circ\text{C}$", r"$65^\circ\text{C}$"], "A", r"""
The thread grows $24 - 4 = 20\text{ cm}$ for $100^\circ\text{C}$:

$\theta = \dfrac{11 - 4}{24 - 4} \times 100 = \dfrac{7}{20} \times 100 = 35^\circ\text{C}$

Option $55^\circ\text{C}$ forgets to subtract 4 cm from 11 cm. Option $45.8^\circ\text{C}$ uses $\dfrac{11}{24}$ and forgets the 4 cm completely. Option $65^\circ\text{C}$ measures down from the steam point.
""", Q(F(7, 20) * 100, "°C"), [Q(F(11, 20) * 100, "°C"), Q(F(11, 24) * 100, "°C"), Q(65, "°C")], rounded=True)

calc("medium", T, "The resistance of a platinum wire is $5.0\\ \\Omega$ at the ice point and $7.0\\ \\Omega$ at the steam point. What is the temperature when its resistance is $5.8\\ \\Omega$?",
     r"$40^\circ\text{C}$", [r"$60^\circ\text{C}$", r"$83^\circ\text{C}$", r"$16^\circ\text{C}$"], "B", r"""
$\theta = \dfrac{R - R_0}{R_{100} - R_0} \times 100 = \dfrac{5.8 - 5.0}{7.0 - 5.0} \times 100 = \dfrac{0.8}{2.0} \times 100 = 40^\circ\text{C}$

Option $60^\circ\text{C}$ measures from the steam point: $\dfrac{7.0 - 5.8}{2.0}$. Option $83^\circ\text{C}$ uses $\dfrac{5.8}{7.0}$. Option $16^\circ\text{C}$ divides 0.8 by $R_0$ instead of by the change of $2.0\ \Omega$.
""", Q(F(8, 20) * 100, "°C"), [Q(F(12, 20) * 100, "°C"), Q(F(58, 70) * 100, "°C"), Q(F(8, 50) * 100, "°C")], rounded=True)

idea("medium", T, "Why does a mercury thermometer have a bulb made of **thin** glass?",
     "Heat reaches the mercury quickly", ["The mercury expands more", "The thread is easier to see", "The mercury does not stick to the glass"], "C", r"""
Glass is a poor conductor. A **thin** bulb lets heat reach the mercury quickly, so the thermometer responds fast.

Option The mercury expands more is wrong because the expansion depends on the volume of the mercury and the change in temperature, not on the thickness of the glass. Option The thread is easier to see is the purpose of a thick, curved **stem**, which acts as a magnifying lens. Option The mercury does not stick to the glass is true of mercury on any clean glass, thin or thick.
""", "Book 2, page 210")

idea("medium", T, "In a research station in the Antarctic, the temperature can fall to $-60^\\circ\\text{C}$. Why is an **alcohol** thermometer used there and not a mercury one?",
     "Mercury would freeze at that temperature", ["Mercury would boil at that temperature", "Alcohol conducts heat better than mercury", "Mercury expands more than alcohol"], "D", r"""
Mercury freezes at about $-39^\circ\text{C}$, so at $-60^\circ\text{C}$ it is solid. Alcohol stays liquid down to about $-115^\circ\text{C}$.

Option Mercury would boil at that temperature is wrong because mercury boils at about $357^\circ\text{C}$. Option Alcohol conducts heat better than mercury is wrong because mercury, a metal, is the better conductor. Option Mercury expands more than alcohol is the opposite of the truth.
""", "applies Book 2, page 211")

calc("medium", T, "The pressure of the gas in a constant-volume gas thermometer is 600 mmHg in melting ice and 820 mmHg in steam. What is the temperature when the pressure is 710 mmHg?",
     r"$50^\circ\text{C}$", [r"$86.6^\circ\text{C}$", r"$110^\circ\text{C}$", r"$18.3^\circ\text{C}$"], "A", r"""
$\theta = \dfrac{P - P_0}{P_{100} - P_0} \times 100 = \dfrac{710 - 600}{820 - 600} \times 100 = \dfrac{110}{220} \times 100 = 50^\circ\text{C}$

Option $86.6^\circ\text{C}$ uses $\dfrac{710}{820}$. Option $110^\circ\text{C}$ is the rise in pressure, not in temperature. Option $18.3^\circ\text{C}$ divides 110 by $P_0$ instead of by the change of 220 mmHg.
""", Q(F(110, 220) * 100, "°C"), [Q(F(710, 820) * 100, "°C"), Q(110, "°C"), Q(F(110, 600) * 100, "°C")], rounded=True)

idea("medium", T, "An engineer must measure the quickly changing temperature at **one small point** inside a running engine. Which thermometer is best?",
     "A thermocouple", ["A clinical thermometer", "A constant-volume gas thermometer", "An alcohol thermometer"], "B", r"""
The junction of a **thermocouple** is tiny, so it takes in very little heat. It responds quickly, can be placed at a point, and can measure high temperatures.

Option A clinical thermometer has a range of only about $35^\circ\text{C}$ to $43^\circ\text{C}$. Option A constant-volume gas thermometer is accurate, but it is large and slow. Option An alcohol thermometer cannot be used here because alcohol boils at $78^\circ\text{C}$.
""", "Book 2, pages 213-214")

calc("medium", T, "A new scale, called °X, marks the ice point as 20°X and the steam point as 170°X. What is $60^\\circ\\text{C}$ on this scale? Give only the number.",
     "110", ["90", "102", "130"], "C", r"""
There are $170 - 20 = 150$ divisions for $100^\circ\text{C}$, and the scale starts at 20:

$X = 20 + \dfrac{60}{100} \times 150 = 20 + 90 = 110$

Option 90 forgets to add the 20 at the ice point. Option 102 takes 60% of 170. Option 130 adds the 20 twice.
""", 20 + F(60, 100) * 150, [F(90), F(60, 100) * 170, F(130)])

idea("medium", T, "Why is a clinical thermometer **not** put in boiling water to kill germs?",
     "The mercury would expand too much and break the glass", ["The mercury would boil and turn to vapour", "The glass would melt", "The constriction would close up"], "D", r"""
Its scale ends at about $43^\circ\text{C}$, so there is no room for the thread to grow. In water at $100^\circ\text{C}$ the mercury would push hard on the glass and **break** it.

Option The mercury would boil and turn to vapour is wrong because mercury boils at about $357^\circ\text{C}$. Option The glass would melt is wrong because glass softens only at several hundred degrees. Option The constriction would close up is wrong because glass does not change shape like this at $100^\circ\text{C}$.
""", "Book 2, page 211")

calc("medium", T, "The ice and steam points on a thermometer are 25 cm apart. How far above the ice point is the thread at $36^\\circ\\text{C}$?",
     "9 cm", ["69 cm", "16 cm", "1.44 cm"], "A", r"""
$\dfrac{36}{100} \times 25 = 9\text{ cm}$

Option 69 cm divides 25 by 0.36 instead of multiplying. Option 16 cm is the distance **below the steam point**. Option 1.44 cm divides 36 by 25.
""", Q(F(36 * 25, 100), "cm"), [Q(25 / .36, "cm"), Q(16, "cm"), Q(1.44, "cm")], rounded=True)

idea("medium", T, "In finding the upper fixed point, why is the thermometer hung in the **steam** and not placed in the boiling water?",
     "Impurities in the water can raise its boiling temperature", ["Steam is always cooler than boiling water", "The bulb would dissolve in the water", "The water would press the mercury back into the bulb"], "B", r"""
Dissolved impurities make water boil slightly above $100^\circ\text{C}$. The **steam** above it is at $100^\circ\text{C}$ at standard pressure, whatever is dissolved in the water.

Option Steam is always cooler than boiling water is wrong because, with pure water, the two are at the same temperature. Option The bulb would dissolve in the water is wrong because glass does not dissolve in water. Option The water would press the mercury back into the bulb is wrong because the mercury is sealed in glass.
""", "Book 2, page 209, with the effect of impurities from page 231")

idea("medium", T, "A liquid-in-glass thermometer is to be made more **sensitive**, so that a small change in temperature moves the thread a long way. Which design is best?",
     "A large bulb and a narrow tube", ["A small bulb and a wide tube", "A small bulb and a narrow tube", "A large bulb and a wide tube"], "C", r"""
A **large bulb** holds more liquid, so the change in volume is larger. A **narrow tube** makes this volume take up a longer length.

Option A small bulb and a wide tube is the worst design, because both parts make the movement small. Option A small bulb and a narrow tube has less liquid to expand. Option A large bulb and a wide tube spreads the extra liquid over a wide tube, so the thread moves less.
""", "applies Book 2, page 210")

# ======================= HARD =======================
calc("hard", T, "A faulty thermometer reads $2^\\circ\\text{C}$ in pure melting ice and $97^\\circ\\text{C}$ in steam at standard pressure. What is the **true** temperature when it reads $40^\\circ\\text{C}$?",
     r"$40^\circ\text{C}$", [r"$38^\circ\text{C}$", r"$42^\circ\text{C}$", r"$41.2^\circ\text{C}$"], "D", r"""
The faulty scale has $97 - 2 = 95$ divisions for $100^\circ\text{C}$:

$\theta = \dfrac{40 - 2}{95} \times 100 = \dfrac{38}{95} \times 100 = 40^\circ\text{C}$

This is the one temperature at which the faulty thermometer is correct.

Option $38^\circ\text{C}$ only subtracts the error of 2 at the ice point. Option $42^\circ\text{C}$ adds the error. Option $41.2^\circ\text{C}$ uses $\dfrac{40}{97}$ and forgets the error at the ice point.
""", Q(F(38, 95) * 100, "°C"), [Q(38, "°C"), Q(42, "°C"), Q(F(40, 97) * 100, "°C")], rounded=True)

calc("hard", T, "A faulty thermometer reads $-1^\\circ\\text{C}$ in pure melting ice and $104^\\circ\\text{C}$ in steam at standard pressure. What does it read when the true temperature is $60^\\circ\\text{C}$?",
     r"$62^\circ\text{C}$", [r"$63^\circ\text{C}$", r"$64^\circ\text{C}$", r"$58^\circ\text{C}$"], "A", r"""
The faulty scale has $104 - (-1) = 105$ divisions for $100^\circ\text{C}$:

$\text{Reading} = -1 + \dfrac{60}{100} \times 105 = -1 + 63 = 62^\circ\text{C}$

Option $63^\circ\text{C}$ forgets the $-1$ at the ice point. Option $64^\circ\text{C}$ adds 1 instead of subtracting it. Option $58^\circ\text{C}$ is the true temperature when it reads $60^\circ\text{C}$, so it goes the wrong way.
""", Q(-1 + F(60 * 105, 100), "°C"), [Q(63, "°C"), Q(64, "°C"), Q(F(6100, 105), "°C")], rounded=True)

calc("hard", T, "Two thermometers, one in Celsius and one in Fahrenheit, are placed in the same liquid. The ice point is $32$ and the steam point is $212$ on the Fahrenheit scale. At what temperature do both show the **same number**?",
     "$-40$", ["$-32$", "$40$", "$0$"], "B", r"""
$F = \dfrac{180}{100}C + 32 = 1.8C + 32$

Put $F = C = x$:

$x = 1.8x + 32$

$-0.8x = 32$, so $x = -40$

Option $-32$ uses only the difference at the ice point. Option $40$ loses the minus sign. Option $0$ is the ice point in Celsius, which is $32$ in Fahrenheit.
""", F(32) / (1 - F(9, 5)), [F(-32), F(40), F(0)])

calc("hard", T, "A constant-volume gas thermometer has a pressure of $1.00 \\times 10^5\\text{ Pa}$ at $0^\\circ\\text{C}$. The pressure would be zero at $-273^\\circ\\text{C}$. What is the pressure at $91^\\circ\\text{C}$?",
     r"$1.33 \times 10^5\text{ Pa}$", [r"$0.91 \times 10^5\text{ Pa}$", r"$3.33 \times 10^5\text{ Pa}$", r"$1.91 \times 10^5\text{ Pa}$"], "C", r"""
The graph of pressure against temperature is a straight line that starts from zero at $-273^\circ\text{C}$. So the pressure is proportional to the temperature in kelvin:

$P = 1.00 \times 10^5 \times \dfrac{91 + 273}{273} = 1.00 \times 10^5 \times \dfrac{364}{273} = 1.33 \times 10^5\text{ Pa}$

Option $0.91 \times 10^5\text{ Pa}$ takes 91% of the pressure at $0^\circ\text{C}$, but the pressure must rise. Option $3.33 \times 10^5\text{ Pa}$ takes $\dfrac{91}{273}$ as 3.33 times instead of an extra 0.33. Option $1.91 \times 10^5\text{ Pa}$ takes the rise as 91%.
""", Q(1e5 * 364 / 273, "Pa"), [Q(.91e5, "Pa"), Q(1e6 / 3, "Pa"), Q(1.91e5, "Pa")], rounded=True)

calc("hard", T, "One junction of a thermocouple is kept in melting ice. The table shows its e.m.f. when the other junction is in different places.\n\n| Place | E.m.f. (mV) |\n|---|---|\n| Steam at $100^\\circ\\text{C}$ | 4.0 |\n| Hot oil | 7.2 |\n\nThe e.m.f. is proportional to the difference in temperature. What is the temperature of the oil?",
     r"$180^\circ\text{C}$", [r"$55.6^\circ\text{C}$", r"$80^\circ\text{C}$", r"$320^\circ\text{C}$"], "D", r"""
The cold junction is at $0^\circ\text{C}$, so 4.0 mV means a difference of $100^\circ\text{C}$:

$\theta = \dfrac{7.2}{4.0} \times 100 = 180^\circ\text{C}$

Option $55.6^\circ\text{C}$ divides the wrong way round, but a larger e.m.f. means a hotter junction. Option $80^\circ\text{C}$ is only the extra temperature above $100^\circ\text{C}$. Option $320^\circ\text{C}$ multiplies the extra 3.2 mV by 100.
""", Q(180, "°C"), [Q(400 / 7.2, "°C"), Q(80, "°C"), Q(320, "°C")], rounded=True)

calc("hard", T, "On a thermometer with a scale in millimetres, the ice point is at 15 mm and the steam point is at 215 mm. By how much does the reading change when the temperature rises from $25^\\circ\\text{C}$ to $62^\\circ\\text{C}$?",
     "74 mm", ["37 mm", "89 mm", "139 mm"], "A", r"""
$100^\circ\text{C}$ is $215 - 15 = 200\text{ mm}$, so $1^\circ\text{C}$ is 2 mm:

$(62 - 25) \times 2 = 37 \times 2 = 74\text{ mm}$

The position of the ice point does not matter for a **change**.

Option 37 mm takes $1^\circ\text{C}$ as 1 mm. Option 89 mm adds the 15 mm of the ice point. Option 139 mm is the **reading** at $62^\circ\text{C}$, not the change.
""", Q(74, "mm"), [Q(37, "mm"), Q(89, "mm"), Q(15 + 124, "mm")])

idea("hard", T, "A mercury thermometer and a platinum resistance thermometer are both marked correctly at $0^\\circ\\text{C}$ and $100^\\circ\\text{C}$. In the same water bath, one reads $50.0^\\circ\\text{C}$ and the other $50.2^\\circ\\text{C}$. What is the best explanation?",
     "The two properties do not change with temperature in exactly the same way", ["One of them must be broken", "The water has two different temperatures", "The fixed points are different for each thermometer"], "B", r"""
Each scale divides the interval between the fixed points **evenly in its own property**: the length of a mercury thread, or the resistance of a wire. The two properties do not grow in exactly the same way, so the thermometers agree at the fixed points but may differ slightly between them.

Option One of them must be broken is wrong because both read correctly at the fixed points. Option The water has two different temperatures is wrong because both are in the same bath. Option The fixed points are different for each thermometer is wrong because both use melting ice and steam.
""", "follows from how scales are defined, Book 2, pages 208 and 214")

paper.write(sys.argv[1])
