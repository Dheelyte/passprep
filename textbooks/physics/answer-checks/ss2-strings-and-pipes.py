r"""SS2 Strings and pipes questions (New School Physics, Book 2, Chapter 15, sections 15.3-15.6, pages 338-355).

Original questions that follow the chapter. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss2-strings-and-pipes.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q  # also puts mcq.py on the path
from mcq import Ratio

paper = Paper("Sound")
calc, idea = paper.calc, paper.idea
T, A = "Vibrating strings", "Vibrating air columns and resonance"

# ======================= EASY =======================
idea("easy", T, "A guitarist turns a peg to **tighten** a string. What happens to its note?",
     "The pitch becomes higher", ["The pitch becomes lower", "Only the loudness changes", "Nothing changes"], "A", r"""
The frequency of a string is proportional to the square root of its **tension**. A tighter string vibrates faster, so the pitch is higher.

Option The pitch becomes lower happens when the string is **loosened**. Option Only the loudness changes is wrong because the loudness depends on how hard the string is plucked. Option Nothing changes is wrong because this is how a guitar is tuned.
""", "Book 2, page 343")

calc("easy", T, "A string 0.6 m long is fixed at both ends and gives its **fundamental** note. What is the wavelength of the wave on the string?",
     "1.2 m", ["0.6 m", "0.3 m", "2.4 m"], "B", r"""
In the fundamental, the string vibrates in one loop, which is half a wavelength:

$\lambda = 2l = 2 \times 0.6 = 1.2\text{ m}$

Option 0.6 m takes the string as one whole wavelength, which is true for the first **overtone**. Option 0.3 m halves the length. Option 2.4 m uses $4l$, which is for a **closed pipe**.
""", Q(1.2, "m"), [Q(.6, "m"), Q(.3, "m"), Q(2.4, "m")])

idea("easy", A, "Which harmonics can a pipe that is **closed at one end** give?",
     "Only the odd ones", ["Only the even ones", "All of them", "Only the first one"], "C", r"""
A closed pipe has a node at the closed end and an antinode at the open end. Only $f_0$, $3f_0$, $5f_0$ and so on fit this, so only the **odd** harmonics are present.

Option Only the even ones leaves out the fundamental, which is number 1. Option All of them is true for a pipe that is **open** at both ends. Option Only the first one is wrong because blowing harder gives the overtones as well.
""", "Book 2, page 345")

calc("easy", T, "The fundamental frequency of a stretched string is 120 Hz. What is the frequency of its **third harmonic**?",
     "360 Hz", ["40 Hz", "240 Hz", "123 Hz"], "D", r"""
The third harmonic has three times the fundamental frequency:

$3 \times 120 = 360\text{ Hz}$

Option 40 Hz divides by 3. Option 240 Hz is the **second** harmonic. Option 123 Hz adds 3.
""", Q(360, "Hz"), [Q(40, "Hz"), Q(240, "Hz"), Q(123, "Hz")])

idea("easy", A, "Which of these is a **wind** instrument?",
     "A flute", ["A guitar", "A talking drum", "A xylophone"], "A", r"""
In a **flute**, the player's breath makes a column of air vibrate.

Option A guitar is a stringed instrument. Option A talking drum and Option A xylophone are percussion instruments, because they are struck.
""", "Book 2, pages 346-349")

idea("easy", A, "Air vibrates in a pipe that is closed at one end. What is always found at the **closed end**?",
     "A node", ["An antinode", "A beat", "An echo of a different pitch"], "B", r"""
The air next to the closed end cannot move, so there is a **node** there.

Option An antinode is found at the **open** end, where the air is free to move. Option A beat is a rise and fall in loudness when two notes are nearly equal. Option An echo of a different pitch is wrong because reflection does not change the frequency.
""", "Book 2, page 344")

idea("easy", A, "When does **resonance** take place?",
     "When a body is made to vibrate at its own natural frequency", ["When a body is made to vibrate at a very low frequency", "When two sounds travel in opposite directions", "When a body stops vibrating"], "C", r"""
If the force acts at the **natural frequency** of the body, each push adds to the last one, and the vibration becomes very large.

Option When a body is made to vibrate at a very low frequency is wrong because the natural frequency may be high or low. Option When two sounds travel in opposite directions can give a stationary wave, but this alone is not resonance. Option When a body stops vibrating is the opposite of resonance.
""", "Book 2, page 339")

idea("easy", T, "Why does a box guitar have a large **hollow body**?",
     "It makes a larger amount of air vibrate, so the sound is louder", ["It raises the pitch of the strings", "It makes the strings lighter", "It stops the strings from vibrating"], "D", r"""
A thin string moves very little air. The body is forced to vibrate with the string, and its large surface moves **much more air**, so the sound is louder.

Option It raises the pitch of the strings is wrong because the body vibrates at the same frequency as the string. Option It makes the strings lighter is wrong because the body does not change the strings. Option It stops the strings from vibrating would give no sound.
""", "Book 2, page 349")

# ======================= MEDIUM =======================
calc("medium", A, "A pipe 25 cm long is closed at one end. What is its fundamental frequency? (Speed of sound = 340 m/s. Ignore the end correction.)",
     "340 Hz", ["680 Hz", "1360 Hz", "85 Hz"], "A", r"""
$\lambda = 4l = 4 \times 0.25 = 1.0\text{ m}$

$f = \dfrac{v}{\lambda} = \dfrac{340}{1.0} = 340\text{ Hz}$

Option 680 Hz uses $\lambda = 2l$, which is for an **open** pipe. Option 1360 Hz uses $\lambda = l$. Option 85 Hz multiplies 340 by 0.25.
""", Q(340 / (4 * .25), "Hz"), [Q(680, "Hz"), Q(1360, "Hz"), Q(85, "Hz")])

calc("medium", A, "An organ pipe 85 cm long is **open at both ends**. What is its fundamental frequency? (Speed of sound = 340 m/s. Ignore the end correction.)",
     "200 Hz", ["100 Hz", "400 Hz", "289 Hz"], "B", r"""
$\lambda = 2l = 2 \times 0.85 = 1.7\text{ m}$

$f = \dfrac{340}{1.7} = 200\text{ Hz}$

Option 100 Hz uses $\lambda = 4l$, which is for a **closed** pipe. Option 400 Hz uses $\lambda = l$. Option 289 Hz multiplies 340 by 0.85.
""", Q(340 / 1.7, "Hz"), [Q(100, "Hz"), Q(400, "Hz"), Q(289, "Hz")])

calc("medium", T, "A string gives a note of 150 Hz. Its tension is made **four times** as large, and its length does not change. What is the new frequency?",
     "300 Hz", ["600 Hz", "75 Hz", "38 Hz"], "C", r"""
$f \propto \sqrt{T}$

$f = 150 \times \sqrt{4} = 300\text{ Hz}$

Option 600 Hz multiplies by 4 and forgets the square root. Option 75 Hz divides by 2, but a tighter string gives a **higher** note. Option 38 Hz divides by 4.
""", Q(300, "Hz"), [Q(600, "Hz"), Q(75, "Hz"), Q(37.5, "Hz")], rounded=True)

calc("medium", T, "A string 80 cm long gives a note of 300 Hz. The player presses it so that only 50 cm can vibrate. The tension does not change. What is the new frequency?",
     "480 Hz", ["188 Hz", "330 Hz", "768 Hz"], "D", r"""
$f \propto \dfrac{1}{l}$, so $f_1l_1 = f_2l_2$:

$f_2 = \dfrac{300 \times 80}{50} = 480\text{ Hz}$

Option 188 Hz turns the lengths the wrong way round, but a shorter string gives a **higher** note. Option 330 Hz adds the change in length, 30, to the frequency. Option 768 Hz squares the ratio of the lengths.
""", Q(480, "Hz"), [Q(187.5, "Hz"), Q(330, "Hz"), Q(300 * 2.56, "Hz")], rounded=True)

calc("medium", A, "A fork of 500 Hz is held over a resonance tube. Loud sounds are heard when the air column is 16 cm long, and next when it is 50 cm long. What is the speed of sound?",
     "340 m/s", ["170 m/s", "320 m/s", "333 m/s"], "A", r"""
The two lengths differ by **half** a wavelength:

$\lambda = 2(0.50 - 0.16) = 0.68\text{ m}$

$v = f\lambda = 500 \times 0.68 = 340\text{ m/s}$

Option 170 m/s takes the difference as a whole wavelength. Option 320 m/s uses only the first length, $4 \times 0.16$, and Option 333 m/s uses only the second, $\dfrac{4}{3} \times 0.50$. Both forget the end correction.
""", Q(500 * 2 * .34, "m/s"), [Q(170, "m/s"), Q(500 * .64, "m/s"), Q(500 * 2 / 3, "m/s")], rounded=True)

calc("medium", T, "A rope of mass 0.01 kg for each metre is stretched with a tension of 64 N. How fast does a wave travel along it?",
     "80 m/s", ["6400 m/s", "0.8 m/s", "8 m/s"], "B", r"""
$v = \sqrt{\dfrac{T}{M}} = \sqrt{\dfrac{64}{0.01}} = \sqrt{6400} = 80\text{ m/s}$

Option 6400 m/s forgets the square root. Option 0.8 m/s multiplies 64 by 0.01 and then takes the square root. Option 8 m/s is the square root of the tension only.
""", Q(80, "m/s"), [Q(6400, "m/s"), Q(.8, "m/s"), Q(8, "m/s")])

idea("medium", A, "A radio picks up only **one** station at a time, although waves from many stations reach it. Which idea explains this?",
     "Resonance: its circuit is tuned to the frequency of that station", ["Beats: the waves of all the stations are added together", "Reverberation: the waves are reflected many times", "Refraction: the waves bend as they enter the radio"], "C", r"""
Turning the knob changes the **natural frequency** of the circuit in the radio. Only the wave of the same frequency makes the circuit vibrate strongly. This is **resonance**.

Option Beats: the waves of all the stations are added together would mix the stations, not choose one. Option Reverberation: the waves are reflected many times is about sound in a hall. Option Refraction: the waves bend as they enter the radio does not choose one frequency either.
""", "Book 2, pages 339-340")

calc("medium", A, "The fundamental frequency of a pipe closed at one end is 150 Hz. What is the frequency of its **first overtone**?",
     "450 Hz", ["300 Hz", "600 Hz", "151 Hz"], "D", r"""
A closed pipe gives only the odd harmonics: $f_0$, $3f_0$, $5f_0$, and so on. The first overtone is the next one after the fundamental:

$3 \times 150 = 450\text{ Hz}$

Option 300 Hz is the first overtone of an **open** pipe. Option 600 Hz is four times the fundamental, and an even harmonic is not possible here. Option 151 Hz adds 1.
""", Q(450, "Hz"), [Q(300, "Hz"), Q(600, "Hz"), Q(151, "Hz")])

idea("medium", A, "An open pipe and a pipe closed at one end have the **same length**. How do their fundamental notes compare?",
     "The open pipe has twice the frequency of the closed pipe", ["The closed pipe has twice the frequency of the open pipe", "Both have the same frequency", "The open pipe has four times the frequency of the closed pipe"], "A", r"""
Open pipe: $f = \dfrac{v}{2l}$. Closed pipe: $f = \dfrac{v}{4l}$. So the open pipe has **twice** the frequency and sounds one octave higher.

Option The closed pipe has twice the frequency of the open pipe has the pipes the wrong way round. Option Both have the same frequency forgets that the closed end needs a node. Option The open pipe has four times the frequency of the closed pipe takes the 4 from one formula and forgets the 2 in the other.
""", "Book 2, pages 344-345")

calc("medium", T, "Two strings have the same length and the same tension. The thick string has **9 times** the mass per metre of the thin one. The thin string gives 330 Hz. What does the thick string give?",
     "110 Hz", ["37 Hz", "990 Hz", "330 Hz"], "B", r"""
$f \propto \dfrac{1}{\sqrt{M}}$

$f = \dfrac{330}{\sqrt{9}} = 110\text{ Hz}$

Option 37 Hz divides by 9 and forgets the square root. Option 990 Hz multiplies by 3, but a heavier string gives a **lower** note. Option 330 Hz takes it that the mass does not matter.
""", Q(110, "Hz"), [Q(F(330, 9), "Hz"), Q(990, "Hz"), Q(330, "Hz")], rounded=True)

idea("medium", A, "In a resonance tube experiment, why is a small **end correction** added to the length of the air column?",
     "The antinode is a little above the open end", ["The node is a little above the water", "The water rises while the fork is sounding", "The fork changes its frequency near the tube"], "C", r"""
The air just outside the tube also vibrates, so the antinode is **slightly above** the open end. The true quarter wavelength is $l + c$.

Option The node is a little above the water is wrong because the node is at the water surface, where the air cannot move. Option The water rises while the fork is sounding is wrong because the level is fixed when the length is read. Option The fork changes its frequency near the tube is wrong because the frequency of a fork is fixed.
""", "Book 2, page 346")

# ======================= HARD =======================
calc("hard", T, "A wire 0.80 m long has a **total** mass of 2 g and is under a tension of 100 N. What is its fundamental frequency?",
     "125 Hz", ["250 Hz", "63 Hz", "140 Hz"], "D", r"""
1. Mass per metre: $M = \dfrac{0.002}{0.80} = 0.0025\text{ kg/m}$
2. $f = \dfrac{1}{2l}\sqrt{\dfrac{T}{M}} = \dfrac{1}{1.6}\sqrt{\dfrac{100}{0.0025}} = \dfrac{200}{1.6} = 125\text{ Hz}$

Option 250 Hz uses $\dfrac{1}{l}$, which gives the first overtone. Option 63 Hz uses $\dfrac{1}{4l}$, as for a closed pipe. Option 140 Hz uses the total mass, 0.002 kg, as the mass per metre.
""", Q(math.sqrt(100 / .0025) / 1.6, "Hz"), [Q(250, "Hz"), Q(62.5, "Hz"), Q(math.sqrt(100 / .002) / 1.6, "Hz")], rounded=True)

calc("hard", A, "With one tuning fork, a tube closed at one end by water resonates first at 15.5 cm and next at 49.5 cm. What is the **end correction**?",
     "1.5 cm", ["17.0 cm", "1.0 cm", "18.5 cm"], "A", r"""
1. $\dfrac{\lambda}{2} = 49.5 - 15.5 = 34.0\text{ cm}$, so $\dfrac{\lambda}{4} = 17.0\text{ cm}$
2. $l_1 + c = \dfrac{\lambda}{4}$, so $c = 17.0 - 15.5 = 1.5\text{ cm}$

Option 17.0 cm is a quarter of the wavelength. Option 1.0 cm takes a third of the second length, 16.5 cm, and forgets that it needs the correction too. Option 18.5 cm subtracts 15.5 cm from half of the wavelength.
""", Q((49.5 - 15.5) / 2 - 15.5, "cm"), [Q(17, "cm"), Q(49.5 / 3 - 15.5, "cm"), Q(34 - 15.5, "cm")])

calc("hard", A, "The first **overtone** of a closed pipe 30 cm long has the same frequency as the **fundamental** of an open pipe. How long is the open pipe? Ignore end corrections.",
     "20 cm", ["60 cm", "10 cm", "45 cm"], "B", r"""
Closed pipe, first overtone: $f = \dfrac{3v}{4 \times 30} = \dfrac{v}{40}$

Open pipe, fundamental: $f = \dfrac{v}{2L}$

$2L = 40$, so $L = 20\text{ cm}$

Option 60 cm uses the fundamental of the closed pipe, not its overtone. Option 10 cm is a quarter of the wavelength of 40 cm, not half. Option 45 cm multiplies 30 by $\dfrac{3}{2}$.
""", Q(F(4 * 30, 3) / 2, "cm"), [Q(60, "cm"), Q(10, "cm"), Q(45, "cm")])

calc("hard", T, "Two identical strings, each 50 cm long, both give 245 Hz. One of them is **shortened** to 49 cm with the same tension, and they are plucked together. How many beats are heard each second?",
     "5", ["1", "495", "10"], "C", r"""
1. $f \propto \dfrac{1}{l}$: the shorter string gives $\dfrac{245 \times 50}{49} = 250\text{ Hz}$
2. Beats: $250 - 245 = 5$ each second

Option 1 takes the change of 1 cm as a change of 1 Hz. Option 495 adds the frequencies. Option 10 doubles the difference.
""", F(245 * 50, 49) - 245, [F(1), F(495), F(10)])

calc("hard", T, "A string under a tension of 50 N gives 200 Hz. What tension makes the **same length** of it give 240 Hz?",
     "72 N", ["60 N", "42 N", "35 N"], "D", r"""
$f \propto \sqrt{T}$, so $T \propto f^2$:

$T = 50 \times \left(\dfrac{240}{200}\right)^2 = 50 \times 1.44 = 72\text{ N}$

Option 60 N forgets to square the ratio. Option 42 N divides by 1.2 and Option 35 N divides by 1.44, but a higher note needs a **larger** tension.
""", Q(72, "N"), [Q(60, "N"), Q(50 / 1.2, "N"), Q(50 / 1.44, "N")], rounded=True)

calc("hard", A, "A fork of 425 Hz sounds above a tall jar 1.1 m deep, which is full of water. The water is slowly run out until the jar is empty. How many times does the air column **resonate**? (Speed of sound = 340 m/s. Ignore the end correction.)",
     "3", ["5", "2", "4"], "A", r"""
1. $\lambda = \dfrac{340}{425} = 0.80\text{ m}$
2. A closed column resonates at $\dfrac{\lambda}{4}$, $\dfrac{3\lambda}{4}$, $\dfrac{5\lambda}{4}$ and so on: 0.20 m, 0.60 m, 1.00 m, 1.40 m
3. Only the first **3** are within 1.1 m.

Option 5 counts every 0.20 m, but only the odd multiples of $\dfrac{\lambda}{4}$ give resonance. Option 2 uses $\dfrac{\lambda}{2}$ and $\lambda$, which is for an open pipe. Option 4 counts 1.40 m as well, which is deeper than the jar.
""", F(sum(1 for k in range(1, 50, 2) if k * .2 <= 1.1)), [F(sum(1 for k in range(1, 50) if k * .2 <= 1.1)), F(sum(1 for k in range(1, 50) if k * .4 <= 1.1)), F(4)])

idea("hard", A, "Four pendulums of lengths 20 cm, 40 cm, 60 cm and 80 cm hang from the same loose string. A fifth pendulum, 40 cm long, is tied to the string and set swinging. Which of the four swings with the **largest** amplitude?",
     "The 40 cm one", ["The 20 cm one", "The 80 cm one", "They all swing equally"], "B", r"""
The natural frequency of a pendulum depends on its **length**. The 40 cm one has the same natural frequency as the driver, so it resonates and swings the most.

Option The 20 cm one is light and quick, but its natural frequency is too high. Option The 80 cm one has a natural frequency that is too low. Option They all swing equally is wrong because the others make only small, forced vibrations.
""", "Book 2, page 339")

paper.write(sys.argv[1])
