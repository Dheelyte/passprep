r"""SS2 Reflection of light questions (New School Physics, Book 2, Chapter 12, pages 274-293).

Original questions that follow the chapter. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss2-reflection.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q  # also puts mcq.py on the path
from mcq import Ratio

paper = Paper("Light")
calc, idea = paper.calc, paper.idea
S, P, C = "Sources and propagation of light", "Reflection at plane mirrors", "Reflection at curved mirrors"

# ======================= EASY =======================
idea("easy", S, "Which of these is a **luminous** object?",
     "A candle flame", ["The Moon", "A plane mirror", "A white wall"], "A", r"""
A luminous object **makes its own light**. A candle flame does this.

Option The Moon only reflects light from the Sun. Option A plane mirror reflects light very well, but it makes none. Option A white wall is seen only when light from something else falls on it.
""", "Book 2, page 274")

calc("easy", P, "A ray of light makes an angle of $35^\\circ$ with the **surface** of a plane mirror. What is the angle of reflection?",
     r"$55^\circ$", [r"$35^\circ$", r"$110^\circ$", r"$70^\circ$"], "B", r"""
Angles of incidence and reflection are measured from the **normal**, which is at $90^\circ$ to the mirror:

$i = 90^\circ - 35^\circ = 55^\circ$, so $r = 55^\circ$

Option $35^\circ$ uses the angle with the mirror. Option $110^\circ$ is the angle between the two rays. Option $70^\circ$ doubles $35^\circ$, which gives the angle through which the ray is turned.
""", F(90 - 35), [F(35), F(110), F(70)])

idea("easy", P, "Which words describe the image that a **plane mirror** gives of a real object?",
     "Virtual, upright and the same size", ["Real, upright and the same size", "Virtual, inverted and the same size", "Virtual, upright and smaller"], "C", r"""
The image in a plane mirror is **virtual** (behind the mirror), **upright** and the **same size** as the object. Its left and right sides are changed over.

Option Real, upright and the same size is wrong because the image cannot be caught on a screen. Option Virtual, inverted and the same size is wrong because your head is at the top in a mirror. Option Virtual, upright and smaller describes the image in a **convex** mirror.
""", "Book 2, page 282")

calc("easy", P, "A student stands 3 m in front of a plane mirror. How far is the student from the **image**?",
     "6 m", ["3 m", "1.5 m", "9 m"], "D", r"""
The image is as far behind the mirror as the student is in front of it:

$3 + 3 = 6\text{ m}$

Option 3 m is the distance from the image to the **mirror**. Option 1.5 m halves the distance. Option 9 m adds the distance three times.
""", Q(6, "m"), [Q(3, "m"), Q(1.5, "m"), Q(9, "m")])

idea("easy", S, "What does the formation of a sharp **shadow** show about light?",
     "It travels in straight lines", ["It bends round large objects", "It needs air to travel through", "It is a longitudinal wave"], "A", r"""
An opaque object stops the light that falls on it. The light that passes its edges goes on in **straight lines**, so the space behind the object stays dark.

Option It bends round large objects would fill the shadow with light. Option It needs air to travel through is wrong because sunlight crosses empty space. Option It is a longitudinal wave is wrong because light is transverse, and a shadow does not show this.
""", "Book 2, page 275")

calc("easy", C, "A concave mirror has a radius of curvature of 40 cm. What is its focal length?",
     "20 cm", ["80 cm", "40 cm", "10 cm"], "B", r"""
$f = \dfrac{r}{2} = \dfrac{40}{2} = 20\text{ cm}$

Option 80 cm doubles the radius. Option 40 cm takes the focal length as equal to the radius. Option 10 cm halves twice.
""", Q(20, "cm"), [Q(80, "cm"), Q(40, "cm"), Q(10, "cm")])

idea("easy", C, "Why is a **convex** mirror used as a driving mirror?",
     "It gives an upright image and a wide view", ["It gives a magnified image", "It gives a real image on the glass", "It shows the exact distance of a car behind"], "C", r"""
A convex mirror always gives an **upright**, smaller image, and it shows a **wide** area behind the car.

Option It gives a magnified image is wrong because the image is always smaller than the object. Option It gives a real image on the glass is wrong because the image is virtual, behind the mirror. Option It shows the exact distance of a car behind is wrong. The small image makes the car look **farther away** than it is.
""", "Book 2, page 290")

idea("easy", S, "What is the order of the three bodies during an **eclipse of the Sun**?",
     "Sun, Moon, Earth", ["Sun, Earth, Moon", "Moon, Sun, Earth", "Earth, Sun, Moon"], "D", r"""
In a solar eclipse, the **Moon is between** the Sun and the Earth. Its shadow falls on part of the Earth.

Option Sun, Earth, Moon is the order in an eclipse of the **Moon**. Option Moon, Sun, Earth and Option Earth, Sun, Moon both put the Sun in the middle, and then neither body can shade the other.
""", "Book 2, page 276")

# ======================= MEDIUM =======================
calc("medium", S, "A door 2 m high is 5 m from the hole of a pinhole camera. The camera is 20 cm long. How high is the image of the door?",
     "8 cm", ["40 cm", "50 cm", "0.8 cm"], "A", r"""
$\dfrac{\text{image height}}{\text{object height}} = \dfrac{\text{length of camera}}{\text{distance of object}}$

$h = 200 \times \dfrac{20}{500} = 8\text{ cm}$

Option 40 cm multiplies 2 by 20 and forgets the distance of the door. Option 50 cm multiplies 20 cm by $\dfrac{5}{2}$. Option 0.8 cm makes a mistake in changing metres to centimetres.
""", Q(F(200 * 20, 500), "cm"), [Q(40, "cm"), Q(50, "cm"), Q(.8, "cm")])

calc("medium", P, "Two plane mirrors stand at an angle of $60^\\circ$ to each other. A pin is placed between them. How many images are formed?",
     "5", ["6", "3", "4"], "B", r"""
$n = \dfrac{360}{\theta} - 1 = \dfrac{360}{60} - 1 = 5$

Option 6 forgets to subtract 1. Option 3 uses $180^\circ$ instead of $360^\circ$. Option 4 subtracts 2, one for each mirror.
""", F(360, 60) - 1, [F(6), F(3), F(4)])

idea("medium", S, "The hole of a pinhole camera is made **larger**. What happens to the image?",
     "It becomes brighter but blurred", ["It becomes brighter and sharper", "It becomes darker but sharper", "It becomes upright"], "C", r"""
A larger hole lets in more light, so the image is **brighter**. But it acts like many small holes side by side, and their images overlap, so the image is **blurred**.

Option It becomes brighter and sharper has only the first part right. Option It becomes darker but sharper happens when the hole is made **smaller**. Option It becomes upright is wrong because the rays still cross at the hole, so the image is inverted.
""", "Book 2, page 277")

calc("medium", P, "A ray falls on a plane mirror. The direction of this ray is kept fixed, and the mirror is turned through $15^\\circ$. Through what angle does the **reflected** ray turn?",
     r"$30^\circ$", [r"$15^\circ$", r"$7.5^\circ$", r"$45^\circ$"], "D", r"""
When the mirror turns through $\theta$, the normal also turns through $\theta$. The angles of incidence **and** reflection both change by $\theta$, so the reflected ray turns through $2\theta$:

$2 \times 15^\circ = 30^\circ$

Option $15^\circ$ takes the ray as turning with the mirror. Option $7.5^\circ$ halves the angle. Option $45^\circ$ uses $3\theta$.
""", F(30), [F(15), F(15, 2), F(45)])

calc("medium", C, "An object is 30 cm from a concave mirror of focal length 20 cm. How far from the mirror is the image?",
     "60 cm", ["12 cm", "10 cm", "50 cm"], "A", r"""
$\dfrac{1}{v} = \dfrac{1}{f} - \dfrac{1}{u} = \dfrac{1}{20} - \dfrac{1}{30} = \dfrac{1}{60}$

$v = 60\text{ cm}$

Option 12 cm adds $\dfrac{1}{20}$ and $\dfrac{1}{30}$ instead of subtracting. Option 10 cm subtracts 20 from 30. Option 50 cm adds 20 and 30.
""", Q(1 / (F(1, 20) - F(1, 30)), "cm"), [Q(12, "cm"), Q(10, "cm"), Q(50, "cm")])

calc("medium", C, "A pin 2 cm high is 30 cm from a concave mirror. Its real image is 45 cm from the mirror. How high is the image?",
     "3.0 cm", ["1.3 cm", "17.0 cm", "0.7 cm"], "B", r"""
$M = \dfrac{v}{u} = \dfrac{45}{30} = 1.5$

$\text{Image height} = 1.5 \times 2 = 3.0\text{ cm}$

Option 1.3 cm turns the magnification upside down: $\dfrac{30}{45} \times 2$. Option 17.0 cm adds the difference of the distances, 15 cm, to the height. Option 0.7 cm is only the ratio $\dfrac{30}{45}$, without the height of the pin.
""", Q(3, "cm"), [Q(F(4, 3), "cm"), Q(17, "cm"), Q(F(2, 3), "cm")], rounded=True)

idea("medium", C, "Where must a person's face be to see a **magnified, upright** image in a concave shaving mirror?",
     "Between the mirror and its principal focus", ["At the centre of curvature", "Beyond the centre of curvature", "Between the focus and the centre of curvature"], "C", r"""
When the object is **nearer than the focus**, the reflected rays spread out. They seem to come from a magnified, upright, virtual image behind the mirror.

Option At the centre of curvature gives an inverted image of the same size. Option Beyond the centre of curvature gives an inverted, smaller image. Option Between the focus and the centre of curvature gives a magnified image, but it is **inverted**.
""", "Book 2, pages 286 and 290")

calc("medium", P, "A ray strikes a plane mirror at an angle of incidence of $25^\\circ$. Through what angle is the ray turned from its first direction?",
     r"$130^\circ$", [r"$50^\circ$", r"$155^\circ$", r"$65^\circ$"], "D", r"""
$d = 180^\circ - 2i = 180^\circ - 50^\circ = 130^\circ$

Option $50^\circ$ is the angle **between** the two rays. Option $155^\circ$ subtracts only one angle of $25^\circ$. Option $65^\circ$ is the angle between the ray and the mirror.
""", F(180 - 50), [F(50), F(155), F(65)])

calc("medium", P, "A girl walks straight towards a large plane mirror at 1.5 m/s. How fast do the girl and the image approach **each other**?",
     "3.0 m/s", ["1.5 m/s", "0.75 m/s", "2.25 m/s"], "A", r"""
The image moves towards the mirror at 1.5 m/s as well, from the other side:

$1.5 + 1.5 = 3.0\text{ m/s}$

Option 1.5 m/s is the speed of each one towards the **mirror**. Option 0.75 m/s halves the speed. Option 2.25 m/s squares the speed.
""", Q(3, "m/s"), [Q(1.5, "m/s"), Q(.75, "m/s"), Q(2.25, "m/s")])

idea("medium", S, "A ball stands in front of a **large** lamp. Its shadow has a dark centre with a grey ring round it. Why is the ring grey and not black?",
     "Light from only part of the lamp reaches it", ["No light from the lamp reaches it", "The ball lets some light pass through it", "Light bends round the ball by refraction"], "B", r"""
The grey ring is the **penumbra**. The ball hides one part of the lamp from it, but light from the other part still arrives.

Option No light from the lamp reaches it describes the dark centre, the **umbra**. Option The ball lets some light pass through it is wrong because the centre would then be grey as well. Option Light bends round the ball by refraction is wrong because refraction happens only when light enters a different medium.
""", "Book 2, page 276")

calc("medium", C, "A convex mirror has a focal length of 20 cm. An object is 30 cm in front of it. How far **behind** the mirror is the image?",
     "12 cm", ["60 cm", "10 cm", "50 cm"], "C", r"""
For a convex mirror, $f = -20\text{ cm}$ (real is positive):

$\dfrac{1}{v} = \dfrac{1}{-20} - \dfrac{1}{30} = -\dfrac{5}{60}$

$v = -12\text{ cm}$. The minus sign shows a virtual image, 12 cm behind the mirror.

Option 60 cm takes the focal length as positive, as for a concave mirror. Option 10 cm subtracts 20 from 30. Option 50 cm adds 20 and 30.
""", Q(-1 / (F(-1, 20) - F(1, 30)), "cm"), [Q(60, "cm"), Q(10, "cm"), Q(50, "cm")])

# ======================= HARD =======================
calc("hard", C, "A concave mirror of focal length 15 cm gives a **real** image that is 3 times as large as the object. How far is the object from the mirror?",
     "20 cm", ["10 cm", "60 cm", "45 cm"], "D", r"""
$M = \dfrac{v}{u} = 3$, so $v = 3u$ (positive, because the image is real).

$\dfrac{1}{15} = \dfrac{1}{u} + \dfrac{1}{3u} = \dfrac{4}{3u}$

$3u = 60$, so $u = 20\text{ cm}$

Option 10 cm is the answer for a **virtual** image 3 times as large. Option 60 cm is the distance of the image. Option 45 cm multiplies the focal length by 3.
""", Q(15 * F(4, 3), "cm"), [Q(15 * F(2, 3), "cm"), Q(60, "cm"), Q(45, "cm")])

calc("hard", C, "A dentist holds a concave mirror of focal length 12 mm near a tooth and sees an **upright** image that is 3 times as large as the tooth. How far is the mirror from the tooth?",
     "8 mm", ["16 mm", "24 mm", "4 mm"], "A", r"""
An upright image is virtual, so $v = -3u$:

$\dfrac{1}{12} = \dfrac{1}{u} - \dfrac{1}{3u} = \dfrac{2}{3u}$

$3u = 24$, so $u = 8\text{ mm}$

Option 16 mm is the answer for a **real**, inverted image. Option 24 mm is the distance of the image behind the mirror. Option 4 mm divides the focal length by 3.
""", Q(12 * F(2, 3), "mm"), [Q(12 * F(4, 3), "mm"), Q(24, "mm"), Q(4, "mm")])

calc("hard", P, "A woman is 1.6 m tall. What is the length of the **shortest** plane mirror, hung upright on a wall, in which the whole of her body can be seen at once?",
     "0.8 m", ["1.6 m", "0.4 m", "3.2 m"], "B", r"""
Light from the feet is reflected at a point **halfway** between the feet and the eyes. Light from the top of the head is reflected halfway between the eyes and the top of the head. So the mirror needs only half of the height:

$\dfrac{1.6}{2} = 0.8\text{ m}$

The distance from the mirror does not matter.

Option 1.6 m takes a mirror as tall as the woman. Option 0.4 m halves twice. Option 3.2 m doubles the height.
""", Q(.8, "m"), [Q(1.6, "m"), Q(.4, "m"), Q(3.2, "m")])

calc("hard", P, r"A beam strikes the small mirror of a galvanometer at right angles and returns to a scale 2 m away. The mirror then turns through $5^\circ$. How far does the spot of light move along the scale? ($\tan 5^\circ = 0.087$, $\tan 10^\circ = 0.176$, $\tan 20^\circ = 0.364$)",
     "35.2 cm", ["17.4 cm", "72.8 cm", "17.6 cm"], "C", r"""
The reflected beam turns through **twice** the angle: $2 \times 5^\circ = 10^\circ$

$x = 200 \times \tan 10^\circ = 200 \times 0.176 = 35.2\text{ cm}$

Option 17.4 cm uses $5^\circ$, the angle of the mirror. Option 72.8 cm uses $20^\circ$, doubling twice. Option 17.6 cm uses the right angle, but a distance of 1 m.
""", Q(200 * .176, "cm"), [Q(200 * .087, "cm"), Q(200 * .364, "cm"), Q(17.6, "cm")], rounded=True)

calc("hard", S, "The image of a tree in a pinhole camera is 4 cm high when the camera is 10 m from the tree. The camera is then moved 5 m **farther away**. How high is the image now?",
     "2.7 cm", ["6.0 cm", "2.0 cm", "8.0 cm"], "D", r"""
The height of the image is **inversely** proportional to the distance of the object. The new distance is $10 + 5 = 15\text{ m}$:

$h = 4 \times \dfrac{10}{15} = 2.7\text{ cm}$

Option 6.0 cm multiplies by $\dfrac{15}{10}$, but the image must get smaller. Option 2.0 cm halves the height. Option 8.0 cm takes the new distance as 5 m.
""", Q(F(40, 15), "cm"), [Q(6, "cm"), Q(2, "cm"), Q(8, "cm")], rounded=True)

calc("hard", C, "An object 3 cm high is placed 25 cm in front of a concave mirror of focal length 10 cm. How high is the image?",
     "2.0 cm", ["4.5 cm", "1.2 cm", "7.5 cm"], "A", r"""
1. $\dfrac{1}{v} = \dfrac{1}{10} - \dfrac{1}{25} = \dfrac{3}{50}$, so $v = \dfrac{50}{3}\text{ cm}$
2. $M = \dfrac{v}{u} = \dfrac{50}{3 \times 25} = \dfrac{2}{3}$
3. Height: $\dfrac{2}{3} \times 3 = 2.0\text{ cm}$

Option 4.5 cm turns the magnification upside down. Option 1.2 cm uses $\dfrac{f}{u}$ as the magnification. Option 7.5 cm uses $\dfrac{u}{f}$.
""", Q(3 * F(50, 75), "cm"), [Q(4.5, "cm"), Q(1.2, "cm"), Q(7.5, "cm")])

idea("hard", C, "A boy looks into a **concave** mirror from far away and walks slowly towards it until his face is very near the glass. How does the image of his face change?",
     "It is inverted at first, and upright and magnified at the end", ["It is upright at first, and inverted and small at the end", "It is upright and smaller all the time", "It is inverted and magnified all the time"], "B", r"""
Far away, beyond the centre of curvature, the image is real, **inverted** and small. It grows as the boy comes closer, and becomes blurred near the focus. Nearer than the focus, it is virtual, **upright and magnified**.

Option It is upright at first, and inverted and small at the end has the order the wrong way round. Option It is upright and smaller all the time describes a **convex** mirror. Option It is inverted and magnified all the time is true only between the centre of curvature and the focus.
""", "Book 2, page 286")

paper.write(sys.argv[1])
