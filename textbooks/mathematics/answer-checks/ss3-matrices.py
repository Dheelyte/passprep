r"""SS3 Matrices questions (New General Mathematics SS3, Chapter 8).

Original questions that follow the chapter: order, adding, multiplying by a number, multiplying two matrices, transpose, determinant,
singular matrices, the inverse, and simultaneous equations by matrices.
None copy the book's examples or exercises, and none repeat earlier questions.

Checks: see mcq.py.
Usage: python3 ss3-matrices.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
import re
from mcq import Paper, Matrix, Column, Roots, formula

def tex(s):
    r"""Turn the shorthand [[3 1; 2 4]] into \begin{pmatrix} 3 & 1 \\ 2 & 4 \end{pmatrix}."""
    return re.sub(r"\[\[(.+?)\]\]", lambda m: r"\begin{pmatrix} " + r" \\ ".join(" & ".join(row.split()) for row in m[1].split(";")) + r" \end{pmatrix}", s)

paper = Paper("Mathematics", "Matrices and Determinants")
def q(diff, sub, stem, answer, distractors, letter, expl, truth, wrong, **kw):
    fix = lambda v: tex(v) if isinstance(v, str) else v
    paper.q(diff, sub, tex(stem), tex(answer), [tex(d) for d in distractors], letter, tex(expl), fix(truth), [fix(w) for w in wrong], **kw)
OP, DE, IN = "Operations on matrices", "Determinants", "Inverse of a 2 x 2 matrix"

def M(*v): return Matrix(v)
def mul(a, b): return Matrix(sum(a[2 * i + k] * b[2 * k + j] for k in (0, 1)) for i in (0, 1) for j in (0, 1))
def add(a, b, k=1): return Matrix(x + k * y for x, y in zip(a, b))
def times(k, a): return Matrix(k * x for x in a)
def det(a): return a[0] * a[3] - a[1] * a[2]
def col(a, v): return Column((a[0] * v[0] + a[1] * v[1], a[2] * v[0] + a[3] * v[1]))
I = M(1, 0, 0, 1)
def is_inverse(a, b): assert mul(a, b) == mul(b, a) == I; return b

# ======================= EASY =======================
q("easy", OP, "A matrix has $4$ rows and $3$ columns. How many elements does it have?",
  "$12$", ["$7$", "$4$", "$3$"], "A", r"""
Each of the $4$ rows has $3$ elements, one for each column:

$4 \times 3 = 12$

Option $7$ adds the numbers. Option $4$ counts only the rows. Option $3$ counts only the columns.
""", sum(1 for _ in range(4) for _ in range(3)), [4 + 3, 4, 3])

A, B = M(3, -1, 2, 5), M(4, 6, -3, 1)
q("easy", OP, "Find $[[3 -1; 2 5]] + [[4 6; -3 1]]$.",
  "$[[7 5; -1 6]]$", ["$[[-1 -7; 5 4]]$", "$[[7 7; 5 6]]$", "$[[7 -7; -1 6]]$"], "B", r"""
Add the elements that are in the same position:

$[[3+4 -1+6; 2+(-3) 5+1]] = [[7 5; -1 6]]$

Option $[[-1 -7; 5 4]]$ subtracts the second matrix. Option $[[7 7; 5 6]]$ ignores the minus signs. Option $[[7 -7; -1 6]]$ works out $-1 + 6$ as $-7$.
""", add(A, B), [add(A, B, -1), M(3 + 4, 1 + 6, 2 + 3, 5 + 1), M(7, -7, -1, 6)])

A = M(2, -4, 0, 5)
q("easy", OP, "Find $3[[2 -4; 0 5]]$.",
  "$[[6 -12; 0 15]]$", ["$[[6 -4; 0 5]]$", "$[[5 -1; 3 8]]$", "$[[6 -12; 3 15]]$"], "C", r"""
Multiply **every** element by $3$:

$3[[2 -4; 0 5]] = [[6 -12; 0 15]]$

Option $[[6 -4; 0 5]]$ multiplies only the first element. Option $[[5 -1; 3 8]]$ adds $3$ to each element. Option $[[6 -12; 3 15]]$ works out $3 \times 0$ as $3$.
""", add(add(A, A), A), [M(6, -4, 0, 5), M(5, -1, 3, 8), M(6, -12, 3, 15)])

A = M(5, 3, 4, 6)
q("easy", DE, "Find the determinant of $[[5 3; 4 6]]$.",
  "$18$", ["$42$", "$-18$", "$30$"], "D", r"""
The determinant of $[[a b; c d]]$ is $ad - bc$:

$5 \times 6 - 3 \times 4 = 30 - 12 = 18$

Option $42$ adds the two products. Option $-18$ subtracts them in the wrong order. Option $30$ uses only the first product.
""", det(A), [30 + 12, 12 - 30, 30])

A = M(1, 7, 3, 9)
q("easy", OP, "Write down the transpose of $[[1 7; 3 9]]$.",
  "$[[1 3; 7 9]]$", ["$[[9 7; 3 1]]$", "$[[3 9; 1 7]]$", "$[[7 1; 9 3]]$"], "A", r"""
To find the transpose, change the rows into columns. The first row, $1$ and $7$, becomes the first column:

$[[1 3; 7 9]]$

Option $[[9 7; 3 1]]$ swaps $1$ and $9$, which is a step in finding an inverse. Option $[[3 9; 1 7]]$ swaps the two rows. Option $[[7 1; 9 3]]$ swaps the two columns.
""", M(A[0], A[2], A[1], A[3]), [M(A[3], A[1], A[2], A[0]), M(*A[2:], *A[:2]), M(A[1], A[0], A[3], A[2])])

four = [M(1, 1, 1, 1), M(1, 0, 0, 1), M(0, 1, 1, 0), M(0, 0, 0, 0)]
T = M(11, 13, 17, 19)
q("easy", OP, "Which matrix leaves **every** $2 \\times 2$ matrix unchanged when the two are multiplied?",
  "$[[1 0; 0 1]]$", ["$[[1 1; 1 1]]$", "$[[0 1; 1 0]]$", "$[[0 0; 0 0]]$"], "B", r"""
This is the **identity matrix**, $\mathbf{I} = [[1 0; 0 1]]$. It works like the number $1$ in ordinary multiplication:

$[[a b; c d]][[1 0; 0 1]] = [[a b; c d]]$

Option $[[1 1; 1 1]]$ adds the elements of each row together. Option $[[0 1; 1 0]]$ swaps the columns (or the rows). Option $[[0 0; 0 0]]$ is the null matrix, which makes every element $0$.
""", next(m for m in four if mul(T, m) == T == mul(m, T)), [four[0], four[2], four[3]])

q("easy", DE, "For what value of $x$ is the matrix $[[x 6; 2 4]]$ **singular**?",
  "$3$", ["$-3$", "$12$", "$8$"], "C", r"""
A singular matrix has determinant $0$:

$x \times 4 - 6 \times 2 = 0$

$4x = 12$, so $x = 3$

Option $-3$ uses $4x + 12 = 0$. Option $12$ is the value of $4x$. Option $8$ adds $x$ and $4$ instead of multiplying them.
""", next(x for x in range(-50, 50) if det(M(x, 6, 2, 4)) == 0), [-3, 12, 12 - 4])

q("easy", OP, "Given that $[[x+2 5; 1 y]] = [[9 5; 1 3]]$, find $x + y$.",
  "$10$", ["$12$", "$7$", "$14$"], "D", r"""
Equal matrices have equal elements in the same positions:

- $x + 2 = 9$, so $x = 7$
- $y = 3$

$x + y = 10$

Option $12$ adds $9$ and $3$ without finding $x$. Option $7$ is only $x$. Option $14$ uses $x = 9 + 2 = 11$.
""", next(x + y for x in range(20) for y in range(20) if M(x + 2, 5, 1, y) == M(9, 5, 1, 3)), [9 + 3, 7, 11 + 3])

# ======================= MEDIUM =======================
A, v = M(2, 5, 3, 1), (4, -1)
q("medium", OP, "Find the product $[[2 5; 3 1]][[4; -1]]$.",
  "$[[3; 11]]$", ["$[[13; 13]]$", "$[[8; -1]]$", "$[[5; 19]]$"], "A", r"""
Multiply each **row** of the first matrix by the column:

- first row: $2 \times 4 + 5 \times (-1) = 8 - 5 = 3$
- second row: $3 \times 4 + 1 \times (-1) = 12 - 1 = 11$

Option $[[13; 13]]$ ignores the minus sign. Option $[[8; -1]]$ multiplies only $2 \times 4$ and $1 \times (-1)$. Option $[[5; 19]]$ uses the columns of the first matrix instead of its rows.
""", col(A, v), [col(A, (4, 1)), Column((2 * 4, 1 * -1)), col(M(2, 3, 5, 1), v)])

A, B = M(2, 1, 0, 3), M(1, 4, -2, 5)
q("medium", OP, r"If $\mathbf{A} = [[2 1; 0 3]]$ and $\mathbf{B} = [[1 4; -2 5]]$, find $\mathbf{AB}$.",
  "$[[0 13; -6 15]]$", ["$[[2 13; -4 13]]$", "$[[2 4; 0 15]]$", "$[[4 13; 6 15]]$"], "B", r"""
Multiply the rows of $\mathbf{A}$ by the columns of $\mathbf{B}$:

- $2 \times 1 + 1 \times (-2) = 0$ and $2 \times 4 + 1 \times 5 = 13$
- $0 \times 1 + 3 \times (-2) = -6$ and $0 \times 4 + 3 \times 5 = 15$

Option $[[2 13; -4 13]]$ is $\mathbf{BA}$; the order matters. Option $[[2 4; 0 15]]$ multiplies elements in the same position. Option $[[4 13; 6 15]]$ uses $2$ instead of $-2$.
""", mul(A, B), [mul(B, A), M(2, 4, 0, 15), mul(A, M(1, 4, 2, 5))])

A = M(3, -1, 2, 0)
q("medium", OP, r"If $\mathbf{M} = [[3 -1; 2 0]]$, find $\mathbf{M}^2$.",
  "$[[7 -3; 6 -2]]$", ["$[[9 1; 4 0]]$", "$[[6 -2; 4 0]]$", "$[[11 -3; 6 2]]$"], "C", r"""
$\mathbf{M}^2 = \mathbf{M} \times \mathbf{M} = [[3 -1; 2 0]][[3 -1; 2 0]]$

- first row: $9 - 2 = 7$ and $-3 + 0 = -3$
- second row: $6 + 0 = 6$ and $-2 + 0 = -2$

Option $[[9 1; 4 0]]$ squares each element, which is not matrix multiplication. Option $[[6 -2; 4 0]]$ is $2\mathbf{M}$. Option $[[11 -3; 6 2]]$ makes sign mistakes with $-1 \times 2$ and $2 \times (-1)$.
""", mul(A, A), [M(*[x * x for x in A]), times(2, A), M(9 + 2, -3, 6, 2)])

q("medium", OP, "Find $x$, if $2[[x 3; 1 4]] + [[5 1; 0 2]] = [[13 7; 2 10]]$.",
  "$4$", ["$8$", "$9$", r"$\frac{3}{2}$"], "D", r"""
Look only at the top left-hand elements:

$2x + 5 = 13$

$2x = 8$, so $x = 4$

Option $8$ is the value of $2x$. Option $9$ adds $5$ to $13$ instead of subtracting it. Option $\frac{3}{2}$ comes from $2(x + 5) = 13$; only the first matrix is multiplied by $2$.
""", next(x for x in range(-50, 50) if add(times(2, M(x, 3, 1, 4)), M(5, 1, 0, 2)) == M(13, 7, 2, 10)), [8, F(13 + 5, 2), F(13, 2) - 5])

A = M(7, 4, 5, 3)
q("medium", IN, "Find the inverse of $[[7 4; 5 3]]$.",
  "$[[3 -4; -5 7]]$", ["$[[7 -4; -5 3]]$", "$[[3 4; 5 7]]$", "$[[-3 4; 5 -7]]$"], "A", r"""
Determinant: $7 \times 3 - 4 \times 5 = 21 - 20 = 1$

Swap $7$ and $3$, change the signs of $4$ and $5$, and divide by the determinant, $1$:

$[[3 -4; -5 7]]$

**Check:** $[[7 4; 5 3]][[3 -4; -5 7]] = [[1 0; 0 1]]$ ✓

Option $[[7 -4; -5 3]]$ doesn't swap $7$ and $3$. Option $[[3 4; 5 7]]$ doesn't change the signs. Option $[[-3 4; 5 -7]]$ changes the wrong signs.
""", is_inverse(A, M(3, -4, -5, 7)), [M(7, -4, -5, 3), M(3, 4, 5, 7), M(-3, 4, 5, -7)])

A = M(4, 2, 5, 3)
q("medium", IN, "Find the inverse of $[[4 2; 5 3]]$.",
  r"$\frac{1}{2}[[3 -2; -5 4]]$", ["$[[3 -2; -5 4]]$", r"$\frac{1}{2}[[4 -2; -5 3]]$", r"$\frac{1}{22}[[3 -2; -5 4]]$"], "B", r"""
Determinant: $4 \times 3 - 2 \times 5 = 12 - 10 = 2$

Swap $4$ and $3$, change the signs of $2$ and $5$, and divide by $2$:

$\dfrac{1}{2}[[3 -2; -5 4]]$

Option $[[3 -2; -5 4]]$ forgets to divide by the determinant. Option $\frac{1}{2}[[4 -2; -5 3]]$ doesn't swap $4$ and $3$. Option $\frac{1}{22}[[3 -2; -5 4]]$ uses $12 + 10$ for the determinant.
""", is_inverse(A, times(F(1, 2), M(3, -2, -5, 4))), [M(3, -2, -5, 4), times(F(1, 2), M(4, -2, -5, 3)), times(F(1, 22), M(3, -2, -5, 4))])

q("medium", DE, "The determinant of $[[2k 3; k 5]]$ is $21$. Find $k$.",
  "$3$", [r"$\frac{21}{13}$", "$7$", "$21$"], "C", r"""
$2k \times 5 - 3 \times k = 21$

$10k - 3k = 21$

$7k = 21$, so $k = 3$

Option $\frac{21}{13}$ adds the products: $10k + 3k = 21$. Option $7$ is the number multiplying $k$. Option $21$ takes $7k$ as $k$.
""", next(k for k in range(-50, 50) if det(M(2 * k, 3, k, 5)) == 21), [F(21, 13), 7, 21])

forms = {"$[[3 -2; 1 4]][[x; y]] = [[7; 5]]$": (3, -2, 1, 4), "$[[3 2; 1 4]][[x; y]] = [[7; 5]]$": (3, 2, 1, 4), "$[[3 1; -2 4]][[x; y]] = [[7; 5]]$": (3, 1, -2, 4)}
q("medium", IN, "Which matrix equation stands for the simultaneous equations $3x - 2y = 7$ and $x + 4y = 5$?",
  "$[[3 -2; 1 4]][[x; y]] = [[7; 5]]$", ["$[[3 2; 1 4]][[x; y]] = [[7; 5]]$", "$[[3 1; -2 4]][[x; y]] = [[7; 5]]$", "$[[3 -2; 1 4]][[7; 5]] = [[x; y]]$"], "D", r"""
Each **row** holds the numbers in front of $x$ and $y$ in one equation:

$[[3 -2; 1 4]][[x; y]] = [[3x-2y; x+4y]] = [[7; 5]]$

Option $[[3 2; 1 4]][[x; y]] = [[7; 5]]$ loses the minus sign. Option $[[3 1; -2 4]][[x; y]] = [[7; 5]]$ writes the equations in columns; it means $3x + y = 7$ and $-2x + 4y = 5$. Option $[[3 -2; 1 4]][[7; 5]] = [[x; y]]$ has the numbers $7$ and $5$ in the place of $x$ and $y$.
""", next(k for k, m in forms.items() if col(m, (11, 13)) == Column((3 * 11 - 2 * 13, 11 + 4 * 13))), ["$[[3 2; 1 4]][[x; y]] = [[7; 5]]$", "$[[3 1; -2 4]][[x; y]] = [[7; 5]]$", "$[[3 -2; 1 4]][[7; 5]] = [[x; y]]$"])

four = [M(6, 4, 9, 6), M(6, 4, 4, 3), M(0, 1, 1, 0), M(2, 3, -2, 3)]
q("medium", IN, "Which of these matrices has **no** inverse?",
  "$[[6 4; 9 6]]$", ["$[[6 4; 4 3]]$", "$[[0 1; 1 0]]$", "$[[2 3; -2 3]]$"], "A", r"""
A matrix has no inverse when its determinant is $0$, because division by $0$ is impossible.

$[[6 4; 9 6]]$: $36 - 36 = 0$, so it has no inverse.

The other determinants are not $0$:

- Option $[[6 4; 4 3]]$: $18 - 16 = 2$
- Option $[[0 1; 1 0]]$: $0 - 1 = -1$
- Option $[[2 3; -2 3]]$: $6 + 6 = 12$
""", next(m for m in four if det(m) == 0), four[1:])

q("medium", OP, r"Matrix $\mathbf{A}$ has $2$ rows and $3$ columns. Matrix $\mathbf{B}$ has $3$ rows and $4$ columns. What is the order of $\mathbf{AB}$?",
  "2 rows and 4 columns", ["3 rows and 3 columns", "4 rows and 2 columns", "6 rows and 12 columns"], "B", r"""
Write the orders side by side:

$(2 \times 3)(3 \times 4)$

The two inside numbers are equal, so the matrices can be multiplied. The two outside numbers give the order of the product: $2$ rows and $4$ columns.

Option "3 rows and 3 columns" uses the inside numbers. Option "4 rows and 2 columns" has rows and columns the wrong way round. Option "6 rows and 12 columns" multiplies the numbers.
""", 2, [3, 4, 6])

q("medium", OP, r"Find the matrix $\mathbf{M}$, if $\mathbf{M} + [[2 1; 3 0]] = 2[[1 4; 2 -1]]$.",
  "$[[0 7; 1 -2]]$", ["$[[4 9; 7 -2]]$", "$[[-1 3; -1 -1]]$", "$[[0 -7; -1 2]]$"], "C", r"""
$\mathbf{M} = 2[[1 4; 2 -1]] - [[2 1; 3 0]]$

$= [[2 8; 4 -2]] - [[2 1; 3 0]] = [[0 7; 1 -2]]$

Option $[[4 9; 7 -2]]$ adds the second matrix instead of subtracting it. Option $[[-1 3; -1 -1]]$ forgets to multiply by $2$. Option $[[0 -7; -1 2]]$ subtracts in the wrong order.
""", add(times(2, M(1, 4, 2, -1)), M(2, 1, 3, 0), -1), [M(4, 9, 7, -2), M(-1, 3, -1, -1), M(0, -7, -1, 2)])

# ======================= HARD =======================
sol = next((x, y) for x in range(-20, 20) for y in range(-20, 20) if 2 * x + 3 * y == 4 and x + 2 * y == 1)
q("hard", IN, "Solve the matrix equation $[[2 3; 1 2]][[x; y]] = [[4; 1]]$. What is $[[x; y]]$?",
  "$[[5; -2]]$", ["$[[11; 6]]$", "$[[-2; 5]]$", "$[[5; 2]]$"], "D", r"""
The determinant of $[[2 3; 1 2]]$ is $4 - 3 = 1$, so its inverse is $[[2 -3; -1 2]]$.

Multiply both sides by the inverse, on the left:

$[[x; y]] = [[2 -3; -1 2]][[4; 1]] = [[8-3; -4+2]] = [[5; -2]]$

**Check:** $2 \times 5 + 3 \times (-2) = 4$ and $5 + 2 \times (-2) = 1$ ✓

Option $[[11; 6]]$ doesn't change the signs in the inverse. Option $[[-2; 5]]$ has $x$ and $y$ the wrong way round. Option $[[5; 2]]$ loses the minus sign of $y$.
""", Column(sol), [col(M(2, 3, 1, 2), (4, 1)), Column(sol[::-1]), Column((5, 2))])

q("hard", DE, "Find the values of $x$ for which $[[x-1 2; 4 x+1]]$ is singular.",
  "$x = 3$ or $x = -3$", ["$x = 9$ or $x = -9$", "$x = 1$ or $x = -1$", "$x = 3$"], "A", r"""
The determinant must be $0$:

$(x - 1)(x + 1) - 2 \times 4 = 0$

$x^2 - 1 - 8 = 0$

$x^2 = 9$, so $x = 3$ or $x = -3$

Option $x = 9$ or $x = -9$ forgets to take the square root. Option $x = 1$ or $x = -1$ leaves out the product $2 \times 4$. Option $x = 3$ forgets the negative root.
""", Roots(*[x for x in range(-50, 50) if det(M(x - 1, 2, 4, x + 1)) == 0]), [Roots(9, -9), Roots(1, -1), formula("x", lambda _: F(3))])

A = M(1, 2, 2, 4)
q("hard", OP, r"If $\mathbf{M} = [[1 2; 2 4]]$ and $\mathbf{M}^2 = k\mathbf{M}$, find the number $k$.",
  "$5$", ["$0$", "$25$", "$4$"], "B", r"""
$\mathbf{M}^2 = [[1 2; 2 4]][[1 2; 2 4]] = [[1+4 2+8; 2+8 4+16]] = [[5 10; 10 20]]$

$[[5 10; 10 20]] = 5[[1 2; 2 4]]$

So $k = 5$.

Option $0$ is the determinant of $\mathbf{M}$. Option $25$ squares $5$. Option $4$ squares the element $4$ and divides by $4$, but squaring a matrix does not square its elements.
""", next(k for k in range(-50, 50) if mul(A, A) == times(k, A)), [det(A), 25, F(16, 4)])

p, s = next((p, s) for p in range(-20, 21) for s in range(-20, 21) if mul(M(3, p, 1, 2), M(2, -5, s, 3)) == I)
q("hard", IN, "$[[3 p; 1 2]]$ is the inverse of $[[2 -5; q 3]]$. Find the value of $p + q$.",
  "$4$", ["$6$", "$-4$", "$-5$"], "C", r"""
A matrix multiplied by its inverse gives $[[1 0; 0 1]]$:

$[[3 p; 1 2]][[2 -5; q 3]] = [[6+pq -15+3p; 2+2q -5+6]]$

- $-15 + 3p = 0$, so $p = 5$
- $2 + 2q = 0$, so $q = -1$

**Check:** $6 + pq = 6 - 5 = 1$ ✓

$p + q = 5 - 1 = 4$

Option $6$ uses $q = 1$. Option $-4$ has both signs wrong. Option $-5$ is $pq$.
""", p + s, [5 + 1, -5 + 1, p * s])

A = M(3, 1, 2, 4)
q("hard", DE, r"If $\mathbf{A} = [[3 1; 2 4]]$, find the determinant of $2\mathbf{A}$.",
  "$40$", ["$20$", "$10$", "$100$"], "D", r"""
$2\mathbf{A} = [[6 2; 4 8]]$

Determinant: $6 \times 8 - 2 \times 4 = 48 - 8 = 40$

(The determinant of $\mathbf{A}$ is $12 - 2 = 10$. Every element is doubled, so each **product** becomes $4$ times as large, and so does the determinant.)

Option $20$ multiplies the determinant of $\mathbf{A}$ by $2$ only. Option $10$ is the determinant of $\mathbf{A}$. Option $100$ is $10^2$, which is the determinant of $\mathbf{A}^2$.
""", det(times(2, A)), [2 * det(A), det(A), det(mul(A, A))])

A = M(1, 2, 0, 1); P = I
for _ in range(5): P = mul(P, A)
q("hard", OP, r"If $\mathbf{T} = [[1 2; 0 1]]$, find $\mathbf{T}^5$.",
  "$[[1 10; 0 1]]$", ["$[[1 32; 0 1]]$", "$[[5 10; 0 5]]$", "$[[1 7; 0 1]]$"], "A", r"""
Work out the first few powers and look for a pattern:

- $\mathbf{T}^2 = [[1 2; 0 1]][[1 2; 0 1]] = [[1 4; 0 1]]$
- $\mathbf{T}^3 = [[1 4; 0 1]][[1 2; 0 1]] = [[1 6; 0 1]]$

The top right-hand element increases by $2$ each time, so in $\mathbf{T}^5$ it is $5 \times 2 = 10$.

Option $[[1 32; 0 1]]$ raises each element to the power $5$. Option $[[5 10; 0 5]]$ is $5\mathbf{T}$. Option $[[1 7; 0 1]]$ adds $5$ to $2$.
""", P, [M(*[x**5 for x in A]), times(5, A), M(1, 7, 0, 1)])

pen, book = next((x, y) for x in range(10, 1000, 10) for y in range(10, 1000, 10) if 3 * x + 2 * y == 1600 and 5 * x + 4 * y == 2900)
q("hard", IN, "$3$ pens and $2$ notebooks cost ₦1,600. $5$ pens and $4$ notebooks cost ₦2,900. This can be written as $[[3 2; 5 4]][[x; y]] = [[1600; 2900]]$, where a pen costs ₦$x$ and a notebook costs ₦$y$. Find the cost of a **notebook**.",
  "₦350", ["₦300", "₦700", "₦600"], "B", r"""
Determinant: $3 \times 4 - 2 \times 5 = 2$, so the inverse is $\dfrac{1}{2}[[4 -2; -5 3]]$.

$[[x; y]] = \dfrac{1}{2}[[4 -2; -5 3]][[1600; 2900]] = \dfrac{1}{2}[[600; 700]] = [[300; 350]]$

A notebook costs ₦350.

**Check:** $3 \times 300 + 2 \times 350 = 1\,600$ ✓

Option ₦300 is the cost of a pen. Option ₦700 forgets to divide by the determinant. Option ₦600 is the first element, also without dividing.
""", book, [pen, 2 * book, 2 * pen])

paper.write(sys.argv[1])
