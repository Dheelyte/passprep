r"""SS3 Electronics questions (New School Physics, Book 3, Chapter 13, pages 497-501; transistors from the syllabus).

Original questions that follow the chapter. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss3-electronics.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q  # also puts mcq.py on the path
from mcq import Ratio

paper = Paper("Electronics")
calc, idea = paper.calc, paper.idea
S, D, T = "Semiconductors", "Diodes and rectification", "Transistors"

# ======================= EASY =======================
idea("easy", S, "Which material are most computer chips made of?",
     "Silicon", ["Copper", "Glass", "Rubber"], "A", r"""
**Silicon** is a semiconductor. Its conductivity can be controlled very exactly, so it is used to make diodes, transistors and chips.

Option Copper is a good conductor. It is used for the connecting wires. Option Glass and Option Rubber are insulators.
""", "Book 3, page 497")

idea("easy", S, "What happens to the resistance of a pure **semiconductor** when it is heated?",
     "It decreases", ["It increases", "It stays the same", "It becomes zero at once"], "B", r"""
Heat frees more electrons and leaves more holes, so there are more charge carriers. The resistance **falls**.

Option It increases is true of a pure **metal**. Option It stays the same is almost true of an alloy such as constantan. Option It becomes zero at once is wrong because some resistance is always left.
""", "Book 3, page 498")

idea("easy", D, "What is special about the way a **diode** conducts?",
     "It lets current flow easily in one direction only", ["It lets current flow only when it is cold", "It lets only alternating current flow", "It makes the current larger"], "C", r"""
A diode has a low resistance in one direction and a very high resistance in the **opposite** direction.

Option It lets current flow only when it is cold is wrong because it also conducts when it is warm. Option It lets only alternating current flow is wrong because it changes alternating current into direct current. Option It makes the current larger is the work of a transistor amplifier.
""", "Book 3, pages 499-500")

idea("easy", S, "Which charge carriers are in the **majority** in a p-type semiconductor?",
     "Holes", ["Electrons", "Neutrons", "Negative ions"], "D", r"""
In a **p**-type semiconductor there are more **p**ositive carriers, the holes.

Option Electrons are the majority in an **n**-type semiconductor. Option Neutrons have no charge, so they can't carry a current. Option Negative ions carry current in a liquid, not in a solid semiconductor.
""", "Book 3, page 499")

idea("easy", S, "What is the adding of a tiny amount of another element to a pure semiconductor called?",
     "Doping", ["Rectifying", "Smoothing", "Earthing"], "A", r"""
**Doping** gives the semiconductor more free electrons (n-type) or more holes (p-type), so it conducts better.

Option Rectifying is changing alternating current into direct current. Option Smoothing is making a changing direct voltage steadier. Option Earthing is connecting a conductor to the ground.
""", "Book 3, page 498")

idea("easy", D, "What is the changing of alternating current into **direct** current called?",
     "Rectification", ["Amplification", "Induction", "Electrolysis"], "B", r"""
A diode lets the current pass in one direction only, so it can be used for **rectification**.

Option Amplification is making a signal larger. Option Induction is producing an e.m.f. by a changing magnetic flux. Option Electrolysis is a chemical change caused by a current in a liquid.
""", "Book 3, page 500")

idea("easy", D, "How must a battery be connected to a p-n junction diode so that it is **forward-biased**?",
     "Positive terminal to the p-side, negative terminal to the n-side", ["Positive terminal to the n-side, negative terminal to the p-side", "Both terminals to the p-side", "Both terminals to the n-side"], "C", r"""
The positive terminal pushes the holes from the p-side to the junction, and the negative terminal pushes the electrons from the n-side to it. The carriers **cross** the junction, so a large current flows.

Option Positive terminal to the n-side, negative terminal to the p-side is **reverse** bias. Option Both terminals to the p-side and Option Both terminals to the n-side do not put the junction in the circuit.
""", "Book 3, page 499")

idea("easy", T, "What are the three parts of a **junction transistor** called?",
     "Emitter, base and collector", ["Anode, cathode and grid", "Primary, secondary and core", "Live, neutral and earth"], "D", r"""
A transistor has a thin **base** between the **emitter** and the **collector**. It can be n-p-n or p-n-p.

Option Anode, cathode and grid are the parts of a triode valve. Option Primary, secondary and core are the parts of a transformer. Option Live, neutral and earth are the three wires of a mains cable.
""", "syllabus: transistors")

# ======================= MEDIUM =======================
idea("medium", S, "An atom of silicon has 4 outer electrons. A little arsenic, whose atoms have **5** outer electrons, is added to pure silicon. What is formed?",
     "An n-type semiconductor, because each arsenic atom gives a free electron", ["A p-type semiconductor, because each arsenic atom gives a hole", "An insulator, because all the electrons are now used", "A metal, because arsenic is a conductor"], "A", r"""
Four of the outer electrons of an arsenic atom form bonds with the silicon atoms round it. The **fifth** one is free to move, so there are extra electrons: n-type.

Option A p-type semiconductor, because each arsenic atom gives a hole needs an element with **3** outer electrons, such as boron. Option An insulator, because all the electrons are now used is wrong because the fifth electron is not used in a bond. Option A metal, because arsenic is a conductor is wrong because the crystal is still almost all silicon.
""", "Book 3, page 498")

idea("medium", D, "A lamp, a diode and a battery are in series, and the lamp is lit. The **diode** is then turned round. What happens?",
     "The lamp goes out", ["The lamp shines more brightly", "The lamp shines as before", "The lamp flashes on and off"], "B", r"""
The diode is now **reverse-biased**. Its resistance is very high, so almost no current flows.

Option The lamp shines more brightly is wrong because the current has fallen. Option The lamp shines as before is true if an ordinary resistor is turned round, because it conducts equally in both directions. Option The lamp flashes on and off is wrong because the battery gives a steady voltage.
""", "Book 3, pages 499-500")

calc("medium", D, "A diode carries 20 mA, and the p.d. across it is 0.7 V. It is in series with a resistor and a 9 V battery. What is the resistance of the **resistor**?",
     r"$415\ \Omega$", [r"$450\ \Omega$", r"$485\ \Omega$", r"$35\ \Omega$"], "C", r"""
1. P.d. across the resistor: $9 - 0.7 = 8.3\text{ V}$
2. $R = \dfrac{8.3}{0.020} = 415\ \Omega$

Option $450\ \Omega$ forgets the p.d. across the diode. Option $485\ \Omega$ adds 0.7 V instead of taking it away. Option $35\ \Omega$ is the resistance of the diode, $\dfrac{0.7}{0.020}$.
""", Q(415, "Ω"), [Q(450, "Ω"), Q(485, "Ω"), Q(35, "Ω")])

idea("medium", D, "An alternating voltage is connected to a **single** diode in series with a resistor. What does the current in the resistor look like?",
     "It flows during one half of each cycle only", ["It flows steadily all the time", "It flows one way and then the other", "It never flows"], "D", r"""
The diode conducts when it is forward-biased, which is during **one half** of each cycle. During the other half, it blocks the current. This is half-wave rectification.

Option It flows steadily all the time is true only of a steady supply such as a battery. Option It flows one way and then the other happens if there is no diode. Option It never flows is wrong because the diode conducts in one of the two directions.
""", "Book 3, page 500")

idea("medium", D, "Why is a large **capacitor** often connected across the output of a rectifier?",
     "To make the output voltage steadier", ["To change the output back to a.c.", "To stop the diode from conducting", "To make the output voltage fall to zero"], "A", r"""
The capacitor charges up when the voltage rises and gives back its charge when the voltage falls. This fills in the gaps and gives a **smoother** voltage.

Option To change the output back to a.c. is wrong because a capacitor can't reverse the direction. Option To stop the diode from conducting is wrong because the diode must conduct to charge the capacitor. Option To make the output voltage fall to zero is the opposite of what the capacitor does.
""", "applies Book 3, page 500")

calc("medium", T, "In a transistor, the emitter current is 5.00 mA and the collector current is 4.90 mA. What is the **base** current?",
     "0.10 mA", ["9.90 mA", "0.98 mA", "1.02 mA"], "B", r"""
The emitter current divides into the base current and the collector current:

$I_E = I_B + I_C$, so $I_B = 5.00 - 4.90 = 0.10\text{ mA}$

Option 9.90 mA adds the two currents. Option 0.98 mA has the number for the ratio $\dfrac{I_C}{I_E}$. Option 1.02 mA has the number for $\dfrac{I_E}{I_C}$.
""", Q(.1, "mA"), [Q(9.9, "mA"), Q(.98, "mA"), Q(5 / 4.9, "mA")], rounded=True)

calc("medium", T, r"A base current of $50\ \mu\text{A}$ gives a collector current of 4.0 mA in a transistor. What is the **current gain** (collector current ÷ base current)?",
     "80.0", ["0.1", "200.0", "12.5"], "C", r"""
Use the same unit for both: $4.0\text{ mA} = 4000\ \mu\text{A}$

$\dfrac{4000}{50} = 80.0$

Option 0.1 divides 4.0 by 50 without changing the units. Option 200.0 multiplies 4.0 by 50. Option 12.5 divides 50 by 4.0.
""", F(80), [F(4, 50), F(200), F(50, 4)], rounded=True)

idea("medium", S, "Why does a pure semiconductor conduct **better** when it is warm?",
     "Heat breaks some bonds, which gives more free electrons and holes", ["Heat makes the atoms stop vibrating", "Heat turns the atoms into positive ions that flow", "Heat removes the holes"], "D", r"""
When a bond breaks, an electron becomes free and leaves a hole. Both can carry current. More heat gives **more pairs** of electrons and holes.

Option Heat makes the atoms stop vibrating is wrong because heat makes them vibrate more. Option Heat turns the atoms into positive ions that flow is wrong because the atoms stay in their places in the crystal. Option Heat removes the holes is wrong because heat makes more of them.
""", "Book 3, pages 497-498")

idea("medium", D, "A **full-wave** rectifier uses four diodes, and a half-wave rectifier uses one. What is the advantage of the full-wave rectifier?",
     "It uses both halves of each a.c. cycle", ["It gives alternating current", "It needs no a.c. supply", "It works without any diode conducting"], "A", r"""
The four diodes are connected so that the current in the load has the same direction in **both** halves of the cycle. No half is wasted, and the output is easier to smooth.

Option It gives alternating current is wrong because a rectifier gives direct current. Option It needs no a.c. supply is wrong because it changes a.c. into d.c. Option It works without any diode conducting is wrong because two diodes conduct at any time.
""", "applies Book 3, page 500")

idea("medium", S, "What is a **hole** in a semiconductor?",
     "A place in a bond from which an electron is missing", ["A small space drilled into the crystal", "A proton that moves through the crystal", "An atom that has fallen out of the crystal"], "B", r"""
When an electron leaves a bond, it leaves an empty place. An electron from the next atom can fill it, so the empty place **moves** as if it were a positive charge.

Option A small space drilled into the crystal is wrong because the crystal is not cut. Option A proton that moves through the crystal is wrong because protons stay in the nuclei. Option An atom that has fallen out of the crystal is wrong because all the atoms stay in place.
""", "Book 3, page 498")

idea("medium", D, "What is an advantage of a **p-n junction diode** over a diode valve?",
     "It needs no heater to supply electrons", ["It lets current flow in both directions", "It must be kept in a vacuum", "It needs a very high voltage to work"], "C", r"""
A valve needs a hot filament to give out electrons. In a junction diode, the charge carriers are **already** in the crystal, so it works at once and wastes less energy.

Option It lets current flow in both directions is wrong because both kinds of diode conduct in one direction only. Option It must be kept in a vacuum and Option It needs a very high voltage to work are true of a valve, not of a junction diode.
""", "Book 3, page 500")

# ======================= HARD =======================
idea("hard", S, "A piece of **p-type** silicon has many more holes than free electrons. What is its total electric charge?",
     "Zero", ["Positive", "Negative", "Positive when warm and negative when cold"], "D", r"""
The silicon atoms and the boron atoms are all **neutral** when they are mixed. No charge is added or taken away, so the whole crystal is neutral. The name p-type tells us only which carriers can move.

Option Positive takes the holes as extra charge, but each is balanced by a negative boron ion in the crystal. Option Negative is wrong for the same reason. Option Positive when warm and negative when cold is wrong because heat makes electrons and holes in equal numbers.
""", "applies Book 3, page 499")

calc("hard", D, r"""The table shows the current in a diode at two voltages.

| P.d. (V) | Current (mA) |
|---|---|
| 0.60 | 2 |
| 0.70 | 20 |

By how much does the **resistance** of the diode fall between the two readings?""",
     r"$265.0\ \Omega$", [r"$35.0\ \Omega$", r"$5.6\ \Omega$", r"$335.0\ \Omega$"], "A", r"""
Resistance is p.d. divided by current:

1. At 0.60 V: $\dfrac{0.60}{0.002} = 300\ \Omega$
2. At 0.70 V: $\dfrac{0.70}{0.020} = 35\ \Omega$
3. Fall: $300 - 35 = 265.0\ \Omega$

The resistance is not constant, so a diode does **not** obey Ohm's law.

Option $35.0\ \Omega$ is the resistance at 0.70 V. Option $5.6\ \Omega$ divides the change in p.d. by the change in current. Option $335.0\ \Omega$ adds the two resistances.
""", Q(265, "Ω"), [Q(35, "Ω"), Q(.1 / .018, "Ω"), Q(335, "Ω")], rounded=True)

calc("hard", D, "A 12 V **r.m.s.** supply is connected to a diode in series with a resistor. The p.d. across the diode is 0.7 V when it conducts. What is the **peak** voltage across the resistor?",
     "16.3 V", ["17.0 V", "11.3 V", "17.7 V"], "B", r"""
1. Peak supply voltage: $12 \times \sqrt{2} = 17.0\text{ V}$
2. Take away the p.d. across the diode: $17.0 - 0.7 = 16.3\text{ V}$

Option 17.0 V forgets the diode. Option 11.3 V uses the r.m.s. value in place of the peak value. Option 17.7 V adds 0.7 V instead of taking it away.
""", Q(12 * math.sqrt(2) - .7, "V"), [Q(12 * math.sqrt(2), "V"), Q(11.3, "V"), Q(12 * math.sqrt(2) + .7, "V")], rounded=True)

calc("hard", T, r"A transistor has a current gain of 100. There is a $2\text{ k}\Omega$ resistor in the collector circuit. The base current changes by $20\ \mu\text{A}$. By how much does the p.d. across the resistor change?",
     "4.00 V", ["0.04 V", "2.00 V", "40.00 V"], "C", r"""
1. Change in collector current: $100 \times 20\ \mu\text{A} = 2000\ \mu\text{A} = 2\text{ mA}$
2. Change in p.d.: $0.002 \times 2000 = 4.00\text{ V}$

A tiny change in the base current gives a **large** change in voltage. This is how a transistor amplifies.

Option 0.04 V forgets the current gain. Option 2.00 V has the number for the current in mA. Option 40.00 V makes a mistake of 10 with the units.
""", Q(4, "V"), [Q(.04, "V"), Q(2, "V"), Q(40, "V")])

idea("hard", D, r"Two lamps, $L_1$ and $L_2$, are in **parallel** across a battery. Each has its own diode in series, but the two diodes point in opposite directions. Only $L_1$ is lit. The battery is then turned round. What happens?",
     r"$L_2$ lights and $L_1$ goes out", ["Both lamps light", "Both lamps go out", r"$L_1$ stays lit and $L_2$ stays out"], "D", r"""
Turning the battery round changes the bias of **both** diodes. The diode of $L_2$ is now forward-biased, and that of $L_1$ is reverse-biased.

Option Both lamps light would need both diodes to point the same way. Option Both lamps go out is wrong because one of the two diodes always conducts. Option $L_1$ stays lit and $L_2$ stays out forgets that a diode conducts in one direction only.
""", "applies Book 3, pages 499-500")

idea("hard", S, r"What does a crystal of **pure** silicon behave like at a temperature close to absolute zero ($0\text{ K}$)?",
     "An insulator", ["A good conductor", "An n-type semiconductor", "A magnet"], "A", r"""
At this temperature, all the outer electrons are held firmly in bonds. There are **no** free electrons and no holes, so no current can flow.

Option A good conductor is what a pure metal is at low temperatures. Option An n-type semiconductor needs an added element that gives extra electrons. Option A magnet is wrong because silicon is not a magnetic material.
""", "Book 3, page 497")

calc("hard", D, "A 50 Hz supply is connected to a **full-wave** rectifier. How many times does the output voltage reach its peak each second?",
     "100", ["50", "25", "200"], "B", r"""
Each cycle has two halves. A full-wave rectifier turns both halves the **same way**, so there are 2 peaks in each cycle:

$2 \times 50 = 100$

Option 50 is right for a **half-wave** rectifier. Option 25 divides by 2 instead of multiplying. Option 200 counts 4 peaks in each cycle, one for each diode, but the diodes conduct in pairs.
""", F(100), [F(50), F(25), F(200)])

paper.write(sys.argv[1])
