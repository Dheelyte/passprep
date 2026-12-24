"""SS1 Statistics: data presentation questions (New General Mathematics SS1, Chapter 14).

Original questions that follow the chapter: frequency tables, bar charts and pie charts, mode and
median from a frequency table, grouped data (limits, boundaries, width, mid-value), histograms and
frequency polygons, modal and median classes, and estimating the mode from a histogram.
The app shows no charts, so chart data are given in words or as a small table. Quartiles, ogives
and the mean of a frequency table are left for SS2.
None copy the book's examples or exercises, and none repeat the seed questions.

Checks: see mcq.py. Medians, modes and counts are computed from the full list of values.
Usage: python3 ss1-statistics-charts.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from mcq import Paper, Ratio

paper = Paper("Mathematics", "Statistics")
q = paper.q
FDC, MMM = "Frequency distribution and charts", "Mean, median and mode"

def table(top, xs, bottom, fs):
    """Small table with one column per value, on one line so it also works in inline rendering."""
    row = lambda name, vals: r"\text{" + name + "} & " + " & ".join(map(str, vals))
    return r"$\begin{array}{l|" + "c" * len(xs) + "} " + row(top, xs) + r" \\ \hline " + row(bottom, fs) + r" \end{array}$"

def tall(left, classes, right, fs):
    """Table with one row per class, for grouped data."""
    rows = r" \\ ".join(r"\text{" + c + "} & " + str(f) for c, f in zip(classes, fs))
    return r"$\begin{array}{c|c} \text{" + left + r"} & \text{" + right + r"} \\ \hline " + rows + r" \end{array}$"

def spread(xs, fs): return [x for x, f in zip(xs, fs) for _ in range(f)]
def mode(xs, fs):
    assert fs.count(max(fs)) == 1
    return xs[fs.index(max(fs))]
def median(xs, fs):
    v = sorted(spread(xs, fs)); n = len(v)
    return F(v[(n - 1) // 2] + v[n // 2], 2)
def median_class(classes, fs):
    run = 0
    for c, f in zip(classes, fs):
        run += f
        assert run != F(sum(fs), 2), "median on a boundary"
        if run > F(sum(fs), 2):
            return c

# ======================= EASY =======================
shoes = [5, 7, 6, 5, 8, 6, 6, 7, 5, 6, 8, 6, 7, 9, 6]
q("easy", FDC, "The shoe sizes of some children are: " + ", ".join(map(str, shoes)) + ". What is the frequency of size 6?",
  "$6$", ["$3$", "$15$", "$5$"], "A", r"""
The **frequency** of a value is the number of times it appears. Tally the list:

$\begin{array}{l|ccccc} \text{Size} & 5 & 6 & 7 & 8 & 9 \\ \hline \text{Frequency} & 3 & 6 & 3 & 2 & 1 \end{array}$

Size $6$ appears $6$ times.

**Check:** $3 + 6 + 3 + 2 + 1 = 15$, the number of children ✓

Option $3$ is the frequency of size $5$, and also of size $7$. Option $15$ is the total number of children. Option $5$ is the number of different sizes.
""", shoes.count(6), [shoes.count(7), len(shoes), len(set(shoes))])
assert [shoes.count(s) for s in (5, 6, 7, 8, 9)] == [3, 6, 3, 2, 1]

q("easy", FDC, "Out of 120 students, 30 walk to school. What angle represents these students on a pie chart?",
  r"$90^\circ$", [r"$30^\circ$", r"$25^\circ$", r"$270^\circ$"], "B", r"""
The whole circle ($360^\circ$) represents all $120$ students.

Angle $= \dfrac{30}{120} \times 360^\circ = \dfrac{1}{4} \times 360^\circ = 90^\circ$

Option $30^\circ$ uses the number of students as the angle. Option $25^\circ$ is the percentage who walk, $25\%$, not the angle. Option $270^\circ$ is the angle for the students who **don't** walk.
""", F(30, 120) * 360, [30, F(30, 120) * 100, 360 - F(30, 120) * 360])

g, gf = [0, 1, 2, 3, 4], [4, 7, 5, 3, 1]
q("easy", FDC, "The table shows the number of goals a team scored in each match. How many matches did the team play?\n\n" + table("Goals", g, "Matches", gf),
  "$20$", ["$10$", "$5$", "$7$"], "C", r"""
The frequency row counts the matches, so add the frequencies:

$4 + 7 + 5 + 3 + 1 = 20$ matches

Option $10$ adds the goals row, $0 + 1 + 2 + 3 + 4$. Option $5$ counts the columns of the table. Option $7$ is only the number of matches with $1$ goal.
""", sum(gf), [sum(g), len(g), max(gf)])

c, cf = [1, 2, 3, 4, 5], [3, 8, 12, 6, 1]
q("easy", MMM, "The table shows the number of children in some families. What is the mode?\n\n" + table("Children", c, "Families", cf),
  "$3$", ["$12$", "$5$", "$30$"], "D", r"""
The **mode** is the value that appears most often. The highest frequency is $12$, and it belongs to $3$ children.

The mode is $3$. On a bar chart, it is the value under the tallest bar.

Option $12$ is the frequency of the mode, not the mode itself. Option $5$ is the largest number of children. Option $30$ is the total number of families.
""", mode(c, cf), [max(cf), max(c), sum(cf)])

q("easy", FDC, "What is the mid-value of the class interval 20–29?",
  "$24.5$", ["$25$", "$49$", "$4.5$"], "A", r"""
The class mid-value is half the sum of the lower and upper class limits:

$\dfrac{20 + 29}{2} = \dfrac{49}{2} = 24.5$

Option $25$ is half-way between $20$ and $30$, but the upper limit is $29$. Option $49$ forgets to divide by $2$. Option $4.5$ is half the **difference** of the limits.
""", F(20 + 29, 2), [F(20 + 30, 2), 20 + 29, F(29 - 20, 2)])

q("easy", FDC, "Which diagram for grouped data is made of rectangles with no gaps between them, where the **area** of each rectangle represents the frequency?",
  "Histogram", ["Bar chart", "Pie chart", "Frequency polygon"], "B", r"""
In a **histogram**, the rectangles are drawn between the class boundaries, so they touch. The area of each one is proportional to the frequency of its class.

Option "Bar chart" is wrong because there are usually gaps between the bars, and the **height** (or length) of each bar shows the frequency. Option "Pie chart" uses the angles of sectors in a circle. Option "Frequency polygon" is a line graph that joins points plotted at the class mid-values.
""", "Histogram", ["Bar chart", "Pie chart", "Frequency polygon"])  # checked by hand: definition question

q("easy", FDC, "Masses are recorded to the nearest kilogram and grouped as 20–29, 30–39, 40–49 and so on. What is the upper class boundary of the class 30–39?",
  "$39.5$ kg", ["$39$ kg", "$40$ kg", "$29.5$ kg"], "C", r"""
A mass recorded as $39$ kg could really be anything up to $39.5$ kg. The boundary is half-way between the upper limit of this class and the lower limit of the next one:

$\dfrac{39 + 40}{2} = 39.5$ kg

Option $39$ kg is the upper class **limit**. Option $40$ kg is the lower limit of the next class. Option $29.5$ kg is the **lower** boundary of the class.
""", F(39 + 40, 2), [39, 40, F(29 + 30, 2)])

q("easy", FDC, r"On a pie chart of a farmer's crops, the sector for maize has an angle of $72^\circ$. What percentage of the crops is maize?",
  r"$20\%$", [r"$72\%$", r"$5\%$", r"$28\%$"], "D", r"""
The whole circle is $360^\circ$, which represents $100\%$.

$\dfrac{72}{360} \times 100\% = \dfrac{1}{5} \times 100\% = 20\%$

Option $72\%$ uses the angle as the percentage. Option $5\%$ is $360 \div 72$, the number of such sectors in a circle. Option $28\%$ takes $72$ from $100$.
""", F(72, 360) * 100, [72, F(360, 72), 100 - 72])

# ======================= MEDIUM =======================
q("medium", FDC, "What is the class width of the class interval 15–19, if the values are whole numbers?",
  "$5$", ["$4$", "$17$", "$34$"], "A", r"""
Class width $=$ upper class **boundary** $-$ lower class **boundary**

The boundaries are $14.5$ and $19.5$:

$19.5 - 14.5 = 5$

**Check:** the class holds the five values $15, 16, 17, 18, 19$ ✓

Option $4$ subtracts the class limits, $19 - 15$, instead of the boundaries. Option $17$ is the class mid-value. Option $34$ adds the limits.
""", F(39, 2) - F(29, 2), [19 - 15, F(15 + 19, 2), 15 + 19])

q("medium", FDC, r"A pie chart has four sectors. Their angles are $110^\circ$, $94^\circ$, $x$ and $2x$. Find $x$.",
  r"$52^\circ$", [r"$156^\circ$", r"$104^\circ$", r"$78^\circ$"], "B", r"""
The angles at the centre of a circle add up to $360^\circ$:

$110 + 94 + x + 2x = 360$

$204 + 3x = 360$

$3x = 156$, so $x = 52^\circ$

**Check:** $110 + 94 + 52 + 104 = 360$ ✓

Option $156^\circ$ is $3x$, the two unknown sectors together. Option $104^\circ$ is $2x$, the larger unknown sector. Option $78^\circ$ shares $156^\circ$ equally between the two sectors.
""", F(360 - 110 - 94, 3), [156, F(2 * 156, 3), F(156, 2)])

q("medium", FDC, r"On a pie chart, a sector of $60^\circ$ represents 45 students. How many students does the whole chart represent?",
  "$270$", ["$2700$", "$7.5$", "$480$"], "C", r"""
$60^\circ$ is $\dfrac{60}{360} = \dfrac{1}{6}$ of the circle, so $45$ students are $\dfrac{1}{6}$ of the total.

Total $= 45 \times 6 = 270$ students

Option $2700$ multiplies $45$ by $60$. Option $7.5$ takes $\frac{1}{6}$ of $45$ instead of multiplying by $6$. Option $480$ has the angle and the number of students swapped, $60 \times \frac{360}{45}$.
""", F(45 * 360, 60), [45 * 60, F(45 * 60, 360), F(60 * 360, 45)])

m, mf = [1, 2, 3, 4, 5], [10, 7, 5, 5, 3]
q("medium", MMM, "The table shows the marks of 30 students in a short test. Find the median mark.\n\n" + table("Mark", m, "Students", mf),
  "$2$", ["$1$", "$3$", "$5$"], "D", r"""
There are $30$ students, so the median is the average of the $15$th and $16$th marks, in order.

Count up the frequencies: the first $10$ students scored $1$. The next $7$ scored $2$, so students $11$ to $17$ all scored $2$.

The $15$th and $16$th marks are both $2$, so the median is $2$.

Option $1$ is the **mode**, the mark with the highest frequency. Option $3$ is the middle of the five marks $1, 2, 3, 4, 5$, which ignores how many students got each one. Option $5$ is the middle of the frequencies.
""", median(m, mf), [mode(m, mf), sorted(m)[2], sorted(mf)[2]])
assert sum(mf) == 30

bag = dict(rice=45, beans=30, yam=25, garri=50)
q("medium", FDC, "The bars of a bar chart show the number of people who like each food best: rice 45, beans 30, yam 25 and garri 50. What fraction of the people like yam best?",
  r"$\frac{1}{6}$", [r"$\frac{1}{5}$", r"$\frac{1}{4}$", r"$\frac{1}{2}$"], "A", r"""
Total $= 45 + 30 + 25 + 50 = 150$ people

Fraction $= \dfrac{25}{150} = \dfrac{1}{6}$

Option $\frac{1}{5}$ divides by the **other** people only, $\frac{25}{125}$. Option $\frac{1}{4}$ counts yam as one bar out of four; the heights of the bars matter. Option $\frac{1}{2}$ compares yam with the tallest bar, $\frac{25}{50}$.
""", F(25, sum(bag.values())), [F(25, sum(bag.values()) - 25), F(1, len(bag)), F(25, 50)])

sav = 360 - 150 - 80 - 90
q("medium", FDC, r"A family's monthly income of ₦180,000 is shown on a pie chart. The sectors are food $150^\circ$, rent $80^\circ$, school fees $90^\circ$ and savings. How much does the family save?",
  "₦20,000", ["₦40,000", "₦72,000", "₦45,000"], "B", r"""
Angle for savings $= 360^\circ - (150^\circ + 80^\circ + 90^\circ) = 40^\circ$

Savings $= \dfrac{40}{360} \times$ ₦180,000 $= \dfrac{1}{9} \times$ ₦180,000 $=$ ₦20,000

Option ₦40,000 is the amount for **rent**, $\frac{80}{360}$ of the income. Option ₦72,000 treats $40^\circ$ as $40\%$. Option ₦45,000 is the amount for school fees, a quarter of the income.
""", F(sav, 360) * 180000, [F(80, 360) * 180000, F(sav, 100) * 180000, F(90, 360) * 180000])

mass = [41, 45, 52, 49, 47, 50, 44, 46, 53, 49, 48, 55, 45, 43, 50]
q("medium", FDC, "The masses of some students, in kg, are: " + ", ".join(map(str, mass)) + ". The masses are grouped as 40–44, 45–49, 50–54 and 55–59. What is the frequency of the class 45–49?",
  "$7$", ["$5$", "$3$", "$9$"], "C", r"""
The class 45–49 includes **both** end values, $45$ and $49$. The masses in it are

$45, 49, 47, 46, 49, 48, 45$

The frequency is $7$.

**Check:** the four classes have frequencies $3$, $7$, $4$ and $1$, and $3 + 7 + 4 + 1 = 15$, the number of students ✓

Option $5$ leaves out the two $49$s. Option $3$ leaves out both the $45$s and the $49$s. Option $9$ wrongly includes the two $50$s, which belong to the next class.
""", sum(45 <= v <= 49 for v in mass), [sum(45 <= v < 49 for v in mass), sum(45 < v < 49 for v in mass), sum(45 <= v <= 50 for v in mass)])
assert [sum(a <= v <= a + 4 for v in mass) for a in (40, 45, 50, 55)] == [3, 7, 4, 1] and len(mass) == 15

cl, clf = ["0–9", "10–19", "20–29", "30–39", "40–49"], [14, 9, 8, 6, 3]
q("medium", MMM, "The table shows the ages of 40 people. Which is the median class?\n\n" + tall("Age", cl, "People", clf),
  "10–19", ["0–9", "20–29", "40–49"], "D", r"""
The median class is the class that contains the middle of the data. Here $\frac{1}{2}N = \frac{1}{2} \times 40 = 20$.

Add the frequencies in order:

- up to 0–9: $14$
- up to 10–19: $14 + 9 = 23$

The $20$th person is past the first $14$ but within the first $23$, so the median class is 10–19.

Option 0–9 is the **modal** class, with the highest frequency. Option 20–29 is the middle row of the table, which ignores the frequencies. Option 40–49 is the class with the highest ages.
""", median_class(cl, clf), [mode(cl, clf), cl[2], cl[-1]])
assert sum(clf) == 40

q("medium", FDC, "In a frequency table, the class 60–69 has a frequency of 8. Which point is plotted for this class on a frequency polygon?",
  "$(64.5, 8)$", ["$(60, 8)$", "$(69.5, 8)$", "$(8, 64.5)$"], "A", r"""
In a frequency polygon, each frequency is plotted at the **mid-value** of its class:

mid-value $= \dfrac{60 + 69}{2} = 64.5$

The mid-value goes on the horizontal axis and the frequency on the vertical axis, so the point is $(64.5, 8)$.

Option $(60, 8)$ uses the lower class limit. Option $(69.5, 8)$ uses the upper class boundary. Option $(8, 64.5)$ has the coordinates the wrong way round.
""", f"$({(60 + 69) / 2}, 8)$", ["$(60, 8)$", f"$({(69 + 70) / 2}, 8)$", f"$(8, {(60 + 69) / 2})$"])

q("medium", FDC, r"On a pie chart of the staff of a school, teachers have an angle of $252^\circ$, cleaners $72^\circ$ and clerks $36^\circ$. What is the ratio of clerks to teachers, in its simplest form?",
  "$1 : 7$", ["$7 : 1$", "$1 : 10$", "$1 : 2$"], "B", r"""
The angles are proportional to the numbers of people, so compare the angles directly:

clerks $:$ teachers $= 36 : 252 = 1 : 7$

(Divide both by $36$.)

Option $7 : 1$ is teachers to clerks, the wrong order. Option $1 : 10$ compares the clerks with the **whole** staff, $36 : 360$. Option $1 : 2$ compares the clerks with the cleaners, $36 : 72$.
""", Ratio(36, 252), [Ratio(252, 36), Ratio(36, 360), Ratio(36, 72)])
assert 252 + 72 + 36 == 360

s, sf = [0, 1, 2, 3, 4, 5], [3, 5, 8, 10, 8, 6]
tot = sum(sf)
q("medium", FDC, "The table shows the marks of some students in a quiz. What percentage of the students scored 3 marks or more?\n\n" + table("Marks", s, "Students", sf),
  r"$60\%$", [r"$35\%$", r"$40\%$", r"$24\%$"], "C", r"""
Total number of students $= 3 + 5 + 8 + 10 + 8 + 6 = 40$

"3 marks or more" means $3$, $4$ or $5$ marks: $10 + 8 + 6 = 24$ students

Percentage $= \dfrac{24}{40} \times 100\% = 60\%$

Option $35\%$ leaves out the students who scored exactly $3$: $\frac{14}{40}$. Option $40\%$ is the percentage who scored **less** than $3$. Option $24\%$ uses the number of students as the percentage.
""", F(sum(sf[3:]), tot) * 100, [F(sum(sf[4:]), tot) * 100, F(sum(sf[:3]), tot) * 100, sum(sf[3:])])

# ======================= HARD =======================
hc, hf = ["10–19", "20–29", "30–39", "40–49"], [4, 10, 16, 12]
i = hf.index(max(hf)); L, d1, d2 = F(59, 2), hf[i] - hf[i - 1], hf[i] - hf[i + 1]
# the diagonals of the tallest block: (L, top) to (L+10, next height) and (L+10, top) to (L, previous height)
t = F(d1, d1 + d2)
assert hf[i] - t * d2 == hf[i - 1] + t * d1  # both lines have the same height there, so they cross at L + 10t
q("hard", MMM, "The table shows the marks of some students, all whole numbers. A histogram is drawn and used to estimate the mode. What value does it give?\n\n" + tall("Marks", hc, "Students", hf),
  "$35.5$", ["$34.5$", "$33.5$", "$36$"], "D", r"""
The modal class is 30–39, with boundaries $29.5$ and $39.5$ and width $10$.

On the histogram, the mode is found by joining the top corners of the tallest block to the corners of the blocks beside it. The two lines cross at a point that divides the class width in the ratio $d_1 : d_2$:

- $d_1 = 16 - 10 = 6$ (above the class before)
- $d_2 = 16 - 12 = 4$ (above the class after)

Mode $= 29.5 + \dfrac{6}{6 + 4} \times 10 = 29.5 + 6 = 35.5$

The mode leans towards the class after, because $12$ is more than $10$.

Option $34.5$ is just the mid-value of the modal class. Option $33.5$ uses $d_2$ in place of $d_1$: $29.5 + 4$. Option $36$ starts from the class limit $30$ instead of the boundary $29.5$.
""", L + t * 10, [F(30 + 39, 2), L + F(d2, d1 + d2) * 10, 30 + t * 10])

w = [w for w in range(1, 360) if w + (w + 40) + F(w, 2) == 360]
assert len(w) == 1; w = w[0]
per = F(540, 360)
q("hard", FDC, r"A pie chart shows how 540 students get to school: on foot, by bus or by car. The angle for bus is $40^\circ$ more than the angle for foot, and the angle for car is half the angle for foot. How many students go on foot?",
  "$192$", ["$128$", "$252$", "$96$"], "A", r"""
Let the angle for foot be $x$. Then bus is $x + 40$ and car is $\dfrac{x}{2}$:

$x + (x + 40) + \dfrac{x}{2} = 360$

$\dfrac{5x}{2} = 320$, so $x = 128^\circ$

Number on foot $= \dfrac{128}{360} \times 540 = 192$

**Check:** bus is $168^\circ$, or $252$ students, and car is $64^\circ$, or $96$ students. $192 + 252 + 96 = 540$ ✓

Option $128$ is the angle, not the number of students. Option $252$ is the number who go by bus. Option $96$ is the number who go by car.
""", w * per, [w, (w + 40) * per, F(w, 2) * per])

xv = [x for x in range(1, 41) if x + 2 * x + 12 + (3 * x - 2) == 40]
assert len(xv) == 1; xv = xv[0]
uf = [xv, 2 * xv, 12, 3 * xv - 2]
q("hard", MMM, "The table shows the scores of 40 players in a game. Find the modal score.\n\n" + table("Score", [1, 2, 3, 4], "Players", ["x", "2x", 12, "3x - 2"]),
  "$4$", ["$3$", "$13$", "$5$"], "B", r"""
The frequencies add up to $40$:

$x + 2x + 12 + (3x - 2) = 40$

$6x + 10 = 40$, so $x = 5$

The frequencies are $5$, $10$, $12$ and $13$. The highest is $13$, for a score of $4$, so the modal score is $4$.

Option $3$ assumes $12$ is the highest frequency because it is the only number shown; find $x$ first. Option $13$ is the frequency of the mode, not the score. Option $5$ is the value of $x$.
""", mode([1, 2, 3, 4], uf), [3, max(uf), xv])

q("hard", FDC, "Two rectangles of a histogram have widths of 5 units and 10 units. The first is 6 units high and represents 30 people. The second is 4 units high. How many people does the second rectangle represent?",
  "$40$", ["$20$", "$60$", "$10$"], "C", r"""
In a histogram the **area** of a rectangle represents the frequency.

- First rectangle: area $= 5 \times 6 = 30$ square units, for $30$ people. So $1$ square unit represents $1$ person.
- Second rectangle: area $= 10 \times 4 = 40$ square units, so it represents $40$ people.

Heights can only be compared directly when the class widths are equal.

Option $20$ compares the heights only: $30 \times \frac{4}{6}$. Option $60$ compares the widths only: $30 \times \frac{10}{5}$. Option $10$ is how many **more** people the second rectangle represents.
""", F(30, 5 * 6) * 10 * 4, [30 * F(4, 6), 30 * F(10, 5), 40 - 30])

k, kf = [2, 3, 4, 5, 6], [4, 6, 5, 3, 2]
v = sorted(spread(k, kf))
q("hard", MMM, "The table shows the number of books read by 20 students in a term. Find the median.\n\n" + table("Books", k, "Students", kf),
  "$3.5$", ["$3$", "$4$", "$5$"], "D", r"""
With $20$ students, the median is the average of the $10$th and $11$th values, in order.

- The first $4$ students read $2$ books.
- The next $6$ read $3$ books. These are students $5$ to $10$.
- The next $5$ read $4$ books. These are students $11$ to $15$.

The $10$th value is $3$ and the $11$th value is $4$:

Median $= \dfrac{3 + 4}{2} = 3.5$

Option $3$ uses the $10$th value only (it is also the mode). Option $4$ uses the $11$th value only. Option $5$ is a frequency, the number of students who read $4$ books.
""", median(k, kf), [v[9], v[10], kf[2]])
assert len(v) == 20 and mode(k, kf) == 3

q("hard", FDC, r"Pie charts are drawn for two schools. In School X, which has 800 students, the sector for boarders is $135^\circ$. In School Y, which has 1,200 students, it is $120^\circ$. How many more boarders does School Y have than School X?",
  "$100$", ["$15$", "$400$", "$50$"], "A", r"""
The circles represent **different** totals, so work out each number of boarders:

- School X: $\dfrac{135}{360} \times 800 = \dfrac{3}{8} \times 800 = 300$
- School Y: $\dfrac{120}{360} \times 1\,200 = \dfrac{1}{3} \times 1\,200 = 400$

School Y has $400 - 300 = 100$ more boarders, even though its sector is smaller.

Option $15$ subtracts the angles. Option $400$ is the number of boarders in School Y. Option $50$ takes $\frac{15}{360}$ of $1\,200$, which treats both charts as if they were for School Y.
""", F(120, 360) * 1200 - F(135, 360) * 800, [135 - 120, F(120, 360) * 1200, F(15, 360) * 1200])

mids = [12, 17, 22, 27]
wid = mids[1] - mids[0]
q("hard", FDC, "The points of a frequency polygon are plotted at the mid-values 12, 17, 22 and 27. The data are whole numbers and the classes have equal widths. What are the class limits of the class with mid-value 22?",
  "20–24", ["17–27", "22–26", "22–27"], "B", r"""
The mid-values go up by $5$, so each class has a width of $5$ and holds $5$ whole numbers.

$22$ is the middle one, so there are two numbers on each side of it: $20, 21, 22, 23, 24$.

The class is 20–24.

**Check:** $\dfrac{20 + 24}{2} = 22$ ✓ The next class, 25–29, has mid-value $27$ ✓

Option 17–27 uses the mid-values of the classes on either side. Option 22–26 has the right width, but starts at the mid-value. Option 22–27 runs from this mid-value to the next one.
""", f"{22 - wid // 2}–{22 + wid // 2}", [f"{mids[1]}–{mids[3]}", f"22–{22 + wid - 1}", f"{mids[2]}–{mids[3]}"])

paper.write(sys.argv[1])
