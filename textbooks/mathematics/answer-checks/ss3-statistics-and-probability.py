r"""SS3 Statistics and probability (revision) questions (New General Mathematics SS3, Chapter 18).

Original questions that follow the chapter: mixed exam-style questions on charts, averages, quartiles, spread, probability
and simple counting. Tables are written inside the question.
None copy the book's examples or exercises, and none repeat earlier questions.

Checks: see mcq.py.
Usage: python3 ss3-statistics-and-probability.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from itertools import combinations, permutations, product
from mcq import Paper

paper = Paper("Mathematics", "Statistics")
q = paper.q
FD, MM, CF, DS = "Frequency distribution and charts", "Mean, median and mode", "Cumulative frequency and quartiles", "Measures of dispersion"
EP, AM, PC = ("Probability / " + s for s in ("Experimental and theoretical probability", "Addition and multiplication of probabilities", "Permutation and combination"))
def P(outcomes, ok): outcomes = list(outcomes); return F(sum(map(bool, map(ok, outcomes))), len(outcomes))
die = range(1, 7)

# ======================= EASY =======================
q("easy", EP, "A letter is picked at random from the word STATISTICS. Find the probability that it is S.",
  r"$\frac{3}{10}$", [r"$\frac{1}{5}$", r"$\frac{3}{7}$", r"$\frac{1}{10}$"], "A", r"""
The word has $10$ letters, and $3$ of them are S:

P(S) $= \dfrac{3}{10}$

Option $\frac{1}{5}$ counts each **different** letter only once: S, T, A, I, C. Option $\frac{3}{7}$ compares S with the other $7$ letters instead of all $10$. Option $\frac{1}{10}$ counts S only once.
""", P("STATISTICS", lambda c: c == "S"), [F(1, len(set("STATISTICS"))), F(3, 7), F(1, 10)])

pack = [(s, v) for s in "HDCS" for v in range(1, 14)]
q("easy", EP, "One card is picked at random from a pack of $52$ playing cards. Find the probability that it is a **red king**.",
  r"$\frac{1}{26}$", [r"$\frac{1}{13}$", r"$\frac{1}{2}$", r"$\frac{1}{52}$"], "B", r"""
There are $4$ kings. Two of them are red: the king of hearts and the king of diamonds.

$\dfrac{2}{52} = \dfrac{1}{26}$

Option $\frac{1}{13}$ counts all $4$ kings. Option $\frac{1}{2}$ counts all the red cards. Option $\frac{1}{52}$ counts only one card.
""", P(pack, lambda c: c[0] in "HD" and c[1] == 13), [P(pack, lambda c: c[1] == 13), P(pack, lambda c: c[0] in "HD"), F(1, 52)])

q("easy", CF, "$160$ students took a test. About how many of them scored **more** than the upper quartile?",
  "$40$", ["$120$", "$80$", "$25$"], "C", r"""
Three-quarters of the students score up to the upper quartile, so one-quarter score more than it:

$\dfrac{1}{4} \times 160 = 40$

Option $120$ is the number who scored up to the upper quartile. Option $80$ is the number above the **median**. Option $25$ is the percentage, not the number of students.
""", 160 - F(3, 4) * 160, [120, 80, 25])

freq = [8, 9, 7, 10, 6]
q("easy", EP, r"""A die is thrown $50$ times. The table shows how many times each of the numbers $1$ to $5$ came up. Find the experimental probability of getting a **six**.

$\begin{array}{l|ccccc} \text{Number} & 1 & 2 & 3 & 4 & 5 \\ \hline \text{Frequency} & 8 & 9 & 7 & 10 & 6 \end{array}$""",
  r"$\frac{1}{5}$", [r"$\frac{1}{6}$", r"$\frac{4}{5}$", r"$\frac{1}{4}$"], "D", r"""
The numbers $1$ to $5$ came up $8 + 9 + 7 + 10 + 6 = 40$ times, so a six came up $50 - 40 = 10$ times.

$\dfrac{10}{50} = \dfrac{1}{5}$

Option $\frac{1}{6}$ is the **theoretical** probability for a fair die. Option $\frac{4}{5}$ is the probability of **not** getting a six. Option $\frac{1}{4}$ divides $10$ by $40$ instead of $50$.
""", F(50 - sum(freq), 50), [F(1, 6), F(40, 50), F(10, 40)])

q("easy", PC, "In how many different orders can $4$ students stand in a line?",
  "$24$", ["$4$", "$10$", "$16$"], "A", r"""
- Any of the $4$ students can be first.
- Then any of the other $3$ can be second.
- Then $2$ students are left for third place, and $1$ for the last.

$4 \times 3 \times 2 \times 1 = 24$

Option $4$ counts only the first place. Option $10$ adds the numbers instead of multiplying them. Option $16$ is $4 \times 4$.
""", len(list(permutations(range(4)))), [4, 4 + 3 + 2 + 1, 4 * 4])

q("easy", EP, "A number is picked at random from the whole numbers $1$ to $25$. Find the probability that it is a perfect square.",
  r"$\frac{1}{5}$", [r"$\frac{4}{25}$", r"$\frac{4}{5}$", r"$\frac{1}{25}$"], "B", r"""
The perfect squares are $1, 4, 9, 16, 25$. There are $5$ of them:

$\dfrac{5}{25} = \dfrac{1}{5}$

Option $\frac{4}{25}$ forgets that $1$ is a perfect square. Option $\frac{4}{5}$ is the probability that the number is **not** a perfect square. Option $\frac{1}{25}$ counts only one number.
""", P(range(1, 26), lambda n: math.isqrt(n) ** 2 == n), [F(4, 25), F(20, 25), F(1, 25)])

q("easy", AM, "A team can win, draw or lose a match. The probability that it wins is $0.5$, and the probability that it draws is $0.3$. Find the probability that it loses.",
  "$0.2$", ["$0.8$", "$0.15$", "$0.7$"], "C", r"""
One of the three results must happen, so the probabilities add up to $1$:

$1 - (0.5 + 0.3) = 1 - 0.8 = 0.2$

Option $0.8$ is the probability that it wins **or** draws. Option $0.15$ multiplies $0.5$ by $0.3$. Option $0.7$ is the probability that it doesn't draw.
""", 1 - F("0.5") - F("0.3"), [F("0.8"), F("0.15"), F("0.7")])

q("easy", FD, "A pie chart shows how $72$ students travel to school. The sector for \"taxi\" has an angle of $50^\\circ$. How many students travel by taxi?",
  "$10$", ["$36$", "$50$", "$22$"], "D", r"""
$\dfrac{50}{360} \times 72 = 50 \div 5 = 10$

Option $36$ takes $50^\circ$ as $50\%$. Option $50$ takes the angle as the number of students. Option $22$ subtracts $50$ from $72$.
""", next(n for n in range(73) if F(n, 72) == F(50, 360)), [36, 50, 72 - 50])

# ======================= MEDIUM =======================
balls = "R" * 2 + "B" * 3 + "G" * 5
q("medium", EP, "A bag contains red, blue and green balls in the ratio $2 : 3 : 5$. One ball is picked at random. Find the probability that it is **not** red.",
  r"$\frac{4}{5}$", [r"$\frac{1}{5}$", r"$\frac{1}{2}$", r"$\frac{2}{3}$"], "A", r"""
There are $2 + 3 + 5 = 10$ equal parts. $3 + 5 = 8$ of them are not red:

$\dfrac{8}{10} = \dfrac{4}{5}$

Option $\frac{1}{5}$ is the probability that it **is** red. Option $\frac{1}{2}$ is the probability that it is green. Option $\frac{2}{3}$ counts $2$ colours out of $3$ and ignores the ratio.
""", P(balls, lambda c: c != "R"), [P(balls, lambda c: c == "R"), P(balls, lambda c: c == "G"), F(2, 3)])

room = [("B", "A")] * 8 + [("B", "S")] * 14 + [("G", "A")] * 12 + [("G", "S")] * 6
q("medium", AM, r"""The table shows the $40$ students in a class. One student is chosen at random. Find the probability that the student is a girl **or** studies science.

$\begin{array}{l|cc} & \text{Arts} & \text{Science} \\ \hline \text{Boys} & 8 & 14 \\ \text{Girls} & 12 & 6 \end{array}$""",
  r"$\frac{4}{5}$", [r"$\frac{19}{20}$", r"$\frac{3}{20}$", r"$\frac{9}{20}$"], "B", r"""
- All the girls: $12 + 6 = 18$
- The boys who study science: $14$

$18 + 14 = 32$, and $\dfrac{32}{40} = \dfrac{4}{5}$

Option $\frac{19}{20}$ adds all the girls and all the science students, $18 + 20$, so it counts the $6$ girls in science twice. Option $\frac{3}{20}$ is the probability of a girl **and** science. Option $\frac{9}{20}$ counts only the girls.
""", P(room, lambda s: s[0] == "G" or s[1] == "S"), [F(18 + 20, 40), P(room, lambda s: s == ("G", "S")), P(room, lambda s: s[0] == "G")])

cum = {"1–10": 6, "11–20": 18, "21–30": 40, "31–40": 54, "41–50": 60}
each = {k: v - p for (k, v), p in zip(cum.items(), [0, *cum.values()])}
q("medium", CF, r"""The table shows the **cumulative** frequencies of the marks of $60$ students. Which class has the most students?

$\begin{array}{c|c} \text{Marks} & \text{Cumulative frequency} \\ \hline \text{1–10} & 6 \\ \text{11–20} & 18 \\ \text{21–30} & 40 \\ \text{31–40} & 54 \\ \text{41–50} & 60 \end{array}$""",
  "the class 21–30", ["the class 11–20", "the class 41–50", "the class 31–40"], "C", r"""
Subtract each cumulative frequency from the next one to find the number of students in each class:

- 1–10: $6$
- 11–20: $18 - 6 = 12$
- 21–30: $40 - 18 = 22$
- 31–40: $54 - 40 = 14$
- 41–50: $60 - 54 = 6$

The class 21–30 has the most students.

Option "the class 11–20" has $12$ students. Option "the class 41–50" has the greatest **cumulative** frequency, but only $6$ students. Option "the class 31–40" has $14$ students.
""", "the class " + max(each, key=each.get), ["the class 11–20", "the class " + max(cum, key=cum.get), "the class 31–40"])

pa, pb = F("0.6"), F("0.5")
q("medium", AM, "$A$ and $B$ are **independent** events. P$(A) = 0.6$ and P$(B) = 0.5$. Find the probability that at least one of them happens.",
  "$0.8$", ["$1.1$", "$0.3$", "$0.5$"], "D", r"""
Find the probability that **neither** happens:

$0.4 \times 0.5 = 0.2$

At least one: $1 - 0.2 = 0.8$

Option $1.1$ adds the two probabilities, but a probability can't be more than $1$. Option $0.3$ is the probability that **both** happen. Option $0.5$ is the probability that **exactly one** happens.
""", sum((pa if x else 1 - pa) * (pb if y else 1 - pb) for x, y in product((0, 1), repeat=2) if x or y), [pa + pb, pa * pb, pa * (1 - pb) + (1 - pa) * pb])

q("medium", PC, "$2$ students are to be chosen from $6$ students to clean the board. In how many ways can they be chosen?",
  "$15$", ["$30$", "$12$", "$36$"], "A", r"""
There are $6$ ways to choose the first student and then $5$ ways to choose the second: $6 \times 5 = 30$.

But the order doesn't matter. Choosing Ada and then Bayo gives the same pair as Bayo and then Ada, so each pair has been counted twice:

$30 \div 2 = 15$

Option $30$ counts each pair twice. Option $12$ is $6 \times 2$. Option $36$ is $6 \times 6$, which allows the same student to be chosen twice.
""", len(list(combinations(range(6), 2))), [len(list(permutations(range(6), 2))), 6 * 2, 6 * 6])

def age(m): m = F(m); assert m.denominator == 1; return f"${int(m) // 12}$ years ${int(m) % 12}$ months"
old, new = 8 * 12 + 4, 10 * 12 + 10
q("medium", MM, "The mean age of $5$ children is $8$ years $4$ months. A child aged $10$ years $10$ months joins them. Find the new mean age.",
  "$8$ years $9$ months", ["$9$ years $7$ months", "$8$ years $10$ months", "$10$ years $6$ months"], "B", r"""
Work in months:

- $8$ years $4$ months $= 100$ months, so the $5$ ages add up to $5 \times 100 = 500$ months
- $10$ years $10$ months $= 130$ months

New mean: $\dfrac{500 + 130}{6} = \dfrac{630}{6} = 105$ months $= 8$ years $9$ months

Option $9$ years $7$ months is the mean of $100$ and $130$. Option $8$ years $10$ months shares the extra $30$ months among $5$ children instead of $6$. Option $10$ years $6$ months divides $630$ by $5$ instead of $6$.
""", age(F(sum([old] * 5 + [new]), 6)), [age(F(old + new, 2)), age(old + F(new - old, 5)), age(F(630, 5))])

blue = next(b for b in range(1, 200) if F(5, 5 + b) == F(1, 4))
q("medium", EP, r"A bag contains $5$ red balls and some blue balls. The probability of picking a red ball is $\frac{1}{4}$. How many **red** balls must be added to make this probability $\frac{1}{2}$?",
  "$10$", ["$5$", "$15$", "$20$"], "C", r"""
$5$ is $\dfrac{1}{4}$ of the balls, so there are $20$ balls, and $15$ of them are blue.

For a probability of $\dfrac{1}{2}$, there must be as many red balls as blue balls: $15$ red balls.

$15 - 5 = 10$ red balls must be added.

Option $5$ gives $\frac{10}{25}$, because the total goes up too. Option $15$ is the number of blue balls. Option $20$ is the number of balls in the bag at first.
""", next(n for n in range(200) if F(5 + n, 5 + n + blue) == F(1, 2)), [5, 15, 20])

data = [4, 7, 7, 10, 12]; mean = F(sum(data), 5)
q("medium", DS, "Find the mean deviation of $4, 7, 7, 10, 12$.",
  "$2.4$", ["$0$", "$8$", "$12$"], "D", r"""
Mean: $\dfrac{4 + 7 + 7 + 10 + 12}{5} = \dfrac{40}{5} = 8$

The distances from the mean are $4, 1, 1, 2, 4$. (Ignore the minus signs.)

Mean deviation: $\dfrac{4 + 1 + 1 + 2 + 4}{5} = \dfrac{12}{5} = 2.4$

Option $0$ keeps the minus signs, so the deviations cancel out. Option $8$ is the mean. Option $12$ is the sum of the distances; it forgets to divide by $5$.
""", sum(abs(v - mean) for v in data) / 5, [sum(v - mean for v in data), mean, sum(abs(v - mean) for v in data)])

q("medium", CF, "The lower quartile of a set of marks is $42$, and the **semi**-interquartile range is $9$. Find the upper quartile.",
  "$60$", ["$51$", "$24$", "$33$"], "A", r"""
The semi-interquartile range is **half** of the interquartile range, so the interquartile range is $2 \times 9 = 18$.

Upper quartile: $42 + 18 = 60$

Option $51$ takes $9$ as the whole interquartile range. Option $24$ subtracts $18$ instead of adding it. Option $33$ subtracts $9$.
""", next(u for u in range(42, 200) if F(u - 42, 2) == 9), [51, 24, 33])

q("medium", EP, "A drawing pin is dropped $40$ times, and it lands point up $26$ times. How many times would you expect it to land point up in $200$ drops?",
  "$130$", ["$100$", "$186$", "$70$"], "B", r"""
Experimental probability of landing point up: $\dfrac{26}{40} = \dfrac{13}{20}$

In $200$ drops: $\dfrac{13}{20} \times 200 = 130$

Option $100$ takes the probability as $\frac{1}{2}$, but the results show that "up" is more likely. Option $186$ adds the extra $160$ drops to $26$. Option $70$ is the number of times it would land the other way.
""", F(26, 40) * 200, [100, 26 + 160, F(14, 40) * 200])

q("medium", FD, "On a pie chart, a sector of $40^\\circ$ represents $12$ students. How many students does a sector of $90^\\circ$ represent?",
  "$27$", ["$62$", r"$\frac{16}{3}$", "$108$"], "C", r"""
$10^\circ$ represents $12 \div 4 = 3$ students.

$90^\circ$ represents $9 \times 3 = 27$ students.

Option $62$ adds $50$ to $12$ because the angle is $50^\circ$ bigger. Option $\frac{16}{3}$ multiplies by $\frac{40}{90}$ instead of $\frac{90}{40}$. Option $108$ is the number of students on the whole chart.
""", next(n for n in range(500) if F(n, 90) == F(12, 40)), [62, F(12 * 40, 90), 12 * 9])

# ======================= HARD =======================
two = list(product(die, repeat=2))
q("hard", AM, "Two fair dice are thrown together. Find the probability that the two numbers **differ by** $2$.",
  r"$\frac{2}{9}$", [r"$\frac{1}{9}$", r"$\frac{5}{18}$", r"$\frac{1}{6}$"], "D", r"""
There are $6 \times 6 = 36$ equally likely results. The pairs that differ by $2$ are

$(1, 3), (2, 4), (3, 5), (4, 6)$ and $(3, 1), (4, 2), (5, 3), (6, 4)$

That is $8$ results: $\dfrac{8}{36} = \dfrac{2}{9}$

Option $\frac{1}{9}$ counts each pair in only one order. Option $\frac{5}{18}$ is for numbers that differ by $1$. Option $\frac{1}{6}$ is for two **equal** numbers.
""", P(two, lambda t: abs(t[0] - t[1]) == 2), [P(two, lambda t: t[1] - t[0] == 2), P(two, lambda t: abs(t[0] - t[1]) == 1), P(two, lambda t: t[0] == t[1])])

q("hard", AM, "A player throws a fair die again and again until a six comes up. Find the probability that this takes **exactly two** throws.",
  r"$\frac{5}{36}$", [r"$\frac{1}{6}$", r"$\frac{1}{36}$", r"$\frac{11}{36}$"], "A", r"""
The first throw must **not** be a six, and the second must be a six:

$\dfrac{5}{6} \times \dfrac{1}{6} = \dfrac{5}{36}$

Option $\frac{1}{6}$ looks only at the second throw. Option $\frac{1}{36}$ is the probability of two sixes. Option $\frac{11}{36}$ is the probability of at least one six in two throws.
""", P(two, lambda t: t[0] != 6 and t[1] == 6), [P(two, lambda t: t[1] == 6), P(two, lambda t: t == (6, 6)), P(two, lambda t: 6 in t)])

classes = [(F(1, 2) + 20 * k, F(1, 2) + 20 * (k + 1), f) for k, f in enumerate([10, 25, 40, 20, 5])]
def percentile(target):
    done = 0
    for lo, hi, f in classes:
        if done + f >= target: return lo + (hi - lo) * F(target - done, f)
        done += f
q("hard", CF, r"""The table shows the marks of $100$ students. Take the marks in each class as evenly spread. Estimate the **60th percentile**.

$\begin{array}{c|c} \text{Marks} & \text{Students} \\ \hline \text{1–20} & 10 \\ \text{21–40} & 25 \\ \text{41–60} & 40 \\ \text{61–80} & 20 \\ \text{81–100} & 5 \end{array}$""",
  "$53$", ["$60$", "$48$", "$50.5$"], "B", r"""
The 60th percentile is the mark of the $60$th student out of $100$.

$10 + 25 = 35$ students are below the class 41–60, so we need $60 - 35 = 25$ more of its $40$ students.

This class starts at $40.5$ and is $20$ marks wide:

$40.5 + \dfrac{25}{40} \times 20 = 40.5 + 12.5 = 53$

Option $60$ takes the percentile itself as the mark. Option $48$ counts back from the top of the class: $60.5 - 12.5$. Option $50.5$ is only the middle of the class.
""", percentile(60), [60, F("60.5") - F("12.5"), F("50.5")])

q("hard", EP, r"A square board has sides of $14$ cm. The largest possible circle is drawn on it. A small stone lands at random on the board. Find the probability that it lands **inside the circle**. (Take $\pi = \frac{22}{7}$.)",
  r"$\frac{11}{14}$", [r"$\frac{3}{14}$", r"$\frac{1}{2}$", r"$\frac{11}{49}$"], "C", r"""
The circle has a diameter of $14$ cm, so its radius is $7$ cm.

- Area of the circle: $\dfrac{22}{7} \times 7^2 = 154$ cm²
- Area of the board: $14^2 = 196$ cm²

$\dfrac{154}{196} = \dfrac{11}{14}$

Option $\frac{3}{14}$ is the probability that it lands **outside** the circle. Option $\frac{1}{2}$ compares the radius with the side: $\frac{7}{14}$. Option $\frac{11}{49}$ uses the circumference, $44$, instead of the area.
""", F(22, 7) * 49 / 196, [1 - F(154, 196), F(7, 14), F(44, 196)])

cards = list(permutations(range(1, 10), 2))
q("hard", AM, "Nine cards are numbered $1$ to $9$. Two cards are picked at random, without replacement. Find the probability that the **sum** of the two numbers is even.",
  r"$\frac{4}{9}$", [r"$\frac{5}{9}$", r"$\frac{41}{81}$", r"$\frac{5}{18}$"], "D", r"""
The sum is even when both numbers are odd or both are even. There are $5$ odd and $4$ even numbers.

- Both odd: $\dfrac{5}{9} \times \dfrac{4}{8} = \dfrac{20}{72}$
- Both even: $\dfrac{4}{9} \times \dfrac{3}{8} = \dfrac{12}{72}$

$\dfrac{20}{72} + \dfrac{12}{72} = \dfrac{32}{72} = \dfrac{4}{9}$

Option $\frac{5}{9}$ is the probability that the sum is **odd**. Option $\frac{41}{81}$ puts the first card back. Option $\frac{5}{18}$ counts only the case where both are odd.
""", P(cards, lambda c: sum(c) % 2 == 0), [P(cards, lambda c: sum(c) % 2), P(product(range(1, 10), repeat=2), lambda c: sum(c) % 2 == 0), P(cards, lambda c: c[0] % 2 and c[1] % 2)])

q("hard", MM, "The mean mark of $40$ students in a test is $52$. The $30$ students who passed have a mean mark of $58$. Find the mean mark of the students who failed.",
  "$34$", ["$46$", "$55$", "$8.5$"], "A", r"""
- Total for all the students: $40 \times 52 = 2\,080$
- Total for those who passed: $30 \times 58 = 1\,740$
- Total for the other $10$: $2\,080 - 1\,740 = 340$

Mean: $340 \div 10 = 34$

Option $46$ goes $6$ below $52$ because $58$ is $6$ above it, but the two groups are not the same size. Option $55$ is the mean of $52$ and $58$. Option $8.5$ divides $340$ by $40$ instead of $10$.
""", next(F(m, 10) for m in range(1000) if F(30 * 58 + m, 40) == 52), [46, 55, F(340, 40)])

base = [2, 5, 5, 8]  # variance 4.5; checks the rule for any set
var = lambda v: sum((F(t) - F(sum(v), len(v))) ** 2 for t in v) / len(v)
grow = var([2 * t + 5 for t in base]) / var(base)
q("hard", DS, "The **variance** of a set of numbers is $9$. Each number is multiplied by $2$, and then $5$ is added. Find the new **standard deviation**.",
  "$6$", ["$11$", "$18$", "$36$"], "B", r"""
The old standard deviation is $\sqrt{9} = 3$.

- Multiplying every number by $2$ makes the numbers twice as spread out: $3 \times 2 = 6$.
- Adding $5$ moves all the numbers together, so the spread doesn't change.

The new standard deviation is $6$.

Option $11$ adds the $5$ as well. Option $18$ doubles the variance. Option $36$ is the new **variance**: $6^2$.
""", math.isqrt(int(9 * grow)), [6 + 5, 18, 9 * grow])

paper.write(sys.argv[1])
