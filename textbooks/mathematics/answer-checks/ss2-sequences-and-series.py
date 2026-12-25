r"""SS2 Sequences and series questions (New General Mathematics SS2, Chapter 18).

Original questions that follow the chapter: rules and nth terms, arithmetic and geometric
progressions, their sums, and the sum to infinity.
None copy the book's examples or exercises.

Checks: see mcq.py. Answers are found by listing and adding the terms, not by the formulas that
the explanations use.
Usage: python3 ss2-sequences-and-series.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from mcq import Paper, LETTERS as L

paper = Paper("Mathematics", "Number and Numeration")
def q(diff, *rest, **kw): paper.q(diff, "Sequence and series", *rest, **kw)

def ap(a, d, n):
    out = [F(a)]
    while len(out) < n: out.append(out[-1] + d)
    return out
def gp(a, r, n):
    out = [F(a)]
    while len(out) < n: out.append(out[-1] * r)
    return out
def limit(a, r):
    """The sum to infinity: a/(1 - r), confirmed by adding 200 terms."""
    s = F(a) / (1 - r)
    assert abs(s - sum(gp(a, r, 200))) < F(1, 10**6)
    return s

# ======================= EASY =======================
q("easy", r"Find the next term of the sequence $3, 8, 13, 18, \dots$",
  "$23$", ["$22$", "$28$", "$36$"], "A", r"""
Each term is $5$ more than the one before it:

$18 + 5 = 23$

Option $22$ adds $4$ instead of $5$. Option $28$ adds $5$ twice, which gives the term after the next one. Option $36$ doubles the last term.
""", ap(3, 5, 5)[-1], [18 + 4, ap(3, 5, 6)[-1], 18 * 2])

u = lambda n: 2 * n * n - 1
q("easy", r"The $n$th term of a sequence is $2n^2 - 1$. Find the 6th term.",
  "$71$", ["$143$", "$23$", "$72$"], "B", r"""
Put $n = 6$. Square first, then multiply by $2$:

$2 \times 6^2 - 1 = 2 \times 36 - 1 = 72 - 1 = 71$

Option $143$ multiplies by $2$ before squaring: $12^2 - 1$. Option $23$ uses $6 \times 2$ for $6^2$: $2 \times 12 - 1$. Option $72$ forgets to subtract $1$.
""", u(6), [(2 * 6) ** 2 - 1, 2 * (6 * 2) - 1, 2 * 36])

g = [48, 36, 27]; assert F(g[1], g[0]) == F(g[2], g[1])
q("easy", r"Find the common ratio of the geometric progression $48, 36, 27, \dots$",
  r"$\frac{3}{4}$", [r"$\frac{4}{3}$", "$-12$", r"$\frac{1}{4}$"], "C", r"""
Common ratio $= \dfrac{\text{any term}}{\text{the term before it}} = \dfrac{36}{48} = \dfrac{3}{4}$

**Check:** $\frac{27}{36} = \frac{3}{4}$ ✓

Option $\frac{4}{3}$ is upside down; the terms are getting smaller, so the ratio is less than $1$. Option $-12$ is the difference between the first two terms. Option $\frac{1}{4}$ is the fraction **lost** each time, $\frac{12}{48}$.
""", F(36, 48), [F(48, 36), 36 - 48, F(48 - 36, 48)])

q("easy", r"Find the common difference of the arithmetic progression $17, 11, 5, -1, \dots$",
  "$-6$", ["$6$", r"$\frac{11}{17}$", "$17$"], "D", r"""
Common difference $=$ any term $-$ the term before it:

$11 - 17 = -6$

**Check:** $5 - 11 = -6$ and $-1 - 5 = -6$ ✓

Option $6$ loses the minus sign; the terms are decreasing. Option $\frac{11}{17}$ divides the terms, which is how to find a common **ratio**. Option $17$ is the first term.
""", 11 - 17, [17 - 11, F(11, 17), 17])

q("easy", r"Find the 10th term of the arithmetic progression $4, 7, 10, \dots$",
  "$31$", ["$34$", "$28$", "$40$"], "A", r"""
$a = 4$ and $d = 3$. Use $U_n = a + (n - 1)d$:

$U_{10} = 4 + 9 \times 3 = 4 + 27 = 31$

Option $34$ adds $3$ ten times instead of nine; it is the 11th term. Option $28$ adds $3$ eight times; it is the 9th term. Option $40$ multiplies the first term by $10$.
""", ap(4, 3, 10)[-1], [ap(4, 3, 11)[-1], ap(4, 3, 9)[-1], 4 * 10])

q("easy", "The first term of a geometric progression is $3$ and the common ratio is $2$. Find the 5th term.",
  "$48$", ["$96$", "$11$", r"$1\,296$"], "B", r"""
Use $U_n = ar^{n - 1}$:

$U_5 = 3 \times 2^4 = 3 \times 16 = 48$

Option $96$ uses $2^5$; it is the 6th term. Option $11$ **adds** $2$ each time instead of multiplying. Option $1\,296$ multiplies before finding the power: $(3 \times 2)^4$.
""", gp(3, 2, 5)[-1], [gp(3, 2, 6)[-1], ap(3, 2, 5)[-1], (3 * 2) ** 4])

q("easy", "Find the sum of the first $30$ positive whole numbers.",
  "$465$", ["$930$", "$900$", "$450$"], "C", r"""
$1 + 2 + 3 + \dots + 30$ is an arithmetic series with $a = 1$, $l = 30$ and $n = 30$:

$S = \dfrac{1}{2}n(a + l) = \dfrac{1}{2} \times 30 \times 31 = 465$

Option $930$ forgets the $\frac{1}{2}$. Option $900$ is $30 \times 30$. Option $450$ leaves out the first term in the bracket: $\frac{1}{2} \times 30 \times 30$.
""", sum(range(1, 31)), [2 * sum(range(1, 31)), 30 * 30, F(30 * 30, 2)])

q("easy", r"Find the sum to infinity of the geometric progression with first term $8$ and common ratio $\frac{1}{3}$.",
  "$12$", ["$24$", r"$\frac{32}{3}$", "$6$"], "D", r"""
$S = \dfrac{a}{1 - r} = \dfrac{8}{1 - \frac{1}{3}} = \dfrac{8}{\frac{2}{3}} = 8 \times \dfrac{3}{2} = 12$

Option $24$ divides by $r$ instead of $1 - r$. Option $\frac{32}{3}$ adds only the first two terms, $8 + \frac{8}{3}$. Option $6$ divides by $1 + r$.
""", limit(8, F(1, 3)), [8 / F(1, 3), sum(gp(8, F(1, 3), 2)), 8 / (1 + F(1, 3))])

# ======================= MEDIUM =======================
a, d = next((a, d) for a in range(-50, 51) for d in range(-20, 21) if a + 2 * d == 14 and a + 7 * d == 34)
q("medium", "The 3rd term of an arithmetic progression is $14$ and the 8th term is $34$. Find the first term.",
  "$6$", ["$2$", "$4$", "$10$"], "A", r"""
- 3rd term: $a + 2d = 14$ … (1)
- 8th term: $a + 7d = 34$ … (2)

(2) $-$ (1): $5d = 20$, so $d = 4$

From (1): $a = 14 - 8 = 6$

**Check:** $6, 10, 14, 18, 22, 26, 30, 34$ ✓

Option $2$ uses $a + 3d = 14$ for the 3rd term. Option $4$ is the common difference. Option $10$ is the 2nd term; it subtracts $d$ only once.
""", a, [14 - 3 * d, d, 14 - d])

terms = [t for t in ap(5, 4, 200) if t <= 101]; assert terms[-1] == 101
q("medium", r"How many terms are there in the arithmetic progression $5, 9, 13, \dots, 101$?",
  "$25$", ["$24$", "$25.25$", "$96$"], "B", r"""
$a = 5$, $d = 4$ and the last term is $101$:

$5 + (n - 1) \times 4 = 101$

$4(n - 1) = 96$

$n - 1 = 24$, so $n = 25$

Option $24$ is the value of $n - 1$, the number of **steps**. Option $25.25$ divides $101$ by $4$; the number of terms must be a whole number. Option $96$ is the difference between the last term and the first.
""", len(terms), [len(terms) - 1, F(101, 4), 101 - 5])

n = L["n"]; assert [5 * k + 2 for k in (1, 2, 3)] == [7, 12, 17]
q("medium", r"Find the $n$th term of the arithmetic progression $7, 12, 17, 22, \dots$",
  "$5n + 2$", ["$5n + 7$", "$n + 5$", "$7n + 5$"], "C", r"""
$a = 7$ and $d = 5$:

$U_n = a + (n - 1)d = 7 + 5(n - 1) = 7 + 5n - 5 = 5n + 2$

**Check:** $n = 1$ gives $7$ and $n = 2$ gives $12$ ✓

Option $5n + 7$ uses $nd$ instead of $(n - 1)d$; it gives $12$ for the first term. Option $n + 5$ is the rule "add $5$" written with $n$; it gives $6$ for the first term. Option $7n + 5$ has $a$ and $d$ in the wrong places.
""", 7 + (n - 1) * 5, [7 + n * 5, n + 5, 7 * n + 5])

q("medium", r"Find the sum of the first $20$ terms of the arithmetic progression $3, 7, 11, \dots$",
  "$820$", ["$860$", r"$1\,640$", "$79$"], "D", r"""
$a = 3$, $d = 4$ and $n = 20$:

$S = \dfrac{1}{2}n[2a + (n - 1)d]$

$= \dfrac{1}{2} \times 20 \times [6 + 19 \times 4]$

$= 10 \times 82 = 820$

Option $860$ uses $20 \times 4$ instead of $19 \times 4$. Option $1\,640$ forgets the $\frac{1}{2}$. Option $79$ is the 20th term, not the sum.
""", sum(ap(3, 4, 20)), [10 * (6 + 20 * 4), 2 * sum(ap(3, 4, 20)), ap(3, 4, 20)[-1]])

a, r = next((F(6, r), r) for r in range(1, 50) if 6 * r**3 == 162)
q("medium", "The 2nd term of a geometric progression is $6$ and the 5th term is $162$. Find the first term.",
  "$2$", ["$3$", "$18$", r"$\frac{2}{3}$"], "A", r"""
- 2nd term: $ar = 6$
- 5th term: $ar^4 = 162$

Divide: $r^3 = \dfrac{162}{6} = 27$, so $r = 3$

$a = \dfrac{6}{3} = 2$

**Check:** $2, 6, 18, 54, 162$ ✓

Option $3$ is the common ratio. Option $18$ is the 3rd term; divide by $r$ to go back, don't multiply. Option $\frac{2}{3}$ takes $r$ as $27 \div 3 = 9$ instead of the cube root of $27$.
""", a, [r, 6 * r, F(6, 9)])

q("medium", r"Find the sum of the first $6$ terms of the geometric progression $4, 12, 36, \dots$",
  r"$1\,456$", ["$972$", r"$2\,912$", "$484$"], "B", r"""
$a = 4$, $r = 3$ and $n = 6$:

$S = \dfrac{a(r^n - 1)}{r - 1} = \dfrac{4(3^6 - 1)}{3 - 1} = \dfrac{4 \times 728}{2} = 1\,456$

Option $972$ is the 6th term, $4 \times 3^5$. Option $2\,912$ forgets to divide by $r - 1 = 2$. Option $484$ is the sum of the first **five** terms.
""", sum(gp(4, 3, 6)), [gp(4, 3, 6)[-1], 4 * (3**6 - 1), sum(gp(4, 3, 5))])

q("medium", r"Find the sum to infinity of the geometric series $45 - 15 + 5 - \dots$",
  r"$\frac{135}{4}$", [r"$\frac{135}{2}$", "$35$", "$30$"], "C", r"""
$a = 45$ and $r = \dfrac{-15}{45} = -\dfrac{1}{3}$

$S = \dfrac{a}{1 - r} = \dfrac{45}{1 + \frac{1}{3}} = 45 \times \dfrac{3}{4} = \dfrac{135}{4}$

Option $\frac{135}{2}$ loses the minus sign of the common ratio: $45 \div \frac{2}{3}$. Option $35$ adds only the first three terms. Option $30$ adds only the first two terms.
""", limit(45, F(-1, 3)), [limit(45, F(1, 3)), 45 - 15 + 5, 45 - 15])

x = next(x for x in range(-50, 51) if (3 * x - 1) - (x + 2) == (4 * x + 1) - (3 * x - 1))
q("medium", "$x + 2$, $3x - 1$ and $4x + 1$ are three consecutive terms of an arithmetic progression. Find $x$.",
  "$5$", ["$-2$", "$1$", "$7$"], "D", r"""
In an arithmetic progression the differences are equal, so twice the middle term is the sum of the other two:

$2(3x - 1) = (x + 2) + (4x + 1)$

$6x - 2 = 5x + 3$

$x = 5$

**Check:** the terms are $7, 14, 21$ ✓

Option $-2$ forgets to double the middle term: $3x - 1 = 5x + 3$. Option $1$ makes a sign mistake at the last step, $3 - 2$. Option $7$ is the first of the three terms.
""", x, [F(-1 - 3, 2), 3 - 2, x + 2])

q("medium", "A hall has $15$ rows of seats. The first row has $20$ seats, and each of the other rows has $4$ seats more than the row in front of it. How many seats are there in the hall?",
  "$720$", [r"$1\,440$", "$76$", "$300$"], "A", r"""
The numbers of seats form an arithmetic progression with $a = 20$, $d = 4$ and $n = 15$:

$S = \dfrac{1}{2} \times 15 \times [2 \times 20 + 14 \times 4]$

$= \dfrac{1}{2} \times 15 \times 96 = 720$

Option $1\,440$ forgets the $\frac{1}{2}$. Option $76$ is the number of seats in the **last** row. Option $300$ takes every row as having $20$ seats.
""", sum(ap(20, 4, 15)), [2 * sum(ap(20, 4, 15)), ap(20, 4, 15)[-1], 15 * 20])

k = gp(3, 2, 30).index(384) + 1
q("medium", r"Which term of the geometric progression $3, 6, 12, \dots$ is $384$?",
  "The 8th", ["The 7th", "The 128th", "The 6th"], "B", r"""
$3 \times 2^{n - 1} = 384$

$2^{n - 1} = 128 = 2^7$

$n - 1 = 7$, so $n = 8$

Option "The 7th" stops at $n - 1$. Option "The 128th" is $384 \div 3$; that would be right only if $3$ were added each time. Option "The 6th" subtracts $1$ from $7$ instead of adding it.
""", f"The {k}th", [f"The {k - 1}th", f"The {ap(3, 3, 200).index(384) + 1}th", f"The {7 - 1}th"])

m = next(m for m in range(1, 200) if F(m, 8) == F(18, m))
q("medium", "$8$, $x$ and $18$ are three consecutive terms of a geometric progression, and $x$ is positive. Find $x$.",
  "$12$", ["$13$", "$144$", "$72$"], "C", r"""
In a geometric progression the ratios are equal:

$\dfrac{x}{8} = \dfrac{18}{x}$

$x^2 = 8 \times 18 = 144$

$x = 12$ (because $x$ is positive)

**Check:** $\frac{12}{8} = \frac{3}{2}$ and $\frac{18}{12} = \frac{3}{2}$ ✓

Option $13$ is halfway between $8$ and $18$, which would make an **arithmetic** progression. Option $144$ is $x^2$. Option $72$ takes half of $144$ instead of its square root.
""", m, [F(8 + 18, 2), 8 * 18, F(8 * 18, 2)])

# ======================= HARD =======================
S = lambda n: n * n + 3 * n
q("hard", "The sum of the first $n$ terms of a sequence is $n^2 + 3n$. Find the 8th term.",
  "$18$", ["$88$", "$70$", "$158$"], "D", r"""
The 8th term is the sum of the first $8$ terms minus the sum of the first $7$ terms:

- $S_8 = 64 + 24 = 88$
- $S_7 = 49 + 21 = 70$

8th term $= 88 - 70 = 18$

Option $88$ is the sum of the first $8$ terms. Option $70$ is the sum of the first $7$ terms. Option $158$ adds the two sums instead of subtracting.
""", S(8) - S(7), [S(8), S(7), S(8) + S(7)])

d = next(d for d in range(-20, 21) if sum(ap(6, d, 12)) == 270)
q("hard", "The first term of an arithmetic progression is $6$, and the sum of the first $12$ terms is $270$. Find the common difference.",
  "$3$", [r"$\frac{11}{4}$", r"$\frac{39}{11}$", r"$\frac{21}{22}$"], "A", r"""
$S = \dfrac{1}{2}n[2a + (n - 1)d]$

$270 = 6[12 + 11d]$

$45 = 12 + 11d$

$11d = 33$, so $d = 3$

**Check:** the 12th term is $6 + 33 = 39$, and $\frac{1}{2} \times 12 \times (6 + 39) = 270$ ✓

Option $\frac{11}{4}$ uses $12d$ instead of $11d$. Option $\frac{39}{11}$ uses $a$ instead of $2a$: $45 = 6 + 11d$. Option $\frac{21}{22}$ forgets the $\frac{1}{2}$: $270 = 12[12 + 11d]$.
""", d, [F(45 - 12, 12), F(45 - 6, 11), (F(270, 12) - 12) / 11])

r = next(F(n, m) for m in range(2, 10) for n in range(1, m) if limit(1, F(n, m)) == 4)
q("hard", "The sum to infinity of a geometric progression is $4$ times its first term. Find the common ratio.",
  r"$\frac{3}{4}$", [r"$\frac{1}{4}$", "$4$", r"$\frac{4}{3}$"], "B", r"""
$\dfrac{a}{1 - r} = 4a$

Divide both sides by $a$:

$\dfrac{1}{1 - r} = 4$

$1 - r = \dfrac{1}{4}$, so $r = \dfrac{3}{4}$

Option $\frac{1}{4}$ is the value of $1 - r$. Option $4$ and option $\frac{4}{3}$ are greater than $1$, so the terms would grow and there would be no sum to infinity.
""", r, [1 - r, 4, 1 / r])

n = next(n for n in range(1, 30) if sum(gp(5, 3, n)) == 1820)
q("hard", r"The sum of the geometric series $5 + 15 + 45 + \dots$ is $1\,820$. How many terms does it have?",
  "$6$", ["$7$", "$5$", "$243$"], "C", r"""
$a = 5$ and $r = 3$:

$\dfrac{5(3^n - 1)}{3 - 1} = 1\,820$

$3^n - 1 = \dfrac{1\,820 \times 2}{5} = 728$

$3^n = 729 = 3^6$, so $n = 6$

**Check:** $5 + 15 + 45 + 135 + 405 + 1\,215 = 1\,820$ ✓

Option $7$ takes $n - 1 = 6$, which belongs to the formula for a **term**. Option $5$ takes $n + 1 = 6$. Option $243$ divides $729$ by $3$ instead of writing it as a power of $3$.
""", n, [n + 1, n - 1, F(729, 3)])

M = [k for k in range(101, 300) if k % 7 == 0]
q("hard", "Find the sum of all the multiples of $7$ between $100$ and $300$.",
  r"$5\,586$", [r"$11\,172$", r"$6\,321$", r"$5\,386.5$"], "D", r"""
The first multiple is $105$ ($7 \times 15$) and the last is $294$ ($7 \times 42$).

Number of terms: $42 - 15 + 1 = 28$

$S = \dfrac{1}{2}n(a + l) = \dfrac{1}{2} \times 28 \times (105 + 294) = 14 \times 399 = 5\,586$

Option $11\,172$ forgets the $\frac{1}{2}$. Option $6\,321$ adds all the multiples from $7$ to $294$. Option $5\,386.5$ counts only $42 - 15 = 27$ terms.
""", sum(M), [2 * sum(M), sum(range(7, 295, 7)), F(27 * (105 + 294), 2)])

n = next(n for n in range(1, 100) if sum(ap(2000, 500, n)) == 42500)
q("hard", "Halima saves ₦2,000 in the first month. Every month after that, Halima saves ₦500 more than in the month before. After how many months will the total savings be ₦42,500?",
  "$10$", ["$17$", "$82$", "$9$"], "A", r"""
$a = 2\,000$ and $d = 500$:

$\dfrac{1}{2}n[4\,000 + 500(n - 1)] = 42\,500$

$n(3\,500 + 500n) = 85\,000$

Divide by $500$: $n^2 + 7n - 170 = 0$

$(n - 10)(n + 17) = 0$

The number of months is positive, so $n = 10$.

Option $17$ takes the root $-17$ without its sign. Option $82$ finds the month in which the savings for that **one month** are ₦42,500. Option $9$ is the number of increases, $n - 1$.
""", n, [next(k for k in range(1, 99) if k * k - 7 * k - 170 == 0), ap(2000, 500, 200).index(42500) + 1, n - 1])

x = next(x for x in range(1, 100) if (x + 6) ** 2 == x * (x + 18))
q("hard", "$x$, $x + 6$ and $x + 18$ are three consecutive terms of a geometric progression. Find the common ratio.",
  "$2$", ["$6$", r"$\frac{1}{2}$", "$3$"], "B", r"""
$\dfrac{x + 6}{x} = \dfrac{x + 18}{x + 6}$

$(x + 6)^2 = x(x + 18)$

$x^2 + 12x + 36 = x^2 + 18x$

$6x = 36$, so $x = 6$

The terms are $6, 12, 24$, so the common ratio is $\dfrac{12}{6} = 2$.

Option $6$ is the value of $x$. Option $\frac{1}{2}$ is the ratio upside down. Option $3$ divides the numbers that are added, $18 \div 6$.
""", F(x + 6, x), [x, F(x, x + 6), F(18, 6)])

paper.write(sys.argv[1])
