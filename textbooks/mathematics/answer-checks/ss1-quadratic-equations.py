"""SS1 Quadratic equations questions (New General Mathematics SS1, Chapter 10).

Original questions that follow the chapter: factorising quadratic expressions (by finding two terms
whose product is the first term times the last and whose sum is the middle term, then grouping),
solving by "if ab = 0 then a = 0 or b = 0", rearranging to "= 0" first, repeated roots, forming
an equation from its roots, finding an unknown coefficient from a given root, and graphs that cut,
touch or miss the x-axis. The quadratic formula is SS2 work and is not used.
None copy the book's examples or exercises, and none repeat the seed questions.

Checks (algebra_check.py and exact fractions):
- factorising: the keyed option equals the expression at random values; every other option differs;
- solving: the keyed roots are exactly the equation's roots (searched over many fractions);
- equations from roots or sketches: each option's roots, y-intercept and shape are worked out.
Usage: python3 ss1-quadratic-equations.py <out.csv>
"""
import csv, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from algebra_check import ev, same, letters

Q = []

def q(diff, stem, answer, distractors, letter, expl, check):
    opts = list(distractors)
    opts.insert("ABCD".index(letter), answer)
    Q.append((diff, stem, opts, letter, expl.strip(), check, answer))

def tex_num(r):
    r = F(r)
    if r.denominator == 1:
        return str(r.numerator)
    sign = "-" if r < 0 else ""
    return rf"{sign}\frac{{{abs(r.numerator)}}}{{{r.denominator}}}"

def roots_text(var, rs, twice=False):
    if twice:
        return f"${var} = {tex_num(rs[0])}$ (twice)"
    return " or ".join(f"${var} = {tex_num(r)}$" for r in rs)

CANDIDATES = sorted({F(p, d) for p in range(-80, 81) for d in range(1, 13)})

def roots_of(f):
    """All fraction roots of f found among CANDIDATES."""
    return {r for r in CANDIDATES if f(r) == 0}

def factor(expr):
    """Check: the keyed option equals expr at random values, and every other option differs."""
    names = letters(expr)
    return lambda opts, key: [same(expr, o, names) for o in opts] == [o == key for o in opts]

def roots(f, claims):
    """Check: claims maps each option's text to the roots it claims; only the key's are f's roots."""
    truth = roots_of(f)
    return lambda opts, key: [set(claims[o]) == truth for o in opts] == [o == key for o in opts]

def claims_of(var, lists, twice_first=False):
    return {roots_text(var, r, twice=(twice_first and i < 2)): r for i, r in enumerate(lists)}

def only(pred):
    """Check: pred(option) is True for the keyed option only."""
    return lambda opts, key: [bool(pred(o)) for o in opts] == [o == key for o in opts]

def fact(cond):
    """Check that does not depend on the options (a computed fact behind the answer)."""
    return lambda opts, key: cond()

def eq_roots(tex):
    """Roots of a displayed equation "... = 0" in x."""
    lhs = "$" + tex.strip("$").split("=")[0].strip() + "$"
    return roots_of(lambda x: ev(lhs, {"x": x}))

S, T, SUB = "Mathematics", "Algebra", "Quadratic equations"

# ======================= FACTORISING =======================
o = ["$(x + 3)(x + 4)$", "$(x + 2)(x + 6)$", "$(x - 3)(x - 4)$", "$(x + 1)(x + 12)$"]
q("easy", "Factorise $x^2 + 7x + 12$.", o[0], o[1:], "A", r"""
Find two numbers whose **product** is $+12$ and whose **sum** is $+7$:

- $1 \times 12$: sum $13$
- $2 \times 6$: sum $8$
- $3 \times 4$: sum $7$ ✓

So $x^2 + 7x + 12 = (x + 3)(x + 4)$

**Check:** $(x + 3)(x + 4) = x^2 + 4x + 3x + 12 = x^2 + 7x + 12$ ✓

Option $(x + 2)(x + 6)$ has the right product, but its middle term is $8x$, not $7x$.
""", factor("$x^2 + 7x + 12$"))

o2 = ["$(y - 4)(y - 5)$", "$(y + 4)(y + 5)$", "$(y - 2)(y - 10)$", "$(y - 4)(y + 5)$"]
q("easy", "Factorise $y^2 - 9y + 20$.", o2[0], o2[1:], "B", r"""
The product is $+20$ and the sum is $-9$. A positive product with a negative sum means **both numbers are negative**:

- $-2 \times -10$: sum $-12$
- $-4 \times -5$: sum $-9$ ✓

So $y^2 - 9y + 20 = (y - 4)(y - 5)$

Option $(y + 4)(y + 5)$ gives $+9y$, not $-9y$. Option $(y - 4)(y + 5)$ gives $-20$, not $+20$.
""", factor("$y^2 - 9y + 20$"))

o3 = ["$(p + 7)(p - 4)$", "$(p - 7)(p + 4)$", "$(p + 14)(p - 2)$", "$(p + 7)(p + 4)$"]
q("easy", "Factorise $p^2 + 3p - 28$.", o3[0], o3[1:], "C", r"""
The product is $-28$, so one number is positive and one is negative. The sum is $+3$, so the positive number is bigger:

- $14 \times -2$: sum $12$
- $7 \times -4$: sum $3$ ✓

So $p^2 + 3p - 28 = (p + 7)(p - 4)$

**Check:** $p^2 - 4p + 7p - 28 = p^2 + 3p - 28$ ✓

Option $(p - 7)(p + 4)$ has the signs the wrong way round; it gives $-3p$.
""", factor("$p^2 + 3p - 28$"))

o4 = ["$(2x - 3)(x + 4)$", "$(2x + 3)(x - 4)$", "$(2x + 4)(x - 3)$", "$(2x - 4)(x + 3)$"]
q("medium", "Factorise $2x^2 + 5x - 12$.", o4[0], o4[1:], "A", r"""
**Step 1:** multiply the first and last terms: $2x^2 \times (-12) = -24x^2$

**Step 2:** find two terms whose product is $-24x^2$ and whose sum is $+5x$: $8x$ and $-3x$.

**Step 3:** split the middle term and group:

$2x^2 + 8x - 3x - 12 = 2x(x + 4) - 3(x + 4) = (2x - 3)(x + 4)$

**Check:** $(2x - 3)(x + 4) = 2x^2 + 8x - 3x - 12 = 2x^2 + 5x - 12$ ✓

Option $(2x + 3)(x - 4)$ gives $-5x$. Option $(2x + 4)(x - 3)$ gives $-2x$.
""", factor("$2x^2 + 5x - 12$"))

o5 = ["$(3a - 1)(2a - 3)$", "$(3a - 3)(2a - 1)$", "$(6a - 1)(a - 3)$", "$(3a + 1)(2a + 3)$"]
q("medium", "Factorise $6a^2 - 11a + 3$.", o5[0], o5[1:], "B", r"""
**Step 1:** $6a^2 \times 3 = 18a^2$

**Step 2:** two terms with product $+18a^2$ and sum $-11a$ are both negative: $-9a$ and $-2a$.

**Step 3:** $6a^2 - 9a - 2a + 3 = 3a(2a - 3) - 1(2a - 3) = (3a - 1)(2a - 3)$

**Check:** $(3a - 1)(2a - 3) = 6a^2 - 9a - 2a + 3$ ✓

Option $(3a - 3)(2a - 1)$ gives $-9a$ in the middle. Option $(3a + 1)(2a + 3)$ gives $+11a$.
""", factor("$6a^2 - 11a + 3$"))

o6 = ["$(3m - 5)(3m + 5)$", "$(3m - 5)^2$", "$(9m - 5)(9m + 5)$", "$(3m - 25)(3m + 1)$"]
q("medium", "Factorise $9m^2 - 25$.", o6[0], o6[1:], "C", r"""
$9m^2 - 25$ is a **difference of two squares**: $9m^2 = (3m)^2$ and $25 = 5^2$.

$a^2 - b^2 = (a - b)(a + b)$, so

$9m^2 - 25 = (3m - 5)(3m + 5)$

**Check:** $(3m - 5)(3m + 5) = 9m^2 + 15m - 15m - 25 = 9m^2 - 25$ ✓

Option $(3m - 5)^2$ expands to $9m^2 - 30m + 25$. Option $(9m - 5)(9m + 5)$ gives $81m^2 - 25$.
""", factor("$9m^2 - 25$"))

o7 = ["$(a + 5b)(a - 3b)$", "$(a - 5b)(a + 3b)$", "$(a + 15b)(a - b)$", "$(a + 5b)(a + 3b)$"]
q("medium", "Factorise $a^2 + 2ab - 15b^2$.", o7[0], o7[1:], "D", r"""
Treat it like $a^2 + 2a - 15$, with $b$ attached to the second term in each bracket.

Two numbers with product $-15$ and sum $+2$: $5$ and $-3$.

$a^2 + 2ab - 15b^2 = (a + 5b)(a - 3b)$

**Check:** $a^2 - 3ab + 5ab - 15b^2 = a^2 + 2ab - 15b^2$ ✓

Option $(a - 5b)(a + 3b)$ gives $-2ab$. Option $(a + 5b)(a + 3b)$ gives $+15b^2$.
""", factor("$a^2 + 2ab - 15b^2$"))

o8 = ["$3(4x + 3)(x - 1)$", "$3(4x - 3)(x + 1)$", "$3(2x + 3)(2x - 1)$", "$(4x + 3)(x - 3)$"]
q("hard", "Factorise $12x^2 - 3x - 9$ completely.", o8[0], o8[1:], "A", r"""
**Take out the common factor first:** every term is divisible by $3$:

$12x^2 - 3x - 9 = 3(4x^2 - x - 3)$

**Factorise the bracket:** $4x^2 \times (-3) = -12x^2$. Two terms with product $-12x^2$ and sum $-x$: $-4x$ and $3x$.

$4x^2 - 4x + 3x - 3 = 4x(x - 1) + 3(x - 1) = (4x + 3)(x - 1)$

So $12x^2 - 3x - 9 = 3(4x + 3)(x - 1)$

Option $3(4x - 3)(x + 1)$ gives $+x$ inside the bracket instead of $-x$. Option $(4x + 3)(x - 3)$ forgets the common factor; it expands to $4x^2 - 9x - 9$.
""", factor("$12x^2 - 3x - 9$"))

# ======================= SOLVING =======================
r9 = [[F(5), F(-1, 2)], [F(-5), F(1, 2)], [F(5), F(-1)], [F(5), F(1, 2)]]
q("easy", "Solve $(x - 5)(2x + 1) = 0$.", roots_text("x", r9[0]), [roots_text("x", r) for r in r9[1:]], "D", r"""
If the product of two factors is $0$, then one of the factors must be $0$:

- $x - 5 = 0$, so $x = 5$
- $2x + 1 = 0$, so $2x = -1$ and $x = -\frac{1}{2}$

**Check:** $x = -\frac{1}{2}$ gives $(-5\frac{1}{2})(0) = 0$ ✓

Option $x = -5$ or $x = \frac{1}{2}$ has both signs wrong. Option $x = 5$ or $x = -1$ forgets to divide by $2$.
""", roots(lambda x: (x - 5) * (2 * x + 1), claims_of("x", r9)))

r10 = [[F(0), F(6)], [F(6)], [F(0), F(-6)], None]
opts10 = [roots_text("y", r10[0]), "$y = 6$ only", roots_text("y", r10[2]), r"$y = \sqrt{6}$ or $y = -\sqrt{6}$"]
q("easy", "Solve $y^2 - 6y = 0$.", opts10[0], opts10[1:], "A", r"""
Factorise by taking out the common factor $y$:

$y(y - 6) = 0$

So $y = 0$ or $y - 6 = 0$, giving $y = 0$ or $y = 6$.

Option "$y = 6$ only" divides both sides by $y$, which loses the root $y = 0$. Never divide by the unknown; factorise instead.
""", roots(lambda y: y * y - 6 * y, dict(zip(opts10, [r10[0], r10[1], r10[2], [6 ** 0.5, -(6 ** 0.5)]]))))

r11 = [[F(7), F(-7)], [F(7)], [F(0), F(49)], [F(49, 2)]]
q("easy", "Solve $x^2 = 49$.", roots_text("x", r11[0]), ["$x = 7$ only", roots_text("x", r11[2]), r"$x = \frac{49}{2}$"], "B", r"""
Rearrange to "$= 0$" and factorise (difference of two squares):

$x^2 - 49 = 0$

$(x - 7)(x + 7) = 0$

So $x = 7$ or $x = -7$.

**Check:** $(-7)^2 = 49$ ✓

Option "$x = 7$ only" forgets the negative root. Option $\frac{49}{2}$ divides by $2$ instead of taking the square root.
""", roots(lambda x: x * x - 49, {roots_text("x", r11[0]): r11[0], "$x = 7$ only": r11[1], roots_text("x", r11[2]): r11[2], r"$x = \frac{49}{2}$": r11[3]}))

q("easy", "If $x = 2$ is a root of $x^2 + kx - 10 = 0$, find $k$.",
  "$3$", ["$-3$", "$7$", "$2$"], "D", r"""
A root makes the equation true. Substitute $x = 2$:

$2^2 + 2k - 10 = 0$

$4 + 2k - 10 = 0$

$2k - 6 = 0$, so $k = 3$

**Check:** $x^2 + 3x - 10 = (x + 5)(x - 2)$, which has the root $x = 2$ ✓

Option $-3$ gets the sign wrong when moving $-6$ across.
""", lambda opts, key: [f"${k}$" for k in range(-20, 21) if 4 + 2 * k - 10 == 0] == [key])

q("easy", "Which of these is a quadratic equation?",
  "$3x^2 - x = 4$", ["$3x - 4 = 0$", "$x^3 - x^2 = 0$", r"$\frac{2}{x} = 5$"], "C", r"""
A quadratic equation has an unknown raised to the power $2$, and no higher power.

$3x^2 - x = 4$ has $x^2$ as its highest power ✓

$3x - 4 = 0$ is linear (power $1$). $x^3 - x^2 = 0$ has a power of $3$. $\frac{2}{x} = 5$ has $x$ in the denominator.
""", fact(lambda: True))  # checked by hand: definition question

r12 = [[F(4), F(-5)], [F(-4), F(5)], [F(4), F(5)], [F(-4), F(-5)]]
q("medium", "Solve $x^2 + x - 20 = 0$.", roots_text("x", r12[0]), [roots_text("x", r) for r in r12[1:]], "A", r"""
Factorise: two numbers with product $-20$ and sum $+1$ are $5$ and $-4$.

$(x + 5)(x - 4) = 0$

So $x = -5$ or $x = 4$.

**Check:** $4^2 + 4 - 20 = 0$ ✓ and $(-5)^2 - 5 - 20 = 0$ ✓

Option $x = -4$ or $x = 5$ uses the numbers from the brackets without changing their signs. From $x + 5 = 0$, $x = -5$.
""", roots(lambda x: x * x + x - 20, claims_of("x", r12)))

r13 = [[F(4), F(-2, 3)], [F(-4), F(2, 3)], [F(4), F(-3, 2)], [F(4), F(-2)]]
q("medium", "Solve $3x^2 - 10x - 8 = 0$.", roots_text("x", r13[0]), [roots_text("x", r) for r in r13[1:]], "B", r"""
**Factorise:** $3x^2 \times (-8) = -24x^2$. Two terms with product $-24x^2$ and sum $-10x$: $-12x$ and $2x$.

$3x^2 - 12x + 2x - 8 = 3x(x - 4) + 2(x - 4) = (3x + 2)(x - 4)$

**Solve:** $(3x + 2)(x - 4) = 0$

- $3x + 2 = 0$, so $x = -\frac{2}{3}$
- $x - 4 = 0$, so $x = 4$

Option $x = 4$ or $x = -\frac{3}{2}$ turns the fraction upside down. Option $x = 4$ or $x = -2$ forgets to divide by $3$.
""", roots(lambda x: 3 * x * x - 10 * x - 8, claims_of("x", r13)))

r14 = [[F(3, 2), F(-1, 2)], [F(-3, 2), F(1, 2)], [F(3), F(-1)], [F(3, 4), F(-1, 4)]]
q("medium", "Solve $4x^2 = 4x + 3$.", roots_text("x", r14[0]), [roots_text("x", r) for r in r14[1:]], "C", r"""
**Rearrange** so that one side is $0$:

$4x^2 - 4x - 3 = 0$

**Factorise:** $4x^2 \times (-3) = -12x^2$. Two terms with product $-12x^2$ and sum $-4x$: $-6x$ and $2x$.

$4x^2 - 6x + 2x - 3 = 2x(2x - 3) + 1(2x - 3) = (2x + 1)(2x - 3)$

So $x = -\frac{1}{2}$ or $x = \frac{3}{2}$.

**Check:** $4 \times \frac{9}{4} = 9$ and $4 \times \frac{3}{2} + 3 = 9$ ✓

Option $x = 3$ or $x = -1$ forgets to divide by $2$.
""", roots(lambda x: 4 * x * x - 4 * x - 3, claims_of("x", r14)))

r15 = [[F(5)], [F(-5)], [F(5), F(-5)], [F(0), F(10)]]
opts15 = [roots_text("x", r15[0], twice=True), roots_text("x", r15[1], twice=True), roots_text("x", r15[2]), roots_text("x", r15[3])]
q("medium", "Solve $x^2 - 10x + 25 = 0$.", opts15[0], opts15[1:], "D", r"""
$x^2 - 10x + 25$ is a perfect square: two numbers with product $25$ and sum $-10$ are $-5$ and $-5$.

$(x - 5)(x - 5) = 0$, that is $(x - 5)^2 = 0$

Both factors give $x = 5$, so the equation has a **repeated root**: $x = 5$ (twice).

On a graph, the curve $y = x^2 - 10x + 25$ just touches the $x$-axis at $x = 5$.

Option $x = 5$ or $x = -5$ would come from $x^2 - 25 = 0$, not this equation.
""", roots(lambda x: x * x - 10 * x + 25, dict(zip(opts15, r15))))

e16 = ["$x^2 + 2x - 15 = 0$", "$x^2 - 2x - 15 = 0$", "$x^2 - 8x + 15 = 0$", "$x^2 + 8x + 15 = 0$"]
q("medium", "Find the quadratic equation whose roots are $3$ and $-5$.", e16[0], e16[1:], "A", r"""
If $3$ is a root, $(x - 3)$ is a factor. If $-5$ is a root, $\big(x - (-5)\big) = (x + 5)$ is a factor.

$(x - 3)(x + 5) = 0$

$x^2 + 5x - 3x - 15 = 0$

$x^2 + 2x - 15 = 0$

Option $x^2 - 2x - 15 = 0$ comes from $(x + 3)(x - 5)$, which has roots $-3$ and $5$. A root $a$ gives the factor $(x - a)$, with the sign changed.
""", only(lambda e: eq_roots(e) == {F(3), F(-5)}))

opts22 = ["It touches the $x$-axis at $x = 3$ only", "It cuts the $x$-axis at $x = 3$ and $x = -3$",
          "It does not meet the $x$-axis", "It cuts the $x$-axis at $x = 9$"]
claims22 = [{F(3)}, {F(3), F(-3)}, set(), {F(9)}]
q("medium", "Which describes how the graph of $y = x^2 - 6x + 9$ meets the $x$-axis?",
  opts22[0], opts22[1:], "B", r"""
The graph meets the $x$-axis where $y = 0$:

$x^2 - 6x + 9 = 0$

$(x - 3)^2 = 0$, so $x = 3$ (twice)

A repeated root means the curve does not cross the axis; it just **touches** it at one point. The roots are called **coincident**.

Option "$x = 3$ and $x = -3$" would be the roots of $x^2 - 9 = 0$. Option "$x = 9$" uses the constant term, which is where the curve meets the $y$-axis $(0, 9)$.
""", lambda opts, key: roots_of(lambda x: x * x - 6 * x + 9) == {F(3)} and [dict(zip(opts22, claims22))[o] == {F(3)} for o in opts] == [o == key for o in opts])

e23 = ["$x^2 + 4 = 0$", "$x^2 - 4 = 0$", "$x^2 - 4x = 0$", "$x^2 - 4x + 4 = 0$"]
def lowest(tex):
    lhs = "$" + tex.strip("$").split("=")[0].strip() + "$"
    return min(ev(lhs, {"x": F(k, 10)}) for k in range(-100, 101))
q("medium", "Which equation has no real roots, so that the graph of its left-hand side does not meet the $x$-axis?",
  e23[0], e23[1:], "C", r"""
$x^2$ is never negative, so $x^2 + 4$ is always at least $4$. It can never equal $0$, so $x^2 + 4 = 0$ has no real roots. Its graph is a U-shape whose lowest point is $(0, 4)$, above the $x$-axis.

The others do have roots:

- $x^2 - 4 = 0$: $x = 2$ or $x = -2$
- $x^2 - 4x = 0$: $x = 0$ or $x = 4$
- $x^2 - 4x + 4 = 0$: $x = 2$ (twice); its graph touches the axis
""", only(lambda e: lowest(e) > 0))

# ======================= HARD =======================
r17 = ["$3x^2 + 4x - 4 = 0$", "$3x^2 - 4x - 4 = 0$", "$3x^2 + 4x + 4 = 0$", "$3x^2 - 8x + 4 = 0$"]
q("hard", r"Find the quadratic equation whose roots are $\frac{2}{3}$ and $-2$.", r17[0], r17[1:], "B", r"""
The factors are $\left(x - \frac{2}{3}\right)$ and $(x + 2)$.

To avoid fractions, multiply the first factor by $3$: $x = \frac{2}{3}$ gives $3x = 2$, so $3x - 2 = 0$.

$(3x - 2)(x + 2) = 0$

$3x^2 + 6x - 2x - 4 = 0$

$3x^2 + 4x - 4 = 0$

**Check:** $x = \frac{2}{3}$: $3 \times \frac{4}{9} + \frac{8}{3} - 4 = \frac{4}{3} + \frac{8}{3} - 4 = 0$ ✓

Option $3x^2 - 4x - 4 = 0$ comes from $(3x + 2)(x - 2)$, which has roots $-\frac{2}{3}$ and $2$.
""", only(lambda e: eq_roots(e) == {F(2, 3), F(-2)}))

def other19():
    k = next(k for k in range(-20, 21) if 2 * 9 + 3 * k - 6 == 0)
    return k, roots_of(lambda x: 2 * x * x + k * x - 6) - {F(3)}
q("hard", "If $3$ is a root of $2x^2 + kx - 6 = 0$, find the other root.",
  "$-1$", ["$-4$", "$1$", "$-3$"], "C", r"""
**Find $k$:** substitute $x = 3$:

$2(9) + 3k - 6 = 0$

$12 + 3k = 0$, so $k = -4$

**Solve** $2x^2 - 4x - 6 = 0$. Take out the common factor $2$:

$2(x^2 - 2x - 3) = 0$

$2(x - 3)(x + 1) = 0$

So $x = 3$ or $x = -1$. The other root is $-1$.

Option $-4$ is the value of $k$, not the other root.
""", lambda opts, key: other19()[0] == -4 and {f"${r}$" for r in other19()[1]} == {key})

n20 = next(n for n in range(1, 100) if n * (n + 1) == 132)
q("hard", "The product of two consecutive positive whole numbers is $132$. What is the larger number?",
  f"${n20 + 1}$", [f"${n20}$", "$13$", "$66$"], "D", r"""
Let the numbers be $n$ and $n + 1$:

$n(n + 1) = 132$

$n^2 + n - 132 = 0$

Two numbers with product $-132$ and sum $+1$: $12$ and $-11$.

$(n + 12)(n - 11) = 0$, so $n = 11$ or $n = -12$

The numbers are positive, so $n = 11$ and the numbers are $11$ and $12$. The larger is $12$.

**Check:** $11 \times 12 = 132$ ✓

Option $11$ is the smaller number. Option $66$ is half of $132$.
""", lambda opts, key: key == f"${n20 + 1}$" and n20 * (n20 + 1) == 132)

w21 = next(w for w in range(1, 100) if w * (w + 3) == 40)
q("hard", "A rectangle is $3$ cm longer than it is wide, and its area is $40$ cm². How wide is it?",
  f"${w21}$ cm", ["$8$ cm", "$10$ cm", "$4$ cm"], "A", r"""
Let the width be $w$ cm. Then the length is $(w + 3)$ cm.

Area: $w(w + 3) = 40$

$w^2 + 3w - 40 = 0$

$(w + 8)(w - 5) = 0$, so $w = 5$ or $w = -8$

A width cannot be negative, so $w = 5$ cm. (The length is $8$ cm.)

**Check:** $5 \times 8 = 40$ ✓

Option $8$ cm is the length, not the width.
""", lambda opts, key: key == f"${w21}$ cm" and w21 * (w21 + 3) == 40)

e24 = ["$y = 2x^2 - 4x - 6$", "$y = x^2 - 2x - 3$", "$y = 2x^2 + 4x - 6$", "$y = -2x^2 + 4x + 6$"]
def fits24(e):
    rhs = "$" + e.strip("$").split("=")[1].strip() + "$"
    f = lambda x: ev(rhs, {"x": F(x)})
    u_shaped = f(10) > f(1) and f(-10) > f(1)
    return roots_of(f) == {F(-1), F(3)} and f(0) == -6 and u_shaped
q("hard", "A U-shaped curve cuts the $x$-axis at $x = -1$ and $x = 3$, and cuts the $y$-axis at $y = -6$. What is its equation?",
  e24[0], e24[1:], "B", r"""
The roots $-1$ and $3$ give the factors $(x + 1)$ and $(x - 3)$:

$(x + 1)(x - 3) = x^2 - 2x - 3$

This curve cuts the $y$-axis at $-3$ (put $x = 0$), but we need $-6$. Multiply by $2$:

$y = 2(x^2 - 2x - 3) = 2x^2 - 4x - 6$

It still has roots $-1$ and $3$, it cuts the $y$-axis at $-6$, and the coefficient of $x^2$ is positive, so it is U-shaped ✓

Option $y = x^2 - 2x - 3$ has the right roots but cuts the $y$-axis at $-3$. Option $y = -2x^2 + 4x + 6$ is ∩-shaped.
""", only(fits24))

r25 = [[F(7), F(-3)], [F(21), F(25)], [F(7), F(3)], [F(-7), F(3)]]
q("hard", "Solve $x(x - 4) = 21$.", roots_text("x", r25[0]), [roots_text("x", r) for r in r25[1:]], "D", r"""
The rule "one of the factors must be $0$" only works when the product is **$0$**. Here the product is $21$, so first expand and rearrange:

$x^2 - 4x = 21$

$x^2 - 4x - 21 = 0$

$(x - 7)(x + 3) = 0$, so $x = 7$ or $x = -3$

**Check:** $7 \times 3 = 21$ ✓ and $-3 \times -7 = 21$ ✓

Option $x = 21$ or $x = 25$ sets each factor equal to $21$. That doesn't work: $x = 21$ gives $21 \times 17$, not $21$.
""", roots(lambda x: x * (x - 4) - 21, claims_of("x", r25)))

# ---------- checks + write ----------
fail = 0
for i, (diff, stem, opts, letter, expl, check, key) in enumerate(Q, 1):
    if not check(opts, key):
        print(f"Q{i} FAILED check: {stem}"); fail += 1
    if len(set(opts)) != len(opts):
        print(f"Q{i} duplicate options"); fail += 1
    if opts["ABCD".index(letter)] != key:
        print(f"Q{i} keyed option mismatch"); fail += 1
if fail:
    sys.exit(1)

out = sys.argv[1]
with open(out, "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["subject","topic","subtopic","difficulty","question","option_a","option_b","option_c","option_d","option_e","correct","explanation","video_url","video_free"])
    for diff, stem, opts, letter, expl, *_ in Q:
        w.writerow([S, T, SUB, diff, stem, *opts, "", letter, expl, "", "no"])

from collections import Counter
print(f"{len(Q)} questions written to {out}")
print("difficulty:", dict(Counter(x[0] for x in Q)))
print("answers:", dict(sorted(Counter(x[3] for x in Q).items())))
for x in Q:
    print(f"  {x[3]} {x[6]:<40} {x[1][:50]}")
