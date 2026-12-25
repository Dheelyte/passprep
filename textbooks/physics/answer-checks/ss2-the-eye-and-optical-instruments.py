r"""SS2 Eye and optical instruments questions (New School Physics, Book 2, Chapter 14, pages 321-331).

Original questions that follow the chapter. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss2-the-eye-and-optical-instruments.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q  # also puts mcq.py on the path
from mcq import Ratio

paper = Paper("Light")
calc, idea = paper.calc, paper.idea
E = "The eye and optical instruments"

# ======================= EASY =======================
idea("easy", E, "On which part of the eye is the image formed?",
     "The retina", ["The cornea", "The iris", "The pupil"], "A", r"""
The **retina** is the layer of light-sensitive cells at the back of the eye. The image on it is real and inverted, and the brain interprets it the right way up.

Option The cornea is the clear front of the eye, which bends the light as it enters. Option The iris is the coloured part that controls how much light enters. Option The pupil is the opening in the middle of the iris.
""", "Book 2, page 323")

idea("easy", E, "A student walks from a dark room into bright sunshine. What happens to the **pupils** of the student's eyes?",
     "They become smaller", ["They become larger", "They stay the same size", "They become thicker"], "B", r"""
The iris closes in, so the pupil becomes **smaller** and lets in less light. This protects the retina.

Option They become larger happens when a person goes into a **dark** place. Option They stay the same size is wrong because the iris reacts to the brightness. Option They become thicker describes the **lens** when it looks at a near object. The pupil is only an opening.
""", "Book 2, page 323")

idea("easy", E, "Which lens is used to correct **short sight**?",
     "A diverging lens", ["A converging lens", "A flat glass lens", "A cylindrical red lens"], "C", r"""
A short-sighted eye brings the light from far objects to a focus too soon, in front of the retina. A **diverging** lens spreads the light a little first, so the focus moves back to the retina.

Option A converging lens corrects **long** sight. It would make short sight worse. Option A flat glass lens does not change the focus. Option A cylindrical red lens only changes the colour and distorts the view.
""", "Book 2, page 325")

idea("easy", E, "About how far from a normal eye is the **near point**?",
     "25 cm", ["2.5 cm", "100 cm", "Infinity"], "D", r"""
The near point is the nearest position at which an object can be seen clearly. For a normal eye it is about **25 cm** away.

Option 2.5 cm is much too near. Try to read a page that touches your nose. Option 100 cm is the near point of a person with long sight. Option Infinity is the **far** point of a normal eye.
""", "Book 2, page 324")

calc("easy", E, "An astronomical telescope has an objective of focal length 80 cm and an eyepiece of focal length 4 cm. What is its magnifying power in normal adjustment?",
     "20", ["320", "84", "0.05"], "A", r"""
$M = \dfrac{f_o}{f_e} = \dfrac{80}{4} = 20$

Option 320 multiplies the focal lengths. Option 84 adds them, which gives the **length** of the telescope in centimetres. Option 0.05 divides the wrong way round.
""", F(80, 4), [F(320), F(84), F(4, 80)])

idea("easy", E, "Which part of a film camera does the same work as the **retina** of the eye?",
     "The film", ["The lens", "The shutter", "The diaphragm"], "B", r"""
Both the retina and the **film** are sensitive to light, and the image is formed on them.

Option The lens does the work of the eye's own lens. Option The shutter decides how long light enters, and is more like the eyelid. Option The diaphragm controls the size of the opening, like the iris.
""", "Book 2, page 326")

idea("easy", E, "Where must an object be placed when a converging lens is used as a **magnifying glass**?",
     "Between the lens and its focus", ["At twice the focal length", "Beyond twice the focal length", "Exactly at the optical centre"], "C", r"""
An object **nearer than the focus** gives a virtual, upright and magnified image.

Option At twice the focal length gives an inverted image of the same size. Option Beyond twice the focal length gives an inverted, smaller image. Option Exactly at the optical centre leaves no space between the object and the lens.
""", "Book 2, page 326")

idea("easy", E, "What is found at the **blind spot** of the eye?",
     "The place where the optic nerve leaves the eye", ["The place where the image is sharpest", "The muscles that change the shape of the lens", "The coloured ring round the pupil"], "D", r"""
At the blind spot, the **optic nerve** leaves the eye. There are no light-sensitive cells there, so nothing is seen at that point.

Option The place where the image is sharpest is the **yellow spot**. Option The muscles that change the shape of the lens are the ciliary muscles. Option The coloured ring round the pupil is the iris.
""", "Book 2, page 323")

# ======================= MEDIUM =======================
calc("medium", E, "A short-sighted student cannot see clearly beyond 2 m. What is the power of the lens that lets this student see very distant objects?",
     r"$-0.5\text{ dioptres}$", [r"$0.5\text{ dioptres}$", r"$-2\text{ dioptres}$", r"$2\text{ dioptres}$"], "A", r"""
A distant object must seem to be at the far point, so $v = -2\text{ m}$ and $\dfrac{1}{u} = 0$:

$P = \dfrac{1}{f} = \dfrac{1}{v} + 0 = -\dfrac{1}{2} = -0.5\text{ dioptres}$

The minus sign shows a diverging lens.

Option $0.5\text{ dioptres}$ loses the minus sign, which gives a converging lens. Option $-2\text{ dioptres}$ takes the distance as the power. Option $2\text{ dioptres}$ makes both mistakes.
""", Q(F(-1, 2), "dioptres"), [Q(.5, "dioptres"), Q(-2, "dioptres"), Q(2, "dioptres")])

calc("medium", E, "The near point of a long-sighted woman is 100 cm from the eye. What is the focal length of the lens that lets this woman read a book at 25 cm?",
     "33 cm", ["20 cm", "75 cm", "125 cm"], "B", r"""
The book at 25 cm must seem to be at 100 cm, so $u = 25\text{ cm}$ and $v = -100\text{ cm}$:

$\dfrac{1}{f} = \dfrac{1}{25} - \dfrac{1}{100} = \dfrac{3}{100}$

$f = 33\text{ cm}$ (a converging lens)

Option 20 cm takes $v$ as positive and adds the fractions. Option 75 cm subtracts 25 from 100. Option 125 cm adds them.
""", Q(1 / (F(1, 25) - F(1, 100)), "cm"), [Q(20, "cm"), Q(75, "cm"), Q(125, "cm")], rounded=True)

idea("medium", E, "A cinema film is a quick succession of **still** pictures, but we see smooth movement. What explains this?",
     "The eye keeps each picture for a short time after it has gone", ["The eye lens changes its thickness for each picture", "The two eyes see different pictures", "The pupil closes between the pictures"], "C", r"""
This is called **persistence of vision**. Each picture stays in the eye for about a tenth of a second, so one picture runs into the next.

Option The eye lens changes its thickness for each picture describes **accommodation**, which is not needed because the screen stays at one distance. Option The two eyes see different pictures describes **binocular vision**, which helps us to judge depth. Option The pupil closes between the pictures is wrong because the pupil cannot react so fast.
""", "Book 2, page 324")

calc("medium", E, "The focal lengths of the lenses in an astronomical telescope are 90 cm and 5 cm. How far apart are the lenses in **normal adjustment**?",
     "95 cm", ["85 cm", "18 cm", "450 cm"], "D", r"""
In normal adjustment the two focal points are at the same place, so the separation is:

$f_o + f_e = 90 + 5 = 95\text{ cm}$

Option 85 cm subtracts the focal lengths, which is right for a **Galilean** telescope. Option 18 cm has the number for the magnifying power, $\dfrac{90}{5}$. Option 450 cm multiplies them.
""", Q(95, "cm"), [Q(85, "cm"), Q(18, "cm"), Q(450, "cm")])

idea("medium", E, "A camera is focused on a distant hill. How must the **lens** be moved to focus on a flower close to the camera?",
     "Farther from the film", ["Nearer to the film", "Sideways across the film", "It does not need to move"], "A", r"""
When the object comes nearer, its image moves **farther** from the lens. The lens is moved forward so that the image still falls on the film.

Option Nearer to the film is the movement for changing from a near object to a **distant** one. Option Sideways across the film only changes which part of the view is seen. Option It does not need to move is wrong because the focal length of a camera lens is fixed. Only the **eye** can focus by changing its lens.
""", "applies Book 2, pages 321 and 326")

idea("medium", E, "A pupil looks up at a distant clock and then down at a book. How does the **lens** of the eye change?",
     "It becomes thicker, and its focal length gets shorter", ["It becomes thinner, and its focal length gets longer", "It moves forward, away from the retina", "It becomes thinner, and its focal length gets shorter"], "B", r"""
Light from a near object spreads out more, so it must be bent more. The ciliary muscles make the lens **thicker**, which **shortens** its focal length. This is accommodation.

Option It becomes thinner, and its focal length gets longer happens when the eye looks from a near object to a **far** one. Option It moves forward, away from the retina is how a camera focuses, not an eye. Option It becomes thinner, and its focal length gets shorter is wrong because a thinner lens has a **longer** focal length.
""", "Book 2, page 323")

calc("medium", E, "In a compound microscope, the objective magnifies 20 times and the eyepiece magnifies 10 times. What is the total magnification?",
     "200", ["30", "2", "10"], "C", r"""
The eyepiece magnifies the image that the objective has already magnified, so the magnifications **multiply**:

$20 \times 10 = 200$

Option 30 adds the magnifications. Option 2 divides them. Option 10 is the magnification of the eyepiece only.
""", F(200), [F(30), F(2), F(10)])

calc("medium", E, "A man 1.8 m tall stands 9 m from a camera. The film is 5 cm behind the lens. How tall is the image on the film?",
     "1.0 cm", ["0.1 cm", "2.8 cm", "9.0 cm"], "D", r"""
$\dfrac{\text{image height}}{\text{object height}} = \dfrac{v}{u}$

$\text{Image height} = 180 \times \dfrac{5}{900} = 1.0\text{ cm}$

Option 0.1 cm makes a mistake in changing metres to centimetres. Option 2.8 cm divides 5 by 1.8. Option 9.0 cm multiplies 5 by 1.8 and forgets the distance of 9 m.
""", Q(1, "cm"), [Q(.1, "cm"), Q(F(50, 18), "cm"), Q(9, "cm")], rounded=True)

idea("medium", E, "Why is a **Galilean** telescope better than a simple astronomical telescope for watching a football match?",
     "Its final image is upright", ["Its final image is real", "It has no eyepiece", "It can be used only for stars"], "A", r"""
The eyepiece of a Galilean telescope is a diverging lens, and the final image is **upright**. An astronomical telescope would show the players upside down.

Option Its final image is real is wrong because the final image is virtual in both telescopes. Option It has no eyepiece is wrong because it has a diverging lens as its eyepiece. Option It can be used only for stars is wrong. It is the astronomical telescope whose inverted image matters only when we look at things on the Earth.
""", "Book 2, page 328")

idea("medium", E, "What is the work of the **condenser** in a slide projector?",
     "To collect the light and spread it evenly over the slide", ["To focus the image on the screen", "To turn the slide the right way up", "To cool the lamp with water"], "B", r"""
The condenser is a pair of lenses between the lamp and the slide. It gathers the light and lights up **every part of the slide** strongly and evenly.

Option To focus the image on the screen is the work of the **projection lens**. Option To turn the slide the right way up is done by putting the slide in upside down. Option To cool the lamp with water mixes it up with the condenser in a chemistry laboratory.
""", "Book 2, page 322")

idea("medium", E, "What is a common cause of **short sight**?",
     "The eyeball is too long, so the image forms in front of the retina", ["The eyeball is too short, so the image forms behind the retina", "The lens is too weak, so the image forms behind the retina", "The retina has stopped sending signals to the brain"], "C", r"""
In short sight the eyeball is **too long** (or the lens is too strong). Light from a distant object meets **before** it reaches the retina.

Option The eyeball is too short, so the image forms behind the retina and Option The lens is too weak, so the image forms behind the retina are both causes of **long** sight. Option The retina has stopped sending signals to the brain would cause blindness, not short sight.
""", "Book 2, page 325")

# ======================= HARD =======================
calc("hard", E, "A short-sighted boy has a far point of 80 cm and a near point of 20 cm. He wears glasses of focal length −80 cm for distant objects. How far away is the **nearest** object that he can see clearly with the glasses on?",
     "27 cm", ["16 cm", "20 cm", "60 cm"], "D", r"""
The image of the nearest object must be at the near point, so $v = -20\text{ cm}$:

$\dfrac{1}{u} = \dfrac{1}{f} - \dfrac{1}{v} = -\dfrac{1}{80} + \dfrac{1}{20} = \dfrac{3}{80}$

$u = 27\text{ cm}$

Option 16 cm uses a focal length of $+80\text{ cm}$, a converging lens. Option 20 cm is the nearest distance **without** the glasses. Option 60 cm subtracts 20 from 80.
""", Q(1 / (F(-1, 80) + F(1, 20)), "cm"), [Q(16, "cm"), Q(20, "cm"), Q(60, "cm")], rounded=True)

calc("hard", E, "A projector lens of focal length 20 cm gives a sharp picture on a wall 4.2 m from the lens. How wide is the picture of a slide that is 3 cm wide?",
     "60 cm", ["63 cm", "140 cm", "84 cm"], "A", r"""
1. $\dfrac{1}{u} = \dfrac{1}{20} - \dfrac{1}{420} = \dfrac{20}{420}$, so $u = 21\text{ cm}$
2. $M = \dfrac{v}{u} = \dfrac{420}{21} = 20$
3. Width: $20 \times 3 = 60\text{ cm}$

Option 63 cm uses $\dfrac{v}{f} = 21$ as the magnification, but the slide is not exactly at the focus. Option 140 cm divides 420 by 3. Option 84 cm multiplies 4.2 by 20.
""", Q(3 * 420 * (F(1, 20) - F(1, 420)), "cm"), [Q(63, "cm"), Q(140, "cm"), Q(84, "cm")])

calc("hard", E, "A magnifying glass of focal length 10 cm is held close to the eye. The virtual image is formed 25 cm from the lens. What is the magnification?",
     "3.5", ["2.5", "1.5", "0.4"], "B", r"""
1. $v = -25\text{ cm}$: $\dfrac{1}{u} = \dfrac{1}{10} + \dfrac{1}{25} = \dfrac{7}{50}$, so $u = \dfrac{50}{7}\text{ cm}$
2. $M = \dfrac{25}{50/7} = \dfrac{25 \times 7}{50} = 3.5$

Option 2.5 is $\dfrac{25}{10}$, which is right only when the final image is at infinity. Option 1.5 takes the image as real, with $v = +25\text{ cm}$. Option 0.4 divides 10 by 25.
""", 25 * (F(1, 10) + F(1, 25)), [F(5, 2), F(3, 2), F(2, 5)])

calc("hard", E, "The two lenses of an astronomical telescope are 105 cm apart in normal adjustment, and its magnifying power is 20. What is the focal length of the **objective**?",
     "100 cm", ["5 cm", "85 cm", "125 cm"], "C", r"""
1. $\dfrac{f_o}{f_e} = 20$, so $f_o = 20f_e$
2. $f_o + f_e = 105$, so $21f_e = 105$ and $f_e = 5\text{ cm}$
3. $f_o = 20 \times 5 = 100\text{ cm}$

Option 5 cm is the focal length of the **eyepiece**. Option 85 cm subtracts 20 from 105. Option 125 cm adds 20 to 105.
""", Q(20 * F(105, 21), "cm"), [Q(5, "cm"), Q(85, "cm"), Q(125, "cm")])

calc("hard", E, "A camera has a lens of focal length 5.0 cm and is focused on a very distant object. How far must the lens be moved to focus on an object 55 cm from it?",
     "0.5 cm", ["5.5 cm", "4.6 cm", "5.0 cm"], "D", r"""
1. For a very distant object, the film is at the focus: $v = 5.0\text{ cm}$
2. For the near object: $\dfrac{1}{v} = \dfrac{1}{5} - \dfrac{1}{55} = \dfrac{10}{55}$, so $v = 5.5\text{ cm}$
3. The lens moves $5.5 - 5.0 = 0.5\text{ cm}$ away from the film.

Option 5.5 cm is the new distance from the lens to the film, not the movement. Option 4.6 cm adds $\dfrac{1}{5}$ and $\dfrac{1}{55}$. Option 5.0 cm is the focal length.
""", Q(1 / (F(1, 5) - F(1, 55)) - 5, "cm"), [Q(5.5, "cm"), Q(F(55, 12), "cm"), Q(5, "cm")], rounded=True)

calc("hard", E, "In a compound microscope, a tiny object is 2.5 cm from the objective, whose focal length is 2 cm. The eyepiece has a focal length of 5 cm and gives the final virtual image 25 cm from itself. What is the total magnification?",
     "24", ["20", "10", "30"], "A", r"""
1. Objective: $\dfrac{1}{v} = \dfrac{1}{2} - \dfrac{1}{2.5} = \dfrac{1}{10}$, so $v = 10\text{ cm}$ and $M_1 = \dfrac{10}{2.5} = 4$
2. Eyepiece: $\dfrac{1}{u} = \dfrac{1}{5} + \dfrac{1}{25} = \dfrac{6}{25}$, so $M_2 = 25 \times \dfrac{6}{25} = 6$
3. Total: $4 \times 6 = 24$

Option 20 uses $\dfrac{25}{5} = 5$ for the eyepiece. Option 10 adds 4 and 6 instead of multiplying. Option 30 uses $\dfrac{v}{f} = \dfrac{10}{2} = 5$ for the objective.
""", F(4) * F(6), [F(20), F(10), F(30)])

idea("hard", E, "A long-sighted man reads a book with his glasses on. He then looks up at a **distant** tree without taking them off, and it is blurred. Why?",
     "The light is brought to a focus in front of his retina", ["The light is brought to a focus behind his retina", "The glasses do not let light from the tree through", "His pupils become too large"], "B", r"""
Reading glasses for long sight are **converging** lenses. Light from a distant tree is already nearly parallel. The extra converging makes it meet **too soon**, in front of the retina, as in short sight.

Option The light is brought to a focus behind his retina is the fault when he reads **without** glasses. Option The glasses do not let light from the tree through is wrong because clear lenses let all the light through. Option His pupils become too large is wrong because the size of the pupil depends on the brightness.
""", "applies Book 2, pages 324-325")

paper.write(sys.argv[1])
