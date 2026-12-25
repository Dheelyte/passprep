r"""SS3 Mean and standard deviation questions (New General Mathematics SS3, Chapter 12).

Original questions that follow the chapter: mean deviation, variance and standard deviation from lists, frequency tables and grouped data,
and the use of a working mean.
None copy the book's examples or exercises, and none repeat earlier questions.

Checks: see mcq.py.
Usage: python3 ss3-mean-and-standard-deviation.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from math import sqrt
from mcq import Paper

paper = Paper("Mathematics", "Statistics")
def q(diff, *rest, sub="Measures of dispersion", **kw): paper.q(diff, sub, *rest, **kw)
MEAN = "Mean, median and mode"

def spread(xs, fs): return [F(x) for x, f in zip(xs, fs) for _ in range(f)]
def mean(v): return F(sum(v)) / len(v)
def var(v): m = mean(v); return sum((x - m) ** 2 for x in v) / len(v)
def sd(v): return sqrt(var(v))
def md(v): m = mean(v); return sum(abs(x - m) for x in v) / len(v)
def table(name, xs, fs, last="Frequency"):
    return (r"$\begin{array}{l|" + "c" * len(xs) + r"} \text{" + name + "} & " + " & ".join(map(str, xs)) + r" \\ \hline \text{" + last + "} & " + " & ".join(map(str, fs)) + r" \end{array}$")

# ======================= EASY =======================
v = [2, 5, 6, 11]
q("easy", "Find the **mean deviation** of the numbers $2, 5, 6, 11$.",
  "$2.5$", ["$10$", "$0$", "$6$"], "A", r"""
Mean: $\dfrac{2 + 5 + 6 + 11}{4} = \dfrac{24}{4} = 6$

Deviations from the mean, without their signs: $4, 1, 0, 5$

Mean deviation: $\dfrac{4 + 1 + 0 + 5}{4} = \dfrac{10}{4} = 2.5$

Option $10$ forgets to divide by $4$. Option $0$ keeps the signs, so the deviations cancel. Option $6$ is the mean of the numbers.
""", md(v), [sum(abs(x - 6) for x in v), sum(x - 6 for x in v), mean(v)])

d = [-4, -1, 0, 2, 3]
q("easy", "The deviations of five numbers from their mean are $-4, -1, 0, 2, 3$. Find the mean deviation.",
  "$2$", ["$0$", "$2.5$", "$10$"], "B", r"""
Ignore the signs and find the mean:

$\dfrac{4 + 1 + 0 + 2 + 3}{5} = \dfrac{10}{5} = 2$

Option $0$ keeps the signs; the deviations from the mean always add up to $0$. Option $2.5$ divides by $4$ and leaves out the deviation of $0$, which still counts. Option $10$ forgets to divide.
""", md([x + 20 for x in d]), [0, F(10, 4), 10])

q("easy", "To find the standard deviation of grouped data, each class interval is replaced by its mid-value. What is the mid-value of the interval $35$–$44$?",
  "$39.5$", ["$35$", "$44$", "$40$"], "C", r"""
The mid-value is halfway between the two ends:

$\dfrac{35 + 44}{2} = \dfrac{79}{2} = 39.5$

Option $35$ is the lower end. Option $44$ is the upper end. Option $40$ rounds the mid-value, which makes the answer less accurate.
""", mean(list(range(35, 45))), [35, 44, 40])

q("easy", r"For a frequency distribution, $\sum f = 20$ and $\sum fd^2 = 180$, where $d$ is the deviation from the mean. Find the standard deviation.",
  "$3$", ["$9$", r"$\sqrt{180}$", "$4.5$"], "D", r"""
Standard deviation $= \sqrt{\dfrac{\sum fd^2}{\sum f}} = \sqrt{\dfrac{180}{20}} = \sqrt{9} = 3$

Option $9$ is the variance. Option $\sqrt{180}$ forgets to divide by $20$. Option $4.5$ halves $9$ instead of finding its square root.
""", sd([7 - 3] * 10 + [7 + 3] * 10), [9, sqrt(180), F(9, 2)])

xs, fs = [1, 2, 3, 4], [2, 3, 1, 4]
q("easy", "The table shows the scores of $10$ students in a quiz. Find the mean score.\n\n" + table("Score", xs, fs),
  "$2.7$", ["$2.5$", "$6.75$", "$4$"], "A", r"""
Multiply each score by its frequency, and add:

$1 \times 2 + 2 \times 3 + 3 \times 1 + 4 \times 4 = 2 + 6 + 3 + 16 = 27$

Mean: $\dfrac{27}{10} = 2.7$

Option $2.5$ is the mean of $1, 2, 3, 4$, without the frequencies. Option $6.75$ divides $27$ by $4$, the number of different scores. Option $4$ is the mode.
""", mean(spread(xs, fs)), [mean(xs), F(27, 4), 4], sub=MEAN)

four = {"$4, 5, 5, 6$": [4, 5, 5, 6], "$1, 5, 5, 9$": [1, 5, 5, 9], "$3, 5, 5, 7$": [3, 5, 5, 7], "$5, 5, 5, 5$": [5, 5, 5, 5]}
q("easy", "All these sets of numbers have a mean of $5$. Which set has the **greatest** standard deviation?",
  "$1, 5, 5, 9$", ["$4, 5, 5, 6$", "$3, 5, 5, 7$", "$5, 5, 5, 5$"], "B", r"""
The standard deviation shows how far the numbers spread from the mean. The numbers in $1, 5, 5, 9$ go furthest from $5$: the deviations are $-4, 0, 0, 4$.

- Option $4, 5, 5, 6$ has small deviations of $-1$ and $1$.
- Option $3, 5, 5, 7$ has deviations of $-2$ and $2$.
- Option $5, 5, 5, 5$ has no spread, so its standard deviation is $0$.
""", max(four, key=lambda k: var(four[k])), ["$4, 5, 5, 6$", "$3, 5, 5, 7$", "$5, 5, 5, 5$"])

q("easy", "To make a calculation easier, $50$ is subtracted from every number in a set. The standard deviation of the new numbers is $6$. What is the standard deviation of the **original** numbers?",
  "$6$", ["$56$", "$44$", "$36$"], "C", r"""
Subtracting $50$ moves every number by the same amount, so the mean moves by $50$ too. The distances from the mean don't change, and the standard deviation stays $6$.

Option $56$ adds $50$ back, which is right for the mean but not for the standard deviation. Option $44$ subtracts $6$ from $50$. Option $36$ is the variance.
""", round(sd([50 + 100 - 6, 50 + 100 + 6]), 9), [56, 44, 36])

q("easy", r"For a set of numbers, the mean is $6$ and the mean of the **squares** of the numbers is $40$. Find the variance.",
  "$4$", ["$34$", "$2$", "$76$"], "D", r"""
Variance $=$ (mean of the squares) $-$ (mean)$^2$

$= 40 - 6^2 = 40 - 36 = 4$

Option $34$ subtracts $6$ instead of $6^2$. Option $2$ is the standard deviation. Option $76$ adds $36$ instead of subtracting it.
""", next(var(v) for v in ([6 - k, 6 + k] for k in range(20)) if mean([x * x for x in v]) == 40), [40 - 6, 2, 40 + 36])

# ======================= MEDIUM =======================
xs, fs = [0, 1, 2, 3, 4], [1, 2, 4, 2, 1]
q("medium", "The table shows the number of books read by $10$ students in a month. Find the mean deviation.\n\n" + table("Books", xs, fs, "Students"),
  "$0.8$", ["$1.2$", "$0$", "$8$"], "A", r"""
Mean: $\dfrac{0 + 2 + 8 + 6 + 4}{10} = \dfrac{20}{10} = 2$

Multiply each deviation (without its sign) by its frequency:

$1 \times 2 + 2 \times 1 + 4 \times 0 + 2 \times 1 + 1 \times 2 = 8$

Mean deviation: $\dfrac{8}{10} = 0.8$

Option $1.2$ leaves out the frequencies: $\frac{2 + 1 + 0 + 1 + 2}{5}$. Option $0$ keeps the signs of the deviations. Option $8$ forgets to divide by $10$.
""", md(spread(xs, fs)), [md(xs), 0, 8])

xs, fs = [5, 9, 13], [1, 6, 1]
q("medium", "Find the standard deviation of this distribution.\n\n" + table("Score", xs, fs),
  "$2$", ["$4$", "$1$", "$32$"], "B", r"""
Mean: $\dfrac{5 + 54 + 13}{8} = \dfrac{72}{8} = 9$

$\sum fd^2 = 1 \times (-4)^2 + 6 \times 0^2 + 1 \times 4^2 = 32$

Standard deviation: $\sqrt{\dfrac{32}{8}} = \sqrt{4} = 2$

Option $4$ is the variance. Option $1$ is the mean deviation, $\frac{4 + 0 + 4}{8}$. Option $32$ is only $\sum fd^2$.
""", sd(spread(xs, fs)), [4, md(spread(xs, fs)), 32])

q("medium", "Some marks are measured from a **working mean** of $50$. The mean of the deviations from $50$ is $-2.4$. Find the true mean of the marks.",
  "$47.6$", ["$52.4$", "$-2.4$", "$50$"], "C", r"""
True mean $=$ working mean $+$ mean of the deviations

$= 50 + (-2.4) = 47.6$

The mean deviation from $50$ is negative, so the true mean is **below** $50$.

Option $52.4$ adds $2.4$ instead of subtracting it. Option $-2.4$ is only the mean of the deviations. Option $50$ is the working mean, which is just a guess.
""", mean([50 + x for x in (F(-34, 10), F(-14, 10))]), [F("52.4"), F("-2.4"), 50], sub=MEAN)

# 20 deviations from the working mean that fit the totals: ten of -1 and ten of 5
dd = [-1] * 10 + [5] * 10; assert (sum(dd), sum(x * x for x in dd)) == (40, 260)
q("medium", r"A working mean is used for $20$ marks. If $d$ is the deviation of a mark from the working mean, then $\sum fd = 40$ and $\sum fd^2 = 260$. Find the standard deviation of the marks.",
  "$3$", ["$9$", r"$\sqrt{13}$", r"$\sqrt{11}$"], "D", r"""
Variance $= \dfrac{\sum fd^2}{\sum f} - \left(\dfrac{\sum fd}{\sum f}\right)^2 = \dfrac{260}{20} - \left(\dfrac{40}{20}\right)^2 = 13 - 4 = 9$

Standard deviation: $\sqrt{9} = 3$

Option $9$ is the variance. Option $\sqrt{13}$ forgets to subtract $2^2$. Option $\sqrt{11}$ subtracts $2$ without squaring it.
""", sd([70 + x for x in dd]), [9, sqrt(13), sqrt(11)])

mids, fs = [3, 8, 13], [2, 6, 2]
q("medium", "The table shows the ages, in years, of $10$ trees in a school. Use the mid-values of the intervals to find the **variance**.\n\n" + table("Age", ["1–5", "6–10", "11–15"], fs, "Trees").replace("1–5", r"\text{1–5}", 1).replace("6–10", r"\text{6–10}").replace("11–15", r"\text{11–15}"),
  "$10$", [r"$\sqrt{10}$", r"$\frac{50}{3}$", "$2$"], "A", r"""
The mid-values are $3$, $8$ and $13$.

Mean: $\dfrac{2 \times 3 + 6 \times 8 + 2 \times 13}{10} = \dfrac{80}{10} = 8$

Variance: $\dfrac{2 \times (-5)^2 + 6 \times 0^2 + 2 \times 5^2}{10} = \dfrac{100}{10} = 10$

Option $\sqrt{10}$ is the standard deviation. Option $\frac{50}{3}$ leaves out the frequencies. Option $2$ is the mean deviation, $\frac{10 + 0 + 10}{10}$.
""", var(spread(mids, fs)), [sqrt(10), var(mids), md(spread(mids, fs))])

mids, fs = [12, 17, 22, 27], [2, 3, 3, 2]
q("medium", "The masses of $10$ parcels, in kg, are grouped in the table. Their mean is $19.5$ kg. Use mid-values to find the mean deviation.\n\n" + r"$\begin{array}{l|cccc} \text{Mass} & \text{10–14} & \text{15–19} & \text{20–24} & \text{25–29} \\ \hline \text{Parcels} & 2 & 3 & 3 & 2 \end{array}$",
  "$4.5$ kg", ["$5$ kg", "$19.5$ kg", "$45$ kg"], "B", r"""
The mid-values are $12, 17, 22, 27$. Their distances from $19.5$ are $7.5, 2.5, 2.5, 7.5$.

Multiply by the frequencies:

$2 \times 7.5 + 3 \times 2.5 + 3 \times 2.5 + 2 \times 7.5 = 15 + 7.5 + 7.5 + 15 = 45$

Mean deviation: $\dfrac{45}{10} = 4.5$ kg

Option $5$ kg leaves out the frequencies. Option $19.5$ kg is the mean. Option $45$ kg forgets to divide by $10$.
""", md(spread(mids, fs)), [md(mids), mean(spread(mids, fs)), 45])

v = [F(0), F("4.4")]; assert md(v) == F("2.2")
q("medium", "The mean deviation of a set of numbers is $2.2$. Every number is multiplied by $3$. Find the new mean deviation.",
  "$6.6$", ["$2.2$", "$19.8$", "$5.2$"], "C", r"""
Every number and the mean become $3$ times as large, so every distance from the mean is $3$ times as large:

$3 \times 2.2 = 6.6$

Option $2.2$ doesn't change it; that is right for adding a number, not for multiplying. Option $19.8$ multiplies by $3^2$, which is right for the **variance**. Option $5.2$ adds $3$.
""", md([3 * x for x in v]), [F("2.2"), F("19.8"), F("5.2")])

v = [100 - 3, 100 - 1, 100 + 1, 100 + 3]
q("medium", "Find the mean deviation of the four numbers $k - 3$, $k - 1$, $k + 1$ and $k + 3$.",
  "$2$", ["$0$", r"$\sqrt{5}$", "$8$"], "D", r"""
The numbers add up to $4k$, so their mean is $k$.

The deviations, without their signs, are $3, 1, 1, 3$:

$\dfrac{3 + 1 + 1 + 3}{4} = \dfrac{8}{4} = 2$

Option $0$ keeps the signs. Option $\sqrt{5}$ is the standard deviation, $\sqrt{\frac{9 + 1 + 1 + 9}{4}}$. Option $8$ forgets to divide by $4$.
""", md(v), [0, sd(v), 8])

q("medium", "The marks in a test have a mean of $52$ and a standard deviation of $8$. Bisi's mark is $1.5$ standard deviations **above** the mean. What is Bisi's mark?",
  "$64$", ["$60$", "$53.5$", "$40$"], "A", r"""
$1.5$ standard deviations is $1.5 \times 8 = 12$ marks.

Bisi's mark: $52 + 12 = 64$

Option $60$ adds only one standard deviation. Option $53.5$ adds $1.5$ marks. Option $40$ is $1.5$ standard deviations **below** the mean.
""", next(x for x in range(101) if F(x - 52, 8) == F(3, 2)), [60, F("53.5"), 40])

xs, fs = [0, 1, 2, 3], [4, 2, 2, 2]
q("medium", "The table shows the goals scored by a team in $10$ matches. Find the **variance**.\n\n" + table("Goals", xs, fs, "Matches"),
  "$1.36$", ["$2.8$", "$1.6$", "$1.25$"], "B", r"""
Mean: $\dfrac{0 + 2 + 4 + 6}{10} = 1.2$

Mean of the squares: $\dfrac{0 + 2 \times 1 + 2 \times 4 + 2 \times 9}{10} = \dfrac{28}{10} = 2.8$

Variance: $2.8 - 1.2^2 = 2.8 - 1.44 = 1.36$

Option $2.8$ forgets to subtract the square of the mean. Option $1.6$ subtracts $1.2$ without squaring it. Option $1.25$ is the variance of $0, 1, 2, 3$, without the frequencies.
""", var(spread(xs, fs)), [F("2.8"), F("1.6"), var(xs)])

mids, fs = [52, 57, 62, 67], [1, 3, 4, 2]
q("medium", "The heights of $10$ young plants, in cm, are grouped in the table. Use a working mean of $62$ to find the mean height.\n\n" + r"$\begin{array}{l|cccc} \text{Height} & \text{50–54} & \text{55–59} & \text{60–64} & \text{65–69} \\ \hline \text{Plants} & 1 & 3 & 4 & 2 \end{array}$",
  "$60.5$ cm", ["$63.5$ cm", "$62$ cm", "$47$ cm"], "C", r"""
The mid-values are $52, 57, 62, 67$. Their deviations from $62$ are $-10, -5, 0, 5$.

$\sum fd = 1 \times (-10) + 3 \times (-5) + 4 \times 0 + 2 \times 5 = -15$

Mean: $62 + \dfrac{-15}{10} = 62 - 1.5 = 60.5$ cm

Option $63.5$ cm adds $1.5$ instead of subtracting it. Option $62$ cm is the working mean. Option $47$ cm forgets to divide $15$ by $10$.
""", mean(spread(mids, fs)), [F("63.5"), 62, 62 - 15], sub=MEAN)

# ======================= HARD =======================
mids, fs = [F("24.5"), F("34.5"), F("44.5")], [1, 6, 1]
q("hard", "The marks of $8$ students are grouped in the table. Use mid-values to find the standard deviation.\n\n" + r"$\begin{array}{l|ccc} \text{Mark} & \text{20–29} & \text{30–39} & \text{40–49} \\ \hline \text{Students} & 1 & 6 & 1 \end{array}$",
  "$5$", ["$25$", "$2.5$", "$10$"], "D", r"""
The mid-values are $24.5, 34.5, 44.5$. Use a working mean of $34.5$, so the deviations are $-10, 0, 10$:

$\sum fd = -10 + 0 + 10 = 0$, so the true mean is also $34.5$

$\sum fd^2 = 100 + 0 + 100 = 200$

Standard deviation: $\sqrt{\dfrac{200}{8}} = \sqrt{25} = 5$

Option $25$ is the variance. Option $2.5$ is the mean deviation, $\frac{10 + 0 + 10}{8}$. Option $10$ is the width of a class.
""", sd(spread(mids, fs)), [25, md(spread(mids, fs)), 10])

a, b = [9, 9, 11, 11], [7, 7, 7, 13, 13, 13]
assert (mean(a), sd(a), mean(b), sd(b)) == (10, 1, 10, 3)
q("hard", "Four numbers have a mean of $10$ and a standard deviation of $1$. Six other numbers have a mean of $10$ and a standard deviation of $3$. Find the **variance** of all ten numbers together.",
  "$5.8$", ["$5$", "$4$", "$10$"], "A", r"""
Both sets have the same mean, so the mean of all ten numbers is also $10$. Add the squares of the deviations:

- four numbers: $4 \times 1^2 = 4$
- six numbers: $6 \times 3^2 = 54$

Variance: $\dfrac{4 + 54}{10} = \dfrac{58}{10} = 5.8$

Option $5$ is the mean of the two variances, $\frac{1 + 9}{2}$, which ignores the different sizes of the sets. Option $4$ squares the mean of the two standard deviations, $2^2$. Option $10$ adds the two variances.
""", var(a + b), [F(1 + 9, 2), 4, 10])

q("hard", "The variance of this distribution is $2$. Find $k$.\n\n" + table("Score", [2, 4, 6], ["3", "k", "3"]),
  "$6$", ["$12$", "$0$", "$42$"], "B", r"""
The table is symmetrical, so the mean is $4$ and the deviations are $-2, 0, 2$.

$\sum fd^2 = 3 \times 4 + k \times 0 + 3 \times 4 = 24$

$\dfrac{24}{6 + k} = 2$

$6 + k = 12$, so $k = 6$

Option $12$ is the total frequency. Option $0$ forgets to square the deviations: $\frac{12}{6 + k} = 2$. Option $42$ multiplies $24$ by $2$ instead of dividing.
""", next(k for k in range(100) if var(spread([2, 4, 6], [3, k, 3])) == 2), [12, 0, 24 * 2 - 6])

v = [5, 5, 7, 9, 9]; v = next([7 - a, 7 - b, 7, 7 + b, 7 + a] for a in range(9) for b in range(9) if 2 * (a * a + b * b) == 5 * 4 and a > b)
q("hard", "Five numbers have a mean of $7$ and a standard deviation of $2$. Find the sum of the **squares** of the numbers.",
  "$265$", ["$245$", "$20$", "$255$"], "C", r"""
Variance $=$ (mean of the squares) $-$ (mean)$^2$

$4 = \dfrac{\sum x^2}{5} - 49$

$\dfrac{\sum x^2}{5} = 53$

$\sum x^2 = 5 \times 53 = 265$

Option $245$ leaves out the variance: $5 \times 49$. Option $20$ is the sum of the squares of the **deviations**, $5 \times 4$. Option $255$ uses $2$ instead of $2^2$: $5 \times 51$.
""", sum(x * x for x in v), [5 * 49, 5 * 4, 5 * 51])

y = next(y for y in range(100) if mean([4, 10, y, 14]) == 9)
q("hard", "The mean of the numbers $4, 10, y, 14$ is $9$. Find their mean deviation.",
  "$3$", ["$8$", "$12$", "$0$"], "D", r"""
The total is $4 \times 9 = 36$, so $y = 36 - 4 - 10 - 14 = 8$.

Deviations from $9$, without their signs: $5, 1, 1, 5$

Mean deviation: $\dfrac{5 + 1 + 1 + 5}{4} = \dfrac{12}{4} = 3$

Option $8$ is the value of $y$. Option $12$ forgets to divide by $4$. Option $0$ keeps the signs of the deviations.
""", md([4, 10, y, 14]), [y, 12, 0])

marks = [26, 34]; new = [2 * x + 5 for x in marks]; assert (mean(marks), sd(marks)) == (30, 4)
q("hard", "The marks in a test have a mean of $30$ and a standard deviation of $4$. The teacher **doubles** every mark and then **adds $5$**. A student's old mark was $38$. How many standard deviations above the **new** mean is the student's new mark?",
  "$2$", ["$4$", r"$\frac{16}{13}$", "$16$"], "A", r"""
- New mean: $2 \times 30 + 5 = 65$
- New standard deviation: $2 \times 4 = 8$ (adding $5$ doesn't change the spread)
- New mark: $2 \times 38 + 5 = 81$

$\dfrac{81 - 65}{8} = \dfrac{16}{8} = 2$

(It is the same as before: $\frac{38 - 30}{4} = 2$.)

Option $4$ divides $16$ by the old standard deviation. Option $\frac{16}{13}$ adds $5$ to the standard deviation as well. Option $16$ is the number of marks above the mean.
""", round(float(2 * 38 + 5 - mean(new)) / sd(new), 9), [F(16, 4), F(16, 13), 16])

q("hard", "The standard deviation of the numbers $5, 5, 5, 5, y$ is $4$, and $y$ is greater than $5$. Find $y$.",
  "$15$", ["$9$", "$10$", "$21$"], "B", r"""
Subtract $5$ from every number. This doesn't change the standard deviation. The numbers become $0, 0, 0, 0, t$, where $t = y - 5$.

- Mean: $\dfrac{t}{5}$
- Mean of the squares: $\dfrac{t^2}{5}$

Variance: $\dfrac{t^2}{5} - \dfrac{t^2}{25} = \dfrac{4t^2}{25} = 16$

$t^2 = 100$, so $t = 10$ and $y = 15$

Option $9$ adds the standard deviation to $5$. Option $10$ is the value of $t$. Option $21$ adds the variance, $16$, to $5$.
""", next(y for y in range(6, 200) if var([5, 5, 5, 5, y]) == 16), [5 + 4, 10, 5 + 16])

paper.write(sys.argv[1])
