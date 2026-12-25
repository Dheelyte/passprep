r"""SS3 Electromagnetic waves and lasers questions (New School Physics, Book 3, Chapter 1, pages 371-373; WAEC syllabus for lasers).

Original questions that follow the chapter. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss3-electromagnetic-waves-and-lasers.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q  # also puts mcq.py on the path
from mcq import Ratio

paper = Paper("Waves")
calc, idea = paper.calc, paper.idea
E, L = "Electromagnetic waves", "Light / Lasers"
C = 3e8

# ======================= EASY =======================
idea("easy", E, "Radio waves, light and gamma rays travel through empty space. What is the **same** for all of them?",
     "Their speed", ["Their wavelength", "Their frequency", "Their energy"], "A", r"""
All electromagnetic waves travel through a vacuum at the **same speed**, $3.0 \times 10^8\text{ m/s}$.

Option Their wavelength is different: radio waves are long and gamma rays are very short. Option Their frequency is different too, because a shorter wave has a higher frequency. Option Their energy is greatest for gamma rays and least for radio waves.
""", "Book 3, page 372")

idea("easy", E, "Which radiation does the remote control of a television send to the set?",
     "Infrared", ["X-rays", "Gamma rays", "Ultraviolet"], "B", r"""
A remote control sends its signal as pulses of **infrared** radiation. We can't see it, and it is harmless.

Option X-rays pass through the body and are used in hospitals. Option Gamma rays come from radioactive nuclei and are dangerous. Option Ultraviolet can damage the skin and eyes, so it is not used for this.
""", "common use of infrared, Book 3, pages 372-373")

calc("easy", E, r"How far does light travel in **one minute**? (Speed of light $= 3.0 \times 10^8\text{ m/s}$)",
     r"$1.8 \times 10^{10}\text{ m}$", [r"$3.0 \times 10^{8}\text{ m}$", r"$5.0 \times 10^{6}\text{ m}$", r"$1.1 \times 10^{12}\text{ m}$"], "C", r"""
One minute is 60 s:

$d = ct = 3.0 \times 10^8 \times 60 = 1.8 \times 10^{10}\text{ m}$

Option $3.0 \times 10^{8}\text{ m}$ is the distance in one **second**. Option $5.0 \times 10^{6}\text{ m}$ divides by 60 instead of multiplying. Option $1.1 \times 10^{12}\text{ m}$ is the distance in one hour.
""", Q(C * 60, "m"), [Q(C, "m"), Q(C / 60, "m"), Q(C * 3600, "m")], rounded=True)

idea("easy", E, "Which of these waves has the **highest** frequency?",
     "Ultraviolet", ["Microwaves", "Infrared", "Visible light"], "D", r"""
From the lowest frequency to the highest, the order is radio waves, microwaves, infrared, visible light, **ultraviolet**, X-rays, gamma rays.

Option Microwaves have the lowest frequency of the four. Option Infrared is just below red light. Option Visible light is just below ultraviolet.
""", "Book 3, page 372")

idea("easy", L, "What do the letters **LASER** stand for?",
     "Light Amplification by Stimulated Emission of Radiation", ["Light Absorption by Solid Emission of Rays", "Long Amplitude Signals from Electronic Radiation", "Light Amplification by Slow Emission of Refraction"], "A", r"""
A laser makes light **stronger** (amplification). It does this by making excited atoms give out their light together (**stimulated emission**).

Option Light Absorption by Solid Emission of Rays is wrong because a laser gives out light, and many lasers use a gas. Option Long Amplitude Signals from Electronic Radiation is wrong because the L stands for light. Option Light Amplification by Slow Emission of Refraction is wrong because refraction is the bending of light.
""", "WAEC syllabus, Introduction to LASER")

calc("easy", E, r"The aerial of an FM station sends out waves of frequency 100 MHz. How many complete waves leave it in **one microsecond** ($1.0 \times 10^{-6}\text{ s}$)?",
     "100", ["1", "100,000", "10"], "B", r"""
100 MHz means $1.0 \times 10^8$ waves each **second**:

$1.0 \times 10^8 \times 1.0 \times 10^{-6} = 100$

Option 1 takes the frequency as 1 MHz. Option 100,000 takes one microsecond as one **millisecond**. Option 10 takes the frequency as 10 MHz.
""", F(10**8, 10**6), [F(1), F(10**8, 1000), F(10)])

idea("easy", E, "Why does a hospital worker stand behind a **lead** screen when an X-ray picture is taken?",
     "Lead absorbs X-rays well", ["Lead makes the X-rays stronger", "Lead gives out light", "Lead cools the X-ray tube"], "C", r"""
X-rays can damage living cells. **Lead** is very dense and absorbs them, so little radiation reaches the worker.

Option Lead makes the X-rays stronger is the opposite of what happens. Option Lead gives out light is wrong because cold lead gives out no light. Option Lead cools the X-ray tube is wrong because the screen stands far from the tube.
""", "applies Book 3, page 372")

idea("easy", L, "Which of these is true of the light from a **laser** but not of the light from a torch?",
     "All its waves are in step", ["It travels in straight lines", "It can be reflected", "It can pass through glass"], "D", r"""
In laser light, all the waves have the same wavelength and are **in step**. We say that the light is coherent. The waves from a torch are mixed and out of step.

Option It travels in straight lines, Option It can be reflected and Option It can pass through glass are true of both kinds of light.
""", "WAEC syllabus, Introduction to LASER")

# ======================= MEDIUM =======================
calc("medium", E, r"A radar station sends out a pulse of radio waves. The echo from an aeroplane returns after 0.4 ms. How far away is the aeroplane? (Speed of radio waves $= 3.0 \times 10^8\text{ m/s}$)",
     "60 km", ["120 km", "30 km", "600 km"], "A", r"""
The pulse goes there **and back** in $0.4 \times 10^{-3}\text{ s}$:

$d = \dfrac{ct}{2} = \dfrac{3.0 \times 10^8 \times 0.4 \times 10^{-3}}{2} = 60\,000\text{ m} = 60\text{ km}$

Option 120 km is the distance there and back. Option 30 km halves the distance twice. Option 600 km takes 0.4 ms as $4 \times 10^{-3}\text{ s}$.
""", Q(C * .4e-3 / 2, "m"), [Q(120, "km"), Q(30, "km"), Q(C * 4e-3 / 2, "m")])

idea("medium", E, "In an electromagnetic wave, how are the electric field, the magnetic field and the direction of travel arranged?",
     "Each is at right angles to the other two", ["All three are in the same direction", "The two fields are parallel, and at right angles to the direction of travel", "The electric field is along the direction of travel, and the magnetic field is across it"], "B", r"""
The electric field and the magnetic field are at right angles to each other, and both are at **right angles** to the direction of travel. This is why the wave is transverse.

Option All three are in the same direction would make the wave longitudinal. Option The two fields are parallel, and at right angles to the direction of travel is wrong because the fields are at $90^\circ$ to each other. Option The electric field is along the direction of travel, and the magnetic field is across it is wrong because both fields are across it.
""", "Book 3, page 371")

calc("medium", E, r"A yellow light has a wavelength of 600 nm. What is its frequency? (Speed of light $= 3.0 \times 10^8\text{ m/s}$)",
     r"$5.0 \times 10^{14}\text{ Hz}$", [r"$5.0 \times 10^{5}\text{ Hz}$", r"$5.0 \times 10^{11}\text{ Hz}$", r"$1.8 \times 10^{2}\text{ Hz}$"], "C", r"""
$\lambda = 600\text{ nm} = 6.0 \times 10^{-7}\text{ m}$

$f = \dfrac{c}{\lambda} = \dfrac{3.0 \times 10^8}{6.0 \times 10^{-7}} = 5.0 \times 10^{14}\text{ Hz}$

Option $5.0 \times 10^{5}\text{ Hz}$ leaves the wavelength as 600 m. Option $5.0 \times 10^{11}\text{ Hz}$ takes a nanometre as $10^{-6}\text{ m}$. Option $1.8 \times 10^{2}\text{ Hz}$ multiplies the speed by the wavelength.
""", Q(C / 600e-9, "Hz"), [Q(C / 600, "Hz"), Q(C / 600e-6, "Hz"), Q(C * 600e-9, "Hz")])

idea("medium", E, "The **ozone layer** protects living things on the Earth. Which radiation from the Sun does it mostly absorb?",
     "Ultraviolet", ["Visible light", "Radio waves", "Infrared"], "D", r"""
Too much **ultraviolet** radiation burns the skin and can cause skin cancer. Ozone, high in the atmosphere, absorbs most of it.

Option Visible light passes through, which is why we can see the Sun. Option Radio waves are harmless, and most of them pass through ozone. Option Infrared is mainly absorbed by water vapour and carbon dioxide, not by ozone.
""", "effects of ultraviolet, Book 3, page 372")

idea("medium", L, "A laser of only a few hundred watts can cut a steel plate, but a much more powerful lamp can't. Why?",
     "The laser puts its energy on a very small spot", ["The laser light travels faster than lamp light", "The laser light is much heavier", "The lamp light has no energy"], "A", r"""
A laser beam hardly spreads out, so a lens can bring it to a **very small spot**. There, the power on each square millimetre is so great that the steel melts.

Option The laser light travels faster than lamp light is wrong because all light has the same speed in air. Option The laser light is much heavier is wrong because light has no weight that could cut steel. Option The lamp light has no energy is wrong because a lamp can warm things, but its light spreads in all directions.
""", "WAEC syllabus, Applications of LASERS")

calc("medium", E, r"The waves in a microwave oven have a wavelength of 12 cm. What is their frequency? (Speed of microwaves $= 3.0 \times 10^8\text{ m/s}$)",
     "2500 MHz", ["25 MHz", "36 MHz", "250 MHz"], "B", r"""
$\lambda = 12\text{ cm} = 0.12\text{ m}$

$f = \dfrac{c}{\lambda} = \dfrac{3.0 \times 10^8}{0.12} = 2.5 \times 10^9\text{ Hz} = 2500\text{ MHz}$

Option 25 MHz takes the wavelength as 12 m. Option 36 MHz multiplies the speed by the wavelength. Option 250 MHz takes 12 cm as 1.2 m.
""", Q(C / .12, "Hz"), [Q(C / 12, "Hz"), Q(C * .12, "Hz"), Q(C / 1.2, "Hz")])

idea("medium", E, "X-rays and gamma rays may have the same wavelength. How do they still differ?",
     "Gamma rays come from the nucleus, and X-rays come from fast electrons that hit a metal", ["Gamma rays are charged, and X-rays are not", "Gamma rays are longitudinal, and X-rays are transverse", "Gamma rays need a medium, and X-rays do not"], "C", r"""
The names tell us where the rays **come from**. Gamma rays are given out by the nuclei of radioactive atoms. X-rays are made when fast electrons are stopped by a metal target.

Option Gamma rays are charged, and X-rays are not is wrong because neither has any charge. Option Gamma rays are longitudinal, and X-rays are transverse is wrong because all electromagnetic waves are transverse. Option Gamma rays need a medium, and X-rays do not is wrong because neither needs one.
""", "Book 3, pages 371-373")

idea("medium", L, "Which of these uses a **laser**?",
     "A bar-code reader at a shop counter", ["An electric pressing iron", "A filament torch", "A microwave oven"], "D", r"""
A thin **laser** beam moves across the bar code. The black and white lines reflect it differently, and the reader turns this into a number.

Option An electric pressing iron uses the heating effect of a current. Option A filament torch gives ordinary light of many wavelengths. Option A microwave oven uses microwaves, not light.
""", "WAEC syllabus, Applications of LASERS")

idea("medium", E, "A special camera can find a lost person in a forest on a completely dark night. How does it work?",
     "It detects the infrared radiation from the warm body", ["It detects the X-rays from the person's bones", "It detects the gamma rays from the person's blood", "It detects the light that the person reflects"], "A", r"""
Every warm body gives out **infrared** radiation. A person is warmer than the trees, so the person shows up clearly.

Option It detects the X-rays from the person's bones is wrong because bones do not give out X-rays. Option It detects the gamma rays from the person's blood is wrong because gamma rays come from radioactive materials. Option It detects the light that the person reflects is wrong because there is no light to reflect.
""", "uses of infrared, applies Book 3, page 372")

idea("medium", L, "Why must you **never** look straight into a laser beam, even a weak one?",
     "The lens of the eye focuses it on a tiny spot and can burn the retina", ["The beam makes the eye radioactive", "The beam freezes the liquid in the eye", "The beam turns into sound inside the eye"], "B", r"""
The beam is narrow and nearly parallel, so the eye lens brings **all** its energy to one tiny spot on the retina. The retina can be burnt, and it does not heal.

Option The beam makes the eye radioactive is wrong because light does not make things radioactive. Option The beam freezes the liquid in the eye is wrong because the light gives energy, which heats. Option The beam turns into sound inside the eye is wrong because the harm is done by heat.
""", "WAEC syllabus, Dangers involved in using LASERS")

calc("medium", E, r"Light of frequency $6.0 \times 10^{14}\text{ Hz}$ passes from a vacuum into glass of refractive index 1.5. What is its wavelength **in the glass**? (Speed of light in a vacuum $= 3.0 \times 10^8\text{ m/s}$)",
     "333 nm", ["500 nm", "750 nm", "222 nm"], "C", r"""
1. Speed in the glass: $v = \dfrac{c}{n} = \dfrac{3.0 \times 10^8}{1.5} = 2.0 \times 10^8\text{ m/s}$
2. The frequency does not change: $\lambda = \dfrac{v}{f} = \dfrac{2.0 \times 10^8}{6.0 \times 10^{14}} = 3.33 \times 10^{-7}\text{ m} = 333\text{ nm}$

Option 500 nm is the wavelength in the **vacuum**. Option 750 nm multiplies by 1.5, but light is slower in glass, so its wavelength is shorter. Option 222 nm divides by 1.5 twice.
""", Q(C / 1.5 / 6e14, "m"), [Q(500, "nm"), Q(750, "nm"), Q(500 / 2.25, "nm")], rounded=True)

# ======================= HARD =======================
calc("hard", E, r"A telephone call goes from Lagos to London through a satellite 36,000 km above the Earth. A caller asks a question, and the other person answers at once. What is the shortest time before the caller hears the answer? (Speed of radio waves $= 3.0 \times 10^8\text{ m/s}$)",
     "0.48 s", ["0.12 s", "0.24 s", "0.96 s"], "D", r"""
1. The question goes **up and down**: $2 \times 36\,000\text{ km}$
2. The answer also goes up and down, so the total is $4 \times 36\,000 = 144\,000\text{ km} = 1.44 \times 10^8\text{ m}$
3. $t = \dfrac{1.44 \times 10^8}{3.0 \times 10^8} = 0.48\text{ s}$

Option 0.12 s counts only one trip. Option 0.24 s counts the question but forgets the answer. Option 0.96 s counts eight trips.
""", Q(4 * 3.6e7 / C, "s"), [Q(.12, "s"), Q(.24, "s"), Q(.96, "s")])

calc("hard", E, r"A concert is sent out live by radio. One listener is 3000 km away beside a radio set. Another is in the hall, 34 m from the singer. How much **sooner** does the radio listener hear each note? (Speed of radio waves $= 3.0 \times 10^8\text{ m/s}$, speed of sound $= 340\text{ m/s}$)",
     "0.09 s", ["0.11 s", "0.10 s", "0.01 s"], "A", r"""
1. Radio: $\dfrac{3.0 \times 10^6}{3.0 \times 10^8} = 0.01\text{ s}$
2. Sound in the hall: $\dfrac{34}{340} = 0.10\text{ s}$
3. Difference: $0.10 - 0.01 = 0.09\text{ s}$

Option 0.11 s adds the times. Option 0.10 s is the time for the sound only. Option 0.01 s is the time for the radio waves only.
""", Q(.09, "s"), [Q(.11, "s"), Q(.1, "s"), Q(.01, "s")])

calc("hard", L, r"A laser pointer gives a beam of power 3.0 mW. The spot on the wall has an area of $2.0\text{ mm}^2$. What is the power on each square metre of the spot?",
     r"$1500\text{ W/m}^2$", [r"$0.0015\text{ W/m}^2$", r"$1.5\text{ W/m}^2$", r"$1,500,000\text{ W/m}^2$"], "B", r"""
$1\text{ mm}^2 = 10^{-6}\text{ m}^2$

$\dfrac{\text{power}}{\text{area}} = \dfrac{3.0 \times 10^{-3}}{2.0 \times 10^{-6}} = 1500\text{ W/m}^2$

This is more than bright sunshine, which is about $1000\text{ W/m}^2$.

Option $0.0015\text{ W/m}^2$ leaves the area in $\text{mm}^2$. Option $1.5\text{ W/m}^2$ takes $1\text{ mm}^2$ as $10^{-3}\text{ m}^2$. Option $1,500,000\text{ W/m}^2$ leaves the power as 3.0 W.
""", Q(3e-3 / 2e-6, "W/m^2"), [Q(.0015, "W/m^2"), Q(1.5, "W/m^2"), Q(1.5e6, "W/m^2")])

calc("hard", L, r"Scientists measure the distance to the Moon by timing a laser pulse to a mirror there and back. If the time is wrong by $1.0 \times 10^{-9}\text{ s}$, by how much is the **distance** wrong? (Speed of light $= 3.0 \times 10^8\text{ m/s}$)",
     "15 cm", ["30 cm", "7.5 cm", "150 cm"], "C", r"""
In $1.0 \times 10^{-9}\text{ s}$ light travels $3.0 \times 10^8 \times 1.0 \times 10^{-9} = 0.30\text{ m} = 30\text{ cm}$.

The pulse goes there **and back**, so the distance is wrong by half of this: 15 cm.

Option 30 cm forgets that the pulse travels both ways. Option 7.5 cm halves twice. Option 150 cm makes the time ten times too large.
""", Q(15, "cm"), [Q(30, "cm"), Q(7.5, "cm"), Q(150, "cm")])

idea("hard", L, "How does **stimulated emission** make the waves of laser light stay in step?",
     "A passing photon makes an excited atom give out an identical photon", ["Each excited atom gives out its photon at any time, by itself", "The mirrors change the speed of the slower photons", "The atoms absorb every photon that is out of step"], "D", r"""
When a photon passes an excited atom, it can make the atom give out a second photon. The new photon has the **same frequency** and is **in step** with the first. The two photons then become four, and so on.

Option Each excited atom gives out its photon at any time, by itself describes ordinary (spontaneous) emission, as in a lamp. Option The mirrors change the speed of the slower photons is wrong because all photons in the laser have the same speed. The mirrors only send the light back through the atoms. Option The atoms absorb every photon that is out of step is wrong because absorption does not sort photons in this way.
""", "WAEC syllabus, Introduction to LASER")

idea("hard", E, "An iron bar is heated slowly. At first it only feels warm from a distance, then it glows red, and at last it glows nearly white. What explains this?",
     "As it gets hotter, more of its radiation has shorter wavelengths", ["As it gets hotter, more of its radiation has longer wavelengths", "It gives out radiation only when it is red", "It reflects more light from the room as it gets hotter"], "A", r"""
A warm bar gives out only infrared. As the temperature rises, it gives out more radiation, and more of it is at **shorter wavelengths**: first red, then the other colours as well. All the colours together look white.

Option As it gets hotter, more of its radiation has longer wavelengths is the opposite. The bar would then never glow. Option It gives out radiation only when it is red is wrong because we feel its infrared before it glows. Option It reflects more light from the room as it gets hotter is wrong because a white-hot bar glows in a dark room.
""", "WAEC syllabus, black body radiation")

calc("hard", E, r"FM radio stations use frequencies from 88 MHz to 108 MHz. What is the **difference** between the longest and the shortest wavelengths used? (Speed of radio waves $= 3.0 \times 10^8\text{ m/s}$)",
     "0.63 m", ["15.00 m", "0.07 m", "3.41 m"], "B", r"""
1. Longest wavelength, from the lowest frequency: $\dfrac{3.0 \times 10^8}{88 \times 10^6} = 3.41\text{ m}$
2. Shortest wavelength: $\dfrac{3.0 \times 10^8}{108 \times 10^6} = 2.78\text{ m}$
3. Difference: $3.41 - 2.78 = 0.63\text{ m}$

Option 15.00 m divides the speed by the difference of the frequencies, 20 MHz. Option 0.07 m divides 20 MHz by the speed. Option 3.41 m is only the longest wavelength.
""", Q(C / 88e6 - C / 108e6, "m"), [Q(C / 20e6, "m"), Q(20e6 / C, "m"), Q(C / 88e6, "m")], rounded=True)

paper.write(sys.argv[1])
