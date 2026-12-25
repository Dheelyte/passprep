r"""SS1 Particle nature of matter and crystals questions (New School Physics, Book 1, Chapters 8 and 10, pages 89-94 and 101-103).

Original questions that follow the chapters: evidence for particles, atoms and molecules, size of a molecule, states of
matter, crystalline and amorphous solids. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss1-particles-and-crystals.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q

paper = Paper("Properties of Matter")
calc, idea = paper.calc, paper.idea
KIN, CRY = "Structure of matter and kinetic theory", "Crystal structure"

# ======================= EASY =======================
idea("easy", KIN, "What is **Brownian motion**?",
     "The random zig-zag movement of tiny particles in a liquid or gas", ["The steady flow of a liquid through a narrow tube", "The rise of a heated liquid or gas", "The vibration of a stretched string"], "A", r"""
Tiny particles such as pollen in water or smoke in air move about in **random zig-zag** paths, because fast molecules keep hitting them.

Option The steady flow of a liquid through a narrow tube is ordered, not random. Option The rise of a heated liquid or gas is convection. Option The vibration of a stretched string is a regular to-and-fro movement.
""", "Book 1, pages 89 and 92")

idea("easy", KIN, "Which of these has a fixed volume but **no** fixed shape?",
     "A liquid", ["A solid", "A gas", "A crystal"], "B", r"""
The molecules of a **liquid** stay close together but can move past one another. So the volume is fixed, and the liquid takes the shape of its container.

Option A solid has both a fixed volume and a fixed shape. Option A gas has neither, because it spreads to fill its container. Option A crystal is a kind of solid.
""", "Book 1, pages 92-93")

idea("easy", KIN, "Which particle in the nucleus of an atom has **no** electric charge?",
     "Neutron", ["Proton", "Electron", "Ion"], "C", r"""
The nucleus contains protons and neutrons. The **neutron** has no charge.

Option Proton is in the nucleus but has a positive charge. Option Electron has a negative charge and moves around the nucleus, not inside it. Option Ion is a whole atom, or group of atoms, that has gained or lost electrons.
""", "Book 1, page 90")

idea("easy", CRY, "Which of these solids is **amorphous** (not crystalline)?",
     "Glass", ["Common salt", "Ice", "Copper"], "D", r"""
In an amorphous solid, the particles have no regular pattern. **Glass** is an example, and so are most plastics.

Option Common salt forms crystals shaped like small cubes. Option Ice is made of water molecules in a regular pattern. Option Copper is a metal, and metals are made of many small crystals.
""", "Book 1, pages 101-102")

idea("easy", KIN, "A bottle of perfume is opened in a room where the air is still. Soon it can be smelt on the other side of the room. What is the spreading of the perfume through the air called?",
     "Diffusion", ["Osmosis", "Capillarity", "Condensation"], "A", r"""
The perfume molecules move about at random and spread from where there are many to where there are few. This is **diffusion**.

Option Osmosis is the movement of a solvent such as water through a membrane that lets only some molecules pass. Option Capillarity is the rise or fall of a liquid in a narrow tube. Option Condensation is a vapour changing to a liquid.
""", "Book 1, page 92")

idea("easy", KIN, "About how big is a small molecule?",
     r"$10^{-9}\text{ m}$", [r"$10^{-3}\text{ m}$", r"$10^{-5}\text{ m}$", r"$10^{-15}\text{ m}$"], "B", r"""
Small molecules measure about $10^{-10}\text{ m}$ to $10^{-9}\text{ m}$, far too small to see with an ordinary microscope.

Option $10^{-3}\text{ m}$ is 1 mm, about the size of a grain of sand. Option $10^{-5}\text{ m}$ is about the size of a cell in the body. Option $10^{-15}\text{ m}$ is about the size of a proton, which is much smaller than an atom.
""", "Book 1, page 90")

idea("easy", CRY, "How are the particles arranged in a crystal?",
     "In a regular pattern that repeats", ["At random, with no pattern", "In long tangled chains", "Far apart and moving freely"], "C", r"""
A crystal is built from the same small unit **repeated** over and over in all directions. The whole arrangement is called a lattice.

Option At random, with no pattern describes the particles in a liquid or in glass. Option In long tangled chains describes many plastics, which are amorphous. Option Far apart and moving freely describes a gas.
""", "Book 1, page 101")

idea("easy", CRY, "Salt water is left in a dish until all the water evaporates. What shape are the crystals of common salt that form?",
     "Cubes", ["Spheres", "Long needles", "Cylinders"], "D", r"""
In common salt, the sodium and chloride ions sit at the corners of tiny cubes. So the crystals grow with flat faces that meet at right angles, as **cubes**.

Option Spheres have no flat faces, but crystals do. Option Long needles are the shape of some other crystals, but not of common salt. Option Cylinders have curved sides, so they are not a crystal shape.
""", "Book 1, page 101")

# ======================= MEDIUM =======================
idea("medium", KIN, "Smoke in a small glass box is lit from the side and viewed through a microscope. Bright specks are seen to jerk about. What causes this?",
     "Air molecules hit each speck unevenly from different sides", ["The light pushes the specks in the direction it travels", "The specks are alive and move by themselves", "The specks fall slowly because of gravity"], "A", r"""
Invisible **air molecules** move fast and hit each smoke speck from all sides. At any moment there are more hits on one side than on another, so the speck is pushed that way. This changes all the time, which gives the zig-zag path.

Option The light pushes the specks in the direction it travels is wrong because the specks would then all move one way. Option The specks are alive and move by themselves is wrong because smoke is only bits of ash and tar. Option The specks fall slowly because of gravity is wrong because they would move only downwards.
""", "Book 1, page 91")

calc("medium", KIN, r"An oil drop of volume $5.0 \times 10^{-10}\text{ m}^3$ spreads on water to form a film of area $0.25\text{ m}^2$. How thick is the film?",
     r"$2.0 \times 10^{-9}\text{ m}$", [r"$1.25 \times 10^{-10}\text{ m}$", r"$5.0 \times 10^{8}\text{ m}$", r"$8.0 \times 10^{-9}\text{ m}$"], "B", r"""
The volume of the oil does not change, and volume = area × thickness:

$\text{Thickness} = \dfrac{V}{A} = \dfrac{5.0 \times 10^{-10}}{0.25} = 2.0 \times 10^{-9}\text{ m}$

If the film is one molecule thick, this is about the size of an oil molecule.

Option $1.25 \times 10^{-10}\text{ m}$ multiplies by the area. Option $5.0 \times 10^{8}\text{ m}$ divides the area by the volume. Option $8.0 \times 10^{-9}\text{ m}$ divides by the area twice.
""", Q(F("5.0e-10") * 4, "m"), [Q(F("5.0e-10") / 4, "m"), Q(F(1, 4) / F("5.0e-10"), "m"), Q(F("5.0e-10") * 16, "m")])

idea("medium", KIN, "Why is a gas much easier to compress than a liquid?",
     "The molecules of a gas are far apart", ["The molecules of a gas are softer", "The molecules of a gas are not moving", "The molecules of a gas attract each other strongly"], "C", r"""
There is a lot of **empty space** between gas molecules, so they can be pushed closer together. In a liquid, the molecules are already almost touching.

Option The molecules of a gas are softer is wrong because the same molecules make up steam and water. Only the spacing is different. Option The molecules of a gas are not moving is wrong because they move very fast. Option The molecules of a gas attract each other strongly is wrong because the forces between them are very weak.
""", "Book 1, page 93")

idea("medium", KIN, r"Ice at $0^\circ\text{C}$ is heated and melts, but the temperature stays at $0^\circ\text{C}$ until all the ice has gone. What does the heat do during this time?",
     "It overcomes the forces that hold the molecules in place", ["It makes the molecules bigger", "It makes the molecules move much faster", "It is all lost to the air"], "D", r"""
In ice, the molecules are held in fixed places by the forces between them. The heat is used to **overcome these forces**, so the molecules can move past one another. The average speed of the molecules does not change, so the temperature does not change.

Option It makes the molecules bigger is wrong because molecules do not grow when heated. Option It makes the molecules move much faster would raise the temperature. Option It is all lost to the air is wrong because the ice would then not melt.
""", "Book 1, page 93")

calc("medium", KIN, "A neutral atom of sodium has 11 protons and 12 neutrons in its nucleus. How many electrons does it have?",
     "11", ["12", "23", "1"], "A", r"""
In a neutral atom, the negative charge must balance the positive charge. So the number of **electrons** equals the number of **protons**: 11.

Option 12 is the number of neutrons, which have no charge. Option 23 adds the protons and the neutrons. Option 1 subtracts them.
""", F(11), [F(12), F(11 + 12), F(12 - 11)])

idea("medium", KIN, "In which of these cases does the gas diffuse **fastest** through still air?",
     r"Hydrogen at $60^\circ\text{C}$", [r"Hydrogen at $20^\circ\text{C}$", r"Carbon dioxide at $60^\circ\text{C}$", r"Carbon dioxide at $20^\circ\text{C}$"], "B", r"""
Light molecules move faster than heavy ones, and all molecules move faster when they are hotter. The fastest case is the **light gas at the higher temperature**.

Option Hydrogen at $20^\circ\text{C}$ is the light gas, but it is cooler. Option Carbon dioxide at $60^\circ\text{C}$ is hot, but its molecules are much heavier. Option Carbon dioxide at $20^\circ\text{C}$ is both heavy and cooler, so it is the slowest.
""", "Book 1, page 92")

idea("medium", CRY, "In a **body-centred cubic** crystal such as iron, there is one atom at each corner of a cube and one at its centre. How many nearest neighbours does the atom at the centre have?",
     "8", ["6", "12", "4"], "C", r"""
The nearest atoms to the centre are at the **corners** of the cube, and a cube has 8 corners.

Option 6 is the number of faces of a cube. It is also the number of nearest neighbours in a simple cubic crystal. Option 12 is the number of edges of a cube. It is also the number of nearest neighbours in a face-centred cubic crystal. Option 4 counts the corners of only one face.
""", "Book 1, page 102")

idea("medium", CRY, "A solid is heated slowly. It becomes softer and softer and finally flows, but its temperature never stays constant on the way. What kind of solid is it?",
     "Amorphous", ["Crystalline", "A pure metal", "Face-centred cubic"], "D", r"""
An **amorphous** solid has no regular pattern, so the forces between its particles are not all alike. It softens little by little and has no definite melting point.

Option Crystalline solids melt suddenly, at a constant temperature. Option A pure metal is crystalline, so it also has a definite melting point. Option Face-centred cubic is a kind of crystal, so it melts at a definite temperature too.
""", "Book 1, pages 102-103")

idea("medium", KIN, "A lump of sugar at the bottom of a cup spreads through hot tea much faster than through iced tea, even without stirring. Why?",
     "Molecules move faster at a higher temperature", ["Molecules are smaller at a higher temperature", "Molecules attract each other more at a higher temperature", "Molecules are heavier at a lower temperature"], "A", r"""
The kinetic energy of molecules increases with temperature. In hot tea the molecules **move faster**, so the sugar breaks up and diffuses faster.

Option Molecules are smaller at a higher temperature is wrong because their size does not change with temperature. Option Molecules attract each other more at a higher temperature is wrong because a stronger pull would slow the spreading. Option Molecules are heavier at a lower temperature is wrong because the mass of a molecule does not change.
""", "Book 1, pages 92-93")

calc("medium", CRY, "In a **face-centred cubic** unit cell, there is a particle at each corner of the cube and one at the centre of each face. How many particles are shown in a drawing of one such cell?",
     "14", ["9", "12", "8"], "B", r"""
A cube has 8 corners and 6 faces:

$8 + 6 = 14$

Option 9 is for a **body-centred** cell: 8 corners and 1 at the centre. Option 12 is the number of edges of a cube. Option 8 counts only the corners.
""", F(8 + 6), [F(8 + 1), F(12), F(8)])

idea("medium", KIN, "Which observation shows that the particles of a solid **attract** one another?",
     "A large force is needed to pull a steel wire apart", ["A steel block is very hard to squeeze smaller", "A steel ball expands when it is heated", "Camphor can be smelt some distance away"], "C", r"""
To break the wire, the force must overcome the **attraction** between its particles.

Option A steel block is very hard to squeeze smaller shows that the particles **repel** when they are pushed too close. Option A steel ball expands when it is heated shows that the particles vibrate more and move further apart. Option Camphor can be smelt some distance away shows that some particles can **escape** from the solid.
""", "follows from Book 1, pages 92-93 (intermolecular forces)")

# ======================= HARD =======================
V = F("1.54e-10"); pi = F(22, 7); r = F(14, 100)
calc("hard", KIN, r"An oil drop of volume $1.54 \times 10^{-10}\text{ m}^3$ spreads on water to form a circular film of **diameter** 0.28 m. What is the thickness of the film? (Take $\pi = \frac{22}{7}$)",
     r"$2.5 \times 10^{-9}\text{ m}$", [r"$6.3 \times 10^{-10}\text{ m}$", r"$7.9 \times 10^{-9}\text{ m}$", r"$1.8 \times 10^{-10}\text{ m}$"], "D", r"""
1. Radius: $\dfrac{0.28}{2} = 0.14\text{ m}$
2. Area: $\pi r^2 = \dfrac{22}{7} \times 0.14^2 = 0.0616\text{ m}^2$
3. Thickness: $\dfrac{V}{A} = \dfrac{1.54 \times 10^{-10}}{0.0616} = 2.5 \times 10^{-9}\text{ m}$

Option $6.3 \times 10^{-10}\text{ m}$ uses the diameter as the radius. Option $7.9 \times 10^{-9}\text{ m}$ leaves out $\pi$. Option $1.8 \times 10^{-10}\text{ m}$ divides by the **circumference**, 0.88 m, instead of the area.
""", Q(V / (pi * r * r), "m"), [Q(V / (pi * 4 * r * r), "m"), Q(V / (r * r), "m"), Q(V / (2 * pi * r), "m")], rounded=True)

mw = F("3.0e-26")
calc("hard", KIN, r"The mass of one molecule of water is about $3.0 \times 10^{-26}\text{ kg}$. How many molecules are there in 180 g of water?",
     r"$6.0 \times 10^{24}$", [r"$6.0 \times 10^{27}$", r"$5.4 \times 10^{-27}$", r"$1.7 \times 10^{-25}$"], "A", r"""
Use the same unit for both masses: $180\text{ g} = 0.18\text{ kg}$

$\text{Number} = \dfrac{0.18}{3.0 \times 10^{-26}} = 6.0 \times 10^{24}$

Option $6.0 \times 10^{27}$ leaves the mass in grams. Option $5.4 \times 10^{-27}$ multiplies the two masses. Option $1.7 \times 10^{-25}$ divides the wrong way round. The number of molecules cannot be less than 1.
""", F(18, 100) / mw, [180 / mw, F(18, 100) * mw, mw / F(18, 100)], rounded=True)

dm = F("4.0e-10")
calc("hard", KIN, r"The diameter of a molecule is $4.0 \times 10^{-10}\text{ m}$. How many of these molecules, side by side in a straight line, would make a length of 1 mm?",
     r"$2.5 \times 10^{6}$", [r"$2.5 \times 10^{9}$", r"$4.0 \times 10^{-13}$", r"$4.0 \times 10^{-7}$"], "B", r"""
Change the length to metres: $1\text{ mm} = 1 \times 10^{-3}\text{ m}$

$\text{Number} = \dfrac{1 \times 10^{-3}}{4.0 \times 10^{-10}} = 2.5 \times 10^{6}$

That is two and a half million molecules in one millimetre.

Option $2.5 \times 10^{9}$ uses 1 m instead of 1 mm. Option $4.0 \times 10^{-13}$ multiplies the two lengths. Option $4.0 \times 10^{-7}$ divides the wrong way round.
""", F(1, 1000) / dm, [1 / dm, F(1, 1000) * dm, dm / F(1, 1000)])

idea("hard", KIN, "Smoke specks in air show Brownian motion, but a table tennis ball hanging on a thread in the same air does not jerk about. What is the best explanation?",
     "So many molecules hit the ball at once that their pushes almost balance", ["Air molecules do not hit large objects", "Air molecules stop moving when they are near large objects", "The ball is not made of molecules"], "C", r"""
A huge number of air molecules hit the ball on every side at every moment, so the pushes **almost balance**. The ball also has a much greater mass, so any small push that is left over hardly moves it. A tiny speck is hit by far fewer molecules, so the pushes on it are often uneven.

Option Air molecules do not hit large objects is wrong because these hits are what cause air pressure. Option Air molecules stop moving when they are near large objects is wrong because molecules are always moving. Option The ball is not made of molecules is wrong because all matter is made of particles.
""", "follows from Book 1, page 91")

idea("hard", CRY, r"""A hot liquid is left to cool and becomes solid. The table shows its temperature.

| Time (min) | 0 | 2 | 4 | 6 | 8 | 10 |
|---|---|---|---|---|---|---|
| Temperature (°C) | 95 | 80 | 80 | 80 | 71 | 60 |

What can be concluded about the substance?""",
     r"It is crystalline, and it melts at $80^\circ\text{C}$", [r"It is crystalline, and it melts at $95^\circ\text{C}$", "It is amorphous, and it has no fixed melting point", "It lost no heat between 2 and 6 minutes"], "D", r"""
The temperature stays at $80^\circ\text{C}$ for some time while the liquid turns to solid. A **constant temperature** during freezing shows that the solid is crystalline. A pure substance melts and freezes at the same temperature, $80^\circ\text{C}$.

Option It is crystalline, and it melts at $95^\circ\text{C}$ uses only the starting temperature, when it was already a liquid. Option It is amorphous, and it has no fixed melting point would need a temperature that falls all the time, with no flat part. Option It lost no heat between 2 and 6 minutes is wrong because it was still hotter than the room. The heat it lost came from the change to a solid.
""", "Book 1, page 102")

idea("hard", KIN, "When methylated spirit evaporates from your skin, the spirit that is left gets colder. How does the kinetic theory explain this?",
     "The fastest molecules escape, so the average energy of the rest falls", ["The slowest molecules escape, so the average energy of the rest falls", "All the molecules slow down when they touch the air", "The molecules left behind become smaller"], "A", r"""
Only the **fastest** molecules have enough energy to break away from the surface. The molecules that are left have a lower average kinetic energy, and this means a lower temperature. The spirit then takes heat from your skin, which feels cool.

Option The slowest molecules escape, so the average energy of the rest falls is wrong because slow molecules cannot escape. If they did, the average would **rise**. Option All the molecules slow down when they touch the air is wrong because the air may even be warmer than the spirit. Option The molecules left behind become smaller is wrong because molecules do not change in size.
""", "follows from Book 1, page 93 (evaporation)")

calc("hard", KIN, r"When water boils, $1\text{ cm}^3$ of water becomes about $1700\text{ cm}^3$ of steam. About how many times further apart are the molecules in steam than in water?",
     "12 times", ["1700 times", "41 times", "567 times"], "B", r"""
Each molecule has 1700 times as much **volume**. Volume depends on the **cube** of a length, so take the cube root:

$\sqrt[3]{1700} \approx 12$

Check: $12^3 = 1728$.

Option 1700 times is the increase in volume, not in distance. Option 41 times takes the square root, which would be right for an area. Option 567 times divides 1700 by 3 instead of taking the cube root.
""", F(round(1700 ** (1 / 3) * 10 ** 6), 10 ** 6), [F(1700), F(round(1700 ** .5 * 10 ** 6), 10 ** 6), F(1700, 3)], rounded=True)

paper.write(sys.argv[1])
