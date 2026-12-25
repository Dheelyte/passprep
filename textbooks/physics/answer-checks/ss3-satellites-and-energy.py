r"""SS3 Satellites and energy questions (New School Physics, Book 3, Chapters 14-16, pages 502-516).

Original questions that follow the chapter. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss3-satellites-and-energy.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q  # also puts mcq.py on the path
from mcq import Ratio

paper = Paper("Gravitational Field")
calc, idea = paper.calc, paper.idea
R, E = "Rockets and satellites", "Work Energy and Power / Energy sources and society"

# ======================= EASY =======================
idea("easy", R, "Where do most satellites near the Earth get their **electricity**?",
     "From solar panels", ["From petrol generators", "From long cables to the ground", "From wind turbines"], "A", r"""
**Solar panels** change sunlight into electricity. The energy is free, and it does not run out during the life of the satellite.

Option From petrol generators is wrong because petrol needs oxygen to burn, and there is almost no air in space. Option From long cables to the ground is impossible because the satellite moves round the Earth. Option From wind turbines is wrong because there is no wind in space.
""", "Book 3, page 506")

idea("easy", E, "Which of these is a **fossil fuel**?",
     "Coal", ["Firewood", "Uranium", "Biogas"], "B", r"""
**Coal** was formed from plants that were buried millions of years ago. Petroleum and natural gas are fossil fuels too.

Option Firewood comes from trees that lived recently. Option Uranium is a metal that gives nuclear energy. Option Biogas is made from fresh waste such as cow dung.
""", "Book 3, pages 512-513")

idea("easy", R, "What is the main work of a **communication** satellite?",
     "To pass radio and TV signals from one place to another", ["To take photographs of farms", "To carry people to the Moon", "To make electricity for cities"], "C", r"""
The satellite receives a signal from one ground station, makes it stronger, and **sends it down** to another place far away.

Option To take photographs of farms is the work of an Earth-observation satellite. Option To carry people to the Moon is the work of a spacecraft. Option To make electricity for cities is the work of a power station.
""", "Book 3, page 506")

idea("easy", E, "Which gas from burning petrol, gas and coal is the main cause of **global warming**?",
     "Carbon dioxide", ["Oxygen", "Nitrogen", "Helium"], "D", r"""
All fossil fuels contain carbon. When they burn, they give out **carbon dioxide**, a greenhouse gas, in very large amounts.

Option Oxygen is used up in burning. Option Nitrogen makes up most of the air and does not trap heat. Option Helium is not produced by burning fuels.
""", "Book 3, pages 514-515")

idea("easy", R, "Why does a large rocket **drop** each stage when its fuel is finished?",
     "So that there is less mass to speed up", ["So that people can see where it has gone", "So that the rocket turns round", "So that the Earth becomes lighter"], "A", r"""
An empty stage is useless weight. Without it, the next engine pushes a **smaller mass**, so the rocket gains more speed from the same fuel.

Option So that people can see where it has gone is wrong because rockets are followed by radar and radio. Option So that the rocket turns round is wrong because dropping a stage does not steer the rocket. Option So that the Earth becomes lighter is wrong because this has nothing to do with the flight.
""", "Book 3, page 503")

idea("easy", E, "Where does **geothermal** energy come from?",
     "Hot rocks inside the Earth", ["The tides of the sea", "Falling water in a dam", "The light of the Sun"], "B", r"""
Water that meets **hot rocks** deep in the ground becomes steam. The steam can turn a turbine.

Option The tides of the sea give tidal energy. Option Falling water in a dam gives hydroelectric energy. Option The light of the Sun gives solar energy.
""", "Book 3, page 513")

idea("easy", R, "Which of these is a **natural** satellite of the Earth?",
     "The Moon", ["The Sun", "The International Space Station", "Mars"], "C", r"""
A satellite is an object that moves round a planet. The **Moon** moves round the Earth, and nobody made it.

Option The Sun is a star, and the Earth moves round it. Option The International Space Station is an **artificial** satellite. Option Mars is a planet that moves round the Sun.
""", "Book 3, page 505")

idea("easy", E, "What energy change takes place in a **solar cell**?",
     "Light energy to electrical energy", ["Electrical energy to light energy", "Chemical energy to heat energy", "Heat energy to chemical energy"], "D", r"""
Sunlight falls on the cell and gives a **current**.

Option Electrical energy to light energy takes place in a lamp. Option Chemical energy to heat energy takes place in a fire. Option Heat energy to chemical energy does not take place in a solar cell, because nothing in it changes chemically.
""", "Book 3, page 513")

# ======================= MEDIUM =======================
idea("medium", R, "A TV dish on a roof points at one fixed spot in the sky, but its satellite is moving at about 3 km/s. How is this possible?",
     "The satellite goes round once in 24 hours, in the same direction as the Earth turns", ["The satellite is too far away for its movement to matter", "The dish turns slowly all day to follow it", "The satellite stops when it is above the dish"], "A", r"""
The satellite and the Earth turn through the same angle in the same time. So the satellite stays above the **same place** on the Earth. This is a geostationary orbit, about 36,000 km up.

Option The satellite is too far away for its movement to matter is wrong because the Moon is much farther away, and we see it move across the sky. Option The dish turns slowly all day to follow it is wrong because the dish is fixed. Option The satellite stops when it is above the dish is wrong because a satellite that stops would fall.
""", "applies Book 3, pages 506-507")

idea("medium", E, "Which gases from burning coal and oil cause **acid rain**?",
     "Sulphur dioxide and nitrogen oxides", ["Oxygen and hydrogen", "Helium and neon", "Water vapour and nitrogen"], "B", r"""
These gases dissolve in the water in the clouds and form **sulphuric acid and nitric acid**. The rain then damages buildings, crops and fish.

Option Oxygen and hydrogen do not form acids with rain. Option Helium and neon do not react with anything in the air. Option Water vapour and nitrogen are normal, harmless parts of the air.
""", "Book 3, page 514")

calc("medium", E, "A power station gives out 500 MW of electrical power. Its efficiency is 40%. How much power must the **fuel** supply?",
     "1250 MW", ["200 MW", "700 MW", "900 MW"], "C", r"""
$\text{Efficiency} = \dfrac{\text{output}}{\text{input}}$, so

$\text{input} = \dfrac{500}{0.40} = 1250\text{ MW}$

The other 750 MW is lost, mainly as heat.

Option 200 MW multiplies by 0.40, but the input must be **larger** than the output. Option 700 MW adds 40% of 500 to 500. Option 900 MW adds 80% of 500 to 500.
""", Q(1250, "MW"), [Q(200, "MW"), Q(700, "MW"), Q(900, "MW")])

idea("medium", R, "NigeriaSat-1 was built to take pictures of the land. Its orbit was only about 700 km up, not 36,000 km like that of a TV satellite. Why?",
     "A camera sees more detail from nearer the ground", ["The Earth's gravity is zero at 700 km", "The satellite needed air to breathe", "A satellite can't move at 36,000 km"], "D", r"""
From a **low orbit**, small things such as rivers, roads and farms look larger, so the pictures show more detail. The satellite also passes over all parts of the Earth.

Option The Earth's gravity is zero at 700 km is wrong because gravity there is about 80% of its value on the ground, and it holds the satellite in orbit. Option The satellite needed air to breathe is wrong because it carries no people. Option A satellite can't move at 36,000 km is wrong because TV satellites are there.
""", "applies Book 3, pages 508-509")

idea("medium", E, "In the dry season, a **hydroelectric** station may have to reduce the power it supplies. Why?",
     "The water level behind the dam falls", ["The generators become too cold", "The water becomes too hot to flow", "The magnets lose all their strength"], "A", r"""
The energy comes from the potential energy of **stored water**. With little rain, there is less water and it has a smaller height to fall through.

Option The generators become too cold is wrong because the dry season is usually hot. Option The water becomes too hot to flow is wrong because hot water flows easily. Option The magnets lose all their strength is wrong because the season does not affect them.
""", "applies Book 3, page 513")

calc("medium", R, r"The signal from a GPS satellite takes 0.068 s to reach a phone. How far away is the satellite? (Speed of radio waves $= 3.0 \times 10^8\text{ m/s}$)",
     "20,400 km", ["10,200 km", "2,040 km", "40,800 km"], "B", r"""
$d = vt = 3.0 \times 10^8 \times 0.068 = 2.04 \times 10^7\text{ m} = 20\,400\text{ km}$

Option 10,200 km divides by 2, as for an echo, but this signal travels **one way** only. Option 2,040 km makes a mistake of 10 when changing metres to kilometres. Option 40,800 km doubles the distance.
""", Q(20400, "km"), [Q(10200, "km"), Q(2040, "km"), Q(40800, "km")])

calc("medium", E, "A family uses 4.5 kWh of electrical energy each day. Sunlight gives 1 kW to each square metre for 5 hours a day, and solar panels change 18% of it into electricity. What area of panels does the family need?",
     r"$5.0\text{ m}^2$", [r"$0.9\text{ m}^2$", r"$25.0\text{ m}^2$", r"$4.1\text{ m}^2$"], "C", r"""
1. Electricity from each square metre in a day: $1 \times 5 \times 0.18 = 0.9\text{ kWh}$
2. Area: $\dfrac{4.5}{0.9} = 5.0\text{ m}^2$

Option $0.9\text{ m}^2$ forgets the efficiency of the panels: $\dfrac{4.5}{5}$. Option $25.0\text{ m}^2$ forgets the 5 hours: $\dfrac{4.5}{0.18}$. Option $4.1\text{ m}^2$ multiplies 4.5 by 0.9 instead of dividing.
""", Q(5, "m^2"), [Q(.9, "m^2"), Q(25, "m^2"), Q(4.05, "m^2")], rounded=True)

idea("medium", E, "How do **greenhouse gases** warm the Earth?",
     "They absorb the infrared radiation that the warm ground gives out", ["They make the Sun hotter", "They burn slowly high in the air", "They stop sunlight from reaching the ground"], "D", r"""
Sunlight passes through the air and warms the ground. The ground gives out **infrared** radiation. Gases such as carbon dioxide absorb it and send part of it back, so less heat escapes into space.

Option They make the Sun hotter is impossible because the gases are on the Earth. Option They burn slowly high in the air is wrong because carbon dioxide does not burn. Option They stop sunlight from reaching the ground would make the Earth **cooler**.
""", "Book 3, pages 514-515")

calc("medium", R, "A satellite in a low orbit goes round the Earth once in 90 minutes. How many times does it go round in **one day**?",
     "16", ["24", "8", "32"], "A", r"""
1. One day $= 24 \times 60 = 1440\text{ minutes}$
2. $\dfrac{1440}{90} = 16$

Option 24 takes each orbit as one hour. Option 8 counts only 12 hours. Option 32 takes 90 minutes as the time for two orbits.
""", F(1440, 90), [F(24), F(8), F(32)])

idea("medium", E, "A nuclear power station gives out almost no carbon dioxide while it runs. What is its **main** problem for the environment?",
     "Its waste stays radioactive for a very long time", ["It uses up all the oxygen in the air", "It produces acid rain", "It gives out thick black smoke"], "B", r"""
The used fuel gives out dangerous radiation for **thousands of years**, so it must be stored very safely. A serious accident can also spread radioactive material.

Option It uses up all the oxygen in the air is wrong because fission is not burning, so it needs no oxygen. Option It produces acid rain and Option It gives out thick black smoke are problems of burning coal and oil.
""", "Book 3, pages 480-481 and 512")

idea("medium", R, "A satellite moves round the Earth for years **without** using its engine to push it forward. Why does it not slow down?",
     "There is almost no air at that height to slow it down", ["The Earth pushes it forward from behind", "The solar panels push it forward", "It has no mass in space"], "C", r"""
By Newton's first law, a body keeps its speed unless a force acts along its motion. High above the Earth there is almost **no air resistance**. Gravity only bends its path into a circle.

Option The Earth pushes it forward from behind is wrong because the Earth pulls it towards the centre, not forward. Option The solar panels push it forward is wrong because they only supply electricity. Option It has no mass in space is wrong because mass is the same everywhere.
""", "applies Book 3, pages 379 and 505")

# ======================= HARD =======================
calc("hard", E, "The power of the wind that reaches a wind turbine is proportional to the **cube** of the wind's speed. The wind's speed doubles. How many times as large is the power?",
     "8", ["2", "4", "6"], "D", r"""
$P \propto v^3$, so the power is $2^3 = 8$ times as large.

This is why wind turbines are built on hills and near the sea, where the wind is strong.

Option 2 takes the power as proportional to the speed. Option 4 uses the square instead of the cube. Option 6 multiplies 2 by 3 instead of finding $2^3$.
""", F(8), [F(2), F(4), F(6)])

calc("hard", E, "A coal power station gives out 600 MW of electrical power with an efficiency of 40%. Burning 1 kg of coal releases 30 MJ. How much coal does it burn in **one hour**?",
     "180 tonnes", ["72 tonnes", "29 tonnes", "3 tonnes"], "A", r"""
1. Power from the coal: $\dfrac{600}{0.40} = 1500\text{ MW}$, which is 1500 MJ each second
2. Coal burnt each second: $\dfrac{1500}{30} = 50\text{ kg}$
3. In one hour: $50 \times 3600 = 180\,000\text{ kg} = 180\text{ tonnes}$

Option 72 tonnes forgets the efficiency. Option 29 tonnes multiplies by 0.40 instead of dividing. Option 3 tonnes is the coal burnt in one **minute**.
""", Q(180, "tonnes"), [Q(72, "tonnes"), Q(28.8, "tonnes"), Q(3, "tonnes")], rounded=True)

calc("hard", R, r"Far out in space, an engine pushes a rocket with a force of 600 kN. The rocket has a mass of 50 tonnes, and 20 tonnes of this is an **empty** stage. What is the acceleration just after the empty stage is dropped?",
     r"$20.0\text{ m/s}^2$", [r"$12.0\text{ m/s}^2$", r"$30.0\text{ m/s}^2$", r"$8.6\text{ m/s}^2$"], "B", r"""
1. Mass left: $50 - 20 = 30\text{ tonnes} = 30\,000\text{ kg}$
2. $a = \dfrac{F}{m} = \dfrac{600\,000}{30\,000} = 20.0\text{ m/s}^2$

Option $12.0\text{ m/s}^2$ is the acceleration **before** the stage is dropped. Option $30.0\text{ m/s}^2$ uses the mass of the empty stage. Option $8.6\text{ m/s}^2$ adds the 20 tonnes instead of taking it away.
""", Q(20, "m/s^2"), [Q(12, "m/s^2"), Q(30, "m/s^2"), Q(F(60, 7), "m/s^2")], rounded=True)

calc("hard", E, "At night, a pump that is 80% efficient uses 100 MJ of electrical energy to push water up to a high lake. In the day, the water runs down through a turbine and generator that are 90% efficient. How much electrical energy is given back?",
     "72 MJ", ["85 MJ", "90 MJ", "70 MJ"], "C", r"""
1. Energy stored in the water: $0.80 \times 100 = 80\text{ MJ}$
2. Electrical energy given back: $0.90 \times 80 = 72\text{ MJ}$

Option 85 MJ takes the average of the two efficiencies. Option 90 MJ forgets the loss in the pump. Option 70 MJ takes away 20% and 10% of 100 MJ, but the second loss is 10% of only 80 MJ.
""", Q(72, "MJ"), [Q(85, "MJ"), Q(90, "MJ"), Q(70, "MJ")])

idea("hard", R, r"A TV company wants a satellite that stays exactly above Abuja, which is $9^\circ$ **north** of the equator. Why is this impossible?",
     "The centre of its orbit must be the centre of the Earth, so it can stay fixed only above the equator", ["Abuja is too far from the sea", "Radio waves can't reach Abuja from space", "Gravity is zero above Abuja"], "D", r"""
Gravity pulls a satellite towards the **centre of the Earth**, so every orbit goes round this centre. An orbit that passes over Abuja must also cross to the south of the equator. Only a satellite above the equator can stay over one place.

Option Abuja is too far from the sea is wrong because the sea does not affect an orbit. Option Radio waves can't reach Abuja from space is wrong because TV dishes there receive satellite signals. Option Gravity is zero above Abuja is wrong because gravity acts everywhere round the Earth.
""", "applies Book 3, pages 379 and 506")

idea("hard", E, "Global warming melts ice. Which melting raises the level of the sea **most**?",
     "Ice that lies on land, such as in Greenland", ["Ice that already floats in the sea", "Ice in a glass of water on a ship", "All ice raises the sea by the same amount for each tonne"], "A", r"""
Water from ice on **land** runs into the sea and adds to it.

Option Ice that already floats in the sea has already pushed aside its own weight of water, so its melting hardly changes the level. Option Ice in a glass of water on a ship is also floating already, and the ship carries its weight. Option All ice raises the sea by the same amount for each tonne is wrong because floating ice and ice on land act differently.
""", "applies Book 3, page 515")

calc("hard", E, "A country has 14.6 billion barrels of oil in the ground and produces 1 million barrels a day. It then **doubles** its production. How long will the oil last at the new rate? (1 billion = 1000 million; take 365 days in a year)",
     "20 years", ["40 years", "80 years", "10 years"], "B", r"""
1. New production: $2\text{ million barrels a day}$
2. $\dfrac{14\,600\text{ million}}{2\text{ million}} = 7300\text{ days}$
3. $\dfrac{7300}{365} = 20\text{ years}$

Oil is non-renewable: the faster it is used, the sooner it is finished.

Option 40 years is the time at the **old** rate. Option 80 years doubles this time instead of halving it. Option 10 years halves the time twice.
""", Q(20, "years"), [Q(40, "years"), Q(80, "years"), Q(10, "years")])

paper.write(sys.argv[1])
