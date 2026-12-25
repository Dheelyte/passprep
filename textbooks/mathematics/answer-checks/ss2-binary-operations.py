r"""SS2 Binary operations questions (JAMB syllabus, Algebra).

None of the three New General Mathematics books has a chapter on this topic, so the scope comes from the
JAMB syllabus: closure, commutativity, associativity and distributivity, and identity and inverse elements.
Operation tables are written inside the question.
All questions are original.

Checks: see mcq.py. Properties, identities and inverses are found by trying every value in a range, not by
the algebra in the explanation.
Usage: python3 ss2-binary-operations.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from itertools import product
from math import hypot
from mcq import LETTERS as L, Paper, Roots

paper = Paper("Mathematics", "Algebra")
def q(diff, *rest, **kw): paper.q(diff, "Binary operations", *rest, **kw)

FEW = [F(n, d) for d in (1, 2, 3) for n in range(-7, 8)]
WIDE = sorted({F(n, d) for d in range(1, 31) for n in range(-200, 201)})
def only(found):
    found = list(found); assert len(found) == 1, found; return found[0]
def identity(op, pool=WIDE, test=FEW): return only(e for e in pool if all(op(a, e) == a == op(e, a) for a in test if a))
def inverse(op, a, e, pool=WIDE): return only(x for x in pool if op(F(a), x) == e == op(x, F(a)))
def commutes(op, pool=FEW): return all(op(a, b) == op(b, a) for a, b in product(pool, repeat=2))
def associates(op, pool=FEW[::3]): return all(op(op(a, b), c) == op(a, op(b, c)) for a, b, c in product(pool, repeat=3))
def closed(s, op): return all(op(a, b) in s for a, b in product(s, repeat=2))
def table(rows, names): # rows[i][j] = names[i] * names[j]
    return (r"$\begin{array}{c|" + "c" * len(names) + r"} \ast & " + " & ".join(names) + r" \\ \hline "
            + r" \\ ".join(" & ".join([n, *r]) for n, r in zip(names, rows)) + r" \end{array}$")

# ======================= EASY =======================
op = lambda a, b: 2 * a + 3 * b
q("easy", r"An operation $\ast$ is defined by $a \ast b = 2a + 3b$. Evaluate $4 \ast 5$.",
  "$23$", ["$22$", "$45$", "$20$"], "A", r"""
Put $a = 4$ and $b = 5$:

$4 \ast 5 = 2 \times 4 + 3 \times 5 = 8 + 15 = 23$

Option $22$ puts the numbers in the wrong order; it is $5 \ast 4$. Option $45$ adds $2$ and $3$ first and works out $5 \times (4 + 5)$. Option $20$ just multiplies $4$ by $5$.
""", op(4, 5), [op(5, 4), (2 + 3) * (4 + 5), 4 * 5])

op = lambda p, r: p**2 - r
q("easy", r"The operation $\circ$ is defined by $p \circ q = p^2 - q$. Evaluate $(-3) \circ 5$.",
  "$4$", ["$-14$", "$14$", "$28$"], "B", r"""
Put $p = -3$ and $q = 5$:

$(-3)^2 - 5 = 9 - 5 = 4$

Option $-14$ takes $(-3)^2$ as $-9$. Option $14$ adds $5$ instead of subtracting it. Option $28$ puts the numbers in the wrong order: $5^2 - (-3)$.
""", op(-3, 5), [-9 - 5, 9 + 5, op(5, -3)])

four = {r"$a \ast b = a - 2b$": lambda a, b: a - 2 * b, r"$a \ast b = a + b + ab$": lambda a, b: a + b + a * b,
        r"$a \ast b = a + b - 5$": lambda a, b: a + b - 5, r"$a \ast b = a^2 + b^2$": lambda a, b: a * a + b * b}
q("easy", r"Which of these operations on the real numbers is **not** commutative?",
  r"$a \ast b = a - 2b$", [r"$a \ast b = a + b + ab$", r"$a \ast b = a + b - 5$", r"$a \ast b = a^2 + b^2$"], "C", r"""
An operation is commutative if $a \ast b = b \ast a$ for **all** values of $a$ and $b$.

For $a \ast b = a - 2b$:

- $1 \ast 3 = 1 - 6 = -5$
- $3 \ast 1 = 3 - 2 = 1$

These are different, so it is not commutative.

The others stay the same when $a$ and $b$ change places, because the order doesn't matter when you add or multiply:

- Option $a \ast b = a + b + ab$
- Option $a \ast b = a + b - 5$
- Option $a \ast b = a^2 + b^2$
""", only(k for k, f in four.items() if not commutes(f)), [k for k, f in four.items() if commutes(f)])

op = lambda a, b: a + b - 4
q("easy", r"An operation on the real numbers is defined by $a \ast b = a + b - 4$. Find the identity element.",
  "$4$", ["$0$", "$-4$", "$1$"], "D", r"""
The identity element $e$ leaves every number unchanged: $a \ast e = a$

$a + e - 4 = a$

$e - 4 = 0$, so $e = 4$

**Check:** $7 \ast 4 = 7 + 4 - 4 = 7$ ✓

Option $0$ is the identity for ordinary addition. Option $-4$ has the wrong sign. Option $1$ is the identity for ordinary multiplication.
""", identity(op), [0, -4, 1])

N = 60
sets = {"the even numbers": set(range(0, N, 2)), "the odd numbers": set(range(1, N, 2)),
        "the prime numbers": {p for p in range(2, N) if all(p % d for d in range(2, p))}, "the numbers 0 and 1": {0, 1}}
shut = [k for k, s in sets.items() if all(a + b in s for a, b in product(s, repeat=2) if a + b < N)]
q("easy", "Which of these sets is **closed** under addition?",
  "the even numbers", ["the odd numbers", "the prime numbers", "the numbers 0 and 1"], "A", r"""
A set is closed under addition if the sum of **any** two of its members is also in the set.

The sum of two even numbers is always even, so **the even numbers** are closed under addition.

- Option "the odd numbers": $3 + 5 = 8$, which is even.
- Option "the prime numbers": $3 + 5 = 8$, which is not prime.
- Option "the numbers 0 and 1": $1 + 1 = 2$, which is not in the set.
""", only(shut), [k for k in sets if k not in shut])

T = ["2341", "4132", "3124", "1432"]
at = lambda r, c: int(T[r - 1][c - 1])
q("easy", r"""The table defines an operation $\ast$ on the set $\lbrace 1, 2, 3, 4 \rbrace$. Take the first number from the left column and the second from the top row. Find $3 \ast 2$.

""" + table(T, "1234"),
  "$1$", ["$3$", "$2$", "$4$"], "B", r"""
Go along the row that starts with $3$ until you are under the $2$ in the top row. The number there is $1$.

$3 \ast 2 = 1$

Option $3$ is $2 \ast 3$, so the row and the column are the wrong way round. Option $2$ is $3 \ast 3$; it is in the next column. Option $4$ is $4 \ast 2$; it is in the next row.
""", at(3, 2), [at(2, 3), at(3, 3), at(4, 2)])

op = lambda a, b: a + b - 2
q("easy", r"For the operation $a \ast b = a + b - 2$, the identity element is $2$. Find the inverse of $5$.",
  "$-1$", ["$-5$", "$-3$", "$1$"], "C", r"""
A number combined with its inverse gives the identity element. Let the inverse of $5$ be $x$:

$5 \ast x = 2$

$5 + x - 2 = 2$

$x = -1$

**Check:** $5 \ast (-1) = 5 - 1 - 2 = 2$ ✓

Option $-5$ is the inverse for ordinary addition. Option $-3$ solves $5 + x = 2$ and forgets the $-2$ in the operation. Option $1$ loses the minus sign.
""", inverse(op, 5, identity(op)), [-5, 2 - 5, 1])

op = lambda x, y: F(x * y, x + y)
q("easy", r"If $x \circ y = \dfrac{xy}{x + y}$, evaluate $6 \circ 3$.",
  "$2$", [r"$\frac{1}{2}$", "$18$", "$27$"], "D", r"""
$6 \circ 3 = \dfrac{6 \times 3}{6 + 3} = \dfrac{18}{9} = 2$

Option $\frac{1}{2}$ is upside down. Option $18$ is only the top of the fraction. Option $27$ adds $18$ and $9$ instead of dividing.
""", op(6, 3), [1 / op(6, 3), 18, 18 + 9])

# ======================= MEDIUM =======================
op = lambda a, b: a + b + 2 * a * b
q("medium", r"The operation $a \ast b = a + b + 2ab$ is defined on the rational numbers. Its identity element is $0$. Find the inverse of $3$.",
  r"$-\frac{3}{7}$", [r"$\frac{3}{7}$", "$-3$", r"$\frac{1}{3}$"], "A", r"""
Let the inverse be $x$. Then $3 \ast x = 0$:

$3 + x + 2 \times 3 \times x = 0$

$3 + 7x = 0$

$x = -\dfrac{3}{7}$

Option $\frac{3}{7}$ loses the minus sign. Option $-3$ is the inverse for ordinary addition. Option $\frac{1}{3}$ is the inverse for ordinary multiplication.
""", inverse(op, 3, identity(op)), [F(3, 7), -3, F(1, 3)])

op = lambda x, y: 3 * x - 2 * y
q("medium", r"The operation $\ast$ is defined by $x \ast y = 3x - 2y$. If $5 \ast k = 7$, find $k$.",
  "$4$", [r"$\frac{17}{3}$", "$11$", "$-4$"], "B", r"""
Put $x = 5$ and $y = k$:

$3 \times 5 - 2k = 7$

$15 - 2k = 7$

$2k = 8$, so $k = 4$

Option $\frac{17}{3}$ solves $k \ast 5 = 7$, which has the numbers in the wrong order. Option $11$ adds $15$ and $7$ instead of subtracting. Option $-4$ has a sign mistake.
""", only(k for k in WIDE if op(5, k) == 7), [only(k for k in WIDE if op(k, 5) == 7), F(15 + 7, 2), -4])

op = lambda a, b: a * b - a
q("medium", r"If $a \circ b = ab - a$, evaluate $(2 \circ 3) \circ 4$.",
  "$12$", ["$16$", "$4$", "$8$"], "C", r"""
Work out the bracket first:

$2 \circ 3 = 2 \times 3 - 2 = 4$

Now combine this with $4$:

$4 \circ 4 = 4 \times 4 - 4 = 12$

Option $16$ is $2 \circ (3 \circ 4)$; the brackets are in the wrong place. Option $4$ stops after the bracket. Option $8$ subtracts the **second** number each time instead of the first.
""", op(op(2, 3), 4), [op(2, op(3, 4)), op(2, 3), (2 * 3 - 3) * 4 - 4])

op = lambda a, b: (a + b) / F(2)
say = {(True, False): "commutative but not associative", (False, True): "associative but not commutative",
       (True, True): "both commutative and associative", (False, False): "neither commutative nor associative"}
true = (commutes(op), associates(op))
q("medium", r"An operation on the rational numbers is defined by $a \ast b = \dfrac{a + b}{2}$. Which statement describes it?",
  say[True, False], [say[False, True], say[True, True], say[False, False]], "D", r"""
**Commutative?** $\dfrac{a + b}{2} = \dfrac{b + a}{2}$, so $a \ast b = b \ast a$ ✓

**Associative?** Try $0$, $0$ and $4$:

- $(0 \ast 0) \ast 4 = 0 \ast 4 = 2$
- $0 \ast (0 \ast 4) = 0 \ast 2 = 1$

These are different, so it is not associative ✗

The operation is **commutative but not associative**.

Option "associative but not commutative" has the two properties the wrong way round. Option "both commutative and associative" would need the two results above to be equal. Option "neither commutative nor associative" is wrong because $a + b = b + a$.
""", say[true], [v for k, v in say.items() if k != true])

S = [2, 4, 6, 8]
q("medium", r"On the set $\lbrace 2, 4, 6, 8 \rbrace$, $x \ast y$ is the **units digit** of $x \times y$. For example, $4 \ast 8 = 2$, because $4 \times 8 = 32$. Find the identity element.",
  "$6$", ["$1$", "$2$", "$8$"], "A", r"""
The identity element must leave every member unchanged. Try $6$:

- $2 \times 6 = 12$, so $2 \ast 6 = 2$
- $4 \times 6 = 24$, so $4 \ast 6 = 4$
- $6 \times 6 = 36$, so $6 \ast 6 = 6$
- $8 \times 6 = 48$, so $8 \ast 6 = 8$

The identity element is $6$.

Option $1$ is the identity for ordinary multiplication, but it is **not in the set**. Option $2$ changes $4$ to $8$. Option $8$ changes $2$ to $6$.
""", only(e for e in S if all(a * e % 10 == a for a in S)), [1, 2, 8])

op = lambda p, r: hypot(p, r)
q("medium", r"The operation $\circ$ is defined by $p \circ q = \sqrt{p^2 + q^2}$. Evaluate $(3 \circ 4) \circ 12$.",
  "$13$", ["$19$", "$17$", "$169$"], "B", r"""
Bracket first:

$3 \circ 4 = \sqrt{9 + 16} = \sqrt{25} = 5$

Then:

$5 \circ 12 = \sqrt{25 + 144} = \sqrt{169} = 13$

Option $19$ adds the three numbers. Option $17$ adds $5$ and $12$ in the last step. Option $169$ forgets the last square root.
""", op(op(3, 4), 12), [3 + 4 + 12, 5 + 12, 5**2 + 12**2])

q("medium", r"The operation $a \ast b = 3a + kb + ab$ is **commutative**. Find the value of $k$.",
  "$3$", ["$-3$", "$0$", "$1$"], "C", r"""
Commutative means that $a \ast b = b \ast a$ for all $a$ and $b$:

$3a + kb + ab = 3b + ka + ba$

The terms $ab$ and $ba$ are equal, so $3a + kb = ka + 3b$. This is true for all $a$ and $b$ only if $k = 3$.

**Check:** $1 \ast 2 = 3 + 6 + 2 = 11$ and $2 \ast 1 = 6 + 3 + 2 = 11$ ✓

Option $-3$ gives $1 \ast 2 = -1$ but $2 \ast 1 = 5$. Option $0$ gives $1 \ast 2 = 5$ but $2 \ast 1 = 8$. Option $1$ gives $1 \ast 2 = 7$ but $2 \ast 1 = 9$.
""", only(k for k in range(-20, 21) if commutes(lambda a, b: 3 * a + k * b + a * b)), [-3, 0, 1])

show = lambda s: r"$\lbrace " + ", ".join(map(str, s)) + r" \rbrace$"
sets = [(0, 1, 2), (1, 2, 3), (0, 2, 3), (0, 1, 3)]
gap = lambda a, b: abs(a - b)
q("medium", r"$a \ast b$ is the **positive difference** between $a$ and $b$, or $0$ if they are equal. Which of these sets is closed under $\ast$?",
  show(sets[0]), [show(s) for s in sets[1:]], "D", r"""
In $\lbrace 0, 1, 2 \rbrace$, the only possible differences are $0$, $1$ and $2$. They are all in the set, so it is closed.

- Option $\lbrace 1, 2, 3 \rbrace$: $1 \ast 1 = 0$, which is not in the set.
- Option $\lbrace 0, 2, 3 \rbrace$: $3 \ast 2 = 1$, which is not in the set.
- Option $\lbrace 0, 1, 3 \rbrace$: $3 \ast 1 = 2$, which is not in the set.
""", show(only(s for s in sets if closed(s, gap))), [show(s) for s in sets if not closed(s, gap)])

op = lambda a, b: a * a - 2 * b
q("medium", r"If $a \ast b = a^2 - 2b$, find the values of $x$ for which $x \ast x = 8$.",
  "$x = 4$ or $x = -2$", ["$x = -4$ or $x = 2$", "$x = 8$ or $x = 10$", "$x = 4$ or $x = 2$"], "A", r"""
$x \ast x = x^2 - 2x$, so

$x^2 - 2x = 8$

$x^2 - 2x - 8 = 0$

$(x - 4)(x + 2) = 0$

$x = 4$ or $x = -2$

**Check:** $4 \ast 4 = 16 - 8 = 8$ ✓ and $(-2) \ast (-2) = 4 + 4 = 8$ ✓

Option $x = -4$ or $x = 2$ has both signs wrong. Option $x = 8$ or $x = 10$ writes $x(x - 2) = 8$ and puts each factor equal to $8$, but this works only when the product is $0$. Option $x = 4$ or $x = 2$ has the second sign wrong.
""", Roots(*[x for x in WIDE if op(x, x) == 8]), [Roots(-4, 2), Roots(8, 10), Roots(4, 2)])

q("medium", r"$\ast$ and $\oplus$ are two operations on the same set. Which statement says that $\ast$ is **distributive** over $\oplus$?",
  r"$a \ast (b \oplus c) = (a \ast b) \oplus (a \ast c)$",
  [r"$a \ast (b \oplus c) = (a \ast b) \oplus c$", r"$a \ast (b \ast c) = (a \ast b) \ast c$", r"$a \ast b = b \ast a$"], "B", r"""
Think of ordinary numbers, with $\ast$ as $\times$ and $\oplus$ as $+$. Multiplication is distributive over addition:

$a \times (b + c) = (a \times b) + (a \times c)$

So the statement is $a \ast (b \oplus c) = (a \ast b) \oplus (a \ast c)$.

Option $a \ast (b \oplus c) = (a \ast b) \oplus c$ doesn't combine $a$ with $c$. Option $a \ast (b \ast c) = (a \ast b) \ast c$ says that $\ast$ is **associative**. Option $a \ast b = b \ast a$ says that $\ast$ is **commutative**.
""", r"$a \ast (b \oplus c) = (a \ast b) \oplus (a \ast c)$",
  [r"$a \ast (b \oplus c) = (a \ast b) \oplus c$", r"$a \ast (b \ast c) = (a \ast b) \ast c$", r"$a \ast b = b \ast a$"], hand=True)

m, n = only((m, n) for m, n in product(range(-20, 21), repeat=2) if (m + 2 * n, 3 * m + n) == (8, 9))
q("medium", r"An operation is defined by $a \ast b = ma + nb$, where $m$ and $n$ are constants. If $1 \ast 2 = 8$ and $3 \ast 1 = 9$, find $5 \ast 4$.",
  "$22$", ["$23$", "$5$", "$20$"], "C", r"""
Use the two facts to find $m$ and $n$:

- $1 \ast 2 = 8$ gives $m + 2n = 8$
- $3 \ast 1 = 9$ gives $3m + n = 9$

From the second, $n = 9 - 3m$. Put this into the first:

$m + 18 - 6m = 8$, so $m = 2$ and $n = 3$

$5 \ast 4 = 2 \times 5 + 3 \times 4 = 22$

Option $23$ has $m$ and $n$ the wrong way round. Option $5$ is $m + n$. Option $20$ just multiplies $5$ by $4$.
""", 5 * m + 4 * n, [5 * n + 4 * m, m + n, 5 * 4])

# ======================= HARD =======================
a = F(L["a"])
q("hard", r"The operation $\ast$ is defined on the real numbers by $a \ast b = a + b - ab$. The identity element is $0$. Find the inverse of $a$, where $a \ne 1$.",
  r"$\frac{a}{a - 1}$", [r"$\frac{a}{1 - a}$", r"$\frac{a}{a + 1}$", r"$\frac{a - 1}{a}$"], "D", r"""
Let the inverse of $a$ be $x$. Then $a \ast x = 0$:

$a + x - ax = 0$

$a = ax - x$

$a = x(a - 1)$

$x = \dfrac{a}{a - 1}$

**Check:** for $a = 3$, $x = \dfrac{3}{2}$, and $3 + \dfrac{3}{2} - \dfrac{9}{2} = 0$ ✓

Option $\frac{a}{1 - a}$ has the wrong sign. Option $\frac{a}{a + 1}$ makes a sign mistake when factorising. Option $\frac{a - 1}{a}$ is upside down.
""", only({F(p, d) for d in range(1, 120) for p in range(-240, 241) if a + F(p, d) - a * F(p, d) == 0}), [a / (1 - a), a / (a + 1), (a - 1) / a])

op = lambda a, b: F(a) * b / 5
e = identity(op)
q("hard", r"The operation $\ast$ is defined on the non-zero rational numbers by $a \ast b = \dfrac{ab}{5}$. Find the inverse of $2$.",
  r"$\frac{25}{2}$", [r"$\frac{5}{2}$", r"$\frac{1}{2}$", r"$\frac{2}{25}$"], "A", r"""
**First find the identity element, $e$:**

$\dfrac{ae}{5} = a$, so $e = 5$

**Then find the inverse of $2$.** Call it $x$:

$\dfrac{2x}{5} = 5$

$2x = 25$, so $x = \dfrac{25}{2}$

Option $\frac{5}{2}$ takes the identity element as $1$. Option $\frac{1}{2}$ is the inverse for ordinary multiplication. Option $\frac{2}{25}$ is upside down.
""", inverse(op, 2, e), [inverse(op, 2, 1), F(1, 2), F(2, 25)])

name = dict(zip((2, 1, 4, 3), "pqrs"))  # multiplication modulo 5 with the numbers hidden behind letters
num = {v: k for k, v in name.items()}
W = [[name[num[x] * num[y] % 5] for y in "pqrs"] for x in "pqrs"]
look = lambda x, y: W["pqrs".index(x)]["pqrs".index(y)]
one = only(e for e in "pqrs" if all(look(x, e) == x == look(e, x) for x in "pqrs"))
q("hard", r"""The table defines an operation $\ast$ on the set $\lbrace p, q, r, s \rbrace$. Find the inverse of $p$.

""" + table(W, "pqrs"),
  "$s$", ["$q$", "$p$", "$r$"], "B", r"""
**Find the identity element.** The row that starts with $q$ is $p, q, r, s$, the same as the top row, and so is the column under $q$. So $q$ leaves every letter unchanged, and it is the identity element.

**Find the inverse of $p$.** Look along the row that starts with $p$ until you find $q$. It is under $s$:

$p \ast s = q$

Also, $s \ast p = q$ ✓. So the inverse of $p$ is $s$.

Option $q$ is the identity element. Option $p$ would need $p \ast p = q$, but $p \ast p = r$. Option $r$ is $p \ast p$; it is not the inverse, because $p \ast r = s$.
""", L[only(x for x in "pqrs" if look("p", x) == one == look(x, "p"))], [L["q"], L["p"], L["r"]])

q("hard", r"The operation $a \ast b = ab + 2a + 2b + k$ on the real numbers is **associative**. Find the value of $k$.",
  "$2$", ["$4$", "$0$", "$-2$"], "C", r"""
Associative means that $(a \ast b) \ast c = a \ast (b \ast c)$ for all values. Choose easy ones: $a = 0$, $b = 0$ and $c = 1$.

- $0 \ast 0 = k$, so $(0 \ast 0) \ast 1 = k \ast 1 = k + 2k + 2 + k = 4k + 2$
- $0 \ast 1 = 2 + k$, so $0 \ast (0 \ast 1) = 2(2 + k) + k = 3k + 4$

$4k + 2 = 3k + 4$, so $k = 2$

**Check:** with $k = 2$, $a \ast b = (a + 2)(b + 2) - 2$, and both sides become $(a + 2)(b + 2)(c + 2) - 2$ ✓

Option $4$ makes the right side equal to $(a + 2)(b + 2)$, but this is not associative: the two results above would be $18$ and $16$. Option $0$ would give $2$ and $4$. Option $-2$ has the wrong sign; it would give $-6$ and $-2$.
""", only(k for k in range(-20, 21) if associates(lambda a, b: a * b + 2 * a + 2 * b + k)), [4, 0, -2])

q("hard", r"How many **different** binary operations can be defined on the set $\lbrace 0, 1 \rbrace$?",
  "$16$", ["$4$", "$8$", "$256$"], "D", r"""
The table of the operation has $2 \times 2 = 4$ spaces: $0 \ast 0$, $0 \ast 1$, $1 \ast 0$ and $1 \ast 1$.

Each space can be filled with $0$ or $1$, so there are $2$ choices for each:

$2 \times 2 \times 2 \times 2 = 2^4 = 16$

Option $4$ is only the number of spaces in the table. Option $8$ multiplies $2$ by $4$ instead of finding $2^4$. Option $256$ is $4^4$; it gives four choices for each space.
""", len(set(product((0, 1), repeat=4))), [4, 2 * 4, 4**4])

op = lambda a, b: a + b - 3 * a * b
q("hard", r"The operation $a \ast b = a + b - 3ab$ is defined on the rational numbers. Which number has **no** inverse?",
  r"$\frac{1}{3}$", ["$0$", "$3$", r"$-\frac{1}{3}$"], "A", r"""
$a \ast 0 = a$, so the identity element is $0$.

Let the inverse of $a$ be $x$:

$a + x - 3ax = 0$

$x(1 - 3a) = -a$

If $1 - 3a = 0$, there is no value of $x$. This happens when $a = \dfrac{1}{3}$.

**Check:** $\dfrac{1}{3} \ast x = \dfrac{1}{3} + x - x = \dfrac{1}{3}$ for every $x$, so it is never $0$ ✓

Option $0$ is its own inverse, because $0 \ast 0 = 0$. Option $3$ has the inverse $\dfrac{3}{8}$. Option $-\frac{1}{3}$ has the wrong sign; its inverse is $\dfrac{1}{6}$.
""", only(v for v in (F(1, 3), F(0), F(3), F(-1, 3)) if not any(op(v, x) == 0 for x in WIDE)), [0, 3, F(-1, 3)])

star, ring = (lambda a, b: a + 2 * b), (lambda a, b: a * b - a)
q("hard", r"Two operations are defined by $a \ast b = a + 2b$ and $a \circ b = ab - a$. If $(x \ast 3) \circ 3 = x \ast 10$, find $x$.",
  "$8$", ["$1$", "$14$", "$32$"], "B", r"""
**Left side:** $x \ast 3 = x + 6$

$(x + 6) \circ 3 = 3(x + 6) - (x + 6) = 2(x + 6) = 2x + 12$

**Right side:** $x \ast 10 = x + 20$

$2x + 12 = x + 20$, so $x = 8$

**Check:** $8 \ast 3 = 14$, $14 \circ 3 = 42 - 14 = 28$, and $8 \ast 10 = 28$ ✓

Option $1$ forgets to subtract $a$ in $ab - a$: $3(x + 6) = x + 20$. Option $14$ takes $x \ast 3$ as $x + 3$. Option $32$ adds $12$ to $20$ instead of subtracting it.
""", only(x for x in WIDE if ring(star(x, 3), 3) == star(x, 10)),
  [only(x for x in WIDE if 3 * star(x, 3) == star(x, 10)), only(x for x in WIDE if ring(x + 3, 3) == star(x, 10)), 20 + 12])

paper.write(sys.argv[1])
