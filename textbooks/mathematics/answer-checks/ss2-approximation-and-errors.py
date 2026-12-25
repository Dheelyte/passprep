r"""SS2 Approximation and errors questions (New General Mathematics SS2, Chapter 4).

Original questions that follow the chapter: rounding to decimal places and significant figures,
rough estimates, the range of a rounded measurement, percentage error, and degree of accuracy.
None copy the book's examples or exercises.

Checks: see mcq.py. Rounding is done with exact decimals, halves up.
Usage: python3 ss2-approximation-and-errors.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from decimal import Decimal as D, ROUND_HALF_UP
from fractions import Fraction as F
from mcq import Paper

paper = Paper("Mathematics", "Number and Numeration")
def q(diff, *rest, **kw): paper.q(diff, "Fractions, decimals and approximations", *rest, **kw)

def near(x, unit):
    """x rounded to the nearest unit, such as near("47.386", "0.01")."""
    return F((D(x) / D(unit)).quantize(D(1), ROUND_HALF_UP) * D(unit))

def sf(x, n):
    """x rounded to n significant figures."""
    return near(x, str(D(1).scaleb(D(x).adjusted() - n + 1)))

def rng(x, unit, name):
    """The range of a measurement given to the nearest unit, as an option."""
    return f"${float(F(x) - F(unit) / 2):g}$ {name} to ${float(F(x) + F(unit) / 2):g}$ {name}"

# ======================= EASY =======================
q("easy", "Round $47.386$ to $2$ decimal places.",
  "$47.39$", ["$47.38$", "$47.4$", "$47$"], "A", r"""
Look at the third decimal place. It is $6$, so round up:

$47.386 = 47.39$ to $2$ decimal places

Option $47.38$ cuts off the $6$ without rounding up. Option $47.4$ is to $1$ decimal place. Option $47$ is to $2$ **significant figures**.
""", near("47.386", "0.01"), [F("47.38"), near("47.386", "0.1"), sf("47.386", 2)])

q("easy", "Round $0.04073$ to $2$ significant figures.",
  "$0.041$", ["$0.04$", "$0.0407$", "$41$"], "B", r"""
The first significant figure is the first digit that is not zero, which is $4$. The second is $0$.

The next digit is $7$, so round up: $0.041$

Option $0.04$ is to $2$ **decimal places**. Option $0.0407$ is to $3$ significant figures. Option $41$ leaves out the zero that keeps the digits in their places; a rounded number must stay close to the original.
""", sf("0.04073", 2), [near("0.04073", "0.01"), sf("0.04073", 3), 41])

q("easy", "Round ₦68,473 to the nearest thousand naira.",
  "₦68,000", ["₦68,500", "₦69,000", "₦70,000"], "C", r"""
The thousands digit is $8$. The digit after it is $4$, so round down:

₦68,473 is ₦68,000 to the nearest thousand.

Option ₦68,500 is to the nearest hundred. Option ₦69,000 rounds up, but $473$ is less than half of $1\,000$. Option ₦70,000 is to the nearest ten thousand.
""", near("68473", "1000"), [near("68473", "100"), 69000, near("68473", "10000")])

q("easy", "Round $30.97$ to $1$ decimal place.",
  "$31.0$", ["$30.9$", "$30.1$", "$30$"], "D", r"""
The second decimal place is $7$, so round up the $9$. That makes $10$ tenths, so carry $1$ to the units:

$30.97 = 31.0$ to $1$ decimal place

Keep the $.0$ to show that the answer is to $1$ decimal place.

Option $30.9$ cuts off the $7$ without rounding up. Option $30.1$ turns the $9$ into $10$ but doesn't carry the $1$ to the units. Option $30$ drops the decimal part.
""", near("30.97", "0.1"), [F("30.9"), F("30.10"), 30])

digits = "05060"
q("easy", "How many significant figures does $0.05060$ have?",
  "$4$", ["$3$", "$5$", "$6$"], "A", r"""
Start from the first digit that is not zero. The significant figures are $5$, $0$, $6$ and $0$, so there are $4$.

Zeros **between** other digits count, and so does a zero written at the **end** of a decimal.

Option $3$ leaves out the last zero. Option $5$ counts every digit after the decimal point; the zero before the $5$ only holds its place. Option $6$ counts every digit in the number.
""", len(digits.lstrip("0")), [len(digits.strip("0")), len(digits), len("0" + digits)])

q("easy", "The length of a room is $7$ m, to the nearest metre. In what range does the actual length lie?",
  "$6.5$ m to $7.5$ m", ["$6$ m to $8$ m", "$6.9$ m to $7.1$ m", "$7$ m to $8$ m"], "B", r"""
A measurement to the nearest metre can be wrong by up to **half** a metre either way:

$7 - 0.5 = 6.5$ m and $7 + 0.5 = 7.5$ m

Option $6$ m to $8$ m uses a whole metre each way. Option $6.9$ m to $7.1$ m uses $0.1$ m each way. Option $7$ m to $8$ m allows only lengths that round down, but $6.6$ m also rounds to $7$ m.
""", rng(7, 1, "m"), [rng(7, 2, "m"), rng(7, "0.2", "m"), "$7$ m to $8$ m"])

q("easy", r"By rounding each number to $1$ significant figure, estimate $78.4 \times 5.13$.",
  "$400$", ["$350$", "$480$", "$40$"], "C", r"""
To $1$ significant figure, $78.4 \approx 80$ and $5.13 \approx 5$.

$80 \times 5 = 400$

(The exact answer is $402.192$, so the estimate is sensible.)

Option $350$ rounds $78.4$ down to $70$. Option $480$ rounds $5.13$ up to $6$. Option $40$ uses $8$ for $78.4$ and loses a zero.
""", sf("78.4", 1) * sf("5.13", 1), [70 * 5, 80 * 6, 8 * 5])

q("easy", "The true length of a stick is $40$ cm. A pupil measures it as $42$ cm. Find the percentage error.",
  r"$5\%$", [r"$2\%$", r"$4.8\%$", r"$105\%$"], "D", r"""
Error $= 42 - 40 = 2$ cm

Percentage error $= \dfrac{\text{error}}{\text{true value}} \times 100\% = \dfrac{2}{40} \times 100\% = 5\%$

Option $2\%$ gives the error in centimetres as if it were a percentage. Option $4.8\%$ divides by the measured length, $42$ cm. Option $105\%$ is the measured length as a percentage of the true length.
""", F(2, 40) * 100, [2, F(2, 42) * 100, F(42, 40) * 100], rounded=True)

# ======================= MEDIUM =======================
q("medium", "Round $0.007965$ to $3$ significant figures.",
  "$0.00797$", ["$0.00796$", "$0.008$", "$0.797$"], "A", r"""
The significant figures start at $7$, so the first three are $7$, $9$ and $6$.

The next digit is $5$, so round up: $0.00797$

Option $0.00796$ doesn't round up; $5$ rounds up. Option $0.008$ is to $3$ **decimal places**. Option $0.797$ leaves out the two zeros that keep the digits in their places.
""", sf("0.007965", 3), [F("0.00796"), near("0.007965", "0.001"), sf("0.007965", 3) * 100])

q("medium", "The mass of a bag is given as $2.4$ kg, to $1$ decimal place. Find the greatest possible percentage error, correct to $1$ decimal place.",
  r"$2.1\%$", [r"$4.2\%$", r"$20.8\%$", r"$0.05\%$"], "B", r"""
The mass is to the nearest $0.1$ kg, so the greatest error is half of that, $0.05$ kg.

Percentage error $= \dfrac{0.05}{2.4} \times 100\% = 2.08\ldots\% \approx 2.1\%$

Option $4.2\%$ uses an error of $0.1$ kg instead of half of it. Option $20.8\%$ uses $0.5$ kg, which is the error for a mass to the nearest kilogram. Option $0.05\%$ is the error in kilograms, not a percentage.
""", F("0.05") / F("2.4") * 100, [F("0.1") / F("2.4") * 100, F("0.5") / F("2.4") * 100, F("0.05")], rounded=True)

q("medium", "The population of a town is 240,000, to $2$ significant figures. What is the smallest number of people that could live in the town?",
  "235,000", ["239,500", "230,000", "245,000"], "C", r"""
To $2$ significant figures means to the nearest $10\,000$ here, so the greatest error is $5\,000$:

$240\,000 - 5\,000 = 235\,000$

$235\,000$ rounds up to $240\,000$, and $234\,999$ rounds down to $230\,000$ ✓

Option 239,500 treats the figure as correct to the nearest thousand. Option 230,000 takes away a whole $10\,000$ instead of half of it. Option 245,000 is the top end of the range.
""", min(n for n in range(200000, 260000, 100) if sf(str(n), 2) == 240000), [240000 - 500, 240000 - 10000, 240000 + 5000])

q("medium", "A shelf is exactly $1.60$ m long. A carpenter measures it as $1.56$ m. Find the size of the percentage error.",
  r"$2.5\%$", [r"$2.6\%$", r"$4\%$", r"$0.025\%$"], "D", r"""
Error $= 1.60 - 1.56 = 0.04$ m

Percentage error $= \dfrac{0.04}{1.60} \times 100\% = 2.5\%$

Option $2.6\%$ divides by the measured length, $1.56$ m, instead of the true length. Option $4\%$ is the error in centimetres. Option $0.025\%$ forgets to multiply by $100$.
""", F("0.04") / F("1.60") * 100, [F("0.04") / F("1.56") * 100, 4, F("0.04") / F("1.60")], rounded=True)

q("medium", r"By rounding each number to $1$ significant figure, estimate $\dfrac{39.8 \times 6.21}{0.512}$.",
  "$480$", ["$120$", "$48$", "$240$"], "A", r"""
To $1$ significant figure: $39.8 \approx 40$, $6.21 \approx 6$ and $0.512 \approx 0.5$.

$\dfrac{40 \times 6}{0.5} = \dfrac{240}{0.5} = 480$

Option $120$ multiplies by $0.5$ instead of dividing. Dividing by a number less than $1$ makes the answer bigger. Option $48$ uses $5$ for $0.512$. Option $240$ is only the top line.
""", sf("39.8", 1) * sf("6.21", 1) / sf("0.512", 1), [240 * F("0.5"), F(240, 5), 240])

q("medium", "A square tile has sides of exactly $20$ cm. A student measures a side as $21$ cm and uses it to find the **area** of the tile. Find the percentage error in the area.",
  r"$10.25\%$", [r"$5\%$", r"$9.3\%$", r"$41\%$"], "B", r"""
- True area: $20 \times 20 = 400$ cm²
- Calculated area: $21 \times 21 = 441$ cm²

Error $= 441 - 400 = 41$ cm²

Percentage error $= \dfrac{41}{400} \times 100\% = 10.25\%$

Option $5\%$ is the percentage error in the **side**. Option $9.3\%$ divides by the calculated area, $441$ cm². Option $41\%$ is the error in square centimetres.
""", F(441 - 400, 400) * 100, [F(1, 20) * 100, F(41, 441) * 100, 41], rounded=True)

q("medium", r"A faulty scale shows every mass as $4\%$ **less** than the true mass. It shows $48$ kg for a bag of cement. What is the true mass of the bag?",
  "$50$ kg", ["$49.92$ kg", "$46.08$ kg", "$52$ kg"], "C", r"""
The scale shows $100\% - 4\% = 96\%$ of the true mass:

$0.96 \times \text{true mass} = 48$

true mass $= \dfrac{48}{0.96} = 50$ kg

**Check:** $4\%$ of $50$ is $2$, and $50 - 2 = 48$ ✓

Option $49.92$ kg adds $4\%$ of $48$; the error is $4\%$ of the **true** mass. Option $46.08$ kg takes off another $4\%$. Option $52$ kg adds $4$ kg instead of $4\%$.
""", 48 / F("0.96"), [48 * F("1.04"), 48 * F("0.96"), 48 + 4])

q("medium", "The sides of a rectangle are measured as $6.4$ cm and $3.7$ cm. Find its area, to a suitable degree of accuracy.",
  "$24$ cm²", ["$23.68$ cm²", "$23.7$ cm²", "$20$ cm²"], "D", r"""
$6.4 \times 3.7 = 23.68$

The measurements have $2$ significant figures, so the answer should not have more than $2$:

$23.68 \approx 24$ cm²

Option $23.68$ cm² has $4$ significant figures, which claims more accuracy than the measurements have. Option $23.7$ cm² has $3$ significant figures, still too many. Option $20$ cm² is to $1$ significant figure, which throws away accuracy.
""", sf("23.68", 2), [F("6.4") * F("3.7"), sf("23.68", 3), sf("23.68", 1)])

q("medium", "The mass of a loaf of bread is $800$ g, to the nearest $50$ g. In what range does its actual mass lie?",
  "$775$ g to $825$ g", ["$750$ g to $850$ g", "$795$ g to $805$ g", "$799.5$ g to $800.5$ g"], "A", r"""
The greatest error is **half** of $50$ g, which is $25$ g:

$800 - 25 = 775$ g and $800 + 25 = 825$ g

Option $750$ g to $850$ g uses the whole $50$ g each way. Option $795$ g to $805$ g is for a mass to the nearest $10$ g. Option $799.5$ g to $800.5$ g is for a mass to the nearest gram.
""", rng(800, 50, "g"), [rng(800, 100, "g"), rng(800, 10, "g"), rng(800, 1, "g")])

q("medium", "A food seller spends ₦1,870 on gas each day. By rounding each number to $1$ significant figure, estimate how much is spent on gas in $28$ days.",
  "₦60,000", ["₦52,360", "₦40,000", "₦50,000"], "B", r"""
To $1$ significant figure, $1\,870 \approx 2\,000$ and $28 \approx 30$.

$2\,000 \times 30 = 60\,000$, so the estimate is ₦60,000.

Option ₦52,360 is the exact amount, not an estimate. Option ₦40,000 rounds $28$ down to $20$. Option ₦50,000 works out the exact answer first and then rounds it.
""", sf("1870", 1) * sf("28", 1), [1870 * 28, 2000 * 20, sf(str(1870 * 28), 1)])

e = F("0.67") - F(2, 3)
q("medium", r"A student writes $0.67$ instead of $\frac{2}{3}$. Find the percentage error.",
  r"$0.5\%$", [r"$0.33\%$", r"$5\%$", r"$0.05\%$"], "C", r"""
Error $= 0.67 - \dfrac{2}{3} = \dfrac{67}{100} - \dfrac{2}{3} = \dfrac{201 - 200}{300} = \dfrac{1}{300}$

Percentage error $= \dfrac{1}{300} \div \dfrac{2}{3} \times 100\%$

$= \dfrac{1}{300} \times \dfrac{3}{2} \times 100\% = \dfrac{1}{2}\% = 0.5\%$

Option $0.33\%$ is $\frac{1}{300} \times 100\%$; the error must first be divided by the true value, $\frac{2}{3}$. Option $5\%$ and option $0.05\%$ have the decimal point in the wrong place: $\frac{1}{200} = 0.005 = 0.5\%$.
""", e / F(2, 3) * 100, [e * 100, e / F(2, 3) * 1000, e / F(2, 3) * 10], rounded=True)

# ======================= HARD =======================
q("hard", "A rectangle is $12$ cm long and $8$ cm wide, each to the nearest centimetre. What is the greatest possible perimeter?",
  "$42$ cm", ["$40$ cm", "$41$ cm", "$44$ cm"], "D", r"""
Each side can be up to $0.5$ cm longer than its rounded value:

- greatest length: $12.5$ cm
- greatest width: $8.5$ cm

Greatest perimeter $= 2(12.5 + 8.5) = 2 \times 21 = 42$ cm

Option $40$ cm uses the rounded values. Option $41$ cm adds $0.5$ cm only twice, but a rectangle has four sides. Option $44$ cm adds a whole centimetre to each side.
""", 2 * (F("12.5") + F("8.5")), [2 * (12 + 8), 2 * (12 + 8) + 1, 2 * (13 + 9)])

q("hard", "A rectangular card measures $10$ cm by $6$ cm, each to the nearest centimetre. Find the **least** possible area of the card.",
  "$52.25$ cm²", ["$60$ cm²", "$45$ cm²", "$68.25$ cm²"], "A", r"""
Each side can be up to $0.5$ cm shorter than its rounded value:

$9.5 \times 5.5 = 52.25$ cm²

Option $60$ cm² uses the rounded values. Option $45$ cm² takes a whole centimetre off each side, $9 \times 5$. Option $68.25$ cm² is the **greatest** possible area, $10.5 \times 6.5$.
""", F("9.5") * F("5.5"), [60, 9 * 5, F("10.5") * F("6.5")])

q("hard", r"Each edge of a cube is measured $10\%$ too long. Find the percentage error in the volume that is calculated from this measurement.",
  r"$33.1\%$", [r"$30\%$", r"$10\%$", r"$133.1\%$"], "B", r"""
Let the true edge be $1$ unit. The measured edge is $1.1$ units.

- True volume: $1^3 = 1$
- Calculated volume: $1.1^3 = 1.331$

Error $= 1.331 - 1 = 0.331$, which is $33.1\%$ of the true volume.

Option $30\%$ multiplies $10\%$ by $3$. Option $10\%$ is the error in one edge only. Option $133.1\%$ is the calculated volume as a percentage of the true volume.
""", (F("1.1") ** 3 - 1) * 100, [30, 10, F("1.1") ** 3 * 100])

q("hard", r"A builder uses $3$ for $\pi$. Taking $3.142$ as the true value of $\pi$, find the size of the percentage error, correct to $1$ decimal place.",
  r"$4.5\%$", [r"$14.2\%$", r"$4.7\%$", r"$95.5\%$"], "C", r"""
Error $= 3.142 - 3 = 0.142$

Percentage error $= \dfrac{0.142}{3.142} \times 100\% = 4.519\ldots\% \approx 4.5\%$

Option $14.2\%$ multiplies the error by $100$ without dividing by the true value. Option $4.7\%$ divides by $3$ instead of the true value. Option $95.5\%$ is $3$ as a percentage of $3.142$.
""", F("0.142") / F("3.142") * 100, [F("0.142") * 100, F("0.142") / 3 * 100, 3 / F("3.142") * 100], rounded=True)

q("hard", "A bus travels $150$ km, to the nearest $10$ km, in exactly $3$ hours. Find its greatest possible average speed, correct to $1$ decimal place.",
  "$51.7$ km/h", ["$50.0$ km/h", "$48.3$ km/h", "$53.3$ km/h"], "D", r"""
The distance can be up to $5$ km more than $150$ km:

greatest distance $= 155$ km

greatest average speed $= \dfrac{155}{3} = 51.66\ldots \approx 51.7$ km/h

Option $50.0$ km/h uses the rounded distance. Option $48.3$ km/h uses the least distance, $145$ km. Option $53.3$ km/h adds the whole $10$ km.
""", F(155, 3), [F(150, 3), F(145, 3), F(160, 3)], rounded=True)

q("hard", r"A length is measured to the nearest centimetre. The greatest possible percentage error is $2.5\%$. What is the measured length?",
  "$20$ cm", ["$40$ cm", "$1.25$ cm", "$0.2$ cm"], "A", r"""
The greatest error is $0.5$ cm. Let the length be $L$ cm:

$\dfrac{0.5}{L} \times 100 = 2.5$

$50 = 2.5L$

$L = \dfrac{50}{2.5} = 20$ cm

Option $40$ cm uses an error of $1$ cm instead of $0.5$ cm. Option $1.25$ cm multiplies $0.5$ by $2.5$. Option $0.2$ cm divides $0.5$ by $2.5$ and forgets the $100$.
""", F("0.5") / F("0.025"), [1 / F("0.025"), F("0.5") * F("2.5"), F("0.5") / F("2.5")])

q("hard", "The mass of a tin of tomatoes is $0.4$ kg, to $1$ decimal place. What is the least possible total mass of $60$ of these tins?",
  "$21$ kg", ["$24$ kg", "$27$ kg", "$23.95$ kg"], "B", r"""
The least mass of **one** tin is $0.4 - 0.05 = 0.35$ kg.

For $60$ tins: $60 \times 0.35 = 21$ kg

Option $24$ kg uses the rounded mass, $60 \times 0.4$. Option $27$ kg is the greatest total mass, $60 \times 0.45$. Option $23.95$ kg takes off $0.05$ kg only once, but every tin could be $0.05$ kg lighter.
""", 60 * F("0.35"), [60 * F("0.4"), 60 * F("0.45"), 60 * F("0.4") - F("0.05")])

paper.write(sys.argv[1])
