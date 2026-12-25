r"""SS2 Lenses questions (New School Physics, Book 2, Chapter 13, section 13.6, pages 309-320).

Original questions that follow the chapter. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss2-lenses.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q  # also puts mcq.py on the path
from mcq import Ratio

paper = Paper("Light")
calc, idea = paper.calc, paper.idea
L = "Lenses"


def image(u, f):
    """Image distance by the lens formula, real is positive."""
    return 1 / (F(1, f) - F(1, u))


# ======================= EASY =======================
idea("easy", L, "How can you recognise a **converging** glass lens by its shape?",
     "It is thicker in the middle than at the edges", ["It is thinner in the middle than at the edges", "It has the same thickness everywhere", "It has two flat faces"], "A", r"""
A converging (convex) lens is **thicker in the middle**. It bends parallel rays inwards, towards a point.

Option It is thinner in the middle than at the edges describes a **diverging** (concave) lens. Option It has the same thickness everywhere describes a sheet of window glass, which does not bring rays together. Option It has two flat faces describes a glass block. A lens needs at least one curved face.
""", "Book 2, page 309")

calc("easy", L, "What is the power of a converging lens of focal length 25 cm?",
     "4 dioptres", ["0.04 dioptres", "0.25 dioptres", "25 dioptres"], "B", r"""
The focal length must be in **metres**: $25\text{ cm} = 0.25\text{ m}$

$P = \dfrac{1}{f} = \dfrac{1}{0.25} = 4\text{ dioptres}$

Option 0.04 dioptres leaves the focal length in centimetres. Option 0.25 dioptres has the number for the focal length in metres. Option 25 dioptres has the number for the focal length in centimetres.
""", Q(1 / F(25, 100), "dioptres"), [Q(F(1, 25), "dioptres"), Q(.25, "dioptres"), Q(25, "dioptres")])

idea("easy", L, "What kind of image does a **diverging** lens give of a real object?",
     "Virtual, upright and smaller", ["Real, inverted and smaller", "Virtual, upright and larger", "Real, upright and the same size"], "C", r"""
A diverging lens spreads the rays out. They seem to come from a **virtual, upright, smaller** image on the same side as the object. This is true for every position of the object.

Option Real, inverted and smaller is what a **converging** lens gives of a distant object. Option Virtual, upright and larger is what a converging lens gives when it is used as a magnifying glass. Option Real, upright and the same size is not possible with one lens, because a real image is always inverted.
""", "Book 2, page 312")

calc("easy", L, "A lens has a power of +2.5 dioptres. What is its focal length?",
     "40 cm", ["2.5 cm", "4 cm", "250 cm"], "D", r"""
$f = \dfrac{1}{P} = \dfrac{1}{2.5} = 0.4\text{ m} = 40\text{ cm}$

Option 2.5 cm takes the power as the focal length. Option 4 cm makes a mistake in changing metres to centimetres. Option 250 cm multiplies the power by 100 and does not divide.
""", Q(40, "cm"), [Q(2.5, "cm"), Q(4, "cm"), Q(250, "cm")])

idea("easy", L, "What happens to a ray of light that passes through the **optical centre** of a thin lens?",
     "It goes straight on", ["It passes through the principal focus", "It comes out parallel to the principal axis", "It is reflected back along its path"], "A", r"""
At the optical centre, the two faces of the lens are nearly parallel, so the ray goes **straight on** without turning.

Option It passes through the principal focus is true for a ray that arrives **parallel** to the principal axis. Option It comes out parallel to the principal axis is true for a ray that comes from the focus. Option It is reflected back along its path happens at a mirror, not in a lens.
""", "Book 2, page 309")

idea("easy", L, "What is the **principal focus** of a converging lens?",
     "The point where rays parallel to the principal axis meet after the lens", ["The point in the middle of the lens", "The point where the object must be placed", "The centre of the sphere that forms one face"], "B", r"""
Rays that are parallel and close to the principal axis are bent so that they all **meet at the principal focus**.

Option The point in the middle of the lens is the optical centre. Option The point where the object must be placed is wrong because an object can be placed anywhere. Option The centre of the sphere that forms one face is the centre of curvature.
""", "Book 2, page 309")

idea("easy", L, "An object is placed at a distance of **twice** the focal length from a converging lens. What is the image like?",
     "Real, inverted and the same size", ["Real, inverted and larger", "Virtual, upright and larger", "Real, inverted and smaller"], "C", r"""
At $2F$, the image is at $2F$ on the other side. The two distances are equal, so the image has the **same size** as the object.

Option Real, inverted and larger happens when the object is between $F$ and $2F$. Option Virtual, upright and larger happens when the object is nearer than $F$. Option Real, inverted and smaller happens when the object is beyond $2F$.
""", "Book 2, page 311")

calc("easy", L, "A lens gives a magnification of 3. The object is 4 cm high. How high is the image?",
     "12 cm", ["1.3 cm", "7 cm", "3 cm"], "D", r"""
$M = \dfrac{\text{image height}}{\text{object height}}$

$\text{Image height} = 3 \times 4 = 12\text{ cm}$

Option 1.3 cm divides 4 by 3. Option 7 cm adds the numbers. Option 3 cm has the number for the magnification.
""", Q(12, "cm"), [Q(F(4, 3), "cm"), Q(7, "cm"), Q(3, "cm")], rounded=True)

# ======================= MEDIUM =======================
calc("medium", L, "A lens of focal length 10 cm throws the image of a flower on a screen. The flower stands 30 cm in front of the lens. Where must the screen be?",
     "15 cm", ["7.5 cm", "20 cm", "40 cm"], "A", r"""
$\dfrac{1}{v} = \dfrac{1}{f} - \dfrac{1}{u} = \dfrac{1}{10} - \dfrac{1}{30} = \dfrac{2}{30}$

$v = 15\text{ cm}$, so the screen must be 15 cm behind the lens.

Option 7.5 cm adds $\dfrac{1}{10}$ and $\dfrac{1}{30}$ instead of subtracting. Option 20 cm subtracts 10 from 30. Option 40 cm adds 10 and 30.
""", Q(image(30, 10), "cm"), [Q(7.5, "cm"), Q(20, "cm"), Q(40, "cm")])

calc("medium", L, "A stamp is held 10 cm from a converging lens of focal length 15 cm. How far from the lens is the **virtual** image?",
     "30 cm", ["6 cm", "5 cm", "25 cm"], "B", r"""
$\dfrac{1}{v} = \dfrac{1}{15} - \dfrac{1}{10} = -\dfrac{1}{30}$

$v = -30\text{ cm}$. The minus sign shows that the image is virtual, 30 cm from the lens on the same side as the stamp.

Option 6 cm adds $\dfrac{1}{15}$ and $\dfrac{1}{10}$. Option 5 cm subtracts 10 from 15. Option 25 cm adds 10 and 15.
""", Q(-image(10, 15), "cm"), [Q(6, "cm"), Q(5, "cm"), Q(25, "cm")])

idea("medium", L, "Where must a small bulb be placed, in front of a converging lens, to give a **parallel** beam of light?",
     "At the principal focus", ["At the optical centre", "At twice the focal length", "As far away as possible"], "C", r"""
The paths of light are reversible. Parallel rays meet at the focus, so rays that **start at the focus** come out parallel.

Option At the optical centre leaves no distance for the lens to bend the rays. Option At twice the focal length makes the rays meet at $2F$ on the other side. Option As far away as possible makes the rays meet near the focus on the other side.
""", "Book 2, page 310")

calc("medium", L, "A slide with a picture 2 cm high is put 12 cm in front of a projection lens. The screen is 36 cm behind the lens and shows a sharp picture. How high is the picture on the screen?",
     "6.0 cm", ["0.7 cm", "26.0 cm", "18.0 cm"], "D", r"""
$M = \dfrac{v}{u} = \dfrac{36}{12} = 3$

$\text{Height on the screen} = 3 \times 2 = 6.0\text{ cm}$

Option 0.7 cm turns the magnification upside down. Option 26.0 cm adds the difference of the distances, 24 cm, to the height. Option 18.0 cm divides 36 by 2.
""", Q(6, "cm"), [Q(F(2, 3), "cm"), Q(26, "cm"), Q(18, "cm")], rounded=True)

calc("medium", L, "A **diverging** lens has a focal length of 12 cm. A person looks through it at a pin 24 cm away on the other side. At what distance from the lens does the virtual image of the pin appear?",
     "8 cm", ["24 cm", "12 cm", "36 cm"], "A", r"""
For a diverging lens, $f = -12\text{ cm}$:

$\dfrac{1}{v} = -\dfrac{1}{12} - \dfrac{1}{24} = -\dfrac{3}{24}$

$v = -8\text{ cm}$: a virtual image, 8 cm from the lens on the same side as the object.

Option 24 cm takes the focal length as positive, as for a converging lens. Option 12 cm subtracts 12 from 24. Option 36 cm adds 12 and 24.
""", Q(-image(24, -12), "cm"), [Q(24, "cm"), Q(12, "cm"), Q(36, "cm")])

idea("medium", L, "A converging lens forms an image of a candle on a screen. The **top half** of the lens is then covered with card. What happens to the image?",
     "The whole image remains, but it is dimmer", ["The top half of the image disappears", "The bottom half of the image disappears", "The whole image disappears"], "B", r"""
Light from **every point** of the candle passes through every part of the lens. The open half still forms a complete image, with half the light.

Option The top half of the image disappears and Option The bottom half of the image disappears are common mistakes. They would need each part of the lens to form its own part of the image. Option The whole image disappears would need the whole lens to be covered.
""", "follows from the ray diagrams, Book 2, pages 311-312")

calc("medium", L, "A converging lens of power +5 dioptres is put in contact with a diverging lens of power −2 dioptres. What is the focal length of the pair?",
     "33 cm", ["14 cm", "20 cm", "50 cm"], "C", r"""
The powers of thin lenses in contact add:

$P = 5 + (-2) = 3\text{ dioptres}$

$f = \dfrac{1}{3} = 0.33\text{ m} = 33\text{ cm}$

Option 14 cm forgets the minus sign and uses 7 dioptres. Option 20 cm is the focal length of the first lens only. Option 50 cm is the size of the focal length of the second lens only.
""", Q(F(1, 3), "m"), [Q(F(1, 7), "m"), Q(20, "cm"), Q(50, "cm")], rounded=True)

idea("medium", L, "Print seen through a lens looks **upright and smaller**, however far the lens is from the page. What is the lens?",
     "A diverging lens", ["A converging lens with a short focal length", "A converging lens with a long focal length", "A flat sheet of glass"], "D", r"""
Only a **diverging** lens gives an upright, smaller image at every distance.

Option A converging lens with a short focal length and Option A converging lens with a long focal length both make the print look **larger** when they are near the page, and inverted when they are far from it. Option A flat sheet of glass does not change the size of the print.
""", "Book 2, page 317")

idea("medium", L, "Where must an object be placed so that a converging lens gives a **real, magnified** image?",
     "Between the focus and twice the focal length", ["Beyond twice the focal length", "At twice the focal length", "Between the lens and the focus"], "A", r"""
Between $F$ and $2F$, the image is real, inverted and **magnified**, and it lies beyond $2F$ on the other side. A slide projector uses this.

Option Beyond twice the focal length gives a real image that is **smaller**. Option At twice the focal length gives a real image of the same size. Option Between the lens and the focus gives a magnified image, but it is **virtual**.
""", "Book 2, page 311")

calc("medium", L, "A lens forms a real image that is the **same size** as the object. The object and the image are 60 cm apart. What is the focal length of the lens?",
     "15 cm", ["30 cm", "60 cm", "20 cm"], "B", r"""
The image has the same size, so $u = v = 30\text{ cm}$. This is twice the focal length:

$f = \dfrac{30}{2} = 15\text{ cm}$

Option 30 cm is the distance of the object from the lens. Option 60 cm is the distance between the object and the image. Option 20 cm divides 60 by 3.
""", Q(1 / (F(1, 30) + F(1, 30)), "cm"), [Q(30, "cm"), Q(60, "cm"), Q(20, "cm")])

idea("medium", L, "A lamp is moved from far away towards the **focus** of a converging lens. What happens to the real image?",
     "It moves away from the lens and becomes larger", ["It moves towards the lens and becomes smaller", "It moves away from the lens and becomes smaller", "It stays at the focus and becomes larger"], "C", r"""
A very distant lamp has its image at the focus. As the lamp comes nearer, the image moves **away** from the lens and **grows**. When the lamp reaches the focus, the image is at infinity.

Option It moves towards the lens and becomes smaller happens when the lamp moves **away** from the lens. Option It moves away from the lens and becomes smaller is wrong because an image farther from the lens is larger here. Option It stays at the focus and becomes larger is true only while the lamp is very far away.
""", "Book 2, page 311")

# ======================= HARD =======================
calc("hard", L, "A postage stamp is to be shown on a screen at 4 times its real size, with a lens of focal length 12 cm. How far from the lens must the stamp be placed?",
     "15 cm", ["9 cm", "60 cm", "48 cm"], "D", r"""
An image on a screen is real, so $v = +4u$:

$\dfrac{1}{12} = \dfrac{1}{u} + \dfrac{1}{4u} = \dfrac{5}{4u}$

$4u = 60$, so $u = 15\text{ cm}$

Option 9 cm is the answer for a **virtual** image 4 times as large. Option 60 cm is the distance of the image. Option 48 cm multiplies the focal length by 4.
""", Q(12 * F(5, 4), "cm"), [Q(12 * F(3, 4), "cm"), Q(60, "cm"), Q(48, "cm")])

calc("hard", L, "A magnifying glass held 8 cm above a map gives an **upright** image 3 times as large as the map. What is the focal length of the lens?",
     "12 cm", ["6 cm", "24 cm", "32 cm"], "A", r"""
An upright image is virtual, so $v = -3 \times 8 = -24\text{ cm}$:

$\dfrac{1}{f} = \dfrac{1}{8} - \dfrac{1}{24} = \dfrac{2}{24}$

$f = 12\text{ cm}$

Option 6 cm takes the image as real, with $v = +24\text{ cm}$. Option 24 cm is the distance of the image. Option 32 cm adds 8 and 24.
""", Q(1 / (F(1, 8) - F(1, 24)), "cm"), [Q(6, "cm"), Q(24, "cm"), Q(32, "cm")])

calc("hard", L, "A lamp and a screen are 90 cm apart. A lens between them gives an image on the screen that is **twice** as large as the lamp. What is the focal length of the lens?",
     "20.0 cm", ["30.0 cm", "60.0 cm", "22.5 cm"], "B", r"""
1. $v = 2u$ and $u + v = 90$, so $3u = 90$: $u = 30\text{ cm}$ and $v = 60\text{ cm}$
2. $\dfrac{1}{f} = \dfrac{1}{30} + \dfrac{1}{60} = \dfrac{3}{60}$, so $f = 20.0\text{ cm}$

Option 30.0 cm is the distance from the lamp to the lens. Option 60.0 cm is the distance from the lens to the screen. Option 22.5 cm is a quarter of 90 cm, which is right only when the image has the **same** size.
""", Q(1 / (F(1, 30) + F(1, 60)), "cm"), [Q(30, "cm"), Q(60, "cm"), Q(22.5, "cm")])

calc("hard", L, "A candle is 15 cm from a converging lens of focal length 10 cm, and its image is sharp on a screen. The candle is moved to 20 cm from the lens. How far must the **screen** be moved to get a sharp image again?",
     "10 cm", ["5 cm", "20 cm", "30 cm"], "C", r"""
1. First: $\dfrac{1}{v} = \dfrac{1}{10} - \dfrac{1}{15} = \dfrac{1}{30}$, so $v = 30\text{ cm}$
2. Then: $\dfrac{1}{v} = \dfrac{1}{10} - \dfrac{1}{20} = \dfrac{1}{20}$, so $v = 20\text{ cm}$
3. The screen moves $30 - 20 = 10\text{ cm}$ towards the lens.

Option 5 cm moves the screen as far as the candle. Option 20 cm is the new distance of the screen from the lens. Option 30 cm is the first distance of the screen from the lens.
""", Q(image(15, 10) - image(20, 10), "cm"), [Q(5, "cm"), Q(20, "cm"), Q(30, "cm")])

calc("hard", L, "A converging lens of focal length 20 cm and a diverging lens are put in contact. Together they act as a converging lens of focal length 50 cm. What is the size of the focal length of the **diverging** lens?",
     "33 cm", ["30 cm", "14 cm", "70 cm"], "D", r"""
$\dfrac{1}{50} = \dfrac{1}{20} + \dfrac{1}{f}$

$\dfrac{1}{f} = \dfrac{1}{50} - \dfrac{1}{20} = -\dfrac{3}{100}$

$f = -33\text{ cm}$, so its size is 33 cm.

Option 30 cm subtracts the focal lengths, but it is the **powers** that add. Option 14 cm adds $\dfrac{1}{50}$ and $\dfrac{1}{20}$. Option 70 cm adds the focal lengths.
""", Q(F(100, 3), "cm"), [Q(30, "cm"), Q(F(100, 7), "cm"), Q(70, "cm")], rounded=True)

calc("hard", L, "The table shows the distance of an object from a lens, $u$, and the distance of its real image, $v$.\n\n| $u$ (cm) | 15 | 20 | 30 |\n|---|---|---|---|\n| $v$ (cm) | 30 | 20 | 15 |\n\nWhat is $v$ when $u = 60\\text{ cm}$?",
     "12.0 cm", ["7.5 cm", "10.0 cm", "8.6 cm"], "A", r"""
1. From $u = v = 20\text{ cm}$: $\dfrac{1}{f} = \dfrac{1}{20} + \dfrac{1}{20}$, so $f = 10\text{ cm}$. The other columns give the same value.
2. $\dfrac{1}{v} = \dfrac{1}{10} - \dfrac{1}{60} = \dfrac{5}{60}$, so $v = 12.0\text{ cm}$

Option 7.5 cm takes it that $v$ halves when $u$ doubles, but no real image can be nearer than the focus. Option 10.0 cm is the focal length, which is right only for an object very far away. Option 8.6 cm adds $\dfrac{1}{10}$ and $\dfrac{1}{60}$.
""", Q(image(60, 10), "cm"), [Q(7.5, "cm"), Q(10, "cm"), Q(F(60, 7), "cm")], rounded=True)

calc("hard", L, "A diverging lens of focal length 30 cm gives an image that is **half** as high as the object. How far is the object from the lens?",
     "30 cm", ["15 cm", "60 cm", "90 cm"], "B", r"""
The image is virtual, so $v = -\dfrac{u}{2}$, and $f = -30\text{ cm}$:

$-\dfrac{1}{30} = \dfrac{1}{u} - \dfrac{2}{u} = -\dfrac{1}{u}$

$u = 30\text{ cm}$

Option 15 cm is the distance of the **image**. Option 60 cm doubles the focal length. Option 90 cm is the answer for a converging lens with a real image of half the height.
""", Q(30, "cm"), [Q(15, "cm"), Q(60, "cm"), Q(30 * (1 + F(2)), "cm")])

paper.write(sys.argv[1])
