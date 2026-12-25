r"""SS2 Waves questions (New School Physics, Book 2, Chapter 11, pages 254-273).

Original questions that follow the chapter. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss2-waves.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q  # also puts mcq.py on the path
from mcq import Ratio

paper = Paper("Waves")
calc, idea = paper.calc, paper.idea
W, P = "Wave motion and the wave equation", "Properties of waves"
deg = math.degrees

# ======================= EASY =======================
idea("easy", W, "What does a wave carry from one place to another?",
     "Energy", ["Matter", "The particles of the medium", "Mass"], "A", r"""
A wave carries **energy**. The particles of the medium only move to and fro about their rest positions.

Option Matter is not carried along. A leaf on a pond moves up and down as a wave passes, but it stays in nearly the same place. Option The particles of the medium stay near their own positions. Option Mass is not carried either, because the matter does not travel.
""", "Book 2, page 254")

calc("easy", W, "A wave has a frequency of 25 Hz and a wavelength of 0.8 m. What is its speed?",
     "20 m/s", ["31.25 m/s", "0.032 m/s", "25.8 m/s"], "B", r"""
$v = f\lambda = 25 \times 0.8 = 20\text{ m/s}$

Option 31.25 m/s divides the frequency by the wavelength. Option 0.032 m/s divides the wavelength by the frequency. Option 25.8 m/s adds the two numbers.
""", Q(20, "m/s"), [Q(31.25, "m/s"), Q(.032, "m/s"), Q(25.8, "m/s")])

idea("easy", W, "Which of these is a **longitudinal** wave?",
     "A sound wave in air", ["A light wave", "A radio wave", "A wave on a stretched rope that is shaken up and down"], "C", r"""
In a **sound** wave, the air moves to and fro along the same line as the wave travels. This is a longitudinal wave.

Option A light wave and Option A radio wave are electromagnetic waves, which are transverse. Option A wave on a stretched rope that is shaken up and down is transverse, because the rope moves at right angles to the direction of the wave.
""", "Book 2, pages 259-260")

idea("easy", W, "Which wave can travel through a **vacuum**?",
     "A light wave", ["A sound wave", "A water wave", "A wave in a slinky spring"], "D", r"""
**Light** is an electromagnetic wave, and these need no medium. This is how sunlight reaches the Earth.

Option A sound wave needs a medium such as air or water. Option A water wave needs water. Option A wave in a slinky spring needs the spring. These three are **mechanical** waves.
""", "Book 2, page 254")

idea("easy", W, "What is the **wavelength** of a transverse wave?",
     "The distance between two neighbouring crests", ["The distance from a crest to the next trough", "The height of a crest above the rest position", "The distance travelled in one second"], "A", r"""
The wavelength is the distance between two successive points **in phase**, such as two neighbouring crests.

Option The distance from a crest to the next trough is only **half** a wavelength. Option The height of a crest above the rest position is the amplitude. Option The distance travelled in one second is the speed of the wave.
""", "Book 2, page 261")

calc("easy", W, "A source makes 12 complete waves in 3 s. What is the period of the wave?",
     "0.25 s", ["4 s", "36 s", "9 s"], "B", r"""
The period is the time for **one** wave:

$T = \dfrac{3}{12} = 0.25\text{ s}$

Option 4 s has the number for the **frequency**, $\dfrac{12}{3} = 4\text{ Hz}$. Option 36 s multiplies the numbers. Option 9 s subtracts them.
""", Q(.25, "s"), [Q(4, "s"), Q(36, "s"), Q(9, "s")])

idea("easy", P, "People can hear a radio round the corner of a building although they cannot see it. Which property of waves explains this?",
     "Diffraction", ["Polarization", "Refraction", "Dispersion"], "C", r"""
**Diffraction** is the spreading of waves round obstacles and through openings. The wavelength of sound is long, about the size of doors and corners, so sound spreads round them easily.

Option Polarization limits the vibrations of a wave to one plane, and sound cannot be polarized. Option Refraction is the change of speed and direction when a wave enters a different medium. Option Dispersion is the splitting of light into colours.
""", "Book 2, pages 269-270")

idea("easy", P, "What happens at a **node** of a stationary wave?",
     "The medium does not move", ["The medium moves with the largest amplitude", "The wave travels fastest", "The energy of the wave is absorbed"], "D", r"""
A node is a point of **no displacement**. The two waves that make the stationary wave always cancel there.

Option The medium moves with the largest amplitude happens at an **antinode**. Option The wave travels fastest is wrong because the pattern of a stationary wave does not travel. Option The energy of the wave is absorbed is wrong because the energy stays in the vibrating parts between the nodes.
""", "Book 2, page 267")

# ======================= MEDIUM =======================
calc("medium", W, r"A radio station broadcasts on a wavelength of 250 m. What is its frequency? (Speed of radio waves $= 3.0 \times 10^8\text{ m/s}$)",
     "1.2 MHz", ["75,000 MHz", "0.83 MHz", "12 MHz"], "A", r"""
$f = \dfrac{v}{\lambda} = \dfrac{3.0 \times 10^8}{250} = 1.2 \times 10^6\text{ Hz} = 1.2\text{ MHz}$

Option 75,000 MHz multiplies the speed by the wavelength. Option 0.83 MHz divides the wavelength by the speed and makes a mistake with the powers of 10. Option 12 MHz makes a mistake with the powers of 10.
""", Q(1.2, "MHz"), [Q(75000, "MHz"), Q(F(250, 300), "MHz"), Q(12, "MHz")], rounded=True)

calc("medium", W, "In a ripple tank, the distance from the **first** crest to the **sixth** crest is 20 cm. The vibrator makes 5 vibrations every second. What is the speed of the ripples?",
     "20 cm/s", ["16.7 cm/s", "100 cm/s", "0.8 cm/s"], "B", r"""
1. From the first crest to the sixth there are **5** wavelengths: $\lambda = \dfrac{20}{5} = 4\text{ cm}$
2. $v = f\lambda = 5 \times 4 = 20\text{ cm/s}$

Option 16.7 cm/s divides 20 cm by 6. Option 100 cm/s takes 20 cm as one wavelength. Option 0.8 cm/s divides the wavelength by the frequency.
""", Q(20, "cm/s"), [Q(F(100, 6), "cm/s"), Q(100, "cm/s"), Q(.8, "cm/s")], rounded=True)

idea("medium", P, "Water waves pass from deep water into **shallow** water. Which quantity does **not** change?",
     "Frequency", ["Speed", "Wavelength", "Both speed and wavelength"], "C", r"""
The **frequency** is set by the source, so it does not change. The waves slow down in shallow water, and since $v = f\lambda$, the wavelength gets shorter as well.

Option Speed falls in shallow water. Option Wavelength gets shorter in the same ratio as the speed. Option Both speed and wavelength is wrong because these are the two that change.
""", "Book 2, page 265")

idea("medium", P, "Which wave **cannot** be polarized?",
     "Sound in air", ["Light", "Radio waves", "X-rays"], "D", r"""
Only **transverse** waves can be polarized. Sound in air is longitudinal. It vibrates only along the direction in which it travels, so there is no choice of plane.

Option Light, Option Radio waves and Option X-rays are all electromagnetic waves. They are transverse, so they can be polarized.
""", "Book 2, page 270")

calc("medium", P, "Water waves of wavelength 6 cm travel at 30 cm/s in deep water. In shallow water, their speed is 20 cm/s. What is their wavelength there?",
     "4 cm", ["9 cm", "5 cm", "6 cm"], "A", r"""
The frequency does not change: $f = \dfrac{30}{6} = 5\text{ Hz}$

$\lambda = \dfrac{20}{5} = 4\text{ cm}$

Option 9 cm turns the ratio of the speeds upside down. Option 5 cm has the number for the frequency. Option 6 cm forgets that the wavelength changes with the speed.
""", Q(4, "cm"), [Q(9, "cm"), Q(5, "cm"), Q(6, "cm")])

calc("medium", P, "In a stationary wave, the distance between two neighbouring **nodes** is 15 cm. The frequency is 200 Hz. What is the speed of the waves that make it?",
     "60 m/s", ["30 m/s", "120 m/s", "6000 m/s"], "B", r"""
Neighbouring nodes are **half** a wavelength apart:

1. $\lambda = 2 \times 15 = 30\text{ cm} = 0.30\text{ m}$
2. $v = f\lambda = 200 \times 0.30 = 60\text{ m/s}$

Option 30 m/s takes 15 cm as the whole wavelength. Option 120 m/s takes 15 cm as a quarter of a wavelength, which is the distance from a node to an **antinode**. Option 6000 m/s leaves the wavelength in centimetres.
""", Q(60, "m/s"), [Q(30, "m/s"), Q(120, "m/s"), Q(6000, "m/s")])

idea("medium", P, "Two sources send out identical waves in step. At a certain point, the waves arrive with a path difference of **one and a half** wavelengths. What happens there?",
     "The waves cancel each other", ["The waves add up to a larger wave", "The waves become longitudinal", "The frequency becomes one and a half times as large"], "C", r"""
The path difference is $1\dfrac{1}{2}\lambda$, an odd number of half wavelengths. A crest from one source always meets a trough from the other, so they **cancel**. This is destructive interference.

Option The waves add up to a larger wave needs a path difference of a **whole** number of wavelengths. Option The waves become longitudinal is wrong because interference does not change the type of wave. Option The frequency becomes one and a half times as large is wrong because the frequency is set by the sources.
""", "Book 2, page 268")

idea("medium", P, "Plane water waves meet a gap in a wall. In which case do the waves spread out **most** after the gap?",
     "The gap is about as wide as one wavelength", ["The gap is ten wavelengths wide", "The gap is a hundred wavelengths wide", "The gap has the same effect at every width"], "D", r"""
Diffraction is strongest when the gap is **about as wide as one wavelength**, or narrower. The waves then come out as nearly circular waves.

Option The gap is ten wavelengths wide lets most of the wave go straight on, with a little bending at the edges. Option The gap is a hundred wavelengths wide shows even less spreading. Option The gap has the same effect at every width is wrong because the spreading depends on the width compared with the wavelength.
""", "Book 2, page 269")

calc("medium", W, "The table shows the displacement of one particle in a wave.\n\n| Time (s) | 0 | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 |\n|---|---|---|---|---|---|---|---|---|---|\n| Displacement (cm) | 0 | 3 | 0 | −3 | 0 | 3 | 0 | −3 | 0 |\n\nWhat is the frequency of the wave?",
     "2.5 Hz", ["0.4 Hz", "5 Hz", "1.25 Hz"], "A", r"""
The displacement goes 0, 3, 0, −3 and back to 0 in 0.4 s. This is one complete vibration:

$f = \dfrac{1}{T} = \dfrac{1}{0.4} = 2.5\text{ Hz}$

Option 0.4 Hz has the number for the **period**. Option 5 Hz takes 0.2 s, which is only half a vibration. Option 1.25 Hz takes the whole 0.8 s, which is two vibrations.
""", Q(2.5, "Hz"), [Q(.4, "Hz"), Q(5, "Hz"), Q(1.25, "Hz")])

idea("medium", P, "Why do drivers often wear **polaroid** sunglasses?",
     "They cut out much of the glare reflected from the road", ["They make all light travel faster", "They turn ordinary light into sound", "They make the road look closer"], "B", r"""
Light reflected from a flat road is partly **polarized**. Polaroid lenses block vibrations in this plane, so they reduce the glare.

Option They make all light travel faster is wrong because the lenses only absorb some of the light. Option They turn ordinary light into sound is not possible. Option They make the road look closer describes a telescope, not a pair of sunglasses.
""", "Book 2, page 271")

calc("medium", W, "A fishing boat rises and falls once every 4 s as waves pass it. The crests are 14 m apart. How long does one crest take to travel to a beach 210 m away?",
     "60 s", ["15 s", "840 s", "3.75 s"], "C", r"""
1. Speed: $v = \dfrac{\lambda}{T} = \dfrac{14}{4} = 3.5\text{ m/s}$
2. Time: $\dfrac{210}{3.5} = 60\text{ s}$

Option 15 s divides 210 m by 14 m, which gives the **number** of waves. Option 840 s multiplies 210 by 4. Option 3.75 s divides 210 by $14 \times 4$.
""", Q(60, "s"), [Q(15, "s"), Q(840, "s"), Q(3.75, "s")])

# ======================= HARD =======================
calc("hard", W, r"A wave is given by $y = 0.05\sin(40\pi t - 2\pi x)$, with $x$ and $y$ in metres and $t$ in seconds. What is the **speed** of the wave?",
     "20 m/s", ["40 m/s", "1 m/s", "0.05 m/s"], "D", r"""
Compare with $y = A\sin\left(2\pi ft - \dfrac{2\pi x}{\lambda}\right)$:

- $2\pi f = 40\pi$, so $f = 20\text{ Hz}$
- $\dfrac{2\pi}{\lambda} = 2\pi$, so $\lambda = 1\text{ m}$

$v = f\lambda = 20 \times 1 = 20\text{ m/s}$

Option 40 m/s takes 40 as the frequency. Option 1 m/s has the number for the wavelength. Option 0.05 m/s has the number for the amplitude.
""", Q(40 * math.pi / (2 * math.pi), "m/s"), [Q(40, "m/s"), Q(1, "m/s"), Q(.05, "m/s")])

calc("hard", W, r"A wave is given by $y = 4\sin\pi(50t - 0.2x)$, with $x$ and $y$ in centimetres and $t$ in seconds. What is its **wavelength**?",
     "10 cm", ["5 cm", "0.2 cm", "4 cm"], "A", r"""
Compare with $y = A\sin\left(2\pi ft - \dfrac{2\pi x}{\lambda}\right)$:

$\dfrac{2\pi}{\lambda} = 0.2\pi$

$\lambda = \dfrac{2}{0.2} = 10\text{ cm}$

Option 5 cm uses $\dfrac{1}{0.2}$ and forgets the 2. Option 0.2 cm takes the number in front of $x$ as the wavelength. Option 4 cm is the amplitude.
""", Q(2 / F(1, 5), "cm"), [Q(5, "cm"), Q(.2, "cm"), Q(4, "cm")])

calc("hard", P, r"Plane water waves travel at 40 cm/s in deep water and at 25 cm/s in shallow water. They meet the boundary at an angle of incidence of $50^\circ$. What is the angle of refraction? ($\sin 50^\circ = 0.766$)",
     r"$28.6^\circ$", [r"$31.3^\circ$", r"$50.0^\circ$", r"$80.0^\circ$"], "B", r"""
$\dfrac{\sin i}{\sin r} = \dfrac{v_1}{v_2} = \dfrac{40}{25} = 1.6$

$\sin r = \dfrac{0.766}{1.6} = 0.479$, so $r = 28.6^\circ$

The waves slow down, so they bend **towards** the normal.

Option $31.3^\circ$ divides the angle itself by 1.6. Option $50.0^\circ$ forgets that the waves change direction. Option $80.0^\circ$ multiplies the angle by 1.6.
""", deg(math.asin(math.sin(math.radians(50)) / 1.6)), [50 / 1.6, 50.0, 80.0], rounded=True)

calc("hard", P, "Two loudspeakers send out sound of the same frequency, in step. A listener stands 5.0 m from one and 6.7 m from the other, and hears almost nothing. This is the **first** quiet place on moving away from the middle. What is the frequency? (Speed of sound = 340 m/s)",
     "100 Hz", ["200 Hz", "68 Hz", "50 Hz"], "C", r"""
At the first quiet place, the path difference is **half** a wavelength:

1. $6.7 - 5.0 = 1.7\text{ m} = \dfrac{\lambda}{2}$, so $\lambda = 3.4\text{ m}$
2. $f = \dfrac{v}{\lambda} = \dfrac{340}{3.4} = 100\text{ Hz}$

Option 200 Hz takes 1.7 m as a whole wavelength, which would make the sound **loud**. Option 68 Hz takes 5.0 m as the wavelength. Option 50 Hz takes 1.7 m as a quarter of a wavelength.
""", Q(100, "Hz"), [Q(200, "Hz"), Q(68, "Hz"), Q(50, "Hz")])

calc("hard", W, "The distance between a crest and the **next trough** of a wave is 1.5 m. A crest passes a post every 0.5 s. How far does the wave travel in 10 s?",
     "60 m", ["30 m", "15 m", "7.5 m"], "D", r"""
1. Crest to trough is half a wavelength: $\lambda = 2 \times 1.5 = 3\text{ m}$
2. Speed: $\dfrac{3}{0.5} = 6\text{ m/s}$
3. Distance: $6 \times 10 = 60\text{ m}$

Option 30 m takes 1.5 m as the whole wavelength. Option 15 m multiplies the wavelength by the period to get the speed. Option 7.5 m makes both mistakes.
""", Q(60, "m"), [Q(30, "m"), Q(15, "m"), Q(7.5, "m")])

calc("hard", P, r"Two waves of the same frequency meet at a point. One has an amplitude of 5 cm and the other has an amplitude of 3 cm. What are the largest and the smallest amplitudes that they can give together?",
     "8 cm and 2 cm", ["8 cm and 0 cm", "15 cm and 2 cm", "5 cm and 3 cm"], "A", r"""
The displacements add:

- In step (crest on crest): $5 + 3 = 8\text{ cm}$
- Exactly out of step (crest on trough): $5 - 3 = 2\text{ cm}$

Option 8 cm and 0 cm is wrong because the waves can cancel completely only if their amplitudes are **equal**. Option 15 cm and 2 cm multiplies the amplitudes for the largest value. Option 5 cm and 3 cm just repeats the two amplitudes.
""", (Q(8, "cm"), Q(2, "cm")), [(Q(8, "cm"), Q(0, "cm")), (Q(15, "cm"), Q(2, "cm")), (Q(5, "cm"), Q(3, "cm"))])

idea("hard", P, "Light passes through a sheet of polaroid and then through a second sheet. The second sheet is slowly turned through a **full circle**. What is seen through it?",
     "The light becomes brightest twice and darkest twice", ["The light stays equally bright all the time", "The light becomes brightest once and darkest once", "The light becomes brightest four times and darkest four times"], "B", r"""
The first sheet lets through vibrations in one plane only. The second passes them fully when the two sheets are parallel, at $0^\circ$ and $180^\circ$, and blocks them when they are crossed, at $90^\circ$ and $270^\circ$.

Option The light stays equally bright all the time would be true if the light were **not** polarized before the sheet that turns. Option The light becomes brightest once and darkest once forgets that a half turn brings the sheet back to the same plane. Option The light becomes brightest four times and darkest four times would need the pattern to repeat every quarter turn.
""", "Book 2, pages 270-271")

paper.write(sys.argv[1])
