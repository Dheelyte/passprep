r"""SS3 Theory of logarithms questions (New General Mathematics SS3, Chapter 2).

Original questions that follow the chapter: logarithms and indices, the three laws, change of
base and equations. None copy the book's examples or exercises, and none repeat the SS1 and SS2
logarithm questions. Every logarithm value a student needs is given in the question.

Checks: see mcq.py.
Usage: python3 ss3-theory-of-logarithms.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from math import log10 as lg
from mcq import Paper, Roots, formula, LETTERS as L

paper = Paper("Mathematics", "Number and Numeration")
def q(diff, *rest, **kw): paper.q(diff, "Logarithms", *rest, **kw)
def log(b, n): return round(math.log(n) / math.log(b), 12)
def solve(f, lo=1, hi=2000): return [x for x in range(lo, hi) if abs(f(x)) < 1e-9]
def only(v): return formula("x", lambda _: v)
for n, v in [(2, "0.3010"), (3, "0.4771"), (7, "0.8451"), (1.05, "0.0212")]: assert f"{lg(n):.4f}" == v

# ======================= EASY =======================
q("easy", r"Evaluate $\log_3 \frac{1}{9}$.",
  "$-2$", ["$2$", "$-3$", r"$-\frac{1}{2}$"], "A", r"""
Let $\log_3 \frac{1}{9} = x$. Then

$3^x = \dfrac{1}{9} = \dfrac{1}{3^2} = 3^{-2}$

So $x = -2$.

Option $2$ is $\log_3 9$. Option $-3$ divides $-9$ by $3$ instead of finding the power. Option $-\frac{1}{2}$ is $\log_9 \frac{1}{3}$, with the two numbers changed round.
""", log(3, 1 / 9), [log(3, 9), -9 // 3, log(9, 1 / 3)])

assert log(5, 125) == 3 and log(3, 125) != 5 and log(5, 3) != 125 and log(125, 5) != 3
q("easy", "Which statement means the same as $5^3 = 125$?",
  r"$\log_5 125 = 3$", [r"$\log_3 125 = 5$", r"$\log_5 3 = 125$", r"$\log_{125} 5 = 3$"], "B", r"""
A logarithm is a **power**. $\log_5 125$ asks "What power of $5$ gives $125$?" The answer is $3$:

$\log_5 125 = 3$

The base of the power is also the base of the logarithm.

Option $\log_3 125 = 5$ means $3^5 = 125$, but $3^5 = 243$. Option $\log_5 3 = 125$ means $5^{125} = 3$. Option $\log_{125} 5 = 3$ means $125^3 = 5$.
""", r"$\log_5 125 = 3$", [r"$\log_3 125 = 5$", r"$\log_5 3 = 125$", r"$\log_{125} 5 = 3$"])

q("easy", r"Express $\log 6 + \log 5$ as the logarithm of a single number.",
  r"$\log 30$", [r"$\log 11$", r"$\log \frac{6}{5}$", r"$\log 1$"], "C", r"""
When logarithms are added, the numbers are **multiplied**:

$\log 6 + \log 5 = \log (6 \times 5) = \log 30$

Option $\log 11$ adds the numbers. Option $\log \frac{6}{5}$ is $\log 6 - \log 5$. Option $\log 1$ subtracts the numbers.
""", lg(6) + lg(5), [lg(6 + 5), lg(6) - lg(5), lg(6 - 5)])

q("easy", r"Express $3\log 2$ as the logarithm of a single number.",
  r"$\log 8$", [r"$\log 6$", r"$\log 9$", r"$\log 5$"], "D", r"""
Use $p \log M = \log (M^p)$:

$3 \log 2 = \log 2^3 = \log 8$

Option $\log 6$ multiplies $2$ by $3$ instead of finding the power. Option $\log 9$ uses $3^2$ instead of $2^3$. Option $\log 5$ adds the numbers.
""", 3 * lg(2), [lg(6), lg(9), lg(5)])

q("easy", r"Evaluate $\log_2 40 - \log_2 5$.",
  "$3$", ["$8$", "$35$", "$4$"], "A", r"""
When logarithms are subtracted, the numbers are **divided**:

$\log_2 40 - \log_2 5 = \log_2 \dfrac{40}{5} = \log_2 8 = 3$

because $2^3 = 8$.

Option $8$ stops before finding the logarithm. Option $35$ subtracts the numbers. Option $4$ divides $8$ by the base, $2$.
""", log(2, 40) - log(2, 5), [40 / 5, 40 - 5, 8 / 2])

q("easy", r"What is the value of $\log_7 1$?",
  "$0$", ["$1$", "$7$", r"$\frac{1}{7}$"], "B", r"""
$7^0 = 1$, so $\log_7 1 = 0$

The logarithm of $1$ is $0$ in every base.

Option $1$ is $\log_7 7$. Option $7$ is the base. Option $\frac{1}{7}$ divides $1$ by $7$.
""", log(7, 1), [log(7, 7), 7, F(1, 7)])

q("easy", r"Evaluate $\log_5 5^8$.",
  "$8$", ["$5$", "$40$", "$13$"], "C", r"""
$\log_5 5^8 = 8 \log_5 5 = 8 \times 1 = 8$

The question is "What power of $5$ gives $5^8$?" The answer is $8$.

Option $5$ is the base. Option $40$ multiplies $8$ by $5$; $\log_5 5$ is $1$, not $5$. Option $13$ adds $5$ and $8$.
""", log(5, 5**8), [5, 40, 13])

q("easy", r"Evaluate $\log_6 4 + \log_6 9$.",
  "$2$", ["$36$", "$6$", "$13$"], "D", r"""
$\log_6 4 + \log_6 9 = \log_6 (4 \times 9) = \log_6 36$

$6^2 = 36$, so the answer is $2$.

Option $36$ stops before finding the logarithm. Option $6$ divides $36$ by the base. Option $13$ adds $4$ and $9$.
""", log(6, 4) + log(6, 9), [36, 36 / 6, 4 + 9])

# ======================= MEDIUM =======================
q("medium", r"Given that $\log 2 = 0.3010$ and $\log 3 = 0.4771$, find $\log 15$.",
  "$1.1761$", ["$0.1436$", "$0.7781$", "$1.7781$"], "A", r"""
Make $15$ from $2$, $3$ and $10$: $15 = \dfrac{3 \times 10}{2}$

$\log 15 = \log 3 + \log 10 - \log 2$

$= 0.4771 + 1 - 0.3010 = 1.1761$

Option $0.1436$ multiplies the two logarithms. Option $0.7781$ is $\log 6$, the sum of the two. Option $1.7781$ adds $\log 2$ instead of subtracting it; it is $\log 60$.
""", 0.4771 + 1 - 0.3010, [0.3010 * 0.4771, 0.7781, 1.7781], rounded=True)
assert f"{lg(15):.4f}" == "1.1761"

q("medium", r"Simplify $\dfrac{\log 25}{\log 125}$.",
  r"$\frac{2}{3}$", [r"$\frac{1}{5}$", r"$\frac{3}{2}$", "$5$"], "B", r"""
Write both numbers as powers of $5$:

$\dfrac{\log 5^2}{\log 5^3} = \dfrac{2 \log 5}{3 \log 5} = \dfrac{2}{3}$

Option $\frac{1}{5}$ divides the numbers, $\frac{25}{125}$. The rule $\log M - \log N = \log \frac{M}{N}$ is for **subtracting** logarithms, not dividing them. Option $\frac{3}{2}$ is upside down. Option $5$ is $125 \div 25$.
""", lg(25) / lg(125), [F(25, 125), lg(125) / lg(25), 125 / 25])

q("medium", r"Evaluate $2\log 5 + \log 40$, without using tables.",
  "$3$", [r"$1\,000$", "$65$", "$400$"], "C", r"""
$2 \log 5 = \log 5^2 = \log 25$

$\log 25 + \log 40 = \log (25 \times 40) = \log 1\,000 = 3$

Option $1\,000$ stops before finding the logarithm. Option $65$ adds $25$ and $40$. Option $400$ uses $2 \times 5$ instead of $5^2$, and also stops early.
""", 2 * lg(5) + lg(40), [25 * 40, 25 + 40, 2 * 5 * 40])

q("medium", r"Express $1 + \log 7$ as the logarithm of a single number.",
  r"$\log 70$", [r"$\log 8$", r"$\log 17$", r"$\log 0.7$"], "D", r"""
$1 = \log 10$, so

$1 + \log 7 = \log 10 + \log 7 = \log (10 \times 7) = \log 70$

Option $\log 8$ adds $1$ to the number instead of to the logarithm. Option $\log 17$ adds $10$ and $7$; they must be multiplied. Option $\log 0.7$ is $\log 7 - 1$.
""", 1 + lg(7), [lg(8), lg(17), lg(7) - 1])

q("medium", r"Solve the equation $\log x + \log 4 = \log 20$.",
  "$5$", ["$16$", "$80$", "$24$"], "A", r"""
$\log 4x = \log 20$

The logarithms are equal, so the numbers are equal:

$4x = 20$, so $x = 5$

Option $16$ subtracts $4$ from $20$: it uses $x + 4$ instead of $4x$. Option $80$ multiplies $20$ by $4$. Option $24$ adds them.
""", solve(lambda x: lg(x) + lg(4) - lg(20))[0], [20 - 4, 20 * 4, 20 + 4])

q("medium", r"Solve the equation $\log (x + 6) - \log x = \log 4$.",
  "$2$", [r"$\frac{6}{5}$", "$24$", "$-2$"], "B", r"""
$\log \dfrac{x + 6}{x} = \log 4$

$\dfrac{x + 6}{x} = 4$

$x + 6 = 4x$

$3x = 6$, so $x = 2$

**Check:** $\log 8 - \log 2 = \log 4$ ✓

Option $\frac{6}{5}$ makes a sign mistake, $4x + x = 6$. Option $24$ multiplies $6$ by $4$. Option $-2$ also has a sign mistake; $x$ can't be negative, because $\log x$ must exist.
""", solve(lambda x: lg(x + 6) - lg(x) - lg(4))[0], [F(6, 5), 24, -2])

q("medium", r"Given that $\log 7 = 0.8451$ and $\log 2 = 0.3010$, find $\log_2 7$ correct to $2$ decimal places.",
  "$2.81$", ["$0.36$", "$0.54$", "$0.25$"], "C", r"""
Let $\log_2 7 = x$. Then $2^x = 7$.

Take logarithms to base $10$ of both sides:

$x \log 2 = \log 7$

$x = \dfrac{0.8451}{0.3010} = 2.81$ to $2$ decimal places

(This is sensible, because $2^2 = 4$ and $2^3 = 8$.)

Option $0.36$ divides the wrong way round. Option $0.54$ subtracts the logarithms. Option $0.25$ multiplies them.
""", log(2, 7), [log(7, 2), 0.8451 - 0.3010, 0.8451 * 0.3010], rounded=True)

q("medium", r"Simplify $\dfrac{\log 81}{\log \frac{1}{3}}$.",
  "$-4$", ["$4$", r"$-\frac{1}{4}$", "$243$"], "D", r"""
$81 = 3^4$ and $\dfrac{1}{3} = 3^{-1}$

$\dfrac{4 \log 3}{-1 \times \log 3} = -4$

Option $4$ loses the minus sign of the power $-1$. Option $-\frac{1}{4}$ is upside down. Option $243$ divides the numbers, $81 \div \frac{1}{3}$.
""", lg(81) / lg(1 / 3), [4, lg(1 / 3) / lg(81), 81 * 3])

q("medium", r"If $\log_{10} y = 2\log_{10} x + 1$, express $y$ in terms of $x$.",
  "$y = 10x^2$", ["$y = x^2 + 10$", "$y = 20x$", "$y = x^2 + 1$"], "A", r"""
Write the right-hand side as one logarithm:

$2\log_{10} x + 1 = \log_{10} x^2 + \log_{10} 10 = \log_{10} 10x^2$

So $y = 10x^2$.

Option $y = x^2 + 10$ adds the numbers; adding logarithms means **multiplying** the numbers. Option $y = 20x$ uses $2x$ instead of $x^2$. Option $y = x^2 + 1$ doesn't change the $1$ into $\log_{10} 10$.
""", formula("y", lambda v: 10 * v["x"] ** 2), [formula("y", lambda v: v["x"] ** 2 + 10), formula("y", lambda v: 20 * v["x"]), formula("y", lambda v: v["x"] ** 2 + 1)])

q("medium", r"Solve the equation $\log_3 (2x + 1) = 4$.",
  "$40$", [r"$\frac{11}{2}$", r"$\frac{63}{2}$", "$41$"], "B", r"""
Write it in index form:

$2x + 1 = 3^4 = 81$

$2x = 80$, so $x = 40$

Option $\frac{11}{2}$ uses $3 \times 4 = 12$ instead of $3^4$. Option $\frac{63}{2}$ uses $4^3 = 64$. Option $41$ adds $1$ to $81$ instead of subtracting it.
""", solve(lambda x: log(3, 2 * x + 1) - 4)[0], [F(12 - 1, 2), F(64 - 1, 2), F(81 + 1, 2)])

p, k = L["p"], L["q"]
q("medium", r"Given that $\log_a 2 = p$ and $\log_a 3 = q$, express $\log_a 18$ in terms of $p$ and $q$.",
  "$p + 2q$", ["$2pq$", "$p + q^2$", "$2p + q$"], "C", r"""
$18 = 2 \times 9 = 2 \times 3^2$

$\log_a 18 = \log_a 2 + 2\log_a 3 = p + 2q$

Option $2pq$ multiplies the logarithms; they must be added. Option $p + q^2$ squares the logarithm; a power becomes a **multiplier**. Option $2p + q$ is $\log_a 12$, because $12 = 2^2 \times 3$.
""", p + 2 * k, [2 * p * k, p + k**2, 2 * p + k])

# ======================= HARD =======================
q("hard", r"Solve the equation $2^{2x} - 12 \times 2^x + 32 = 0$.",
  "$x = 2$ or $x = 3$", ["$x = 4$ or $x = 8$", "$x = -2$ or $x = -3$", "$x = 1$ or $x = 4$"], "D", r"""
Let $y = 2^x$. Then $2^{2x} = y^2$:

$y^2 - 12y + 32 = 0$

$(y - 4)(y - 8) = 0$, so $y = 4$ or $y = 8$

- $2^x = 4$ gives $x = 2$
- $2^x = 8$ gives $x = 3$

Option $x = 4$ or $x = 8$ gives the values of $y$, not $x$. Option $x = -2$ or $x = -3$ has the wrong signs. Option $x = 1$ or $x = 4$ factorises wrongly, with $y = 2$ and $y = 16$; their sum is $18$, not $12$.
""", Roots(*[x for x in range(-9, 10) if F(2) ** (2 * x) - 12 * F(2) ** x + 32 == 0]), [Roots(4, 8), Roots(-2, -3), Roots(1, 4)])

q("hard", r"Solve the equation $\log_{10} x + \log_{10} (x - 3) = 1$.",
  "$x = 5$", ["$x = 5$ or $x = -2$", "$x = -2$", r"$x = \frac{13}{2}$"], "A", r"""
$\log_{10} x(x - 3) = 1$

$x(x - 3) = 10^1 = 10$

$x^2 - 3x - 10 = 0$

$(x - 5)(x + 2) = 0$, so $x = 5$ or $x = -2$

A negative number has no logarithm, so $x = -2$ is not a solution. The answer is $x = 5$.

Option $x = 5$ or $x = -2$ keeps the value that must be rejected, and option $x = -2$ rejects the wrong one. Option $x = \frac{13}{2}$ adds the numbers instead of multiplying: $x + x - 3 = 10$.
""", only(solve(lambda x: lg(x) + lg(x - 3) - 1, lo=4)[0]), [Roots(5, -2), only(-2), only(F(13, 2))])

q("hard", r"Simplify $\dfrac{\log 8 + \log 27}{\log 6}$, without using tables.",
  "$3$", ["$36$", r"$\frac{35}{6}$", "$6$"], "B", r"""
$\log 8 + \log 27 = \log (8 \times 27) = \log 216$

$216 = 6^3$, so

$\dfrac{\log 216}{\log 6} = \dfrac{3 \log 6}{\log 6} = 3$

(Or: $8 \times 27 = 2^3 \times 3^3 = 6^3$.)

Option $36$ divides $216$ by $6$. Option $\frac{35}{6}$ adds $8$ and $27$ and divides by $6$. Option $6$ gives the base instead of the power.
""", (lg(8) + lg(27)) / lg(6), [216 / 6, F(35, 6), 6])

q("hard", r"Solve the equation $\log_2 x + \log_4 x = 6$.",
  "$16$", ["$4$", "$64$", "$8$"], "C", r"""
Change $\log_4 x$ to base $2$. If $\log_4 x = k$, then $x = 4^k = 2^{2k}$, so $\log_2 x = 2k$ and

$\log_4 x = \dfrac{1}{2}\log_2 x$

$\log_2 x + \dfrac{1}{2}\log_2 x = 6$

$\dfrac{3}{2}\log_2 x = 6$, so $\log_2 x = 4$ and $x = 2^4 = 16$

**Check:** $\log_2 16 + \log_4 16 = 4 + 2 = 6$ ✓

Option $4$ is the value of $\log_2 x$. Option $64$ leaves out $\log_4 x$: $\log_2 x = 6$. Option $8$ takes both logarithms as base $2$: $2\log_2 x = 6$.
""", solve(lambda x: log(2, x) + log(4, x) - 6)[0], [log(2, 16), 2**6, 2**3])

q("hard", r"The number of members of a club grows by $5\%$ every year. Given that $\log 2 = 0.3010$ and $\log 1.05 = 0.0212$, after how many complete years will the number first be **more than double** the number at the start?",
  "$15$", ["$14$", "$20$", "$40$"], "D", r"""
After $n$ years the number is multiplied by $1.05^n$. We need $1.05^n > 2$:

$n \log 1.05 > \log 2$

$n > \dfrac{0.3010}{0.0212} = 14.2$

After $14$ years it is not yet double, so the answer is $15$ years.

Option $14$ rounds $14.2$ down. Option $20$ adds $5\%$ of the **first** number each year: $100 \div 5$. Option $40$ is $200 \div 5$.
""", next(n for n in range(1, 99) if 1.05**n > 2), [int(0.3010 / 0.0212), 100 // 5, 200 // 5])

q("hard", r"Solve the equation $\log_2 (\log_3 x) = 2$.",
  "$81$", ["$64$", "$12$", "$36$"], "A", r"""
Work from the outside. Let $\log_3 x = y$:

$\log_2 y = 2$, so $y = 2^2 = 4$

$\log_3 x = 4$, so $x = 3^4 = 81$

Option $64$ uses $4^3$ instead of $3^4$. Option $12$ multiplies $3$ by $4$. Option $36$ joins the two bases, $(2 \times 3)^2$.
""", solve(lambda x: log(2, log(3, x)) - 2, lo=2)[0], [4**3, 3 * 4, 6**2])

m, n = L["m"], L["n"]
q("hard", r"If $\log 2 = m$ and $\log 3 = n$, express $\log 4.5$ in terms of $m$ and $n$.",
  "$2n - m$", ["$n^2 - m$", "$m - 2n$", "$2n + m$"], "B", r"""
$4.5 = \dfrac{9}{2} = \dfrac{3^2}{2}$

$\log 4.5 = 2\log 3 - \log 2 = 2n - m$

Option $n^2 - m$ squares the logarithm instead of doubling it. Option $m - 2n$ subtracts in the wrong order; it is $\log \frac{2}{9}$. Option $2n + m$ is $\log 18$, because it adds $\log 2$ instead of subtracting it.
""", 2 * n - m, [n**2 - m, m - 2 * n, 2 * n + m])
assert abs(2 * lg(3) - lg(2) - lg(4.5)) < 1e-12

paper.write(sys.argv[1])
