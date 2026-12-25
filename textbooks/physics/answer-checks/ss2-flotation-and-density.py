r"""SS2 Flotation and density questions (New School Physics, Book 2, Chapter 4, sections 4.9-4.12, pages 155-167).

Original questions that follow the chapter. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss2-flotation-and-density.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q  # also puts mcq.py on the path
from mcq import Ratio

paper = Paper("Pressure and Flotation")
calc, idea = paper.calc, paper.idea
D, A = "Density and relative density", "Archimedes' principle and flotation"

# ======================= EASY =======================
calc("easy", D, r"A piece of metal has a mass of 540 g and a volume of $200\text{ cm}^3$. What is its density?",
     r"$2.7\text{ g/cm}^3$", [r"$0.37\text{ g/cm}^3$", r"$340\text{ g/cm}^3$", r"$740\text{ g/cm}^3$"], "A", r"""
$\text{Density} = \dfrac{\text{mass}}{\text{volume}} = \dfrac{540}{200} = 2.7\text{ g/cm}^3$

Option $0.37\text{ g/cm}^3$ divides the volume by the mass. Option $340\text{ g/cm}^3$ subtracts the two numbers. Option $740\text{ g/cm}^3$ adds them.
""", Q(2.7, "g/cm^3"), [Q(F(200, 540), "g/cm^3"), Q(340, "g/cm^3"), Q(740, "g/cm^3")], rounded=True)

calc("easy", D, r"The density of kerosene is $800\text{ kg/m}^3$ and the density of water is $1000\text{ kg/m}^3$. What is the relative density of kerosene?",
     "0.8", ["8", "1.25", "800"], "B", r"""
$\text{Relative density} = \dfrac{\text{density of substance}}{\text{density of water}} = \dfrac{800}{1000} = 0.8$

It is a ratio, so it has no unit.

Option 8 makes a mistake with the powers of 10. Option 1.25 divides the wrong way round. Option 800 is the density, not the relative density.
""", F(8, 10), [F(8), F(5, 4), F(800)])

idea("easy", A, "A stone is lowered into water. According to Archimedes' principle, what is the **upthrust** on the stone equal to?",
     "The weight of water displaced", ["The weight of the stone", "The volume of water displaced", "The weight of all the water in the container"], "C", r"""
Archimedes' principle says that the upthrust equals the **weight of the fluid displaced**.

Option The weight of the stone would be right only if the stone floated. Option The volume of water displaced is not a force. The upthrust is the **weight** of that volume. Option The weight of all the water in the container is wrong because the upthrust is the same in a cup or a lake.
""", "Book 2, page 155")

idea("easy", A, "Four solid blocks have the densities given below. Which one **sinks** in fresh water?",
     r"$1200\text{ kg/m}^3$", [r"$250\text{ kg/m}^3$", r"$700\text{ kg/m}^3$", r"$920\text{ kg/m}^3$"], "D", r"""
The density of water is $1000\text{ kg/m}^3$. A solid block sinks if its density is **greater** than this.

Option $250\text{ kg/m}^3$ floats high in the water, like cork. Option $700\text{ kg/m}^3$ floats, like many kinds of wood. Option $920\text{ kg/m}^3$ also floats, but with most of it under water, like ice.
""", "Book 2, page 156")

calc("easy", A, "A yam weighs 8 N in air and seems to weigh 5 N when it is completely under water. What is the upthrust on it?",
     "3 N", ["13 N", "5 N", "1.6 N"], "A", r"""
The upthrust is the apparent loss in weight:

$8 - 5 = 3\text{ N}$

Option 13 N adds the two weights. Option 5 N is the apparent weight in water. Option 1.6 N divides 8 by 5.
""", Q(3, "N"), [Q(13, "N"), Q(5, "N"), Q(1.6, "N")])

idea("easy", D, "What does a **hydrometer** measure?",
     "The relative density of a liquid", ["The depth of a liquid", "The amount of water vapour in the air", "The pressure of a gas"], "B", r"""
A hydrometer floats in a liquid, and the **relative density** of the liquid is read from its stem. It is used, for example, to test the acid in a car battery.

Option The depth of a liquid is measured with a rule or a weighted line. Option The amount of water vapour in the air is measured with a **hygrometer**. The two names are easy to mix up. Option The pressure of a gas is measured with a manometer or a pressure gauge.
""", "Book 2, pages 161-162")

calc("easy", D, r"The density of iron is $7.9\text{ g/cm}^3$. What is this in $\text{kg/m}^3$?",
     r"$7900\text{ kg/m}^3$", [r"$0.0079\text{ kg/m}^3$", r"$79\text{ kg/m}^3$", r"$790\text{ kg/m}^3$"], "C", r"""
$1\text{ g/cm}^3 = \dfrac{10^{-3}\text{ kg}}{10^{-6}\text{ m}^3} = 1000\text{ kg/m}^3$

$7.9 \times 1000 = 7900\text{ kg/m}^3$

Option $0.0079\text{ kg/m}^3$ divides by 1000. Option $79\text{ kg/m}^3$ multiplies by 10 only. Option $790\text{ kg/m}^3$ multiplies by 100 only.
""", Q(7.9, "g/cm^3"), [Q(.0079, "kg/m^3"), Q(79, "kg/m^3"), Q(790, "kg/m^3")])

idea("easy", A, "Why is it easier for a person to float in the sea than in a river?",
     "Sea water is denser than river water", ["Sea water is less dense than river water", "The sea is much deeper than a river", "A person weighs less at the sea"], "D", r"""
Salt makes sea water **denser**. So the person displaces their own weight of sea water with less of the body under the surface.

Option Sea water is less dense than river water is the opposite of the truth. A less dense liquid would make the person sink lower. Option The sea is much deeper than a river does not matter, because the upthrust depends on the water displaced and not on the depth below. Option A person weighs less at the sea is wrong because the person's weight is about the same.
""", "applies Book 2, page 156")

# ======================= MEDIUM =======================
calc("medium", D, "A stone weighs 12 N in air and 9 N when it is completely under water. What is the relative density of the stone?",
     "4", ["1.33", "0.25", "3"], "A", r"""
$\text{Relative density} = \dfrac{\text{weight in air}}{\text{upthrust in water}} = \dfrac{12}{12 - 9} = \dfrac{12}{3} = 4$

Option 1.33 divides the weight in air by the weight in water. Option 0.25 divides the wrong way round. Option 3 is the upthrust in newtons.
""", F(12, 3), [F(12, 9), F(3, 12), F(3)], rounded=True)

calc("medium", A, r"A block of wood of density $600\text{ kg/m}^3$ floats in water of density $1000\text{ kg/m}^3$. What fraction of the block is **above** the water?",
     "0.4", ["0.6", "0.5", "1.67"], "B", r"""
The fraction **under** water is $\dfrac{600}{1000} = 0.6$.

$\text{Fraction above} = 1 - 0.6 = 0.4$

Option 0.6 is the fraction under the water. Option 0.5 would need wood with half the density of water, $500\text{ kg/m}^3$. Option 1.67 divides the wrong way round, and a fraction of the block cannot be more than 1.
""", 1 - F(6, 10), [F(6, 10), F(1, 2), F(10, 6)], rounded=True)

calc("medium", A, r"A metal block of volume $0.002\text{ m}^3$ is completely under oil of density $900\text{ kg/m}^3$. What is the upthrust on the block? (Take $g = 10\text{ m/s}^2$)",
     "18 N", ["1.8 N", "20 N", "9 N"], "C", r"""
The block displaces $0.002\text{ m}^3$ of oil:

$U = V\rho g = 0.002 \times 900 \times 10 = 18\text{ N}$

Option 1.8 N is the **mass** of oil displaced, in kg, without multiplying by $g$. Option 20 N uses the density of water. Option 9 N halves the volume displaced.
""", Q(18, "N"), [Q(1.8, "N"), Q(20, "N"), Q(9, "N")])

idea("medium", A, "Steel is much denser than water, but a steel ship floats. What is the best explanation?",
     "The ship and the air inside it have a lower average density than water", ["The engines of the ship hold it up", "The upthrust on the ship is larger than its weight", "Steel becomes less dense when it is made into a ship"], "D", r"""
The ship is hollow. It displaces a very large volume of water, and its **average density**, with the air inside, is less than that of water.

Option The engines of the ship hold it up is wrong because a ship floats with its engines off. Option The upthrust on the ship is larger than its weight is wrong because the two are **equal** when it floats. If the upthrust were larger, the ship would rise. Option Steel becomes less dense when it is made into a ship is wrong because the density of the steel itself does not change.
""", "Book 2, pages 156-157")

calc("medium", D, "A density bottle has a mass of 25 g when empty, 75 g when full of water and 65 g when full of oil. What is the relative density of the oil?",
     "0.8", ["0.87", "1.25", "1.6"], "A", r"""
The volumes of oil and water are the same:

$\text{Relative density} = \dfrac{\text{mass of oil}}{\text{mass of water}} = \dfrac{65 - 25}{75 - 25} = \dfrac{40}{50} = 0.8$

Option 0.87 forgets to subtract the mass of the bottle. Option 1.25 divides the wrong way round. Option 1.6 divides the mass of the oil by the mass of the bottle.
""", F(40, 50), [F(65, 75), F(50, 40), F(40, 25)], rounded=True)

calc("medium", D, "A glass stopper weighs 10 N in air, 6 N when completely under water and 5 N when completely under a liquid. What is the relative density of the liquid?",
     "1.25", ["0.80", "0.83", "1.20"], "B", r"""
The stopper displaces the same volume of each, so compare the upthrusts:

$\dfrac{\text{upthrust in liquid}}{\text{upthrust in water}} = \dfrac{10 - 5}{10 - 6} = \dfrac{5}{4} = 1.25$

Option 0.80 divides the wrong way round. The upthrust is larger in the liquid, so the liquid must be **denser** than water. Option 0.83 divides the apparent weights, $\dfrac{5}{6}$. Option 1.20 also uses the apparent weights, $\dfrac{6}{5}$.
""", F(5, 4), [F(4, 5), F(5, 6), F(6, 5)], rounded=True)

calc("medium", D, r"$100\text{ cm}^3$ of water is mixed with $300\text{ cm}^3$ of a liquid of density $0.8\text{ g/cm}^3$. The total volume does not change. What is the density of the mixture?",
     r"$0.85\text{ g/cm}^3$", [r"$0.90\text{ g/cm}^3$", r"$1.18\text{ g/cm}^3$", r"$0.95\text{ g/cm}^3$"], "C", r"""
1. Mass of water: $100 \times 1 = 100\text{ g}$
2. Mass of liquid: $300 \times 0.8 = 240\text{ g}$
3. Density: $\dfrac{100 + 240}{100 + 300} = \dfrac{340}{400} = 0.85\text{ g/cm}^3$

Option $0.90\text{ g/cm}^3$ is the average of the two densities, which is right only for equal volumes. Option $1.18\text{ g/cm}^3$ divides the volume by the mass. Option $0.95\text{ g/cm}^3$ mixes up the two volumes.
""", Q(F(340, 400), "g/cm^3"), [Q(.9, "g/cm^3"), Q(F(400, 340), "g/cm^3"), Q(F(300 + 80, 400), "g/cm^3")], rounded=True)

idea("medium", D, "The same hydrometer is floated in two liquids. It sinks **deeper** in liquid X than in liquid Y. What does this show?",
     "X is less dense than Y", ["X is denser than Y", "The hydrometer weighs more in X", "The upthrust is larger in X"], "D", r"""
The hydrometer always displaces its own weight of liquid. In a **less dense** liquid it must displace a larger volume, so it sinks deeper.

Option X is denser than Y would make it float higher in X. Option The hydrometer weighs more in X is wrong because its weight is the same everywhere in the laboratory. Option The upthrust is larger in X is wrong because the upthrust equals the weight of the hydrometer in both liquids.
""", "Book 2, pages 161-162")

calc("medium", A, r"A wooden raft is 2 m long, 1.5 m wide and 0.2 m thick. Its density is $600\text{ kg/m}^3$. What is the greatest load it can carry in water without its top going under? (Density of water $= 1000\text{ kg/m}^3$)",
     "240 kg", ["600 kg", "360 kg", "960 kg"], "A", r"""
1. Volume: $2 \times 1.5 \times 0.2 = 0.6\text{ m}^3$
2. Mass of the raft: $0.6 \times 600 = 360\text{ kg}$
3. Greatest mass of water displaced: $0.6 \times 1000 = 600\text{ kg}$
4. Load: $600 - 360 = 240\text{ kg}$

Option 600 kg forgets that the water must also hold up the raft. Option 360 kg is the mass of the raft. Option 960 kg adds the mass of the raft instead of subtracting it.
""", Q(600 - 360, "kg"), [Q(600, "kg"), Q(360, "kg"), Q(960, "kg")])

idea("medium", A, "A block of ice floats in a glass that is full to the brim with water. What happens to the water level as the ice melts?",
     "It stays the same", ["It rises, and water overflows", "It falls", "It falls and then rises"], "B", r"""
Floating ice displaces its **own weight** of water. When it melts, it becomes exactly that weight of water. So it fills just the space that it displaced under the surface.

Option It rises, and water overflows forgets that ice shrinks when it melts. Option It falls would need the melted ice to take up less space than the part that was under water. Option It falls and then rises is wrong because the balance holds at every moment as the ice melts.
""", "follows from the principle of flotation, Book 2, page 156")

calc("medium", D, """A density bottle is used to find the relative density of dry sand. The table shows the masses.

| Contents | Mass (g) |
|---|---|
| Empty bottle | 30 |
| Bottle and some sand | 80 |
| Bottle, sand and water to the top | 110 |
| Bottle full of water only | 80 |

What is the relative density of the sand?""",
     "2.5", ["1.67", "1", "0.4"], "C", r"""
1. Mass of sand: $80 - 30 = 50\text{ g}$
2. Water that fills the bottle: $80 - 30 = 50\text{ g}$
3. Water added above the sand: $110 - 80 = 30\text{ g}$
4. Water with the same volume as the sand: $50 - 30 = 20\text{ g}$

$\text{Relative density} = \dfrac{50}{20} = 2.5$

Option 1.67 divides by the 30 g of water added. Option 1 divides by all the water that fills the bottle. Option 0.4 divides the wrong way round.
""", F(50, (80 - 30) - (110 - 80)), [F(50, 30), F(50, 50), F(20, 50)], rounded=True)

# ======================= HARD =======================
calc("hard", A, r"A block of wood of volume $0.01\text{ m}^3$ and density $700\text{ kg/m}^3$ is held completely under water by a string tied to the bottom of a tank. What is the tension in the string? (Density of water $= 1000\text{ kg/m}^3$, $g = 10\text{ m/s}^2$)",
     "30 N", ["70 N", "100 N", "170 N"], "D", r"""
The upthrust acts up. The weight and the tension both act down:

1. Upthrust: $0.01 \times 1000 \times 10 = 100\text{ N}$
2. Weight: $0.01 \times 700 \times 10 = 70\text{ N}$
3. Tension: $100 - 70 = 30\text{ N}$

Option 70 N is the weight of the wood. Option 100 N is the upthrust. Option 170 N adds them, as if both acted in the same direction.
""", Q(100 - 70, "N"), [Q(70, "N"), Q(100, "N"), Q(170, "N")])

calc("hard", A, r"A block floats in water with $\frac{3}{4}$ of its volume under the surface. In another liquid it floats with $\frac{5}{6}$ of its volume under the surface. What is the density of this liquid? (Density of water $= 1000\text{ kg/m}^3$)",
     r"$900\text{ kg/m}^3$", [r"$625\text{ kg/m}^3$", r"$1111\text{ kg/m}^3$", r"$750\text{ kg/m}^3$"], "A", r"""
The weight of the block equals the weight of liquid displaced in both cases:

$\dfrac{3}{4} \times 1000 = \dfrac{5}{6} \times \rho$

$\rho = 750 \times \dfrac{6}{5} = 900\text{ kg/m}^3$

Option $625\text{ kg/m}^3$ multiplies 750 by $\dfrac{5}{6}$ instead of dividing. Option $1111\text{ kg/m}^3$ divides the wrong way round. The block sinks deeper, so this liquid must be **less** dense than water. Option $750\text{ kg/m}^3$ is the density of the block.
""", Q(750 / F(5, 6), "kg/m^3"), [Q(750 * F(5, 6), "kg/m^3"), Q(F(5, 6) / F(3, 4) * 1000, "kg/m^3"), Q(750, "kg/m^3")], rounded=True)

calc("hard", D, r"A hollow aluminium ball has a mass of 540 g. When it is completely under water, it displaces 250 g of water. What is the volume of the **hollow space** inside it? (Density of aluminium $= 2.7\text{ g/cm}^3$, density of water $= 1.0\text{ g/cm}^3$)",
     r"$50\text{ cm}^3$", [r"$200\text{ cm}^3$", r"$250\text{ cm}^3$", r"$290\text{ cm}^3$"], "B", r"""
1. Volume of the whole ball = volume of water displaced: $\dfrac{250}{1.0} = 250\text{ cm}^3$
2. Volume of the metal: $\dfrac{540}{2.7} = 200\text{ cm}^3$
3. Hollow space: $250 - 200 = 50\text{ cm}^3$

Option $200\text{ cm}^3$ is the volume of the metal. Option $250\text{ cm}^3$ is the volume of the whole ball. Option $290\text{ cm}^3$ subtracts the two masses.
""", Q(250 - 200, "cm^3"), [Q(200, "cm^3"), Q(250, "cm^3"), Q(290, "cm^3")])

calc("hard", A, r"A balloon holds $10\text{ m}^3$ of hydrogen of density $0.09\text{ kg/m}^3$. The empty balloon has a mass of 4 kg. What is the greatest extra mass it can lift in air of density $1.29\text{ kg/m}^3$?",
     "8.0 kg", ["12.0 kg", "8.9 kg", "12.9 kg"], "C", r"""
1. Mass of air displaced: $10 \times 1.29 = 12.9\text{ kg}$
2. Mass of hydrogen: $10 \times 0.09 = 0.9\text{ kg}$
3. Extra mass: $12.9 - 0.9 - 4 = 8.0\text{ kg}$

Option 12.0 kg forgets the mass of the empty balloon. Option 8.9 kg forgets the mass of the hydrogen. Option 12.9 kg forgets both.
""", Q(F("12.9") - F("0.9") - 4, "kg"), [Q(12, "kg"), Q(8.9, "kg"), Q(12.9, "kg")])

calc("hard", D, r"An alloy is made from **equal masses** of two metals of densities $9\text{ g/cm}^3$ and $3\text{ g/cm}^3$. The total volume does not change. What is the density of the alloy?",
     r"$4.5\text{ g/cm}^3$", [r"$6.0\text{ g/cm}^3$", r"$12.0\text{ g/cm}^3$", r"$2.25\text{ g/cm}^3$"], "D", r"""
Take 9 g of each metal:

- Volumes: $\dfrac{9}{9} = 1\text{ cm}^3$ and $\dfrac{9}{3} = 3\text{ cm}^3$
- Density: $\dfrac{9 + 9}{1 + 3} = \dfrac{18}{4} = 4.5\text{ g/cm}^3$

Option $6.0\text{ g/cm}^3$ is the average of the densities, which is right only for equal **volumes**. Option $12.0\text{ g/cm}^3$ adds the densities. Option $2.25\text{ g/cm}^3$ uses the mass of only one of the metals.
""", Q(F(18, 4), "g/cm^3"), [Q(6, "g/cm^3"), Q(12, "g/cm^3"), Q(F(9, 4), "g/cm^3")])

calc("hard", A, r"A beaker of water stands on a scale. A stone of weight 3 N and volume $100\text{ cm}^3$ hangs from a string and is lowered into the water. It is completely under water but does not touch the beaker. By how much does the scale reading **increase**? (Density of water $= 1000\text{ kg/m}^3$, $g = 10\text{ m/s}^2$)",
     "1 N", ["3 N", "2 N", "0 N"], "A", r"""
The water pushes the stone **up** with the upthrust. By Newton's third law, the stone pushes the water **down** with an equal force:

$U = 100 \times 10^{-6} \times 1000 \times 10 = 1\text{ N}$

The scale reading goes up by 1 N.

Option 3 N would be right if the stone rested on the bottom with the string loose. Option 2 N is the tension in the string. Option 0 N forgets the force of the stone on the water.
""", Q(F(1, 10000) * 1000 * 10, "N"), [Q(3, "N"), Q(2, "N"), Q(0, "N")])

calc("hard", D, "A weighted tube of uniform width floats upright in water with 8 cm of its length under the surface. What length of it is under the surface in a liquid of relative density 1.25?",
     "6.4 cm", ["10 cm", "8 cm", "6.75 cm"], "B", r"""
The tube displaces its own weight in both liquids, so (length under) × (density) is constant:

$8 \times 1 = l \times 1.25$

$l = 6.4\text{ cm}$

Option 10 cm multiplies by 1.25, but the tube floats **higher** in a denser liquid. Option 8 cm forgets that the density has changed. Option 6.75 cm subtracts 1.25 from 8.
""", Q(8 / F(5, 4), "cm"), [Q(10, "cm"), Q(8, "cm"), Q(6.75, "cm")])

paper.write(sys.argv[1])
