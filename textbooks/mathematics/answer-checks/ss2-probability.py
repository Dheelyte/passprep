r"""SS2 Probability questions (New General Mathematics SS2, Chapter 11).

Original questions that follow the chapter: experimental and theoretical probability, events that
do not happen, mutually exclusive and independent events, outcome tables and tree diagrams.
Playing cards are left out, because not every student knows the pack.
None copy the book's examples or exercises.

Checks: see mcq.py. Most answers are found by listing every equally likely outcome and counting.
Usage: python3 ss2-probability.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from itertools import permutations, product
from mcq import Paper

paper = Paper("Mathematics", "Probability")
ONE, COMB = "Experimental and theoretical probability", "Addition and multiplication of probabilities"
q = paper.q

def prob(space, f):
    space = list(space)
    return F(sum(1 for s in space if f(s)), len(space))

die = range(1, 7)
dice = list(product(die, die))
def draw(bag, n): return permutations(range(len(bag)), n)      # n balls without replacement, by position

# ======================= EASY =======================
q("easy", ONE, "A fair die is thrown once. Find the probability of getting a prime number.",
  r"$\frac{1}{2}$", [r"$\frac{2}{3}$", r"$\frac{1}{3}$", r"$\frac{1}{6}$"], "A", r"""
The prime numbers on a die are $2$, $3$ and $5$. That is $3$ out of $6$ equally likely numbers:

$\dfrac{3}{6} = \dfrac{1}{2}$

Option $\frac{2}{3}$ counts $1$ as a prime number, but $1$ is not prime. Option $\frac{1}{3}$ counts only $3$ and $5$; $2$ is also prime. Option $\frac{1}{6}$ is the probability of one particular number.
""", prob(die, lambda n: n in (2, 3, 5)), [F(4, 6), F(2, 6), F(1, 6)])

t = {"Red": 18, "Blue": 27, "Green": 15}
q("easy", ONE, r"""A spinner is spun $60$ times. The table shows the results. Find the experimental probability of getting blue.

$\begin{array}{l|ccc} \text{Colour} & \text{Red} & \text{Blue} & \text{Green} \\ \hline \text{Times} & 18 & 27 & 15 \end{array}$""",
  r"$\frac{9}{20}$", [r"$\frac{1}{3}$", r"$\frac{9}{11}$", r"$\frac{11}{20}$"], "B", r"""
Experimental probability $= \dfrac{\text{number of times blue came up}}{\text{total number of spins}} = \dfrac{27}{60} = \dfrac{9}{20}$

Option $\frac{1}{3}$ assumes that the three colours are equally likely; an experimental probability uses the results. Option $\frac{9}{11}$ divides blue by the other two colours, $\frac{27}{33}$. Option $\frac{11}{20}$ is the probability of **not** getting blue.
""", F(t["Blue"], sum(t.values())), [F(1, 3), F(27, 18 + 15), F(18 + 15, 60)])

q("easy", ONE, "The probability that it will rain tomorrow is $0.35$. What is the probability that it will **not** rain tomorrow?",
  "$0.65$", ["$0.35$", "$0.75$", "$1.35$"], "C", r"""
The probability that an event happens and the probability that it doesn't happen add up to $1$:

$1 - 0.35 = 0.65$

Option $0.35$ is the probability that it **will** rain. Option $0.75$ is a subtraction mistake: $0.35 + 0.75$ is $1.1$, not $1$. Option $1.35$ adds instead of subtracting; a probability can't be more than $1$.
""", 1 - F("0.35"), [F("0.35"), F("0.75"), 1 + F("0.35")])

bag = "R" * 5 + "B" * 3 + "G" * 4
q("easy", ONE, "A bag contains $5$ red, $3$ blue and $4$ green balls. One ball is picked at random. Find the probability that it is green.",
  r"$\frac{1}{3}$", [r"$\frac{1}{2}$", r"$\frac{1}{4}$", r"$\frac{2}{3}$"], "D", r"""
There are $5 + 3 + 4 = 12$ balls, and $4$ of them are green:

$\dfrac{4}{12} = \dfrac{1}{3}$

Option $\frac{1}{2}$ compares green with the other balls, $\frac{4}{8}$, instead of with all $12$. Option $\frac{1}{4}$ is the probability of blue. Option $\frac{2}{3}$ is the probability of **not** green.
""", prob(bag, lambda c: c == "G"), [F(4, 8), prob(bag, lambda c: c == "B"), prob(bag, lambda c: c != "G")])

a5, d5 = r"$\frac{5}{4}$", ["$0$", "$1$", r"$\frac{3}{5}$"]
assert [0 <= v <= 1 for v in (F(5, 4), 0, 1, F(3, 5))] == [False, True, True, True]
q("easy", ONE, "Which of these **cannot** be the probability of an event?",
  a5, d5, "A", r"""
Every probability is from $0$ to $1$. $\frac{5}{4} = 1.25$ is more than $1$, so it can't be a probability.

Option $0$ is the probability of an event that is impossible. Option $1$ is the probability of an event that is certain. Option $\frac{3}{5}$ is between $0$ and $1$.
""", F(5, 4), [0, 1, F(3, 5)])

q("easy", COMB, "A fair coin is tossed and a fair die is thrown. Find the probability of getting a head **and** a number less than $3$.",
  r"$\frac{1}{6}$", [r"$\frac{1}{4}$", r"$\frac{5}{6}$", r"$\frac{1}{12}$"], "B", r"""
The coin and the die don't affect each other, so multiply the probabilities:

- P(head) $= \dfrac{1}{2}$
- P(less than $3$) $= \dfrac{2}{6} = \dfrac{1}{3}$ (the numbers $1$ and $2$)

$\dfrac{1}{2} \times \dfrac{1}{3} = \dfrac{1}{6}$

Option $\frac{1}{4}$ counts $3$ as well, but $3$ is not less than $3$. Option $\frac{5}{6}$ adds the two probabilities. Option $\frac{1}{12}$ is the probability of a head and one particular number.
""", prob(product("HT", die), lambda s: s[0] == "H" and s[1] < 3),
  [prob(product("HT", die), lambda s: s[0] == "H" and s[1] <= 3), F(1, 2) + F(1, 3), F(1, 12)])

q("easy", ONE, "The probability that a new torch is faulty is $0.04$. How many faulty torches would you expect in a box of $250$?",
  "$10$", ["$240$", "$100$", "$4$"], "C", r"""
Expected number $=$ probability $\times$ how many there are

$= 0.04 \times 250 = 10$

Option $240$ is the number of torches that are **not** faulty. Option $100$ uses $0.4$ instead of $0.04$. Option $4$ is the number expected in $100$ torches, not in $250$.
""", F("0.04") * 250, [250 - F("0.04") * 250, F("0.4") * 250, F("0.04") * 100])

n = range(1, 21)
q("easy", COMB, "A number is picked at random from the whole numbers $1$ to $20$. Find the probability that it is a multiple of $6$ **or** a multiple of $7$.",
  r"$\frac{1}{4}$", [r"$\frac{3}{20}$", r"$\frac{1}{10}$", r"$\frac{3}{200}$"], "D", r"""
- multiples of $6$: $6, 12, 18$ ($3$ numbers)
- multiples of $7$: $7, 14$ ($2$ numbers)

No number is in both lists, so add the probabilities:

$\dfrac{3}{20} + \dfrac{2}{20} = \dfrac{5}{20} = \dfrac{1}{4}$

Option $\frac{3}{20}$ counts only the multiples of $6$. Option $\frac{1}{10}$ counts only the multiples of $7$. Option $\frac{3}{200}$ multiplies the two probabilities; "or" means add.
""", prob(n, lambda k: k % 6 == 0 or k % 7 == 0), [F(3, 20), F(2, 20), F(3, 20) * F(2, 20)])

# ======================= MEDIUM =======================
q("medium", COMB, "Two fair dice are thrown together. Find the probability that the total is $8$.",
  r"$\frac{5}{36}$", [r"$\frac{1}{12}$", r"$\frac{1}{11}$", r"$\frac{1}{6}$"], "A", r"""
There are $6 \times 6 = 36$ equally likely results. The ones with a total of $8$ are

$(2, 6), (3, 5), (4, 4), (5, 3), (6, 2)$

That is $5$ results, so the probability is $\dfrac{5}{36}$.

Option $\frac{1}{12}$ is $\frac{3}{36}$: it counts $(2, 6)$ and $(6, 2)$ as one result, and $(3, 5)$ and $(5, 3)$ as one. Option $\frac{1}{11}$ treats the totals $2$ to $12$ as equally likely. Option $\frac{1}{6}$ is $\frac{6}{36}$, which counts $(4, 4)$ twice.
""", prob(dice, lambda d: sum(d) == 8), [F(3, 36), F(1, 11), F(6, 36)])

n = range(1, 31)
q("medium", COMB, "A number is picked at random from the whole numbers $1$ to $30$. Find the probability that it is a multiple of $3$ or a multiple of $5$.",
  r"$\frac{7}{15}$", [r"$\frac{8}{15}$", r"$\frac{1}{15}$", r"$\frac{2}{5}$"], "B", r"""
- multiples of $3$: $10$ numbers
- multiples of $5$: $6$ numbers
- multiples of both: $15$ and $30$, which are in **both** lists

Count the $2$ shared numbers only once: $10 + 6 - 2 = 14$

$\dfrac{14}{30} = \dfrac{7}{15}$

Option $\frac{8}{15}$ is $\frac{16}{30}$, which counts $15$ and $30$ twice. Option $\frac{1}{15}$ is the probability of a multiple of **both**. Option $\frac{2}{5}$ is $\frac{12}{30}$, which leaves out $15$ and $30$ completely.
""", prob(n, lambda k: k % 3 == 0 or k % 5 == 0), [F(16, 30), prob(n, lambda k: k % 15 == 0), prob(n, lambda k: (k % 3 == 0) != (k % 5 == 0))])

bag = "R" * 4 + "W" * 6
q("medium", COMB, "A bag contains $4$ red balls and $6$ white balls. A ball is picked at random, its colour is noted, and it is **put back**. Then a second ball is picked. Find the probability that both balls are red.",
  r"$\frac{4}{25}$", [r"$\frac{2}{15}$", r"$\frac{4}{5}$", r"$\frac{9}{25}$"], "C", r"""
The first ball is put back, so the probability is the same each time:

P(red) $= \dfrac{4}{10} = \dfrac{2}{5}$

P(both red) $= \dfrac{2}{5} \times \dfrac{2}{5} = \dfrac{4}{25}$

Option $\frac{2}{15}$ is $\frac{4}{10} \times \frac{3}{9}$, which is right only if the first ball is **not** put back. Option $\frac{4}{5}$ adds the probabilities instead of multiplying. Option $\frac{9}{25}$ is the probability that both are white.
""", prob(product(bag, bag), lambda s: s == ("R", "R")),
  [prob(draw(bag, 2), lambda s: all(bag[i] == "R" for i in s)), F(4, 10) + F(4, 10), prob(product(bag, bag), lambda s: s == ("W", "W"))])

bag = "G" * 5 + "Y" * 4
q("medium", COMB, "A box contains $5$ green pens and $4$ yellow pens. Two pens are picked at random, one after the other, **without replacement**. Find the probability that both are green.",
  r"$\frac{5}{18}$", [r"$\frac{25}{81}$", r"$\frac{1}{6}$", r"$\frac{20}{81}$"], "D", r"""
- first pen: P(green) $= \dfrac{5}{9}$
- one green pen is gone, so $4$ of the $8$ pens left are green: P(green) $= \dfrac{4}{8}$

P(both green) $= \dfrac{5}{9} \times \dfrac{4}{8} = \dfrac{20}{72} = \dfrac{5}{18}$

Option $\frac{25}{81}$ is $\frac{5}{9} \times \frac{5}{9}$, as if the first pen were put back. Option $\frac{1}{6}$ is the probability that both are yellow, $\frac{4}{9} \times \frac{3}{8}$. Option $\frac{20}{81}$ takes away the green pen but forgets that only $8$ pens are left.
""", prob(draw(bag, 2), lambda s: all(bag[i] == "G" for i in s)),
  [F(25, 81), prob(draw(bag, 2), lambda s: all(bag[i] == "Y" for i in s)), F(5, 9) * F(4, 9)])

a, b = F("0.7"), F("0.6")
q("medium", COMB, "The probability that Ngozi passes a test is $0.7$, and the probability that Sani passes it is $0.6$. The two events are independent. Find the probability that **exactly one** of them passes.",
  "$0.46$", ["$0.42$", "$0.88$", "$0.28$"], "A", r"""
There are two ways for exactly one of them to pass:

- Ngozi passes and Sani fails: $0.7 \times 0.4 = 0.28$
- Ngozi fails and Sani passes: $0.3 \times 0.6 = 0.18$

$0.28 + 0.18 = 0.46$

Option $0.42$ is the probability that **both** pass. Option $0.88$ is the probability that **at least** one passes, $1 - 0.3 \times 0.4$. Option $0.28$ counts only the first way.
""", a * (1 - b) + (1 - a) * b, [a * b, 1 - (1 - a) * (1 - b), a * (1 - b)])

q("medium", COMB, "A fair coin is tossed three times. Find the probability of getting **at least one** tail.",
  r"$\frac{7}{8}$", [r"$\frac{3}{8}$", r"$\frac{1}{8}$", r"$\frac{1}{2}$"], "B", r"""
"At least one tail" is everything except "no tails". It is quicker to subtract:

P(no tails) $=$ P(three heads) $= \dfrac{1}{2} \times \dfrac{1}{2} \times \dfrac{1}{2} = \dfrac{1}{8}$

P(at least one tail) $= 1 - \dfrac{1}{8} = \dfrac{7}{8}$

Option $\frac{3}{8}$ is the probability of **exactly** one tail. Option $\frac{1}{8}$ is the probability of no tails. Option $\frac{1}{2}$ is the probability of a tail in one toss.
""", prob(product("HT", repeat=3), lambda s: "T" in s), [prob(product("HT", repeat=3), lambda s: s.count("T") == 1), F(1, 8), F(1, 2)])

n1 = next(n for n in range(1, 200) if F(8, n) == F(2, 9))
q("medium", ONE, r"A bag contains only black balls and $8$ white balls. The probability of picking a white ball is $\frac{2}{9}$. How many **black** balls are in the bag?",
  "$28$", ["$36$", "$72$", "$20$"], "C", r"""
Let there be $n$ balls altogether:

$\dfrac{8}{n} = \dfrac{2}{9}$

$2n = 72$, so $n = 36$

Black balls $= 36 - 8 = 28$

**Check:** $\frac{8}{36} = \frac{2}{9}$ ✓

Option $36$ is the number of balls altogether. Option $72$ is the value of $2n$. Option $20$ subtracts the $8$ white balls twice.
""", n1 - 8, [n1, 2 * n1, n1 - 16])

t = {13: 6, 14: 12, 15: 15, 16: 7}
q("medium", ONE, r"""The table shows the ages of the students in a class. One student is chosen at random. Find the probability that the student is **at least** $15$ years old.

$\begin{array}{l|cccc} \text{Age (years)} & 13 & 14 & 15 & 16 \\ \hline \text{Students} & 6 & 12 & 15 & 7 \end{array}$""",
  r"$\frac{11}{20}$", [r"$\frac{7}{40}$", r"$\frac{33}{40}$", r"$\frac{3}{8}$"], "D", r"""
Total number of students $= 6 + 12 + 15 + 7 = 40$

"At least $15$" means $15$ or $16$: $15 + 7 = 22$ students

$\dfrac{22}{40} = \dfrac{11}{20}$

Option $\frac{7}{40}$ counts only the students **over** $15$. Option $\frac{33}{40}$ is for students of **at most** $15$. Option $\frac{3}{8}$ is $\frac{15}{40}$, for students of exactly $15$.
""", F(sum(v for k, v in t.items() if k >= 15), sum(t.values())), [F(7, 40), F(6 + 12 + 15, 40), F(15, 40)])

bag = "B" * 7 + "G" * 3
q("medium", COMB, "There are $7$ boys and $3$ girls in a club. Two of them are chosen at random. Find the probability that one is a boy and the other is a girl.",
  r"$\frac{7}{15}$", [r"$\frac{7}{30}$", r"$\frac{21}{50}$", r"$\frac{8}{15}$"], "A", r"""
There are two orders:

- boy then girl: $\dfrac{7}{10} \times \dfrac{3}{9} = \dfrac{21}{90}$
- girl then boy: $\dfrac{3}{10} \times \dfrac{7}{9} = \dfrac{21}{90}$

Add them: $\dfrac{42}{90} = \dfrac{7}{15}$

Option $\frac{7}{30}$ counts only one of the two orders. Option $\frac{21}{50}$ is $2 \times \frac{7}{10} \times \frac{3}{10}$, as if the first student could be chosen again. Option $\frac{8}{15}$ is the probability that both are boys or both are girls.
""", prob(draw(bag, 2), lambda s: bag[s[0]] != bag[s[1]]), [F(21, 90), 2 * F(7, 10) * F(3, 10), prob(draw(bag, 2), lambda s: bag[s[0]] == bag[s[1]])])

q("medium", COMB, r"$A$ and $B$ are **mutually exclusive** events. P$(A) = \frac{1}{4}$ and P$(B) = \frac{2}{5}$. Find the probability that **neither** $A$ nor $B$ happens.",
  r"$\frac{7}{20}$", [r"$\frac{13}{20}$", r"$\frac{9}{20}$", r"$\frac{9}{10}$"], "B", r"""
Mutually exclusive events can't happen together, so add their probabilities:

P($A$ or $B$) $= \dfrac{1}{4} + \dfrac{2}{5} = \dfrac{5 + 8}{20} = \dfrac{13}{20}$

P(neither) $= 1 - \dfrac{13}{20} = \dfrac{7}{20}$

Option $\frac{13}{20}$ is the probability that $A$ **or** $B$ happens. Option $\frac{9}{20}$ is $\frac{3}{4} \times \frac{3}{5}$, which is right for independent events, not mutually exclusive ones. Option $\frac{9}{10}$ is $1 - \frac{1}{4} \times \frac{2}{5}$.
""", 1 - F(1, 4) - F(2, 5), [F(1, 4) + F(2, 5), F(3, 4) * F(3, 5), 1 - F(1, 4) * F(2, 5)])

a19, d19 = "Getting a 2 and getting an odd number", ["Getting a 2 and getting an even number", "Getting a 5 and getting a prime number", "Getting a 3 and getting a number less than 4"]
S = [({2}, {1, 3, 5}), ({2}, {2, 4, 6}), ({5}, {2, 3, 5}), ({3}, {1, 2, 3})]
assert [not (x & y) for x, y in S] == [True, False, False, False]
q("medium", COMB, "A die is thrown once. Which two events are **mutually exclusive**?",
  a19, d19, "C", r"""
Mutually exclusive events can't happen at the same time.

$2$ is an even number, so one throw can't give a $2$ and an odd number. These two events are mutually exclusive.

Option "Getting a 2 and getting an even number": a throw of $2$ gives both. Option "Getting a 5 and getting a prime number": $5$ is prime, so a throw of $5$ gives both. Option "Getting a 3 and getting a number less than 4": a throw of $3$ gives both.
""", a19, d19)

# ======================= HARD =======================
bag = "R" * 4 + "B" * 3 + "W" * 2
q("hard", COMB, "A bag contains $4$ red, $3$ blue and $2$ white balls. Two balls are picked at random without replacement. Find the probability that they are the **same** colour.",
  r"$\frac{5}{18}$", [r"$\frac{29}{81}$", r"$\frac{13}{18}$", r"$\frac{1}{6}$"], "D", r"""
Work out each colour, then add:

- both red: $\dfrac{4}{9} \times \dfrac{3}{8} = \dfrac{12}{72}$
- both blue: $\dfrac{3}{9} \times \dfrac{2}{8} = \dfrac{6}{72}$
- both white: $\dfrac{2}{9} \times \dfrac{1}{8} = \dfrac{2}{72}$

$\dfrac{12 + 6 + 2}{72} = \dfrac{20}{72} = \dfrac{5}{18}$

Option $\frac{29}{81}$ is the answer when the first ball is put back. Option $\frac{13}{18}$ is the probability that the colours are different. Option $\frac{1}{6}$ is for two red balls only.
""", prob(draw(bag, 2), lambda s: bag[s[0]] == bag[s[1]]),
  [F(16 + 9 + 4, 81), prob(draw(bag, 2), lambda s: bag[s[0]] != bag[s[1]]), F(12, 72)])

p = [F(1, 2), F(2, 3), F(3, 4)]
none = (1 - p[0]) * (1 - p[1]) * (1 - p[2])
q("hard", COMB, r"The probabilities that three students can solve a problem, working alone, are $\frac{1}{2}$, $\frac{2}{3}$ and $\frac{3}{4}$. Find the probability that the problem is solved by **at least one** of them.",
  r"$\frac{23}{24}$", [r"$\frac{1}{4}$", r"$\frac{1}{24}$", r"$\frac{3}{4}$"], "A", r"""
First find the probability that **none** of them solves it:

$\dfrac{1}{2} \times \dfrac{1}{3} \times \dfrac{1}{4} = \dfrac{1}{24}$

P(at least one) $= 1 - \dfrac{1}{24} = \dfrac{23}{24}$

Option $\frac{1}{4}$ is the probability that **all three** solve it, $\frac{1}{2} \times \frac{2}{3} \times \frac{3}{4}$. Option $\frac{1}{24}$ is the probability that none of them solves it. Option $\frac{3}{4}$ is $1 - \frac{1}{4}$, the probability that **not all** of them solve it.
""", 1 - none, [p[0] * p[1] * p[2], none, 1 - p[0] * p[1] * p[2]])

n1 = next(n for n in range(2, 60) if F(n, n + 4) * F(n - 1, n + 3) == F(1, 3))
q("hard", COMB, r"A bag contains $4$ white balls and some red balls. Two balls are picked at random without replacement. The probability that both are red is $\frac{1}{3}$. How many red balls are in the bag?",
  "$6$", ["$10$", "$5$", "$4$"], "B", r"""
Let there be $n$ red balls. There are $n + 4$ balls altogether:

$\dfrac{n}{n + 4} \times \dfrac{n - 1}{n + 3} = \dfrac{1}{3}$

$3n(n - 1) = (n + 4)(n + 3)$

$3n^2 - 3n = n^2 + 7n + 12$

$2n^2 - 10n - 12 = 0$, so $n^2 - 5n - 6 = 0$

$(n - 6)(n + 1) = 0$, so $n = 6$

**Check:** $\frac{6}{10} \times \frac{5}{9} = \frac{30}{90} = \frac{1}{3}$ ✓

Option $10$ is the total number of balls. Option $5$ gives $\frac{5}{9} \times \frac{4}{8} = \frac{5}{18}$, not $\frac{1}{3}$. Option $4$ gives $\frac{4}{8} \times \frac{3}{7} = \frac{3}{14}$.
""", n1, [n1 + 4, 5, 4])

q("hard", COMB, r"A bus is late on $\frac{1}{5}$ of rainy days and on $\frac{1}{10}$ of dry days. The probability of rain on any day is $\frac{3}{10}$. Find the probability that the bus is late on a day chosen at random.",
  r"$\frac{13}{100}$", [r"$\frac{3}{50}$", r"$\frac{3}{20}$", r"$\frac{3}{10}$"], "C", r"""
Draw a tree: first rain or no rain, then late or not late.

- rain and late: $\dfrac{3}{10} \times \dfrac{1}{5} = \dfrac{3}{50} = \dfrac{6}{100}$
- dry and late: $\dfrac{7}{10} \times \dfrac{1}{10} = \dfrac{7}{100}$

P(late) $= \dfrac{6}{100} + \dfrac{7}{100} = \dfrac{13}{100}$

Option $\frac{3}{50}$ counts only the rainy days. Option $\frac{3}{20}$ is the mean of $\frac{1}{5}$ and $\frac{1}{10}$, but rainy days and dry days are not equally likely. Option $\frac{3}{10}$ adds $\frac{1}{5}$ and $\frac{1}{10}$.
""", F(3, 10) * F(1, 5) + F(7, 10) * F(1, 10), [F(3, 50), (F(1, 5) + F(1, 10)) / 2, F(1, 5) + F(1, 10)])

q("hard", COMB, "Two fair dice are thrown together. Find the probability that the **product** of the two numbers is greater than $20$.",
  r"$\frac{1}{6}$", [r"$\frac{2}{9}$", r"$\frac{1}{9}$", r"$\frac{5}{36}$"], "D", r"""
List the results with a product greater than $20$:

$(4, 6), (6, 4), (5, 5), (5, 6), (6, 5), (6, 6)$

The products are $24, 24, 25, 30, 30, 36$. That is $6$ out of $36$ results:

$\dfrac{6}{36} = \dfrac{1}{6}$

Option $\frac{2}{9}$ is $\frac{8}{36}$, which includes $(4, 5)$ and $(5, 4)$; their product is exactly $20$. Option $\frac{1}{9}$ is $\frac{4}{36}$, which counts $(4, 6)$ and $(6, 4)$ as one result, and $(5, 6)$ and $(6, 5)$ as one. Option $\frac{5}{36}$ leaves out $(5, 5)$.
""", prob(dice, lambda d: d[0] * d[1] > 20),
  [prob(dice, lambda d: d[0] * d[1] >= 20), F(len({tuple(sorted(d)) for d in dice if d[0] * d[1] > 20}), 36), F(5, 36)])

bag = "D" * 3 + "G" * 7
q("hard", COMB, "A box contains $10$ bulbs, and $3$ of them are bad. Three bulbs are picked at random without replacement. Find the probability that **exactly one** of them is bad.",
  r"$\frac{21}{40}$", [r"$\frac{7}{40}$", r"$\frac{441}{1000}$", r"$\frac{17}{24}$"], "A", r"""
One order is bad, good, good:

$\dfrac{3}{10} \times \dfrac{7}{9} \times \dfrac{6}{8} = \dfrac{126}{720} = \dfrac{7}{40}$

The bad bulb can be first, second or third, and each order has the same probability:

$3 \times \dfrac{7}{40} = \dfrac{21}{40}$

Option $\frac{7}{40}$ counts only one of the three orders. Option $\frac{441}{1000}$ is $3 \times \frac{3}{10} \times \frac{7}{10} \times \frac{7}{10}$, as if each bulb were put back. Option $\frac{17}{24}$ is the probability of **at least** one bad bulb.
""", prob(draw(bag, 3), lambda s: sum(bag[i] == "D" for i in s) == 1),
  [F(126, 720), 3 * F(3, 10) * F(7, 10) ** 2, prob(draw(bag, 3), lambda s: any(bag[i] == "D" for i in s))])

x = next(F(n, 100) for n in range(1, 100) if F(n, 100) + 2 * F(n, 100) + F("0.4") == 1)
q("hard", COMB, "A spinner can stop only on red, blue or green. The probability of green is $0.4$, and red is twice as likely as blue. The spinner is spun twice. Find the probability that it stops on red **both** times.",
  "$0.16$", ["$0.4$", "$0.04$", "$0.8$"], "B", r"""
The three probabilities add up to $1$. Let P(blue) $= x$, so P(red) $= 2x$:

$2x + x + 0.4 = 1$

$3x = 0.6$, so $x = 0.2$

P(red) $= 0.4$

The two spins are independent:

P(red both times) $= 0.4 \times 0.4 = 0.16$

Option $0.4$ is the probability of red in **one** spin. Option $0.04$ is the probability of blue both times, $0.2 \times 0.2$. Option $0.8$ adds $0.4$ and $0.4$ instead of multiplying.
""", (2 * x) ** 2, [2 * x, x ** 2, 4 * x])

paper.write(sys.argv[1])
