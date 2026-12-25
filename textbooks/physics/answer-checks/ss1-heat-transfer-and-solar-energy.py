r"""SS1 Heat transfer and solar energy questions (New School Physics, Book 1, section 4.6 and Chapter 12, pages 48-57 and 110-112).

Original questions that follow the chapters: conduction, convection, radiation, the vacuum flask, land and sea breezes,
and solar collectors. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss1-heat-transfer-and-solar-energy.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q

paper = Paper("Heat Energy")
calc, idea = paper.calc, paper.idea
HEAT, SOLAR = "Heat transfer", "Work Energy and Power / Solar energy"

# ======================= EASY =======================
idea("easy", HEAT, "How does heat from the Sun reach the Earth?",
     "Radiation", ["Conduction", "Convection", "Evaporation"], "A", r"""
Most of the space between the Sun and the Earth is empty. **Radiation** is the only way heat can travel without a material to carry it.

Option Conduction needs particles that pass energy to their neighbours. Option Convection needs a liquid or gas that can move. Option Evaporation is a liquid changing to vapour. It does not carry heat through empty space.
""", "Book 1, pages 48-57")

idea("easy", HEAT, "Which of these is the best conductor of heat?",
     "Copper", ["Glass", "Water", "Air"], "B", r"""
Metals are good conductors of heat, and **copper** is one of the best.

Option Glass is a poor conductor. Option Water is also a poor conductor, like most liquids. Option Air is the poorest conductor of the four, which is why trapped air keeps us warm.
""", "Book 1, pages 48-50")

idea("easy", HEAT, "In which way of transferring heat does the heated material itself move from one place to another?",
     "Convection", ["Conduction", "Radiation", "Reflection"], "C", r"""
In **convection**, a heated liquid or gas becomes less dense and rises, taking its heat with it. Cooler fluid moves in to take its place.

Option Conduction passes heat from particle to particle, but the particles stay in their places. Option Radiation carries heat by waves and needs no material. Option Reflection sends radiation back from a surface. It is not a way of heating.
""", "Book 1, page 51")

idea("easy", HEAT, "Four identical cans are filled with equal amounts of hot water and left in the same room. They differ only in their outer surfaces. Which can keeps its water hot for the longest time?",
     "The polished silver can", ["The dull black can", "The can painted dark green", "The can painted grey"], "D", r"""
A **polished silver** surface is the poorest radiator of heat, so that can loses heat most slowly.

Option The dull black can loses heat fastest, because dull black is the best radiator. Option The can painted dark green and Option The can painted grey both radiate better than a polished surface does.
""", "Book 1, page 54")

idea("easy", SOLAR, "A flat plate solar collector on a roof is used to heat water. What energy change takes place in it?",
     "Solar energy to heat energy", ["Heat energy to solar energy", "Solar energy to sound energy", "Chemical energy to heat energy"], "A", r"""
The dark metal plate absorbs sunlight and gets hot. Water in the pipes carries the **heat** away for use.

Option Heat energy to solar energy is the change written the wrong way round. Option Solar energy to sound energy is wrong because the collector is not made to give out sound. Option Chemical energy to heat energy happens when a fuel such as kerosene burns.
""", "Book 1, pages 110-111")

idea("easy", HEAT, "Why are the handles of many cooking pots made of plastic or wood?",
     "They are poor conductors of heat", ["They are good conductors of heat", "They are good radiators of heat", "They reflect all the heat from the fire"], "B", r"""
Plastic and wood are **poor conductors**, so little heat travels from the hot pot to your hand.

Option They are good conductors of heat describes metals, which would burn your hand. Option They are good radiators of heat is not the reason, because the heat travels along the handle by conduction. Option They reflect all the heat from the fire is wrong because no handle does this.
""", "Book 1, page 50")

idea("easy", HEAT, "What is the purpose of the silvered walls in a vacuum flask?",
     "To reduce heat transfer by radiation", ["To reduce heat transfer by conduction", "To reduce heat loss by evaporation", "To make the flask stronger"], "C", r"""
Shiny silver surfaces are poor radiators and reflect heat well, so they reduce **radiation**.

Option To reduce heat transfer by conduction is done by the vacuum and the stopper. Option To reduce heat loss by evaporation is done by the stopper. Option To make the flask stronger is wrong because the silver is only a very thin coat.
""", "Book 1, pages 55-56")

idea("easy", HEAT, "On a hot afternoon at a beach in Lagos, a **sea breeze** is blowing. In which direction does the air near the ground move?",
     "From the sea to the land", ["From the land to the sea", "Straight up from the sea", "Straight down onto the land"], "D", r"""
In the daytime the land gets hotter than the sea. Warm air over the land rises, and cooler air moves in **from the sea** to take its place.

Option From the land to the sea is the land breeze, which blows at night. Option Straight up from the sea is wrong because the cooler air is over the sea, and cool air does not rise. Option Straight down onto the land is wrong because the air over the land is warm and rises.
""", "Book 1, page 52")

# ======================= MEDIUM =======================
idea("medium", HEAT, "Why is the freezing compartment of many refrigerators placed at the **top**?",
     "Cold air is denser than warm air, so it sinks and cools the rest", ["Cold air is less dense than warm air, so it stays at the top", "Heat travels only downwards by conduction", "The top receives less radiation from the room"], "A", r"""
Air cooled at the top becomes **denser and sinks**. Warmer air rises to take its place and is cooled in turn. This convection current cools the whole refrigerator.

Option Cold air is less dense than warm air, so it stays at the top has the densities the wrong way round. Option Heat travels only downwards by conduction is wrong because conduction works in every direction, and air conducts poorly. Option The top receives less radiation from the room is not the reason, because the cooling inside is done by moving air.
""", "applies convection, Book 1, pages 51-53")

idea("medium", HEAT, """Four rods of the same length and thickness are heated at one end. A pin is fixed with wax at the same distance along each rod. The table shows the time taken for each pin to fall.

| Rod | P | Q | R | S |
|---|---|---|---|---|
| Time (s) | 40 | 95 | 25 | 300 |

Which rod is the best conductor of heat?""",
     "Rod R", ["Rod P", "Rod Q", "Rod S"], "B", r"""
The better the conductor, the sooner the wax melts and the pin falls. **Rod R** has the shortest time, 25 s.

Option Rod P is the second best, at 40 s. Option Rod Q is slower, at 95 s. Option Rod S has the longest time, so it is the **worst** conductor.
""", "same idea as the wax-coated rods, Book 1, page 49")

calc("medium", HEAT, r"The Sun is $1.5 \times 10^{11}\text{ m}$ from the Earth. Its radiation travels at $3.0 \times 10^8\text{ m/s}$. How long does the radiation take to reach the Earth?",
     "500 s", ["0.002 s", "1000 s", "5000 s"], "C", r"""
$t = \dfrac{\text{distance}}{\text{speed}} = \dfrac{1.5 \times 10^{11}}{3.0 \times 10^8} = 0.5 \times 10^3 = 500\text{ s}$

This is a little over 8 minutes.

Option 0.002 s divides the speed by the distance. Option 1000 s is the time to go there **and back**. Option 5000 s makes a mistake with the powers of 10: $0.5 \times 10^3$ is 500.
""", Q(F(15 * 10 ** 10, 3 * 10 ** 8), "s"), [Q(F(3 * 10 ** 8, 15 * 10 ** 10), "s"), Q(1000, "s"), Q(5000, "s")])

calc("medium", SOLAR, r"Sunlight brings 800 W to each square metre of a solar collector. The area of the collector is $2\text{ m}^2$, and it changes 60% of this energy into useful heat. What useful power does it give?",
     "960 W", ["1600 W", "640 W", "480 W"], "D", r"""
1. Power received: $800 \times 2 = 1600\text{ W}$
2. Useful power: $\dfrac{60}{100} \times 1600 = 960\text{ W}$

Option 1600 W is the power received, before any is lost. Option 640 W is the 40% that is **lost**. Option 480 W uses only $1\text{ m}^2$ of the collector.
""", Q(800 * 2 * F(3, 5), "W"), [Q(1600, "W"), Q(1600 * F(2, 5), "W"), Q(800 * F(3, 5), "W")])

idea("medium", HEAT, "On a cold harmattan morning, two thin shirts often keep a person warmer than one shirt that is as thick as both together. Why?",
     "Air trapped between the shirts is a poor conductor", ["Two shirts produce more heat than one shirt", "Air trapped between the shirts is a good conductor", "Two shirts are heavier than one thick shirt"], "A", r"""
The layer of **air** between the shirts cannot move about much and conducts heat very poorly, so the body loses heat slowly.

Option Two shirts produce more heat than one shirt is wrong because clothes do not produce heat. The body does. Option Air trapped between the shirts is a good conductor is wrong because a good conductor would carry heat away faster. Option Two shirts are heavier than one thick shirt does not explain it, because weight does not keep heat in.
""", "Book 1, page 50")

idea("medium", HEAT, "Why is the heating element of an electric kettle placed near the **bottom**?",
     "The heated water rises and cooler water sinks to be heated", ["Water is a good conductor, so the heat passes down quickly", "Cooler water is less dense, so it stays near the element", "Heat can only be radiated upwards"], "B", r"""
Water near the element is heated, becomes less dense and **rises**. Cooler, denser water sinks and is heated in turn. This convection current heats all the water.

Option Water is a good conductor, so the heat passes down quickly is wrong because water conducts poorly. Option Cooler water is less dense, so it stays near the element is wrong because cooler water is **denser**, which is why it sinks. Option Heat can only be radiated upwards is wrong because radiation goes in every direction.
""", "applies convection, Book 1, pages 51-53")

idea("medium", HEAT, "At night, the breeze near the coast usually blows from the land to the sea. What is the reason?",
     "The land cools faster than the sea", ["The sea cools faster than the land", "The land keeps its heat longer than the sea", "The sea stops giving out heat at night"], "C", r"""
After sunset the **land cools faster**, so the sea is warmer than the land. Warm air rises over the sea, and cooler air from the land moves out to replace it.

Option The sea cools faster than the land has them the wrong way round. Option The land keeps its heat longer than the sea says the same wrong thing in other words. Option The sea stops giving out heat at night is wrong because the warm sea heats the air above it, and this makes the air rise.
""", "Book 1, page 52")

idea("medium", SOLAR, "A flat plate solar collector has a sheet of glass above its black metal plate. Which statement best explains what the glass does?",
     "It lets sunlight in and reduces heat loss from the plate", ["It keeps sunlight out so that the plate does not overheat", "It focuses the sunlight onto one point of the plate", "It conducts heat quickly from the plate to the air"], "D", r"""
Sunlight passes through the glass to the plate. The glass also traps a layer of air, so **less heat is lost** upwards from the hot plate.

Option It keeps sunlight out so that the plate does not overheat is wrong because the collector needs the sunlight. Option It focuses the sunlight onto one point of the plate is the job of a curved mirror in a **focusing** collector. Option It conducts heat quickly from the plate to the air is wrong because glass conducts poorly, and this would waste heat.
""", "Book 1, page 111")

idea("medium", HEAT, "A vacuum flask keeps hot tea hot. It also keeps cold zobo cold. Why can it do both?",
     "It slows down heat flow both out of the flask and into it", ["It gives heat to hot drinks and takes heat from cold drinks", "It lets heat pass in one direction only", "It stores cold in its silvered walls"], "A", r"""
The flask reduces conduction, convection and radiation in **both** directions. Hot tea loses heat slowly, and cold zobo gains heat slowly.

Option It gives heat to hot drinks and takes heat from cold drinks is wrong because the flask has no source of heat and no way to cool. Option It lets heat pass in one direction only is wrong because that would work for only one of the drinks. Option It stores cold in its silvered walls is wrong because "cold" is only a lack of heat and cannot be stored.
""", "Book 1, pages 55-56")

calc("medium", SOLAR, "A small solar panel gives an electrical power of 5 W for 6 hours. How much electrical energy does it give?",
     "108,000 J", ["30 J", "1800 J", "18,000 J"], "B", r"""
Change the time to seconds: $6 \times 60 \times 60 = 21{,}600\text{ s}$

$E = Pt = 5 \times 21{,}600 = 108{,}000\text{ J}$

Option 30 J leaves the time in hours. Option 1800 J changes the time to minutes, not seconds. Option 18,000 J is the energy for only one hour.
""", Q(5 * 6 * 3600, "J"), [Q(5 * 6, "J"), Q(5 * 6 * 60, "J"), Q(5 * 3600, "J")])

idea("medium", HEAT, "Why do metals conduct heat much better than most other solids?",
     "They have free electrons that carry energy quickly", ["Their particles are free to move from place to place", "They are always warmer than other solids", "They have air spaces between their particles"], "C", r"""
In every solid, heat is passed on by vibrating particles. Metals also have **free electrons**, which move quickly from the hot end and share their energy.

Option Their particles are free to move from place to place describes a liquid or a gas. The atoms of a solid only vibrate in their places. Option They are always warmer than other solids is wrong because objects left in the same room reach the same temperature. Option They have air spaces between their particles is wrong because air would make them poor conductors.
""", "standard explanation; Book 1, page 49 gives the vibrating-particle part")

# ======================= HARD =======================
idea("hard", HEAT, r"Two metal cans are identical, but one is dull black and the other is polished. Both are filled with water at $90^\circ\text{C}$. Later the test is repeated with water at $5^\circ\text{C}$. The room is at $30^\circ\text{C}$ each time. What happens?",
     "The water in the black can cools faster and also warms faster", ["The water in the black can cools faster but warms more slowly", "The water in the polished can cools faster and also warms faster", "The water in both cans cools and warms at the same rate"], "D", r"""
A dull black surface is the best **radiator** and also the best **absorber**.

- Hot water: the black can gives out heat faster, so its water cools faster.
- Cold water: the black can takes in heat from the room faster, so its water warms faster.

Option The water in the black can cools faster but warms more slowly forgets that a good radiator is also a good absorber. Option The water in the polished can cools faster and also warms faster has the two cans the wrong way round. Option The water in both cans cools and warms at the same rate ignores the effect of the surface.
""", "Book 1, page 54")

calc("hard", SOLAR, r"Sunlight brings 1000 W to each square metre of a solar water heater. The heater has an area of $1.5\text{ m}^2$ and an efficiency of 40%. How much useful heat does it give in 2 hours?",
     "4.32 MJ", ["10.8 MJ", "6.48 MJ", "0.072 MJ"], "A", r"""
1. Power received: $1000 \times 1.5 = 1500\text{ W}$
2. Useful power: $0.4 \times 1500 = 600\text{ W}$
3. Time: $2 \times 3600 = 7200\text{ s}$
4. Energy: $600 \times 7200 = 4{,}320{,}000\text{ J} = 4.32\text{ MJ}$

Option 10.8 MJ is all the energy received and forgets the efficiency. Option 6.48 MJ is the 60% that is lost. Option 0.072 MJ changes 2 hours to 120 minutes and uses it as seconds.
""", Q(600 * 7200 / F(10 ** 6), "MJ"), [Q(1500 * 7200 / F(10 ** 6), "MJ"), Q(900 * 7200 / F(10 ** 6), "MJ"), Q(600 * 120 / F(10 ** 6), "MJ")])

calc("hard", SOLAR, r"A clinic needs 1200 W of useful heat from a solar collector. Sunlight brings 800 W to each square metre, and the collector is 50% efficient. What area of collector is needed?",
     r"$3\text{ m}^2$", [r"$1.5\text{ m}^2$", r"$0.75\text{ m}^2$", r"$6\text{ m}^2$"], "B", r"""
1. Useful power from each square metre: $\dfrac{50}{100} \times 800 = 400\text{ W}$
2. Area: $\dfrac{1200}{400} = 3\text{ m}^2$

Option $1.5\text{ m}^2$ leaves out the efficiency: $1200 \div 800$. Option $0.75\text{ m}^2$ halves the area instead of doubling it. Option $6\text{ m}^2$ allows for the efficiency twice.
""", Q(F(1200, 400), "m^2"), [Q(F(1200, 800), "m^2"), Q(F(1200, 800) / 2, "m^2"), Q(F(1200, 800) * 4, "m^2")])

idea("hard", HEAT, "The seal of a vacuum flask breaks, and air fills the space between its silvered walls. By which processes does heat now pass more easily between the walls?",
     "Conduction and convection", ["Radiation only", "Radiation and evaporation", "Evaporation only"], "C", r"""
Conduction and convection both need a material. The vacuum stopped them, but air allows both.

The walls are still silvered, so radiation is still small.

Option Radiation only is wrong because the vacuum never stopped radiation. The silvering reduces it, and the silvering has not changed. Option Radiation and evaporation is wrong for the same reason, and no liquid evaporates between the walls. Option Evaporation only is wrong because the drink is inside the flask, not between its walls.
""", "follows from Book 1, pages 55-56")

idea("hard", HEAT, "Ice floats at the **top** of a long test tube of water. The tube is heated gently at the **bottom**. What happens, and why?",
     "The ice soon melts, because hot water rises to it", ["The ice lasts a long time, because water is a poor conductor", "The ice lasts a long time, because hot water stays at the bottom", "The ice soon melts, because water is a good conductor"], "D", r"""
Water heated at the bottom becomes less dense and **rises** to the ice. Convection carries the heat up quickly.

Option The ice lasts a long time, because water is a poor conductor would be right if the ice were held at the bottom and the **top** were heated. Then there would be no convection down to the ice. Option The ice lasts a long time, because hot water stays at the bottom is wrong because hot water is less dense and rises. Option The ice soon melts, because water is a good conductor gives the wrong reason, since water conducts poorly.
""", "reverse of the experiment in Book 1, page 49")

idea("hard", SOLAR, "The black plate of a solar collector is left in steady sunlight with no water flowing. Its temperature rises and then stays constant. Why does it stop rising?",
     "It loses heat as fast as it absorbs energy from the Sun", ["It has stopped absorbing energy from the Sun", "It has stopped losing heat to its surroundings", "It has absorbed all the energy that the Sun can give"], "A", r"""
The hotter the plate gets, the faster it loses heat. At some temperature, the **heat lost each second equals the energy absorbed each second**. The plate then gains nothing overall, so its temperature is constant.

Option It has stopped absorbing energy from the Sun is wrong because the sunlight is steady and the plate is still black. If it did stop, the plate would cool. Option It has stopped losing heat to its surroundings is wrong because then its temperature would go on rising. Option It has absorbed all the energy that the Sun can give is wrong because the Sun goes on giving energy.
""", "Book 1, page 111")

calc("hard", SOLAR, r"A curved mirror of area $0.5\text{ m}^2$ faces sunlight that brings 800 W to each square metre. It focuses all this light onto a spot of area $0.002\text{ m}^2$. How much power does each square metre of the **spot** receive?",
     r"$2.0 \times 10^5\text{ W/m}^2$", [r"$800\text{ W/m}^2$", r"$3.2\text{ W/m}^2$", r"$0.8\text{ W/m}^2$"], "B", r"""
1. Power collected by the mirror: $800 \times 0.5 = 400\text{ W}$
2. This falls on $0.002\text{ m}^2$: $\dfrac{400}{0.002} = 2.0 \times 10^5\text{ W/m}^2$

The light is made 250 times stronger, so the spot gets very hot.

Option $800\text{ W/m}^2$ is the strength of the light before it is focused. Option $3.2\text{ W/m}^2$ makes the light 250 times **weaker**. Option $0.8\text{ W/m}^2$ multiplies 400 W by the area of the spot instead of dividing.
""", Q(400 / F(2, 1000), "W/m^2"), [Q(800, "W/m^2"), Q(F(800, 250), "W/m^2"), Q(400 * F(2, 1000), "W/m^2")])

paper.write(sys.argv[1])
