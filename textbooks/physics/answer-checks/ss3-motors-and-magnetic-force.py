r"""SS3 Motors and magnetic force questions (New School Physics, Book 3, sections 6.7 and 7.1-7.5, pages 431-441).

Original questions that follow the chapter. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss3-motors-and-magnetic-force.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q  # also puts mcq.py on the path
from mcq import Ratio

paper = Paper("Magnetism and Electromagnetism")
calc, idea = paper.calc, paper.idea
C, V = "Force on a current-carrying conductor", "Force on a moving charge"

def sind(a): return math.sin(math.radians(a))
def cosd(a): return math.cos(math.radians(a))
def tand(a): return math.tan(math.radians(a))



# ======================= EASY =======================
calc("easy", C, r"A wire 0.5 m long carries a current of 3 A at right angles to a magnetic field of 0.2 T. What force acts on it?",
     "0.30 N", ["0.60 N", "1.20 N", "0.10 N"], "A", r"""
$F = BIl = 0.2 \times 3 \times 0.5 = 0.30\text{ N}$

Option 0.60 N leaves out the length. Option 1.20 N divides by the length instead of multiplying. Option 0.10 N leaves out the current.
""", Q(.3, "N"), [Q(.6, "N"), Q(1.2, "N"), Q(.1, "N")])

idea("easy", C, "What is the main energy change in an electric **motor**?",
     "Electrical energy to mechanical energy", ["Mechanical energy to electrical energy", "Chemical energy to electrical energy", "Electrical energy to light energy"], "B", r"""
A current flows in the coil, and the magnetic force **turns** it. So electrical energy becomes mechanical energy.

Option Mechanical energy to electrical energy is the change in a **generator**. Option Chemical energy to electrical energy is the change in a cell. Option Electrical energy to light energy is the change in a lamp.
""", "Book 3, page 439")

idea("easy", C, "In Fleming's **left-hand** rule, the thumb shows the direction of the motion and the second finger that of the current. What does the **first finger** show?",
     "The magnetic field", ["The weight of the wire", "The e.m.f. of the battery", "The friction on the wire"], "C", r"""
**F**irst finger: **F**ield. Se**c**ond finger: **C**urrent. Thu**m**b: **M**otion.

Option The weight of the wire, Option The e.m.f. of the battery and Option The friction on the wire are not part of the rule.
""", "Book 3, page 437")

idea("easy", C, "Two long parallel wires carry currents in the **same** direction. What do the wires do?",
     "They attract each other", ["They repel each other", "They have no effect on each other", "They turn until they cross at right angles"], "D", r"""
Between the wires, the two magnetic fields are in opposite directions and weaken each other. The stronger fields outside push the wires **together**.

Option They repel each other happens when the currents are in **opposite** directions. Option They have no effect on each other is wrong because each wire lies in the field of the other. Option They turn until they cross at right angles is wrong because they are already parallel, with the currents in the same direction.
""", "Book 3, page 438")

idea("easy", V, "An electron is **at rest** in a strong magnetic field. What force does the magnetic field put on it?",
     "No force", ["A force along the field", "A force opposite to the field", "A force at right angles to the field"], "A", r"""
$F = qvB\sin\theta$. The speed $v$ is zero, so the force is **zero**. A magnetic field acts only on a **moving** charge.

Option A force along the field and Option A force opposite to the field are true of an electric field acting on a charge. Option A force at right angles to the field is right only if the electron moves across the field.
""", "Book 3, page 431")

idea("easy", C, "Which part of a simple d.c. motor **reverses** the current in the coil at every half turn?",
     "The split-ring commutator", ["The field magnet", "The carbon brushes", "The axle"], "B", r"""
The two halves of the **split ring** change over from one brush to the other at every half turn. This reverses the current in the coil and keeps it turning the same way.

Option The field magnet provides the magnetic field. Option The carbon brushes only carry the current to the split ring. Option The axle holds the coil as it turns.
""", "Book 3, page 439")

calc("easy", V, r"A charge of $2.0 \times 10^{-6}\text{ C}$ moves at 500 m/s at right angles to a magnetic field of 0.3 T. What force acts on it?",
     r"$3.0 \times 10^{-4}\text{ N}$", [r"$1.0 \times 10^{-3}\text{ N}$", r"$6.0 \times 10^{-7}\text{ N}$", r"$1.5 \times 10^{2}\text{ N}$"], "C", r"""
$F = qvB = 2.0 \times 10^{-6} \times 500 \times 0.3 = 3.0 \times 10^{-4}\text{ N}$

Option $1.0 \times 10^{-3}\text{ N}$ leaves out the field. Option $6.0 \times 10^{-7}\text{ N}$ leaves out the speed. Option $1.5 \times 10^{2}\text{ N}$ leaves out the charge.
""", Q(3e-4, "N"), [Q(1e-3, "N"), Q(6e-7, "N"), Q(150, "N")])

idea("easy", C, "Which of these works because of the **force on a current in a magnetic field**?",
     "A moving-coil loudspeaker", ["An electric iron", "A filament lamp", "A dry cell"], "D", r"""
In a loudspeaker, the current flows in a coil that sits in the field of a magnet. The **force** on the coil moves the paper cone in and out.

Option An electric iron and Option A filament lamp use the heating effect of a current. Option A dry cell uses a chemical change to produce an e.m.f.
""", "applies Book 3, pages 436-437")

# ======================= MEDIUM =======================
calc("medium", C, r"A wire 0.6 m long carries a current of 5 A. It makes an angle of $30^\circ$ with a magnetic field of 0.4 T. What force acts on it?",
     "0.60 N", ["1.20 N", "1.04 N", "0.30 N"], "A", r"""
$F = BIl\sin\theta = 0.4 \times 5 \times 0.6 \times \sin 30^\circ = 0.60\text{ N}$

Option 1.20 N leaves out the angle, which is right only for $90^\circ$. Option 1.04 N uses the cosine. Option 0.30 N halves the force twice.
""", Q(1.2 * sind(30), "N"), [Q(1.2, "N"), Q(1.2 * cosd(30), "N"), Q(.3, "N")], rounded=True)

calc("medium", C, r"A straight wire is 0.20 m long and has a mass of 3 g. It is horizontal, at right angles to a horizontal magnetic field of 0.05 T. What current makes the magnetic force **hold up** the wire? (Take $g = 10\text{ m/s}^2$)",
     "3.0 A", ["0.3 A", "0.6 A", "0.1 A"], "B", r"""
The magnetic force must equal the weight:

$BIl = mg$

$I = \dfrac{mg}{Bl} = \dfrac{0.003 \times 10}{0.05 \times 0.20} = \dfrac{0.03}{0.01} = 3.0\text{ A}$

Option 0.3 A uses the mass instead of the weight. Option 0.6 A leaves out the length. Option 0.1 A multiplies by the length instead of dividing.
""", Q(3, "A"), [Q(.3, "A"), Q(.6, "A"), Q(.12, "A")], rounded=True)

idea("medium", C, "The force on a wire in a magnetic field points upwards. The current **and** the field are both reversed. What happens to the force?",
     "It still points upwards", ["It points downwards", "It becomes zero", "It points along the wire"], "C", r"""
Reversing the current reverses the force. Reversing the field reverses it **again**. Two reversals bring it back to its first direction.

Option It points downwards is right if only **one** of the two is reversed. Option It becomes zero is wrong because the current and the field are still there. Option It points along the wire is impossible because the force is always at right angles to the wire.
""", "applies Book 3, page 437")

idea("medium", C, "The poles of the magnet in a moving-coil galvanometer are **curved**, and there is a soft-iron cylinder inside the coil. What is the purpose?",
     "To make the field radial, so that the scale is uniform", ["To make the instrument light to carry", "To let the coil turn round and round", "To let the instrument read alternating current"], "D", r"""
The curved poles and the iron cylinder make the field lines point along the **radii**. The sides of the coil then always cut the same field, so the deflection is proportional to the current.

Option To make the instrument light to carry is wrong because iron makes it heavier. Option To let the coil turn round and round is wrong because the springs stop the coil after a small turn. Option To let the instrument read alternating current is wrong because this needs a rectifier.
""", "Book 3, page 440")

idea("medium", C, "Which change makes a moving-coil galvanometer **more sensitive**?",
     "Weaker hair springs", ["A weaker magnet", "Fewer turns on the coil", "A coil of smaller area"], "A", r"""
A sensitive galvanometer turns through a large angle for a small current. **Weaker springs** resist the turning less, so the coil turns farther.

Option A weaker magnet, Option Fewer turns on the coil and Option A coil of smaller area all make the turning effect **smaller**, so the galvanometer is less sensitive.
""", "Book 3, page 440")

calc("medium", C, "A magnetic field puts a force of 0.8 N on a wire at right angles to it. The current is made **3 times** as large, and the length of wire in the field is **halved**. What is the new force?",
     "1.2 N", ["2.4 N", "4.8 N", "0.5 N"], "B", r"""
$F = BIl$, so the force is multiplied by $3 \times \dfrac{1}{2} = 1.5$:

$0.8 \times 1.5 = 1.2\text{ N}$

Option 2.4 N forgets that the length is halved. Option 4.8 N doubles for the length instead of halving. Option 0.5 N turns 1.5 upside down.
""", Q(1.2, "N"), [Q(2.4, "N"), Q(4.8, "N"), Q(.8 / 1.5, "N")], rounded=True)

idea("medium", V, "A **proton** moves towards the east in a magnetic field that points towards the north. In which direction is the force on it?",
     "Vertically upwards", ["Vertically downwards", "Towards the south", "Towards the west"], "C", r"""
Use Fleming's left-hand rule. A proton is positive, so the current is towards the east. With the first finger north and the second finger east, the thumb points **up**.

Option Vertically downwards is right for an **electron**, or if the right hand is used. Option Towards the south and Option Towards the west are wrong because the force is always at right angles to **both** the motion and the field.
""", "Book 3, pages 431 and 437")

calc("medium", V, r"Electrons pass straight through a region where an electric field of $6.0 \times 10^3\text{ V/m}$ and a magnetic field of 0.02 T act on them in **opposite** directions. What is the speed of the electrons?",
     r"$3.0 \times 10^5\text{ m/s}$", [r"$1.2 \times 10^2\text{ m/s}$", r"$3.0 \times 10^3\text{ m/s}$", r"$6.0 \times 10^3\text{ m/s}$"], "D", r"""
The electrons are not bent, so the two forces are equal:

$eE = evB$

$v = \dfrac{E}{B} = \dfrac{6.0 \times 10^3}{0.02} = 3.0 \times 10^5\text{ m/s}$

Option $1.2 \times 10^2\text{ m/s}$ multiplies the fields. Option $3.0 \times 10^3\text{ m/s}$ divides by 2 instead of 0.02. Option $6.0 \times 10^3\text{ m/s}$ takes the speed as equal to the electric field.
""", Q(3e5, "m/s"), [Q(120, "m/s"), Q(3e3, "m/s"), Q(6e3, "m/s")])

idea("medium", C, "An alternating current of 50 Hz is passed through a **moving-coil** ammeter that has no rectifier. The pointer stays near zero. Why?",
     "The force on the coil keeps reversing, and the coil is too slow to follow", ["An alternating current has no magnetic effect", "An alternating current can't pass through a coil", "The magnet of the ammeter loses its magnetism"], "A", r"""
The force on the coil **reverses** 100 times each second. The coil is pushed first one way and then the other, and the average effect is zero.

Option An alternating current has no magnetic effect is wrong because every current has a magnetic field. Option An alternating current can't pass through a coil is wrong because it does pass. Option The magnet of the ammeter loses its magnetism is wrong because the ammeter still reads direct current afterwards.
""", "Book 3, page 441")

idea("medium", V, "A charged particle moves in a **circle** in a uniform magnetic field. What happens to its speed?",
     "It stays the same, because the force is always at right angles to the motion", ["It increases, because a force acts on the particle", "It decreases, because the field takes energy from the particle", "It becomes zero after one circle"], "B", r"""
The magnetic force changes only the **direction** of the motion. It is always at right angles to the velocity, so it does no work, and the kinetic energy does not change.

Option It increases, because a force acts on the particle is wrong because a force increases the speed only if part of it is along the motion. Option It decreases, because the field takes energy from the particle is wrong because no work is done. Option It becomes zero after one circle is wrong because nothing stops the particle.
""", "Book 3, page 432")

calc("medium", C, r"A coil of 50 turns has a side 0.08 m long, at right angles to a magnetic field of 0.25 T. The current in the coil is 0.5 A. What is the total force on **this side** of the coil?",
     "0.50 N", ["0.01 N", "1.00 N", "6.25 N"], "C", r"""
Each turn puts one wire in the field, so there are 50 wires:

$F = nBIl = 50 \times 0.25 \times 0.5 \times 0.08 = 0.50\text{ N}$

Option 0.01 N is the force on only one turn. Option 1.00 N adds the force on the opposite side of the coil as well. Option 6.25 N leaves out the length.
""", Q(.5, "N"), [Q(.01, "N"), Q(1, "N"), Q(6.25, "N")])

# ======================= HARD =======================
calc("hard", C, r"The coil of a motor has 100 turns and measures 5 cm by 4 cm. It carries a current of 0.2 A in a field of 0.3 T. What is the moment of the couple on the coil when its plane is **parallel** to the field?",
     "0.0120 N m", ["0.0001 N m", "0.0060 N m", "0.0240 N m"], "D", r"""
1. Area: $A = 0.05 \times 0.04 = 0.002\text{ m}^2$
2. Couple: $NBIA = 100 \times 0.3 \times 0.2 \times 0.002 = 0.0120\text{ N m}$

Option 0.0001 N m is the couple on only one turn. Option 0.0060 N m uses half the width of the coil, which gives the moment of the force on only **one** side. Option 0.0240 N m counts the width twice.
""", Q(.012, "N m"), [Q(.00012, "N m"), Q(.006, "N m"), Q(.024, "N m")], rounded=True)

calc("hard", V, r"An electron moves at $8.0 \times 10^6\text{ m/s}$ at right angles to a magnetic field of $1.0 \times 10^{-3}\text{ T}$. What is the radius of its circular path? (Mass of electron $= 9.1 \times 10^{-31}\text{ kg}$, charge $= 1.6 \times 10^{-19}\text{ C}$)",
     "4.55 cm", ["9.10 cm", "2.28 cm", "45.50 cm"], "A", r"""
The magnetic force provides the centripetal force:

$evB = \dfrac{mv^2}{r}$, so $r = \dfrac{mv}{eB}$

$r = \dfrac{9.1 \times 10^{-31} \times 8.0 \times 10^6}{1.6 \times 10^{-19} \times 1.0 \times 10^{-3}} = 0.0455\text{ m} = 4.55\text{ cm}$

Option 9.10 cm is the **diameter**. Option 2.28 cm uses $\dfrac{1}{2}mv^2$ in place of $mv^2$. Option 45.50 cm makes a mistake of 10 when changing metres to centimetres.
""", Q(9.1e-31 * 8e6 / 1.6e-22, "m"), [Q(2 * 9.1e-31 * 8e6 / 1.6e-22, "m"), Q(.5 * 9.1e-31 * 8e6 / 1.6e-22, "m"), Q(.455, "m")], rounded=True)

calc("hard", C, r"A motor runs from a 12 V supply. Its coil has a resistance of $0.5\ \Omega$, and the back e.m.f. is 10 V. What **mechanical** power does it produce? (Ignore friction)",
     "40 W", ["48 W", "8 W", "288 W"], "B", r"""
1. Current: $I = \dfrac{12 - 10}{0.5} = 4\text{ A}$
2. Mechanical power $=$ back e.m.f. $\times$ current $= 10 \times 4 = 40\text{ W}$

Option 48 W is the power taken from the supply, $12 \times 4$. Option 8 W is the power lost as heat in the coil, $I^2R$. Option 288 W is $\dfrac{12^2}{0.5}$, which forgets the back e.m.f.
""", Q(40, "W"), [Q(48, "W"), Q(8, "W"), Q(288, "W")])

calc("hard", C, r"A wire 0.25 m long carries a current of 3 A in a magnetic field of 0.4 T. The force on it is 0.24 N. What is the angle between the wire and the field?",
     r"$53.1^\circ$", [r"$36.9^\circ$", r"$38.7^\circ$", r"$90.0^\circ$"], "C", r"""
1. Largest possible force: $BIl = 0.4 \times 3 \times 0.25 = 0.30\text{ N}$
2. $\sin\theta = \dfrac{0.24}{0.30} = 0.8$, so $\theta = 53.1^\circ$

Option $36.9^\circ$ uses the cosine, which gives the angle with the direction at right angles to the field. Option $38.7^\circ$ uses the tangent. Option $90.0^\circ$ would give the largest force, 0.30 N.
""", math.degrees(math.asin(.8)), [math.degrees(math.acos(.8)), math.degrees(math.atan(.8)), 90.0], rounded=True)

idea("hard", C, "A long, loose spring of copper wire hangs from a clamp. A large direct current is passed through it. What happens to the spring?",
     "It becomes shorter", ["It becomes longer", "It spins round and round", "It swings from side to side"], "D", r"""
In neighbouring turns of the spring, the currents flow in the **same direction** side by side. Parallel currents in the same direction attract, so the turns are pulled **together**.

Option It becomes longer would need currents in opposite directions in neighbouring turns. Option It spins round and round and Option It swings from side to side are wrong because the forces act along the length of the spring.
""", "applies Book 3, page 438")

calc("hard", V, r"A proton and an alpha particle enter the same magnetic field at right angles, with the **same speed**. An alpha particle has 4 times the mass of a proton and 2 times its charge. What is the ratio of the radius of the alpha particle's path to that of the proton's path?",
     "$2 : 1$", ["$1 : 2$", "$4 : 1$", "$1 : 1$"], "A", r"""
$r = \dfrac{mv}{qB}$. The speed and the field are the same, so $r \propto \dfrac{m}{q}$:

$\dfrac{4}{2} = 2$, which gives $2 : 1$

Option $1 : 2$ is the ratio for the proton to the alpha particle. Option $4 : 1$ compares only the masses. Option $1 : 1$ takes the paths as equal because the speeds are equal.
""", Ratio(2, 1), [Ratio(1, 2), Ratio(4, 1), Ratio(1, 1)])

idea("hard", C, "A student builds a d.c. motor, but uses two **complete** rings instead of a split ring. What does the coil do when a battery is connected?",
     "It turns, swings about and stops with its plane at right angles to the field", ["It turns faster than an ordinary motor", "It does not move from any starting position", "It turns one complete circle and then another in the opposite direction"], "B", r"""
Without a split ring, the current in the coil never reverses. When the plane of the coil is at right angles to the field, the couple is **zero**. If the coil goes past this position, the couple brings it back. So it settles there.

Option It turns faster than an ordinary motor is wrong because it can't keep turning. Option It does not move from any starting position is wrong because there is a couple when the coil starts in line with the field. Option It turns one complete circle and then another in the opposite direction is wrong because the couple already reverses before the coil has made one turn.
""", "applies Book 3, page 439")

paper.write(sys.argv[1])
