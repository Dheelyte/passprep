"""SS1 Algebraic expressions questions (New General Mathematics SS1, Chapter 4: simplification and substitution).

Original questions that follow the chapter's methods: letters for numbers, grouping like terms, removing
brackets (including the line over terms as a bracket), expanding pairs of brackets, coefficients,
algebraic fractions, factorising by common factor and by grouping, and substitution.
None copy the book's examples or exercises.

Every option is evaluated exactly as displayed (algebra_check.py): the keyed option must equal the
target expression at random points, and every other option must differ from it.
Usage: python3 ss1-algebraic-expressions.py <out.csv>
"""
import csv, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from algebra_check import letters, same

Q = []  # (subtopic, difficulty, stem, options, letter, explanation, target)

def q(diff, stem, target, answer, distractors, letter, expl):
    """target: the expression the question asks about (KaTeX string, or a function of the variables)."""
    opts = list(distractors)
    opts.insert("ABCD".index(letter), answer)
    Q.append((SUB, diff, stem, opts, letter, expl.strip(), target))

S, T, SUB = "Mathematics", "Algebra", "Algebraic expressions"

# ======================= USE OF LETTERS =======================
q("easy", "A trader has $x$ naira. She spends $y$ naira on rice and ₦250 on transport. How much money, in naira, does she have left?",
  lambda V: V["x"] - V["y"] - 250,
  "$x - y - 250$", ["$x - y + 250$", "$x + y - 250$", "$250 - x - y$"], "C", r"""
Everything she spends is taken away from what she had:

$x - y - 250$

**Check with numbers:** if she had ₦1,000 and spent ₦300 on rice, she has ₦1,000 $-$ ₦300 $-$ ₦250 $=$ ₦450 left, and $1000 - 300 - 250 = 450$ ✓

Option $x - y + 250$ adds the transport money instead of taking it away.
""")

q("easy", "Express $k$ kilometres and $m$ metres in metres.",
  lambda V: 1000 * V["k"] + V["m"],
  "$1000k + m$", ["$100k + m$", "$k + 1000m$", "$1000(k + m)$"], "A", r"""
$1$ km $= 1000$ m, so $k$ km $= 1000 \times k = 1000k$ m.

Add the $m$ metres: $1000k + m$

Option $1000(k + m)$ also multiplies the $m$ metres by $1000$, but they are already in metres. Option $100k + m$ uses $100$, which changes metres to centimetres, not kilometres to metres.
""")

q("medium", "The perimeter of a rectangle is $(8x + 6)$ cm and its length is $(3x + 2)$ cm. Find its breadth in cm.",
  lambda V: (8 * V["x"] + 6) / 2 - (3 * V["x"] + 2),
  "$x + 1$", ["$5x + 4$", "$x + 5$", r"$\frac{5x + 4}{2}$"], "D", r"""
Perimeter $= 2(\text{length} + \text{breadth})$, so half the perimeter is length $+$ breadth:

$\frac{8x + 6}{2} = 4x + 3$

**Breadth:** $(4x + 3) - (3x + 2) = 4x + 3 - 3x - 2 = x + 1$

**Check:** $2\big((3x + 2) + (x + 1)\big) = 2(4x + 3) = 8x + 6$ ✓

Option $x + 5$ forgets that the minus sign turns $+2$ into $-2$. Option $5x + 4$ takes one length from the whole perimeter, but the perimeter contains two lengths and two breadths.
""")

q("hard", "In a test, $m$ boys scored an average of $a$ marks and $n$ girls scored an average of $b$ marks. The teacher then added $2$ marks to every student's score. What is the new average mark for the whole class?",
  lambda V: (V["m"] * (V["a"] + 2) + V["n"] * (V["b"] + 2)) / (V["m"] + V["n"]),
  r"$\frac{ma + nb}{m + n} + 2$", [r"$\frac{a + b}{2} + 2$", r"$\frac{ma + nb + 2}{m + n}$", r"$\frac{ma + nb}{m + n + 2}$"], "B", r"""
Average $= \frac{\text{total marks}}{\text{number of students}}$

**Total marks before:** boys $m \times a = ma$, girls $n \times b = nb$, so the class total is $ma + nb$ for $m + n$ students.

**Adding $2$ to every score** adds $2(m + n)$ to the total:

$\frac{ma + nb + 2(m + n)}{m + n} = \frac{ma + nb}{m + n} + \frac{2(m + n)}{m + n} = \frac{ma + nb}{m + n} + 2$

Option $\frac{a + b}{2} + 2$ averages the two averages, which is only right when $m = n$. Option $\frac{ma + nb + 2}{m + n}$ adds $2$ marks once to the total instead of $2$ to each student.
""")

q("hard", "A bus travels for $t$ hours at $u$ km/h, then for $2$ hours at $v$ km/h. What is its average speed, in km/h, for the whole journey?",
  lambda V: (V["u"] * V["t"] + V["v"] * 2) / (V["t"] + 2),
  r"$\frac{ut + 2v}{t + 2}$", [r"$\frac{u + v}{2}$", r"$\frac{ut + 2v}{2t}$", r"$\frac{u + v}{t + 2}$"], "A", r"""
Average speed $= \frac{\text{total distance}}{\text{total time}}$

- First part: $u \times t = ut$ km
- Second part: $v \times 2 = 2v$ km

**Total distance:** $ut + 2v$ km. **Total time:** $t + 2$ hours.

**Average speed:** $\frac{ut + 2v}{t + 2}$ km/h

Option $\frac{u + v}{2}$ averages the two speeds, which is only right when both parts take the same time. Option $\frac{u + v}{t + 2}$ adds speeds, not distances.
""")

# ======================= GROUPING LIKE TERMS =======================
q("easy", "Simplify $7m - 3n - 4m + 5n - m$.",
  "$7m - 3n - 4m + 5n - m$",
  "$2m + 2n$", ["$3m + 2n$", "$2m - 2n$", "$4m + 2n$"], "C", r"""
Group the like terms:

- $m$ terms: $7m - 4m - m = 2m$
- $n$ terms: $-3n + 5n = 2n$

**Answer:** $2m + 2n$

Option $3m + 2n$ forgets the last $-m$ (a lone $m$ means $1m$). Option $4m + 2n$ adds that $m$ instead of taking it away.
""")

# ======================= REMOVING BRACKETS =======================
q("easy", "Remove the brackets and simplify $4(2a - 3b) - 3(a - 2b)$.",
  "$4(2a - 3b) - 3(a - 2b)$",
  "$5a - 6b$", ["$5a - 18b$", "$11a - 6b$", "$5a - 5b$"], "B", r"""
Multiply every term inside each bracket by the number outside it, sign included:

- $4(2a - 3b) = 8a - 12b$
- $-3(a - 2b) = -3a + 6b$, since $-3 \times -2b = +6b$

**Collect like terms:** $8a - 3a - 12b + 6b = 5a - 6b$

Option $5a - 18b$ writes $-3 \times -2b$ as $-6b$. Option $5a - 5b$ multiplies only the first term in each bracket.
""")

q("medium", "Simplify $2x(3x - 4) - 5(x^2 - 2x + 1)$.",
  "$2x(3x - 4) - 5(x^2 - 2x + 1)$",
  "$x^2 + 2x - 5$", ["$x^2 - 18x + 5$", "$x^2 + 2x + 5$", "$x^2 - 10x + 1$"], "D", r"""
- $2x(3x - 4) = 6x^2 - 8x$
- $-5(x^2 - 2x + 1) = -5x^2 + 10x - 5$

**Collect like terms:** $6x^2 - 5x^2 - 8x + 10x - 5 = x^2 + 2x - 5$

Option $x^2 - 10x + 1$ multiplies only the first term of the second bracket by $-5$. Option $x^2 - 18x + 5$ multiplies $-2x$ and $1$ by $+5$ instead of $-5$. Option $x^2 + 2x + 5$ writes $-5 \times 1$ as $+5$.
""")

q("medium", r"Simplify $2m - (3m - \overline{4 - m})$. The line over $4 - m$ acts as a bracket.",
  r"$2m - (3m - \overline{4 - m})$",
  "$4 - 2m$", ["$4$", "$-2m - 4$", "$6m - 4$"], "A", r"""
Remove the inner bracket (the line) first. The minus sign in front of it changes every sign under it:

$3m - \overline{4 - m} = 3m - 4 + m = 4m - 4$

Then remove the outer bracket:

$2m - (4m - 4) = 2m - 4m + 4 = 4 - 2m$

Option $4$ forgets to change the sign of $-m$ under the line. Option $-2m - 4$ forgets that the minus in front of the outer bracket turns $-4$ into $+4$.
""")

# ======================= EXPANDING BRACKETS =======================
q("easy", "Expand $(x + 6)(x - 4)$.",
  "$(x + 6)(x - 4)$",
  "$x^2 + 2x - 24$", ["$x^2 - 2x - 24$", "$x^2 + 10x - 24$", "$x^2 - 24$"], "B", r"""
Multiply each term in the first bracket by each term in the second:

$x(x - 4) + 6(x - 4) = x^2 - 4x + 6x - 24 = x^2 + 2x - 24$

Option $x^2 - 24$ multiplies only the first terms and the last terms, missing the middle terms $-4x$ and $6x$. Option $x^2 - 2x - 24$ gets the sign of the middle term wrong.
""")

q("medium", "Expand $(3a - 2b)(2a + 5b)$.",
  "$(3a - 2b)(2a + 5b)$",
  "$6a^2 + 11ab - 10b^2$", ["$6a^2 - 11ab - 10b^2$", "$6a^2 + 19ab - 10b^2$", "$6a^2 - 10b^2$"], "C", r"""
$3a(2a + 5b) - 2b(2a + 5b) = 6a^2 + 15ab - 4ab - 10b^2 = 6a^2 + 11ab - 10b^2$

Option $6a^2 + 19ab - 10b^2$ adds $15ab$ and $4ab$, but the second term is $-4ab$. Option $6a^2 - 10b^2$ leaves out the middle terms.
""")

q("medium", "Expand $(2y - 5)^2$.",
  "$(2y - 5)^2$",
  "$4y^2 - 20y + 25$", ["$4y^2 - 25$", "$4y^2 - 10y + 25$", "$4y^2 - 20y - 25$"], "D", r"""
$(2y - 5)^2$ means $(2y - 5)(2y - 5)$:

$2y(2y - 5) - 5(2y - 5) = 4y^2 - 10y - 10y + 25 = 4y^2 - 20y + 25$

Option $4y^2 - 25$ squares each term separately and misses the middle term. Option $4y^2 - 10y + 25$ counts the middle term only once. Option $4y^2 - 20y - 25$ writes $-5 \times -5$ as $-25$.
""")

def x_coefficient(f):  # for a quadratic f, the coefficient of x is (f(1) - f(-1)) / 2
    return (f(F(1)) - f(F(-1))) / 2

q("medium", "Find the coefficient of $x$ in the expansion of $(3x - 4)(2x + 7)$.",
  lambda V: x_coefficient(lambda x: (3 * x - 4) * (2 * x + 7)),
  "$13$", ["$-13$", "$29$", "$-28$"], "A", r"""
The $x$ terms come from the outer and inner products:

- Outer: $3x \times 7 = 21x$
- Inner: $-4 \times 2x = -8x$

$21x - 8x = 13x$, so the coefficient of $x$ is $13$.

(Full expansion: $6x^2 + 13x - 28$.)

Option $29$ adds $21$ and $8$, ignoring the minus sign. Option $-28$ is the constant term, not the coefficient of $x$.
""")

q("hard", "Simplify $(a + 3)(a - 3) - (a - 2)^2$.",
  "$(a + 3)(a - 3) - (a - 2)^2$",
  "$4a - 13$", ["$4a - 5$", "$-4a - 13$", "$2a^2 - 4a - 5$"], "B", r"""
- $(a + 3)(a - 3) = a^2 - 3a + 3a - 9 = a^2 - 9$
- $(a - 2)^2 = a^2 - 4a + 4$

Keep the second expansion in a bracket while you subtract it:

$a^2 - 9 - (a^2 - 4a + 4) = a^2 - 9 - a^2 + 4a - 4 = 4a - 13$

Every term inside the bracket changes sign. Option $4a - 5$ changes the sign of $-4a$ but not of $+4$. Option $-4a - 13$ changes the sign of $+4$ but not of $-4a$.
""")

q("hard", "Simplify $(2p + q)^2 + (p - 2q)^2$.",
  "$(2p + q)^2 + (p - 2q)^2$",
  "$5p^2 + 5q^2$", ["$5p^2 + 8pq + 5q^2$", "$3p^2 + 3q^2$", "$5p^2 + 4pq - 3q^2$"], "C", r"""
- $(2p + q)^2 = 4p^2 + 4pq + q^2$
- $(p - 2q)^2 = p^2 - 4pq + 4q^2$

**Add:** $4p^2 + p^2 + 4pq - 4pq + q^2 + 4q^2 = 5p^2 + 5q^2$

The $pq$ terms cancel.

Option $3p^2 + 3q^2$ writes $(2p)^2$ as $2p^2$ and $(2q)^2$ as $2q^2$; both should be $4p^2$ and $4q^2$. Option $5p^2 + 4pq - 3q^2$ treats $(p - 2q)^2$ as $p^2 - 4q^2$. Option $5p^2 + 8pq + 5q^2$ gives the middle term of $(p - 2q)^2$ a plus sign.
""")

# ======================= ALGEBRAIC FRACTIONS =======================
q("easy", r"Simplify $\frac{2x}{3} + \frac{x}{4}$.",
  r"$\frac{2x}{3} + \frac{x}{4}$",
  r"$\frac{11x}{12}$", [r"$\frac{3x}{7}$", r"$\frac{3x}{12}$", r"$\frac{11x}{7}$"], "A", r"""
The LCM of $3$ and $4$ is $12$:

$\frac{2x}{3} + \frac{x}{4} = \frac{8x}{12} + \frac{3x}{12} = \frac{11x}{12}$

Option $\frac{3x}{7}$ adds the tops and adds the bottoms, which is never allowed. Option $\frac{3x}{12}$ uses $12$ as the denominator without changing the tops to match.
""")

q("medium", r"Simplify $\frac{x + 3}{4} - \frac{x - 2}{6}$.",
  r"$\frac{x + 3}{4} - \frac{x - 2}{6}$",
  r"$\frac{x + 13}{12}$", [r"$\frac{x + 5}{12}$", r"$\frac{5x + 5}{12}$", r"$\frac{x + 13}{24}$"], "D", r"""
The LCM of $4$ and $6$ is $12$. Treat each top as if it were in a bracket:

$\frac{3(x + 3)}{12} - \frac{2(x - 2)}{12} = \frac{3x + 9 - 2x + 4}{12} = \frac{x + 13}{12}$

Note $-2(x - 2) = -2x + 4$.

Option $\frac{x + 5}{12}$ writes $-2 \times -2$ as $-4$. Option $\frac{5x + 5}{12}$ adds the second fraction instead of subtracting it.
""")

q("hard", r"Express $\frac{2}{x - 1} - \frac{1}{x + 2}$ as a single fraction.",
  r"$\frac{2}{x - 1} - \frac{1}{x + 2}$",
  r"$\frac{x + 5}{(x - 1)(x + 2)}$", [r"$\frac{x + 3}{(x - 1)(x + 2)}$", r"$\frac{1}{2x + 1}$", r"$\frac{3x + 3}{(x - 1)(x + 2)}$"], "B", r"""
The common denominator is $(x - 1)(x + 2)$:

$\frac{2(x + 2) - 1(x - 1)}{(x - 1)(x + 2)} = \frac{2x + 4 - x + 1}{(x - 1)(x + 2)} = \frac{x + 5}{(x - 1)(x + 2)}$

Option $\frac{x + 3}{(x - 1)(x + 2)}$ writes $-(x - 1)$ as $-x - 1$. Option $\frac{1}{2x + 1}$ subtracts the tops and adds the bottoms, which is never allowed. Option $\frac{3x + 3}{(x - 1)(x + 2)}$ adds the fractions instead of subtracting.
""")

q("hard", r"If $y = \frac{x + 1}{x - 1}$, express $\frac{y + 1}{y - 1}$ in terms of $x$.",
  lambda V: (lambda y: (y + 1) / (y - 1))((V["x"] + 1) / (V["x"] - 1)),
  "$x$", [r"$\frac{1}{x}$", r"$\frac{x + 1}{x - 1}$", r"$\frac{x + 2}{x - 2}$"], "C", r"""
Work out the top and the bottom separately, writing $1$ as $\frac{x - 1}{x - 1}$:

- $y + 1 = \frac{x + 1}{x - 1} + \frac{x - 1}{x - 1} = \frac{2x}{x - 1}$
- $y - 1 = \frac{x + 1}{x - 1} - \frac{x - 1}{x - 1} = \frac{2}{x - 1}$

**Divide:** $\frac{2x}{x - 1} \div \frac{2}{x - 1} = \frac{2x}{x - 1} \times \frac{x - 1}{2} = x$

**Check with a number:** $x = 3$ gives $y = \frac{4}{2} = 2$, and $\frac{2 + 1}{2 - 1} = 3$ ✓

Option $\frac{x + 1}{x - 1}$ is just $y$ again. Option $\frac{x + 2}{x - 2}$ adds $1$ to the top and takes $1$ from the bottom of $y$, which is not the same as working out $y + 1$ and $y - 1$.
""")

# ======================= FACTORISATION =======================
q("easy", "Factorise $6a^2b - 9ab^2$.",
  "$6a^2b - 9ab^2$",
  "$3ab(2a - 3b)$", ["$3ab(2a - 3)$", "$3a(2ab - 3b)$", "$3ab(2b - 3a)$"], "A", r"""
The HCF of $6a^2b$ and $9ab^2$ is $3ab$: the HCF of $6$ and $9$ is $3$, and both terms contain at least one $a$ and one $b$.

- $6a^2b \div 3ab = 2a$
- $9ab^2 \div 3ab = 3b$

So $6a^2b - 9ab^2 = 3ab(2a - 3b)$

**Check:** $3ab \times 2a - 3ab \times 3b = 6a^2b - 9ab^2$ ✓

Option $3ab(2a - 3)$ loses a $b$ when dividing $9ab^2$ by $3ab$. Option $3ab(2b - 3a)$ swaps the letters; expanding it gives $6ab^2 - 9a^2b$.
""")

q("medium", "Factorise $2xy - 6x + 5y - 15$.",
  "$2xy - 6x + 5y - 15$",
  "$(2x + 5)(y - 3)$", ["$(2x - 5)(y + 3)$", "$(2x + 5)(y + 3)$", "$(2x - 5)(y - 3)$"], "D", r"""
Group the terms in pairs and take out each pair's common factor:

$2xy - 6x + 5y - 15 = 2x(y - 3) + 5(y - 3)$

Both parts contain $(y - 3)$, so take it out:

$= (y - 3)(2x + 5)$

**Check:** $(2x + 5)(y - 3) = 2xy - 6x + 5y - 15$ ✓
""")

q("medium", "Factorise $ab - 4a - 3b + 12$.",
  "$ab - 4a - 3b + 12$",
  "$(a - 3)(b - 4)$", ["$(a + 3)(b - 4)$", "$(a - 3)(b + 4)$", "$(a - 4)(b - 3)$"], "B", r"""
Group in pairs:

$ab - 4a - 3b + 12 = a(b - 4) - 3(b - 4)$

Taking $-3$ out of $-3b + 12$ leaves $(b - 4)$, because $-3 \times -4 = +12$.

$= (b - 4)(a - 3)$

Option $(a + 3)(b - 4)$ takes out $+3$ instead of $-3$; expanding it gives $+3b$, not $-3b$. Option $(a - 4)(b - 3)$ expands to $ab - 3a - 4b + 12$, which has the wrong middle terms.
""")

q("hard", "Factorise $3pq - 2r - 6q + pr$.",
  "$3pq - 2r - 6q + pr$",
  "$(p - 2)(3q + r)$", ["$(p + 2)(3q - r)$", "$(p - 2)(3q - r)$", "$(3p - 2)(q + r)$"], "A", r"""
The terms are not in a helpful order, so rearrange them first: put the two terms with $q$ together and the two terms with $r$ together.

$3pq - 6q + pr - 2r = 3q(p - 2) + r(p - 2) = (p - 2)(3q + r)$

**Check:** $(p - 2)(3q + r) = 3pq + pr - 6q - 2r$ ✓, the same four terms.
""")

# ======================= SUBSTITUTION =======================
q("easy", "Find the value of $3a - 2b + c$ when $a = 4$, $b = -1$ and $c = -5$.",
  lambda V: (lambda a, b, c: 3 * a - 2 * b + c)(4, -1, -5),
  "$9$", ["$5$", "$19$", "$15$"], "C", r"""
$3a - 2b + c = 3(4) - 2(-1) + (-5) = 12 + 2 - 5 = 9$

Option $5$ writes $-2 \times -1$ as $-2$. Option $19$ uses $c = +5$. Option $15$ makes both mistakes.
""")

q("medium", r"Evaluate $\frac{x^2 - y}{2x + y}$ when $x = -3$ and $y = 4$.",
  lambda V: (lambda x, y: F(x * x - y, 2 * x + y))(-3, 4),
  r"$-\frac{5}{2}$", [r"$\frac{5}{2}$", r"$\frac{13}{2}$", r"$-\frac{13}{2}$"], "B", r"""
Work out the top and the bottom separately first:

- Top: $(-3)^2 - 4 = 9 - 4 = 5$
- Bottom: $2(-3) + 4 = -6 + 4 = -2$

$\frac{5}{-2} = -\frac{5}{2}$

Option $\frac{13}{2}$ takes $(-3)^2$ as $-9$; a negative number squared is positive. Option $\frac{5}{2}$ loses the minus sign of the bottom. Option $-\frac{13}{2}$ adds $y$ on the top instead of subtracting it.
""")

q("medium", "If $p = 2$, $q = -3$ and $r = 5$, find the value of $pq^2 - (p - r)^2$.",
  lambda V: (lambda p, q, r: p * q**2 - (p - r) ** 2)(2, -3, 5),
  "$9$", ["$27$", "$-27$", "$39$"], "D", r"""
- $pq^2 = 2 \times (-3)^2 = 2 \times 9 = 18$ (only $q$ is squared)
- $(p - r)^2 = (2 - 5)^2 = (-3)^2 = 9$

$18 - 9 = 9$

Option $27$ squares $pq$ instead of only $q$: $(2 \times -3)^2 = 36$. Option $-27$ takes $(-3)^2$ as $-9$. Option $39$ works out $(p - r)^2$ as $p^2 - r^2$.
""")

# ---------- checks + write ----------
fail = 0
for i, (sub, diff, stem, opts, letter, expl, target) in enumerate(Q, 1):
    if len(set(opts)) != len(opts):
        print(f"Q{i} duplicate options"); fail += 1
    names = set().union(*(letters(o) for o in opts), letters(target) if isinstance(target, str) else set())
    key = opts["ABCD".index(letter)]
    if not same(target, key, names):
        print(f"Q{i} keyed option {key} does not equal the target: {stem}"); fail += 1
    for o in opts:
        if o != key and same(target, o, names):
            print(f"Q{i} distractor {o} is also correct: {stem}"); fail += 1
if fail:
    sys.exit(1)

out = sys.argv[1]
with open(out, "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["subject","topic","subtopic","difficulty","question","option_a","option_b","option_c","option_d","option_e","correct","explanation","video_url","video_free"])
    for sub, diff, stem, opts, letter, expl, _ in Q:
        w.writerow([S, T, sub, diff, stem, *opts, "", letter, expl, "", "no"])

from collections import Counter
print(f"{len(Q)} questions written to {out}")
print("difficulty:", dict(Counter(x[1] for x in Q)))
print("answers:", dict(sorted(Counter(x[4] for x in Q).items())))
for x in Q:
    print(f"  {x[4]} {x[3]['ABCD'.index(x[4])]:<36} {x[2][:60]}")
