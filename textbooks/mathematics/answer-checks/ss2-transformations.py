r"""SS2 Transformation geometry questions (New General Mathematics SS2, Chapter 15).

Original questions that follow the chapter: translation, reflection, rotation, enlargement and
combined transformations. None copy the book's examples or exercises.

Checks: see mcq.py. Images are worked out by the functions below, and a single transformation
is named by comparing it with every other one on several points.
Usage: python3 ss2-transformations.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from mcq import Column, Paper, formula

paper = Paper("Mathematics", "Vectors and Transformation")
def q(diff, *rest, **kw): paper.q(diff, "Transformations in the Cartesian plane", *rest, **kw)

def num(n):
    n = F(n)
    if n.denominator == 1: return str(n)
    return ("-" if n < 0 else "") + rf"\frac{{{abs(n.numerator)}}}{{{n.denominator}}}"
def pt(p): return f"$({num(p[0])}, {num(p[1])})$"
def vec(p): return rf"$\begin{{pmatrix}} {num(p[0])} \\ {num(p[1])} \end{{pmatrix}}$"
def add(p, v): return (p[0] + v[0], p[1] + v[1])
def sub(p, v): return (p[0] - v[0], p[1] - v[1])
def about(c, f): return lambda p: add(c, f(sub(p, c)))
def enlarge(k): return lambda p: (k * p[0], k * p[1])
def mirror_v(k): return lambda p: (2 * k - p[0], p[1])   # the line x = k
def mirror_h(k): return lambda p: (p[0], 2 * k - p[1])   # the line y = k
O_, X, Y = "about the origin", mirror_h(0), mirror_v(0)
diag, anti = (lambda p: (p[1], p[0])), (lambda p: (-p[1], -p[0]))
left, right, half = (lambda p: (-p[1], p[0])), (lambda p: (p[1], -p[0])), enlarge(-1)
NAMES = {
    "Reflection in the $x$-axis": X, "Reflection in the $y$-axis": Y,
    "Reflection in the line $y = x$": diag, "Reflection in the line $y = -x$": anti,
    rf"Rotation through $90^\circ$ anticlockwise {O_}": left,
    rf"Rotation through $90^\circ$ clockwise {O_}": right,
    rf"Rotation through $180^\circ$ {O_}": half,
}
def name(f):
    found = [n for n, g in NAMES.items() if all(f(p) == g(p) for p in [(1, 2), (5, -3), (-4, 7)])]
    assert len(found) == 1
    return found[0]
def then(f, g): return lambda p: g(f(p))

# ======================= EASY =======================
A, B = (2, -3), (7, 1)
q("easy", "A translation maps the point $(2, -3)$ onto the point $(7, 1)$. Find the translation vector.",
  vec((5, 4)), [vec((-5, -4)), vec((9, -2)), vec((5, -2))], "A", r"""
Translation vector $=$ image $-$ object:

$\begin{pmatrix} 7 \\ 1 \end{pmatrix} - \begin{pmatrix} 2 \\ -3 \end{pmatrix} = \begin{pmatrix} 5 \\ 4 \end{pmatrix}$

Option $\begin{pmatrix} -5 \\ -4 \end{pmatrix}$ maps $(7, 1)$ back onto $(2, -3)$. Option $\begin{pmatrix} 9 \\ -2 \end{pmatrix}$ adds the coordinates. Option $\begin{pmatrix} 5 \\ -2 \end{pmatrix}$ loses a minus sign: $1 - (-3) = 4$.
""", Column(sub(B, A)), [Column(v) for v in (sub(A, B), add(A, B), (5, 1 - 3))])

P = (6, -4)
q("easy", "Find the image of the point $(6, -4)$ after a reflection in the $x$-axis.",
  "$(6, 4)$", ["$(-6, -4)$", "$(-4, 6)$", "$(-6, 4)$"], "B", r"""
A reflection in the $x$-axis keeps $x$ and changes the sign of $y$:

$(x, y) \to (x, -y)$, so $(6, -4) \to (6, 4)$

Option $(-6, -4)$ is the reflection in the $y$-axis. Option $(-4, 6)$ is the reflection in the line $y = x$. Option $(-6, 4)$ changes both signs, which is a rotation through $180^\circ$ about the origin.
""", pt(X(P)), [pt(Y(P)), pt(diag(P)), pt(half(P))])

P = (-7, 2)
q("easy", "Find the image of the point $(-7, 2)$ after a reflection in the $y$-axis.",
  "$(7, 2)$", ["$(-7, -2)$", "$(2, -7)$", "$(7, -2)$"], "C", r"""
A reflection in the $y$-axis changes the sign of $x$ and keeps $y$:

$(x, y) \to (-x, y)$, so $(-7, 2) \to (7, 2)$

Option $(-7, -2)$ is the reflection in the $x$-axis. Option $(2, -7)$ is the reflection in the line $y = x$. Option $(7, -2)$ changes both signs, which is a rotation through $180^\circ$ about the origin.
""", pt(Y(P)), [pt(X(P)), pt(diag(P)), pt(half(P))])

P = (3, 1)
q("easy", r"The point $(3, 1)$ is rotated through $180^\circ$ about the origin. Find its image.",
  "$(-3, -1)$", ["$(-3, 1)$", "$(3, -1)$", "$(-1, 3)$"], "D", r"""
A half-turn about the origin changes the sign of **both** coordinates:

$(x, y) \to (-x, -y)$, so $(3, 1) \to (-3, -1)$

It makes no difference whether the half-turn is clockwise or anticlockwise.

Option $(-3, 1)$ is a reflection in the $y$-axis. Option $(3, -1)$ is a reflection in the $x$-axis. Option $(-1, 3)$ is a rotation through only $90^\circ$ (anticlockwise).
""", pt(half(P)), [pt(Y(P)), pt(X(P)), pt(left(P))])

P = (-2, 5)
q("easy", "Find the image of the point $(-2, 5)$ under an enlargement with centre the origin and scale factor $3$.",
  "$(-6, 15)$", ["$(1, 8)$", "$(-6, 5)$", "$(6, 15)$"], "A", r"""
With the origin as centre, multiply **both** coordinates by the scale factor:

$(3 \times (-2), 3 \times 5) = (-6, 15)$

Option $(1, 8)$ adds $3$ to each coordinate. Option $(-6, 5)$ multiplies only $x$. Option $(6, 15)$ loses the minus sign.
""", pt(enlarge(3)(P)), [pt(add(P, (3, 3))), pt((-6, 5)), pt((6, 15))])

a6, d6 = "Enlargement", ["Translation", "Reflection", "Rotation"]
q("easy", "Which of these transformations can change the **size** of a shape?",
  a6, d6, "B", r"""
An enlargement multiplies every length by the scale factor, so the image can be bigger or smaller than the shape. The shape and its image are **similar**.

Option "Translation" only slides a shape, option "Reflection" only turns it over, and option "Rotation" only turns it round. In all three, the image has the same size and shape: they are **congruencies**.
""", a6, d6, hand=True)

P = (3, 8)
q("easy", "Find the image of the point $(3, 8)$ after a reflection in the line $y = x$.",
  "$(8, 3)$", ["$(-8, -3)$", "$(-3, 8)$", "$(3, -8)$"], "C", r"""
A reflection in the line $y = x$ exchanges the coordinates:

$(x, y) \to (y, x)$, so $(3, 8) \to (8, 3)$

Option $(-8, -3)$ is the reflection in the line $y = -x$. Option $(-3, 8)$ is the reflection in the $y$-axis. Option $(3, -8)$ is the reflection in the $x$-axis.
""", pt(diag(P)), [pt(anti(P)), pt(Y(P)), pt(X(P))])

q("easy", "An enlargement maps a line $6$ cm long onto a line $15$ cm long. Find the scale factor.",
  r"$\frac{5}{2}$", [r"$\frac{2}{5}$", "$9$", r"$\frac{3}{2}$"], "D", r"""
Scale factor $= \dfrac{\text{length of image}}{\text{length of object}} = \dfrac{15}{6} = \dfrac{5}{2}$

Option $\frac{2}{5}$ is upside down; it would make the line shorter. Option $9$ subtracts the lengths. Option $\frac{3}{2}$ is the **increase** divided by the original length, $\frac{9}{6}$.
""", F(15, 6), [F(6, 15), 15 - 6, F(15 - 6, 6)])

# ======================= MEDIUM =======================
P = (5, -3)
q("medium", r"The point $(5, -3)$ is rotated through $90^\circ$ **anticlockwise** about the origin. Find its image.",
  "$(3, 5)$", ["$(-3, -5)$", "$(-5, 3)$", "$(-3, 5)$"], "A", r"""
For a rotation through $90^\circ$ anticlockwise about the origin:

$(x, y) \to (-y, x)$

$(5, -3) \to (-(-3), 5) = (3, 5)$

Option $(-3, -5)$ is the image after a **clockwise** rotation through $90^\circ$. Option $(-5, 3)$ is the image after a half-turn. Option $(-3, 5)$ exchanges the coordinates without changing a sign, which is a reflection in $y = x$.
""", pt(left(P)), [pt(right(P)), pt(half(P)), pt(diag(P))])

P = (1, 6)
q("medium", "Find the image of the point $(1, 6)$ after a reflection in the line $y = 2$.",
  "$(1, -2)$", ["$(1, -6)$", "$(3, 6)$", "$(1, 2)$"], "B", r"""
The line $y = 2$ is horizontal, so $x$ does not change.

The point is $6 - 2 = 4$ units **above** the line, so its image is $4$ units **below** it:

$y = 2 - 4 = -2$

The image is $(1, -2)$.

Option $(1, -6)$ is the reflection in the $x$-axis. Option $(3, 6)$ is the reflection in the line $x = 2$. Option $(1, 2)$ stops at the mirror line.
""", pt(mirror_h(2)(P)), [pt(X(P)), pt(mirror_v(2)(P)), pt((1, 2))])

P = (4, -2)
q("medium", "Find the image of the point $(4, -2)$ after a reflection in the line $x = -1$.",
  "$(-6, -2)$", ["$(-4, -2)$", "$(4, 0)$", "$(-1, -2)$"], "C", r"""
The line $x = -1$ is vertical, so $y$ does not change.

The point is $4 - (-1) = 5$ units to the **right** of the line, so its image is $5$ units to the **left** of it:

$x = -1 - 5 = -6$

The image is $(-6, -2)$.

Option $(-4, -2)$ is the reflection in the $y$-axis. Option $(4, 0)$ is the reflection in the line $y = -1$. Option $(-1, -2)$ stops at the mirror line.
""", pt(mirror_v(-1)(P)), [pt(Y(P)), pt(mirror_h(-1)(P)), pt((-1, -2))])

P = (2, -7)
q("medium", "Find the image of the point $(2, -7)$ after a reflection in the line $y = -x$.",
  "$(7, -2)$", ["$(-7, 2)$", "$(-2, 7)$", "$(-2, -7)$"], "D", r"""
A reflection in the line $y = -x$ exchanges the coordinates and changes both signs:

$(x, y) \to (-y, -x)$

$(2, -7) \to (7, -2)$

Option $(-7, 2)$ only exchanges the coordinates, which is a reflection in $y = x$. Option $(-2, 7)$ only changes the signs, which is a half-turn about the origin. Option $(-2, -7)$ is the reflection in the $y$-axis.
""", pt(anti(P)), [pt(diag(P)), pt(half(P)), pt(Y(P))])

P, C = (5, 4), (2, 1)
q("medium", r"The point $(5, 4)$ is rotated through $180^\circ$ about the point $(2, 1)$. Find its image.",
  "$(-1, -2)$", ["$(-5, -4)$", "$(-3, -3)$", "$(8, 7)$"], "A", r"""
From the centre $(2, 1)$ to the point $(5, 4)$ is $3$ right and $3$ up. After a half-turn it is $3$ **left** and $3$ **down** from the centre:

$(2 - 3, 1 - 3) = (-1, -2)$

**Check:** the centre $(2, 1)$ is the mid-point of $(5, 4)$ and $(-1, -2)$ ✓

Option $(-5, -4)$ is the image for a half-turn about the **origin**. Option $(-3, -3)$ is the movement from the centre, not the point. Option $(8, 7)$ goes $3$ right and $3$ up again, away from the centre.
""", pt(about(C, half)(P)), [pt(half(P)), pt(half(sub(P, C))), pt(add(P, sub(P, C)))])

P, C = (3, 1), (1, 2)
q("medium", "Find the image of the point $(3, 1)$ under an enlargement with centre $(1, 2)$ and scale factor $3$.",
  "$(7, -1)$", ["$(9, 3)$", "$(6, -3)$", "$(5, 0)$"], "B", r"""
From the centre to the point: $\begin{pmatrix} 3 - 1 \\ 1 - 2 \end{pmatrix} = \begin{pmatrix} 2 \\ -1 \end{pmatrix}$

Multiply by the scale factor: $3\begin{pmatrix} 2 \\ -1 \end{pmatrix} = \begin{pmatrix} 6 \\ -3 \end{pmatrix}$

Start again from the centre: $(1 + 6, 2 - 3) = (7, -1)$

Option $(9, 3)$ uses the origin as the centre. Option $(6, -3)$ forgets to add the centre at the end. Option $(5, 0)$ uses a scale factor of $2$.
""", pt(about(C, enlarge(3))(P)), [pt(enlarge(3)(P)), pt(enlarge(3)(sub(P, C))), pt(about(C, enlarge(2))(P))])

q("medium", "A triangle has an area of $8$ cm². It is enlarged with a scale factor of $3$. Find the area of its image.",
  "$72$ cm²", ["$24$ cm²", "$11$ cm²", "$48$ cm²"], "C", r"""
Every **length** is multiplied by $3$, so the **area** is multiplied by $3^2 = 9$:

$8 \times 9 = 72$ cm²

Option $24$ cm² multiplies the area by the scale factor itself. Option $11$ cm² adds $3$. Option $48$ cm² multiplies by $3 \times 2$ instead of $3^2$.
""", 8 * 3 ** 2, [8 * 3, 8 + 3, 8 * 3 * 2])

A, A1, B = (3, -2), (-1, 4), (6, 5); v = sub(A1, A)
q("medium", "A translation maps the point $(3, -2)$ onto the point $(-1, 4)$. Find the image of $(6, 5)$ under the same translation.",
  "$(2, 11)$", ["$(10, -1)$", "$(-4, 6)$", "$(2, -1)$"], "D", r"""
Translation vector: $\begin{pmatrix} -1 - 3 \\ 4 - (-2) \end{pmatrix} = \begin{pmatrix} -4 \\ 6 \end{pmatrix}$

Every point moves the same way:

$(6 - 4, 5 + 6) = (2, 11)$

Option $(10, -1)$ moves in the opposite direction. Option $(-4, 6)$ gives the numbers of the translation vector. Option $(2, -1)$ moves $6$ down instead of $6$ up.
""", pt(add(B, v)), [pt(sub(B, v)), pt(v), pt((6 - 4, 5 - 6))])

R180, R90L, R90R = (rf"Rotation through $180^\circ$ {O_}", rf"Rotation through $90^\circ$ anticlockwise {O_}", rf"Rotation through $90^\circ$ clockwise {O_}")
Mx, My, Md, Ma = "Reflection in the $x$-axis", "Reflection in the $y$-axis", "Reflection in the line $y = x$", "Reflection in the line $y = -x$"
q("medium", "A shape is reflected in the $x$-axis, and the image is then reflected in the $y$-axis. Which **single** transformation has the same result?",
  R180, [Md, Ma, R90L], "A", rf"""
Follow a point $(x, y)$:

- reflection in the $x$-axis: $(x, y) \to (x, -y)$
- reflection in the $y$-axis: $(x, -y) \to (-x, -y)$

Both signs have changed: $(x, y) \to (-x, -y)$. This is a rotation through $180^\circ$ about the origin.

Option "{Md}" gives $(y, x)$, option "{Ma}" gives $(-y, -x)$ and option "{R90L}" gives $(-y, x)$. All of these exchange $x$ and $y$.
""", name(then(X, Y)), [name(diag), name(anti), name(left)])

q("medium", "Which transformation maps every point $(x, y)$ onto $(y, -x)$?",
  R90R, [R90L, Md, Ma], "B", rf"""
Try an easy point, such as $(1, 0)$. It maps onto $(0, -1)$, so a point on the right moves to the bottom: a quarter-turn **clockwise**.

Another point, $(0, 1)$, maps onto $(1, 0)$: from the top to the right. This is also clockwise.

Option "{R90L}" maps $(x, y)$ onto $(-y, x)$. Option "{Md}" maps it onto $(y, x)$. Option "{Ma}" maps it onto $(-y, -x)$.
""", name(lambda p: (p[1], -p[0])), [name(left), name(diag), name(anti)])

P = (-3, 4)
q("medium", "Find the image of the point $(-3, 4)$ under an enlargement with centre the origin and scale factor $-2$.",
  "$(6, -8)$", ["$(-6, 8)$", "$(-5, 2)$", "$(6, 8)$"], "C", r"""
Multiply both coordinates by $-2$:

$(-2 \times (-3), -2 \times 4) = (6, -8)$

The scale factor is negative, so the image is on the **other side** of the centre.

Option $(-6, 8)$ uses a scale factor of $2$. Option $(-5, 2)$ subtracts $2$ from each coordinate. Option $(6, 8)$ loses the minus sign of $-2 \times 4$.
""", pt(enlarge(-2)(P)), [pt(enlarge(2)(P)), pt(sub(P, (2, 2))), pt((6, 8))])

# ======================= HARD =======================
P, C = (2, 5), (-1, 1)
q("hard", r"The point $(2, 5)$ is rotated through $90^\circ$ **clockwise** about the point $(-1, 1)$. Find its image.",
  "$(3, -2)$", ["$(-5, 4)$", "$(5, -2)$", "$(4, -3)$"], "D", r"""
From the centre to the point: $\begin{pmatrix} 2 - (-1) \\ 5 - 1 \end{pmatrix} = \begin{pmatrix} 3 \\ 4 \end{pmatrix}$

A clockwise rotation through $90^\circ$ maps $\begin{pmatrix} x \\ y \end{pmatrix}$ onto $\begin{pmatrix} y \\ -x \end{pmatrix}$:

$\begin{pmatrix} 3 \\ 4 \end{pmatrix} \to \begin{pmatrix} 4 \\ -3 \end{pmatrix}$

Start again from the centre: $(-1 + 4, 1 - 3) = (3, -2)$

Option $(-5, 4)$ is the image for an anticlockwise rotation. Option $(5, -2)$ uses the origin as the centre. Option $(4, -3)$ forgets to add the centre at the end.
""", pt(about(C, right)(P)), [pt(about(C, left)(P)), pt(right(P)), pt(right(sub(P, C)))])

P, v = (4, 1), (-2, 3); move = lambda p: add(p, v)
q("hard", r"The point $(4, 1)$ is translated by $\begin{pmatrix} -2 \\ 3 \end{pmatrix}$, and the image is then reflected in the line $y = x$. Find the final image.",
  "$(4, 2)$", ["$(-1, 7)$", "$(2, 4)$", "$(-4, -2)$"], "A", r"""
Do the transformations in the order given.

- translation: $(4 - 2, 1 + 3) = (2, 4)$
- reflection in $y = x$: $(2, 4) \to (4, 2)$

Option $(-1, 7)$ does the reflection first: $(1, 4)$, then $(-1, 7)$. The order matters. Option $(2, 4)$ is only the translation. Option $(-4, -2)$ uses the line $y = -x$.
""", pt(then(move, diag)(P)), [pt(then(diag, move)(P)), pt(move(P)), pt(then(move, anti)(P))])

k = next(k for k in range(-9, 10) if mirror_v(k)((7, 3)) == (-1, 3))
q("hard", "A reflection maps the point $(7, 3)$ onto the point $(-1, 3)$. Find the equation of the mirror line.",
  "$x = 3$", ["$x = 4$", "$y = 3$", "$x = 6$"], "B", r"""
The two points have the same $y$, so the point moved horizontally. The mirror line is **vertical**, and it is halfway between the point and its image:

$x = \dfrac{7 + (-1)}{2} = \dfrac{6}{2} = 3$

Option $x = 4$ is the distance from each point to the mirror, $\frac{7 - (-1)}{2}$. Option $y = 3$ is the line that joins the two points. Option $x = 6$ forgets to divide by $2$.
""", formula("x", lambda v: k), [formula("x", lambda v: F(7 + 1, 2)), formula("y", lambda v: 3), formula("x", lambda v: 7 - 1)])

A, B, A1, B1 = (2, 1), (4, 2), (5, 1), (9, 3)
k = F(B1[0] - A1[0], B[0] - A[0]); C = tuple((k * a - a1) / (k - 1) for a, a1 in zip(A, A1))
assert about(C, enlarge(k))(A) == A1 and about(C, enlarge(k))(B) == B1
q("hard", "An enlargement maps $A(2, 1)$ onto $A'(5, 1)$ and $B(4, 2)$ onto $B'(9, 3)$. Find the centre of the enlargement.",
  "$(-1, 1)$", ["$(3, 0)$", r"$(\frac{7}{2}, 1)$", "$(1, -1)$"], "C", r"""
$\overrightarrow{AB} = \begin{pmatrix} 2 \\ 1 \end{pmatrix}$ and $\overrightarrow{A'B'} = \begin{pmatrix} 4 \\ 2 \end{pmatrix}$, so the scale factor is $2$.

Let the centre be $(a, b)$. The image $A'$ is twice as far from the centre as $A$:

- $5 - a = 2(2 - a)$, so $a = 4 - 5 = -1$
- $1 - b = 2(1 - b)$, so $b = 2 - 1 = 1$

The centre is $(-1, 1)$.

**Check with $B$:** from $(-1, 1)$ to $(4, 2)$ is $5$ right and $1$ up. Twice that is $10$ right and $2$ up, which gives $(9, 3)$ ✓

Option $(3, 0)$ gives the movement from $A$ to $A'$. Option $(\frac{7}{2}, 1)$ is the mid-point of $AA'$, which would be the centre of a half-turn. Option $(1, -1)$ has the signs the wrong way round.
""", pt(C), [pt(sub(A1, A)), pt(((F(2 + 5, 2)), F(1 + 1, 2))), pt((-C[0], -C[1]))])

q("hard", r"A shape is rotated through $90^\circ$ anticlockwise about the origin, and the image is then reflected in the $x$-axis. Which **single** transformation has the same result?",
  Ma, [Md, R180, My], "D", rf"""
Follow a point $(x, y)$:

- rotation through $90^\circ$ anticlockwise: $(x, y) \to (-y, x)$
- reflection in the $x$-axis: $(-y, x) \to (-y, -x)$

$(x, y) \to (-y, -x)$ is a reflection in the line $y = -x$.

Option "{Md}" is the result in the other order, with the reflection first. Option "{R180}" gives $(-x, -y)$, and option "{My}" gives $(-x, y)$; neither of these exchanges $x$ and $y$.
""", name(then(left, X)), [name(then(X, left)), name(half), name(Y)])

k = next(k for k in range(1, 20) if 4 * 5 * k * k == 180)
q("hard", "A rectangle $4$ cm by $5$ cm is enlarged. The area of its image is $180$ cm². Find the **perimeter** of the image.",
  "$54$ cm", ["$162$ cm", "$18$ cm", "$27$ cm"], "A", r"""
Area of the rectangle $= 4 \times 5 = 20$ cm²

Area scale factor $= \dfrac{180}{20} = 9$, so the length scale factor is $\sqrt{9} = 3$.

The image is $12$ cm by $15$ cm, and its perimeter is $2(12 + 15) = 54$ cm.

Option $162$ cm multiplies the perimeter by $9$ instead of $3$. Option $18$ cm is the perimeter of the original rectangle. Option $27$ cm adds only one length and one width, $12 + 15$.
""", 2 * (4 + 5) * k, [2 * (4 + 5) * k * k, 2 * (4 + 5), (4 + 5) * k])

A, A1, B = (-3, 4), (5, -2), (0, 6); C = (F(A[0] + A1[0], 2), F(A[1] + A1[1], 2))
q("hard", r"A rotation through $180^\circ$ maps the point $(-3, 4)$ onto the point $(5, -2)$. Find the image of $(0, 6)$ under the same rotation.",
  "$(2, -4)$", ["$(0, -6)$", "$(8, 0)$", "$(1, 1)$"], "B", r"""
The centre of a half-turn is the mid-point of a point and its image:

centre $= \left(\dfrac{-3 + 5}{2}, \dfrac{4 + (-2)}{2}\right) = (1, 1)$

From the centre to $(0, 6)$ is $1$ left and $5$ up. After the half-turn it is $1$ right and $5$ down:

$(1 + 1, 1 - 5) = (2, -4)$

Option $(0, -6)$ is a half-turn about the origin. Option $(8, 0)$ is a translation by the vector from $(-3, 4)$ to $(5, -2)$. Option $(1, 1)$ is the centre of the rotation.
""", pt(about(C, half)(B)), [pt(half(B)), pt(add(B, sub(A1, A))), pt(C)])

paper.write(sys.argv[1])
