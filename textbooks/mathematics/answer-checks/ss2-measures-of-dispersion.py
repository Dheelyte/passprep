r"""SS2 Measures of dispersion questions (New General Mathematics SS2, Chapter 19).

Original questions that follow the chapter: range, deviation from the mean, variance and standard
deviation, and what they say about a set of data. None copy the book's examples or exercises.

Checks: see mcq.py. var() works out every variance from its definition.
Usage: python3 ss2-measures-of-dispersion.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from mcq import Paper

paper = Paper("Mathematics", "Statistics")
def q(diff, *rest, **kw): paper.q(diff, "Measures of dispersion", *rest, **kw)
def mean(d): return F(sum(d)) / len(d)
def dev(d): return [x - mean(d) for x in d]
def var(d): return sum(x * x for x in dev(d)) / len(d)
def sd(d): return math.sqrt(var(d))
def away(d): return sum(abs(x) for x in dev(d)) / len(d)   # the mean of the deviations without signs

# ======================= EASY =======================
d = [14, 9, 23, 17, 6, 20]
q("easy", "Find the range of the numbers $14, 9, 23, 17, 6, 20$.",
  "$17$", ["$23$", "$6$", "$29$"], "A", r"""
Range $=$ largest number $-$ smallest number

$= 23 - 6 = 17$

Option $23$ is only the largest number. Option $6$ subtracts the first number in the list from the last, $20 - 14$. Option $29$ adds the largest and the smallest numbers.
""", max(d) - min(d), [max(d), d[-1] - d[0], max(d) + min(d)])

q("easy", "The variance of a set of marks is $49$. Find the standard deviation.",
  "$7$", [r"$2\,401$", "$24.5$", "$49$"], "B", r"""
Standard deviation $= \sqrt{\text{variance}} = \sqrt{49} = 7$

Option $2\,401$ squares the variance instead of finding its square root. Option $24.5$ takes half of it. Option $49$ is the variance itself.
""", math.sqrt(49), [49**2, F(49, 2), 49])

d = [2, 5, 8, 11, 14]; assert mean(d) == 8
q("easy", "The mean of five numbers is $8$. What is the sum of the deviations of the five numbers from the mean?",
  "$0$", ["$40$", "$8$", "$1.6$"], "C", r"""
The deviations above the mean are positive, and those below it are negative. They always balance, so their sum is $0$.

For example, $2, 5, 8, 11, 14$ have a mean of $8$, and their deviations are $-6, -3, 0, 3, 6$.

Option $40$ is the sum of the five **numbers**, $5 \times 8$. Option $8$ is the mean. Option $1.6$ is $8 \div 5$.
""", sum(dev(d)), [sum(d), mean(d), mean(d) / 5])

d = [13, 17, 21, 25]
q("easy", "Find the deviation of $13$ from the mean of the numbers $13, 17, 21, 25$.",
  "$-6$", ["$6$", "$19$", "$-4$"], "D", r"""
Mean $= \dfrac{13 + 17 + 21 + 25}{4} = \dfrac{76}{4} = 19$

Deviation $=$ number $-$ mean $= 13 - 19 = -6$

Option $6$ loses the minus sign; $13$ is **below** the mean. Option $19$ is the mean. Option $-4$ is the difference between $13$ and the next number, $17$.
""", dev(d)[0], [-dev(d)[0], mean(d), 13 - 17])

q("easy", "The standard deviation of the masses of some eggs is $3.5$ g. Find the variance.",
  "$12.25$", ["$7$", "$1.87$", "$1.75$"], "A", r"""
The standard deviation is the square root of the variance, so

variance $= 3.5^2 = 3.5 \times 3.5 = 12.25$

Option $7$ doubles $3.5$ instead of squaring it. Option $1.87$ is the square root of $3.5$, which goes the wrong way. Option $1.75$ takes half of $3.5$.
""", F("3.5") ** 2, [2 * F("3.5"), math.sqrt(3.5), F("3.5") / 2], rounded=True)

a6, d6 = "The marks in Class Y are more spread out.", ["The marks in Class X are more spread out.", "Class Y did better than Class X.", "Class X has more students than Class Y."]
q("easy", "The marks of Class X and Class Y in a test have the same mean. The standard deviation is $4$ for Class X and $9$ for Class Y. Which statement is true?",
  a6, d6, "B", r"""
The standard deviation measures **spread**. Class Y has the larger one, so its marks are further from the mean: some are much higher and some are much lower.

Option "The marks in Class X are more spread out." is the wrong way round. Option "Class Y did better than Class X." can't be right, because the means are the same. Option "Class X has more students than Class Y." doesn't follow; the standard deviation says nothing about the number of students.
""", a6, d6, hand=True)

q("easy", "The range of a set of ages is $18$ years. The youngest person is $27$ years old. How old is the oldest?",
  "$45$ years", ["$9$ years", "$22.5$ years", "$36$ years"], "C", r"""
Range $=$ largest $-$ smallest:

$18 = \text{largest} - 27$

Largest $= 27 + 18 = 45$ years

Option $9$ years subtracts the range from the smallest age. Option $22.5$ years is halfway between $18$ and $27$. Option $36$ years adds only half of the range.
""", 27 + 18, [27 - 18, F(27 + 18, 2), 27 + 9])

d = [7] * 5
q("easy", "Five students all scored $7$ marks in a quiz. Find the standard deviation of their marks.",
  "$0$", ["$7$", "$1$", "$35$"], "D", r"""
The mean is $7$, and every mark is equal to the mean. All the deviations are $0$, so the variance is $0$ and the standard deviation is $0$.

The marks don't vary at all.

Option $7$ is the mean. Option $1$ is the number of different marks. Option $35$ is the total of the marks.
""", sd(d), [mean(d), len(set(d)), sum(d)])

# ======================= MEDIUM =======================
d = [3, 7, 8, 10, 12]
q("medium", "Find the variance of the numbers $3, 7, 8, 10, 12$.",
  "$9.2$", ["$46$", "$3.0$", "$2.4$"], "A", r"""
Mean $= \dfrac{40}{5} = 8$

- deviations: $-5, -1, 0, 2, 4$
- squares: $25, 1, 0, 4, 16$, with a sum of $46$

Variance $= \dfrac{46}{5} = 9.2$

Option $46$ forgets to divide by the number of values. Option $3.0$ is the standard deviation, $\sqrt{9.2}$. Option $2.4$ ignores the signs of the deviations instead of squaring them: $\frac{12}{5}$.
""", var(d), [var(d) * 5, sd(d), away(d)], rounded=True)

d = [3, 5, 5, 11]
q("medium", "Find the standard deviation of the numbers $3, 5, 5, 11$.",
  "$3$", ["$9$", "$6$", "$2.5$"], "B", r"""
Mean $= \dfrac{24}{4} = 6$

- deviations: $-3, -1, -1, 5$
- squares: $9, 1, 1, 25$, with a sum of $36$

Variance $= \dfrac{36}{4} = 9$

Standard deviation $= \sqrt{9} = 3$

Option $9$ is the variance; find its square root. Option $6$ is $\sqrt{36}$, which forgets to divide by $4$ (it is also the mean). Option $2.5$ ignores the signs of the deviations instead of squaring them: $\frac{10}{4}$.
""", sd(d), [var(d), math.sqrt(var(d) * 4), away(d)])

q("medium", "The squares of the deviations of $8$ numbers from their mean add up to $50$. Find the standard deviation of the numbers.",
  "$2.5$", ["$6.25$", "$7.07$", "$0.88$"], "C", r"""
Variance $= \dfrac{50}{8} = 6.25$

Standard deviation $= \sqrt{6.25} = 2.5$

Option $6.25$ is the variance. Option $7.07$ is $\sqrt{50}$, which forgets to divide by $8$. Option $0.88$ finds the square root first and then divides, $\sqrt{50} \div 8$.
""", math.sqrt(50 / 8), [50 / 8, math.sqrt(50), math.sqrt(50) / 8], rounded=True)

x = next(x for x in range(0, 60) if mean([17, 25, 19, 24, x]) == 20)
q("medium", "The mean of five numbers is $20$. The deviations of four of them from the mean are $-3$, $5$, $-1$ and $4$. Find the fifth number.",
  "$15$", ["$25$", "$-5$", "$20$"], "D", r"""
The deviations from the mean add up to $0$:

$-3 + 5 - 1 + 4 = 5$, so the fifth deviation is $-5$.

The fifth number is $20 - 5 = 15$.

**Check:** the numbers are $17, 25, 19, 24, 15$, and $\frac{100}{5} = 20$ ✓

Option $25$ uses a deviation of $+5$. Option $-5$ is the deviation, not the number. Option $20$ is the mean.
""", x, [20 + 5, x - 20, 20])

d = [2, 9, 13, 20]; assert sd(d) == sd([x + 5 for x in d])
q("medium", "The standard deviation of the marks in a test is $6$. The teacher adds $5$ marks to **every** student's mark. What is the new standard deviation?",
  "$6$", ["$11$", "$1$", "$30$"], "A", r"""
Every mark goes up by $5$, so the mean also goes up by $5$. The **deviations** from the mean don't change, so the standard deviation is still $6$.

Option $11$ adds the $5$ to the standard deviation; only the mean increases like that. Option $1$ subtracts it. Option $30$ multiplies by $5$, which would be right if every mark were multiplied by $5$.
""", 6, [6 + 5, 6 - 5, 6 * 5])

d = [2] * 3 + [4] * 4 + [6] * 3
q("medium", r"The table shows the number of goals scored by $10$ players. Find the variance." + "\n\n" + r"$\begin{array}{l|ccc} \text{Goals} & 2 & 4 & 6 \\ \hline \text{Players} & 3 & 4 & 3 \end{array}$",
  "$2.4$", ["$24$", "$2.7$", "$8$"], "B", r"""
Mean $= \dfrac{3 \times 2 + 4 \times 4 + 3 \times 6}{10} = \dfrac{40}{10} = 4$

The deviations are $-2$, $0$ and $2$. Multiply each **square** by its frequency:

$3 \times 4 + 4 \times 0 + 3 \times 4 = 24$

Variance $= \dfrac{24}{10} = 2.4$

Option $24$ forgets to divide by the number of players. Option $2.7$ ignores the frequencies: $\frac{4 + 0 + 4}{3}$. Option $8$ divides $24$ by the number of columns, $3$, instead of the number of players.
""", var(d), [var(d) * 10, var([2, 4, 6]), var(d) * 10 / 3], rounded=True)

d = [-4, 3, -7, 5, 1]
q("medium", r"The temperatures in a cold room on five days were $-4^\circ$C, $3^\circ$C, $-7^\circ$C, $5^\circ$C and $1^\circ$C. Find the range.",
  r"$12^\circ$C", [r"$-2^\circ$C", r"$5^\circ$C", r"$8^\circ$C"], "C", r"""
The highest temperature is $5^\circ$C and the lowest is $-7^\circ$C:

Range $= 5 - (-7) = 5 + 7 = 12^\circ$C

Option $-2^\circ$C uses $5 - 7$, which loses a minus sign; a range is never negative. Option $5^\circ$C subtracts the first temperature from the last, $1 - (-4)$. Option $8^\circ$C subtracts the lowest from the last, $1 - (-7)$.
""", max(d) - min(d), [5 - 7, d[-1] - d[0], d[-1] - min(d)])

d = [1, 3, 5, 7]; assert var(d) == 5
q("medium", "The variance of a set of numbers is $5$. Each number is multiplied by $2$. Find the variance of the new set.",
  "$20$", ["$10$", "$5$", "$7$"], "D", r"""
Every deviation from the mean is multiplied by $2$, so every **squared** deviation is multiplied by $2^2 = 4$:

new variance $= 4 \times 5 = 20$

For example, $1, 3, 5, 7$ has a variance of $5$, and $2, 6, 10, 14$ has a variance of $20$.

Option $10$ multiplies the variance by $2$; it is the standard deviation that is doubled. Option $5$ would be right if the same number were **added** each time. Option $7$ adds $2$ to the variance.
""", var([2 * x for x in d]), [2 * var(d), var(d), var(d) + 2])

x = next(x for x in range(21, 99) if max(8, 15, x, 11, 20) - 8 == 16)
q("medium", "The range of the numbers $8, 15, x, 11, 20$ is $16$, and $x$ is the largest number. Find $x$.",
  "$24$", ["$36$", "$4$", "$31$"], "A", r"""
$x$ is the largest number and $8$ is the smallest:

$x - 8 = 16$, so $x = 24$

Option $36$ adds the range to $20$, the largest of the other numbers, instead of the smallest. Option $4$ is the value of $x$ if it were the **smallest** number, $20 - 16$. Option $31$ adds the range to $15$, the number before $x$ in the list.
""", x, [20 + 16, 20 - 16, 15 + 16])

d = [11, 12, 13, 14, 15]
q("medium", "Find the standard deviation of the five consecutive whole numbers $11, 12, 13, 14, 15$.",
  r"$\sqrt{2}$", ["$2$", r"$\sqrt{10}$", r"$\frac{6}{5}$"], "B", r"""
The mean is the middle number, $13$.

- deviations: $-2, -1, 0, 1, 2$
- squares: $4, 1, 0, 1, 4$, with a sum of $10$

Variance $= \dfrac{10}{5} = 2$, so the standard deviation is $\sqrt{2}$.

Option $2$ is the variance. Option $\sqrt{10}$ forgets to divide by $5$. Option $\frac{6}{5}$ ignores the signs of the deviations instead of squaring them.
""", sd(d), [var(d), math.sqrt(var(d) * 5), away(d)])

q("medium", "The lowest mark in a class is $32$ and the highest is $71$. A new student joins the class and scores $25$. Find the new range.",
  "$46$", ["$39$", "$7$", "$96$"], "C", r"""
$25$ is lower than $32$, so it is the new lowest mark. The highest is still $71$:

new range $= 71 - 25 = 46$

Option $39$ is the old range, $71 - 32$. Option $7$ is how much lower the new mark is, $32 - 25$. Option $96$ adds $71$ and $25$.
""", max(32, 71, 25) - min(32, 71, 25), [71 - 32, 32 - 25, 71 + 25])

# ======================= HARD =======================
x = next(x for x in range(0, 60) if mean([2, 5, x, 9]) == 6); d = [2, 5, x, 9]
q("hard", "The mean of the numbers $2, 5, x, 9$ is $6$. Find the variance.",
  "$7.5$", ["$8$", "$30$", "$2.5$"], "D", r"""
First find $x$. The sum is $4 \times 6 = 24$, so

$x = 24 - (2 + 5 + 9) = 8$

- deviations: $-4, -1, 2, 3$
- squares: $16, 1, 4, 9$, with a sum of $30$

Variance $= \dfrac{30}{4} = 7.5$

Option $8$ is the value of $x$. Option $30$ forgets to divide by $4$. Option $2.5$ ignores the signs of the deviations instead of squaring them: $\frac{10}{4}$.
""", var(d), [x, var(d) * 4, away(d)])

d = [17, 20, 23]
q("hard", "Find the standard deviation of the three numbers $x - 3$, $x$ and $x + 3$.",
  r"$\sqrt{6}$", ["$6$", "$3$", "$2$"], "A", r"""
Mean $= \dfrac{(x - 3) + x + (x + 3)}{3} = \dfrac{3x}{3} = x$

The deviations are $-3$, $0$ and $3$, whatever the value of $x$ is.

Variance $= \dfrac{9 + 0 + 9}{3} = 6$, so the standard deviation is $\sqrt{6}$.

Option $6$ is the variance. Option $3$ is the difference between one number and the next. Option $2$ ignores the signs of the deviations instead of squaring them: $\frac{3 + 0 + 3}{3}$.
""", sd(d), [var(d), 20 - 17, away(d)])

big = next(b for b in range(13, 60) if var([24 - b, b]) == 25)
q("hard", "Two numbers have a mean of $12$ and a standard deviation of $5$. Find the larger number.",
  "$17$", ["$22$", "$7$", "$37$"], "B", r"""
The mean is halfway between the two numbers. Let them be $12 - k$ and $12 + k$:

Variance $= \dfrac{(-k)^2 + k^2}{2} = k^2$, so the standard deviation is $k$.

$k = 5$, and the numbers are $7$ and $17$. The larger is $17$.

Option $22$ adds $5$ twice. Option $7$ is the smaller number. Option $37$ adds the variance, $25$, instead of the standard deviation.
""", big, [12 + 2 * 5, 24 - big, 12 + 25])

p = next(p for p in range(5, 99) if var([4, 4, p, p]) == 9)
q("hard", "The standard deviation of the numbers $4, 4, p, p$ is $3$, and $p$ is greater than $4$. Find $p$.",
  "$10$", ["$7$", "$22$", "$13$"], "C", r"""
The mean is halfway between $4$ and $p$, so all four numbers are the **same distance** from it. That distance is the standard deviation, $3$.

The mean is $4 + 3 = 7$, and $p = 7 + 3 = 10$.

**Check:** the deviations are $-3, -3, 3, 3$, the variance is $\frac{36}{4} = 9$, and $\sqrt{9} = 3$ ✓

Option $7$ is the mean. Option $22$ uses the variance, $9$, as the distance: $4 + 9 + 9$. Option $13$ adds the variance once: $4 + 9$.
""", p, [mean([4, 4, p, p]), 4 + 9 + 9, 4 + 9])

d = [3, 8, 8, 8, 13]; assert mean(d) == 8 and var(d) == 10
q("hard", "Five numbers have a mean of $8$ and a variance of $10$. One of the numbers is $8$. If this number is removed, find the variance of the other four.",
  "$12.5$", ["$10$", "$8$", "$2$"], "D", r"""
The number removed is equal to the mean, so the mean of the other four is still $8$.

The sum of the squared deviations is $5 \times 10 = 50$. The deviation of the number removed is $0$, so the sum is still $50$:

new variance $= \dfrac{50}{4} = 12.5$

Option $10$ takes the variance as unchanged, but the $50$ is now shared by $4$ numbers, not $5$. Option $8$ multiplies by $\frac{4}{5}$ instead of $\frac{5}{4}$. Option $2$ subtracts the number from the variance.
""", var([3, 8, 8, 13]), [var(d), var(d) * F(4, 5), var(d) - 8])

d = [6, 9, 12, 13, 15]; m, s = mean(d), sd(d)
q("hard", "How many of the numbers $6, 9, 12, 13, 15$ are within one standard deviation of the mean?",
  "$3$", ["$5$", "$2$", "$1$"], "A", r"""
Mean $= \dfrac{55}{5} = 11$

The deviations are $-5, -2, 1, 2, 4$, and their squares add up to $25 + 4 + 1 + 4 + 16 = 50$.

Variance $= \dfrac{50}{5} = 10$, and the standard deviation is $\sqrt{10} \approx 3.16$.

The deviations smaller than $3.16$ are $-2$, $1$ and $2$, so the numbers are $9$, $12$ and $13$: **three** numbers.

Option $5$ uses the variance, $10$, instead of the standard deviation. Option $2$ counts the numbers that are **outside**, $6$ and $15$. Option $1$ counts only the number within $1$ unit of the mean, $12$.
""", sum(abs(x - m) < s for x in d), [sum(abs(x - m) < var(d) for x in d), sum(abs(x - m) > s for x in d), sum(abs(x - m) <= 1 for x in d)])

d = [20, 30]; assert sd(d) == 5
q("hard", r"The standard deviation of some temperatures is $5^\circ$C. They are changed to degrees Fahrenheit with the rule $F = 1.8C + 32$. Find the standard deviation in degrees Fahrenheit.",
  "$9$", ["$41$", "$37$", "$5$"], "B", r"""
- Adding $32$ to every temperature does not change the deviations from the mean.
- Multiplying by $1.8$ multiplies every deviation by $1.8$.

New standard deviation $= 1.8 \times 5 = 9$

Option $41$ uses the whole rule, $1.8 \times 5 + 32$; that changes a **temperature**, not a spread. Option $37$ only adds the $32$. Option $5$ takes the standard deviation as unchanged.
""", sd([F(9, 5) * x + 32 for x in d]), [F(9, 5) * 5 + 32, 5 + 32, 5])

paper.write(sys.argv[1])
