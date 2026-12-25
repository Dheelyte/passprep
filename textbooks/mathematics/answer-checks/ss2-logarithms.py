r"""SS2 Logarithms questions (New General Mathematics SS2, Chapter 1).

Original questions that follow the chapter: the characteristic and mantissa of a logarithm, bar
notation for numbers less than 1, adding, subtracting, multiplying and dividing bar logarithms,
products, quotients, powers and roots, rough checks, and simple equations with logarithms in other
bases. Every 4-figure value needed is given in the question, so no tables are needed.
None copy the book's examples or exercises, and none repeat the SS1 or seed questions.

Checks: see mcq.py. given() checks each quoted logarithm against its true value.
Usage: python3 ss2-logarithms.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from mcq import Paper

paper = Paper("Mathematics", "Number and Numeration")
def q(diff, *rest, **kw): paper.q(diff, "Logarithms", *rest, **kw)

def given(n, log):
    """The 4-figure logarithm of n quoted in a question, after checking it."""
    assert f"{math.log10(n):.4f}" == log, (n, log, math.log10(n))
    return F(log)

def bar(c, m):
    """The logarithm with characteristic bar c and mantissa m."""
    return -c + F(m)

def antilog(log, sig=4):
    """The number with this logarithm, to a few significant figures."""
    return F(f"{10 ** float(log):.{sig - 1}e}")

# ======================= EASY =======================
q("easy", r"What is the characteristic (whole-number part) of $\log 0.0067$?",
  r"$\bar{3}$", [r"$\bar{2}$", "$3$", r"$\bar{4}$"], "A", r"""
Write the number in standard form:

$0.0067 = 6.7 \times 10^{-3}$

The power of $10$ is the characteristic, so it is $-3$, written $\bar{3}$ ("bar 3").

Option $\bar{2}$ counts only the zeros after the decimal point. Option $3$ leaves out the bar, but a number less than $1$ has a negative characteristic. Option $\bar{4}$ counts all the digits after the decimal point.
""", math.floor(math.log10(0.0067)), [-2, 3, -4])

m = given(4.76, "0.6776")
q("easy", r"Given that $\log 4.76 = 0.6776$, find $\log 0.0476$.",
  r"$\bar{2}.6776$", [r"$-2.6776$", r"$\bar{1}.6776$", "$2.6776$"], "B", r"""
$0.0476 = 4.76 \times 10^{-2}$

The characteristic is $\bar{2}$ and the mantissa is $0.6776$:

$\log 0.0476 = \bar{2}.6776$

Option $-2.6776$ makes the mantissa negative too, but $\bar{2}.6776$ means $-2 + 0.6776$. Option $\bar{1}.6776$ is $\log 0.476$. Option $2.6776$ is $\log 476$.
""", -2 + m, [-2 - m, -1 + m, 2 + m])

q("easy", r"Which ordinary number is equal to $\bar{3}.6$?",
  "$-2.4$", ["$-3.6$", "$3.6$", "$-2.6$"], "C", r"""
In bar notation only the whole-number part is negative:

$\bar{3}.6 = -3 + 0.6 = -2.4$

Option $-3.6$ makes the $0.6$ negative as well. Option $3.6$ ignores the bar. Option $-2.6$ changes $-3$ to $-2$ but keeps the $.6$; it should become $1 - 0.6 = 0.4$.
""", bar(3, "0.6"), [F("-3.6"), F("3.6"), F("-2.6")])

q("easy", r"Simplify $\bar{2}.4 + \bar{3}.5$.",
  r"$\bar{5}.9$", [r"$\bar{1}.9$", "$5.9$", "$-5.9$"], "D", r"""
Add the mantissas and the characteristics separately:

- mantissas: $0.4 + 0.5 = 0.9$
- characteristics: $-2 + (-3) = -5$

The answer is $\bar{5}.9$.

Option $\bar{1}.9$ subtracts the characteristics, $-3 + 2$. Option $5.9$ ignores the bars. Option $-5.9$ makes the mantissa negative too; $\bar{5}.9$ is $-5 + 0.9$.
""", bar(2, "0.4") + bar(3, "0.5"), [-3 + 2 + F("0.9"), F("5.9"), F("-5.9")])

q("easy", r"Solve $\log_x 81 = 4$.",
  "$3$", ["$9$", "$20.25$", "$324$"], "A", r"""
If $\log_a N = x$, then $N = a^x$. So

$x^4 = 81 = 3^4$

$x = 3$

Option $9$ solves $x^2 = 81$. Option $20.25$ divides $81$ by $4$. Option $324$ multiplies $81$ by $4$.
""", round(81 ** 0.25), [9, F(81, 4), 81 * 4])

q("easy", r"Solve $\log_4 x = 3$.",
  "$64$", ["$12$", "$81$", "$7$"], "B", r"""
Change to index form:

$x = 4^3 = 64$

Option $12$ is $4 \times 3$. Option $81$ is $3^4$, with the base and the power the wrong way round. Option $7$ is $4 + 3$.
""", 4 ** 3, [4 * 3, 3 ** 4, 4 + 3])

q("easy", r"Solve $\log_{10} x = -2$.",
  "$0.01$", ["$-20$", "$-100$", "$100$"], "C", r"""
Change to index form:

$x = 10^{-2} = \dfrac{1}{10^2} = \dfrac{1}{100} = 0.01$

Option $-20$ is $10 \times (-2)$. Option $-100$ puts the minus sign in front of $10^2$; a negative power gives a fraction, not a negative number. Option $100$ is $10^2$, which ignores the minus sign.
""", F(1, 100), [10 * -2, -10 ** 2, 10 ** 2])

m = given(7, "0.8451")
q("easy", r"The logarithm of a number is $\bar{2}.8451$. Given that $\log 7 = 0.8451$, what is the number?",
  "$0.07$", ["$700$", "$0.7$", "$0.007$"], "D", r"""
$\bar{2}.8451 = -2 + 0.8451$, so the number is

$7 \times 10^{-2} = 0.07$

Option $700$ ignores the bar; its logarithm is $2.8451$. Option $0.7$ has logarithm $\bar{1}.8451$. Option $0.007$ puts two zeros after the decimal point because of the $\bar{2}$; its logarithm is $\bar{3}.8451$.
""", antilog(-2 + m), [antilog(2 + m), antilog(-1 + m), antilog(-3 + m)])

# ======================= MEDIUM =======================
q("medium", r"Simplify $\bar{3}.7 + \bar{1}.6$, giving your answer in bar notation.",
  r"$\bar{3}.3$", [r"$\bar{4}.3$", r"$\bar{5}.3$", r"$\bar{1}.3$"], "A", r"""
- Mantissas: $0.7 + 0.6 = 1.3$. Write $0.3$ and carry $+1$.
- Characteristics: $-3 + (-1) + 1 = -3$

The answer is $\bar{3}.3$.

Option $\bar{4}.3$ forgets to carry the $1$. Option $\bar{5}.3$ carries $-1$ instead of $+1$; the mantissa is positive, so what you carry is positive. Option $\bar{1}.3$ reads $\bar{1}.6$ as $1.6$.
""", bar(3, "0.7") + bar(1, "0.6"), [-3 - 1 + F("0.3"), -3 - 1 - 1 + F("0.3"), bar(3, "0.7") + F("1.6")])

q("medium", r"Simplify $\bar{2}.3 - \bar{4}.9$.",
  "$1.4$", ["$2.4$", r"$\bar{7}.4$", "$2.6$"], "B", r"""
$0.9$ is bigger than $0.3$, so rewrite $\bar{2}.3$ as $\bar{3} + 1.3$:

- mantissas: $1.3 - 0.9 = 0.4$
- characteristics: $-3 - (-4) = -3 + 4 = 1$

The answer is $1.4$.

Option $2.4$ forgets to change $\bar{2}$ to $\bar{3}$ after borrowing. Option $\bar{7}.4$ takes $4$ away instead of $-4$. Option $2.6$ works out $0.9 - 0.3$, the wrong way round.
""", bar(2, "0.3") - bar(4, "0.9"), [-2 + 4 + F("0.4"), bar(2, "0.3") - F("4.9"), -2 + 4 + F("0.6")])

q("medium", r"Simplify $\bar{1}.7 \times 3$, giving your answer in bar notation.",
  r"$\bar{1}.1$", [r"$\bar{3}.1$", r"$\bar{5}.1$", "$5.1$"], "C", r"""
Multiply each part separately:

- mantissa: $0.7 \times 3 = 2.1$. Write $0.1$ and carry $+2$.
- characteristic: $-1 \times 3 + 2 = -1$

The answer is $\bar{1}.1$.

Option $\bar{3}.1$ forgets to carry the $2$. Option $\bar{5}.1$ carries $-2$ instead of $+2$. Option $5.1$ ignores the bar and works out $1.7 \times 3$.
""", bar(1, "0.7") * 3, [-3 + F("0.1"), -3 - 2 + F("0.1"), F("1.7") * 3])

q("medium", r"Simplify $\bar{5}.2 \div 2$, giving your answer in bar notation.",
  r"$\bar{3}.6$", [r"$\bar{2}.6$", "$-2.6$", r"$\bar{3}.1$"], "D", r"""
$-5$ does not divide exactly by $2$, so write $\bar{5}.2$ as $\bar{6} + 1.2$:

- characteristic: $-6 \div 2 = -3$
- mantissa: $1.2 \div 2 = 0.6$

The answer is $\bar{3}.6$.

**Check:** $\bar{3}.6 \times 2 = \bar{6} + 1.2 = \bar{5}.2$ ✓

Option $\bar{2}.6$ works out $5.2 \div 2$ and then puts the bar back. Option $-2.6$ reads $\bar{5}.2$ as $-5.2$. Option $\bar{3}.1$ changes $\bar{5}$ to $\bar{6}$ but forgets to add $1$ to the mantissa.
""", bar(5, "0.2") / 2, [bar(2, "0.6"), F("-5.2") / 2, -3 + F("0.2") / 2])

a, b, c = given(3.6, "0.5563"), given(2.5, "0.3979"), given(9, "0.9542")
assert antilog(-2 + a - 1 + b, 2) == F("0.036") * F("0.25")
q("medium", r"Given that $\log 3.6 = 0.5563$, $\log 2.5 = 0.3979$ and $\log 9 = 0.9542$, use logarithms to evaluate $0.036 \times 0.25$.",
  "$0.009$", ["$0.09$", "$0.0009$", r"$9\,000$"], "A", r"""
$\log 0.036 = \bar{2}.5563$ and $\log 0.25 = \bar{1}.3979$

To multiply, **add** the logarithms:

$\bar{2}.5563 + \bar{1}.3979 = \bar{3}.9542$

The number with logarithm $\bar{3}.9542$ is $9 \times 10^{-3} = 0.009$.

Option $0.09$ uses the characteristic $\bar{2}$, leaving out the $\bar{1}$ of $0.25$. Option $0.0009$ uses $\bar{4}$: three zeros after the point instead of two. Option $9\,000$ ignores the bars and adds $2.5563$ and $1.3979$.
""", antilog(-3 + a + b, 2), [antilog(-2 + c, 2), antilog(-4 + c, 2), antilog(2 + a + 1 + b, 2)])

a, b, c = given(8.4, "0.9243"), given(2.1, "0.3222"), given(4, "0.6021")
assert antilog(-1 + a - 2 - b, 2) == F("0.84") / 210
q("medium", r"Given that $\log 8.4 = 0.9243$, $\log 2.1 = 0.3222$ and $\log 4 = 0.6021$, use logarithms to evaluate $0.84 \div 210$.",
  "$0.004$", ["$0.04$", "$0.4$", "$0.0004$"], "B", r"""
$\log 0.84 = \bar{1}.9243$ and $\log 210 = 2.3222$

To divide, **subtract** the logarithms:

- mantissas: $0.9243 - 0.3222 = 0.6021$
- characteristics: $-1 - 2 = -3$

The answer has logarithm $\bar{3}.6021$, so it is $4 \times 10^{-3} = 0.004$.

Option $0.04$ uses $1$ as the characteristic of $\log 210$, but $210 = 2.1 \times 10^2$. Option $0.4$ reads $\bar{1}$ as $1$, so the characteristic becomes $1 - 2 = -1$. Option $0.0004$ uses $3$ as the characteristic of $\log 210$, which is its number of digits.
""", antilog(-1 + a - 2 - b, 2), [antilog(-1 + a - 1 - b, 2), antilog(1 + a - 2 - b, 2), antilog(-1 + a - 3 - b, 2)])

a, b = given(1.5, "0.1761"), given(3.375, "0.5283")
assert 3 * a == b and antilog(3 * (a - 1)) == F("0.15") ** 3
q("medium", r"Given that $\log 1.5 = 0.1761$ and $\log 3.375 = 0.5283$, use logarithms to evaluate $0.15^3$.",
  "$0.003375$", ["$0.3375$", r"$3\,375$", "$0.0003375$"], "C", r"""
$\log 0.15 = \bar{1}.1761$

To cube a number, **multiply** its logarithm by $3$:

- mantissa: $0.1761 \times 3 = 0.5283$
- characteristic: $-1 \times 3 = -3$

The answer has logarithm $\bar{3}.5283$, so it is $3.375 \times 10^{-3} = 0.003375$.

Option $0.3375$ multiplies only the mantissa and keeps the characteristic $\bar{1}$. Option $3\,375$ ignores the bar, $1.1761 \times 3 = 3.5283$. Option $0.0003375$ takes $3$ from the characteristic, $-1 - 3 = -4$, instead of multiplying it by $3$.
""", antilog(3 * (a - 1)), [antilog(-1 + 3 * a), antilog(3 * (1 + a)), antilog(-1 - 3 + 3 * a)])

a = given(2, "0.3010")
given(math.sqrt(20), "0.6505")
q("medium", r"Given that $\log 2 = 0.3010$, find $\log \sqrt{0.2}$.",
  r"$\bar{1}.6505$", [r"$\bar{1}.1505$", r"$\bar{2}.6505$", "$0.1505$"], "D", r"""
$\log 0.2 = \bar{1}.3010$

For a square root, **divide** the logarithm by $2$. Write $\bar{1}.3010$ as $\bar{2} + 1.3010$, so that the negative part divides exactly:

- characteristic: $-2 \div 2 = -1$
- mantissa: $1.3010 \div 2 = 0.6505$

$\log \sqrt{0.2} = \bar{1}.6505$

Option $\bar{1}.1505$ forgets to add $1$ to the mantissa when $\bar{1}$ becomes $\bar{2}$. Option $\bar{2}.6505$ forgets to divide the $\bar{2}$ by $2$. Option $0.1505$ is $\log \sqrt{2}$.
""", (a - 1) / 2, [-1 + a / 2, -2 + (1 + a) / 2, a / 2])

q("medium", r"Solve $\log_x \frac{1}{4} = -2$, where $x$ is positive.",
  "$2$", [r"$\frac{1}{2}$", r"$-\frac{1}{8}$", "$16$"], "A", r"""
Change to index form:

$x^{-2} = \dfrac{1}{4}$

$\dfrac{1}{x^2} = \dfrac{1}{4}$, so $x^2 = 4$ and $x = 2$

Option $\frac{1}{2}$ solves $x^2 = \frac{1}{4}$, which ignores the minus sign. Option $-\frac{1}{8}$ divides $\frac{1}{4}$ by $-2$. Option $16$ solves $x^{-\frac{1}{2}} = \frac{1}{4}$.
""", 2, [F(1, 2), F(1, 4) / -2, 4 ** 2])

q("medium", r"Find the value of $\log_8 4$.",
  r"$\frac{2}{3}$", [r"$\frac{1}{2}$", r"$\frac{3}{2}$", "$2$"], "B", r"""
Let $\log_8 4 = x$. Then $8^x = 4$.

Write both sides as powers of $2$:

$2^{3x} = 2^2$

$3x = 2$, so $x = \dfrac{2}{3}$

Option $\frac{1}{2}$ is $4 \div 8$. Option $\frac{3}{2}$ is $\log_4 8$, with the base and the number the wrong way round. Option $2$ is $\log_2 4$.
""", F(2, 3), [F(4, 8), F(3, 2), 2])
assert abs(math.log(4, 8) - 2 / 3) < 1e-12

q("medium", r"A student uses logarithms to work out $0.0389 \times 52.1$ and wants a rough check. Round each number to $1$ significant figure and find the estimate.",
  "$2$", ["$0.2$", "$20$", "$1.5$"], "C", r"""
To $1$ significant figure, $0.0389 \approx 0.04$ and $52.1 \approx 50$.

$0.04 \times 50 = 2$

So the answer from logarithms should be close to $2$. (It is about $2.03$.)

Option $0.2$ uses $0.004$ for $0.0389$. Option $20$ uses $0.4$. Option $1.5$ rounds $0.0389$ down to $0.03$, but the next figure is $8$, so it rounds up.
""", F("0.04") * 50, [F("0.004") * 50, F("0.4") * 50, F("0.03") * 50])

# ======================= HARD =======================
a, b, c, d = given(4.5, "0.6532"), given(3.2, "0.5051"), given(7.2, "0.8573"), given(2, "0.3010")
num = -2 + a - 1 + b
assert num - (-3 + c) == d and F("0.045") * F("0.32") / F("0.0072") == 2
q("hard", r"Given that $\log 4.5 = 0.6532$, $\log 3.2 = 0.5051$, $\log 7.2 = 0.8573$ and $\log 2 = 0.3010$, use logarithms to evaluate $\dfrac{0.045 \times 0.32}{0.0072}$.",
  "$2$", ["$20$", "$0.000002$", "$0.2$"], "D", r"""
**Numerator:** $\bar{2}.6532 + \bar{1}.5051 = \bar{2}.1583$ (the mantissas make $1.1583$, so carry $1$)

**Denominator:** $\log 0.0072 = \bar{3}.8573$

**Subtract:** write $\bar{2}.1583$ as $\bar{3} + 1.1583$:

$(\bar{3} + 1.1583) - (\bar{3} + 0.8573) = 0.3010$

The number with logarithm $0.3010$ is $2$.

Option $20$ forgets to change $\bar{2}$ to $\bar{3}$ when borrowing, which gives $1.3010$. Option $0.000002$ takes $3$ away instead of $-3$, which gives $\bar{6}.3010$. Option $0.2$ forgets to carry the $1$ in the numerator, which gives $\bar{1}.3010$.
""", antilog(num - (-3 + c), 2), [antilog(1 + d, 2), antilog(num - (3 + c), 2), antilog(num - 1 - (-3 + c), 2)])

a = given(3.2, "0.5051")
q("hard", r"Given that $\log 3.2 = 0.5051$, find $\log \sqrt[5]{0.0032}$, correct to $4$ decimal places.",
  r"$\bar{1}.5010$", [r"$\bar{1}.1010$", r"$\bar{3}.1010$", "$-0.7010$"], "A", r"""
$\log 0.0032 = \bar{3}.5051$

For a fifth root, divide by $5$. Write $\bar{3}.5051$ as $\bar{5} + 2.5051$, so that the negative part divides exactly:

- characteristic: $-5 \div 5 = -1$
- mantissa: $2.5051 \div 5 = 0.5010$

$\log \sqrt[5]{0.0032} = \bar{1}.5010$

Option $\bar{1}.1010$ changes $\bar{3}$ to $\bar{5}$ but forgets to add $2$ to the mantissa. Option $\bar{3}.1010$ divides only the mantissa. Option $-0.7010$ reads $\bar{3}.5051$ as $-3.5051$.
""", (a - 3) / 5, [-1 + a / 5, -3 + a / 5, -(3 + a) / 5], rounded=True)

a, b = given(2, "0.3010"), given(3, "0.4771")
q("hard", r"Given that $\log 2 = 0.3010$ and $\log 3 = 0.4771$, use only these values to find $\log 0.06$.",
  r"$\bar{2}.7781$", [r"$\bar{2}.1436$", "$0.7781$", "$-2.7781$"], "B", r"""
$0.06 = 2 \times 3 \times 10^{-2}$

Multiplying numbers means **adding** logarithms:

$\log 0.06 = 0.3010 + 0.4771 - 2 = -2 + 0.7781 = \bar{2}.7781$

Option $\bar{2}.1436$ multiplies the two logarithms, $0.3010 \times 0.4771$. Option $0.7781$ is $\log 6$. Option $-2.7781$ makes the mantissa negative as well as the characteristic.
""", a + b - 2, [-2 + a * b, a + b, -(2 + a + b)], rounded=True)

q("hard", r"Solve $\log_{16} x = 0.75$.",
  "$8$", ["$12$", "$2$", r"$4\,096$"], "C", r"""
Change to index form, with $0.75 = \frac{3}{4}$:

$x = 16^{\frac{3}{4}} = \left(\sqrt[4]{16}\right)^3 = 2^3 = 8$

Option $12$ is $16 \times 0.75$. Option $2$ is the fourth root of $16$, which still has to be cubed. Option $4\,096$ is $16^3$, without the fourth root.
""", round(16 ** 0.75), [F(16 * 3, 4), 2, 16 ** 3])

a, b = given(6, "0.7782"), given(5, "0.6990")
q("hard", r"Given that $\log 6 = 0.7782$ and $\log 5 = 0.6990$, use these values to find the logarithm of $0.6^2 \times 0.05$.",
  r"$\bar{2}.2554$", [r"$\bar{3}.2554$", r"$\bar{2}.4772$", r"$\bar{4}.2554$"], "D", r"""
$\log 0.6 = \bar{1}.7782$ and $\log 0.05 = \bar{2}.6990$

**Square:** $\bar{1}.7782 \times 2 = \bar{2} + 1.5564 = \bar{1}.5564$

**Multiply by $0.05$:** $\bar{1}.5564 + \bar{2}.6990 = \bar{3} + 1.2554 = \bar{2}.2554$

Option $\bar{3}.2554$ carries the $1$ in only one of the two steps. Option $\bar{2}.4772$ forgets to square $0.6$. Option $\bar{4}.2554$ doesn't carry the $1$ in either step.
""", 2 * (a - 1) + b - 2, [2 * (a - 1) + b - 2 - 1, a - 1 + b - 2, 2 * (a - 1) + b - 2 - 2])

a = given(9, "0.9542")
q("hard", r"Each day, the water in a leaking tank falls to $0.9$ of what it was the day before. Given that $\log 9 = 0.9542$, find the logarithm of the fraction of the water that is left after $5$ days.",
  r"$\bar{1}.7710$", [r"$\bar{5}.7710$", r"$\bar{9}.7710$", "$9.7710$"], "A", r"""
The fraction left after $5$ days is $0.9^5$.

$\log 0.9 = \bar{1}.9542$, so multiply it by $5$:

- mantissa: $0.9542 \times 5 = 4.7710$. Write $0.7710$ and carry $+4$.
- characteristic: $-1 \times 5 + 4 = -1$

The logarithm is $\bar{1}.7710$. (The fraction is about $0.59$.)

Option $\bar{5}.7710$ forgets to carry the $4$. Option $\bar{9}.7710$ carries $-4$ instead of $+4$. Option $9.7710$ ignores the bar, $1.9542 \times 5$; a fraction less than $1$ can't have a positive logarithm.
""", 5 * (a - 1), [-5 + 5 * a - 4, -5 - 4 + 5 * a - 4, 5 * (1 + a)])

q("hard", r"Solve $\log_x 27 = \frac{3}{2}$.",
  "$9$", ["$18$", "$40.5$", "$3$"], "B", r"""
Change to index form:

$x^{\frac{3}{2}} = 27$

Raise both sides to the power $\frac{2}{3}$:

$x = 27^{\frac{2}{3}} = \left(\sqrt[3]{27}\right)^2 = 3^2 = 9$

**Check:** $9^{\frac{3}{2}} = \left(\sqrt{9}\right)^3 = 27$ ✓

Option $18$ divides $27$ by $\frac{3}{2}$. Option $40.5$ multiplies $27$ by $\frac{3}{2}$. Option $3$ is only the cube root of $27$, which still has to be squared.
""", round(27 ** (2 / 3)), [27 / F(3, 2), 27 * F(3, 2), 3])

paper.write(sys.argv[1])
