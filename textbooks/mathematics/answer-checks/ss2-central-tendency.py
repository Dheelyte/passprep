r"""SS2 Measures of central tendency questions (New General Mathematics SS2, Chapter 8).

Original questions that follow the chapter: mean, working mean, median and mode of ungrouped data,
frequency tables, choosing an average, average rates and mixtures.
None copy the book's examples or exercises, and none repeat the SS1 questions.

Checks: see mcq.py. Averages are also worked out with Python's statistics module.
Usage: python3 ss2-central-tendency.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from statistics import median, mode
from mcq import Paper, Ratio

paper = Paper("Mathematics", "Statistics")
def q(diff, *rest, **kw): paper.q(diff, "Mean, median and mode", *rest, **kw)
def mean(v): return F(sum(F(x) for x in v), len(v))
def spread(table): return [x for x, f in table.items() for _ in range(f)]

# ======================= EASY =======================
d = [6, 13, 9, 17, 10]
q("easy", "Find the mean of $6$, $13$, $9$, $17$ and $10$.",
  "$11$", ["$55$", "$13.75$", "$10$"], "A", r"""
Mean $= \dfrac{\text{sum of the numbers}}{\text{how many numbers there are}}$

$= \dfrac{6 + 13 + 9 + 17 + 10}{5} = \dfrac{55}{5} = 11$

Option $55$ is the sum; divide it by $5$. Option $13.75$ divides by $4$ instead of $5$. Option $10$ is the median.
""", mean(d), [sum(d), F(sum(d), 4), median(d)])

d = [9, 3, 14, 20, 6]
q("easy", "Find the median of $9$, $3$, $14$, $20$ and $6$.",
  "$9$", ["$14$", "$10.4$", "$11.5$"], "B", r"""
Put the numbers in order first:

$3, 6, 9, 14, 20$

The middle number is the third one, $9$.

Option $14$ is the middle number of the list **before** it is put in order. Option $10.4$ is the mean, $52 \div 5$. Option $11.5$ is halfway between the smallest and the largest numbers.
""", median(d), [d[2], mean(d), F(3 + 20, 2)])

d = [5, 8, 3, 8, 6, 5, 8, 2]
q("easy", "Find the mode of $5$, $8$, $3$, $8$, $6$, $5$, $8$ and $2$.",
  "$8$", ["$3$", "$5$", "$5.5$"], "C", r"""
The mode is the number that appears most often.

$8$ appears three times, $5$ appears twice, and the others appear once. The mode is $8$.

Option $3$ is how many times $8$ appears, not the number itself. Option $5$ is also repeated, but only twice. Option $5.5$ is the median.
""", mode(d), [d.count(8), 5, F(5 + 6, 2)])
assert median(d) == 5.5

d = [F("2.6"), F("7.1"), F("4.3"), F("5.9")]
q("easy", "Find the median of $2.6$, $7.1$, $4.3$ and $5.9$.",
  "$5.1$", ["$5.7$", "$4.3$", "$5.9$"], "D", r"""
In order: $2.6, 4.3, 5.9, 7.1$

There are four numbers, so the median is the mean of the two in the middle:

$\dfrac{4.3 + 5.9}{2} = \dfrac{10.2}{2} = 5.1$

Option $5.7$ uses $7.1$ and $4.3$, the middle two **before** putting the list in order. Options $4.3$ and $5.9$ each use only one of the two middle numbers.
""", median(d), [(d[1] + d[2]) / 2, d[2], d[3]])

q("easy", "The mean of $8$ numbers is $13$. What is the sum of the numbers?",
  "$104$", ["$21$", "$1.625$", "$5$"], "A", r"""
Mean $= \dfrac{\text{sum}}{\text{how many}}$, so sum $=$ mean $\times$ how many.

Sum $= 13 \times 8 = 104$

Option $21$ adds $8$ and $13$. Option $1.625$ divides $13$ by $8$ instead of multiplying. Option $5$ subtracts $8$ from $13$.
""", 13 * 8, [13 + 8, F(13, 8), 13 - 8])

a6, d6 = "The mode", ["The mean", "The median", "The total"]
q("easy", "A shop owner wants to know which size of shoe to buy most of for the shop. Which figure from last month's sales is the most useful?",
  a6, d6, "B", r"""
The mode is the value that appears most often, so the modal size is the size that most customers bought.

Option "The mean" can give a size that doesn't exist, such as $7.3$. Option "The median" gives the middle size, which may not be the most popular. Option "The total" gives the number of pairs sold but says nothing about the sizes.
""", a6, d6, hand=True)

q("easy", "Six numbers are compared with a working mean of $50$. The sum of their deviations from $50$ is $-12$. Find the true mean of the numbers.",
  "$48$", ["$52$", "$38$", "$44$"], "C", r"""
True mean $=$ working mean $+ \dfrac{\text{sum of deviations}}{\text{how many numbers}}$

$= 50 + \dfrac{-12}{6} = 50 - 2 = 48$

Option $52$ adds the $2$ instead of subtracting it. Option $38$ subtracts the whole $12$ without dividing by $6$. Option $44$ subtracts $6$, the number of numbers.
""", 50 + F(-12, 6), [50 + F(12, 6), 50 - 12, 50 - 6])

q("easy", "A car travels $90$ km in $2$ hours and then $60$ km in $1$ hour. Find its average speed for the whole journey.",
  "$50$ km/h", ["$52.5$ km/h", "$75$ km/h", "$150$ km/h"], "D", r"""
Average speed $= \dfrac{\text{total distance}}{\text{total time}} = \dfrac{90 + 60}{2 + 1} = \dfrac{150}{3} = 50$ km/h

Option $52.5$ km/h is the mean of the two speeds, $45$ km/h and $60$ km/h; the car did not travel for the same time at each speed. Option $75$ km/h divides by $2$ instead of $3$. Option $150$ km/h is the total distance.
""", F(90 + 60, 2 + 1), [(F(90, 2) + 60) / 2, F(150, 2), 150])

# ======================= MEDIUM =======================
x = 5
assert mean([x, x + 3, 2 * x, 8, 14]) == 9
q("medium", "The mean of $x$, $x + 3$, $2x$, $8$ and $14$ is $9$. Find $x$.",
  "$5$", ["$20$", r"$\frac{20}{3}$", "$2.75$"], "A", r"""
The sum of the five numbers is $5 \times 9 = 45$:

$x + (x + 3) + 2x + 8 + 14 = 45$

$4x + 25 = 45$

$4x = 20$, so $x = 5$

**Check:** $5 + 8 + 10 + 8 + 14 = 45$ ✓

Option $20$ is the value of $4x$. Option $\frac{20}{3}$ adds the $x$ terms wrongly, as $3x$. Option $2.75$ uses $4 \times 9 = 36$ for the sum, but there are five numbers.
""", x, [20, F(20, 3), F(36 - 25, 4)])

q("medium", "The mean of six numbers is $15$. When one of the numbers is removed, the mean of the other five is $13$. Which number was removed?",
  "$25$", ["$2$", "$12$", "$28$"], "B", r"""
Work with the sums:

- sum of the six numbers $= 6 \times 15 = 90$
- sum of the other five $= 5 \times 13 = 65$

Number removed $= 90 - 65 = 25$

Option $2$ is the difference between the two means. Option $12$ uses $6 \times 13$ for the second sum, but only five numbers are left. Option $28$ adds the two means.
""", 6 * 15 - 5 * 13, [15 - 13, 6 * 15 - 6 * 13, 15 + 13])

t = {0: 4, 1: 6, 2: 5, 3: 3, 4: 2}
q("medium", r"""The table shows the goals scored by a team in $20$ matches. Find the mean number of goals per match.

$\begin{array}{l|ccccc} \text{Goals} & 0 & 1 & 2 & 3 & 4 \\ \hline \text{Matches} & 4 & 6 & 5 & 3 & 2 \end{array}$""",
  "$1.65$", ["$2$", "$6.6$", "$4$"], "C", r"""
Multiply each number of goals by the number of matches, then add:

$0 \times 4 + 1 \times 6 + 2 \times 5 + 3 \times 3 + 4 \times 2 = 0 + 6 + 10 + 9 + 8 = 33$

Mean $= \dfrac{33}{20} = 1.65$

Option $2$ is the mean of $0, 1, 2, 3, 4$, which ignores the number of matches. Option $6.6$ divides $33$ by $5$, the number of columns. Option $4$ is $20 \div 5$, the mean number of matches in a column.
""", mean(spread(t)), [mean(t), F(33, 5), F(20, 5)])
assert sum(t.values()) == 20

t = {5: 4, 6: 6, 7: 5, 8: 9, 9: 6}
v = spread(t); assert len(v) == 30
q("medium", r"""The table shows the shoe sizes of $30$ students. Find the median shoe size.

$\begin{array}{l|ccccc} \text{Size} & 5 & 6 & 7 & 8 & 9 \\ \hline \text{Students} & 4 & 6 & 5 & 9 & 6 \end{array}$""",
  "$7.5$", ["$7$", "$8$", "$6$"], "D", r"""
There are $30$ students, so the median is the mean of the 15th and 16th sizes.

Add up the students: $4$, then $4 + 6 = 10$, then $10 + 5 = 15$, then $15 + 9 = 24$.

- The 15th size is the last of the size $7$s.
- The 16th size is the first of the size $8$s.

Median $= \dfrac{7 + 8}{2} = 7.5$

Option $7$ is only the 15th size (and the middle of the top row). Option $8$ is the mode. Option $6$ is $30 \div 5$, the mean number of students for each size.
""", median(v), [v[14], mode(v), F(30, 5)])

q("medium", "In a test, the mean mark of $20$ boys was $54$ and the mean mark of $30$ girls was $64$. Find the mean mark of all $50$ students.",
  "$60$", ["$59$", "$58$", "$118$"], "A", r"""
Find the total marks first:

- boys: $20 \times 54 = 1\,080$
- girls: $30 \times 64 = 1\,920$

Mean $= \dfrac{1\,080 + 1\,920}{50} = \dfrac{3\,000}{50} = 60$

Option $59$ is the mean of $54$ and $64$; the two groups are not the same size. Option $58$ swaps the numbers of boys and girls. Option $118$ just adds the two means.
""", F(20 * 54 + 30 * 64, 50), [F(54 + 64, 2), F(30 * 54 + 20 * 64, 50), 54 + 64])

q("medium", "Amina drives $60$ km to a village at $30$ km/h and comes back along the same road at $60$ km/h. Find her average speed for the whole journey.",
  "$40$ km/h", ["$45$ km/h", "$20$ km/h", "$90$ km/h"], "B", r"""
Find the total distance and the total time:

- distance: $60 + 60 = 120$ km
- time: $\dfrac{60}{30} + \dfrac{60}{60} = 2 + 1 = 3$ hours

Average speed $= \dfrac{120}{3} = 40$ km/h

Option $45$ km/h is the mean of the two speeds; she spends longer at the slower speed. Option $20$ km/h uses only $60$ km for the distance. Option $90$ km/h adds the two speeds.
""", 120 / (F(60, 30) + F(60, 60)), [F(30 + 60, 2), F(60, 3), 30 + 60])

q("medium", "$4$ kg of rice costing ₦1,500 per kg is mixed with $6$ kg of rice costing ₦1,800 per kg. Find the cost of $1$ kg of the mixture.",
  "₦1,680", ["₦1,650", "₦1,620", "₦16,800"], "C", r"""
Total cost $= 4 \times 1\,500 + 6 \times 1\,800 = 6\,000 + 10\,800 = 16\,800$ naira

Total mass $= 4 + 6 = 10$ kg

Cost of $1$ kg $= 16\,800 \div 10$ = ₦1,680

Option ₦1,650 is the mean of the two prices, which is right only for equal masses. Option ₦1,620 swaps the two masses. Option ₦16,800 is the cost of all $10$ kg.
""", F(4 * 1500 + 6 * 1800, 10), [F(1500 + 1800, 2), F(6 * 1500 + 4 * 1800, 10), 4 * 1500 + 6 * 1800])

d = [60000, 65000, 70000, 75000, 400000]
assert median(d) == 70000 and mean(d) == 134000 and len(set(d)) == 5
a16, d16 = "The median, ₦70,000", ["The mean, ₦134,000", "The mode, ₦60,000", "The mean, ₦70,000"]
q("medium", "Five workers earn ₦60,000, ₦65,000, ₦70,000, ₦75,000 and ₦400,000 a month. Which average best shows what a typical worker earns, and what is its value?",
  a16, d16, "D", r"""
One pay, ₦400,000, is far bigger than the rest. It pulls the mean up to

$670\,000 \div 5$ = ₦134,000

which is much more than four of the five workers earn. The median is the middle value, ₦70,000, and is close to what most of them earn.

Option "The mean, ₦134,000" has the correct mean, but it isn't typical. Option "The mode, ₦60,000" is wrong because every value appears once, so there is no mode. Option "The mean, ₦70,000" gives the value of the median the wrong name.
""", a16, d16, hand=True)

x = F(30, 4)
assert mean([2, 5, x, 11, 12]) == x == median([2, 5, x, 11, 12])
q("medium", "The numbers $2$, $5$, $x$, $11$ and $12$ are in order of size. Their mean is equal to their median. Find $x$.",
  "$7.5$", ["$8$", "$6$", "$30$"], "A", r"""
The numbers are in order, so the median is the middle one, $x$. The mean is also $x$:

$\dfrac{2 + 5 + x + 11 + 12}{5} = x$

$30 + x = 5x$

$4x = 30$, so $x = 7.5$

**Check:** $37.5 \div 5 = 7.5$ ✓

Option $8$ is halfway between $5$ and $11$. Option $6$ is $30 \div 5$, which leaves $x$ out of the sum. Option $30$ is the sum of the other four numbers.
""", x, [F(5 + 11, 2), F(30, 5), 30])

d = [10, 11, 15]; assert mean(d) == 12
q("medium", "The mean of a set of numbers is $12$. Each number is multiplied by $3$, and then $5$ is subtracted from each result. Find the new mean.",
  "$31$", ["$36$", "$21$", "$12$"], "B", r"""
When every number in a set is changed in the same way, the mean changes in that way too:

New mean $= 3 \times 12 - 5 = 31$

**Check with an easy set:** $10, 11, 15$ has mean $12$. The new set is $25, 28, 40$, and its mean is $93 \div 3 = 31$ ✓

Option $36$ forgets to subtract the $5$. Option $21$ subtracts the $5$ first: $3 \times (12 - 5)$. Option $12$ assumes that the mean does not change.
""", mean([3 * v - 5 for v in d]), [3 * 12, 3 * (12 - 5), 12])

q("medium", "The numbers $4$, $7$, $9$, $x$, $15$ and $20$ are in order of size. Their median is $11$. Find $x$.",
  "$13$", ["$11$", "$10$", "$12$"], "C", r"""
There are six numbers, so the median is the mean of the third and the fourth:

$\dfrac{9 + x}{2} = 11$

$9 + x = 22$, so $x = 13$

Option $11$ is the median itself. Option $10$ is halfway between $9$ and $11$. Option $12$ is halfway between $9$ and $15$, the numbers on each side of $x$.
""", 2 * 11 - 9, [11, F(9 + 11, 2), F(9 + 15, 2)])
assert median([4, 7, 9, 13, 15, 20]) == 11

# ======================= HARD =======================
r = Ratio(800 - 740, 740 - 650)
assert F(2 * 650 + 3 * 800, 5) == 740
q("hard", "In what ratio must beans costing ₦650 per kg and beans costing ₦800 per kg be mixed so that the mixture costs ₦740 per kg?",
  "$2 : 3$", ["$3 : 2$", "$1 : 1$", "$13 : 16$"], "D", r"""
Compare each price with the price of the mixture:

- each kg at ₦650 is ₦90 **below** ₦740
- each kg at ₦800 is ₦60 **above** ₦740

The amounts below and above must balance. Let there be $x$ kg of the first and $y$ kg of the second:

$90x = 60y$, so $x : y = 60 : 90 = 2 : 3$

**Check:** $\dfrac{2 \times 650 + 3 \times 800}{5} = \dfrac{3\,700}{5} = 740$ ✓

Option $3 : 2$ has the ratio the wrong way round. Option $1 : 1$ gives a mixture at ₦725. Option $13 : 16$ is the ratio of the two prices.
""", r, [Ratio(3, 2), Ratio(1, 1), Ratio(650, 800)])

s = [5, 5, 7, 8, 15]
assert mean(s) == 8 and median(s) == 7 and mode(s) == 5
q("hard", "Five whole numbers have a mean of $8$, a median of $7$ and only one mode, which is $5$. The largest number is $15$. Find the second largest number.",
  "$8$", ["$13$", "$11$", "$7$"], "A", r"""
Write the numbers in order. The third is the median, $7$, and the fifth is $15$.

The mode is $5$, so $5$ appears at least twice. Only the first two places are below $7$, so the numbers are

$5, 5, 7, x, 15$

The sum is $5 \times 8 = 40$:

$32 + x = 40$, so $x = 8$

Option $13$ counts the $5$ only once: $40 - 5 - 7 - 15$. Option $11$ is halfway between $7$ and $15$. Option $7$ would make $7$ appear twice, so there would be two modes, and the sum would be $39$.
""", 40 - 5 - 5 - 7 - 15, [40 - 5 - 7 - 15, F(7 + 15, 2), 7])

q("hard", "The mean mark of $20$ students was worked out as $56$. Later it was found that one mark of $37$ had been written as $73$ by mistake. Find the correct mean.",
  "$54.2$", ["$57.8$", "$52.35$", "$55$"], "B", r"""
Wrong sum $= 20 \times 56 = 1\,120$

Take out the wrong mark and put in the right one:

Correct sum $= 1\,120 - 73 + 37 = 1\,084$

Correct mean $= \dfrac{1\,084}{20} = 54.2$

Option $57.8$ adds the difference of $36$ to the sum instead of subtracting it. Option $52.35$ takes out $73$ but forgets to put in $37$. Option $55$ is the mean of $73$ and $37$, which leaves out the other students.
""", F(20 * 56 - 73 + 37, 20), [F(20 * 56 + 73 - 37, 20), F(20 * 56 - 73, 20), F(73 + 37, 2)])

k = next(k for k in range(1, 100) if mean(spread({1: 5, 2: 8, 3: k, 4: 6})) == F(5, 2))
q("hard", r"""The table shows the scores of some players in a game. The mean score is $2.5$. Find $k$.

$\begin{array}{l|cccc} \text{Score} & 1 & 2 & 3 & 4 \\ \hline \text{Players} & 5 & 8 & k & 6 \end{array}$""",
  "$5$", ["$24$", "$2.5$", r"$\frac{5}{6}$"], "C", r"""
Total score $= 1 \times 5 + 2 \times 8 + 3k + 4 \times 6 = 45 + 3k$

Number of players $= 5 + 8 + k + 6 = 19 + k$

$\dfrac{45 + 3k}{19 + k} = 2.5$

$45 + 3k = 47.5 + 2.5k$

$0.5k = 2.5$, so $k = 5$

**Check:** $\dfrac{45 + 15}{24} = \dfrac{60}{24} = 2.5$ ✓

Option $24$ is the total number of players. Option $2.5$ is the value of $0.5k$. Option $\frac{5}{6}$ leaves $k$ out of the number of players: $45 + 3k = 47.5$.
""", k, [19 + k, F(5, 2), (F("47.5") - 45) / 3])

q("hard", "The average speed for a journey of $240$ km was $48$ km/h. The first $60$ km was covered at $60$ km/h. Find the average speed for the rest of the journey.",
  "$45$ km/h", ["$36$ km/h", "$54$ km/h", "$60$ km/h"], "D", r"""
Work with the times:

- whole journey: $\dfrac{240}{48} = 5$ hours
- first part: $\dfrac{60}{60} = 1$ hour

The rest is $240 - 60 = 180$ km in $5 - 1 = 4$ hours.

Average speed $= \dfrac{180}{4} = 45$ km/h

Option $36$ km/h divides $180$ km by all $5$ hours. Option $54$ km/h is the mean of $48$ and $60$. Option $60$ km/h divides the whole $240$ km by $4$ hours.
""", F(240 - 60, F(240, 48) - F(60, 60)), [F(180, 5), F(48 + 60, 2), F(240, 4)])

c = F(6 * 4200 + 4 * 5700, 10)
q("hard", "A trader mixes $6$ bags of garri costing ₦4,200 each with $4$ bags of the same size costing ₦5,700 each. At what price per bag must the mixture be sold to make a profit of $25\\%$?",
  "₦6,000", ["₦4,800", "₦6,187.50", "₦6,400"], "A", r"""
Total cost $= 6 \times 4\,200 + 4 \times 5\,700 = 25\,200 + 22\,800 = 48\,000$ naira

Cost per bag $= 48\,000 \div 10$ = ₦4,800

Selling price $= 125\%$ of the cost $= 1.25 \times 4\,800$ = ₦6,000

Option ₦4,800 is the cost price per bag, with no profit. Option ₦6,187.50 uses ₦4,950, the mean of the two prices, as the cost. Option ₦6,400 divides by $0.75$, which makes the profit $25\%$ of the **selling** price.
""", c * F(5, 4), [c, F(4200 + 5700, 2) * F(5, 4), c / F(3, 4)])

n = next(n for n in range(1, 100) if F(20 * n + 50, n + 1) == 23)
q("hard", "The mean of a set of numbers is $20$. When the number $50$ is added to the set, the mean becomes $23$. How many numbers were in the set at first?",
  "$9$", ["$10$", "$27$", "$3$"], "B", r"""
Let there be $n$ numbers at first. Their sum is $20n$.

After $50$ is added, there are $n + 1$ numbers with a mean of $23$:

$20n + 50 = 23(n + 1)$

$20n + 50 = 23n + 23$

$3n = 27$, so $n = 9$

**Check:** $\dfrac{180 + 50}{10} = 23$ ✓

Option $10$ is the number of numbers **after** $50$ is added. Option $27$ is the value of $3n$. Option $3$ is the rise in the mean.
""", n, [n + 1, 3 * n, 23 - 20])

paper.write(sys.argv[1])
