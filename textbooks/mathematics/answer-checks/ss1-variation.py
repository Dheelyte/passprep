"""SS1 Variation questions (New General Mathematics SS1, Chapter 18: Algebraic processes 5).

Original questions that follow the chapter: direct, inverse, joint and partial variation, the
formula that connects the variables, and word problems.
None copy the book's examples or exercises, and none repeat the seed questions.

Checks: see mcq.py. Formula options are compared by value, and each law is fitted to the data.
Usage: python3 ss1-variation.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from mcq import Paper, formula

paper = Paper("Mathematics", "Algebra")
def q(diff, *rest, **kw): paper.q(diff, "Variation", *rest, **kw)

def law(shape, old, new):
    """First value old[0] at old[1:]; the value at new, when it is proportional to shape(...)."""
    return F(old[0]) / F(shape(*map(F, old[1:]))) * F(shape(*map(F, new)))

def line(p1, p2):
    """c and k in y = c + kx, from two (x, y) pairs."""
    k = F(p2[1] - p1[1]) / (F(p2[0]) - F(p1[0]))
    return p1[1] - k * p1[0], k

direct, inverse = lambda x: x, lambda x: 1 / x
square, inv_square = lambda x: x * x, lambda x: 1 / (x * x)

# ======================= EASY =======================
q("easy", r"If $P \propto t$ and $P = 45$ when $t = 5$, find the formula that connects $P$ and $t$.",
  "$P = 9t$", [r"$P = \frac{1}{9}t$", "$P = t + 40$", "$P = 225t$"], "A", r"""
$P \propto t$ means $P = kt$, where $k$ is a constant.

$45 = k \times 5$, so $k = 9$

The formula is $P = 9t$.

Option $P = \frac{1}{9}t$ divides the wrong way round, $5 \div 45$. Option $P = t + 40$ fits this one pair of values, but it adds instead of multiplying, so it is not direct variation. Option $P = 225t$ multiplies $45$ by $5$ to find $k$.
""", formula("P", lambda v: F(45, 5) * v["t"]),
  [formula("P", lambda v: F(5, 45) * v["t"]), formula("P", lambda v: v["t"] + 45 - 5), formula("P", lambda v: 45 * 5 * v["t"])])

q("easy", r"$T$ varies inversely as $s$. If $k$ is a constant, which formula shows this?",
  r"$T = \frac{k}{s}$", ["$T = ks$", "$T = k + s$", "$T = k - s$"], "B", r"""
"Varies inversely as $s$" means "is proportional to $\frac{1}{s}$":

$T \propto \dfrac{1}{s}$, so $T = \dfrac{k}{s}$

As $s$ gets bigger, $T$ gets smaller, and $T \times s$ is always equal to $k$.

Option $T = ks$ is **direct** variation. Option $T = k + s$ gets bigger as $s$ gets bigger. In option $T = k - s$, $T$ gets smaller as $s$ grows, but $T \times s$ is not constant.
""", formula("T", lambda v: v["k"] / v["s"]),
  [formula("T", lambda v: v["k"] * v["s"]), formula("T", lambda v: v["k"] + v["s"]), formula("T", lambda v: v["k"] - v["s"])])

q("easy", "$m$ varies directly as $n$. If $m = 20$ when $n = 8$, find $m$ when $n = 14$.",
  "$35$", ["$26$", r"$\frac{80}{7}$", r"$\frac{28}{5}$"], "C", r"""
$m = kn$

$20 = 8k$, so $k = \dfrac{20}{8} = 2.5$

When $n = 14$: $m = 2.5 \times 14 = 35$

Option $26$ adds $6$ to $m$ because $n$ went up by $6$; direct variation multiplies, it does not add. Option $\frac{80}{7}$ uses **inverse** variation, $\frac{160}{14}$. Option $\frac{28}{5}$ finds $k$ upside down, $\frac{8}{20} \times 14$.
""", law(direct, (20, 8), (14,)), [20 + 14 - 8, law(inverse, (20, 8), (14,)), F(8, 20) * 14])

q("easy", "$y$ varies inversely as $x$. If $y = 15$ when $x = 4$, find $y$ when $x = 10$.",
  "$6$", ["$37.5$", "$9$", "$1.5$"], "D", r"""
$y = \dfrac{k}{x}$

$15 = \dfrac{k}{4}$, so $k = 60$

When $x = 10$: $y = \dfrac{60}{10} = 6$

**Check:** $15 \times 4 = 60$ and $6 \times 10 = 60$ ✓

Option $37.5$ uses **direct** variation, $\frac{15}{4} \times 10$. Option $9$ takes $6$ from $y$ because $x$ went up by $6$. Option $1.5$ divides $15$ by $10$ without finding $k$ first.
""", law(inverse, (15, 4), (10,)), [law(direct, (15, 4), (10,)), 15 - (10 - 4), F(15, 10)])

a5 = "The speed of a car and the time it takes for a fixed journey"
d5 = ["The number of books bought and the total cost, at a fixed price per book",
      "The side of a square and its perimeter",
      "The time a car travels at a steady speed and the distance it covers"]
q("easy", "Which pair of quantities varies **inversely**?",
  a5, d5, "A", r"""
In inverse variation, when one quantity is doubled the other is **halved**.

If a car goes twice as fast, a fixed journey takes half the time: speed $\times$ time $=$ distance, which is constant.

The other three pairs vary **directly**, because doubling one quantity doubles the other:

- Option "The number of books bought and the total cost, at a fixed price per book": twice as many books cost twice as much.
- Option "The side of a square and its perimeter": the perimeter is $4 \times$ the side.
- Option "The time a car travels at a steady speed and the distance it covers": twice the time gives twice the distance.
""", a5, d5, hand=True)

q("easy", "$z$ varies jointly as $x$ and $y$. If $z = 40$ when $x = 4$ and $y = 2$, find the constant of variation.",
  "$5$", [r"$\frac{20}{3}$", "$10$", "$320$"], "B", r"""
"Varies jointly as $x$ and $y$" means $z \propto xy$, so $z = kxy$.

$40 = k \times 4 \times 2 = 8k$

$k = 5$

Option $\frac{20}{3}$ divides by $x + y = 6$; joint variation uses the **product**. Option $10$ divides by $x$ only. Option $320$ multiplies $40$ by $8$ instead of dividing.
""", F(40, 4 * 2), [F(40, 4 + 2), F(40, 4), 40 * 4 * 2])

q("easy", "A hall charges a fixed fee of ₦20,000 for a party, plus ₦1,500 for each guest. Find the total charge for 30 guests.",
  "₦65,000", ["₦45,000", "₦645,000", "₦21,500"], "C", r"""
This is **partial variation**. The charge is partly constant and partly varies with the number of guests, $n$:

charge $= 20\,000 + 1\,500n$

For $30$ guests: $20\,000 + 1\,500 \times 30 = 20\,000 + 45\,000 = 65\,000$

The total charge is ₦65,000.

Option ₦45,000 leaves out the fixed fee. Option ₦645,000 charges the fixed fee for every guest. Option ₦21,500 is the charge for one guest only.
""", 20000 + 1500 * 30, [1500 * 30, (20000 + 1500) * 30, 20000 + 1500])

q("easy", "$y$ varies directly as the square of $x$. If $x$ is made $3$ times as large, how many times as large does $y$ become?",
  "$9$ times", ["$3$ times", "$6$ times", r"$\frac{1}{9}$ times"], "D", r"""
$y = kx^2$. Replace $x$ with $3x$:

$k(3x)^2 = 9kx^2 = 9y$

So $y$ becomes $9$ times as large.

Option $3$ times forgets to square. Option $6$ times works out $3 \times 2$ instead of $3^2$. Option $\frac{1}{9}$ times is for **inverse** variation with the square.
""", law(square, (1, 1), (3,)), [law(direct, (1, 1), (3,)), 3 * 2, law(inv_square, (1, 1), (3,))])

# ======================= MEDIUM =======================
q("medium", "The distance a stone falls varies directly as the square of the time it has been falling. It falls 45 m in 3 seconds. How far does it fall in 5 seconds?",
  "$125$ m", ["$75$ m", "$16.2$ m", "$225$ m"], "A", r"""
$d = kt^2$

$45 = k \times 3^2 = 9k$, so $k = 5$

When $t = 5$: $d = 5 \times 5^2 = 125$ m

Option $75$ m uses $d = kt$ and forgets the square. Option $16.2$ m uses **inverse** variation with the square. Option $225$ m multiplies $45$ by $5$ without finding $k$.
""", law(square, (45, 3), (5,)), [law(direct, (45, 3), (5,)), law(inv_square, (45, 3), (5,)), 45 * 5])

qq = F(9 * 4 ** 2, 16)
q("medium", "$p$ varies inversely as the square of $q$. If $p = 9$ when $q = 4$, find the positive value of $q$ when $p = 16$.",
  "$3$", ["$9$", r"$\frac{9}{4}$", r"$\frac{16}{3}$"], "B", r"""
$p = \dfrac{k}{q^2}$

$9 = \dfrac{k}{16}$, so $k = 144$

When $p = 16$: $q^2 = \dfrac{144}{16} = 9$, so $q = 3$

**Check:** $\dfrac{144}{3^2} = 16$ ✓

Option $9$ is $q^2$; the square root was forgotten. Option $\frac{9}{4}$ uses $p = \frac{k}{q}$, without the square. Option $\frac{16}{3}$ uses **direct** variation with the square.
""", math.isqrt(int(qq)), [qq, F(9 * 4, 16), F(math.isqrt(16 * 16), math.isqrt(9))])

q("medium", r"$T$ varies directly as the square root of $L$. If $T = 6$ when $L = 9$, find $T$ when $L = 25$.",
  "$10$", [r"$\frac{50}{3}$", "$3.6$", "$50$"], "C", r"""
$T = k\sqrt{L}$

$6 = k\sqrt{9} = 3k$, so $k = 2$

When $L = 25$: $T = 2\sqrt{25} = 2 \times 5 = 10$

Option $\frac{50}{3}$ uses $T = kL$ and forgets the square root. Option $3.6$ uses **inverse** variation, $\frac{18}{5}$. Option $50$ finds $k = 2$ correctly, but then uses $L$ instead of $\sqrt{L}$.
""", F(6, 3) * 5, [law(direct, (6, 9), (25,)), F(6 * 3, 5), F(6, 3) * 25])

q("medium", "A piece of land is divided into equal plots. The number of plots varies inversely as the area of each plot. If each plot is 600 m², there are 24 plots. How many plots are there if each plot is 450 m²?",
  "$32$ plots", ["$18$ plots", "$30$ plots", "14,400 plots"], "D", r"""
$n = \dfrac{k}{A}$

$24 = \dfrac{k}{600}$, so $k = 14\,400$ (the total area in m²)

When $A = 450$: $n = \dfrac{14\,400}{450} = 32$

Smaller plots mean **more** plots ✓

Option $18$ plots uses direct variation. Option $30$ plots adds $25\%$ because each plot is $25\%$ smaller; in inverse variation the two percentages are not equal. Option 14,400 is the constant $k$.
""", law(inverse, (24, 600), (450,)), [law(direct, (24, 600), (450,)), 24 * F(125, 100), 24 * 600])

ohm = lambda l, a: l / a
q("medium", "The resistance of a wire varies directly as its length and inversely as the area of its cross-section. A wire 30 m long with a cross-section of 2 mm² has a resistance of 6 ohms. Find the resistance of a wire of the same material that is 50 m long with a cross-section of 4 mm².",
  "$5$ ohms", ["$20$ ohms", "$10$ ohms", "$3$ ohms"], "A", r"""
$R \propto \dfrac{L}{A}$, so $R = \dfrac{kL}{A}$

$6 = \dfrac{30k}{2} = 15k$, so $k = 0.4$

When $L = 50$ and $A = 4$: $R = \dfrac{0.4 \times 50}{4} = \dfrac{20}{4} = 5$ ohms

Option $20$ ohms takes $R$ as proportional to $L \times A$. Option $10$ ohms changes the length but not the area. Option $3$ ohms changes the area but not the length.
""", law(ohm, (6, 30, 2), (50, 4)), [law(lambda l, a: l * a, (6, 30, 2), (50, 4)), law(ohm, (6, 30, 2), (50, 2)), law(ohm, (6, 30, 2), (30, 4))])

c14, k14 = line((2, 11), (5, 20))
q("medium", "$x$ is partly constant and partly varies as $y$. When $y = 2$, $x = 11$, and when $y = 5$, $x = 20$. Find the formula that connects $x$ and $y$.",
  "$x = 5 + 3y$", ["$x = 3 + 5y$", r"$x = \frac{11}{2}y$", "$x = 3y$"], "B", r"""
$x = c + ky$, where $c$ and $k$ are constants.

$11 = c + 2k$ … (1)

$20 = c + 5k$ … (2)

(2) $-$ (1): $9 = 3k$, so $k = 3$

From (1): $c = 11 - 6 = 5$

The formula is $x = 5 + 3y$.

**Check:** $5 + 3 \times 5 = 20$ ✓

Option $x = 3 + 5y$ swaps the two constants. Option $x = \frac{11}{2}y$ uses direct variation, and it fits only the first pair of values. Option $x = 3y$ leaves out the constant part.
""", formula("x", lambda v: c14 + k14 * v["y"]),
  [formula("x", lambda v: k14 + c14 * v["y"]), formula("x", lambda v: F(11, 2) * v["y"]), formula("x", lambda v: k14 * v["y"])])

c15, k15 = line((100, 9000), (250, 15000))
q("medium", "The cost of printing a magazine is partly constant and partly varies as the number of copies. It costs ₦9,000 to print 100 copies and ₦15,000 to print 250 copies. Find the cost of printing 400 copies.",
  "₦21,000", ["₦36,000", "₦24,000", "₦16,000"], "C", r"""
$C = a + bn$

$9\,000 = a + 100b$ … (1)

$15\,000 = a + 250b$ … (2)

(2) $-$ (1): $6\,000 = 150b$, so $b = 40$

From (1): $a = 9\,000 - 4\,000 = 5\,000$

For $400$ copies: $C = 5\,000 + 40 \times 400 = 21\,000$

The cost is ₦21,000.

Option ₦36,000 uses direct variation from the first cost (₦90 a copy). Option ₦24,000 uses direct variation from the second cost (₦60 a copy). Option ₦16,000 leaves out the constant part, ₦5,000.
""", c15 + k15 * 400, [law(direct, (9000, 100), (400,)), law(direct, (15000, 250), (400,)), k15 * 400])

ch = 100 * (law(inverse, (1, 1), (F(5, 4),)) - 1)
say = lambda c: rf"{'An' if abs(c) == 80 else 'A'} ${abs(c)}\%$ {'decrease' if c < 0 else 'increase'}"
q("medium", r"$y$ varies inversely as $x$. If $x$ increases by $25\%$, what is the change in $y$?",
  r"A $20\%$ decrease", [r"A $25\%$ decrease", r"A $25\%$ increase", r"An $80\%$ decrease"], "D", r"""
$y = \dfrac{k}{x}$. The new $x$ is $1.25x$, so

new $y = \dfrac{k}{1.25x} = \dfrac{1}{1.25} \times y = 0.8y$

$y$ is now $80\%$ of its old value, which is a $20\%$ decrease.

**Check:** $1.25 \times 0.8 = 1$, so $xy$ stays constant ✓

Option "A $25\%$ decrease" expects the two percentages to be equal, but $1.25 \times 0.75$ is not $1$. Option "A $25\%$ increase" uses direct variation. Option "An $80\%$ decrease" confuses what is **left** ($80\%$) with the decrease.
""", say(ch), [say(-25), say(25), say(-(100 + ch))])

k17 = F(10 + 2, 4)
q("medium", "$(y + 2)$ varies directly as $x$. If $y = 10$ when $x = 4$, find $y$ when $x = 7$.",
  "$19$", ["$17.5$", "$21$", "$23$"], "A", r"""
$y + 2 = kx$

$10 + 2 = 4k$, so $k = 3$

When $x = 7$: $y + 2 = 3 \times 7 = 21$, so $y = 19$

Option $17.5$ ignores the $+2$ and uses $y = kx$. Option $21$ is $y + 2$, not $y$. Option $23$ adds $2$ at the end instead of subtracting it.
""", k17 * 7 - 2, [law(direct, (10, 4), (7,)), k17 * 7, k17 * 7 + 2])

q("medium", "$y$ varies inversely as $x$, and $x$ varies inversely as $z$. How does $y$ vary with $z$?",
  r"$y \propto z$", [r"$y \propto \frac{1}{z}$", r"$y \propto z^2$", r"$y \propto \frac{1}{z^2}$"], "B", r"""
$y = \dfrac{a}{x}$ and $x = \dfrac{b}{z}$, where $a$ and $b$ are constants.

Substitute for $x$:

$y = a \div \dfrac{b}{z} = \dfrac{a}{b} \times z$

$\dfrac{a}{b}$ is a constant, so $y \propto z$. Two inverse variations, one after the other, give direct variation.

Option $y \propto \frac{1}{z}$ stops after one of the variations. Option $y \propto z^2$ and option $y \propto \frac{1}{z^2}$ multiply the powers of $z$ as if both variables were proportional to it; $z$ appears only once.
""", formula("y", lambda v: 1 / (1 / v["z"]), r"\propto"),
  [formula("y", lambda v: 1 / v["z"], r"\propto"), formula("y", lambda v: v["z"] ** 2, r"\propto"), formula("y", lambda v: 1 / v["z"] ** 2, r"\propto")])

rows = [(2, 10), (4, 5), (5, 4)]
fits = [n for n, f in (("5x", lambda x: 5 * x), ("x+8", lambda x: x + 8), ("20/x", lambda x: F(20, x)), ("12-x", lambda x: 12 - x)) if all(f(x) == y for x, y in rows)]
assert fits == ["20/x"]
q("medium", r"Which formula connects $x$ and $y$ for **all** the values in this table?" "\n\n" r"$\begin{array}{|c|c|c|c|}\hline x & 2 & 4 & 5 \\ \hline y & 10 & 5 & 4 \\ \hline\end{array}$",
  r"$y = \frac{20}{x}$", ["$y = 5x$", "$y = x + 8$", "$y = 12 - x$"], "C", r"""
As $x$ increases, $y$ decreases, so try inverse variation. Multiply each pair:

$2 \times 10 = 20$, $4 \times 5 = 20$, $5 \times 4 = 20$

$xy$ is always $20$, so $y = \dfrac{20}{x}$.

The other formulas fit only the first pair, $x = 2$ and $y = 10$. When $x = 4$:

- option $y = 5x$ gives $20$, not $5$
- option $y = x + 8$ gives $12$, not $5$
- option $y = 12 - x$ gives $8$, not $5$
""", formula("y", lambda v: F(rows[0][0] * rows[0][1]) / v["x"]),
  [formula("y", lambda v: 5 * v["x"]), formula("y", lambda v: v["x"] + 8), formula("y", lambda v: 12 - v["x"])])

# ======================= HARD =======================
bar = lambda l, d: l * d * d
q("hard", "The mass $W$ of a metal rod varies jointly as its length $L$ and the square of its diameter $d$. If $W = 36$ when $L = 2$ and $d = 3$, find $W$ when $L = 5$ and $d = 4$.",
  "$160$", ["$120$", "$90$", "$64$"], "D", r"""
$W = kLd^2$

$36 = k \times 2 \times 3^2 = 18k$, so $k = 2$

When $L = 5$ and $d = 4$: $W = 2 \times 5 \times 4^2 = 2 \times 5 \times 16 = 160$

Option $120$ uses $W = kLd$ and forgets the square. Option $90$ changes the length but not the diameter. Option $64$ changes the diameter but not the length.
""", law(bar, (36, 2, 3), (5, 4)), [law(lambda l, d: l * d, (36, 2, 3), (5, 4)), law(bar, (36, 2, 3), (5, 3)), law(bar, (36, 2, 3), (2, 4))])

b21 = F(27, 3) - F(14, 2)          # y/x = a + bx
a21 = F(14, 2) - 2 * b21
assert a21 * 2 + b21 * 4 == 14 and a21 * 3 + b21 * 9 == 27
c21, m21 = line((2, 14), (3, 27))
q("hard", "$y$ is the sum of two parts. One part varies as $x$ and the other part varies as $x^2$. When $x = 2$, $y = 14$, and when $x = 3$, $y = 27$. Find $y$ when $x = 5$.",
  "$65$", ["$53$", "$45$", "$75$"], "A", r"""
$y = ax + bx^2$

- $x = 2$: $2a + 4b = 14$, so $a + 2b = 7$ … (1)
- $x = 3$: $3a + 9b = 27$, so $a + 3b = 9$ … (2)

(2) $-$ (1): $b = 2$, and then $a = 7 - 4 = 3$

So $y = 3x + 2x^2$.

When $x = 5$: $y = 15 + 2 \times 25 = 65$

Option $53$ uses "partly constant and partly varies as $x$", $y = 13x - 12$. Option $45$ uses only $y = kx$, from the second pair. Option $75$ uses only $y = kx^2$, from the second pair.
""", a21 * 5 + b21 * 25, [c21 + m21 * 5, law(direct, (27, 3), (5,)), law(square, (27, 3), (5,))])

rt = {9: 3, 16: 4}
q("hard", r"$z$ varies directly as $x$ and inversely as the square root of $y$. If $z = 6$ when $x = 4$ and $y = 9$, find $z$ when $x = 8$ and $y = 16$.",
  "$9$", ["$6.75$", "$12$", "$16$"], "B", r"""
$z = \dfrac{kx}{\sqrt{y}}$

$6 = \dfrac{4k}{\sqrt{9}} = \dfrac{4k}{3}$, so $k = \dfrac{18}{4} = 4.5$

When $x = 8$ and $y = 16$: $z = \dfrac{4.5 \times 8}{\sqrt{16}} = \dfrac{36}{4} = 9$

Option $6.75$ uses $y$ instead of $\sqrt{y}$. Option $12$ doubles $z$ because $x$ doubles, but ignores the change in $y$. Option $16$ multiplies by $\sqrt{y}$ instead of dividing.
""", F(6 * rt[9], 4) * 8 / rt[16], [law(ohm, (6, 4, 9), (8, 16)), 6 * F(8, 4), F(6, 4 * rt[9]) * 8 * rt[16]])

f23 = law(inv_square, (1, 1), (F(4, 5),))
q("hard", r"The force between two small electric charges varies inversely as the square of the distance between them. If the distance is reduced by $20\%$, by what percentage does the force increase?",
  r"$56.25\%$", [r"$25\%$", r"$36\%$", r"$44\%$"], "C", r"""
$F = \dfrac{k}{d^2}$. The new distance is $0.8d$, so

new force $= \dfrac{k}{(0.8d)^2} = \dfrac{k}{0.64d^2} = \dfrac{1}{0.64} \times F = 1.5625F$

The increase is $0.5625$ of the old force, which is $56.25\%$.

Option $25\%$ uses $\frac{1}{0.8} = 1.25$ and forgets the square. Option $36\%$ is $1 - 0.64$; it does not divide by $0.64$. Option $44\%$ is $1.2^2 - 1$, which treats the change as a $20\%$ increase with direct variation.
""", (f23 - 1) * 100, [(law(inverse, (1, 1), (F(4, 5),)) - 1) * 100, (1 - F(16, 25)) * 100, (F(6, 5) ** 2 - 1) * 100])

c24, k24 = line((F(1, 20), 1900), (F(1, 50), 1300))
c24b, k24b = line((20, 1900), (50, 1300))
q("hard", "The cost of a school trip for each student is partly constant and partly varies **inversely** as the number of students. With 20 students, each pays ₦1,900. With 50 students, each pays ₦1,300. How much does each pay if 100 students go?",
  "₦1,100", ["₦300", "₦650", "₦200"], "D", r"""
$C = a + \dfrac{b}{n}$

$1\,900 = a + \dfrac{b}{20}$ … (1)

$1\,300 = a + \dfrac{b}{50}$ … (2)

(1) $-$ (2): $600 = b\left(\dfrac{1}{20} - \dfrac{1}{50}\right) = \dfrac{3b}{100}$, so $b = 20\,000$

From (1): $a = 1\,900 - 1\,000 = 900$

When $n = 100$: $C = 900 + \dfrac{20\,000}{100} = 900 + 200 = 1\,100$

Each student pays ₦1,100.

Option ₦300 lets the cost fall by ₦20 for every extra student, so the varying part is direct instead of inverse. Option ₦650 uses inverse variation with no constant part, from the second cost. Option ₦200 leaves out the constant part, ₦900.
""", c24 + k24 / 100, [c24b + k24b * 100, law(inverse, (1300, 50), (100,)), k24 / 100])

q("hard", "$P$ varies directly as the square of $Q$, and $Q$ varies inversely as $R$. If $P = 8$ when $R = 3$, find $P$ when $R = 6$.",
  "$2$", ["$32$", "$4$", "$16$"], "A", r"""
$Q \propto \dfrac{1}{R}$, so $Q^2 \propto \dfrac{1}{R^2}$

$P \propto Q^2$, so $P \propto \dfrac{1}{R^2}$ and $P = \dfrac{k}{R^2}$

$8 = \dfrac{k}{9}$, so $k = 72$

When $R = 6$: $P = \dfrac{72}{36} = 2$

Option $32$ uses $P \propto R^2$, which is direct instead of inverse. Option $4$ uses $P \propto \frac{1}{R}$ and forgets the square. Option $16$ uses $P \propto R$.
""", law(lambda r: (1 / r) ** 2, (8, 3), (6,)), [law(square, (8, 3), (6,)), law(inverse, (8, 3), (6,)), law(direct, (8, 3), (6,))])

c26, k26 = line((60, 5000), (100, 7000))
q("hard", "A monthly electricity bill is partly constant and partly varies as the number of units used. The bill is ₦5,000 for 60 units and ₦7,000 for 100 units. How many units were used if the bill is ₦12,000?",
  "$200$ units", ["$240$ units", "$144$ units", "$280$ units"], "B", r"""
$B = a + bn$

$5\,000 = a + 60b$ … (1)

$7\,000 = a + 100b$ … (2)

(2) $-$ (1): $2\,000 = 40b$, so $b = 50$

From (1): $a = 5\,000 - 3\,000 = 2\,000$

For a bill of ₦12,000: $12\,000 = 2\,000 + 50n$

$50n = 10\,000$, so $n = 200$ units

Option $240$ units forgets to take away the fixed charge: $12\,000 \div 50$. Option $144$ units uses direct variation from the first bill. Option $280$ units adds the fixed charge instead of subtracting it.
""", (12000 - c26) / k26, [12000 / k26, F(60, 5000) * 12000, (12000 + c26) / k26])

paper.write(sys.argv[1])
