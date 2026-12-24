"""SS1 Venn diagrams questions (New General Mathematics SS1, Chapter 8: Sets (2), practical applications).

Original questions that follow the chapter: the complement of a set, (A ∪ B)' = A' ∩ B' and
(A ∩ B)' = A' ∪ B', set-builder notation, and two- and three-set Venn diagram problems
(fill in the diagram from the inside out, then use the total). None copy the book's examples or
exercises, and none repeat the two Venn questions in prisma/seed-data/questions.csv.

The app shows no diagrams, so every Venn problem is given in words.
Checks: listed sets are printed from Python sets; set laws are tested on every pair of subsets of a
small universal set; word problems are rebuilt region by region (every region must be a whole
number, not negative) and compared with the facts in the question.
Usage: python3 ss1-venn-diagrams.py <out.csv>
"""
import csv, sys
from fractions import Fraction as F
from itertools import combinations

Q = []

def q(diff, stem, answer, distractors, letter, expl, check):
    opts = list(distractors)
    opts.insert("ABCD".index(letter), answer)
    Q.append((diff, stem, opts, letter, expl.strip(), check, answer))

def st(xs):
    xs = list(dict.fromkeys(xs))
    if not xs:
        return r"$\varnothing$"
    if all(isinstance(x, int) for x in xs):
        xs = sorted(xs)
    return r"$\lbrace " + ", ".join(map(str, xs)) + r" \rbrace$"

SMALL_U = set(range(4))
PAIRS = [(set(a), set(b)) for r in range(5) for a in combinations(SMALL_U, r) for s in range(5) for b in combinations(SMALL_U, s)]

def law(f, g):
    """f and g give the same set for every pair of subsets A, B of a 4-element universal set."""
    return all(f(A, B) == g(A, B) for A, B in PAIRS)

def comp(X):
    return SMALL_U - X

def three_sets(a, b, c, ab, ac, bc, abc, total=None):
    """Regions of a three-set Venn diagram from the totals; every region must be >= 0."""
    r = dict(abc=abc, ab=ab - abc, ac=ac - abc, bc=bc - abc)
    r["a"] = a - r["ab"] - r["ac"] - abc
    r["b"] = b - r["ab"] - r["bc"] - abc
    r["c"] = c - r["ac"] - r["bc"] - abc
    union = sum(r.values())
    if total is not None:
        r["none"] = total - union
    assert all(v >= 0 for v in r.values()), r
    return r, union

S, T, SUB = "Mathematics", "Sets and Venn Diagrams", "Venn diagrams"

# ======================= COMPLEMENTS =======================
U1, A1 = set(range(1, 11)), {2, 3, 5, 7}
q("easy", r"If $U = \lbrace 1, 2, 3, \ldots, 10 \rbrace$ and $A = \lbrace 2, 3, 5, 7 \rbrace$, find $A'$.",
  st(U1 - A1), [st({4, 6, 8, 9, 10}), st(A1), st({1, 4, 6, 8, 10})], "A", r"""
The **complement** $A'$ contains every element of the universal set $U$ that is **not** in $A$.

Go through $1$ to $10$ and leave out $2, 3, 5, 7$:

$A' = \lbrace 1, 4, 6, 8, 9, 10 \rbrace$

**Check:** $n(A) + n(A') = 4 + 6 = 10 = n(U)$ ✓

Option $\lbrace 4, 6, 8, 9, 10 \rbrace$ forgets $1$, which is in $U$ but not in $A$.
""", lambda: U1 - A1 == {1, 4, 6, 8, 9, 10})

q("easy", "If $n(U) = 40$ and $n(A) = 15$, find $n(A')$.",
  "$25$", ["$55$", "$15$", "$40$"], "B", r"""
Every element of $U$ is either in $A$ or in $A'$, never both:

$n(A) + n(A') = n(U)$

$n(A') = 40 - 15 = 25$

Option $55$ adds instead of subtracting.
""", lambda: 40 - 15 == 25)

q("easy", r"If $n(U) = 50$ and $n(A \cap B) = 8$, find $n\big((A \cap B)'\big)$.",
  "$42$", ["$58$", "$8$", "$34$"], "C", r"""
$(A \cap B)'$ is everything in $U$ that is **not** in $A \cap B$:

$n\big((A \cap B)'\big) = n(U) - n(A \cap B) = 50 - 8 = 42$

Option $8$ is $n(A \cap B)$ itself, not its complement.
""", lambda: 50 - 8 == 42)

opts6 = {r"$A \cap B'$": lambda A, B: A & comp(B), r"$A' \cap B$": lambda A, B: comp(A) & B,
         r"$(A \cap B)'$": lambda A, B: comp(A & B), r"$A \cup B'$": lambda A, B: A | comp(B)}
q("easy", "Which set contains exactly the elements that are in $A$ but not in $B$?",
  r"$A \cap B'$", [r"$A' \cap B$", r"$(A \cap B)'$", r"$A \cup B'$"], "D", r"""
"Not in $B$" means "in $B'$". "In $A$ **and** in $B'$" is the intersection:

$A \cap B'$

On a Venn diagram, this is the part of circle $A$ outside circle $B$.

Option $A' \cap B$ is the part of $B$ outside $A$, the other way round. Option $A \cup B'$ also includes everything outside $B$, even elements not in $A$.
""", lambda: [law(f, lambda A, B: A - B) for f in opts6.values()] == [True, False, False, False])

# ======================= SET-BUILDER NOTATION =======================
q("easy", r"List the members of $\lbrace x : 3 < x \le 7, x \in \mathbb{N} \rbrace$.",
  st({x for x in range(1, 20) if 3 < x <= 7}), [st({3, 4, 5, 6, 7}), st({4, 5, 6}), st({3, 4, 5, 6})], "A", r"""
Read it as "the set of natural numbers $x$ such that $x$ is greater than $3$ and less than or equal to $7$".

- $3 < x$: $3$ itself is **not** included.
- $x \le 7$: $7$ **is** included.

So the set is $\lbrace 4, 5, 6, 7 \rbrace$.

Option $\lbrace 3, 4, 5, 6, 7 \rbrace$ includes $3$, but $<$ means "strictly less than". Option $\lbrace 4, 5, 6 \rbrace$ leaves out $7$, but $\le$ means "less than or equal to".
""", lambda: {x for x in range(1, 20) if 3 < x <= 7} == {4, 5, 6, 7})

q("easy", r"List the members of $\lbrace x : -2 \le x < 3, x \in \mathbb{Z} \rbrace$, where $\mathbb{Z}$ is the set of integers.",
  st({x for x in range(-10, 10) if -2 <= x < 3}), [st({-1, 0, 1, 2}), st(range(-2, 4)), st({-2, -1, 1, 2})], "B", r"""
The integers from $-2$ (included, because of $\le$) up to but **not** including $3$:

$\lbrace -2, -1, 0, 1, 2 \rbrace$

Option $\lbrace -2, -1, 1, 2 \rbrace$ leaves out $0$, which is an integer. Option $\lbrace -1, 0, 1, 2 \rbrace$ leaves out $-2$, but $\le$ includes it.
""", lambda: {x for x in range(-10, 10) if -2 <= x < 3} == {-2, -1, 0, 1, 2})

N9 = {x for x in range(1, 50) if 2 * x - 1 < 9}
q("medium", r"List the members of $\lbrace x : 2x - 1 < 9, x \in \mathbb{N} \rbrace$, where $\mathbb{N}$ is the set of natural numbers.",
  st(N9), [st(range(1, 6)), st(range(0, 5)), st(range(1, 9))], "D", r"""
Solve the inequality like an equation:

$2x - 1 < 9$

$2x < 10$

$x < 5$

The natural numbers less than $5$ are $1, 2, 3, 4$.

Option $\lbrace 1, 2, 3, 4, 5 \rbrace$ includes $5$, but $2(5) - 1 = 9$, and $9 < 9$ is false. Option $\lbrace 0, 1, 2, 3, 4 \rbrace$ includes $0$, which is not a natural number ($\mathbb{N} = \lbrace 1, 2, 3, \ldots \rbrace$).
""", lambda: N9 == {1, 2, 3, 4})

def builder(lo, lo_in, hi, hi_in):
    text = rf"$\lbrace x : {lo} {'\\le' if lo_in else '<'} x {'\\le' if hi_in else '<'} {hi}, x \in \mathbb{{Z}} \rbrace$"
    members = {x for x in range(-20, 20) if (x >= lo if lo_in else x > lo) and (x <= hi if hi_in else x < hi)}
    return text, members
b10 = [builder(-4, False, 2, False), builder(-3, False, 1, False), builder(-3, True, 1, False), builder(-4, False, 2, True)]
q("medium", r"Which of these describes the set $\lbrace -3, -2, -1, 0, 1 \rbrace$?",
  b10[0][0], [t for t, _ in b10[1:]], "A", r"""
Check which elements each description gives:

- $-4 < x < 2$: integers greater than $-4$ and less than $2$, which is $-3, -2, -1, 0, 1$ ✓
- $-3 < x < 1$: $-2, -1, 0$ (both ends left out)
- $-3 \le x < 1$: $-3, -2, -1, 0$ ($1$ left out)
- $-4 < x \le 2$: $-3, -2, -1, 0, 1, 2$ (includes $2$)

With $<$ at both ends, choose numbers one step outside the set: $-4$ and $2$.
""", lambda: [m == {-3, -2, -1, 0, 1} for _, m in b10] == [True, False, False, False])

def factors(n):
    return {d for d in range(1, n + 1) if n % d == 0}
s11 = {x for x in factors(12) if x > 3}
q("medium", r"If $x \in \mathbb{N}$, list the members of $\lbrace x : x \text{ is a factor of } 12 \rbrace \cap \lbrace x : x > 3 \rbrace$.",
  st(s11), [st({3, 4, 6, 12}), st({1, 2, 3}), st({4, 6})], "B", r"""
- Factors of $12$: $\lbrace 1, 2, 3, 4, 6, 12 \rbrace$
- Natural numbers greater than $3$: $\lbrace 4, 5, 6, 7, \ldots \rbrace$

The intersection keeps the factors of $12$ that are greater than $3$:

$\lbrace 4, 6, 12 \rbrace$

Option $\lbrace 3, 4, 6, 12 \rbrace$ includes $3$, but $x > 3$ leaves $3$ out. Option $\lbrace 4, 6 \rbrace$ forgets that $12$ is a factor of itself.
""", lambda: s11 == {4, 6, 12})

A12 = {x for x in range(-10, 11) if x * x < 20}
q("hard", r"If $A = \lbrace x : x^2 < 20, x \in \mathbb{Z} \rbrace$, find $n(A)$.",
  f"${len(A12)}$", ["$4$", "$5$", "$8$"], "D", r"""
Find the integers whose squares are less than $20$:

- $0^2 = 0$, $1^2 = 1$, $2^2 = 4$, $3^2 = 9$, $4^2 = 16$ are all less than $20$
- $5^2 = 25$ is too big

Negative integers count too, because $(-4)^2 = 16$ and so on:

$A = \lbrace -4, -3, -2, -1, 0, 1, 2, 3, 4 \rbrace$, so $n(A) = 9$

Option $4$ counts only $1, 2, 3, 4$. Option $5$ adds $0$ but forgets the negative integers. Option $8$ forgets $0$.
""", lambda: A12 == set(range(-4, 5)))

# ======================= COMPLEMENTS AND LAWS (medium) =======================
U3, P3, Q3 = set("abcdef"), set("abc"), set("bdf")
q("medium", r"If $U = \lbrace a, b, c, d, e, f \rbrace$, $P = \lbrace a, b, c \rbrace$ and $Q = \lbrace b, d, f \rbrace$, find $(P \cup Q)'$.",
  st("e"), [st("acdef"), st("ef"), st("b")], "A", r"""
**Bracket first:** $P \cup Q = \lbrace a, b, c, d, f \rbrace$

**Complement:** the elements of $U$ not in $P \cup Q$:

$(P \cup Q)' = \lbrace e \rbrace$

Option $\lbrace a, c, d, e, f \rbrace$ is $(P \cap Q)'$. Option $\lbrace b \rbrace$ is $P \cap Q$.
""", lambda: U3 - (P3 | Q3) == {"e"} and U3 - (P3 & Q3) == set("acdef"))

U4 = set(range(1, 13))
A4, B4 = {x for x in U4 if x % 3 == 0}, {x for x in U4 if x % 2 == 0}
q("medium", r"$U = \lbrace 1, 2, 3, \ldots, 12 \rbrace$, $A =$ {multiples of 3} and $B =$ {even numbers}. List $A' \cap B$.",
  st((U4 - A4) & B4), [st(A4 & B4), st((U4 - A4) & (U4 - B4)), st(B4)], "B", r"""
- $A = \lbrace 3, 6, 9, 12 \rbrace$, so $A' = \lbrace 1, 2, 4, 5, 7, 8, 10, 11 \rbrace$
- $B = \lbrace 2, 4, 6, 8, 10, 12 \rbrace$

$A' \cap B$ is the even numbers that are **not** multiples of $3$:

$\lbrace 2, 4, 8, 10 \rbrace$

Option $\lbrace 6, 12 \rbrace$ is $A \cap B$. Option $\lbrace 1, 5, 7, 11 \rbrace$ is $A' \cap B'$, the numbers in neither set.
""", lambda: (U4 - A4) & B4 == {2, 4, 8, 10})

opts5 = {r"$A' \cap B'$": lambda A, B: comp(A) & comp(B), r"$A' \cup B'$": lambda A, B: comp(A) | comp(B),
         r"$A \cap B'$": lambda A, B: A & comp(B), r"$(A \cap B)'$": lambda A, B: comp(A & B)}
q("medium", r"For any two sets $A$ and $B$, which set is always equal to $(A \cup B)'$?",
  r"$A' \cap B'$", [r"$A' \cup B'$", r"$A \cap B'$", r"$(A \cap B)'$"], "C", r"""
$(A \cup B)'$ is everything **outside both** circles: elements that are not in $A$ **and** not in $B$.

"Not in $A$ and not in $B$" is $A' \cap B'$.

**Example:** $U = \lbrace 1, 2, 3, 4, 5 \rbrace$, $A = \lbrace 1, 3 \rbrace$, $B = \lbrace 3, 4 \rbrace$:

- $(A \cup B)' = \lbrace 1, 3, 4 \rbrace' = \lbrace 2, 5 \rbrace$
- $A' \cap B' = \lbrace 2, 4, 5 \rbrace \cap \lbrace 1, 2, 5 \rbrace = \lbrace 2, 5 \rbrace$ ✓

Option $A' \cup B'$ equals $(A \cap B)'$ instead, which is a different set.
""", lambda: [law(f, lambda A, B: comp(A | B)) for f in opts5.values()] == [True, False, False, False]
             and law(lambda A, B: comp(A) | comp(B), lambda A, B: comp(A & B)))

# ======================= VENN DIAGRAM PROBLEMS =======================
q("easy", "In a class of $45$ students, $28$ play football, $20$ play volleyball and $9$ play both. How many students play neither game?",
  "$6$", ["$15$", "$39$", "$3$"], "C", r"""
Fill in the Venn diagram from the middle outwards:

- Both: $9$
- Football only: $28 - 9 = 19$
- Volleyball only: $20 - 9 = 11$

Students who play at least one game: $19 + 9 + 11 = 39$

**Neither:** $45 - 39 = 6$

Option $15$ forgets the $9$ who play both: $45 - 19 - 11$. Option $39$ is the number who play at least one game. Option $3$ comes from $28 + 20 - 45$, which forgets to subtract the $9$ counted twice.
""", lambda: 45 - (28 + 20 - 9) == 6 and 45 - 19 - 11 == 15)

q("easy", "In a group of people, $25$ like rice, $18$ like beans and $10$ like both. How many like rice only?",
  "$15$", ["$8$", "$25$", "$33$"], "D", r"""
The $25$ who like rice include the $10$ who like both. Take those away:

Rice only $= 25 - 10 = 15$

Option $8$ is beans only ($18 - 10$). Option $33$ is the number who like at least one ($15 + 10 + 8$).
""", lambda: 25 - 10 == 15 and 18 - 10 == 8 and 15 + 10 + 8 == 33)

q("medium", "In a class of $50$ students, $32$ offer Literature, $27$ offer Government and $6$ offer neither. How many offer both subjects?",
  "$15$", ["$9$", "$44$", "$17$"], "C", r"""
Let $x$ students offer both. Then:

- Literature only: $32 - x$
- Government only: $27 - x$
- Neither: $6$

All the regions add up to the class:

$(32 - x) + x + (27 - x) + 6 = 50$

$65 - x = 50$, so $x = 15$

Option $9$ forgets the $6$ who offer neither: $32 + 27 - 50 = 9$. Option $44$ is the number who offer at least one subject. Option $17$ is Literature only.
""", lambda: (lambda x: (32 - x) + x + (27 - x) + 6 == 50)(15) and 32 + 27 - 50 == 9)

q("medium", r"In a Venn diagram, $n(A \cap B') = 2x$, $n(A \cap B) = 5$, $n(A' \cap B) = x + 3$ and $n(A \cup B)' = 4$. If $n(U) = 39$, find $x$.",
  "$9$", ["$27$", "$13$", "$10$"], "D", r"""
The four regions are $A$ only, both, $B$ only and outside both. They add up to $n(U)$:

$2x + 5 + (x + 3) + 4 = 39$

$3x + 12 = 39$

$3x = 27$, so $x = 9$

**Check:** $18 + 5 + 12 + 4 = 39$ ✓

Option $27$ stops at $3x = 27$. Option $13$ divides $39$ by $3$ without first taking away $12$.
""", lambda: 2 * 9 + 5 + 9 + 3 + 4 == 39)

q("medium", "In a town, $70\\%$ of households have a radio, $55\\%$ have a television and $10\\%$ have neither. What percentage have both?",
  r"$35\%$", [r"$25\%$", r"$15\%$", r"$45\%$"], "A", r"""
Work with percentages as if there were $100$ households.

Households with at least one: $100\% - 10\% = 90\%$

Radio $+$ television counts the "both" group twice:

$70\% + 55\% - \text{both} = 90\%$

$125\% - \text{both} = 90\%$, so both $= 35\%$

Option $25\%$ forgets the $10\%$ with neither: $125\% - 100\%$.
""", lambda: 70 + 55 - (100 - 10) == 35 and 70 + 55 - 100 == 25)

q("medium", "Of $40$ students, $23$ are boys. $15$ students wear glasses, and $6$ of them are girls. How many boys do not wear glasses?",
  "$14$", ["$9$", "$11$", "$25$"], "B", r"""
Use $U$ = the $40$ students, with sets B (boys) and G (wear glasses).

- Boys who wear glasses: $15 - 6 = 9$
- Boys who do not wear glasses: $23 - 9 = 14$

**Check:** girls $= 40 - 23 = 17$; girls without glasses $= 17 - 6 = 11$. Total: $9 + 14 + 6 + 11 = 40$ ✓

Option $9$ is the boys who **do** wear glasses. Option $11$ is the girls without glasses. Option $25$ is everyone without glasses.
""", lambda: 23 - (15 - 6) == 14 and (15 - 6) + 14 + 6 + (40 - 23 - 6) == 40)

q("medium", r"If $n(U) = 60$, $n(A) = 35$, $n(B) = 30$ and $n(A \cap B) = 12$, find $n(A' \cap B')$.",
  "$7$", ["$53$", "$23$", "$18$"], "C", r"""
$A' \cap B'$ is the region outside both circles.

$n(A \cup B) = n(A) + n(B) - n(A \cap B) = 35 + 30 - 12 = 53$

$n(A' \cap B') = n(U) - n(A \cup B) = 60 - 53 = 7$

Option $53$ is $n(A \cup B)$. Options $23$ and $18$ are $A$ only ($35 - 12$) and $B$ only ($30 - 12$).
""", lambda: 60 - (35 + 30 - 12) == 7)

r20, u20 = three_sets(52, 45, 40, 18, 15, 12, 6, total=100)
q("hard", "In a survey of $100$ students, $52$ like Mathematics, $45$ like English and $40$ like Science. $18$ like Mathematics and English, $15$ like Mathematics and Science, $12$ like English and Science, and $6$ like all three. How many like none of the three subjects?",
  f"${r20['none']}$", ["$8$", "$14$", "$0$"], "A", r"""
Fill in the Venn diagram from the centre outwards.

**All three:** $6$

**Exactly two** (take away the $6$ from each pair):

- Mathematics and English only: $18 - 6 = 12$
- Mathematics and Science only: $15 - 6 = 9$
- English and Science only: $12 - 6 = 6$

**Exactly one:**

- Mathematics only: $52 - 12 - 9 - 6 = 25$
- English only: $45 - 12 - 6 - 6 = 21$
- Science only: $40 - 9 - 6 - 6 = 19$

**At least one:** $25 + 21 + 19 + 12 + 9 + 6 + 6 = 98$

**None:** $100 - 98 = 2$

Option $8$ uses $52 + 45 + 40 - 18 - 15 - 12 = 92$, which forgets to add back the $6$ who like all three. Adding the three subjects counts those $6$ students three times, and subtracting the three pairs takes them away three times, so they must be added back once.
""", lambda: r20["none"] == 2 and u20 == 98)

r21, u21 = three_sets(30, 25, 20, 10, 8, 6, 3, total=60)
one21 = r21["a"] + r21["b"] + r21["c"]
q("hard", "Of $60$ traders in a market, $30$ sell yam, $25$ sell rice and $20$ sell beans. $10$ sell yam and rice, $8$ sell yam and beans, $6$ sell rice and beans, and $3$ sell all three. How many traders sell exactly one of these items?",
  f"${one21}$", [f"${u21}$", f"${r21['ab'] + r21['ac'] + r21['bc']}$", "$27$"], "B", r"""
Start with the centre: $3$ sell all three.

**Exactly two:**

- Yam and rice only: $10 - 3 = 7$
- Yam and beans only: $8 - 3 = 5$
- Rice and beans only: $6 - 3 = 3$

**Exactly one:**

- Yam only: $30 - 7 - 5 - 3 = 15$
- Rice only: $25 - 7 - 3 - 3 = 12$
- Beans only: $20 - 5 - 3 - 3 = 9$

Exactly one item: $15 + 12 + 9 = 36$

Option $27$ subtracts the pair totals ($10$, $8$, $6$) without first taking out the $3$ in the centre. Option $54$ is the number selling at least one item, and $15$ is the number selling exactly two.
""", lambda: one21 == 36 and (30 - 10 - 8) + (25 - 10 - 6) + (20 - 8 - 6) == 27)

x22 = next(x for x in range(0, 30) if 25 + 28 + 30 - 10 - 12 - 11 + x == 53)
q("hard", "Each of $53$ students studies at least one of Physics, Chemistry and Biology. $25$ study Physics, $28$ study Chemistry and $30$ study Biology. $10$ study Physics and Chemistry, $12$ study Chemistry and Biology, and $11$ study Physics and Biology. How many study all three?",
  f"${x22}$", ["$0$", "$6$", "$9$"], "A", r"""
Let $x$ study all three. Fill in the diagram in terms of $x$:

- Physics and Chemistry only: $10 - x$
- Chemistry and Biology only: $12 - x$
- Physics and Biology only: $11 - x$
- Physics only: $25 - (10 - x) - (11 - x) - x = 4 + x$
- Chemistry only: $28 - (10 - x) - (12 - x) - x = 6 + x$
- Biology only: $30 - (12 - x) - (11 - x) - x = 7 + x$

Everyone studies at least one subject, so the seven regions add up to $53$:

$(4 + x) + (6 + x) + (7 + x) + (10 - x) + (12 - x) + (11 - x) + x = 53$

$50 + x = 53$, so $x = 3$

**Check:** the regions are $7, 9, 10, 7, 9, 8, 3$, which add up to $53$ ✓
""", lambda: x22 == 3 and three_sets(25, 28, 30, 10, 11, 12, 3)[1] == 53)

y23 = next(y for y in range(0, 50) if 3 * y + 5 + 4 + 6 + 3 == 48)
q("hard", "Each of the $48$ members of a club plays at least one of chess, draughts and ludo. $5$ play all three, $4$ play chess and draughts only, $6$ play draughts and ludo only, and $3$ play chess and ludo only. The numbers who play only chess, only draughts and only ludo are equal. How many members play ludo altogether?",
  f"${y23 + 6 + 3 + 5}$", [f"${y23}$", "$19$", "$21$"], "D", r"""
Let $y$ be the number who play only one game, for each game.

The seven regions add up to $48$:

$3y + 5 + 4 + 6 + 3 = 48$

$3y + 18 = 48$, so $y = 10$

**Ludo altogether** is every region inside the ludo circle:

ludo only $+$ draughts and ludo only $+$ chess and ludo only $+$ all three

$= 10 + 6 + 3 + 5 = 24$

Option $10$ is ludo only. Option $19$ forgets the $5$ who play all three, and $21$ forgets the $3$ who play chess and ludo only.
""", lambda: y23 == 10 and y23 + 6 + 3 + 5 == 24)

both24 = F(3, 5) + F(1, 2) - (1 - F(1, 10))
q("hard", r"In a class, $\frac{3}{5}$ of the students study Yoruba, $\frac{1}{2}$ study Igbo and $\frac{1}{10}$ study neither language. What fraction of the class study both?",
  r"$\frac{1}{5}$", [r"$\frac{1}{10}$", r"$\frac{9}{10}$", r"$\frac{3}{10}$"], "B", r"""
Fraction who study at least one language: $1 - \frac{1}{10} = \frac{9}{10}$

Yoruba $+$ Igbo counts the "both" group twice:

$\frac{3}{5} + \frac{1}{2} - \text{both} = \frac{9}{10}$

$\frac{6}{10} + \frac{5}{10} - \text{both} = \frac{9}{10}$

Both $= \frac{11}{10} - \frac{9}{10} = \frac{2}{10} = \frac{1}{5}$

**Check with $40$ students:** $24$ Yoruba, $20$ Igbo, $4$ neither, so at least one $= 36 = 24 + 20 - 8$, and $8$ is $\frac{1}{5}$ of $40$ ✓

Option $\frac{1}{10}$ forgets the students who study neither: $\frac{11}{10} - 1$. Option $\frac{9}{10}$ is the fraction who study at least one.
""", lambda: both24 == F(1, 5) and F(3, 5) + F(1, 2) - 1 == F(1, 10))

least25 = min(k for k in range(0, 26) if 30 + 25 - k <= 50)
q("hard", "If $n(U) = 50$, $n(A) = 30$ and $n(B) = 25$, what is the least possible value of $n(A \\cap B)$?",
  f"${least25}$", ["$0$", "$25$", "$55$"], "C", r"""
$n(A \cup B) = n(A) + n(B) - n(A \cap B) = 55 - n(A \cap B)$

But $A \cup B$ is inside $U$, so it can have at most $50$ elements:

$55 - n(A \cap B) \le 50$

$n(A \cap B) \ge 5$

So the least possible value is $5$. It happens when every element of $U$ is in $A$ or $B$.

Option $0$ would need $n(A \cup B) = 55$, more than the $50$ elements in $U$. Option $25$ is the **greatest** possible value, when $B \subset A$.
""", lambda: least25 == 5 and max(k for k in range(0, 26) if 30 + 25 - k <= 50 and k <= 25) == 25)

# ---------- checks + write ----------
fail = 0
for i, (diff, stem, opts, letter, expl, check, key) in enumerate(Q, 1):
    if not check():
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
    print(f"  {x[3]} {x[6]:<40} {x[1][:55]}")
