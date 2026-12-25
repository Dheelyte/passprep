r"""SS2 Grouped data questions (New General Mathematics SS2, Chapter 14).

Original questions that follow the chapter: class intervals, histograms and frequency polygons,
the mean, median and mode of grouped data, cumulative frequency, quartiles and percentiles.
Tables are inline arrays and curves are given as cumulative frequency tables, because the app
shows no diagrams. None copy the book's examples or exercises, and none repeat the SS1 questions.

Checks: see mcq.py. value_at() reads a cumulative frequency graph made of straight lines.
Usage: python3 ss2-grouped-data.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from mcq import Paper

paper = Paper("Mathematics", "Statistics")
FREQ, MMM, CUM = "Frequency distribution and charts", "Mean, median and mode", "Cumulative frequency and quartiles"
q = paper.q

def table(left, right, rows):
    body = r" \\ ".join(rf"\text{{{a}}} & {b}" for a, b in rows)
    return rf"$\begin{{array}}{{c|c}} \text{{{left}}} & \text{{{right}}} \\ \hline {body} \end{{array}}$"
def classes(t): return [(f"{a}–{b}", f) for (a, b), f in t.items()]
def running(t):
    """Cumulative frequencies, as [(upper class boundary, total so far)]."""
    out, n = [], 0
    for (a, b), f in t.items():
        n += f; out.append((b + F(1, 2), n))
    return out
def mean(t, at=lambda a, b: F(a + b, 2)): return sum(at(a, b) * f for (a, b), f in t.items()) / F(sum(t.values()))
def value_at(t, k):
    """The value with k items below it, taking each class as evenly spread."""
    below = 0
    for (a, b), f in t.items():
        if below + f >= k:
            return a - F(1, 2) + (F(k) - below) / f * (b - a + 1)
        below += f

# ======================= EASY =======================
t = {(1, 10): 4, (11, 20): 7, (21, 30): 9, (31, 40): 5}
c = running(t)
q("easy", CUM, "The table shows the marks of some students. What is the **cumulative** frequency of the class 21–30?\n\n" + table("Marks", "Students", classes(t)),
  "$20$", ["$9$", "$11$", "$25$"], "A", r"""
The cumulative frequency is the total so far. Add the frequencies up to and including the class 21–30:

$4 + 7 + 9 = 20$

Option $9$ is the frequency of the class itself. Option $11$ is the total **before** this class. Option $25$ is the total of the whole table.
""", c[2][1], [t[21, 30], c[1][1], c[3][1]])

t = {(0, 4): 5, (5, 9): 13, (10, 14): 12, (15, 19): 8, (20, 24): 2}
name = lambda k: f"{k[0]}–{k[1]}"
med = next(k for (k, f), (u, n) in zip(t.items(), running(t)) if n >= F(sum(t.values()), 2))
q("easy", MMM, "The table shows the number of hours that $40$ students read in a week. Which is the **modal** class?\n\n" + table("Hours", "Students", classes(t)),
  "5–9", ["10–14", "20–24", "0–4"], "B", r"""
The modal class is the class with the greatest **frequency**.

The greatest frequency is $13$, so the modal class is 5–9.

Option 10–14 is the median class (and the middle of the table). Option 20–24 has the greatest number of hours, but only $2$ students. Option 0–4 is just the first class.
""", name(max(t, key=t.get)), [name(med), name(max(t)), name(min(t))])

a3, d3 = "The upper class boundary", ["The mid-value of the class", "The lower class limit", "The class width"]
q("easy", CUM, "To draw a cumulative frequency curve (ogive), the cumulative frequency of each class is plotted against which value?",
  a3, d3, "C", r"""
The cumulative frequency counts **everything up to the end** of the class, so it is plotted at the end of the class: the upper class boundary.

Option "The mid-value of the class" is used for a frequency polygon. Option "The lower class limit" is where the class starts, before its values have been counted. Option "The class width" is the same for every class in many tables, so it can't show where each class is.
""", a3, d3, hand=True)

q("easy", CUM, r"A cumulative frequency curve is drawn for the marks of $80$ students. At which value on the cumulative frequency axis do you read off the **upper** quartile? (Use $\frac{3}{4}n$.)",
  "$60$", ["$20$", "$40$", "$75$"], "D", r"""
The upper quartile is three-quarters of the way up:

$\dfrac{3}{4} \times 80 = 60$

Go across from $60$ to the curve, then down to read the mark.

Option $20$ is for the lower quartile, $\frac{1}{4} \times 80$. Option $40$ is for the median, $\frac{1}{2} \times 80$. Option $75$ is the percentage, $75\%$, not the number of students.
""", F(3, 4) * 80, [F(1, 4) * 80, F(1, 2) * 80, 75])

q("easy", CUM, "The lower quartile of a set of marks is $34$ and the upper quartile is $52$. Find the interquartile range.",
  "$18$", ["$9$", "$43$", "$86$"], "A", r"""
Interquartile range $=$ upper quartile $-$ lower quartile

$= 52 - 34 = 18$

Option $9$ is the **semi**-interquartile range, half of $18$. Option $43$ is halfway between the two quartiles. Option $86$ adds the quartiles instead of subtracting.
""", 52 - 34, [F(52 - 34, 2), F(52 + 34, 2), 52 + 34])

a6, d6 = r"$40\%$ of the students scored $52$ or less", [r"$60\%$ of the students scored $52$ or less", "$40$ students scored $52$", r"$52\%$ of the students scored $40$ or less"]
q("easy", CUM, "The $40$th percentile of the marks in a test is $52$. What does this mean?",
  a6, d6, "B", r"""
Percentiles divide the students, in order of their marks, into hundredths. The $40$th percentile is the mark that has $40\%$ of the students **at or below** it.

So $40\%$ of the students scored $52$ or less, and $60\%$ scored more than $52$.

Option $60\%$ of the students scored $52$ or less mixes up the part below with the part above. Option $40$ students scored $52$ takes the percentage as a number of students. Option $52\%$ of the students scored $40$ or less has the two numbers the wrong way round.
""", a6, d6, hand=True)

c = [(10, 4), (20, 13), (30, 27), (40, 36), (50, 40)]
q("easy", CUM, "The table shows the cumulative frequencies of the marks in a test. How many students scored from $21$ to $30$ marks?\n\n" + table("Marks", "Cumulative frequency", [(f"{u} or less", n) for u, n in c]),
  "$14$", ["$27$", "$13$", "$9$"], "C", r"""
$27$ students scored $30$ or less, and $13$ of them scored $20$ or less. The rest scored from $21$ to $30$:

$27 - 13 = 14$

Option $27$ counts everyone who scored $30$ or less. Option $13$ counts those who scored $20$ or less. Option $9$ is for marks from $31$ to $40$ (and from $11$ to $20$): $36 - 27$.
""", 27 - 13, [27, 13, 36 - 27])

t = {(1, 5): 4, (6, 10): 6}
q("easy", MMM, "The table shows the number of oranges sold by $10$ traders. Estimate the mean number of oranges sold.\n\n" + table("Oranges", "Traders", classes(t)),
  "$6$", ["$5.5$", "$30$", "$8$"], "D", r"""
Use the mid-value of each class: $3$ for 1–5 and $8$ for 6–10.

Total $= 4 \times 3 + 6 \times 8 = 12 + 48 = 60$

Mean $= \dfrac{60}{10} = 6$

Option $5.5$ is the mean of $3$ and $8$, which ignores the number of traders. Option $30$ divides $60$ by the number of classes, $2$. Option $8$ uses the upper limits, $5$ and $10$, instead of the mid-values.
""", mean(t), [F(3 + 8, 2), F(60, 2), mean(t, lambda a, b: b)])

# ======================= MEDIUM =======================
t = {(0, 9): 3, (10, 19): 5, (20, 29): 8, (30, 39): 4}
q("medium", MMM, "The table shows the marks of $20$ students. Estimate the mean mark.\n\n" + table("Marks", "Students", classes(t)),
  "$21$", ["$19.5$", "$16.5$", "$25.5$"], "A", r"""
The mid-values are $4.5$, $14.5$, $24.5$ and $34.5$. Multiply each one by its frequency:

$3 \times 4.5 + 5 \times 14.5 + 8 \times 24.5 + 4 \times 34.5$

$= 13.5 + 72.5 + 196 + 138 = 420$

Mean $= \dfrac{420}{20} = 21$

Option $19.5$ is the mean of the four mid-values, which ignores the frequencies. Option $16.5$ uses the lower class limits. Option $25.5$ uses the upper class limits.
""", mean(t), [F(sum(a + b for a, b in t), 8), mean(t, lambda a, b: a), mean(t, lambda a, b: b)])

t = {(1, 10): 4, (11, 20): 8, (21, 30): 10, (31, 40): 12, (41, 50): 6}
q("medium", MMM, "The table shows the marks of $40$ students. Estimate the median mark.\n\n" + table("Marks", "Students", classes(t)),
  "$28.5$", ["$28$", "$25.5$", "$35.5$"], "B", r"""
Half of $40$ is $20$. The first two classes have $4 + 8 = 12$ students, and the first three have $22$, so the median is in the class 21–30.

- lower class **boundary**: $20.5$
- students still needed: $20 - 12 = 8$, out of the $10$ in the class
- class width: $10$

Median $= 20.5 + \dfrac{8}{10} \times 10 = 28.5$

Option $28$ starts from $20$ instead of the boundary, $20.5$. Option $25.5$ is just the mid-value of the median class. Option $35.5$ is the mid-value of the modal class, 31–40.
""", value_at(t, 20), [20 + 8, F(21 + 30, 2), F(31 + 40, 2)])

q("medium", CUM, "From a cumulative frequency curve for $200$ candidates, $130$ candidates scored $55$ marks or less. Every candidate who scored **more than** $55$ passed. What percentage of the candidates passed?",
  r"$35\%$", [r"$65\%$", r"$70\%$", r"$130\%$"], "C", r"""
Number who passed $= 200 - 130 = 70$

$\dfrac{70}{200} \times 100\% = 35\%$

Option $65\%$ is the percentage who **failed**. Option $70\%$ is the number who passed, not the percentage. Option $130\%$ is the number who failed; a part of the candidates can't be more than $100\%$.
""", F(200 - 130, 200) * 100, [F(130, 200) * 100, 70, 130])

t = {(1, 10): 8, (11, 20): 12, (21, 30): 24, (31, 40): 16, (41, 50): 12, (51, 60): 8}
c = running(t); assert c[-1][1] == 80
q("medium", CUM, r"The table shows the cumulative frequencies of the marks of $80$ students. Find the interquartile range. (Use $\frac{1}{4}n$ and $\frac{3}{4}n$.)" + "\n\n" + table("Upper class boundary", "Cumulative frequency", [(float(u), n) for u, n in c]),
  "$20$", ["$10$", "$40$", "$61$"], "D", r"""
- lower quartile: $\frac{1}{4} \times 80 = 20$. The table gives a cumulative frequency of $20$ at the mark $20.5$.
- upper quartile: $\frac{3}{4} \times 80 = 60$. The table gives $60$ at the mark $40.5$.

Interquartile range $= 40.5 - 20.5 = 20$

Option $10$ is the semi-interquartile range. Option $40$ subtracts the cumulative frequencies, $60 - 20$, instead of the marks. Option $61$ adds the two quartiles.
""", value_at(t, 60) - value_at(t, 20), [(value_at(t, 60) - value_at(t, 20)) / 2, 60 - 20, value_at(t, 60) + value_at(t, 20)])

t = {(10, 19): 5, (20, 29): 7, (30, 39): 12, (40, 49): 12, (50, 59): 18, (60, 69): 6}
c = running(t); assert c[-1][1] == 60
q("medium", CUM, r"The table shows the cumulative frequencies of the marks of $60$ students. If $60\%$ of the students passed, what was the pass mark, as read from the cumulative frequency curve?" + "\n\n" + table("Upper class boundary", "Cumulative frequency", [(float(u), n) for u, n in c]),
  "$39.5$", ["$49.5$", "$24$", "$36$"], "A", r"""
If $60\%$ passed, then $40\%$ **failed**:

$40\%$ of $60 = 24$ students

The curve starts from the lowest marks, so go up to a cumulative frequency of $24$. The mark there is $39.5$.

Option $49.5$ reads the curve at $36$, which is $60\%$ of the students; that would make $60\%$ fail. Option $24$ is the number of students who failed. Option $36$ is the number of students who passed.
""", value_at(t, 24), [value_at(t, 36), F(40, 100) * 60, F(60, 100) * 60])

q("medium", FREQ, "In a histogram with equal class widths, the tallest bar is for the class 40–49, with a frequency of $15$. The class before it has a frequency of $9$, and the class after it has a frequency of $13$. Use the histogram method to estimate the mode.",
  "$47$", ["$44.5$", "$42$", "$15$"], "B", r"""
Join the top corners of the tallest bar to the top corners of the bars on each side of it. The lines cross nearer to the taller neighbour.

- the tallest bar is $15 - 9 = 6$ above the bar before it
- it is $15 - 13 = 2$ above the bar after it

Mode $= 39.5 + \dfrac{6}{6 + 2} \times 10 = 39.5 + 7.5 = 47$

Option $44.5$ is the mid-value of the class, which is right only if the two neighbours are equal. Option $42$ uses $\frac{2}{8}$ instead of $\frac{6}{8}$. Option $15$ is the frequency of the modal class.
""", F("39.5") + F(6, 8) * 10, [F(40 + 49, 2), F("39.5") + F(2, 8) * 10, 15])

q("medium", FREQ, "In a histogram, the bar for the class 10–19 is $6$ cm high and represents $12$ people. The class 20–39 has $16$ people. How high is its bar?",
  "$4$ cm", ["$8$ cm", "$16$ cm", "$4.5$ cm"], "C", r"""
In a histogram, the **area** of a bar represents the frequency. The class 20–39 is **twice** as wide as the class 10–19 ($20$ marks instead of $10$).

If the widths were equal, the height would be $\dfrac{16}{12} \times 6 = 8$ cm.

The bar is twice as wide, so it is half as high: $8 \div 2 = 4$ cm

Option $8$ cm forgets that the bar is twice as wide. Option $16$ cm doubles the $8$ cm instead of halving it. Option $4.5$ cm uses the frequencies upside down, $\frac{12}{16} \times 6$.
""", 6 * F(16, 12) * F(10, 20), [6 * F(16, 12), 6 * F(16, 12) * 2, 6 * F(12, 16)])

k = next(k for k in range(1, 100) if mean({(1, 3): 4, (4, 6): k, (7, 9): 6}) == F("5.5"))
q("medium", MMM, "The table shows the number of phone calls made by some workers in a day. The mean, found with the mid-values, is $5.5$. Find $k$.\n\n" + table("Calls", "Workers", [("1–3", 4), ("4–6", "k"), ("7–9", 6)]),
  "$2$", ["$12$", "$1$", "$10$"], "D", r"""
The mid-values are $2$, $5$ and $8$:

$\dfrac{4 \times 2 + 5k + 6 \times 8}{4 + k + 6} = 5.5$

$56 + 5k = 5.5(10 + k)$

$56 + 5k = 55 + 5.5k$

$1 = 0.5k$, so $k = 2$

**Check:** $\dfrac{66}{12} = 5.5$ ✓

Option $12$ is the total number of workers. Option $1$ forgets to divide by $0.5$ at the end. Option $10$ is the number of workers in the other two classes.
""", k, [10 + k, 56 - 55, 4 + 6])

d = [3, 5, 6, 8, 9, 12, 14, 15, 17, 20, 23]; n = len(d); assert d == sorted(d) and n == 11
Q1, Q2, Q3 = (d[(n + 1) * i // 4 - 1] for i in (1, 2, 3))
q("medium", CUM, r"Find the **semi**-interquartile range of $3, 5, 6, 8, 9, 12, 14, 15, 17, 20, 23$. (The lower quartile is the $\frac{1}{4}(n + 1)$th number and the upper quartile is the $\frac{3}{4}(n + 1)$th number.)",
  "$5.5$", ["$11$", "$10$", "$12$"], "A", r"""
There are $11$ numbers, already in order, so $n + 1 = 12$.

- lower quartile: the 3rd number, $6$
- upper quartile: the 9th number, $17$

Semi-interquartile range $= \dfrac{17 - 6}{2} = \dfrac{11}{2} = 5.5$

Option $11$ is the interquartile range; halve it. Option $10$ is half of the whole range, $\frac{23 - 3}{2}$. Option $12$ is the median.
""", F(Q3 - Q1, 2), [Q3 - Q1, F(d[-1] - d[0], 2), Q2])

q("medium", CUM, r"There were $250$ candidates in an examination. The top $20\%$ will get scholarships. At which cumulative frequency should the lowest scholarship mark be read from the curve?",
  "$200$", ["$50$", "$20$", "$80$"], "B", r"""
The curve counts from the **lowest** mark. The top $20\%$ are above the other $80\%$:

$80\%$ of $250 = 200$

Read the mark at a cumulative frequency of $200$. The $50$ candidates above it get scholarships.

Option $50$ is the number of scholarships; reading there gives the mark of the **bottom** $20\%$. Option $20$ is the percentage who get scholarships. Option $80$ is the percentage who don't, not the number.
""", F(80, 100) * 250, [F(20, 100) * 250, 20, 80])

q("medium", FREQ, "A frequency polygon is drawn for the classes 5–9, 10–14, 15–19 and 20–24. To close it, each end is joined to the horizontal axis at the mid-value of the next empty class. At which value does it meet the axis on the **left**?",
  "$2$", ["$7$", "$4.5$", "$0$"], "C", r"""
The classes are $5$ units wide. The empty class just before 5–9 is 0–4, and its mid-value is

$\dfrac{0 + 4}{2} = 2$

(On the right, the empty class is 25–29, so the polygon meets the axis at $27$.)

Option $7$ is the mid-value of 5–9, where the first point of the polygon is plotted. Option $4.5$ is the lower class boundary of 5–9, where the first bar of a histogram starts. Option $0$ is the lower limit of the empty class, not its mid-value.
""", F(5 + 9, 2) - 5, [F(5 + 9, 2), 5 - F(1, 2), 0])

# ======================= HARD =======================
x = next(x for x in range(33) if mean({(0, 9): 6, (10, 19): x, (20, 29): 32 - x, (30, 39): 12}) == F("22.5"))
q("hard", MMM, "The table shows the marks of $50$ students. The mean mark, found with the mid-values, is $22.5$. Find $x$.\n\n" + table("Marks", "Students", [("0–9", 6), ("10–19", "x"), ("20–29", "y"), ("30–39", 12)]),
  "$10$", ["$22$", "$32$", "$16$"], "D", r"""
There are $50$ students: $6 + x + y + 12 = 50$, so $x + y = 32$ … (1)

The total of the marks is $50 \times 22.5 = 1\,125$. Use the mid-values:

$6 \times 4.5 + 14.5x + 24.5y + 12 \times 34.5 = 1\,125$

$27 + 14.5x + 24.5y + 414 = 1\,125$

$14.5x + 24.5y = 684$ … (2)

Put $y = 32 - x$ into (2):

$14.5x + 784 - 24.5x = 684$

$10x = 100$, so $x = 10$

Option $22$ is the value of $y$. Option $32$ is $x + y$. Option $16$ shares the $32$ students equally between the two classes.
""", x, [32 - x, 32, F(32, 2)])

t = {(10, 19): 6, (20, 29): 12, (30, 39): 20, (40, 49): 8, (50, 59): 4}
assert value_at(t, 28) == F("34.5") and sum(t.values()) == 50
q("hard", CUM, "The table shows the marks of $50$ students. Take the marks in each class as evenly spread. Estimate how many students scored **more than** $34$ marks.\n\n" + table("Marks", "Students", classes(t)),
  "$22$", ["$28$", "$12$", "$32$"], "A", r"""
$34.5$ is halfway through the class 30–39, which goes from $29.5$ to $39.5$. So about half of its $20$ students are below $34.5$.

Students at or below $34$: $6 + 12 + 10 = 28$

Students above $34$: $50 - 28 = 22$

Option $28$ is the number who scored $34$ or less. Option $12$ counts only the classes 40–49 and 50–59. Option $32$ counts the whole of the class 30–39 as above $34$.
""", 50 - 28, [28, 8 + 4, 20 + 8 + 4])

def T(k): return {(0, 9): 5, (10, 19): 9, (20, 29): k, (30, 39): 10, (40, 49): 6}
k = next(k for k in range(1, 100) if value_at(T(k), F(30 + k, 2)) == 25)
q("hard", MMM, "The table shows the marks of some students. The median mark, estimated from the table, is $25$. Find $k$.\n\n" + table("Marks", "Students", [("0–9", 5), ("10–19", 9), ("20–29", "k"), ("30–39", 10), ("40–49", 6)]),
  "$20$", ["$50$", "$25$", "$14$"], "B", r"""
The median, $25$, is in the class 20–29. Its lower boundary is $19.5$ and its width is $10$. There are $5 + 9 = 14$ students below it, and $30 + k$ students altogether.

$19.5 + \dfrac{\frac{1}{2}(30 + k) - 14}{k} \times 10 = 25$

$\dfrac{1 + 0.5k}{k} \times 10 = 5.5$

$10 + 5k = 5.5k$

$0.5k = 10$, so $k = 20$

**Check:** half of $50$ is $25$, and $19.5 + \frac{11}{20} \times 10 = 25$ ✓

Option $50$ is the total number of students. Option $25$ is half of the total (and the median itself). Option $14$ is the number of students below the median class.
""", k, [30 + k, F(30 + k, 2), 5 + 9])

t = {(1, 10): 5, (11, 20): 10, (21, 30): 12, (31, 40): 6, (41, 50): 7}
assert sum(t.values()) == 40
Q1, Q3 = value_at(t, 10), value_at(t, 30)
q("hard", CUM, r"The table shows the marks of $40$ students. Estimate the **semi**-interquartile range. (Use $\frac{1}{4}n$ and $\frac{3}{4}n$, and take the marks in each class as evenly spread.)" + "\n\n" + table("Marks", "Students", classes(t)),
  "$10$", ["$20$", "$25.5$", "$12.5$"], "C", r"""
The cumulative frequencies are $5, 15, 27, 33, 40$.

- **Lower quartile** (10th): in the class 11–20, $5$ students into its $10$:
 $10.5 + \dfrac{5}{10} \times 10 = 15.5$
- **Upper quartile** (30th): in the class 31–40, $3$ students into its $6$:
 $30.5 + \dfrac{3}{6} \times 10 = 35.5$

Semi-interquartile range $= \dfrac{35.5 - 15.5}{2} = 10$

Option $20$ is the interquartile range; halve it. Option $25.5$ is halfway between the quartiles, $\frac{35.5 + 15.5}{2}$. Option $12.5$ is a quarter of the $50$ marks, which ignores the frequencies.
""", (Q3 - Q1) / 2, [Q3 - Q1, (Q3 + Q1) / 2, F(50, 4)])

c = {"39.5": 36, "59.5": 84, "74.5": 108, "100.5": 120}
q("hard", CUM, "The table shows the cumulative frequencies of the marks of $120$ candidates. The pass mark is $40$, and a mark of $75$ or more is a distinction. One of the candidates who **passed** is chosen at random. Find the probability that this candidate got a distinction.\n\n" + table("Upper class boundary", "Cumulative frequency", list(c.items())),
  r"$\frac{1}{7}$", [r"$\frac{1}{10}$", r"$\frac{1}{9}$", r"$\frac{2}{7}$"], "D", r"""
- passed ($40$ or more): $120 - 36 = 84$
- distinction ($75$ or more): $120 - 108 = 12$

The candidate is chosen from those who passed:

$\dfrac{12}{84} = \dfrac{1}{7}$

Option $\frac{1}{10}$ is $\frac{12}{120}$, chosen from **all** the candidates. Option $\frac{1}{9}$ is $\frac{12}{108}$, which compares distinctions with the candidates who didn't get one. Option $\frac{2}{7}$ is $\frac{24}{84}$, the probability of a mark from $60$ to $74$.
""", F(120 - 108, 120 - 36), [F(12, 120), F(12, 108), F(108 - 84, 84)])

q("hard", MMM, "To find the mean of $60$ measurements grouped in classes of width $5$, a working mean of $32$ is used. The deviations of the mid-values are counted in **classes**, such as $-1$, $0$, $1$ and $2$. The sum of (frequency $\\times$ deviation) is $24$. Find the mean.",
  "$34$", ["$32.4$", "$30$", "$56$"], "A", r"""
Mean deviation in classes $= \dfrac{24}{60} = 0.4$

Each class is $5$ units wide, so the mean deviation is $0.4 \times 5 = 2$ units.

Mean $= 32 + 2 = 34$

Option $32.4$ forgets to multiply by the class width. Option $30$ subtracts the $2$, but the sum of the deviations is positive. Option $56$ adds the $24$ without dividing by $60$.
""", 32 + 5 * F(24, 60), [32 + F(24, 60), 32 - 5 * F(24, 60), 32 + 24])

q("hard", MMM, "The mean mark of $40$ students was estimated from a grouped table as $31.5$. The classes were 0–9, 10–19, 20–29 and so on. Later it was found that one student counted in the class 20–29 should have been in the class 40–49. Find the correct estimate of the mean.",
  "$32$", ["$31$", "$51.5$", "$33.5$"], "B", r"""
The estimate uses mid-values. For this student, $24.5$ was used instead of $44.5$, so the total is $20$ too small.

Correct total $= 40 \times 31.5 + 20 = 1\,260 + 20 = 1\,280$

Correct mean $= \dfrac{1\,280}{40} = 32$

Option $31$ subtracts the $20$ from the total. Option $51.5$ adds the $20$ to the mean instead of to the total. Option $33.5$ adds $2$ to the mean, the number of classes that the student moved.
""", F(40 * F("31.5") + F("44.5") - F("24.5"), 40), [F(1260 - 20, 40), F("31.5") + 20, F("31.5") + 2])

paper.write(sys.argv[1])
