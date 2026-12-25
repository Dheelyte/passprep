r"""SS2 Refraction and prisms questions (New School Physics, Book 2, Chapter 13, sections 13.1-13.5, pages 294-309).

Original questions that follow the chapter. None copy the book's examples or exercises.

Checks: see physics.py.
Usage: python3 ss2-refraction-and-prisms.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from physics import Paper, Q  # also puts mcq.py on the path
from mcq import Ratio

paper = Paper("Light")
calc, idea = paper.calc, paper.idea
R, T, D = "Refraction at plane surfaces", "Total internal reflection and fibre optics", "Dispersion and colour"
deg, rad = math.degrees, math.radians
asin = lambda x: deg(math.asin(x))

# ======================= EASY =======================
idea("easy", R, "A ray of light passes from air into glass at an angle to the surface. What happens to it?",
     "It bends towards the normal", ["It bends away from the normal", "It goes straight on", "It is totally reflected"], "A", r"""
Glass is optically **denser** than air, so light slows down in it and bends **towards** the normal.

Option It bends away from the normal happens when light passes from glass into **air**. Option It goes straight on happens only when the ray enters along the normal. Option It is totally reflected can happen only when light goes from a denser medium to a less dense one.
""", "Book 2, pages 294-295")

calc("easy", R, r"The refractive index of a type of glass is 1.5. What is the speed of light in it? (Speed of light in air $= 3.0 \times 10^8\text{ m/s}$)",
     r"$2.0 \times 10^8\text{ m/s}$", [r"$4.5 \times 10^8\text{ m/s}$", r"$3.0 \times 10^8\text{ m/s}$", r"$1.5 \times 10^8\text{ m/s}$"], "B", r"""
$n = \dfrac{\text{speed in air}}{\text{speed in glass}}$

$v = \dfrac{3.0 \times 10^8}{1.5} = 2.0 \times 10^8\text{ m/s}$

Option $4.5 \times 10^8\text{ m/s}$ multiplies by 1.5, but light travels **slower** in glass. Option $3.0 \times 10^8\text{ m/s}$ is the speed in air. Option $1.5 \times 10^8\text{ m/s}$ takes the refractive index as the speed.
""", Q(2e8, "m/s"), [Q(4.5e8, "m/s"), Q(3e8, "m/s"), Q(1.5e8, "m/s")])

idea("easy", R, "What causes light to be **refracted** when it passes from one medium into another?",
     "Its speed changes", ["Its frequency changes", "Its colour changes", "Its energy is lost"], "C", r"""
Light travels at different **speeds** in different media. When it meets the surface at an angle, one side of the beam changes speed first, and the beam turns.

Option Its frequency changes is wrong because the frequency is set by the source. Option Its colour changes is wrong because colour goes with frequency, which does not change. Option Its energy is lost is wrong because a loss of energy would make the light dimmer, not turn it.
""", "Book 2, page 294")

calc("easy", R, "A ray passes from air into a liquid. The sine of the angle of incidence is 0.60 and the sine of the angle of refraction is 0.40. What is the refractive index of the liquid?",
     "1.50", ["0.67", "0.24", "0.20"], "D", r"""
$n = \dfrac{\sin i}{\sin r} = \dfrac{0.60}{0.40} = 1.50$

Option 0.67 turns the fraction upside down. Option 0.24 multiplies the sines. Option 0.20 subtracts them.
""", F(3, 2), [F(2, 3), F(24, 100), F(1, 5)], rounded=True)

idea("easy", T, "What is the **critical angle** of a medium in air?",
     "The angle of incidence in the medium that gives an angle of refraction of 90° in air", ["The angle of incidence in air that gives an angle of refraction of 90°", "The largest angle at which light can enter the medium", "The angle of refraction when the angle of incidence is 45°"], "A", r"""
Light must be travelling **inside** the denser medium. At the critical angle, the refracted ray just grazes the surface, at $90^\circ$ to the normal.

Option The angle of incidence in air that gives an angle of refraction of 90° is not possible, because light entering a denser medium bends **towards** the normal. Option The largest angle at which light can enter the medium is wrong because light can enter at any angle up to $90^\circ$. Option The angle of refraction when the angle of incidence is 45° has nothing to do with the critical angle.
""", "Book 2, page 299")

idea("easy", T, "How does light stay inside a curved **optical fibre** from one end to the other?",
     "By total internal reflection at the walls", ["By diffraction at the walls", "By dispersion in the glass", "By absorption in the glass"], "B", r"""
The light meets the wall of the fibre at more than the critical angle. It is **totally reflected** again and again until it reaches the other end.

Option By diffraction at the walls would spread the light out. Option By dispersion in the glass would only separate its colours. Option By absorption in the glass would make the light disappear.
""", "applies total internal reflection, Book 2, page 299")

idea("easy", D, "White light passes through a glass prism. Which colour is turned (deviated) the **most**?",
     "Violet", ["Red", "Yellow", "Green"], "C", r"""
**Violet** light slows down the most in glass, so it is deviated the most.

Option Red slows down the least, so it is deviated the **least**. Option Yellow and Option Green are between the two ends of the spectrum.
""", "Book 2, page 306")

idea("easy", D, "**Red** light and **green** light of equal brightness shine on the same part of a white screen. What colour is seen there?",
     "Yellow", ["Magenta", "Cyan", "White"], "D", r"""
Red + green = **yellow**. This is the mixing of coloured **lights**.

Option Magenta is red + blue. Option Cyan is blue + green. Option White needs all three primary colours: red + green + blue.
""", "Book 2, page 308")

# ======================= MEDIUM =======================
calc("medium", R, r"A coin lies at the bottom of a cup that contains 12 cm of water. How deep does it **appear** to be when seen from directly above? (Refractive index of water $= \dfrac{4}{3}$)",
     "9 cm", ["16 cm", "3 cm", "8 cm"], "A", r"""
$\text{Apparent depth} = \dfrac{\text{real depth}}{n} = 12 \times \dfrac{3}{4} = 9\text{ cm}$

Option 16 cm multiplies by $\dfrac{4}{3}$, but the coin looks **nearer**. Option 3 cm is the distance through which the coin seems to be raised. Option 8 cm uses a refractive index of 1.5, which is for glass.
""", Q(9, "cm"), [Q(16, "cm"), Q(3, "cm"), Q(8, "cm")])

calc("medium", T, r"The refractive index of a plastic is 1.6. What is its critical angle in air? ($\sin 38.7^\circ = 0.625$)",
     r"$38.7^\circ$", [r"$51.3^\circ$", r"$62.5^\circ$", r"$32.0^\circ$"], "B", r"""
$\sin C = \dfrac{1}{n} = \dfrac{1}{1.6} = 0.625$

$C = 38.7^\circ$

Option $51.3^\circ$ uses the cosine, and is $90^\circ - 38.7^\circ$. Option $62.5^\circ$ reads the sine, 0.625, as an angle. Option $32.0^\circ$ uses the tangent.
""", asin(1 / 1.6), [90 - asin(1 / 1.6), 62.5, deg(math.atan(1 / 1.6))], rounded=True)

idea("medium", T, "In which case can **total internal reflection** take place?",
     "Light in glass meets air at an angle greater than the critical angle", ["Light in air meets glass at an angle greater than the critical angle", "Light in glass meets air at an angle smaller than the critical angle", "Light in glass meets air along the normal"], "C", r"""
Two things are needed:

1. The light goes from a **denser** to a less dense medium.
2. The angle of incidence is **greater** than the critical angle.

Option Light in air meets glass at an angle greater than the critical angle fails the first condition. Option Light in glass meets air at an angle smaller than the critical angle fails the second. Option Light in glass meets air along the normal has an angle of incidence of $0^\circ$, so most of the light goes straight out.
""", "Book 2, pages 299-300")

idea("medium", R, "A ray of light passes at an angle through a glass block with **parallel** sides. How does the ray that comes out compare with the ray that went in?",
     "It is parallel to it but moved to one side", ["It is at right angles to it", "It is on exactly the same line", "It is split into a wide spectrum"], "D", r"""
The ray bends towards the normal on entering, and away from the normal by the **same amount** on leaving. So its direction is unchanged, but it is displaced to one side.

Option It is at right angles to it is wrong because the two bends cancel each other. Option It is on exactly the same line is true only for a ray that enters along the normal. Option It is split into a wide spectrum describes a triangular **prism**, whose sides are not parallel.
""", "Book 2, page 301")

idea("medium", D, "A cloth looks **yellow** in white light. It is taken into a dark room and lit with pure **red** light. What colour does it look?",
     "Red", ["Yellow", "Black", "Green"], "A", r"""
A cloth that looks yellow in white light reflects red and green light. When only red light falls on it, it reflects the **red**.

Option Yellow is wrong because there is no green light to add to the red. Option Black would be right for a cloth that reflects no red, such as a blue one. Option Green is wrong because no green light falls on the cloth.
""", "applies Book 2, page 308")

calc("medium", R, r"Light passes from air into glass of refractive index 1.5 at an angle of incidence of $30^\circ$. What is the angle of refraction? ($\sin 19.5^\circ = 0.333$, $\sin 48.6^\circ = 0.75$)",
     r"$19.5^\circ$", [r"$48.6^\circ$", r"$20.0^\circ$", r"$45.0^\circ$"], "B", r"""
$\sin r = \dfrac{\sin i}{n} = \dfrac{0.5}{1.5} = 0.333$, so $r = 19.5^\circ$

Option $48.6^\circ$ multiplies by 1.5. This is for light going from glass into **air**. Option $20.0^\circ$ divides the angle itself by 1.5. The law is about the **sines**. Option $45.0^\circ$ multiplies the angle by 1.5.
""", asin(.5 / 1.5), [asin(.75), 20.0, 45.0], rounded=True)

idea("medium", D, "White light is split into colours by a prism. A second, identical prism is placed **upside down** beside the first. What comes out of it?",
     "White light", ["A spectrum twice as wide", "Red light only", "No light"], "C", r"""
The second prism bends the colours back by the same amounts in the opposite direction. They join again and give **white light**. This shows that the colours were in the white light already.

Option A spectrum twice as wide happens when the second prism is the **same way up** as the first. Option Red light only would need something to remove the other colours. Option No light would need all the light to be absorbed.
""", "Book 2, page 306")

calc("medium", R, "Light of wavelength 600 nm in air enters glass of refractive index 1.5. What is its wavelength in the glass?",
     "400 nm", ["900 nm", "600 nm", "200 nm"], "D", r"""
The frequency does not change, so the wavelength falls in the same ratio as the speed:

$\lambda = \dfrac{600}{1.5} = 400\text{ nm}$

Option 900 nm multiplies by 1.5. Option 600 nm takes the wavelength as unchanged. It is the **frequency** that does not change. Option 200 nm is the amount by which the wavelength falls.
""", Q(400, "nm"), [Q(900, "nm"), Q(600, "nm"), Q(200, "nm")])

calc("medium", R, r"The angle of a glass prism is $60^\circ$ and its angle of minimum deviation is $40^\circ$. What is the refractive index of the glass? ($\sin 30^\circ = 0.50$, $\sin 40^\circ = 0.643$, $\sin 50^\circ = 0.766$)",
     "1.53", ["1.29", "1.67", "0.65"], "A", r"""
$n = \dfrac{\sin\frac{1}{2}(A + D)}{\sin\frac{1}{2}A} = \dfrac{\sin 50^\circ}{\sin 30^\circ} = \dfrac{0.766}{0.50} = 1.53$

Option 1.29 uses $\sin 40^\circ$ on top. Option 1.67 divides the angles, $\dfrac{100}{60}$, instead of their sines. Option 0.65 turns the fraction upside down.
""", math.sin(rad(50)) / .5, [math.sin(rad(40)) / .5, F(100, 60), .5 / math.sin(rad(50))], rounded=True)

idea("medium", T, "Why are right-angled **prisms** used in good periscopes instead of plane mirrors?",
     "They reflect all the light and give one clear image", ["They split the light into colours", "They make the image larger", "They work without any light"], "B", r"""
The light meets the long face of the prism at $45^\circ$, which is more than the critical angle of glass, about $42^\circ$. It is **totally** reflected, at one surface only, so there is one bright image.

Option They split the light into colours is wrong because the rays enter and leave along the normal here. Option They make the image larger is wrong because flat surfaces do not magnify. Option They work without any light is not possible.
""", "Book 2, page 303")

idea("medium", D, "Why does a prism separate white light into colours?",
     "Each colour travels at a different speed in glass", ["Each colour travels at a different speed in a vacuum", "The prism adds colours to the light", "The prism absorbs all colours but one"], "C", r"""
In glass, red light travels fastest and violet light slowest. So each colour is refracted through a **different angle**.

Option Each colour travels at a different speed in a vacuum is wrong because all colours have the **same** speed there. Option The prism adds colours to the light is wrong because the colours can be joined again to give white light. Option The prism absorbs all colours but one describes a colour **filter**.
""", "Book 2, page 306")

# ======================= HARD =======================
calc("hard", T, r"A small lamp is 3 m below the surface of a still pool. Light comes out of the water only through a circle on the surface. What is the radius of this circle? (Refractive index of water $= \dfrac{4}{3}$, $\tan 48.6^\circ = 1.134$)",
     "3.40 m", ["2.25 m", "2.65 m", "4.00 m"], "D", r"""
Light at the edge of the circle meets the surface at the critical angle:

1. $\sin C = \dfrac{3}{4}$, so $C = 48.6^\circ$
2. $\tan C = \dfrac{\text{radius}}{\text{depth}}$, so the radius is $3 \times 1.134 = 3.40\text{ m}$

Outside the circle, the light is totally reflected.

Option 2.25 m uses $\sin C$ instead of $\tan C$. Option 2.65 m divides by $\tan C$. Option 4.00 m multiplies the depth by $\dfrac{4}{3}$.
""", Q(3 * math.tan(math.asin(.75)), "m"), [Q(2.25, "m"), Q(3 / math.tan(math.asin(.75)), "m"), Q(4, "m")], rounded=True)

calc("hard", R, r"A stone on the bed of a clear stream seems, from directly above, to be 0.5 m **higher** than it really is. How deep is the stream? (Refractive index of water $= \dfrac{4}{3}$)",
     "2.0 m", ["1.5 m", "0.7 m", "0.4 m"], "A", r"""
Let the real depth be $d$. The apparent depth is $\dfrac{3}{4}d$, so the stone seems to be raised by $\dfrac{1}{4}d$:

$\dfrac{1}{4}d = 0.5$, so $d = 2.0\text{ m}$

Option 1.5 m is the **apparent** depth. Option 0.7 m multiplies 0.5 m by $\dfrac{4}{3}$, as if 0.5 m were the apparent depth. Option 0.4 m multiplies 0.5 m by $\dfrac{3}{4}$.
""", Q(2, "m"), [Q(1.5, "m"), Q(F(2, 3), "m"), Q(F(3, 8), "m")], rounded=True)

calc("hard", T, "Light travels in glass of refractive index 1.50 and meets **water** of refractive index 1.33. What is the critical angle?\n\n| Angle | $27.5^\\circ$ | $41.8^\\circ$ | $48.8^\\circ$ | $62.5^\\circ$ |\n|---|---|---|---|---|\n| Sine | 0.461 | 0.667 | 0.752 | 0.887 |",
     r"$62.5^\circ$", [r"$41.8^\circ$", r"$48.8^\circ$", r"$27.5^\circ$"], "B", r"""
At the critical angle, the angle of refraction in the water is $90^\circ$:

$1.50 \sin C = 1.33 \sin 90^\circ$

$\sin C = \dfrac{1.33}{1.50} = 0.887$, so $C = 62.5^\circ$

Option $41.8^\circ$ is for glass and **air**. Option $48.8^\circ$ is for water and air. Option $27.5^\circ$ is $90^\circ - 62.5^\circ$.
""", asin(1.33 / 1.5), [asin(1 / 1.5), asin(1 / 1.33), 90 - asin(1.33 / 1.5)], rounded=True)

calc("hard", R, r"The angle of a glass prism is $60^\circ$ and its refractive index is 1.6. What is its angle of **minimum deviation**? ($\sin 53.1^\circ = 0.80$)",
     r"$46.3^\circ$", [r"$53.1^\circ$", r"$23.1^\circ$", r"$36.0^\circ$"], "C", r"""
At minimum deviation the ray passes symmetrically, so $r = \dfrac{60^\circ}{2} = 30^\circ$:

1. $\sin i = 1.6 \times \sin 30^\circ = 0.80$, so $i = 53.1^\circ$
2. $D = 2i - A = 106.3^\circ - 60^\circ = 46.3^\circ$

Option $53.1^\circ$ is the angle of incidence. Option $23.1^\circ$ is the deviation at the **first** face only, $53.1^\circ - 30^\circ$. Option $36.0^\circ$ uses $(n - 1)A$, which is only for thin prisms.
""", 2 * asin(.8) - 60, [asin(.8), asin(.8) - 30, 36.0], rounded=True)

calc("hard", T, r"How long does a light signal take to travel along 3 km of straight glass fibre of refractive index 1.5? (Speed of light in air $= 3.0 \times 10^8\text{ m/s}$)",
     "15 μs", ["10 μs", "6.7 μs", "20 μs"], "D", r"""
1. Speed in the glass: $\dfrac{3.0 \times 10^8}{1.5} = 2.0 \times 10^8\text{ m/s}$
2. Time: $\dfrac{3000}{2.0 \times 10^8} = 1.5 \times 10^{-5}\text{ s} = 15\ \mu\text{s}$

Option 10 μs uses the speed of light in air. Option 6.7 μs multiplies the speed by 1.5 instead of dividing. Option 20 μs is for a refractive index of 2.
""", Q(3000 * 1.5 / 3e8, "s"), [Q(3000 / 3e8, "s"), Q(3000 / 4.5e8, "s"), Q(6000 / 3e8, "s")], rounded=True)

calc("hard", R, r"A ray enters one face of a $30^\circ$ glass prism **along the normal** and comes out of the other face into air. Through what angle is it deviated? (Refractive index of the glass $= 1.5$, $\sin 48.6^\circ = 0.75$)",
     r"$18.6^\circ$", [r"$48.6^\circ$", r"$15.0^\circ$", r"$10.5^\circ$"], "A", r"""
1. The ray is not bent at the first face, because it enters along the normal.
2. It meets the second face at an angle of incidence of $30^\circ$.
3. $\sin e = 1.5 \times \sin 30^\circ = 0.75$, so $e = 48.6^\circ$
4. Deviation: $48.6^\circ - 30^\circ = 18.6^\circ$

Option $48.6^\circ$ is the angle of **emergence**. Option $15.0^\circ$ uses $(n - 1)A$, which is only for thin prisms. Option $10.5^\circ$ divides by 1.5 instead of multiplying, which gives $19.5^\circ$, and subtracts this from $30^\circ$.
""", asin(.75) - 30, [asin(.75), 15.0, 30 - asin(1 / 3)], rounded=True)

idea("hard", D, "White light passes through a pure **green** filter and then through a pure **red** filter. What comes out of the second filter?",
     "No light", ["Yellow light", "White light", "Red light"], "B", r"""
The first filter lets only green light through and absorbs the rest. The red filter then absorbs the green light, so **nothing** is left.

Option Yellow light comes from **adding** red and green light on a screen. Filters take light away. Option White light would need all the colours to pass both filters. Option Red light is wrong because the green filter has already absorbed the red.
""", "applies the absorption of colours, Book 2, page 308")

paper.write(sys.argv[1])
