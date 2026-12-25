r"""SS2 Algebraic fractions questions (New General Mathematics SS2, Chapter 17).

Original questions that follow the chapter: lowest terms, the four operations, substitution,
equations with fractions and undefined fractions. None copy the book's examples or exercises.

Checks: see mcq.py. Every expression is worked out with numbers in place of the letters.
Usage: python3 ss2-algebraic-fractions.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from mcq import Paper, Roots, formula, LETTERS as L

paper = Paper("Mathematics", "Algebra")
def q(diff, *rest, **kw): paper.q(diff, "Algebraic fractions", *rest, **kw)
a, b, x, y = L["a"], L["b"], L["x"], L["y"]
def roots(f): return Roots(*[n for n in range(-60, 61) if f(F(n)) == 0])
def only(v): return formula("x", lambda _: v)

# ======================= EASY =======================
q("easy", r"Simplify $\dfrac{6x^2y}{9xy^2}$.",
  r"$\frac{2x}{3y}$", [r"$\frac{2xy}{3}$", r"$\frac{3x}{2y}$", r"$\frac{2y}{3x}$"], "A", r"""
Divide the top and the bottom by their common factors, $3$, $x$ and $y$:

$\dfrac{6x^2y}{9xy^2} = \dfrac{2 \times x}{3 \times y} = \dfrac{2x}{3y}$

Option $\frac{2xy}{3}$ leaves the extra $y$ on the top; it belongs on the bottom, where $y^2$ was. Option $\frac{3x}{2y}$ has the numbers upside down. Option $\frac{2y}{3x}$ has the letters upside down.
""", 6 * x**2 * y / (9 * x * y**2), [2 * x * y / 3, 3 * x / (2 * y), 2 * y / (3 * x)])

q("easy", r"Simplify $\dfrac{x^2 + 5x}{3x}$.",
  r"$\frac{x + 5}{3}$", [r"$\frac{x^2 + 5}{3}$", r"$\frac{x + 5x}{3}$", r"$\frac{x + 5}{3x}$"], "B", r"""
Factorise the top first:

$\dfrac{x^2 + 5x}{3x} = \dfrac{x(x + 5)}{3x} = \dfrac{x + 5}{3}$

Option $\frac{x^2 + 5}{3}$ divides only $5x$ by $x$, and option $\frac{x + 5x}{3}$ divides only $x^2$ by $x$. **Every** term on the top must be divided. Option $\frac{x + 5}{3x}$ divides the top by $x$ but not the bottom.
""", (x**2 + 5 * x) / (3 * x), [(x**2 + 5) / 3, (x + 5 * x) / 3, (x + 5) / (3 * x)])

q("easy", r"For what value of $x$ is $\dfrac{4}{x - 6}$ undefined?",
  "$6$", ["$-6$", "$0$", "$10$"], "C", r"""
A fraction is undefined when its **denominator** is zero, because we can't divide by zero:

$x - 6 = 0$, so $x = 6$

Option $-6$ has the wrong sign; it gives $\frac{4}{-12}$. Option $0$ gives $\frac{4}{-6}$, which is a number. It is the denominator that must be zero, not $x$. Option $10$ gives $\frac{4}{4} = 1$.
""", next(n for n in range(-60, 61) if n - 6 == 0), [-6, 0, 6 + 4])

q("easy", r"Simplify $\dfrac{1}{x} + \dfrac{1}{3x}$.",
  r"$\frac{4}{3x}$", [r"$\frac{1}{2x}$", r"$\frac{2}{3x}$", r"$\frac{4}{3x^2}$"], "D", r"""
The LCM of $x$ and $3x$ is $3x$:

$\dfrac{1}{x} + \dfrac{1}{3x} = \dfrac{3}{3x} + \dfrac{1}{3x} = \dfrac{4}{3x}$

Option $\frac{1}{2x}$ adds the tops and adds the bottoms, $\frac{2}{4x}$. Option $\frac{2}{3x}$ doesn't change the first fraction to $\frac{3}{3x}$. Option $\frac{4}{3x^2}$ multiplies the denominators but not the tops to match.
""", 1 / x + 1 / (3 * x), [2 / (x + 3 * x), 2 / (3 * x), 4 / (3 * x**2)])

q("easy", r"Simplify $\dfrac{x^2 + 7x + 12}{x + 3}$.",
  "$x + 4$", ["$x + 3$", "$8x + 4$", "$x + 9$"], "A", r"""
Factorise the top. Two numbers with a product of $12$ and a sum of $7$ are $3$ and $4$:

$\dfrac{(x + 3)(x + 4)}{x + 3} = x + 4$

Option $x + 3$ is the factor that is divided out. Option $8x + 4$ divides $x^2$ by $x$ and $12$ by $3$ separately, and leaves the $7x$. Option $x + 9$ subtracts: $12 - 3 = 9$.
""", (x**2 + 7 * x + 12) / (x + 3), [x + 3, x + 7 * x + 4, x + 9])

q("easy", r"Simplify $\dfrac{3a}{5b} \times \dfrac{10b^2}{9a}$.",
  r"$\frac{2b}{3}$", [r"$\frac{27a^2}{50b^3}$", r"$\frac{2b^2}{3}$", r"$\frac{3}{2b}$"], "B", r"""
Multiply the tops and multiply the bottoms, then divide by the common factors:

$\dfrac{3a \times 10b^2}{5b \times 9a} = \dfrac{30ab^2}{45ab} = \dfrac{2b}{3}$

Option $\frac{27a^2}{50b^3}$ divides by the second fraction instead of multiplying. Option $\frac{2b^2}{3}$ forgets to divide $b^2$ by $b$. Option $\frac{3}{2b}$ is upside down.
""", 3 * a / (5 * b) * 10 * b**2 / (9 * a), [3 * a / (5 * b) * 9 * a / (10 * b**2), 2 * b**2 / 3, 3 / (2 * b)])

q("easy", r"Simplify $\dfrac{a - 5}{5 - a}$.",
  "$-1$", ["$1$", "$0$", "$-2$"], "C", r"""
$5 - a = -(a - 5)$, so

$\dfrac{a - 5}{5 - a} = \dfrac{a - 5}{-(a - 5)} = -1$

**Check:** when $a = 7$, $\dfrac{2}{-2} = -1$ ✓

Option $1$ takes the top and the bottom as equal, but their signs are opposite. Option $0$ would need the top to be zero. Option $-2$ divides term by term and adds: $\frac{a}{-a} + \frac{-5}{5}$.
""", (a - 5) / (5 - a), [1, 0, a / -a + F(-5, 5)])

q("easy", r"Given that $\dfrac{x}{y} = \dfrac{5}{2}$, find the value of $\dfrac{x + y}{x - y}$.",
  r"$\frac{7}{3}$", [r"$\frac{3}{7}$", r"$\frac{5}{2}$", r"$-\frac{7}{3}$"], "D", r"""
Divide the top and the bottom by $y$:

$\dfrac{\frac{x}{y} + 1}{\frac{x}{y} - 1} = \dfrac{\frac{5}{2} + 1}{\frac{5}{2} - 1} = \dfrac{\frac{7}{2}}{\frac{3}{2}} = \dfrac{7}{3}$

(The ratio is $5 : 2$, so $x = 5$ and $y = 2$ give the same answer.)

Option $\frac{3}{7}$ is upside down. Option $\frac{5}{2}$ is the value of $\frac{x}{y}$. Option $-\frac{7}{3}$ uses $x = 2$ and $y = 5$.
""", F(5 + 2, 5 - 2), [F(5 - 2, 5 + 2), F(5, 2), F(2 + 5, 2 - 5)])

# ======================= MEDIUM =======================
q("medium", r"Simplify $\dfrac{x^2 - x - 12}{x^2 - 16}$.",
  r"$\frac{x + 3}{x + 4}$", [r"$\frac{x - 3}{x - 4}$", r"$\frac{x + 3}{x - 4}$", r"$\frac{x + 12}{16}$"], "A", r"""
Factorise the top and the bottom:

$\dfrac{(x - 4)(x + 3)}{(x - 4)(x + 4)} = \dfrac{x + 3}{x + 4}$

Option $\frac{x - 3}{x - 4}$ factorises the top with the wrong signs, $(x + 4)(x - 3)$. Option $\frac{x + 3}{x - 4}$ divides out the wrong factor of the bottom. Option $\frac{x + 12}{16}$ crosses out the $x^2$ terms; only **factors** can be divided out.
""", (x**2 - x - 12) / (x**2 - 16), [(x - 3) / (x - 4), (x + 3) / (x - 4), (x + 12) / 16])

q("medium", r"Express $\dfrac{4}{x + 3} + \dfrac{3}{x - 1}$ as a single fraction.",
  r"$\frac{7x + 5}{(x + 3)(x - 1)}$", [r"$\frac{7}{2x + 2}$", r"$\frac{7}{(x + 3)(x - 1)}$", r"$\frac{7x + 9}{(x + 3)(x - 1)}$"], "B", r"""
The LCM of the denominators is $(x + 3)(x - 1)$:

$\dfrac{4(x - 1) + 3(x + 3)}{(x + 3)(x - 1)} = \dfrac{4x - 4 + 3x + 9}{(x + 3)(x - 1)} = \dfrac{7x + 5}{(x + 3)(x - 1)}$

Option $\frac{7}{2x + 2}$ adds the tops and adds the bottoms. Option $\frac{7}{(x + 3)(x - 1)}$ doesn't multiply the tops to match the new denominator. Option $\frac{7x + 9}{(x + 3)(x - 1)}$ multiplies each top by its **own** denominator: $4(x + 3) + 3(x - 1)$.
""", 4 / (x + 3) + 3 / (x - 1), [7 / (2 * x + 2), 7 / ((x + 3) * (x - 1)), (4 * (x + 3) + 3 * (x - 1)) / ((x + 3) * (x - 1))])

q("medium", r"Express $\dfrac{5}{x - 2} - \dfrac{3}{x + 4}$ as a single fraction.",
  r"$\frac{2x + 26}{(x - 2)(x + 4)}$", [r"$\frac{2x + 14}{(x - 2)(x + 4)}$", r"$\frac{2}{(x - 2)(x + 4)}$", r"$-\frac{1}{3}$"], "C", r"""
The LCM of the denominators is $(x - 2)(x + 4)$:

$\dfrac{5(x + 4) - 3(x - 2)}{(x - 2)(x + 4)} = \dfrac{5x + 20 - 3x + 6}{(x - 2)(x + 4)} = \dfrac{2x + 26}{(x - 2)(x + 4)}$

Remember that $-3 \times (-2) = +6$.

Option $\frac{2x + 14}{(x - 2)(x + 4)}$ uses $-6$ instead of $+6$. Option $\frac{2}{(x - 2)(x + 4)}$ doesn't multiply the tops to match the new denominator. Option $-\frac{1}{3}$ subtracts the tops and subtracts the bottoms: $\frac{2}{-6}$.
""", 5 / (x - 2) - 3 / (x + 4), [(5 * x + 20 - 3 * x - 6) / ((x - 2) * (x + 4)), 2 / ((x - 2) * (x + 4)), (5 - 3) / ((x - 2) - (x + 4))])

q("medium", r"Simplify $\dfrac{x^2 - 25}{x^2 + x} \div \dfrac{x - 5}{x}$.",
  r"$\frac{x + 5}{x + 1}$", [r"$\frac{(x - 5)^2(x + 5)}{x^2(x + 1)}$", r"$\frac{x - 5}{x + 1}$", r"$\frac{x + 1}{x + 5}$"], "D", r"""
To divide by a fraction, multiply by its reciprocal. Factorise as well:

$\dfrac{(x - 5)(x + 5)}{x(x + 1)} \times \dfrac{x}{x - 5} = \dfrac{x + 5}{x + 1}$

Option $\frac{(x - 5)^2(x + 5)}{x^2(x + 1)}$ multiplies by $\frac{x - 5}{x}$ without turning it upside down. Option $\frac{x - 5}{x + 1}$ divides out the wrong factor of $x^2 - 25$. Option $\frac{x + 1}{x + 5}$ turns the first fraction upside down instead of the second.
""", (x**2 - 25) / (x**2 + x) / ((x - 5) / x), [(x**2 - 25) / (x**2 + x) * (x - 5) / x, (x - 5) / (x + 1), (x**2 + x) / (x**2 - 25) * ((x - 5) / x)])

q("medium", r"Solve the equation $\dfrac{6}{x} = x - 1$.",
  "$x = 3$ or $x = -2$", ["$x = -3$ or $x = 2$", "$x = 6$ or $x = 7$", "$x = 3$ or $x = 2$"], "A", r"""
Multiply both sides by $x$:

$6 = x^2 - x$

$x^2 - x - 6 = 0$

$(x - 3)(x + 2) = 0$

$x = 3$ or $x = -2$

**Check:** $\frac{6}{3} = 2 = 3 - 1$ ✓ and $\frac{6}{-2} = -3 = -2 - 1$ ✓

Option $x = -3$ or $x = 2$ has both signs wrong. Option $x = 6$ or $x = 7$ puts $x = 6$ and $x - 1 = 6$; that works only when the product is $0$. Option $x = 3$ or $x = 2$ loses a minus sign.
""", roots(lambda n: n * n - n - 6), [Roots(-3, 2), Roots(6, 6 + 1), Roots(3, 2)])

q("medium", r"For what values of $x$ is $\dfrac{x + 1}{x^2 - 2x - 24}$ undefined?",
  "$x = 6$ or $x = -4$", ["$x = -6$ or $x = 4$", "$x = -1$", "$x = 6$ or $x = 4$"], "B", r"""
The fraction is undefined when its denominator is zero:

$x^2 - 2x - 24 = 0$

$(x - 6)(x + 4) = 0$

$x = 6$ or $x = -4$

Option $x = -6$ or $x = 4$ has the signs the wrong way round. Option $x = -1$ makes the **top** zero, so the value of the fraction is $0$, which is defined. Option $x = 6$ or $x = 4$ loses the minus sign of $-4$.
""", roots(lambda n: n * n - 2 * n - 24), [Roots(-6, 4), only(-1), Roots(6, 4)])

q("medium", r"Given that $a : b = 3 : 5$, find the value of $\dfrac{4a + b}{2b - a}$.",
  r"$\frac{17}{7}$", ["$23$", r"$\frac{17}{13}$", r"$\frac{7}{17}$"], "C", r"""
$\dfrac{a}{b} = \dfrac{3}{5}$. Divide the top and the bottom by $b$:

$\dfrac{4 \times \frac{3}{5} + 1}{2 - \frac{3}{5}} = \dfrac{\frac{17}{5}}{\frac{7}{5}} = \dfrac{17}{7}$

(Using $a = 3$ and $b = 5$ gives the same: $\frac{12 + 5}{10 - 3}$.)

Option $23$ uses $a = 5$ and $b = 3$. Option $\frac{17}{13}$ adds on the bottom, $10 + 3$. Option $\frac{7}{17}$ is upside down.
""", F(4 * 3 + 5, 2 * 5 - 3), [F(4 * 5 + 3, 2 * 3 - 5), F(17, 10 + 3), F(7, 17)])

q("medium", r"For what values of $x$ is $\dfrac{x^2 - 7x + 12}{x - 5}$ equal to **zero**?",
  "$x = 3$ or $x = 4$", ["$x = 5$", "$x = -3$ or $x = -4$", "$x = 0$"], "D", r"""
A fraction is zero when its **top** is zero (and its bottom is not):

$x^2 - 7x + 12 = 0$

$(x - 3)(x - 4) = 0$

$x = 3$ or $x = 4$. Neither value makes $x - 5$ zero.

Option $x = 5$ makes the **bottom** zero, so the fraction is undefined there. Option $x = -3$ or $x = -4$ has the wrong signs. Option $x = 0$ gives $\frac{12}{-5}$, which is not zero.
""", roots(lambda n: n * n - 7 * n + 12), [only(5), Roots(-3, -4), only(0)])

q("medium", r"Simplify $\dfrac{x}{x - y} + \dfrac{y}{y - x}$.",
  "$1$", [r"$\frac{x + y}{x - y}$", "$-1$", "$0$"], "A", r"""
$y - x = -(x - y)$, so $\dfrac{y}{y - x} = -\dfrac{y}{x - y}$

$\dfrac{x}{x - y} - \dfrac{y}{x - y} = \dfrac{x - y}{x - y} = 1$

Option $\frac{x + y}{x - y}$ takes $y - x$ and $x - y$ as equal, and misses the change of sign. Option $-1$ puts the minus sign on the wrong fraction. Option $0$ adds the denominators, $(x - y) + (y - x) = 0$, but we can't divide by zero.
""", x / (x - y) + y / (y - x), [(x + y) / (x - y), -x / (x - y) + y / (x - y), 0])

q("medium", r"Solve the equation $\dfrac{2x + 1}{x - 3} = 3$.",
  "$10$", ["$4$", "$-8$", "$-2$"], "B", r"""
Multiply both sides by $(x - 3)$:

$2x + 1 = 3(x - 3) = 3x - 9$

$1 + 9 = 3x - 2x$

$x = 10$

**Check:** $\dfrac{21}{7} = 3$ ✓

Option $4$ forgets to multiply the $3$ in the bracket: $2x + 1 = 3x - 3$. Option $-8$ uses $3x + 9$. Option $-2$ adds the $x$ terms: $2x + 3x = -9 - 1$.
""", next(n for n in range(-60, 61) if n != 3 and F(2 * n + 1, n - 3) == 3), [1 + 3, 1 - 9, F(-9 - 1, 5)])

q("medium", r"Express $\dfrac{1}{x^2} + \dfrac{2}{3x}$ as a single fraction.",
  r"$\frac{3 + 2x}{3x^2}$", [r"$\frac{3}{x^2 + 3x}$", r"$\frac{5}{3x^2}$", r"$\frac{3 + 2x}{3x^3}$"], "C", r"""
The LCM of $x^2$ and $3x$ is $3x^2$:

- $\dfrac{1}{x^2} = \dfrac{3}{3x^2}$
- $\dfrac{2}{3x} = \dfrac{2x}{3x^2}$

Sum $= \dfrac{3 + 2x}{3x^2}$

Option $\frac{3}{x^2 + 3x}$ adds the tops and adds the bottoms. Option $\frac{5}{3x^2}$ forgets to multiply the $2$ by $x$. Option $\frac{3 + 2x}{3x^3}$ multiplies the denominators, but the tops match the smaller denominator $3x^2$.
""", 1 / x**2 + 2 / (3 * x), [3 / (x**2 + 3 * x), 5 / (3 * x**2), (3 + 2 * x) / (3 * x**3)])

# ======================= HARD =======================
q("hard", r"Simplify $\dfrac{a^2 - 9b^2}{a^2 + ab - 6b^2}$.",
  r"$\frac{a - 3b}{a - 2b}$", [r"$\frac{a + 3b}{a - 2b}$", r"$\frac{9b}{6b - a}$", r"$\frac{a - 3b}{a + 2b}$"], "D", r"""
- top (difference of two squares): $(a - 3b)(a + 3b)$
- bottom: $(a + 3b)(a - 2b)$

$\dfrac{(a - 3b)(a + 3b)}{(a + 3b)(a - 2b)} = \dfrac{a - 3b}{a - 2b}$

Option $\frac{a + 3b}{a - 2b}$ divides out the wrong factor of the top. Option $\frac{9b}{6b - a}$ crosses out the $a^2$ terms, but only **factors** can be divided out. Option $\frac{a - 3b}{a + 2b}$ has the wrong sign: $(a + 3b)(a + 2b)$ is $a^2 + 5ab + 6b^2$.
""", (a**2 - 9 * b**2) / (a**2 + a * b - 6 * b**2), [(a + 3 * b) / (a - 2 * b), -9 * b**2 / (a * b - 6 * b**2), (a - 3 * b) / (a + 2 * b)])

q("hard", r"Simplify $\dfrac{2}{x - 3} - \dfrac{12}{x^2 - 9}$.",
  r"$\frac{2}{x + 3}$", [r"$\frac{2x - 9}{x^2 - 9}$", r"$-\frac{10}{x^2 - 9}$", r"$\frac{2}{x - 3}$"], "A", r"""
$x^2 - 9 = (x - 3)(x + 3)$, so this is the LCM:

$\dfrac{2(x + 3) - 12}{(x - 3)(x + 3)} = \dfrac{2x - 6}{(x - 3)(x + 3)}$

Factorise the top and simplify:

$\dfrac{2(x - 3)}{(x - 3)(x + 3)} = \dfrac{2}{x + 3}$

Option $\frac{2x - 9}{x^2 - 9}$ multiplies only the $x$ in the bracket by $2$: $2x + 3 - 12$. Option $-\frac{10}{x^2 - 9}$ subtracts the tops without a common denominator. Option $\frac{2}{x - 3}$ divides out the wrong factor of the bottom.
""", 2 / (x - 3) - 12 / (x**2 - 9), [(2 * x + 3 - 12) / (x**2 - 9), (2 - 12) / (x**2 - 9), 2 / (x - 3)])

q("hard", r"Solve the equation $\dfrac{6}{x} - \dfrac{6}{x + 1} = 1$.",
  "$x = 2$ or $x = -3$", ["$x = -2$ or $x = 3$", "$x = 5$ or $x = 6$", "$x = 0$ or $x = -1$"], "B", r"""
Multiply every term by $x(x + 1)$:

$6(x + 1) - 6x = x(x + 1)$

$6 = x^2 + x$

$x^2 + x - 6 = 0$

$(x - 2)(x + 3) = 0$

$x = 2$ or $x = -3$

**Check:** $\frac{6}{2} - \frac{6}{3} = 3 - 2 = 1$ ✓ and $\frac{6}{-3} - \frac{6}{-2} = -2 + 3 = 1$ ✓

Option $x = -2$ or $x = 3$ has both signs wrong. Option $x = 5$ or $x = 6$ puts $x = 6$ and $x + 1 = 6$; that works only when the product is $0$. Option $x = 0$ or $x = -1$ gives the values for which the fractions are undefined.
""", Roots(*[n for n in range(-60, 61) if n not in (0, -1) and F(6, n) - F(6, n + 1) == 1]), [Roots(-2, 3), Roots(6, 6 - 1), Roots(0, -1)])

X = (a + 2) / (a - 1)
q("hard", r"If $x = \dfrac{a + 2}{a - 1}$, express $\dfrac{x + 1}{x - 1}$ in terms of $a$.",
  r"$\frac{2a + 1}{3}$", ["$2a + 1$", r"$\frac{3}{2a + 1}$", r"$\frac{2a + 3}{3}$"], "C", r"""
Substitute for $x$, then multiply the top and the bottom by $(a - 1)$:

$\dfrac{\frac{a + 2}{a - 1} + 1}{\frac{a + 2}{a - 1} - 1} = \dfrac{(a + 2) + (a - 1)}{(a + 2) - (a - 1)}$

$= \dfrac{2a + 1}{a + 2 - a + 1} = \dfrac{2a + 1}{3}$

Option $2a + 1$ makes a sign mistake on the bottom: $a + 2 - a - 1 = 1$. Option $\frac{3}{2a + 1}$ is upside down. Option $\frac{2a + 3}{3}$ uses $a + 1$ instead of $a - 1$ on the top.
""", (X + 1) / (X - 1), [(2 * a + 1) / 1, (X - 1) / (X + 1), (a + 2 + a + 1) / 3])

q("hard", r"Simplify $\left(\dfrac{1}{a} - \dfrac{1}{b}\right) \div \left(\dfrac{1}{a^2} - \dfrac{1}{b^2}\right)$.",
  r"$\frac{ab}{a + b}$", ["$a + b$", r"$\frac{a + b}{ab}$", r"$\frac{ab}{b - a}$"], "D", r"""
Write each bracket as a single fraction:

- $\dfrac{1}{a} - \dfrac{1}{b} = \dfrac{b - a}{ab}$
- $\dfrac{1}{a^2} - \dfrac{1}{b^2} = \dfrac{b^2 - a^2}{a^2b^2} = \dfrac{(b - a)(b + a)}{a^2b^2}$

Multiply the first by the reciprocal of the second:

$\dfrac{b - a}{ab} \times \dfrac{a^2b^2}{(b - a)(b + a)} = \dfrac{ab}{a + b}$

Option $a + b$ divides term by term: $\frac{1}{a} \div \frac{1}{a^2} = a$ and $\frac{1}{b} \div \frac{1}{b^2} = b$. Option $\frac{a + b}{ab}$ is upside down. Option $\frac{ab}{b - a}$ divides out the wrong factor of $b^2 - a^2$.
""", (1 / a - 1 / b) / (1 / a**2 - 1 / b**2), [a + b, (a + b) / (a * b), a * b / (b - a)])

v = next(v for v in range(1, 200) if F(120, v) + F(120, v + 20) == 5)
q("hard", "A driver travels $120$ km at an average speed of $v$ km/h and returns along the same road at $(v + 20)$ km/h. The two journeys take $5$ hours altogether. Find $v$.",
  "$40$", ["$60$", "$48$", "$14$"], "A", r"""
Time $= \dfrac{\text{distance}}{\text{speed}}$, so

$\dfrac{120}{v} + \dfrac{120}{v + 20} = 5$

Multiply every term by $v(v + 20)$ and divide by $5$:

$24(v + 20) + 24v = v(v + 20)$

$v^2 - 28v - 480 = 0$

$(v - 40)(v + 12) = 0$

A speed can't be negative, so $v = 40$.

**Check:** $\frac{120}{40} + \frac{120}{60} = 3 + 2 = 5$ hours ✓

Option $60$ is the speed for the return journey. Option $48$ is the average speed for the whole journey, $240 \div 5$. Option $14$ adds the fractions wrongly, as $\frac{240}{2v + 20}$.
""", v, [v + 20, F(240, 5), F(240, 5) / 2 - 10])

E1 = (x**2 - 4) / (x**2 + 3 * x) * (x**2 + 5 * x + 6) / (x - 2)
q("hard", r"Simplify $\dfrac{x^2 - 4}{x^2 + 3x} \times \dfrac{x^2 + 5x + 6}{x - 2} \div (x + 2)^2$.",
  r"$\frac{1}{x}$", ["$x$", r"$\frac{(x + 2)^4}{x}$", r"$\frac{1}{x + 3}$"], "B", r"""
Factorise everything, and turn the last expression into its reciprocal:

$\dfrac{(x - 2)(x + 2)}{x(x + 3)} \times \dfrac{(x + 2)(x + 3)}{x - 2} \times \dfrac{1}{(x + 2)^2}$

The factors $(x - 2)$, $(x + 3)$ and $(x + 2)^2$ divide out, which leaves $\dfrac{1}{x}$.

Option $x$ is upside down: the $x$ that is left is on the bottom. Option $\frac{(x + 2)^4}{x}$ multiplies by $(x + 2)^2$ instead of dividing. Option $\frac{1}{x + 3}$ divides out $x$ and leaves $(x + 3)$.
""", E1 / (x + 2)**2, [x, E1 * (x + 2)**2, 1 / (x + 3)])

paper.write(sys.argv[1])
