"""SS1 Simultaneous equations questions (WAEC and JAMB syllabuses).

New General Mathematics SS1 has no chapter on this topic, so the scope comes from the syllabuses:
two linear equations by elimination, substitution and graphs, and word problems (WAEC); one linear
and one quadratic equation (JAMB).
All questions are original, and none repeat the two seed questions.

Checks: see mcq.py. Every pair of equations is solved exactly by `solve`.
Usage: python3 ss1-simultaneous-equations.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from mcq import Pair, Paper

paper = Paper("Mathematics", "Algebra")
def q(diff, *rest, **kw): paper.q(diff, "Simultaneous equations", *rest, **kw)

def solve(e1, e2):
    """Solve ax + by = c, given as (a, b, c), for both equations."""
    (a, b, c), (d, e, f) = [tuple(map(F, t)) for t in (e1, e2)]
    det = a * e - b * d
    assert det, "no single solution"
    return Pair(((c * e - b * f) / det, (a * f - c * d) / det))

def swap(p): return Pair((p[1], p[0]))
def on(eq, x):
    """The point on one equation with this x, so it fits that equation only."""
    return Pair((F(x), (F(eq[2]) - F(eq[0]) * x) / F(eq[1])))

# ======================= EASY =======================
e = (3, 1, 14), (1, 1, 6)
s = solve(*e)
q("easy", "Solve the simultaneous equations $3x + y = 14$ and $x + y = 6$.",
  "$x = 4, y = 2$", ["$x = 2, y = 4$", "$x = 5, y = 1$", "$x = 4, y = 10$"], "A", r"""
**Elimination:** both equations have $+y$, so subtract the second from the first.

$(3x + y) - (x + y) = 14 - 6$

$2x = 8$, so $x = 4$

Put $x = 4$ into $x + y = 6$: $y = 2$

**Check:** $3 \times 4 + 2 = 14$ ✓

Option $x = 2, y = 4$ has the two values the wrong way round. Option $x = 5, y = 1$ adds the right-hand sides to get $4x = 20$, but adding does not remove $y$. Option $x = 4, y = 10$ works out $6 + 4$ instead of $6 - 4$.
""", s, [swap(s), Pair((F(20, 4), 6 - F(20, 4))), Pair((s[0], 6 + s[0]))])

s = solve((2, -1, 0), (1, 1, 12))
q("easy", "Solve the simultaneous equations $y = 2x$ and $x + y = 12$.",
  "$x = 4, y = 8$", ["$x = 8, y = 4$", "$x = 6, y = 12$", "$x = 12, y = 24$"], "B", r"""
**Substitution:** put $2x$ in place of $y$ in the second equation.

$x + 2x = 12$

$3x = 12$, so $x = 4$ and $y = 2 \times 4 = 8$

**Check:** $4 + 8 = 12$ ✓

Option $x = 8, y = 4$ has the values the wrong way round. Option $x = 6, y = 12$ solves $2x = 12$ and loses the first $x$. Option $x = 12, y = 24$ takes $x$ as $12$, but $12$ is the sum of $x$ and $y$.
""", s, [swap(s), Pair((F(12, 2), F(12))), Pair((F(12), F(24)))])

a3, d3 = "Add the two equations", ["Subtract the second equation from the first", "Multiply the first equation by 3 and the second by 5, then subtract", "Divide both equations by 2"]
q("easy", "Which step removes $y$ from the equations $5x + 2y = 16$ and $3x - 2y = 8$?",
  a3, d3, "C", r"""
The $y$ terms are $+2y$ and $-2y$. They have the same size and **opposite** signs, so adding removes them:

$(5x + 2y) + (3x - 2y) = 16 + 8$

$8x = 24$, so $x = 3$

Option "Subtract the second equation from the first" gives $2x + 4y = 8$, because $2y - (-2y) = 4y$. Option "Multiply the first equation by 3 and the second by 5, then subtract" removes $x$, not $y$. Option "Divide both equations by 2" does not remove either letter.
""", a3, d3, hand=True)

e = (2, -1, 5), (1, 3, 13)
s = solve(*e)
q("easy", "Which values of $x$ and $y$ satisfy **both** $2x - y = 5$ and $x + 3y = 13$?",
  "$x = 4, y = 3$", ["$x = 5, y = 5$", "$x = 1, y = 4$", "$x = 3, y = 4$"], "D", r"""
Test each pair in **both** equations. For $x = 4$ and $y = 3$:

- $2 \times 4 - 3 = 5$ ✓
- $4 + 3 \times 3 = 13$ ✓

Option $x = 5, y = 5$ fits the first equation, but $5 + 15 = 20$, not $13$. Option $x = 1, y = 4$ fits the second equation, but $2 - 4 = -2$, not $5$. Option $x = 3, y = 4$ has the values the wrong way round: $6 - 4 = 2$, not $5$.
""", s, [on(e[0], 5), on(e[1], 1), swap(s)])

s = solve((1, 1, 45), (1, -1, 13))
q("easy", "The sum of two numbers is $45$ and their difference is $13$. Find the larger number.",
  "$29$", ["$16$", "$32$", "$58$"], "A", r"""
Let the numbers be $x$ and $y$, with $x$ larger:

$x + y = 45$ and $x - y = 13$

Add the equations: $2x = 58$, so $x = 29$

**Check:** the other number is $45 - 29 = 16$, and $29 - 16 = 13$ ✓

Option $16$ is the smaller number. Option $32$ is $45 - 13$, which is twice the smaller number. Option $58$ is $2x$; it still has to be divided by $2$.
""", s[0], [s[1], 45 - 13, 45 + 13])

s = solve((1, -1, 4), (1, 1, 2))
pt = lambda a, b: f"$({a}, {b})$"
q("easy", "The graphs of $y = x - 4$ and $y = 2 - x$ are drawn on the same axes. At which point do they cross?",
  "$(3, -1)$", ["$(-1, 3)$", "$(3, 1)$", "$(4, 2)$"], "B", r"""
Where the lines cross, both equations have the same $y$:

$x - 4 = 2 - x$

$2x = 6$, so $x = 3$

$y = 3 - 4 = -1$

The lines cross at $(3, -1)$. This point is the solution of the two equations.

Option $(-1, 3)$ gives $y$ first; the $x$-value always comes first. Option $(3, 1)$ loses the minus sign of $3 - 4$. Option $(4, 2)$ just copies the numbers $4$ and $2$ from the equations.
""", pt(*s), [pt(s[1], s[0]), pt(s[0], -s[1]), pt(4, 2)])

s = solve((1, 1, 9), (1, -1, 3))
q("easy", "If $x + y = 9$ and $x - y = 3$, find the value of $xy$.",
  "$18$", ["$27$", "$12$", "$6$"], "C", r"""
Add the equations: $2x = 12$, so $x = 6$

Then $y = 9 - 6 = 3$

$xy = 6 \times 3 = 18$

Option $27$ multiplies the two right-hand sides, $9 \times 3$; that gives $x^2 - y^2$, not $xy$. Option $12$ adds the right-hand sides, which gives $2x$. Option $6$ is the value of $x$ only.
""", s[0] * s[1], [9 * 3, 9 + 3, s[0]])

s = solve((3, 2, 1900), (1, 2, 1500))
q("easy", "3 pens and 2 notebooks cost ₦1,900. 1 pen and 2 notebooks cost ₦1,500. Find the cost of one pen.",
  "₦200", ["₦650", "₦400", "₦380"], "D", r"""
Let a pen cost $p$ naira and a notebook $n$ naira:

$3p + 2n = 1\,900$

$p + 2n = 1\,500$

Subtract: $2p = 400$, so $p = 200$

A pen costs ₦200.

**Check:** $2n = 1\,300$, and $3 \times 200 + 1\,300 = 1\,900$ ✓

Option ₦650 is the cost of a notebook. Option ₦400 is the cost of **two** pens. Option ₦380 shares ₦1,900 equally among the $5$ items, but pens and notebooks do not cost the same.
""", s[0], [s[1], 1900 - 1500, F(1900, 5)])

# ======================= MEDIUM =======================
e = (3, 2, 16), (5, -3, -5)
s = solve(*e)
q("medium", "Solve the simultaneous equations $3x + 2y = 16$ and $5x - 3y = -5$.",
  "$x = 2, y = 5$", ["$x = 5, y = 2$", "$x = 2, y = 11$", "$x = 4, y = 2$"], "A", r"""
Make the $y$ terms the same size:

- first equation $\times 3$: $9x + 6y = 48$
- second equation $\times 2$: $10x - 6y = -10$

Add: $19x = 38$, so $x = 2$

Put $x = 2$ into $3x + 2y = 16$: $2y = 10$, so $y = 5$

**Check:** $5 \times 2 - 3 \times 5 = -5$ ✓

Option $x = 5, y = 2$ has the values the wrong way round. Option $x = 2, y = 11$ adds $6$ to $16$ instead of subtracting it. Option $x = 4, y = 2$ fits only the first equation.
""", s, [swap(s), Pair((s[0], (16 + 3 * s[0]) / 2)), on(e[0], 4)])

e = (3, 4, 1), (5, -2, 19)
s = solve(*e)
q("medium", "Solve the simultaneous equations $3x + 4y = 1$ and $5x - 2y = 19$.",
  "$x = 3, y = -2$", ["$x = -2, y = 3$", "$x = 3, y = 2$", "$x = -1, y = 1$"], "B", r"""
Make the $y$ terms the same size. Multiply the second equation by $2$:

$10x - 4y = 38$

Add the first equation, $3x + 4y = 1$:

$13x = 39$, so $x = 3$

Put $x = 3$ into $3x + 4y = 1$: $4y = 1 - 9 = -8$, so $y = -2$

**Check:** $5 \times 3 - 2 \times (-2) = 15 + 4 = 19$ ✓

Option $x = -2, y = 3$ has the values the wrong way round. Option $x = 3, y = 2$ loses the minus sign. Option $x = -1, y = 1$ fits only the first equation.
""", s, [swap(s), Pair((s[0], -s[1])), on(e[0], -1)])

e = (F(1, 4), F(1, 3), 5), (1, F(-1, 3), 5)
s = solve(*e)
q("medium", r"Solve the simultaneous equations $\frac{x}{4} + \frac{y}{3} = 5$ and $x - \frac{y}{3} = 5$.",
  "$x = 8, y = 9$", ["$x = 9, y = 8$", "$x = 4, y = 12$", "$x = 7, y = 6$"], "C", r"""
Clear the fractions first. Multiply **every** term:

- first equation $\times 12$: $3x + 4y = 60$
- second equation $\times 3$: $3x - y = 15$

Subtract the second from the first:

$5y = 45$, so $y = 9$

$3x = 15 + 9 = 24$, so $x = 8$

**Check:** $\frac{8}{4} + \frac{9}{3} = 2 + 3 = 5$ ✓

Option $x = 9, y = 8$ has the values the wrong way round. Option $x = 4, y = 12$ fits only the first equation. Option $x = 7, y = 6$ fits only the second.
""", s, [swap(s), on(e[0], 4), on(e[1], 7)])

e = (3, 2, 22), (4, -1, 22)
s = solve(*e)
q("medium", "Solve $3x + 2y = 4x - y = 22$.",
  "$x = 6, y = 2$", ["$x = 2, y = 6$", "$x = 2, y = 8$", "$x = 8, y = 10$"], "D", r"""
This is a short way to write **two** equations:

$3x + 2y = 22$ and $4x - y = 22$

Multiply the second by $2$: $8x - 2y = 44$

Add this to the first: $11x = 66$, so $x = 6$

Put $x = 6$ into $4x - y = 22$: $y = 24 - 22 = 2$

**Check:** $3 \times 6 + 2 \times 2 = 22$ ✓

Option $x = 2, y = 6$ has the values the wrong way round. Option $x = 2, y = 8$ fits only $3x + 2y = 22$. Option $x = 8, y = 10$ fits only $4x - y = 22$.
""", s, [swap(s), on(e[0], 2), on(e[1], 8)])

s = solve((1, 1, 120), (500, 200, 39000))
q("medium", "120 people went to a school play. Adults paid ₦500 each and children paid ₦200 each. The total collected was ₦39,000. How many children went to the play?",
  "$70$", ["$50$", "$195$", "$60$"], "A", r"""
Let there be $a$ adults and $c$ children:

$a + c = 120$ … (1)

$500a + 200c = 39\,000$ … (2)

(1) $\times 200$: $200a + 200c = 24\,000$

Subtract from (2): $300a = 15\,000$, so $a = 50$

Then $c = 120 - 50 = 70$

**Check:** $50 \times 500 + 70 \times 200 = 25\,000 + 14\,000 = 39\,000$ ✓

Option $50$ is the number of adults. Option $195$ divides ₦39,000 by ₦200, as if only children went. Option $60$ takes half of the people as children.
""", s[1], [s[0], F(39000, 200), F(120, 2)])

two = [10 * a + b for a in range(1, 10) for b in range(1, 10) if a + b == 12 and 10 * b + a == 10 * a + b + 18]
assert len(two) == 1
q("medium", "The digits of a two-digit number add up to $12$. When the digits are reversed, the new number is $18$ more than the old one. Find the original number.",
  "$57$", ["$75$", "$48$", "$35$"], "B", r"""
Let the tens digit be $a$ and the units digit $b$. The number is $10a + b$.

$a + b = 12$ … (1)

$(10b + a) - (10a + b) = 18$, so $9b - 9a = 18$ and $b - a = 2$ … (2)

Add (1) and (2): $2b = 14$, so $b = 7$ and $a = 5$

The number is $57$.

**Check:** $75 - 57 = 18$ ✓

Option $75$ is the **new** number, after reversing. The digits of option $48$ add up to $12$, but $84 - 48 = 36$. For option $35$, $53 - 35 = 18$, but its digits add up to $8$.
""", two[0], [int(str(two[0])[::-1]), 48, 35])

a15, b15 = F(5 + 1, 2), F(10 - 6)
assert a15 * 2 + (-1) == 5 and 3 * 2 - b15 * (-1) == 10
q("medium", "$x = 2$, $y = -1$ is the solution of the equations $ax + y = 5$ and $3x - by = 10$. Find the value of $a + b$.",
  "$7$", ["$3$", "$6$", "$-1$"], "C", r"""
Put $x = 2$ and $y = -1$ into each equation:

- $2a - 1 = 5$, so $2a = 6$ and $a = 3$
- $6 - b(-1) = 10$, so $6 + b = 10$ and $b = 4$

$a + b = 3 + 4 = 7$

Option $3$ is the value of $a$ only. Option $6$ uses $2a + 1 = 5$, which gives $a = 2$. Option $-1$ uses $6 - b = 10$, which gives $b = -4$.
""", a15 + b15, [a15, F(5 - 1, 2) + b15, a15 + (6 - 10)])

e = (3, 1, 14), (1, 2, 8)
s = solve(*e)
q("medium", "In a rectangle, one pair of opposite sides is $(3x + y)$ cm and $14$ cm. The other pair is $(x + 2y)$ cm and $8$ cm. Find $x$ and $y$.",
  "$x = 4, y = 2$", ["$x = 2, y = 4$", "$x = 3, y = 5$", "$x = 2, y = 3$"], "D", r"""
Opposite sides of a rectangle are equal:

$3x + y = 14$ … (1)

$x + 2y = 8$ … (2)

From (1), $y = 14 - 3x$. Substitute into (2):

$x + 2(14 - 3x) = 8$

$28 - 5x = 8$, so $5x = 20$ and $x = 4$

$y = 14 - 12 = 2$

**Check:** $4 + 2 \times 2 = 8$ ✓

Option $x = 2, y = 4$ has the values the wrong way round. Option $x = 3, y = 5$ fits only $3x + y = 14$. Option $x = 2, y = 3$ fits only $x + 2y = 8$.
""", s, [swap(s), on(e[0], 3), on(e[1], 2)])

s = solve((1, 1, F(24, 2)), (1, -1, F(24, 3)))
q("medium", "A boat travels 24 km down a river, with the current, in 2 hours. It takes 3 hours to come back against the current. The speed of the boat in still water and the speed of the current do not change. Find the speed of the current.",
  "$2$ km/h", ["$10$ km/h", "$4$ km/h", "$8$ km/h"], "A", r"""
Let the boat's speed in still water be $b$ km/h and the current's speed $c$ km/h.

- With the current: $b + c = 24 \div 2 = 12$
- Against the current: $b - c = 24 \div 3 = 8$

Subtract: $2c = 4$, so $c = 2$ km/h

Option $10$ km/h is the speed of the boat in still water. Option $4$ km/h is $2c$; it still has to be divided by $2$. Option $8$ km/h is the boat's speed against the current.
""", s[1], [s[0], 12 - 8, F(24, 3)])

def show(e1, e2):
    f = lambda a, b, c: f"${'' if a == 1 else a}x {'+' if b > 0 else '-'} {'' if abs(b) == 1 else abs(b)}y = {c}$"
    return f(*e1) + " and " + f(*e2)
def kind(e1, e2):
    (a, b, c), (d, e, f) = e1, e2
    return "one" if a * e - b * d else "many" if a * f == c * d and b * f == c * e else "none"
sets = [((2, 1, 5), (4, 2, 10)), ((2, 1, 5), (4, 2, 7)), ((2, 1, 5), (1, 2, 7)), ((2, -1, 5), (4, 2, 7))]
assert [kind(*p) for p in sets] == ["many", "none", "one", "one"]
q("medium", "Which pair of simultaneous equations has **no** solution?",
  "$2x + y = 5$ and $4x + 2y = 7$", ["$2x + y = 5$ and $4x + 2y = 10$", "$2x + y = 5$ and $x + 2y = 7$", "$2x - y = 5$ and $4x + 2y = 7$"], "B", r"""
Multiply $2x + y = 5$ by $2$: $4x + 2y = 10$

But the second equation says $4x + 2y = 7$. The same expression cannot be both $10$ and $7$, so there is no solution. On a graph, these are two **parallel** lines.

Option "$2x + y = 5$ and $4x + 2y = 10$" is the same line written twice, so it has an unlimited number of solutions. The lines in option "$2x + y = 5$ and $x + 2y = 7$" have different gradients, so they cross once. The same is true of option "$2x - y = 5$ and $4x + 2y = 7$", because the signs of $y$ are different.
""", next(show(*p) for p in sets if kind(*p) == "none"), [show(*sets[0]), show(*sets[2]), show(*sets[3])])

s = solve((4, 3, 9900), (2, 5, 9500))
q("medium", "4 kg of rice and 3 kg of beans cost ₦9,900. 2 kg of rice and 5 kg of beans cost ₦9,500. Find the total cost of 1 kg of rice and 1 kg of beans.",
  "₦2,800", ["₦1,500", "₦1,300", "₦200"], "C", r"""
Let 1 kg of rice cost $r$ naira and 1 kg of beans cost $b$ naira:

$4r + 3b = 9\,900$ … (1)

$2r + 5b = 9\,500$ … (2)

(2) $\times 2$: $4r + 10b = 19\,000$

Subtract (1): $7b = 9\,100$, so $b = 1\,300$

From (2): $2r = 9\,500 - 6\,500 = 3\,000$, so $r = 1\,500$

Total $= 1\,500 + 1\,300 = 2\,800$

The total cost is ₦2,800.

Option ₦1,500 is the cost of the rice only. Option ₦1,300 is the cost of the beans only. Option ₦200 is the difference between the two costs.
""", s[0] + s[1], [s[0], s[1], s[0] - s[1]])

# ======================= HARD =======================
def either(sols): return " or ".join(f"$x = {x}, y = {y}$" for x, y in sols)
ok = lambda x, y: x - y == 2 and x * x + y * y == 20
real = sorted(((x, y) for x in range(-20, 21) for y in range(-20, 21) if ok(x, y)), reverse=True)
bad = [[(2, 4), (-4, -2)], [(4, 2), (4, -2)], [(4, 2), (-4, -2)]]
assert len(real) == 2 and not any(all(ok(*p) for p in b) for b in bad)   # a quadratic has 2 roots at most
q("hard", "Solve the simultaneous equations $x - y = 2$ and $x^2 + y^2 = 20$.",
  "$x = 4, y = 2$ or $x = -2, y = -4$",
  ["$x = 2, y = 4$ or $x = -4, y = -2$", "$x = 4, y = 2$ or $x = 4, y = -2$", "$x = 4, y = 2$ or $x = -4, y = -2$"], "D", r"""
From the **linear** equation, $x = y + 2$. Substitute into the other equation:

$(y + 2)^2 + y^2 = 20$

$2y^2 + 4y + 4 = 20$

$y^2 + 2y - 8 = 0$

$(y - 2)(y + 4) = 0$, so $y = 2$ or $y = -4$

Use $x = y + 2$ for each value:

- $y = 2$ gives $x = 4$
- $y = -4$ gives $x = -2$

Every pair in the wrong options fits $x^2 + y^2 = 20$, so the linear equation is the one to test.

In option "$x = 2, y = 4$ or $x = -4, y = -2$", $x - y$ is $-2$ both times. Option "$x = 4, y = 2$ or $x = 4, y = -2$" finds $y$ from $y^2 = 4$; the second pair gives $x - y = 6$. In option "$x = 4, y = 2$ or $x = -4, y = -2$", the second pair gives $x - y = -2$.
""", either(real), [either(b) for b in bad])

s = solve((3, 4, 3), (6, -2, 1))
xy = Pair((1 / s[0], 1 / s[1]))
q("hard", r"Solve the simultaneous equations $\frac{3}{x} + \frac{4}{y} = 3$ and $\frac{6}{x} - \frac{2}{y} = 1$.",
  "$x = 3, y = 2$", [r"$x = \frac{1}{3}, y = \frac{1}{2}$", "$x = 2, y = 3$", r"$x = \frac{3}{2}, y = 4$"], "A", r"""
Let $u = \dfrac{1}{x}$ and $v = \dfrac{1}{y}$. The equations become

$3u + 4v = 3$ … (1)

$6u - 2v = 1$ … (2)

(2) $\times 2$: $12u - 4v = 2$

Add (1): $15u = 5$, so $u = \dfrac{1}{3}$

From (1): $4v = 3 - 1 = 2$, so $v = \dfrac{1}{2}$

Turn these upside down: $x = 3$ and $y = 2$

**Check:** $\frac{3}{3} + \frac{4}{2} = 1 + 2 = 3$ ✓

Option $x = \frac{1}{3}, y = \frac{1}{2}$ gives $u$ and $v$ instead of $x$ and $y$. Option $x = 2, y = 3$ has the values the wrong way round. Option $x = \frac{3}{2}, y = 4$ fits only the first equation.
""", xy, [s, swap(xy), Pair((F(3, 2), 4 / (3 - 3 / F(3, 2))))])

s = solve((1, 1, 5), (1, -1, 1))
assert 2 ** (s[0] + s[1]) == 32 and 3 ** (s[0] - s[1]) == 3
q("hard", "If $2^{x + y} = 32$ and $3^{x - y} = 3$, find $x$ and $y$.",
  "$x = 3, y = 2$", ["$x = 2, y = 3$", r"$x = \frac{17}{2}, y = \frac{15}{2}$", r"$x = \frac{5}{2}, y = \frac{5}{2}$"], "B", r"""
Write each right-hand side as a power of the same base:

- $32 = 2^5$, so $x + y = 5$
- $3 = 3^1$, so $x - y = 1$

Add: $2x = 6$, so $x = 3$ and $y = 2$

**Check:** $2^5 = 32$ and $3^1 = 3$ ✓

Option $x = 2, y = 3$ has the values the wrong way round. Option $x = \frac{17}{2}, y = \frac{15}{2}$ uses $32 \div 2 = 16$ as the power instead of $5$. Option $x = \frac{5}{2}, y = \frac{5}{2}$ takes $3$ as $3^0$, but $3^0 = 1$.
""", s, [swap(s), solve((1, 1, 16), (1, -1, 1)), solve((1, 1, 5), (1, -1, 0))])

# (n + 1)/(d + 1) = 1/2 and (n - 1)/(d - 1) = 1/3
s = solve((2, -1, -1), (3, -1, 2))
assert (s[0] + 1) / (s[1] + 1) == F(1, 2) and (s[0] - 1) / (s[1] - 1) == F(1, 3)
assert F(3, 6) == F(1, 2) and F(1, 4) != F(1, 3) and F(4, 12) == F(1, 3) and F(6, 14) != F(1, 2)
q("hard", r"When $1$ is added to both the numerator and the denominator of a fraction, it becomes $\frac{1}{2}$. When $1$ is subtracted from both, it becomes $\frac{1}{3}$. Find the fraction.",
  r"$\frac{3}{7}$", [r"$\frac{7}{3}$", r"$\frac{2}{5}$", r"$\frac{5}{13}$"], "C", r"""
Let the fraction be $\dfrac{n}{d}$.

$\dfrac{n + 1}{d + 1} = \dfrac{1}{2}$, so $2n + 2 = d + 1$ and $d = 2n + 1$ … (1)

$\dfrac{n - 1}{d - 1} = \dfrac{1}{3}$, so $3n - 3 = d - 1$ and $d = 3n - 2$ … (2)

From (1) and (2): $3n - 2 = 2n + 1$, so $n = 3$ and $d = 7$

The fraction is $\dfrac{3}{7}$.

**Check:** $\frac{4}{8} = \frac{1}{2}$ and $\frac{2}{6} = \frac{1}{3}$ ✓

Option $\frac{7}{3}$ is upside down. Option $\frac{2}{5}$ fits only the first fact: $\frac{3}{6} = \frac{1}{2}$, but $\frac{1}{4}$ is not $\frac{1}{3}$. Option $\frac{5}{13}$ fits only the second: $\frac{4}{12} = \frac{1}{3}$, but $\frac{6}{14}$ is not $\frac{1}{2}$.
""", s[0] / s[1], [s[1] / s[0], F(2, 5), F(5, 13)])

curve, ln = (lambda x: x * x - 3 * x + 2), (lambda x: x + 2)
meet = [x for x in range(-50, 51) if curve(x) == ln(x)]
roots = [x for x in range(-50, 51) if curve(x) == 0]
assert len(meet) == len(roots) == 2
both = lambda ps: " and ".join(pt(*p) for p in ps)
q("hard", "At which points does the line $y = x + 2$ meet the curve $y = x^2 - 3x + 2$?",
  "$(0, 2)$ and $(4, 6)$", ["$(1, 3)$ and $(2, 4)$", "$(2, 0)$ and $(6, 4)$", "$(4, 6)$ only"], "D", r"""
At the points where they meet, the two values of $y$ are equal:

$x^2 - 3x + 2 = x + 2$

$x^2 - 4x = 0$

$x(x - 4) = 0$, so $x = 0$ or $x = 4$

Use $y = x + 2$:

- $x = 0$ gives $y = 2$
- $x = 4$ gives $y = 6$

Option "$(1, 3)$ and $(2, 4)$" solves $x^2 - 3x + 2 = 0$, which gives the points where the curve crosses the $x$-axis, not where it meets the line. Option "$(2, 0)$ and $(6, 4)$" writes $y$ before $x$. Option "$(4, 6)$ only" divides $x^2 = 4x$ by $x$ and loses the solution $x = 0$.
""", both([(x, ln(x)) for x in meet]), [both([(x, ln(x)) for x in roots]), both([(ln(x), x) for x in meet]), pt(meet[1], ln(meet[1])) + " only"])

k = F(9 * -4, 6)
assert kind((6, -4, 5), (9, k, 7)) == "none"
q("hard", "For what value of $k$ do the equations $6x - 4y = 5$ and $9x + ky = 7$ have **no** solution?",
  "$-6$", ["$6$", "$-4$", r"$-\frac{8}{3}$"], "A", r"""
There is no solution when the two lines are parallel, so the coefficients of $x$ and $y$ must be in the same ratio:

$\dfrac{9}{6} = \dfrac{k}{-4}$

$k = -4 \times \dfrac{3}{2} = -6$

**Check:** the first equation $\times 3$ is $18x - 12y = 15$, and the second $\times 2$ is $18x - 12y = 14$. Both cannot be true ✓

Option $6$ loses the minus sign. Option $-4$ makes the $y$ terms equal, but the $x$ terms are still different. Option $-\frac{8}{3}$ uses the ratio upside down, $-4 \times \frac{6}{9}$.
""", k, [-k, -4, F(-4 * 6, 9)])

s = solve((1, 1, 500000), (F(8, 100), F(12, 100), 48000))
q("hard", r"A trader puts ₦500,000 into two savings schemes. One pays $8\%$ interest a year and the other pays $12\%$. After one year the total interest is ₦48,000. How much was put into the $12\%$ scheme?",
  "₦200,000", ["₦300,000", "₦250,000", "₦400,000"], "B", r"""
Let ₦$x$ be put in at $8\%$ and ₦$y$ at $12\%$:

$x + y = 500\,000$ … (1)

$\dfrac{8x}{100} + \dfrac{12y}{100} = 48\,000$, so $8x + 12y = 4\,800\,000$ … (2)

(1) $\times 8$: $8x + 8y = 4\,000\,000$

Subtract from (2): $4y = 800\,000$, so $y = 200\,000$

₦200,000 was put into the $12\%$ scheme.

**Check:** $8\%$ of $300\,000$ is $24\,000$, and $12\%$ of $200\,000$ is $24\,000$. The total is $48\,000$ ✓

Option ₦300,000 is the amount at $8\%$. Option ₦250,000 splits the money equally, which would earn ₦50,000. Option ₦400,000 takes all the interest as coming from the $12\%$ scheme, $48\,000 \div 0.12$.
""", s[1], [s[0], F(500000, 2), 48000 / F(12, 100)])

paper.write(sys.argv[1])
