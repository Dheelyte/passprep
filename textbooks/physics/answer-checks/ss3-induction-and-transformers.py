r"""SS3 Induction and transformers questions (New School Physics, Book 3, sections 7.6-7.13, pages 441-457).

Original questions that follow the chapter. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss3-induction-and-transformers.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q  # also puts mcq.py on the path
from mcq import Ratio

paper = Paper("Magnetism and Electromagnetism")
calc, idea = paper.calc, paper.idea
I, G, L = "Electromagnetic induction", "Generators and transformers", "Inductance and eddy currents"

# ======================= EASY =======================
idea("easy", I, "A strong magnet lies **still** inside a coil. The coil is connected to a galvanometer. What does the galvanometer show?",
     "No current", ["A steady current", "A current that keeps growing", "An alternating current"], "A", r"""
An e.m.f. is induced only when the magnetic flux through the coil **changes**. A still magnet gives no change, so there is no current.

Option A steady current, Option A current that keeps growing and Option An alternating current all need the magnet or the coil to move.
""", "Book 3, page 441")

idea("easy", G, "What must be true of a **step-up** transformer?",
     "The secondary coil has more turns than the primary coil", ["The primary coil has more turns than the secondary coil", "Both coils have the same number of turns", "The secondary coil has no core"], "B", r"""
$\dfrac{E_s}{E_p} = \dfrac{N_s}{N_p}$. For a higher voltage in the secondary, it must have **more turns**.

Option The primary coil has more turns than the secondary coil gives a **step-down** transformer. Option Both coils have the same number of turns gives the same voltage. Option The secondary coil has no core is wrong because both coils are wound on the same iron core.
""", "Book 3, page 452")

idea("easy", G, "How is the turning coil of an **a.c. generator** connected to the outside circuit?",
     "By two slip rings and brushes", ["By a split ring and brushes", "By a transformer", "By a fuse wire"], "C", r"""
Each end of the coil is joined to its own complete ring, called a **slip ring**. The brushes press on the rings, so the current reaches the circuit without twisting the wires.

Option By a split ring and brushes is used in a **d.c.** generator. Option By a transformer changes the voltage but does not join a turning coil to a circuit. Option By a fuse wire only protects a circuit.
""", "Book 3, pages 446-447")

calc("easy", G, "A transformer has 1000 turns in the primary coil and 50 turns in the secondary coil. The primary is connected to a 240 V a.c. supply. What is the voltage across the secondary?",
     "12 V", ["4800 V", "20 V", "48 V"], "D", r"""
$\dfrac{E_s}{E_p} = \dfrac{N_s}{N_p}$

$E_s = 240 \times \dfrac{50}{1000} = 12\text{ V}$

Option 4800 V turns the ratio upside down, but fewer turns give a **lower** voltage. Option 20 V has the number for the turns ratio, $\dfrac{1000}{50}$. Option 48 V divides 240 by 5.
""", Q(12, "V"), [Q(4800, "V"), Q(20, "V"), Q(48, "V")])

idea("easy", I, "Which law says that an induced current always flows in such a direction that it **opposes** the change that causes it?",
     "Lenz's law", ["Ohm's law", "Coulomb's law", "Hooke's law"], "A", r"""
**Lenz's law** gives the direction of the induced current. It is a result of the conservation of energy.

Option Ohm's law connects current and voltage. Option Coulomb's law gives the force between two charges. Option Hooke's law gives the extension of a spring.
""", "Book 3, page 443")

idea("easy", L, "Why is the core of a transformer made of thin iron **sheets** that are insulated from one another?",
     "To reduce eddy currents", ["To make the core lighter", "To make the voltage steady", "To let air pass through the core"], "B", r"""
The changing flux also induces currents in the iron itself. These are **eddy currents**, and they waste energy as heat. The insulated sheets give them only very narrow paths, so they stay small.

Option To make the core lighter is wrong because the mass of iron is almost the same. Option To make the voltage steady is wrong because the voltage must keep changing. Option To let air pass through the core is wrong because the sheets are pressed tightly together.
""", "Book 3, pages 445 and 453")

idea("easy", G, "Why does a transformer **not** work on a steady direct current?",
     "The magnetic flux in the core does not change", ["Direct current can't flow through a coil", "Direct current has no magnetic field", "The iron core becomes an insulator"], "C", r"""
An e.m.f. is induced in the secondary only while the flux **changes**. A steady current gives a steady flux.

Option Direct current can't flow through a coil is wrong because it does flow, and it may even burn the coil. Option Direct current has no magnetic field is wrong because electromagnets work on direct current. Option The iron core becomes an insulator is wrong because iron always conducts.
""", "Book 3, page 452")

idea("easy", I, "A magnet is pushed into a coil. Which change gives a **larger** induced e.m.f.?",
     "Pushing the magnet in faster", ["Using a coil with fewer turns", "Using a weaker magnet", "Holding the magnet still in the coil"], "D", r"""
By Faraday's law, the induced e.m.f. is proportional to the **rate** at which the flux changes. A faster push changes the flux in less time.

Option Using a coil with fewer turns and Option Using a weaker magnet both give a smaller e.m.f. Option Holding the magnet still in the coil gives no e.m.f. at all.
""", "Book 3, page 443")

# ======================= MEDIUM =======================
calc("medium", I, r"A straight wire 0.5 m long moves at 6 m/s at right angles to a magnetic field of 0.4 T and to its own length. What e.m.f. is induced between its ends?",
     "1.20 V", ["2.40 V", "0.20 V", "4.80 V"], "A", r"""
$E = Blv = 0.4 \times 0.5 \times 6 = 1.20\text{ V}$

Option 2.40 V leaves out the length. Option 0.20 V leaves out the speed. Option 4.80 V divides by the length instead of multiplying.
""", Q(1.2, "V"), [Q(2.4, "V"), Q(.2, "V"), Q(4.8, "V")])

calc("medium", G, "A transformer takes a current of 2 A from a 240 V supply. It gives out a current of 36 A at 12 V. What is its **efficiency**?",
     "90%", ["5%", "111%", "10%"], "B", r"""
1. Power in: $240 \times 2 = 480\text{ W}$
2. Power out: $12 \times 36 = 432\text{ W}$
3. Efficiency: $\dfrac{432}{480} \times 100\% = 90\%$

Option 5% compares only the voltages. Option 111% turns the fraction upside down, but an efficiency can't be more than 100%. Option 10% is the part of the power that is **lost**.
""", Q(90, "%"), [Q(5, "%"), Q(F(48000, 432), "%"), Q(10, "%")], rounded=True)

calc("medium", I, "The magnetic flux through a coil of 200 turns falls from 0.03 Wb to 0.01 Wb in 0.5 s. What is the average induced e.m.f.?",
     "8.0 V", ["4.0 V", "2.0 V", "12.0 V"], "C", r"""
$E = N \times \dfrac{\text{change of flux}}{\text{time}} = 200 \times \dfrac{0.03 - 0.01}{0.5} = 8.0\text{ V}$

Option 4.0 V does not divide by the time. Option 2.0 V multiplies by the time instead of dividing. Option 12.0 V uses 0.03 Wb, but the flux does not fall to zero.
""", Q(8, "V"), [Q(4, "V"), Q(2, "V"), Q(12, "V")])

idea("medium", G, "Why is electrical power sent over long distances at a very **high voltage**?",
     "The current is smaller, so less energy is wasted as heat in the cables", ["The cables have no resistance at a high voltage", "The power becomes larger at a high voltage", "The electrons move faster than light at a high voltage"], "D", r"""
$P = VI$, so the same power at a higher voltage needs a **smaller current**. The heat wasted in the cables is $I^2R$, so it becomes much smaller.

Option The cables have no resistance at a high voltage is wrong because their resistance does not depend on the voltage. Option The power becomes larger at a high voltage is wrong because a transformer can't create energy. Option The electrons move faster than light at a high voltage is impossible.
""", "Book 3, page 454")

idea("medium", I, "The **north** pole of a magnet is pushed towards one end of a closed coil. What does this end of the coil become?",
     "A north pole, which repels the magnet", ["A south pole, which attracts the magnet", "Neither pole, because the coil is not iron", "A north pole, which attracts the magnet"], "A", r"""
By Lenz's law, the induced current **opposes** the motion. To push back the coming north pole, the near end of the coil must be a north pole too.

Option A south pole, which attracts the magnet would pull the magnet in and give energy for nothing. It is right when the north pole is pulled **away**. Option Neither pole, because the coil is not iron is wrong because any current in a coil makes poles. Option A north pole, which attracts the magnet is wrong because like poles repel.
""", "Book 3, page 443")

idea("medium", G, "The coil of an a.c. generator turns at a steady rate. At what position of the coil is the induced e.m.f. **largest**?",
     "When the plane of the coil is parallel to the field", ["When the plane of the coil is at right angles to the field", "When the coil has made exactly one-eighth of a turn from any position", "It is the same at all positions"], "B", r"""
When the plane of the coil is **parallel** to the field, its sides move straight across the field lines, so they cut them at the greatest rate.

Option When the plane of the coil is at right angles to the field gives **zero** e.m.f., because the sides then move along the field lines. Option When the coil has made exactly one-eighth of a turn from any position does not name a fixed position. Option It is the same at all positions is wrong because the e.m.f. rises, falls and reverses.
""", "Book 3, pages 446-447")

calc("medium", G, "A transformer without any losses steps 220 V down to 11 V. The secondary supplies a current of 4 A. What is the current in the **primary**?",
     "0.2 A", ["80.0 A", "4.0 A", "5.0 A"], "C", r"""
The power in the two coils is the same:

$220 \times I_p = 11 \times 4$, so $I_p = \dfrac{44}{220} = 0.2\text{ A}$

Option 80.0 A turns the ratio upside down, but the coil with the higher voltage has the **smaller** current. Option 4.0 A takes the currents as equal. Option 5.0 A divides 220 by 44.
""", Q(.2, "A"), [Q(80, "A"), Q(4, "A"), Q(5, "A")])

idea("medium", L, "A small, strong magnet falls much more **slowly** through a vertical copper pipe than through a plastic pipe. Why?",
     "The moving magnet induces currents in the copper, and these oppose its fall", ["Copper is attracted by a magnet, but plastic is not", "The air in a copper pipe is thicker", "The magnet loses its weight in the copper pipe"], "D", r"""
Copper conducts. The falling magnet changes the flux through the walls of the pipe and induces **eddy currents**. By Lenz's law, their magnetic field opposes the fall.

Option Copper is attracted by a magnet, but plastic is not is wrong because a still magnet does not attract copper. Option The air in a copper pipe is thicker is wrong because the air is the same in both pipes. Option The magnet loses its weight in the copper pipe is wrong because its weight does not change. An upward magnetic force acts on it.
""", "applies Book 3, page 445")

idea("medium", G, "How can a simple a.c. generator be changed into a **d.c.** generator?",
     "Replace the slip rings with a split-ring commutator", ["Replace the magnet with a stronger one", "Turn the coil in the opposite direction", "Put more turns on the coil"], "A", r"""
The **split ring** changes over the connections to the outside circuit at every half turn, just when the e.m.f. in the coil reverses. So the current outside always flows the same way.

Option Replace the magnet with a stronger one and Option Put more turns on the coil only make the e.m.f. larger. Option Turn the coil in the opposite direction still gives an alternating current.
""", "Book 3, page 449")

idea("medium", L, "A large coil with an iron core is connected to a 6 V battery through a switch. When the switch is **opened**, a bright spark jumps across it. Why?",
     "The sudden fall of the magnetic field induces a very large e.m.f. in the coil", ["The battery gives a higher voltage when no current flows", "The iron core stores electric charge", "The resistance of the coil becomes zero"], "B", r"""
When the current stops suddenly, the magnetic flux falls to zero in a very short time. This fast change induces a **large e.m.f.** in the coil itself. This is self-induction.

Option The battery gives a higher voltage when no current flows is wrong because its e.m.f. stays about 6 V, which is too small for such a spark. Option The iron core stores electric charge is wrong because charge is stored in a capacitor. Option The resistance of the coil becomes zero is wrong because the resistance of the wire does not change.
""", "Book 3, pages 450 and 455-456")

calc("medium", G, r"A small power station sends out 100 kW at 5 kV through cables with a total resistance of $2\ \Omega$. How much power is **wasted** in the cables?",
     "800 W", ["40 W", "400 W", "1600 W"], "C", r"""
1. Current: $I = \dfrac{P}{V} = \dfrac{100\,000}{5000} = 20\text{ A}$
2. Power wasted: $I^2R = 20^2 \times 2 = 800\text{ W}$

Option 40 W has the number for the voltage lost in the cables, $IR$. Option 400 W leaves out the resistance. Option 1600 W squares the resistance as well.
""", Q(800, "W"), [Q(40, "W"), Q(400, "W"), Q(1600, "W")])

# ======================= HARD =======================
calc("hard", G, r"The coil of an a.c. generator has 100 turns, each of area $0.02\text{ m}^2$. It makes 50 turns each second in a magnetic field of 0.1 T. What is the **peak** e.m.f.? (Take $\pi = 3.14$)",
     "62.8 V", ["10.0 V", "0.6 V", "31.4 V"], "D", r"""
$E_0 = NAB\omega$, and $\omega = 2\pi f = 2 \times 3.14 \times 50 = 314\text{ rad/s}$

$E_0 = 100 \times 0.02 \times 0.1 \times 314 = 62.8\text{ V}$

Option 10.0 V uses $f$ in place of $\omega$. Option 0.6 V leaves out the number of turns on the coil. Option 31.4 V uses $\pi f$ in place of $2\pi f$.
""", Q(62.8, "V"), [Q(10, "V"), Q(.628, "V"), Q(31.4, "V")], rounded=True)

calc("hard", G, "A transformer works from a 200 V supply and lights three 50 W, 12 V lamps at full brightness. Its efficiency is 75%. What is the current in the primary?",
     "1.00 A", ["0.75 A", "0.56 A", "12.50 A"], "A", r"""
1. Power out: $3 \times 50 = 150\text{ W}$
2. Power in: $\dfrac{150}{0.75} = 200\text{ W}$
3. Primary current: $\dfrac{200}{200} = 1.00\text{ A}$

Option 0.75 A takes the efficiency as 100%. Option 0.56 A multiplies by the efficiency instead of dividing, but the power in must be **larger** than the power out. Option 12.50 A is the current in the secondary.
""", Q(1, "A"), [Q(.75, "A"), Q(150 * .75 / 200, "A"), Q(12.5, "A")], rounded=True)

calc("hard", G, "The same power is sent through the same cables, first at 11 kV and then at 132 kV. The power wasted in the cables becomes how many times **smaller**?",
     "144", ["12", "24", "6"], "B", r"""
1. The voltage is $\dfrac{132}{11} = 12$ times as large, so the current is 12 times smaller.
2. The power wasted is $I^2R$, so it is $12^2 = 144$ times smaller.

Option 12 forgets to square the current. Option 24 doubles 12 instead of squaring it. Option 6 halves 12.
""", F(132, 11)**2, [F(12), F(24), F(6)])

calc("hard", L, "The current in a coil of inductance 0.5 H falls steadily from 4 A to 1 A in 0.02 s. What e.m.f. is induced in the coil?",
     "75 V", ["100 V", "25 V", "150 V"], "C", r"""
$E = L \times \dfrac{\text{change of current}}{\text{time}} = 0.5 \times \dfrac{4 - 1}{0.02} = 75\text{ V}$

Option 100 V uses 4 A, as if the current fell to zero. Option 25 V uses 1 A, the final current. Option 150 V leaves out the inductance.
""", Q(75, "V"), [Q(100, "V"), Q(25, "V"), Q(150, "V")])

idea("hard", L, "Two separate coils are wound on one iron ring. Coil P is joined to a battery and a switch, and coil Q to a galvanometer. When the switch is closed and **kept** closed, the pointer kicks and then returns to zero. Why does it return to zero?",
     "The current in P has become steady, so the flux through Q no longer changes", ["The battery has stopped sending current through P", "The iron ring has lost its magnetism", "The current in Q is now too large to be measured"], "D", r"""
While the current in P **grows**, the flux in the ring grows and induces an e.m.f. in Q. After a moment the current in P is steady. The flux is then constant, so nothing is induced in Q.

Option The battery has stopped sending current through P is wrong because the switch is still closed. Option The iron ring has lost its magnetism is wrong because the steady current keeps it magnetised. Option The current in Q is now too large to be measured is wrong because the pointer is at zero.
""", "applies Book 3, pages 442 and 450")

idea("hard", I, "Two light aluminium rings hang on threads. One ring is complete, and the other has a small **gap** cut in it. A strong magnet is pushed quickly towards each ring. What is seen?",
     "Only the complete ring moves away from the magnet", ["Both rings move away from the magnet", "Only the ring with the gap moves away from the magnet", "Both rings are pulled to the magnet"], "A", r"""
An e.m.f. is induced in both rings, but a current can flow only in the **complete** ring. By Lenz's law, its field opposes the coming magnet, so the ring is pushed away.

Option Both rings move away from the magnet forgets that no current can go round the ring with the gap. Option Only the ring with the gap moves away from the magnet has the rings the wrong way round. Option Both rings are pulled to the magnet is wrong because aluminium is not attracted as iron is.
""", "applies Book 3, page 443")

calc("hard", I, r"A metal rod 0.5 m long slides at a steady 4 m/s along two smooth rails, at right angles to a magnetic field of 0.3 T. The rails are joined by a $2\ \Omega$ resistor, and nothing else has any resistance. What force is needed to keep the rod moving?",
     "0.045 N", ["0.090 N", "0.180 N", "0.150 N"], "B", r"""
1. E.m.f.: $E = Blv = 0.3 \times 0.5 \times 4 = 0.6\text{ V}$
2. Current: $I = \dfrac{0.6}{2} = 0.3\text{ A}$
3. The magnetic force opposes the motion, so the pull must equal it: $F = BIl = 0.3 \times 0.3 \times 0.5 = 0.045\text{ N}$

Option 0.090 N leaves out the length in the last step. Option 0.180 N multiplies the e.m.f. by the resistance to find the current. Option 0.150 N leaves out the magnetic field in the last step.
""", Q(.045, "N"), [Q(.09, "N"), Q(.18, "N"), Q(.15, "N")])

paper.write(sys.argv[1])
