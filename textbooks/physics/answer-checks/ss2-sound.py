r"""SS2 Sound questions (New School Physics, Book 2, Chapter 15, sections 15.1-15.3, pages 332-340).

Original questions that follow the chapter. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss2-sound.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q  # also puts mcq.py on the path
from mcq import Ratio

paper = Paper("Sound")
calc, idea = paper.calc, paper.idea
P, E, C = "Production and speed of sound", "Echoes and reverberation", "Pitch, loudness and quality"

# ======================= EASY =======================
idea("easy", P, "What must an object do to produce a sound?",
     "Vibrate", ["Become hot", "Give out light", "Move in a straight line"], "A", r"""
Every sound starts from something that **vibrates**, such as a string, a drum skin or the air in a flute.

Option Become hot is wrong because a hot, still iron makes no sound. Option Give out light is wrong because light and sound are different, and a silent lamp gives light. Option Move in a straight line is wrong because the object must move to and fro.
""", "Book 2, page 332")

idea("easy", P, "Through which of these can sound **not** travel?",
     "The empty space between two planets", ["The water in a swimming pool", "A steel railway line", "The air in a balloon"], "B", r"""
Sound is a mechanical wave, so it needs particles to pass on the vibration. **Empty space** has almost none.

Option The water in a swimming pool carries sound faster than air does. Option A steel railway line carries it faster still. Option The air in a balloon carries sound like any other air.
""", "Book 2, pages 332-333")

calc("easy", P, "A gun is fired, and a person 1020 m away hears the sound 3 s later. What is the speed of the sound?",
     "340 m/s", ["3060 m/s", "170 m/s", "680 m/s"], "C", r"""
$v = \dfrac{\text{distance}}{\text{time}} = \dfrac{1020}{3} = 340\text{ m/s}$

Option 3060 m/s multiplies the distance by the time. Option 170 m/s halves the distance and Option 680 m/s doubles it, as if this were an echo. Here the sound travels only one way.
""", Q(340, "m/s"), [Q(3060, "m/s"), Q(170, "m/s"), Q(680, "m/s")])

calc("easy", E, "A student stands 51 m from a high wall and claps once. How long after the clap is the echo heard? (Speed of sound = 340 m/s)",
     "0.30 s", ["0.15 s", "3.33 s", "6.67 s"], "D", r"""
The sound goes to the wall **and back**: $2 \times 51 = 102\text{ m}$

$t = \dfrac{102}{340} = 0.30\text{ s}$

Option 0.15 s is the time to reach the wall only. Option 3.33 s divides 340 by 102. Option 6.67 s divides 340 by 51.
""", Q(.3, "s"), [Q(.15, "s"), Q(340 / 102, "s"), Q(340 / 51, "s")], rounded=True)

idea("easy", C, "On what does the **pitch** of a note depend?",
     "The frequency of the vibration", ["The amplitude of the vibration", "The speed of the sound", "The distance from the listener"], "A", r"""
A higher **frequency** gives a higher pitch.

Option The amplitude of the vibration decides how **loud** the note is. Option The speed of the sound is the same for all notes in the same air. Option The distance from the listener changes the loudness, not the pitch.
""", "Book 2, page 337")

idea("easy", C, "A drum is hit gently and then hit hard. Why is the second sound **louder**?",
     "The drum skin vibrates with a larger amplitude", ["The drum skin vibrates with a much higher frequency", "The sound travels faster", "The sound waves become transverse"], "B", r"""
A harder hit gives the skin more energy. It moves through a larger distance, so the **amplitude** is larger and the sound is louder.

Option The drum skin vibrates with a much higher frequency would raise the **pitch**. Option The sound travels faster is wrong because the speed does not depend on the loudness. Option The sound waves become transverse is wrong because sound in air is always longitudinal.
""", "Book 2, page 338")

idea("easy", C, "A violin and a flute play notes of the same pitch and the same loudness. What makes them sound **different**?",
     "Their quality, or timbre", ["Their frequency", "Their speed in air", "Their amplitude"], "C", r"""
Each instrument adds its own **overtones** to the main note. This gives each its own quality, also called timbre.

Option Their frequency is the same, because the pitch is the same. Option Their speed in air is the same for all sounds. Option Their amplitude decides the loudness, which is the same here.
""", "Book 2, page 338")

idea("easy", E, "Why are thick curtains and soft boards put on the walls of a large hall?",
     "To absorb sound and reduce reverberation", ["To reflect sound and make more echoes", "To raise the pitch of the music", "To make the sound travel faster"], "D", r"""
Hard walls reflect sound again and again, so each word lasts too long and mixes with the next. Soft materials **absorb** the sound and make speech clear.

Option To reflect sound and make more echoes is the opposite. Hard, smooth walls do this. Option To raise the pitch of the music is wrong because the source sets the pitch. Option To make the sound travel faster is wrong because curtains do not change the air.
""", "Book 2, page 335")

# ======================= MEDIUM =======================
calc("medium", P, "What is the wavelength in air of a note of frequency 680 Hz? (Speed of sound = 340 m/s)",
     "0.50 m", ["2.00 m", "0.25 m", "1.00 m"], "A", r"""
$\lambda = \dfrac{v}{f} = \dfrac{340}{680} = 0.50\text{ m}$

Option 2.00 m divides the wrong way round. Option 0.25 m is half a wavelength, the distance from a compression to the next rarefaction. Option 1.00 m doubles the wavelength.
""", Q(.5, "m"), [Q(2, "m"), Q(.25, "m"), Q(1, "m")])

calc("medium", E, "A fishing boat sends a pulse of sound straight down. The echo from the sea bed returns after 1.2 s. How deep is the sea there? (Speed of sound in sea water = 1500 m/s)",
     "900 m", ["1800 m", "1250 m", "450 m"], "B", r"""
The sound goes down and back up in 1.2 s:

$d = \dfrac{vt}{2} = \dfrac{1500 \times 1.2}{2} = 900\text{ m}$

Option 1800 m is the distance down **and** back. Option 1250 m divides 1500 by 1.2. Option 450 m halves the distance twice.
""", Q(900, "m"), [Q(1800, "m"), Q(1250, "m"), Q(450, "m")])

idea("medium", P, "Sound travels a little faster in the open air at noon than at dawn. What is the main reason?",
     "The air is warmer at noon", ["The air pressure is always higher at noon", "Sounds are louder at noon", "Sounds have a higher pitch at noon"], "C", r"""
In **warmer** air the molecules move faster, so they pass on the vibration faster.

Option The air pressure is always higher at noon is not true, and a change of pressure alone does not change the speed of sound. Option Sounds are louder at noon and Option Sounds have a higher pitch at noon are wrong as reasons, because neither loudness nor pitch changes the speed.
""", "Book 2, page 334")

calc("medium", C, "Two guitar strings of frequencies 440 Hz and 444 Hz are plucked together. How many **beats** are heard each second?",
     "4", ["884", "442", "2"], "D", r"""
The beat frequency is the **difference** between the two frequencies:

$444 - 440 = 4$ beats each second

Option 884 adds the frequencies. Option 442 takes their average. Option 2 takes half of the difference.
""", F(4), [F(884), F(442), F(2)])

calc("medium", C, "A disc siren has 40 holes and turns 15 times every second. What is the frequency of the note?",
     "600 Hz", ["2.7 Hz", "55 Hz", "10 Hz"], "A", r"""
Each hole lets one puff of air through as it passes the jet:

$f = 40 \times 15 = 600\text{ Hz}$

Option 2.7 Hz divides the holes by the turns. Option 55 Hz adds them. Option 10 Hz takes the 15 turns as turns in a **minute**.
""", Q(600, "Hz"), [Q(F(40, 15), "Hz"), Q(55, "Hz"), Q(10, "Hz")], rounded=True)

calc("medium", E, "The ear can separate two sounds only if they are at least 0.1 s apart. On a hot day the speed of sound is 350 m/s. How near can a wall be and still give a **separate** echo of a clap?",
     "17.5 m", ["35.0 m", "8.8 m", "3500.0 m"], "B", r"""
In 0.1 s the sound travels $350 \times 0.1 = 35\text{ m}$, to the wall and back.

$d = \dfrac{35}{2} = 17.5\text{ m}$

Option 35.0 m forgets that the sound travels both ways. Option 8.8 m halves the distance twice. Option 3500.0 m divides by 0.1 instead of multiplying.
""", Q(17.5, "m"), [Q(35, "m"), Q(8.75, "m"), Q(3500, "m")], rounded=True)

calc("medium", C, "A note has a frequency of 320 Hz. What is the frequency of the note **one octave higher**?",
     "640 Hz", ["160 Hz", "328 Hz", "960 Hz"], "C", r"""
A note one octave higher has **twice** the frequency:

$2 \times 320 = 640\text{ Hz}$

Option 160 Hz is the note one octave **lower**. Option 328 Hz adds 8, because an octave has 8 notes. Option 960 Hz is three times the frequency.
""", Q(640, "Hz"), [Q(160, "Hz"), Q(328, "Hz"), Q(960, "Hz")])

calc("medium", C, "A listener moves from 10 m to 30 m away from a small bell in an open field. What fraction of the first **intensity** of the sound reaches the listener now?",
     r"$\dfrac{1}{9}$", [r"$\dfrac{1}{3}$", "$3$", "$9$"], "D", r"""
The intensity is inversely proportional to the **square** of the distance:

$\left(\dfrac{10}{30}\right)^2 = \dfrac{1}{9}$

Option $\dfrac{1}{3}$ forgets to square. Option $3$ and Option $9$ turn the fraction upside down, but the sound is **weaker** farther away.
""", F(10, 30) ** 2, [F(1, 3), F(3), F(9)])

idea("medium", C, "What is the difference between a **musical note** and a **noise**?",
     "A note has regular vibrations, and a noise has irregular vibrations", ["A note is always loud, and a noise is always soft", "A note travels in air, and a noise travels only in solids", "A note is a transverse wave, and a noise is a longitudinal wave"], "A", r"""
A musical note comes from vibrations of a **regular** frequency, so it has a definite pitch. The vibrations of a noise, such as a wheel on a rough road, are irregular.

Option A note is always loud, and a noise is always soft is wrong because both can be loud or soft. Option A note travels in air, and a noise travels only in solids is wrong because both travel in any medium. Option A note is a transverse wave, and a noise is a longitudinal wave is wrong because all sound in air is longitudinal.
""", "Book 2, page 338")

calc("medium", E, "A student 100 m from a wall claps so that each clap falls exactly on the echo of the last one. There are 20 intervals between claps in 12 s. What is the speed of sound?",
     "333 m/s", ["167 m/s", "8 m/s", "17 m/s"], "B", r"""
1. Time between claps: $\dfrac{12}{20} = 0.6\text{ s}$
2. In this time the sound goes to the wall and back: $200\text{ m}$
3. $v = \dfrac{200}{0.6} = 333\text{ m/s}$

Option 167 m/s forgets that the sound travels both ways. Option 8 m/s divides 100 m by the whole 12 s. Option 17 m/s divides 200 m by the whole 12 s.
""", Q(200 / .6, "m/s"), [Q(100 / .6, "m/s"), Q(100 / 12, "m/s"), Q(200 / 12, "m/s")], rounded=True)

calc("medium", P, "A sound has a wavelength of 0.34 m in air, where its speed is 340 m/s. It passes into water, where its speed is 1500 m/s. What is its wavelength in the water?",
     "1.50 m", ["0.08 m", "0.34 m", "4.41 m"], "C", r"""
The frequency does not change: $f = \dfrac{340}{0.34} = 1000\text{ Hz}$

$\lambda = \dfrac{1500}{1000} = 1.50\text{ m}$

Option 0.08 m turns the ratio of the speeds upside down. Option 0.34 m takes the wavelength as unchanged. Option 4.41 m is only the ratio $\dfrac{1500}{340}$, not multiplied by the wavelength.
""", Q(1.5, "m"), [Q(.34 * 340 / 1500, "m"), Q(.34, "m"), Q(1500 / 340, "m")], rounded=True)

# ======================= HARD =======================
calc("hard", E, "A hunter between two parallel cliffs fires a gun. One echo is heard after 1 s and another after 2 s. How far apart are the cliffs? (Speed of sound = 340 m/s)",
     "510 m", ["1020 m", "340 m", "170 m"], "D", r"""
1. Distance to the nearer cliff: $\dfrac{340 \times 1}{2} = 170\text{ m}$
2. Distance to the farther cliff: $\dfrac{340 \times 2}{2} = 340\text{ m}$
3. The hunter is **between** them: $170 + 340 = 510\text{ m}$

Option 1020 m forgets that each sound travels both ways. Option 340 m is the distance to the farther cliff only. Option 170 m subtracts the distances, or gives the nearer cliff only.
""", Q(510, "m"), [Q(1020, "m"), Q(340, "m"), Q(170, "m")])

calc("hard", P, "A worker hits a long steel rail with a hammer. Another worker, 1700 m away with one ear on the rail, hears the blow **twice**. What is the time between the two sounds? (Speed of sound: 340 m/s in air, 5000 m/s in steel)",
     "4.66 s", ["5.34 s", "5.00 s", "0.34 s"], "A", r"""
1. Through the air: $\dfrac{1700}{340} = 5.00\text{ s}$
2. Through the steel: $\dfrac{1700}{5000} = 0.34\text{ s}$
3. Time between them: $5.00 - 0.34 = 4.66\text{ s}$

Option 5.34 s adds the times. Option 5.00 s is the time through the air only. Option 0.34 s is the time through the steel only.
""", Q(4.66, "s"), [Q(5.34, "s"), Q(5, "s"), Q(.34, "s")])

calc("hard", C, "A tuning fork gives 3 beats per second with a fork of 512 Hz. Wax is added to the first fork bit by bit, which makes it vibrate more and more **slowly**. The beats increase steadily from 3 to 5 per second. What was the frequency of the first fork **without** the wax?",
     "509 Hz", ["515 Hz", "507 Hz", "517 Hz"], "B", r"""
1. From 3 beats per second, the first fork is either 509 Hz or 515 Hz.
2. Wax **lowers** its frequency. From 515 Hz, it would come nearer to 512 Hz at first, and the beats would become fewer.
3. The beats increased all the time, so its frequency was already **below** 512 Hz: it was 509 Hz.

Option 515 Hz is the other value that gives 3 beats. The first bit of wax would then give fewer beats, not more. Option 507 Hz is the frequency **with** the wax. Option 517 Hz adds 5 to 512.
""", Q(512 - 3, "Hz"), [Q(515, "Hz"), Q(507, "Hz"), Q(517, "Hz")])

calc("hard", E, "A lorry moves at 20 m/s straight towards a cliff. When it is 540 m from the cliff, the driver sounds the horn once. How long after this does the driver hear the echo? (Speed of sound = 340 m/s)",
     "3.0 s", ["3.2 s", "1.5 s", "3.4 s"], "C", r"""
In $t$ seconds the sound travels $340t$ and the lorry travels $20t$. Together they cover the distance to the cliff **twice**:

$340t + 20t = 2 \times 540$

$360t = 1080$, so $t = 3.0\text{ s}$

Option 3.2 s forgets that the lorry moves. Option 1.5 s covers the distance only once. Option 3.4 s subtracts the speed of the lorry, which is right if it drives **away** from the cliff.
""", Q(1080 / 360, "s"), [Q(1080 / 340, "s"), Q(1.5, "s"), Q(1080 / 320, "s")], rounded=True)

calc("hard", P, r"The speed of sound in air is proportional to the square root of the **absolute** temperature. At what temperature is it 10% greater than at $0^\circ\text{C}$?",
     r"$57^\circ\text{C}$", [r"$27^\circ\text{C}$", r"$10^\circ\text{C}$", r"$330^\circ\text{C}$"], "D", r"""
$\dfrac{v_2}{v_1} = \sqrt{\dfrac{T_2}{T_1}}$, so $\dfrac{T_2}{273} = 1.1^2 = 1.21$

$T_2 = 273 \times 1.21 = 330\text{ K}$

$330 - 273 = 57^\circ\text{C}$

Option $27^\circ\text{C}$ forgets to square 1.1. Option $10^\circ\text{C}$ takes 10% as $10^\circ\text{C}$. Option $330^\circ\text{C}$ forgets to change kelvin to Celsius.
""", Q(273 * 1.21 - 273, "°C"), [Q(273 * 1.1 - 273, "°C"), Q(10, "°C"), Q(273 * 1.21, "°C")], rounded=True)

calc("hard", C, "A siren disc with 48 holes gives the same note as a tuning fork of 384 Hz. How many turns does the disc make in one **minute**?",
     "480", ["8", "23040", "0.125"], "A", r"""
1. Turns each second: $\dfrac{384}{48} = 8$
2. Turns each minute: $8 \times 60 = 480$

Option 8 is the number of turns in one **second**. Option 23040 multiplies 384 by 60 and forgets the holes. Option 0.125 divides 48 by 384.
""", F(384, 48) * 60, [F(8), F(23040), F(1, 8)])

idea("hard", P, "Sounds from a distant village are often heard more clearly on a cool, clear **night** than in the day. Which explanation is best?",
     "The air near the ground is cooler, so the sound is bent down towards the ground", ["The air near the ground is hotter, so the sound is bent down towards the ground", "Sound travels faster when there is no light", "The pitch of every sound is higher at night"], "B", r"""
At night the ground cools quickly, so the air near it is **cooler** than the air above. Sound travels more slowly in cool air, so the waves are **refracted** back down towards the listener.

Option The air near the ground is hotter, so the sound is bent down towards the ground describes the daytime air, and then the sound bends **upwards**, away from the listener. Option Sound travels faster when there is no light is wrong because light has no effect on sound. Option The pitch of every sound is higher at night is wrong because the source sets the pitch.
""", "Book 2, page 336")

paper.write(sys.argv[1])
