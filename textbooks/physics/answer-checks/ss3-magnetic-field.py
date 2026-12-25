r"""SS3 Magnetic field questions (New School Physics, Book 3, Chapter 6, pages 423-435).

Original questions that follow the chapter. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss3-magnetic-field.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q  # also puts mcq.py on the path
from mcq import Ratio

paper = Paper("Magnetism and Electromagnetism")
calc, idea = paper.calc, paper.idea
M, B = "Magnets and magnetic materials", "Magnetic fields"

def sind(a): return math.sin(math.radians(a))
def cosd(a): return math.cos(math.radians(a))
def tand(a): return math.tan(math.radians(a))



# ======================= EASY =======================
idea("easy", M, "Which material is best for the core of an **electromagnet**?",
     "Soft iron", ["Steel", "Copper", "Plastic"], "A", r"""
**Soft iron** becomes a strong magnet when the current flows and loses its magnetism as soon as the current stops.

Option Steel stays magnetised after the current stops, so it can't be switched off. Option Copper and Option Plastic are not magnetic materials, so they don't make the magnet stronger.
""", "Book 3, page 426")

idea("easy", B, "What is the shape of the magnetic field lines around a long **straight wire** that carries a current?",
     "Circles with the wire at their centre", ["Straight lines along the wire", "Straight lines pointing away from the wire", "Loops from one end of the wire to the other"], "B", r"""
Iron filings on a card around the wire form **circles**, with the wire at the centre.

Option Straight lines along the wire is wrong because the field goes round the wire, not along it. Option Straight lines pointing away from the wire is the shape of the **electric** field of a charged wire. Option Loops from one end of the wire to the other is like the field of a bar magnet or a solenoid.
""", "Book 3, page 424")

idea("easy", M, "Which material is best for a **compass needle**?",
     "Steel", ["Soft iron", "Brass", "Aluminium"], "C", r"""
A compass needle must be a **permanent** magnet. Steel is hard to magnetise, but it keeps its magnetism for a long time.

Option Soft iron loses its magnetism easily. Option Brass and Option Aluminium can't be made into magnets.
""", "Book 3, page 426")

idea("easy", B, "What is the **angle of dip** at the Earth's magnetic poles?",
     r"$90^\circ$", [r"$0^\circ$", r"$45^\circ$", r"$180^\circ$"], "D", r"""
At the magnetic poles, the Earth's field is **vertical**, so a dip needle points straight up and down. The angle from the horizontal is $90^\circ$.

Option $0^\circ$ is the dip at the magnetic equator, where the field is horizontal. Option $45^\circ$ is found at some places between the equator and the poles. Option $180^\circ$ is not possible because the dip is never more than $90^\circ$.
""", "Book 3, page 430")

idea("easy", B, "A current flows through a long solenoid. What does the magnetic field **outside** it look like?",
     "The field of a bar magnet", ["The field of a single straight wire", "The field between two charged plates", "The field of a single point charge"], "A", r"""
One end of the solenoid acts as a north pole and the other end as a south pole, just like a **bar magnet**.

Option The field of a single straight wire is a set of circles. Option The field between two charged plates is an electric field of parallel lines. Option The field of a single point charge is an electric field that spreads out in all directions.
""", "Book 3, page 425")

idea("easy", M, "Which of these will **weaken** a permanent magnet?",
     "Heating it until it is red-hot", ["Wrapping it in paper", "Keeping it with soft-iron keepers", "Dipping it in cold water"], "B", r"""
Strong heating makes the particles vibrate so much that their magnetic order is **destroyed**.

Option Wrapping it in paper does not affect the magnetism. Option Keeping it with soft-iron keepers helps the magnet to stay strong. Option Dipping it in cold water does not disturb the order of the particles.
""", "Book 3, page 427")

idea("easy", B, "A compass needle does not point exactly to the true (geographic) north. What is the angle between the **magnetic north** and the **true north** called?",
     "The angle of declination", ["The angle of dip", "The angle of incidence", "The angle of friction"], "C", r"""
The angle between the magnetic north and the true north is the **declination** (or variation) of the place.

Option The angle of dip is the angle between the Earth's field and the **horizontal**. Option The angle of incidence is used for light rays. Option The angle of friction is used for a surface on which a body is about to slide.
""", "Book 3, page 429")

idea("easy", M, "How can a delicate instrument be protected from the field of a strong magnet near it?",
     "Put it inside a box of soft iron", ["Put it inside a box of wood", "Put it inside a box of glass", "Put it inside a plastic bag"], "D", r"""
The magnetic field lines pass through the **soft iron** more easily than through the air. They go round the space inside the box, so the instrument is screened.

Option Put it inside a box of wood, Option Put it inside a box of glass and Option Put it inside a plastic bag do not work because magnetic field lines pass straight through these materials.
""", "Book 3, page 427")

# ======================= MEDIUM =======================
calc("medium", B, r"At a certain place, the Earth's magnetic field is $5.0 \times 10^{-5}\text{ T}$ and the angle of dip is $60^\circ$. What is the **horizontal** component of the field?",
     r"$2.5 \times 10^{-5}\text{ T}$", [r"$4.3 \times 10^{-5}\text{ T}$", r"$8.7 \times 10^{-5}\text{ T}$", r"$1.0 \times 10^{-4}\text{ T}$"], "A", r"""
The dip is measured from the horizontal, so use the cosine:

$H = B\cos\theta = 5.0 \times 10^{-5} \times \cos 60^\circ = 2.5 \times 10^{-5}\text{ T}$

Option $4.3 \times 10^{-5}\text{ T}$ uses the sine, which gives the **vertical** component. Option $8.7 \times 10^{-5}\text{ T}$ uses the tangent. Option $1.0 \times 10^{-4}\text{ T}$ divides by the cosine, but a component can't be larger than the whole field.
""", Q(5e-5 * cosd(60), "T"), [Q(5e-5 * sind(60), "T"), Q(5e-5 * tand(60), "T"), Q(5e-5 / cosd(60), "T")], rounded=True)

calc("medium", B, r"At a certain place, the Earth's field has a horizontal component of $3.0 \times 10^{-5}\text{ T}$ and a vertical component of $4.0 \times 10^{-5}\text{ T}$. What is the angle of dip?",
     r"$53.1^\circ$", [r"$36.9^\circ$", r"$48.6^\circ$", r"$41.4^\circ$"], "B", r"""
$\tan\theta = \dfrac{V}{H} = \dfrac{4.0}{3.0} = 1.333$, so $\theta = 53.1^\circ$

Option $36.9^\circ$ turns the fraction upside down, which gives the angle with the **vertical**. Option $48.6^\circ$ uses $\sin\theta = \dfrac{3}{4}$. Option $41.4^\circ$ uses $\cos\theta = \dfrac{3}{4}$. The total field, not a component, belongs in these two ratios.
""", math.degrees(math.atan2(4, 3)), [math.degrees(math.atan2(3, 4)), math.degrees(math.asin(.75)), math.degrees(math.acos(.75))], rounded=True)

idea("medium", B, "You look at one end of a solenoid and see that the current flows **anticlockwise**. What is this end?",
     "A north pole", ["A south pole", "Not a pole at all", "A north pole and a south pole in turn"], "C", r"""
Curl the fingers of the right hand in the direction of the current. The thumb points out of the end, towards you. Field lines come **out** of a north pole.

Option A south pole is what you see when the current is clockwise. Option Not a pole at all is wrong because each end of a solenoid is a pole. Option A north pole and a south pole in turn happens only with an alternating current.
""", "Book 3, page 425")

idea("medium", M, "In an electric bell, the electromagnet pulls the hammer onto the gong. Why does the hammer then **spring back**?",
     "Its movement opens the contact, so the current stops", ["The gong pushes it back with an equal charge", "The electromagnet changes to a north pole", "The battery is used up at each stroke"], "D", r"""
When the hammer moves, the **contact opens** and breaks the circuit. The soft iron loses its magnetism, and the spring pulls the hammer back. The contact then closes again and the action repeats.

Option The gong pushes it back with an equal charge is wrong because the bell does not work by charges. Option The electromagnet changes to a north pole is wrong because either pole attracts soft iron. Option The battery is used up at each stroke is wrong because the bell rings for a long time on one battery.
""", "Book 3, page 428")

calc("medium", B, r"In a certain town, a compass points $4^\circ$ **west** of the true north. The compass bearing of a tower is $050^\circ$. What is its true bearing?",
     r"$046^\circ$", [r"$054^\circ$", r"$050^\circ$", r"$042^\circ$"], "A", r"""
The compass measures from a line that is $4^\circ$ to the west of the true north. So every compass bearing is $4^\circ$ too **large**:

$50^\circ - 4^\circ = 046^\circ$

Option $054^\circ$ is right if the declination is to the **east**. Option $050^\circ$ does not make any correction. Option $042^\circ$ makes the correction twice.
""", F(46), [F(54), F(50), F(42)])

idea("medium", M, """Two rods, P and Q, are put in turn into a solenoid. The table shows how many pins each rod holds.

| Rod | Current on | Current off |
|---|---|---|
| P | 30 pins | 1 pin |
| Q | 18 pins | 15 pins |

Which rod should be used for a lifting magnet in a scrapyard, and why?""",
     "P, because it is a strong magnet only while the current flows", ["Q, because it keeps its magnetism", "P, because it can never be magnetised", "Q, because it holds more pins while the current flows"], "B", r"""
A lifting magnet must be **strong** when it is on and must **drop** its load when it is off. Rod P does both. It behaves like soft iron.

Option Q, because it keeps its magnetism would never let go of the load. Rod Q behaves like steel. Option P, because it can never be magnetised is wrong because P holds 30 pins. Option Q, because it holds more pins while the current flows is wrong because Q holds only 18.
""", "applies Book 3, page 426")

idea("medium", M, "A steel bar XY is stroked many times from X to Y with the **north** pole of a magnet. The magnet is lifted high above the bar on the way back. What is produced?",
     "A south pole at Y", ["A north pole at Y", "No pole at X or Y", "A north pole at both X and Y"], "C", r"""
The end where the stroking **finishes** gets the pole that is **opposite** to the stroking pole. The magnet leaves at Y with a north pole, so Y becomes a south pole and X a north pole.

Option A north pole at Y gives Y the same pole as the magnet. Option No pole at X or Y is wrong because steel is magnetised by stroking. Option A north pole at both X and Y can't come from single touch in one direction.
""", "Book 3, pages 426-427")

idea("medium", M, "What is the **best** way to remove all the magnetism from a steel bar without damaging it?",
     "Draw it slowly out of a coil that carries alternating current", ["Leave it in a coil that carries direct current", "Stroke it in one direction with a strong magnet", "Keep it in a refrigerator"], "D", r"""
The alternating current reverses the magnetism many times each second. As the bar moves away, each reversal is **weaker** than the one before, until nothing is left.

Option Leave it in a coil that carries direct current and Option Stroke it in one direction with a strong magnet are ways of **making** a magnet. Option Keep it in a refrigerator is wrong because cooling does not destroy magnetism.
""", "Book 3, page 427")

calc("medium", B, r"At a point near a bar magnet, a compass needle does not point in any special direction, because the total horizontal field there is zero. The horizontal component of the Earth's field is $1.8 \times 10^{-5}\text{ T}$. What is the size of the magnet's own horizontal field at this point?",
     r"$1.8 \times 10^{-5}\text{ T}$", [r"$3.6 \times 10^{-5}\text{ T}$", r"$0\text{ T}$", r"$0.9 \times 10^{-5}\text{ T}$"], "A", r"""
This is a **neutral point**. The field of the magnet is equal to the Earth's field and opposite to it, so they cancel:

$1.8 \times 10^{-5} - 1.8 \times 10^{-5} = 0$

Option $3.6 \times 10^{-5}\text{ T}$ is twice the Earth's field, so the two would not cancel. Option $0\text{ T}$ is the **total** field, not the magnet's own field. Option $0.9 \times 10^{-5}\text{ T}$ is only half of what is needed.
""", Q(1.8e-5, "T"), [Q(3.6e-5, "T"), Q(0, "T"), Q(.9e-5, "T")])

idea("medium", M, "Which change makes an electromagnet **stronger**?",
     "Using more turns of wire in the same length", ["Changing the iron core to a copper one", "Reversing the direction of the current", "Using a smaller current"], "B", r"""
The field of a coil grows with the current and with the **number of turns** in each centimetre.

Option Changing the iron core to a copper one makes it much weaker because copper is not a magnetic material. Option Reversing the direction of the current only exchanges the two poles. Option Using a smaller current makes it weaker.
""", "Book 3, pages 425-428")

idea("medium", B, "A vertical wire passes through a horizontal card. The current flows **upwards**. You look down at the card from above. In which direction does the magnetic field go round the wire?",
     "Anticlockwise", ["Clockwise", "Towards the wire from all sides", "Away from the wire on all sides"], "C", r"""
Hold the wire with the **right hand**, with the thumb pointing up, along the current. Seen from above, the fingers curl anticlockwise.

Option Clockwise is right for a current that flows **downwards**, or if the left hand is used. Option Towards the wire from all sides and Option Away from the wire on all sides are wrong because the field lines are circles round the wire.
""", "Book 3, pages 424-425")

# ======================= HARD =======================
calc("hard", B, r"At a certain place, the horizontal component of the Earth's field is $1.5 \times 10^{-5}\text{ T}$ and the vertical component is $3.6 \times 10^{-5}\text{ T}$. What is the **total** field?",
     r"$3.9 \times 10^{-5}\text{ T}$", [r"$5.1 \times 10^{-5}\text{ T}$", r"$2.1 \times 10^{-5}\text{ T}$", r"$3.3 \times 10^{-5}\text{ T}$"], "D", r"""
The two components are at **right angles**, so use Pythagoras:

$B = \sqrt{H^2 + V^2} = \sqrt{1.5^2 + 3.6^2} \times 10^{-5} = \sqrt{15.21} \times 10^{-5} = 3.9 \times 10^{-5}\text{ T}$

Option $5.1 \times 10^{-5}\text{ T}$ adds the components as if they had the same direction. Option $2.1 \times 10^{-5}\text{ T}$ subtracts them. Option $3.3 \times 10^{-5}\text{ T}$ subtracts the squares instead of adding them.
""", Q(math.hypot(1.5, 3.6) * 1e-5, "T"), [Q(5.1e-5, "T"), Q(2.1e-5, "T"), Q(math.sqrt(3.6**2 - 1.5**2) * 1e-5, "T")], rounded=True)

calc("hard", B, r"A boat must sail on a true bearing of $120^\circ$. The magnetic north there is $8^\circ$ **east** of the true north. What bearing must the compass show?",
     r"$112^\circ$", [r"$128^\circ$", r"$120^\circ$", r"$104^\circ$"], "A", r"""
The compass measures from a line that is already $8^\circ$ to the east. So the compass bearing is $8^\circ$ **less** than the true bearing:

$120^\circ - 8^\circ = 112^\circ$

Option $128^\circ$ adds the declination, which is right when it is to the west. Option $120^\circ$ makes no correction. Option $104^\circ$ takes the declination away twice.
""", F(112), [F(128), F(120), F(104)])

idea("hard", B, "A bar magnet lies on a table with its **north pole pointing north**. Where are the two neutral points in the horizontal field?",
     "On the east and west sides of the magnet, level with its middle", ["On the line of the magnet, beyond its two ends", "Exactly at its two poles", "Directly above and below its middle"], "B", r"""
Beside the middle of the magnet, its own field goes from the north pole to the south pole, which is towards the **south**. The Earth's field points north. So the two can cancel on the east and west sides.

Option On the line of the magnet, beyond its two ends is right when the north pole points **south**. With the north pole pointing north, both fields point north there and add up. Option Exactly at its two poles is wrong because the magnet's field is strongest there. Option Directly above and below its middle is wrong because these points are not on the table.
""", "Book 3, pages 430-431")

calc("hard", B, r"At a certain place, the vertical component of the Earth's field is $\sqrt{3}$ times the horizontal component. What is the angle of dip?",
     r"$60^\circ$", [r"$30^\circ$", r"$45^\circ$", r"$90^\circ$"], "C", r"""
$\tan\theta = \dfrac{V}{H} = \sqrt{3}$, so $\theta = 60^\circ$

Option $30^\circ$ comes from $\tan\theta = \dfrac{H}{V}$. Option $45^\circ$ is right if the two components are equal. Option $90^\circ$ is right only if there is no horizontal component.
""", math.degrees(math.atan(math.sqrt(3))), [math.degrees(math.atan(1 / math.sqrt(3))), 45.0, 90.0], rounded=True)

idea("hard", B, "A horizontal wire runs from south to north, just **above** a compass needle. A strong current is switched on in the wire, flowing **north**. What does the north pole of the needle do?",
     "It turns towards the west", ["It turns towards the east", "It stays pointing north", "It turns right round to the south"], "D", r"""
Hold the wire with the right hand, with the thumb pointing north. **Below** the wire, the fingers point to the west. So the field of the current pushes the north pole to the west.

Option It turns towards the east is right if the needle is above the wire, or if the current flows south. Option It stays pointing north is wrong because the field of the current is across the needle. Option It turns right round to the south is wrong because the wire's field points west, not south.
""", "applies Book 3, pages 423-425")

idea("hard", M, "A steel bar in a solenoid becomes a stronger magnet as the current is increased. After a certain current, it does **not** become any stronger. Why?",
     "All its tiny magnets already point the same way", ["Its atoms have all been used up", "The steel has changed into copper", "The solenoid has lost all its turns"], "A", r"""
A magnetic material is made of very many tiny magnets (domains). Magnetising the bar **lines them up**. When they all point the same way, the bar is saturated, and a larger current can't do more.

Option Its atoms have all been used up is wrong because magnetising does not use up atoms. Option The steel has changed into copper is impossible because a current in a coil does not change one element into another. Option The solenoid has lost all its turns is wrong because the coil is not changed.
""", "applies Book 3, pages 425-427")

idea("hard", M, "In a telephone earpiece, what makes the thin iron diaphragm **vibrate** and give out sound?",
     "The changing current changes the pull of the electromagnet", ["The speaker's breath travels along the wire", "The heat of the wire makes the iron expand", "The iron becomes charged and is repelled"], "B", r"""
The current in the line changes in step with the voice. It makes the electromagnet pull the diaphragm **more and less strongly**, so the diaphragm moves in and out and gives out sound waves.

Option The speaker's breath travels along the wire is wrong because only the electric signal travels along the wire. Option The heat of the wire makes the iron expand is wrong because heating is far too slow for sound. Option The iron becomes charged and is repelled is wrong because the earpiece works by magnetism, not by charges.
""", "Book 3, page 428")

paper.write(sys.argv[1])
