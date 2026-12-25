r"""SS3 Electric field and capacitors questions (New School Physics, Book 3, Chapter 3, pages 383-392).

Original questions that follow the chapter. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss3-electric-field-and-capacitors.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q  # also puts mcq.py on the path
from mcq import Ratio

paper = Paper("Electrostatics")
calc, idea = paper.calc, paper.idea
E, V, C = "Coulomb's law and electric field", "Electric potential", "Capacitors"
K = 9e9

# ======================= EASY =======================
calc("easy", E, r"A charge of $2\ \mu\text{C}$ experiences a force of 0.006 N in an electric field. What is the strength of the field?",
     "3000 N/C", ["0.003 N/C", "0.012 N/C", "0.00033 N/C"], "A", r"""
$E = \dfrac{F}{q} = \dfrac{0.006}{2 \times 10^{-6}} = 3000\text{ N/C}$

Option 0.003 N/C takes the charge as 2 C. Option 0.012 N/C multiplies by 2 C. Option 0.00033 N/C divides the charge by the force.
""", Q(.006 / 2e-6, "N/C"), [Q(.003, "N/C"), Q(.012, "N/C"), Q(2e-6 / .006, "N/C")], rounded=True)

idea("easy", C, "What does a **capacitor** do in a circuit?",
     "It stores charge", ["It makes charge", "It measures current", "It changes a.c. to d.c."], "B", r"""
A capacitor has two metal plates with an insulator between them. It **stores charge** on the plates, and so it stores energy.

Option It makes charge is wrong because a battery or a generator only moves charge to its plates. Option It measures current is the work of an ammeter. Option It changes a.c. to d.c. is the work of a rectifier.
""", "Book 3, page 388")

calc("easy", C, r"A $4\ \mu\text{F}$ capacitor is connected to a 50 V supply. What charge does it store?",
     r"$200\ \mu\text{C}$", [r"$12.5\ \mu\text{C}$", r"$0.08\ \mu\text{C}$", r"$5000\ \mu\text{C}$"], "C", r"""
$Q = CV = 4 \times 10^{-6} \times 50 = 200 \times 10^{-6}\text{ C} = 200\ \mu\text{C}$

Option $12.5\ \mu\text{C}$ divides the voltage by the capacitance. Option $0.08\ \mu\text{C}$ divides the capacitance by the voltage. Option $5000\ \mu\text{C}$ uses $\dfrac{1}{2}CV^2$, which is the formula for energy.
""", Q(200, "μC"), [Q(12.5, "μC"), Q(.08, "μC"), Q(5000, "μC")])

calc("easy", C, r"Capacitors of $4\ \mu\text{F}$ and $12\ \mu\text{F}$ are connected in **parallel**. What is their combined capacitance?",
     r"$16\ \mu\text{F}$", [r"$3\ \mu\text{F}$", r"$8\ \mu\text{F}$", r"$48\ \mu\text{F}$"], "D", r"""
In parallel, capacitances **add**:

$4 + 12 = 16\ \mu\text{F}$

Option $3\ \mu\text{F}$ is their value in **series**. The rules are the opposite of those for resistors. Option $8\ \mu\text{F}$ takes the average. Option $48\ \mu\text{F}$ multiplies.
""", Q(16, "μF"), [Q(3, "μF"), Q(8, "μF"), Q(48, "μF")])

idea("easy", E, "What does the direction of an electric field at a point tell us?",
     "The direction of the force on a positive charge there", ["The direction of the force on an electron there", "The direction to the nearest positive charge", "The direction in which the voltage rises"], "A", r"""
By agreement, the field points the way a small **positive** charge would be pushed.

Option The direction of the force on an electron there is the opposite, because an electron is negative. Option The direction to the nearest positive charge is wrong because the field points **away** from positive charges. Option The direction in which the voltage rises is wrong because the field points from high potential to low potential.
""", "Book 3, page 385")

calc("easy", E, "Two small charged balls repel each other with a force of 0.90 N. The distance between them is made **3 times** as large. What is the force now?",
     "0.10 N", ["0.30 N", "2.70 N", "8.10 N"], "B", r"""
$F \propto \dfrac{1}{r^2}$, so the force is $3^2 = 9$ times smaller:

$\dfrac{0.90}{9} = 0.10\text{ N}$

Option 0.30 N forgets to square the 3. Option 2.70 N and Option 8.10 N make the force larger, but it gets **weaker** as the balls move apart.
""", Q(.1, "N"), [Q(.3, "N"), Q(2.7, "N"), Q(8.1, "N")])

idea("easy", V, "One volt is the same as one …",
     "joule per coulomb", ["newton per coulomb", "coulomb per joule", "joule per second"], "C", r"""
Potential difference is the work done on each **unit charge**: $V = \dfrac{W}{Q}$. So $1\text{ V} = 1\text{ J/C}$.

Option newton per coulomb is a unit of electric **field** strength. Option coulomb per joule turns the fraction upside down. Option joule per second is the watt, the unit of power.
""", "Book 3, page 387")

idea("easy", C, "What is the insulating material between the plates of a capacitor called?",
     "The dielectric", ["The electrolyte", "The electrode", "The shunt"], "D", r"""
The insulator, such as air, paper or mica, is the **dielectric**. It keeps the plates apart and also raises the capacitance.

Option The electrolyte is a liquid that conducts, as in a cell. Option The electrode is a conductor through which current enters or leaves a liquid. Option The shunt is a small resistor that changes a galvanometer into an ammeter.
""", "Book 3, page 388")

# ======================= MEDIUM =======================
calc("medium", E, r"Point charges of $3\ \mu\text{C}$ and $4\ \mu\text{C}$ are 0.30 m apart in a vacuum. What is the force between them? $\left(\dfrac{1}{4\pi\varepsilon_0} = 9.0 \times 10^9\text{ N m}^2\text{ C}^{-2}\right)$",
     "1.20 N", ["0.36 N", "0.11 N", "0.70 N"], "A", r"""
$F = \dfrac{1}{4\pi\varepsilon_0} \times \dfrac{q_1q_2}{r^2} = \dfrac{9.0 \times 10^9 \times 3 \times 10^{-6} \times 4 \times 10^{-6}}{0.30^2} = 1.20\text{ N}$

Option 0.36 N forgets to square the distance. Option 0.11 N forgets to divide by the distance. Option 0.70 N adds the charges instead of multiplying them.
""", Q(K * 12e-12 / .09, "N"), [Q(K * 12e-12 / .3, "N"), Q(K * 12e-12, "N"), Q(K * 7e-12 / .09, "N")], rounded=True)

calc("medium", C, r"Capacitors of $6\ \mu\text{F}$ and $3\ \mu\text{F}$ are connected in **series**. What is their combined capacitance?",
     r"$2\ \mu\text{F}$", [r"$9\ \mu\text{F}$", r"$4.5\ \mu\text{F}$", r"$0.5\ \mu\text{F}$"], "B", r"""
$\dfrac{1}{C} = \dfrac{1}{6} + \dfrac{1}{3} = \dfrac{3}{6} = \dfrac{1}{2}$

$C = 2\ \mu\text{F}$

Option $9\ \mu\text{F}$ adds them, which is right for **parallel**. Option $4.5\ \mu\text{F}$ takes the average. Option $0.5\ \mu\text{F}$ forgets to turn $\dfrac{1}{2}$ upside down.
""", Q(2, "μF"), [Q(9, "μF"), Q(4.5, "μF"), Q(.5, "μF")])

calc("medium", V, "Two parallel metal plates are 2 cm apart. The potential difference between them is 600 V. What is the electric field strength between the plates?",
     "30,000 V/m", ["1200 V/m", "300 V/m", "12 V/m"], "C", r"""
$E = \dfrac{V}{d} = \dfrac{600}{0.02} = 30\,000\text{ V/m}$

Option 1200 V/m multiplies 600 by 2. Option 300 V/m leaves the distance in centimetres. Option 12 V/m multiplies 600 by 0.02.
""", Q(30000, "V/m"), [Q(1200, "V/m"), Q(300, "V/m"), Q(12, "V/m")])

calc("medium", V, r"A charge of $5\ \mu\text{C}$ is moved between two points. The potential difference between the points is 400 V. How much work is done?",
     "2.0 mJ", ["1.0 mJ", "2000.0 mJ", "80.0 mJ"], "D", r"""
$W = QV = 5 \times 10^{-6} \times 400 = 2.0 \times 10^{-3}\text{ J} = 2.0\text{ mJ}$

Option 1.0 mJ uses $\dfrac{1}{2}QV$, which is for the energy in a capacitor. Option 2000.0 mJ takes a microcoulomb as $10^{-3}\text{ C}$. Option 80.0 mJ divides 400 by 5.
""", Q(2, "mJ"), [Q(1, "mJ"), Q(2000, "mJ"), Q(80, "mJ")])

calc("medium", C, r"A $20\ \mu\text{F}$ capacitor is charged to 200 V. How much energy does it store?",
     "0.400 J", ["0.800 J", "0.002 J", "0.004 J"], "A", r"""
$W = \dfrac{1}{2}CV^2 = \dfrac{1}{2} \times 20 \times 10^{-6} \times 200^2 = 0.400\text{ J}$

Option 0.800 J forgets the $\dfrac{1}{2}$. Option 0.002 J forgets to square the voltage. Option 0.004 J is $CV$, which is the **charge** in coulombs.
""", Q(.4, "J"), [Q(.8, "J"), Q(.002, "J"), Q(.004, "J")])

idea("medium", C, "The plates of a parallel-plate capacitor are moved until they are **twice** as far apart. What happens to the capacitance?",
     "It is halved", ["It is doubled", "It does not change", "It becomes one-quarter as large"], "B", r"""
Capacitance is proportional to the area of the plates and **inversely** proportional to the distance between them. Twice the distance gives half the capacitance.

Option It is doubled is what happens if the **area** is doubled. Option It does not change is wrong because the distance matters. Option It becomes one-quarter as large would be an inverse **square**, which is true of the force between charges.
""", "Book 3, page 388")

calc("medium", V, r"What is the electric potential at a point 0.12 m from a charge of $4 \times 10^{-9}\text{ C}$? $\left(\dfrac{1}{4\pi\varepsilon_0} = 9.0 \times 10^9\text{ N m}^2\text{ C}^{-2}\right)$",
     "300 V", ["2500 V", "4 V", "36 V"], "C", r"""
$V = \dfrac{1}{4\pi\varepsilon_0} \times \dfrac{q}{r} = \dfrac{9.0 \times 10^9 \times 4 \times 10^{-9}}{0.12} = 300\text{ V}$

Option 2500 V divides by $r^2$, which gives the field strength. Option 4 V multiplies by 0.12. Option 36 V forgets to divide by the distance.
""", Q(K * 4e-9 / .12, "V"), [Q(K * 4e-9 / .0144, "V"), Q(36 * .12, "V"), Q(36, "V")], rounded=True)

idea("medium", V, "How much work is done in moving a charge from one point to another at the **same** potential?",
     "None", ["It depends on the path taken", "It depends on the distance between the points", "It is always positive"], "D", r"""
$W = Q \times \text{potential difference}$. The potential difference is zero, so **no** work is done overall.

Option It depends on the path taken is wrong because work in an electrostatic field does not depend on the path. Option It depends on the distance between the points is wrong because only the difference in potential matters. Option It is always positive is wrong because the work is zero.
""", "Book 3, page 387")

calc("medium", C, r"Capacitors of $3\ \mu\text{F}$ and $6\ \mu\text{F}$ are joined in series to a 90 V battery. What is the potential difference across the $3\ \mu\text{F}$ capacitor?",
     "60 V", ["30 V", "45 V", "90 V"], "A", r"""
1. Combined: $\dfrac{3 \times 6}{3 + 6} = 2\ \mu\text{F}$
2. Charge on each: $2 \times 90 = 180\ \mu\text{C}$
3. $V = \dfrac{Q}{C} = \dfrac{180}{3} = 60\text{ V}$

Option 30 V is the p.d. across the $6\ \mu\text{F}$ capacitor. In series, the **smaller** capacitor has the larger share. Option 45 V shares the voltage equally. Option 90 V is the p.d. across both together.
""", Q(60, "V"), [Q(30, "V"), Q(45, "V"), Q(90, "V")])

calc("medium", E, r"What is the electric field strength at a point 0.30 m from a charge of $2\ \mu\text{C}$ in a vacuum? $\left(\dfrac{1}{4\pi\varepsilon_0} = 9.0 \times 10^9\text{ N m}^2\text{ C}^{-2}\right)$",
     r"$2.0 \times 10^5\text{ N/C}$", [r"$6.0 \times 10^4\text{ N/C}$", r"$1.8 \times 10^4\text{ N/C}$", r"$5.4 \times 10^3\text{ N/C}$"], "B", r"""
$E = \dfrac{1}{4\pi\varepsilon_0} \times \dfrac{q}{r^2} = \dfrac{9.0 \times 10^9 \times 2 \times 10^{-6}}{0.30^2} = 2.0 \times 10^5\text{ N/C}$

Option $6.0 \times 10^4\text{ N/C}$ forgets to square the distance. Option $1.8 \times 10^4\text{ N/C}$ forgets to divide by it. Option $5.4 \times 10^3\text{ N/C}$ multiplies by the distance.
""", Q(1.8e4 / .09, "N/C"), [Q(1.8e4 / .3, "N/C"), Q(1.8e4, "N/C"), Q(1.8e4 * .3, "N/C")])

idea("medium", E, "Why can two electric lines of force **never cross**?",
     "The field would have two directions at the point where they cross", ["The lines are real wires that repel each other", "The field is always the same size everywhere", "Lines of force are always straight"], "C", r"""
A line of force shows the direction of the field at each point. If two lines crossed, the field there would point **two ways at once**, which is impossible.

Option The lines are real wires that repel each other is wrong because the lines are imaginary. Option The field is always the same size everywhere is wrong because the field is stronger where the lines are closer. Option Lines of force are always straight is wrong because the lines between two charges are curved.
""", "Book 3, page 385")

# ======================= HARD =======================
calc("hard", E, r"Charges of $+9\ \mu\text{C}$ and $+4\ \mu\text{C}$ are 50 cm apart. How far from the $9\ \mu\text{C}$ charge, on the line between them, is the electric field **zero**?",
     "30.0 cm", ["20.0 cm", "25.0 cm", "34.6 cm"], "D", r"""
Let the distance from the $9\ \mu\text{C}$ charge be $x$. The two fields are equal and opposite:

$\dfrac{9}{x^2} = \dfrac{4}{(50 - x)^2}$

$\dfrac{3}{x} = \dfrac{2}{50 - x}$

$150 - 3x = 2x$, so $x = 30.0\text{ cm}$

Option 20.0 cm is the distance from the $4\ \mu\text{C}$ charge. Option 25.0 cm is halfway, where the larger charge has the stronger field. Option 34.6 cm divides the distance in the ratio $9 : 4$ and forgets the square root.
""", Q(30, "cm"), [Q(20, "cm"), Q(25, "cm"), Q(50 * 9 / 13, "cm")], rounded=True)

calc("hard", C, r"A $10\ \mu\text{F}$ capacitor is charged to 100 V and taken off the supply. It is then connected across an uncharged $40\ \mu\text{F}$ capacitor. What is the potential difference across them now?",
     "20 V", ["100 V", "25 V", "50 V"], "A", r"""
The **charge** is shared but does not change in total:

1. $Q = 10 \times 100 = 1000\ \mu\text{C}$
2. The capacitors are now in parallel: $C = 10 + 40 = 50\ \mu\text{F}$
3. $V = \dfrac{1000}{50} = 20\text{ V}$

Option 100 V takes the voltage as unchanged, but there is no supply to keep it up. Option 25 V puts all the charge on the $40\ \mu\text{F}$ capacitor. Option 50 V shares the voltage equally.
""", Q(20, "V"), [Q(100, "V"), Q(25, "V"), Q(50, "V")])

calc("hard", V, r"An electron starts from rest and moves through a potential difference of 500 V. What speed does it reach? (Charge of electron $= 1.6 \times 10^{-19}\text{ C}$, mass of electron $= 9.1 \times 10^{-31}\text{ kg}$)",
     r"$1.3 \times 10^7\text{ m/s}$", [r"$9.4 \times 10^6\text{ m/s}$", r"$1.8 \times 10^{14}\text{ m/s}$", r"$1.9 \times 10^7\text{ m/s}$"], "B", r"""
The work done by the field becomes kinetic energy: $eV = \dfrac{1}{2}mv^2$

$v = \sqrt{\dfrac{2eV}{m}} = \sqrt{\dfrac{2 \times 1.6 \times 10^{-19} \times 500}{9.1 \times 10^{-31}}} = 1.3 \times 10^7\text{ m/s}$

Option $9.4 \times 10^6\text{ m/s}$ forgets the 2. Option $1.8 \times 10^{14}\text{ m/s}$ forgets the square root, and it is faster than light. Option $1.9 \times 10^7\text{ m/s}$ uses 4 in place of 2.
""", Q(math.sqrt(1.6e-16 / 9.1e-31), "m/s"), [Q(math.sqrt(.8e-16 / 9.1e-31), "m/s"), Q(1.6e-16 / 9.1e-31, "m/s"), Q(math.sqrt(3.2e-16 / 9.1e-31), "m/s")], rounded=True)

calc("hard", V, r"A tiny charged drop of oil of weight $8.0 \times 10^{-15}\text{ N}$ stays at rest between two horizontal plates 1.0 cm apart. The potential difference between the plates is 100 V. How many extra electrons does the drop carry? (Charge of electron $= 1.6 \times 10^{-19}\text{ C}$)",
     "5", ["500", "50", "8"], "C", r"""
1. Field: $E = \dfrac{V}{d} = \dfrac{100}{0.01} = 1.0 \times 10^4\text{ V/m}$
2. The electric force balances the weight: $qE = 8.0 \times 10^{-15}$, so $q = 8.0 \times 10^{-19}\text{ C}$
3. $\dfrac{8.0 \times 10^{-19}}{1.6 \times 10^{-19}} = 5$ electrons

Option 500 takes the distance as 1 m. Option 50 takes 1.0 cm as 0.1 m. Option 8 reads the number from the charge, $8.0 \times 10^{-19}\text{ C}$, without dividing by the charge of one electron.
""", F(8, 10**15) / 10**4 / F("1.6e-19"), [F(8, 10**15) / 100 / F("1.6e-19"), F(8, 10**15) / 1000 / F("1.6e-19"), F(8)])

calc("hard", C, r"Capacitors of $5\ \mu\text{F}$ and $7\ \mu\text{F}$ are in parallel. This pair is in series with a $6\ \mu\text{F}$ capacitor across a 60 V battery. What charge does the battery supply?",
     r"$240\ \mu\text{C}$", [r"$1080\ \mu\text{C}$", r"$720\ \mu\text{C}$", r"$360\ \mu\text{C}$"], "D", r"""
1. The parallel pair: $5 + 7 = 12\ \mu\text{F}$
2. In series with $6\ \mu\text{F}$: $\dfrac{12 \times 6}{12 + 6} = 4\ \mu\text{F}$
3. $Q = CV = 4 \times 60 = 240\ \mu\text{C}$

Option $1080\ \mu\text{C}$ adds all three, as if they were all in parallel. Option $720\ \mu\text{C}$ uses only the parallel pair. Option $360\ \mu\text{C}$ uses only the $6\ \mu\text{F}$ capacitor.
""", Q(240, "μC"), [Q(1080, "μC"), Q(720, "μC"), Q(360, "μC")])

calc("hard", E, r"At a point, one charge gives an electric field of 300 N/C to the east. Another gives a field of 400 N/C to the north. What force acts on a charge of $2\ \mu\text{C}$ placed at the point?",
     "1.0 mN", ["1.4 mN", "0.2 mN", "0.5 mN"], "A", r"""
1. The fields are vectors at right angles: $E = \sqrt{300^2 + 400^2} = 500\text{ N/C}$
2. $F = qE = 2 \times 10^{-6} \times 500 = 1.0 \times 10^{-3}\text{ N} = 1.0\text{ mN}$

Option 1.4 mN adds the fields as if they were in the same direction. Option 0.2 mN subtracts them as if they were opposite. Option 0.5 mN takes the charge as $1\ \mu\text{C}$.
""", Q(1, "mN"), [Q(1.4, "mN"), Q(.2, "mN"), Q(.5, "mN")])

idea("hard", C, "A capacitor stays **connected to a battery** while its plates are pulled farther apart. What happens to the charge on the plates?",
     "It decreases, because the capacitance falls and the voltage stays the same", ["It increases, because the plates attract each other less", "It stays the same, because charge can't be lost", "It decreases, because the voltage of the battery falls"], "B", r"""
The battery keeps the **voltage** the same. Moving the plates apart makes the capacitance smaller. So $Q = CV$ becomes smaller, and some charge flows back to the battery.

Option It increases, because the plates attract each other less is wrong because a smaller capacitance holds less charge. Option It stays the same, because charge can't be lost is true only if the capacitor is **not** connected to anything. Option It decreases, because the voltage of the battery falls is wrong because the battery keeps its voltage.
""", "applies Book 3, page 388")

paper.write(sys.argv[1])
