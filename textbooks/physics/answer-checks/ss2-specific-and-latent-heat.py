r"""SS2 Specific and latent heat questions (New School Physics, Book 2, Chapter 9, sections 9.1-9.2, pages 217-228).

Original questions that follow the chapter. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss2-specific-and-latent-heat.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q  # also puts mcq.py on the path
from mcq import Ratio

paper = Paper("Heat Energy")
calc, idea = paper.calc, paper.idea
C, L = "Specific heat capacity", "Latent heat"
CW, LF, LV = 4200, 336000, 2260000

# ======================= EASY =======================
calc("easy", C, r"How much heat raises the temperature of 2 kg of water by $30^\circ\text{C}$? (Specific heat capacity of water $= 4200\text{ J kg}^{-1}\text{ K}^{-1}$)",
     "252 kJ", ["126 kJ", "8.4 kJ", "63 kJ"], "A", r"""
$H = mc\theta = 2 \times 4200 \times 30 = 252\,000\text{ J} = 252\text{ kJ}$

Option 126 kJ leaves out the mass. Option 8.4 kJ leaves out the rise in temperature. Option 63 kJ divides by the mass instead of multiplying.
""", Q(2 * CW * 30, "J"), [Q(CW * 30, "J"), Q(2 * CW, "J"), Q(CW * 15, "J")])

calc("easy", C, r"A brass weight has a mass of 0.5 kg. The specific heat capacity of brass is $380\text{ J kg}^{-1}\text{ K}^{-1}$. What is the **heat capacity** of the weight?",
     "190 J/K", ["760 J/K", "380 J/K", "380.5 J/K"], "B", r"""
$\text{Heat capacity} = mc = 0.5 \times 380 = 190\text{ J/K}$

This is the heat that warms the whole weight by 1 K.

Option 760 J/K divides by the mass. Option 380 J/K is the heat for each **kilogram**, not for the weight. Option 380.5 J/K adds the two numbers.
""", Q(190, "J/K"), [Q(760, "J/K"), Q(380, "J/K"), Q(380.5, "J/K")])

calc("easy", L, r"How much heat melts 0.5 kg of ice at $0^\circ\text{C}$ to water at $0^\circ\text{C}$? (Specific latent heat of fusion of ice $= 336\,000\text{ J/kg}$)",
     "168 kJ", ["672 kJ", "336 kJ", "0 kJ"], "C", r"""
$H = ml = 0.5 \times 336\,000 = 168\,000\text{ J} = 168\text{ kJ}$

Option 672 kJ divides by the mass. Option 336 kJ is the heat for 1 kg. Option 0 kJ comes from the thought that no change in temperature means no heat, but melting needs heat.
""", Q(LF / 2, "J"), [Q(LF * 2, "J"), Q(LF, "J"), Q(0, "J")])

idea("easy", L, "What is **latent heat**?",
     "Heat that changes the state of a substance without changing its temperature", ["Heat that raises the temperature of a substance by 1 K", "Heat that a substance loses to the air", "Heat that is stored in a hot solid"], "D", r"""
"Latent" means hidden. During melting or boiling the heat does not show on a thermometer, because it is used to **separate the molecules**.

Option Heat that raises the temperature of a substance by 1 K is the **heat capacity**. Option Heat that a substance loses to the air is only a loss of heat. Option Heat that is stored in a hot solid describes its internal energy.
""", "Book 2, page 223")

idea("easy", C, "Equal masses of water and iron receive the same amount of heat. The iron becomes much hotter than the water. Why?",
     "Iron has a smaller specific heat capacity", ["Iron has a larger specific heat capacity", "Iron is denser than water", "Iron is a solid and water is a liquid"], "A", r"""
$\theta = \dfrac{H}{mc}$. For the same heat and the same mass, a **smaller** specific heat capacity gives a larger rise in temperature.

Option Iron has a larger specific heat capacity would make the iron warm up **less**. Option Iron is denser than water is true, but the masses are equal, so density does not matter. Option Iron is a solid and water is a liquid is true, but the state alone does not decide the rise in temperature.
""", "applies Book 2, page 217")

idea("easy", L, "What happens to the temperature of a pure crystalline substance while it is **freezing**?",
     "It stays constant", ["It falls steadily", "It rises steadily", "It falls and then rises"], "B", r"""
While it freezes, the substance gives out **latent heat**. This replaces the heat lost to the surroundings, so the temperature does not change until all of it is solid.

Option It falls steadily describes the liquid before freezing starts, and the solid after it ends. Option It rises steadily is wrong because heat is being lost. Option It falls and then rises is wrong for the same reason.
""", "Book 2, page 223")

calc("easy", L, r"How much heat is given out when 0.1 kg of steam at $100^\circ\text{C}$ condenses to water at $100^\circ\text{C}$? (Specific latent heat of vaporization of water $= 2.26 \times 10^6\text{ J/kg}$)",
     r"$2.26 \times 10^5\text{ J}$", [r"$2.26 \times 10^7\text{ J}$", r"$2.26 \times 10^6\text{ J}$", r"$4.2 \times 10^4\text{ J}$"], "C", r"""
$H = mL = 0.1 \times 2.26 \times 10^6 = 2.26 \times 10^5\text{ J}$

Option $2.26 \times 10^7\text{ J}$ divides by the mass. Option $2.26 \times 10^6\text{ J}$ is the heat for 1 kg. Option $4.2 \times 10^4\text{ J}$ is the heat that the water would give out in cooling from $100^\circ\text{C}$ to $0^\circ\text{C}$: $0.1 \times 4200 \times 100$.
""", Q(LV / 10, "J"), [Q(LV * 10, "J"), Q(LV, "J"), Q(42000, "J")])

idea("easy", C, "Why is a calorimeter **lagged** (wrapped in cotton wool or felt)?",
     "To reduce the heat lost to the surroundings", ["To make the water boil faster", "To make the calorimeter lighter", "To raise the specific heat capacity of the water"], "D", r"""
Cotton wool and felt hold trapped air, which is a poor conductor. The lagging **reduces the heat lost**, so the heat lost by the hot body is nearly equal to the heat gained by the cold one.

Option To make the water boil faster is wrong because the water is not boiled in this experiment. Option To make the calorimeter lighter is wrong because lagging adds mass. Option To raise the specific heat capacity of the water is wrong because this is a property of the water itself.
""", "Book 2, page 220")

# ======================= MEDIUM =======================
calc("medium", C, r"0.2 kg of water at $80^\circ\text{C}$ is mixed with 0.6 kg of water at $20^\circ\text{C}$. What is the final temperature? Ignore heat losses.",
     r"$35^\circ\text{C}$", [r"$50^\circ\text{C}$", r"$65^\circ\text{C}$", r"$40^\circ\text{C}$"], "A", r"""
Heat lost by the hot water = heat gained by the cold water:

$0.2(80 - \theta) = 0.6(\theta - 20)$

$16 - 0.2\theta = 0.6\theta - 12$

$28 = 0.8\theta$, so $\theta = 35^\circ\text{C}$

Option $50^\circ\text{C}$ is the average of the temperatures, which is right only for equal masses. Option $65^\circ\text{C}$ mixes up the two masses. Option $40^\circ\text{C}$ takes the rise as $\dfrac{0.2}{0.6}$ of $60^\circ\text{C}$ instead of $\dfrac{0.2}{0.8}$.
""", Q((.2 * 80 + .6 * 20) / .8, "°C"), [Q(50, "°C"), Q((.6 * 80 + .2 * 20) / .8, "°C"), Q(40, "°C")])

calc("medium", C, r"A 50 W heater warms a 1 kg metal block for 4 minutes. The temperature of the block rises by $25^\circ\text{C}$. What is the specific heat capacity of the metal? Ignore heat losses.",
     r"$480\text{ J kg}^{-1}\text{ K}^{-1}$", [r"$8\text{ J kg}^{-1}\text{ K}^{-1}$", r"$12\,000\text{ J kg}^{-1}\text{ K}^{-1}$", r"$2\text{ J kg}^{-1}\text{ K}^{-1}$"], "B", r"""
1. Heat supplied: $Pt = 50 \times (4 \times 60) = 12\,000\text{ J}$
2. $c = \dfrac{H}{m\theta} = \dfrac{12\,000}{1 \times 25} = 480\text{ J kg}^{-1}\text{ K}^{-1}$

Option $8\text{ J kg}^{-1}\text{ K}^{-1}$ leaves the time in minutes. Option $12\,000\text{ J kg}^{-1}\text{ K}^{-1}$ has the number for the heat supplied. Option $2\text{ J kg}^{-1}\text{ K}^{-1}$ divides the power by the rise in temperature and leaves out the time.
""", Q(480, "J kg^{-1} K^{-1}"), [Q(8, "J kg^{-1} K^{-1}"), Q(12000, "J kg^{-1} K^{-1}"), Q(2, "J kg^{-1} K^{-1}")])

calc("medium", L, r"How much heat changes 0.1 kg of ice at $0^\circ\text{C}$ to water at $40^\circ\text{C}$? (Specific latent heat of fusion of ice $= 336\,000\text{ J/kg}$, specific heat capacity of water $= 4200\text{ J kg}^{-1}\text{ K}^{-1}$)",
     "50.4 kJ", ["33.6 kJ", "16.8 kJ", "504 kJ"], "C", r"""
1. Melt the ice: $0.1 \times 336\,000 = 33\,600\text{ J}$
2. Warm the water: $0.1 \times 4200 \times 40 = 16\,800\text{ J}$
3. Total: $50\,400\text{ J} = 50.4\text{ kJ}$

Option 33.6 kJ only melts the ice. Option 16.8 kJ only warms the water. Option 504 kJ leaves out the mass of 0.1 kg.
""", Q(33600 + 16800, "J"), [Q(33600, "J"), Q(16800, "J"), Q(504000, "J")])

idea("medium", L, "Why does steam at $100^\\circ\\text{C}$ burn the skin more badly than the same mass of boiling water at $100^\\circ\\text{C}$?",
     "Steam gives out latent heat as it condenses on the skin", ["Steam is at a higher temperature", "Steam has a larger specific heat capacity", "Steam stays on the skin for longer"], "D", r"""
When steam touches the skin, it turns to water and gives out its large **latent heat of vaporization**. The hot water that forms then cools and gives out more heat.

Option Steam is at a higher temperature is wrong because both are at $100^\circ\text{C}$. Option Steam has a larger specific heat capacity is wrong because the specific heat capacity of steam is about half that of water. Option Steam stays on the skin for longer is not the reason, because the steam turns to water at once.
""", "applies latent heat of vaporization, Book 2, page 226")

calc("medium", L, r"A 500 W heater is placed in water that is already boiling. How much water boils away in 7 minutes? (Specific latent heat of vaporization of water $= 2.26 \times 10^6\text{ J/kg}$)",
     "0.093 kg", ["0.0015 kg", "0.50 kg", "10.8 kg"], "A", r"""
1. Heat supplied: $500 \times 7 \times 60 = 210\,000\text{ J}$
2. $m = \dfrac{H}{L} = \dfrac{210\,000}{2.26 \times 10^6} = 0.093\text{ kg}$

Option 0.0015 kg leaves the time in minutes. Option 0.50 kg uses $4200 \times 100$ in place of $L$, but the water is already at its boiling point. Option 10.8 kg divides the wrong way round.
""", Q(210000 / LV, "kg"), [Q(3500 / LV, "kg"), Q(210000 / 420000, "kg"), Q(LV / 210000, "kg")], rounded=True)

calc("medium", C, r"A stone falls from the top of a cliff 84 m high into the sea. All its potential energy becomes heat **in the stone**. By how much does its temperature rise? (Specific heat capacity of the stone $= 840\text{ J kg}^{-1}\text{ K}^{-1}$, $g = 10\text{ m/s}^2$)",
     "1 K", ["0.1 K", "10 K", "0.01 K"], "B", r"""
$mgh = mc\theta$. The mass cancels:

$\theta = \dfrac{gh}{c} = \dfrac{10 \times 84}{840} = 1\text{ K}$

Option 0.1 K leaves out $g$. Option 10 K multiplies by $g$ twice. Option 0.01 K divides by $g$ instead of multiplying.
""", Q(1, "K"), [Q(F(84, 840), "K"), Q(F(10 * 10 * 84, 840), "K"), Q(F(84, 8400), "K")])

calc("medium", C, r"A copper block of mass 0.3 kg at $100^\circ\text{C}$ is dropped into 0.1 kg of oil at $20^\circ\text{C}$. The final temperature is $60^\circ\text{C}$. What is the specific heat capacity of the oil? Ignore other heat exchanges. (Specific heat capacity of copper $= 400\text{ J kg}^{-1}\text{ K}^{-1}$)",
     r"$1200\text{ J kg}^{-1}\text{ K}^{-1}$", [r"$133\text{ J kg}^{-1}\text{ K}^{-1}$", r"$400\text{ J kg}^{-1}\text{ K}^{-1}$", r"$2400\text{ J kg}^{-1}\text{ K}^{-1}$"], "C", r"""
Heat lost by the copper = heat gained by the oil:

$0.3 \times 400 \times (100 - 60) = 0.1 \times c \times (60 - 20)$

$4800 = 4c$, so $c = 1200\text{ J kg}^{-1}\text{ K}^{-1}$

Option $133\text{ J kg}^{-1}\text{ K}^{-1}$ mixes up the two masses. Option $400\text{ J kg}^{-1}\text{ K}^{-1}$ forgets that the masses are different. Option $2400\text{ J kg}^{-1}\text{ K}^{-1}$ uses $100 - 20 = 80^\circ\text{C}$ for the fall in temperature of the copper.
""", Q(1200, "J kg^{-1} K^{-1}"),
     [Q(.1 * 400 / .3, "J kg^{-1} K^{-1}"), Q(400, "J kg^{-1} K^{-1}"), Q(.3 * 400 * 80 / 4, "J kg^{-1} K^{-1}")], rounded=True)

idea("medium", L, "A thin wire with heavy weights at its ends passes slowly through a block of ice, but the block stays in one piece. What is the reason?",
     "The pressure melts the ice under the wire, and the water freezes again above it", ["The wire is hot and melts the ice", "The wire cuts the ice like a saw", "The weights make the ice evaporate"], "D", r"""
High pressure **lowers the melting point** of ice, so the ice under the wire melts. The water flows round to the top of the wire, where the pressure is normal, and freezes again. This is called **regelation**.

Option The wire is hot and melts the ice would leave a cut behind, and the wire is not heated. Option The wire cuts the ice like a saw would also leave the block in two pieces. Option The weights make the ice evaporate is wrong because the weights only add pressure.
""", "Book 2, page 225")

calc("medium", L, "The table shows the temperature of a substance that is heated at a steady rate.\n\n| Time (min) | 0 | 2 | 4 | 6 | 8 | 10 |\n|---|---|---|---|---|---|---|\n| Temperature (°C) | 40 | 60 | 80 | 80 | 80 | 95 |\n\nIt is solid at first. What is its **melting point**?",
     r"$80^\circ\text{C}$", [r"$40^\circ\text{C}$", r"$95^\circ\text{C}$", r"$60^\circ\text{C}$"], "A", r"""
The temperature stays at $80^\circ\text{C}$ from 4 to 8 minutes, although heat is still being supplied. The heat is melting the solid.

Option $40^\circ\text{C}$ is the starting temperature. Option $95^\circ\text{C}$ is the temperature of the **liquid** after melting. Option $60^\circ\text{C}$ is only a point on the way up.
""", Q([t for t in (40, 60, 80, 80, 80, 95) if [40, 60, 80, 80, 80, 95].count(t) > 1][0], "°C"), [Q(40, "°C"), Q(95, "°C"), Q(60, "°C")])

idea("medium", L, "Why is ice at $0^\\circ\\text{C}$ better for keeping fish cold than the same mass of water at $0^\\circ\\text{C}$?",
     "The ice takes in latent heat from the fish as it melts", ["The ice is colder than the water", "The ice gives out latent heat as it melts", "The ice is a better conductor than metal"], "B", r"""
Both are at the same temperature, but the ice must first take in a large amount of **latent heat** to melt. It takes this heat from the fish while it stays at $0^\circ\text{C}$.

Option The ice is colder than the water is wrong because both are at $0^\circ\text{C}$. Option The ice gives out latent heat as it melts has the direction wrong. Latent heat is given out in **freezing**. Option The ice is a better conductor than metal is wrong, and it has nothing to do with the question.
""", "applies latent heat of fusion, Book 2, page 223")

calc("medium", C, r"A car of mass 1000 kg moving at 20 m/s is stopped by its brakes. The brakes contain 8 kg of steel of specific heat capacity $500\text{ J kg}^{-1}\text{ K}^{-1}$. All the energy goes into the brakes. By how much does their temperature rise?",
     "50 K", ["100 K", "2.5 K", "25 K"], "C", r"""
1. Kinetic energy: $\dfrac{1}{2} \times 1000 \times 20^2 = 200\,000\text{ J}$
2. $\theta = \dfrac{200\,000}{8 \times 500} = 50\text{ K}$

Option 100 K leaves out the $\dfrac{1}{2}$ in the kinetic energy. Option 2.5 K forgets to square the speed. Option 25 K halves the kinetic energy twice.
""", Q(200000 / 4000, "K"), [Q(100, "K"), Q(500 * 20 / 4000, "K"), Q(25, "K")])

# ======================= HARD =======================
calc("hard", L, r"What mass of ice at $0^\circ\text{C}$ must be added to 0.4 kg of a drink at $30^\circ\text{C}$ to cool it to $10^\circ\text{C}$? All the ice melts. Take the drink as water. (Specific latent heat of fusion of ice $= 336\,000\text{ J/kg}$, specific heat capacity of water $= 4200\text{ J kg}^{-1}\text{ K}^{-1}$)",
     "0.089 kg", ["0.100 kg", "0.150 kg", "0.800 kg"], "D", r"""
Heat lost by the drink = heat to melt the ice + heat to warm the melted ice to $10^\circ\text{C}$:

$0.4 \times 4200 \times 20 = m \times 336\,000 + m \times 4200 \times 10$

$33\,600 = 378\,000m$, so $m = 0.089\text{ kg}$

Option 0.100 kg forgets to warm the melted ice from $0^\circ\text{C}$ to $10^\circ\text{C}$. Option 0.150 kg cools the drink by $30^\circ\text{C}$ instead of $20^\circ\text{C}$, and also forgets the melted ice. Option 0.800 kg leaves out the latent heat.
""", Q(33600 / 378000, "kg"), [Q(.1, "kg"), Q(.4 * CW * 30 / LF, "kg"), Q(.8, "kg")], rounded=True)

calc("hard", L, r"A kettle takes 5 minutes to raise some water from $20^\circ\text{C}$ to $100^\circ\text{C}$. How much **longer** will it take to boil all the water away? The kettle supplies heat at a steady rate. (Specific heat capacity of water $= 4200\text{ J kg}^{-1}\text{ K}^{-1}$, specific latent heat of vaporization $= 2.26 \times 10^6\text{ J/kg}$)",
     "33.6 minutes", ["26.9 minutes", "38.6 minutes", "0.7 minutes"], "A", r"""
The time is proportional to the heat needed, and the mass cancels:

$\dfrac{t}{5} = \dfrac{mL}{mc\theta} = \dfrac{2.26 \times 10^6}{4200 \times 80} = \dfrac{2\,260\,000}{336\,000} = 6.73$

$t = 5 \times 6.73 = 33.6\text{ minutes}$

Option 26.9 minutes uses a rise of $100^\circ\text{C}$ instead of $80^\circ\text{C}$. Option 38.6 minutes is the total time, with the first 5 minutes included. Option 0.7 minutes divides the wrong way round.
""", Q(5 * LV / (CW * 80), "minutes"), [Q(5 * LV / (CW * 100), "minutes"), Q(5 + 5 * LV / (CW * 80), "minutes"), Q(5 * CW * 80 / LV, "minutes")], rounded=True)

calc("hard", L, r"0.5 kg of ice at $0^\circ\text{C}$ is put into 0.5 kg of water at $60^\circ\text{C}$ in a lagged vessel. (Specific latent heat of fusion of ice $= 336\,000\text{ J/kg}$, specific heat capacity of water $= 4200\text{ J kg}^{-1}\text{ K}^{-1}$. Ignore the vessel.) What mass of ice **melts**?",
     "0.375 kg", ["0.500 kg", "0.125 kg", "0.750 kg"], "B", r"""
1. The greatest heat the water can give, in cooling to $0^\circ\text{C}$: $0.5 \times 4200 \times 60 = 126\,000\text{ J}$
2. Heat needed to melt all the ice: $0.5 \times 336\,000 = 168\,000\text{ J}$

There is not enough heat to melt all of it. The mixture stays at $0^\circ\text{C}$, and the mass melted is:

$m = \dfrac{126\,000}{336\,000} = 0.375\text{ kg}$

Option 0.500 kg takes it that all the ice melts. Option 0.125 kg is the mass of ice that is **left**. Option 0.750 kg uses the total mass, 1 kg, for the hot water.
""", Q(126000 / LF, "kg"), [Q(.5, "kg"), Q(.125, "kg"), Q(1 * CW * 60 / LF, "kg")])

calc("hard", L, r"0.02 kg of steam at $100^\circ\text{C}$ is passed into 0.5 kg of water at $20^\circ\text{C}$, and all of it condenses. What is the final temperature? Ignore heat losses and the container. (Specific heat capacity of water $= 4200\text{ J kg}^{-1}\text{ K}^{-1}$, specific latent heat of vaporization $= 2.26 \times 10^6\text{ J/kg}$)",
     r"$43.8^\circ\text{C}$", [r"$23.1^\circ\text{C}$", r"$40.7^\circ\text{C}$", r"$41.5^\circ\text{C}$"], "C", r"""
Heat given out by the steam (condensing, then cooling) = heat gained by the water:

$0.02 \times 2.26 \times 10^6 + 0.02 \times 4200(100 - \theta) = 0.5 \times 4200(\theta - 20)$

$45\,200 + 8400 - 84\theta = 2100\theta - 42\,000$

$95\,600 = 2184\theta$, so $\theta = 43.8^\circ\text{C}$

Option $23.1^\circ\text{C}$ leaves out the latent heat. Option $40.7^\circ\text{C}$ warms 0.52 kg with only the latent heat, and leaves out the heat from the condensed steam. Option $41.5^\circ\text{C}$ warms 0.5 kg with only the latent heat.
""", Q(95600 / 2184, "°C"), [Q((8400 + 42000) / 2184, "°C"), Q(20 + 45200 / 2184, "°C"), Q(20 + 45200 / 2100, "°C")], rounded=True)

calc("hard", C, r"A shower heats water from $25^\circ\text{C}$ to $40^\circ\text{C}$ as it flows through at 0.05 kg every second. What power does the heater supply to the water? (Specific heat capacity of water $= 4200\text{ J kg}^{-1}\text{ K}^{-1}$)",
     "3.15 kW", ["8.40 kW", "5.25 kW", "63.0 kW"], "D", r"""
Power is the heat supplied **each second**:

$P = 0.05 \times 4200 \times (40 - 25) = 3150\text{ W} = 3.15\text{ kW}$

Option 8.40 kW uses the final temperature instead of the rise. Option 5.25 kW uses the first temperature. Option 63.0 kW leaves out the mass of water each second.
""", Q(.05 * CW * 15, "W"), [Q(.05 * CW * 40, "W"), Q(.05 * CW * 25, "W"), Q(CW * 15, "W")])

calc("hard", C, r"A calorimeter of heat capacity 80 J/K holds 0.2 kg of water at $25^\circ\text{C}$. A metal block of mass 0.4 kg at $95^\circ\text{C}$ is added, and the final temperature is $35^\circ\text{C}$. What is the specific heat capacity of the metal? (Specific heat capacity of water $= 4200\text{ J kg}^{-1}\text{ K}^{-1}$)",
     r"$383\text{ J kg}^{-1}\text{ K}^{-1}$", [r"$350\text{ J kg}^{-1}\text{ K}^{-1}$", r"$317\text{ J kg}^{-1}\text{ K}^{-1}$", r"$2300\text{ J kg}^{-1}\text{ K}^{-1}$"], "A", r"""
Heat lost by the metal = heat gained by the water **and** the calorimeter:

$0.4 \times c \times (95 - 35) = (0.2 \times 4200 + 80) \times (35 - 25)$

$24c = 9200$, so $c = 383\text{ J kg}^{-1}\text{ K}^{-1}$

Option $350\text{ J kg}^{-1}\text{ K}^{-1}$ forgets the calorimeter. Option $317\text{ J kg}^{-1}\text{ K}^{-1}$ subtracts the heat of the calorimeter instead of adding it. Option $2300\text{ J kg}^{-1}\text{ K}^{-1}$ gives the metal the same change in temperature as the water.
""", Q(9200 / 24, "J kg^{-1} K^{-1}"), [Q(8400 / 24, "J kg^{-1} K^{-1}"), Q(7600 / 24, "J kg^{-1} K^{-1}"), Q(9200 / 4, "J kg^{-1} K^{-1}")], rounded=True)

calc("hard", L, r"A lead bullet at $27^\circ\text{C}$ hits a steel plate and just melts completely. All its kinetic energy heats the bullet. What was its speed? (For lead: melting point $327^\circ\text{C}$, specific heat capacity $130\text{ J kg}^{-1}\text{ K}^{-1}$, specific latent heat of fusion $25\,000\text{ J/kg}$)",
     "358 m/s", ["279 m/s", "253 m/s", "224 m/s"], "B", r"""
For each kilogram:

1. Warm the lead: $130 \times (327 - 27) = 39\,000\text{ J}$
2. Melt it: $25\,000\text{ J}$
3. Total: $64\,000\text{ J}$

$\dfrac{1}{2}v^2 = 64\,000$, so $v = \sqrt{128\,000} = 358\text{ m/s}$

Option 279 m/s forgets the latent heat. Option 253 m/s leaves out the $\dfrac{1}{2}$. Option 224 m/s forgets to warm the lead to its melting point.
""", Q(math.sqrt(128000), "m/s"), [Q(math.sqrt(78000), "m/s"), Q(math.sqrt(64000), "m/s"), Q(math.sqrt(50000), "m/s")], rounded=True)

paper.write(sys.argv[1])
