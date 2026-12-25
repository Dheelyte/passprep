r"""SS1 Electric charges and fields questions (New School Physics, Book 1, Chapters 5 and 6, pages 58-73).

Original questions that follow the chapters: production and types of charge, the electroscope, induction, distribution of charge,
kinds of field, gravity and free fall, magnets and magnetic fields. Electric field lines (section 7.1) are left for SS3.
None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss1-electric-charges-and-fields.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q

paper = Paper("Electrostatics")
calc, idea = paper.calc, paper.idea
CHARGE, FIELD = "Electric charges", "Gravitational Field / Concept of fields"
MAGNET, MFIELD = "Magnetism and Electromagnetism / Magnets and magnetic materials", "Magnetism and Electromagnetism / Magnetic fields"
el = F("1.6e-19")

# ======================= EASY =======================
idea("easy", CHARGE, "A polythene rod becomes negatively charged when it is rubbed with fur. Why?",
     "Electrons move from the fur to the rod", ["Electrons move from the rod to the fur", "Protons move from the rod to the fur", "Rubbing creates new negative charges"], "A", r"""
Rubbing moves **electrons** from one material to the other. The rod gains electrons, so it becomes negative. The fur loses the same number, so it becomes positive.

Option Electrons move from the rod to the fur would make the rod **positive**. Option Protons move from the rod to the fur is wrong because protons are held in the nucleus and do not move when things are rubbed. Option Rubbing creates new negative charges is wrong because charge is only moved from place to place, never created.
""", "Book 1, page 59")

idea("easy", CHARGE, "Which of these is a good **conductor** of electricity?",
     "Graphite", ["Ebonite", "Dry silk", "Sulphur"], "B", r"""
A conductor lets electrons pass through it easily. **Graphite**, a form of carbon, does this even though it is not a metal.

Option Ebonite is a hard rubber that insulates well. Option Dry silk and Option Sulphur are also insulators.
""", "Book 1, pages 59-60")

idea("easy", CHARGE, "Two balloons are rubbed with the same woollen cloth and hung side by side on threads. What happens?",
     "They push each other apart", ["They pull each other together", "They hang straight down, with no force between them", "They lose all their charge at once"], "C", r"""
Both balloons are the same material rubbed with the same cloth, so they get the **same** kind of charge. Like charges repel.

Option They pull each other together happens when the charges are **unlike**. Option They hang straight down, with no force between them would be true only if they had no charge. Option They lose all their charge at once is wrong because rubber is an insulator and holds its charge for some time.
""", "Book 1, page 59")

idea("easy", FIELD, "Which of these is a **scalar** field?",
     "The temperature in a room", ["The gravitational field of the Earth", "The magnetic field of a bar magnet", "The electric field around a charged sphere"], "D", r"""
A scalar field has size only. At each point in a room, the **temperature** has a value but no direction.

Option The gravitational field of the Earth has a direction: towards the centre of the Earth. Option The magnetic field of a bar magnet has the direction in which a north pole would move. Option The electric field around a charged sphere has the direction of the force on a positive charge. These three are **vector** fields.
""", "Book 1, page 69")

idea("easy", MAGNET, "Which of these metals is strongly attracted by a magnet?",
     "Nickel", ["Copper", "Aluminium", "Brass"], "A", r"""
Iron, **nickel** and cobalt are magnetic substances, and so are many of their alloys, such as steel.

Option Copper and Option Aluminium are not attracted in any way you would notice. Option Brass is a mixture of copper and zinc, and neither is magnetic.
""", "Book 1, page 70")

idea("easy", MFIELD, "What do we call the space around a magnet in which its force can be felt?",
     "Magnetic field", ["Magnetic pole", "Magnetic axis", "Magnetic substance"], "B", r"""
The region around a magnet where its influence can be detected is its **magnetic field**.

Option Magnetic pole is the part of a magnet where its attraction seems strongest. Option Magnetic axis is the line that joins the two poles. Option Magnetic substance is a material that a magnet can attract, such as iron.
""", "Book 1, pages 70-71")

idea("easy", CHARGE, "Which instrument is used to **detect** small electric charges?",
     "Gold-leaf electroscope", ["Lightning conductor", "Electrophorus", "Thermopile"], "C", r"""
When a charged body is brought near the cap of a **gold-leaf electroscope**, its leaf rises. This shows that there is a charge.

Option Lightning conductor protects a building by leading charge safely to the ground. Option Electrophorus **produces** and stores charge. Option Thermopile detects heat radiation.
""", "Book 1, pages 53, 60 and 66")

idea("easy", MAGNET, "A bar magnet hangs from a thread and can turn freely. There are no other magnets or iron objects near it. In which direction does it come to rest?",
     "Roughly north–south", ["Roughly east–west", "Straight up and down", "In a different direction each time"], "D", r"""
The Earth has its own magnetic field, which turns the magnet until it points roughly **north–south**. A compass works in this way.

Option Roughly east–west is at right angles to the direction it takes. Option Straight up and down would need the Earth's field to be vertical, but that is only true near the Earth's magnetic poles. Option In a different direction each time would be true for a bar that is **not** a magnet.
""", "Book 1, page 70")

# ======================= MEDIUM =======================
idea("medium", CHARGE, "A student wants to charge an insulated metal sphere by induction. A charged rod is held near the sphere and the sphere is touched with a finger. The student takes away the **rod first** and then the finger. What charge is left on the sphere?",
     "No charge", ["The same kind of charge as the rod", "The opposite kind of charge to the rod", "Opposite charges on its two sides"], "A", r"""
When the rod is taken away, the sphere is still joined to the Earth through the finger. Electrons flow until the sphere is **neutral** again.

To charge it, take away the **finger first**, and then the rod.

Option The same kind of charge as the rod happens when a rod charges the sphere by **touching** it. Option The opposite kind of charge to the rod is the result when the steps are done in the correct order. Option Opposite charges on its two sides happens only while the rod is near and the sphere is not touched.
""", "Book 1, page 62")

idea("medium", CHARGE, "An electroscope has a **positive** charge. When a body is brought near its cap, the leaf rises further. What does this show about the body?",
     "It is positively charged", ["It is negatively charged", "It is uncharged", "It is a good conductor"], "B", r"""
A positive body near the cap pulls electrons up from the leaf. The leaf and its stem become more positive, so they repel each other more and the leaf **rises**.

A bigger rise is the only sure test for the kind of charge on a body.

Option It is negatively charged would make the leaf fall. Option It is uncharged would also make the leaf fall a little. Option It is a good conductor cannot be found in this way. For that, the body must **touch** the cap.
""", "Book 1, pages 64-65")

n = 5 * 10 ** 12
calc("medium", CHARGE, r"A glass rod loses $5.0 \times 10^{12}$ electrons when it is rubbed with silk. What is the size of the charge on the rod? (Charge on one electron $= 1.6 \times 10^{-19}\text{ C}$)",
     r"$8.0 \times 10^{-7}\text{ C}$", [r"$3.2 \times 10^{-32}\text{ C}$", r"$3.1 \times 10^{31}\text{ C}$", r"$8.0 \times 10^{-31}\text{ C}$"], "C", r"""
$Q = \text{number of electrons} \times \text{charge on one} = 5.0 \times 10^{12} \times 1.6 \times 10^{-19} = 8.0 \times 10^{-7}\text{ C}$

The rod **loses** electrons, so its charge is positive.

Option $3.2 \times 10^{-32}\text{ C}$ divides the charge on one electron by the number of electrons. Option $3.1 \times 10^{31}\text{ C}$ divides the number of electrons by the charge on one. Option $8.0 \times 10^{-31}\text{ C}$ subtracts 12 from $-19$ instead of adding it.
""", Q(n * el, "C"), [Q(el / n, "C"), Q(n / el, "C"), Q(F(5, 10 ** 12) * el, "C")], rounded=True)

idea("medium", CHARGE, "Before an aeroplane is filled with fuel, a wire is connected from its metal body to the ground. Why?",
     "To let any static charge flow safely to the Earth", ["To measure how much fuel goes in", "To stop the aeroplane from rolling away", "To carry electric current to the fuel pump"], "D", r"""
Friction with the air during flight, and with the fuel in the hose, can charge the aeroplane. A spark could set the fuel vapour on fire. The wire lets the charge **flow to the Earth** first.

Option To measure how much fuel goes in is the job of a meter on the pump. Option To stop the aeroplane from rolling away is the job of brakes and wheel blocks. Option To carry electric current to the fuel pump is wrong because the wire joins the body to the ground, not to a supply.
""", "same principle as the petrol tanker's chain, Book 1, page 62")

idea("medium", CHARGE, "A hollow metal can stands on an insulator and is given a charge. A small metal disc on an insulating handle touches the **inside** of the can and is then tested with an electroscope. What does the test show?",
     "The disc has no charge", ["The disc has the same kind of charge as the can", "The disc has the opposite kind of charge to the can", "The disc has more charge than the can"], "A", r"""
The charges on a conductor repel each other and move as far apart as they can, so they stay on the **outside**. There is no charge on the inside to pick up.

Option The disc has the same kind of charge as the can would be right if the disc touched the **outside**. Option The disc has the opposite kind of charge to the can is wrong because touching a charged body never gives the opposite charge. Option The disc has more charge than the can is wrong because the disc can only take a share of the charge.
""", "Book 1, page 65")

idea("medium", FIELD, "A coin and a feather are released together from rest at the top of a tall tube. All the air has been pumped out of the tube. What happens?",
     "They reach the bottom together", ["The coin reaches the bottom first", "The feather reaches the bottom first", "They stay at the top"], "B", r"""
With no air in the tube, there is no air resistance. Only gravity acts, and it gives every body the **same acceleration**, whatever its mass.

Option The coin reaches the bottom first is what happens in **air**, because air resistance slows the feather much more. Option The feather reaches the bottom first is wrong because nothing makes the feather fall faster. Option They stay at the top is wrong because gravity acts through a vacuum.
""", "Book 1, pages 69-70")

calc("medium", FIELD, r"A bag of rice has a mass of 75 kg. The acceleration due to gravity is $9.78\text{ m/s}^2$ at the equator and $9.83\text{ m/s}^2$ at the poles. By how much would the **weight** of the bag change if it were taken from the equator to a pole?",
     "3.75 N", ["0.05 N", "733.5 N", "1471 N"], "C", r"""
$W = mg$, and the mass does not change:

$\text{Change} = 75 \times (9.83 - 9.78) = 75 \times 0.05 = 3.75\text{ N}$

The bag weighs 3.75 N **more** at the pole.

Option 0.05 N is the change for a mass of only 1 kg. Option 733.5 N is the whole weight at the equator. Option 1471 N adds the two weights instead of subtracting them.
""", Q(75 * (F("9.83") - F("9.78")), "N"), [Q(F("9.83") - F("9.78"), "N"), Q(75 * F("9.78"), "N"), Q(75 * (F("9.83") + F("9.78")), "N")], rounded=True)

idea("medium", MAGNET, "A steel bar is tested with a bar magnet. Which result proves that the steel bar is **itself** a magnet?",
     "One end of the bar is repelled by the magnet's north pole", ["Both ends of the bar are attracted by the magnet's north pole", "The middle of the bar is attracted by the magnet's north pole", "One end of the bar is attracted by both poles of the magnet"], "D", r"""
A magnet attracts plain steel, so attraction proves nothing. Only two magnets can **repel** each other, so repulsion is the sure test.

Option Both ends of the bar are attracted by the magnet's north pole shows that the bar is **not** a magnet, because a magnet would have one end repelled. Option The middle of the bar is attracted by the magnet's north pole can happen with any piece of steel. Option One end of the bar is attracted by both poles of the magnet also shows that the bar is not a magnet.
""", "follows from Book 1, page 70 (like poles repel)")

idea("medium", MFIELD, "What is the direction of the magnetic field lines **outside** a bar magnet?",
     "From the north pole to the south pole", ["From the south pole to the north pole", "Straight out from both poles", "In circles around the middle of the magnet"], "A", r"""
A field line shows the way a free **north** pole would move. It is repelled by the magnet's north pole and attracted by the south pole, so the lines go from **north to south** outside the magnet.

Option From the south pole to the north pole is the direction **inside** the magnet. Option Straight out from both poles is wrong because the lines enter at the south pole. Option In circles around the middle of the magnet is the kind of field found around a straight wire with a current.
""", "Book 1, page 72")

idea("medium", CHARGE, "A metal rod stands on an insulator. A **positively** charged glass rod is held near the left end of the metal rod but does not touch it. What charges appear on the metal rod?",
     "Negative at the left end, positive at the right end", ["Positive at the left end, negative at the right end", "Positive at both ends", "Negative at both ends"], "B", r"""
The positive glass rod attracts the free electrons in the metal. They move to the **left** end and make it negative. The right end is short of electrons, so it is positive.

Option Positive at the left end, negative at the right end happens when the glass rod is replaced by a **negative** rod. Option Positive at both ends and Option Negative at both ends are wrong because the metal rod has not gained or lost any electrons, so its total charge is still zero.
""", "Book 1, page 63")

calc("medium", CHARGE, r"Two identical metal spheres on insulating stands have charges of $+8\ \mu\text{C}$ and $-2\ \mu\text{C}$. They touch and are then separated. What is the size of the charge on **each** sphere now?",
     r"$3\ \mu\text{C}$", [r"$6\ \mu\text{C}$", r"$5\ \mu\text{C}$", r"$10\ \mu\text{C}$"], "C", r"""
1. Total charge: $+8 + (-2) = +6\ \mu\text{C}$
2. The spheres are identical, so they share it equally: $\dfrac{6}{2} = 3\ \mu\text{C}$ each (positive)

Option $6\ \mu\text{C}$ is the total for the two spheres together. Option $5\ \mu\text{C}$ ignores the minus sign and shares 10. Option $10\ \mu\text{C}$ adds the sizes and does not share them.
""", Q(F(8 - 2, 2), "μC"), [Q(8 - 2, "μC"), Q(F(8 + 2, 2), "μC"), Q(8 + 2, "μC")])

# ======================= HARD =======================
idea("hard", CHARGE, "In an electrophorus, a metal disc with an insulating handle is placed on a **negatively** charged ebonite slab. The disc is touched with a finger. The finger is removed and the disc is lifted by its handle. What charge does the disc have, and why?",
     "Positive, because electrons in the disc were repelled to the Earth", ["Negative, because electrons flowed from the slab into the disc", "Positive, because protons flowed from the Earth into the disc", "None, because ebonite is an insulator"], "D", r"""
The disc touches the slab at only a few points, so almost no charge flows between them. The negative slab **repels** electrons in the disc. When the disc is touched, these electrons go through the finger to the Earth. The disc is left short of electrons, so it is **positive**.

Option Negative, because electrons flowed from the slab into the disc is wrong because ebonite holds its charge and touches the disc at only a few points. Option Positive, because protons flowed from the Earth into the disc is wrong because protons cannot move through metal. Option None, because ebonite is an insulator is wrong because the slab charges the disc by **induction**, which does not need charge to flow from the slab.
""", "Book 1, page 66")

q0 = F("4.8e-9"); me = F("9.1e-31")
calc("hard", CHARGE, r"A plastic comb gains a negative charge of $4.8 \times 10^{-9}\text{ C}$. By how much does its **mass** increase? (Charge on one electron $= 1.6 \times 10^{-19}\text{ C}$, mass of one electron $= 9.1 \times 10^{-31}\text{ kg}$)",
     r"$2.73 \times 10^{-20}\text{ kg}$", [r"$4.37 \times 10^{-39}\text{ kg}$", r"$2.73 \times 10^{-11}\text{ kg}$", r"$1.46 \times 10^{-49}\text{ kg}$"], "A", r"""
1. Number of electrons gained: $n = \dfrac{Q}{e} = \dfrac{4.8 \times 10^{-9}}{1.6 \times 10^{-19}} = 3.0 \times 10^{10}$
2. Mass gained: $3.0 \times 10^{10} \times 9.1 \times 10^{-31} = 2.73 \times 10^{-20}\text{ kg}$

This is far too small to notice.

Option $4.37 \times 10^{-39}\text{ kg}$ multiplies the charge by the mass of an electron and never finds the number of electrons. Option $2.73 \times 10^{-11}\text{ kg}$ leaves out $10^{-9}$ in the charge. Option $1.46 \times 10^{-49}\text{ kg}$ multiplies the mass of one electron by the charge on one electron.
""", Q(q0 / el * me, "kg"), [Q(q0 * me, "kg"), Q(F("4.8") / el * me, "kg"), Q(me * el, "kg")], rounded=True)

idea("hard", CHARGE, "An electroscope has a **negative** charge. A metal plate is held near its cap without touching it, and the leaf falls a little. What can you conclude about the plate?",
     "It is either uncharged or positively charged", ["It must be positively charged", "It must be negatively charged", "It must be uncharged"], "B", r"""
Two different things make the leaf of a negative electroscope fall:

- A **positive** plate attracts electrons up from the leaf to the cap.
- An **uncharged** plate gets a positive charge on the side near the cap by induction, and this also attracts electrons up from the leaf.

So a fall cannot tell you which one it is. Only a **rise** is a sure test.

Option It must be positively charged forgets that an uncharged plate has the same effect. Option It must be negatively charged is wrong because that would make the leaf rise. Option It must be uncharged forgets that a positive plate has the same effect.
""", "Book 1, pages 64-65")

calc("hard", FIELD, r"On the Earth, a stone dropped from a height of 20 m takes 2 s to reach the ground. How long would it take to fall from the same height on the Moon? (Take $g$ on the Moon as $1.6\text{ m/s}^2$ and use $h = \frac{1}{2}gt^2$.)",
     "5 s", ["2 s", "12.5 s", "0.8 s"], "C", r"""
Make $t$ the subject of $h = \dfrac{1}{2}gt^2$:

$t = \sqrt{\dfrac{2h}{g}} = \sqrt{\dfrac{2 \times 20}{1.6}} = \sqrt{25} = 5\text{ s}$

The Moon's gravity is weaker, so the stone takes longer.

Option 2 s takes gravity to be the same on the Moon. Option 12.5 s multiplies 2 s by $\dfrac{10}{1.6}$ and forgets that the time depends on the **square root** of $g$. Option 0.8 s makes the stone fall faster on the Moon.
""", Q(math.sqrt(2 * 20 / 1.6), "s"), [Q(math.sqrt(2 * 20 / 10), "s"), Q(2 * F(10) / F("1.6"), "s"), Q(4 / math.sqrt(2 * 20 / 1.6), "s")], rounded=True)

idea("hard", FIELD, "A 4 kg ball and a 1 kg ball are released from the same height where there is no air. They fall with the same acceleration. Which statement explains why?",
     "The pull of gravity on the 4 kg ball is 4 times as large, but so is its mass", ["The pull of gravity on both balls is the same", "Gravity does not act where there is no air", "The heavier ball is slowed down more by the air"], "D", r"""
Acceleration is force divided by mass. The heavier ball has 4 times the pull **and** 4 times the mass, so the two effects cancel:

$a = \dfrac{F}{m} = \dfrac{mg}{m} = g$

Option The pull of gravity on both balls is the same is wrong because the weights are 40 N and 10 N. Option Gravity does not act where there is no air is wrong because both balls fall, and gravity even acts between the Sun and the planets. Option The heavier ball is slowed down more by the air is wrong because there is no air here.
""", "Book 1, pages 69-70")

idea("hard", MFIELD, "Two identical strong bar magnets lie in a straight line on a table with their **north** poles facing each other. What is true at the point halfway between the two north poles?",
     "The magnetic fields of the two magnets cancel out", ["The magnetic fields of the two magnets add up to make the strongest field", "The field lines of the two magnets cross each other", "The field lines run straight from one north pole to the other"], "A", r"""
At the halfway point, each north pole would push a free north pole away with an equal force, in opposite directions. The two fields **cancel**. This is called a neutral point.

Option The magnetic fields of the two magnets add up to make the strongest field happens when **unlike** poles face each other. Option The field lines of the two magnets cross each other is wrong because field lines never cross. If they did, the field would have two directions at one point. Option The field lines run straight from one north pole to the other is wrong because field lines go from a north pole to a **south** pole.
""", "follows from Book 1, pages 71-72 (like poles repel, direction of lines)")

idea("hard", MAGNET, "A bar magnet is cut in half across its middle. What are the two pieces?",
     "Two complete magnets, each with a north pole and a south pole", ["One piece with only a north pole and one with only a south pole", "Two pieces of steel that are no longer magnets", "One complete magnet and one piece of plain steel"], "B", r"""
A magnet is made of many tiny magnets that all point the same way. Cutting it does not change this, so each piece still has a north pole at one end and a **south** pole at the other.

Option One piece with only a north pole and one with only a south pole is a common mistake. A single pole has never been found on its own. Option Two pieces of steel that are no longer magnets is wrong because cutting does not mix up the directions of the tiny magnets. Strong heating or hammering can do that. Option One complete magnet and one piece of plain steel is wrong because the two pieces are alike.
""", "standard result; not in Book 1, Chapter 6")

paper.write(sys.argv[1])
