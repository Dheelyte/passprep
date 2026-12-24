"""SS1 Sets questions (New General Mathematics SS1, Chapter 5: Sets (1)).

Original questions that follow the chapter: well-defined sets, listing elements, n(A), the symbols
in, not in, subset, equal sets (order and repetition don't matter), empty and infinite sets, counting
subsets, union, intersection and disjoint sets. Counting with Venn diagrams is left for Chapter 8.
None copy the book's examples or exercises.

Listed sets are printed from Python sets, so the options show exactly what the checks computed.
Usage: python3 ss1-sets.py <out.csv>
"""
import csv, sys
from itertools import combinations

Q = []  # (difficulty, stem, options, letter, explanation, check, key)

def q(diff, stem, answer, distractors, letter, expl, check):
    opts = list(distractors)
    opts.insert("ABCD".index(letter), answer)
    Q.append((diff, stem, opts, letter, expl.strip(), check, answer))

def st(xs):
    """A set in KaTeX, numbers sorted; letters keep the order given."""
    xs = list(dict.fromkeys(xs))
    if not xs:
        return r"$\varnothing$"
    if all(isinstance(x, int) for x in xs):
        xs = sorted(xs)
    return r"$\lbrace " + ", ".join(map(str, xs)) + r" \rbrace$"

def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n**0.5) + 1))

def factors(n):
    return {d for d in range(1, n + 1) if n % d == 0}

def subsets(s):
    s = list(s)
    return [set(c) for r in range(len(s) + 1) for c in combinations(s, r)]

S, T, SUB = "Mathematics", "Sets and Venn Diagrams", "Types of sets and set notation"

# ======================= DESCRIBING SETS =======================
q("easy", "Which of these sets is **not** well defined?",
  "{good footballers in Nigeria}",
  ["{months of the year with 31 days}", "{prime numbers less than 20}", "{states in Nigeria whose names begin with K}"], "B", r"""
A set is **well defined** when everyone would agree on exactly which things belong to it.

- Months with $31$ days: January, March, May, July, August, October, December. Everyone agrees.
- Prime numbers less than $20$: $2, 3, 5, 7, 11, 13, 17, 19$. Everyone agrees.
- States beginning with K: Kaduna, Kano, Katsina, Kebbi, Kogi, Kwara. Everyone agrees.
- **Good footballers:** people will disagree about who is "good", so this set is not well defined.
""", lambda: [m for m, d in zip(range(12), [31,28,31,30,31,30,31,31,30,31,30,31]) if d == 31] == [0,2,4,6,7,9,11])

prime_set = {n for n in range(11, 30) if is_prime(n)}
q("medium", "List the elements of $A =$ {prime numbers between 10 and 30}.",
  st(prime_set),
  [st({11, 13, 17, 19, 23}), st({11, 13, 17, 19, 21, 23, 29}), st(range(11, 30, 2))], "D", r"""
A prime number has exactly two factors: $1$ and itself. Check the odd numbers from $11$ to $29$:

- Prime: $11, 13, 17, 19, 23, 29$
- Not prime: $15 = 3 \times 5$, $21 = 3 \times 7$, $25 = 5 \times 5$, $27 = 3 \times 9$

$A = \lbrace 11, 13, 17, 19, 23, 29 \rbrace$

Option $\lbrace 11, 13, 17, 19, 21, 23, 29 \rbrace$ includes $21$, which is $3 \times 7$. The longest option lists every odd number, but odd numbers such as $15$ are not prime.
""", lambda: prime_set == {11, 13, 17, 19, 23, 29})

q("easy", "If $P =$ {whole numbers between 4 and 15}, find $n(P)$.",
  "$10$", ["$11$", "$12$", "$9$"], "A", r"""
"Between $4$ and $15$" does not include $4$ or $15$ themselves:

$P = \lbrace 5, 6, 7, 8, 9, 10, 11, 12, 13, 14 \rbrace$

Counting the elements, $n(P) = 10$.

Option $11$ subtracts, $15 - 4 = 11$, which counts one end. Option $12$ includes both $4$ and $15$.
""", lambda: len(range(5, 15)) == 10)

q("easy", "If $L =$ {letters of the word OSOGBO}, find $n(L)$.",
  "$4$", ["$6$", "$5$", "$3$"], "C", r"""
List each letter **once**; a repeated element is counted only once:

$L = \lbrace o, s, g, b \rbrace$

So $n(L) = 4$.

Option $6$ counts every letter in the word, including the three O's.
""", lambda: len(set("OSOGBO")) == 4 and len("OSOGBO") == 6)

M4 = set(range(4, 30, 4))
stmts5 = [("$20 \\in M$", 20 in M4), ("$14 \\in M$", 14 in M4), ("$30 \\in M$", 30 in M4), ("$8 \\notin M$", 8 not in M4)]
q("easy", "If $M =$ {multiples of 4 between 1 and 30}, which statement is true?",
  stmts5[0][0], [s for s, _ in stmts5[1:]], "B", r"""
$M = \lbrace 4, 8, 12, 16, 20, 24, 28 \rbrace$

- $20 \in M$: $20 = 4 \times 5$, so $20$ **is** an element ✓
- $14 \in M$ is false: $14 \div 4 = 3.5$
- $30 \in M$ is false: $30 \div 4 = 7.5$
- $8 \notin M$ is false: $8 = 4 \times 2$ is in $M$

$\in$ means "is an element of" and $\notin$ means "is not an element of".
""", lambda: [t for _, t in stmts5] == [True, False, False, False])

q("easy", "Which of these is an empty set?",
  "{even numbers between 6 and 8}",
  [r"$\lbrace 0 \rbrace$", "{odd numbers between 6 and 8}", "{multiples of 7}"], "D", r"""
The only whole number between $6$ and $8$ is $7$, and $7$ is odd. So there is **no** even number between $6$ and $8$, and the set is empty: $\varnothing$.

- $\lbrace 0 \rbrace$ is **not** empty. It has one element, the number $0$.
- {odd numbers between 6 and 8} $= \lbrace 7 \rbrace$ has one element.
- {multiples of 7} $= \lbrace 7, 14, 21, \ldots \rbrace$ is infinite.
""", lambda: [n for n in range(7, 8) if n % 2 == 0] == [] and [n for n in range(7, 8) if n % 2] == [7])

q("easy", "Write in symbols: \"7 is not an element of set E\".",
  r"$7 \notin E$", [r"$7 \in E$", r"$7 \not\subset E$", r"$\lbrace 7 \rbrace \subset E$"], "A", r"""
- $\in$ means "is an element of"
- $\notin$ means "is **not** an element of"

So "7 is not an element of E" is $7 \notin E$.

$\subset$ and $\not\subset$ compare a **set** with a set, not a single element with a set, so $7 \not\subset E$ is the wrong symbol here.
""", lambda: True)  # checked by hand: notation question

# ======================= UNION AND INTERSECTION =======================
A12, B12 = {2, 4, 6, 8, 10}, {3, 6, 9}
q("easy", r"If $A = \lbrace 2, 4, 6, 8, 10 \rbrace$ and $B = \lbrace 3, 6, 9 \rbrace$, find $A \cup B$.",
  st(A12 | B12), [st(A12 & B12), st(A12 ^ B12), st(A12)], "C", r"""
The **union** $A \cup B$ contains every element that is in $A$, in $B$, or in both. Write each element once:

$A \cup B = \lbrace 2, 3, 4, 6, 8, 9, 10 \rbrace$

Option $\lbrace 6 \rbrace$ is the intersection $A \cap B$, the elements in **both** sets. Option $\lbrace 2, 3, 4, 8, 9, 10 \rbrace$ leaves out $6$ because it is in both sets, but elements in both sets belong to the union too.
""", lambda: A12 | B12 == {2, 3, 4, 6, 8, 9, 10})

P13, Q13 = set("lagos"), set("kano")
q("easy", "If $P =$ {letters of the word LAGOS} and $Q =$ {letters of the word KANO}, find $P \\cap Q$.",
  st("ao"), [st("lagoskn"), st("a"), st("")], "A", r"""
- $P = \lbrace l, a, g, o, s \rbrace$
- $Q = \lbrace k, a, n, o \rbrace$

The **intersection** $P \cap Q$ contains only the letters in **both** words:

$P \cap Q = \lbrace a, o \rbrace$

Option $\lbrace l, a, g, o, s, k, n \rbrace$ is the union $P \cup Q$.
""", lambda: P13 & Q13 == {"a", "o"} and P13 | Q13 == set("lagoskn"))

# ======================= TYPES OF SETS =======================
q("medium", "Which of these sets is infinite?",
  "{fractions between 0 and 1}",
  ["{states in Nigeria}", "{factors of 360}", "{whole numbers less than 1000}"], "C", r"""
An **infinite** set has a never-ending list of elements.

Between $0$ and $1$ there are fractions such as $\frac{1}{2}, \frac{1}{3}, \frac{1}{4}, \ldots, \frac{1}{1000}, \ldots$, and the list never ends. So {fractions between 0 and 1} is infinite.

The other sets are large but **finite**: Nigeria has $36$ states, $360$ has $24$ factors, and there are exactly $1000$ whole numbers less than $1000$ (from $0$ to $999$).
""", lambda: len(factors(360)) == 24 and len(range(0, 1000)) == 1000)

opts8 = {"{factors of 6}": factors(6), "{first four counting numbers}": {1, 2, 3, 4},
         "{even numbers less than 7}": {2, 4, 6}, "{multiples of 6 less than 10}": {6}}
q("medium", r"Which of these sets is equal to $\lbrace 1, 2, 3, 6 \rbrace$?",
  "{factors of 6}", ["{first four counting numbers}", "{even numbers less than 7}", "{multiples of 6 less than 10}"], "B", r"""
Two sets are **equal** when they have exactly the same elements.

- {factors of 6} $= \lbrace 1, 2, 3, 6 \rbrace$ ✓
- {first four counting numbers} $= \lbrace 1, 2, 3, 4 \rbrace$: has $4$ instead of $6$
- {even numbers less than 7} $= \lbrace 2, 4, 6 \rbrace$
- {multiples of 6 less than 10} $= \lbrace 6 \rbrace$

Having the same number of elements is not enough: $\lbrace 1, 2, 3, 4 \rbrace$ also has $4$ elements, but it is not equal to $\lbrace 1, 2, 3, 6 \rbrace$.
""", lambda: [k for k, v in opts8.items() if v == {1, 2, 3, 6}] == ["{factors of 6}"])

stmts22 = [(r"$\lbrace 1, 2, 3 \rbrace = \lbrace 3, 2, 1, 1 \rbrace$", {1, 2, 3} == {3, 2, 1, 1}),
           (r"$\lbrace 1, 2 \rbrace = \lbrace 0, 1, 2 \rbrace$", {1, 2} == {0, 1, 2}),
           (r"$\varnothing = \lbrace 0 \rbrace$", set() == {0}),
           (r"$n(\lbrace 4, 4, 5 \rbrace) = 3$", len({4, 4, 5}) == 3)]
q("medium", "Which statement is true?",
  stmts22[0][0], [s for s, _ in stmts22[1:]], "D", r"""
In a set, the **order** of the elements does not matter, and a repeated element is counted only **once**.

- $\lbrace 3, 2, 1, 1 \rbrace$ has the elements $1, 2, 3$, so it equals $\lbrace 1, 2, 3 \rbrace$ ✓
- $\lbrace 0, 1, 2 \rbrace$ has the extra element $0$, so it is not equal to $\lbrace 1, 2 \rbrace$.
- $\varnothing$ has no elements, but $\lbrace 0 \rbrace$ has one element (the number $0$).
- $\lbrace 4, 4, 5 \rbrace = \lbrace 4, 5 \rbrace$, so $n = 2$, not $3$.
""", lambda: [t for _, t in stmts22] == [True, False, False, False])

# ======================= SUBSETS =======================
q("medium", r"How many subsets does $\lbrace p, q, r, s \rbrace$ have?",
  "$16$", ["$8$", "$15$", "$4$"], "A", r"""
A set with $n$ elements has $2^n$ subsets, because each element is either in a subset or not ($2$ choices each).

With $4$ elements: $2^4 = 16$ subsets. These include the empty set $\varnothing$ and the whole set $\lbrace p, q, r, s \rbrace$.

Option $15$ is the number of **proper** subsets, which leaves out the whole set. Option $8$ is $2 \times 4$, not $2^4$.
""", lambda: len(subsets("pqrs")) == 16)

base10 = {2, 4, 6, 8}
cands10 = [{6, 10}, {4, 8}, set(), {2, 4, 6, 8}]
q("medium", r"Which of these is **not** a subset of $\lbrace 2, 4, 6, 8 \rbrace$?",
  st({6, 10}), [st({4, 8}), st(set()), st({2, 4, 6, 8})], "C", r"""
$X$ is a subset of $Y$ when **every** element of $X$ is also in $Y$.

- $\lbrace 6, 10 \rbrace$: $10$ is not in $\lbrace 2, 4, 6, 8 \rbrace$, so this is **not** a subset ✓
- $\lbrace 4, 8 \rbrace$: both elements are in the set, so it is a subset.
- $\varnothing$ is a subset of every set.
- $\lbrace 2, 4, 6, 8 \rbrace$: every set is a subset of itself (but not a **proper** subset).
""", lambda: [c <= base10 for c in cands10] == [False, True, True, True])

q("medium", r"If $S = \lbrace 3, 5, 7 \rbrace$, which statement is correct?",
  r"$\lbrace 5 \rbrace \subset S$", [r"$5 \subset S$", r"$\lbrace 5 \rbrace \in S$", r"$7 \notin S$"], "B", r"""
- $5$ is an **element** of $S$, so we write $5 \in S$.
- $\lbrace 5 \rbrace$ is a **set** whose only element is in $S$, so it is a subset: $\lbrace 5 \rbrace \subset S$ ✓

$5 \subset S$ is wrong because $5$ is a number, not a set. $\lbrace 5 \rbrace \in S$ is wrong because the elements of $S$ are the numbers $3, 5, 7$, not sets. $7 \notin S$ is false because $7$ is in $S$.
""", lambda: {5} < {3, 5, 7} and 7 in {3, 5, 7})  # notation choices checked by hand

# ======================= DISJOINT, MIXED =======================
N = range(1, 201)
pairs14 = {"{even numbers} and {prime numbers}": ({n for n in N if n % 2 == 0}, {n for n in N if is_prime(n)}),
           "{multiples of 3} and {multiples of 5}": ({n for n in N if n % 3 == 0}, {n for n in N if n % 5 == 0}),
           "{factors of 12} and {factors of 18}": (factors(12), factors(18)),
           "{odd numbers} and {multiples of 4}": ({n for n in N if n % 2}, {n for n in N if n % 4 == 0})}
names14 = list(pairs14)
q("medium", "Which pair of sets is disjoint?",
  names14[3], names14[:3], "D", r"""
Two sets are **disjoint** when they have no elements in common, so their intersection is $\varnothing$.

Every multiple of $4$ is even, so no multiple of $4$ can be odd: {odd numbers} $\cap$ {multiples of 4} $= \varnothing$ ✓

The other pairs share elements:

- $2$ is both even and prime.
- $15, 30, 45, \ldots$ are multiples of both $3$ and $5$.
- $1, 2, 3, 6$ are factors of both $12$ and $18$.
""", lambda: [not (a & b) for a, b in pairs14.values()] == [False, False, False, True])

U15 = set(range(1, 13))
A15, B15 = {n for n in U15 if n % 2 == 0}, {n for n in U15 if n % 3 == 0}
q("medium", r"Given $U = \lbrace 1, 2, 3, \ldots, 12 \rbrace$, $A =$ {even numbers} and $B =$ {multiples of 3}, list $A \cap B$.",
  st(A15 & B15), [st({6}), st(A15 | B15), st(B15)], "A", r"""
Both sets only use elements of the universal set $U$:

- $A = \lbrace 2, 4, 6, 8, 10, 12 \rbrace$
- $B = \lbrace 3, 6, 9, 12 \rbrace$

The elements in **both** are $6$ and $12$:

$A \cap B = \lbrace 6, 12 \rbrace$

Option $\lbrace 6 \rbrace$ misses $12$, which is also even and a multiple of $3$. Option $\lbrace 2, 3, 4, 6, 8, 9, 10, 12 \rbrace$ is the union.
""", lambda: A15 & B15 == {6, 12})

A16, B16 = factors(12), factors(18)
q("medium", "If $A =$ {factors of 12} and $B =$ {factors of 18}, find $n(A \\cup B)$.",
  f"${len(A16 | B16)}$", [f"${len(A16) + len(B16)}$", f"${len(A16 & B16)}$", "$7$"], "C", r"""
- $A = \lbrace 1, 2, 3, 4, 6, 12 \rbrace$
- $B = \lbrace 1, 2, 3, 6, 9, 18 \rbrace$

$A \cup B = \lbrace 1, 2, 3, 4, 6, 9, 12, 18 \rbrace$, so $n(A \cup B) = 8$.

Option $12$ adds $n(A) + n(B) = 6 + 6$, which counts the common elements $1, 2, 3, 6$ twice. Option $4$ is $n(A \cap B)$.
""", lambda: len(A16 | B16) == 8 and len(A16) + len(B16) == 12 and len(A16 & B16) == 4)

U24 = range(1, 16)
found24 = [a for a in U24 if a % 2 == 0 and a % 3 == 0 and a > 7]
q("medium", r"Given $U = \lbrace 1, 2, 3, \ldots, 15 \rbrace$, $E =$ {even numbers}, $T =$ {multiples of 3} and $G =$ {numbers greater than 7}. If $a \in E$, $a \in T$ and $a \in G$, find $a$.",
  "$12$", ["$6$", "$9$", "$14$"], "B", r"""
$a$ must be in all three sets at once.

- $E \cap T$: even multiples of $3$ in $U$ are $6$ and $12$.
- Of these, only $12$ is greater than $7$.

So $a = 12$.

$6$ is not greater than $7$. $9$ is not even. $14$ is not a multiple of $3$.
""", lambda: found24 == [12])

# ======================= HARD =======================
X17, Y17, Z17 = {1, 2, 3, 4, 5}, {4, 5, 6, 7}, {1, 3, 5, 7, 9}
q("hard", r"If $X = \lbrace 1, 2, 3, 4, 5 \rbrace$, $Y = \lbrace 4, 5, 6, 7 \rbrace$ and $Z = \lbrace 1, 3, 5, 7, 9 \rbrace$, find $X \cap (Y \cup Z)$.",
  st(X17 & (Y17 | Z17)), [st((X17 & Y17) | Z17), st(X17 & Y17 & Z17), st(X17 | (Y17 & Z17))], "D", r"""
Work out the bracket first:

$Y \cup Z = \lbrace 1, 3, 4, 5, 6, 7, 9 \rbrace$

Then intersect with $X$, keeping only the elements also in $X = \lbrace 1, 2, 3, 4, 5 \rbrace$:

$X \cap (Y \cup Z) = \lbrace 1, 3, 4, 5 \rbrace$

Option $\lbrace 1, 3, 4, 5, 7, 9 \rbrace$ is $(X \cap Y) \cup Z$: it ignores the bracket. Option $\lbrace 5 \rbrace$ is $X \cap Y \cap Z$.
""", lambda: X17 & (Y17 | Z17) == {1, 3, 4, 5})

A18, B18, C18 = {2, 3, 5}, {3, 4, 5, 6}, {5, 6, 7}
q("hard", r"If $A = \lbrace 2, 3, 5 \rbrace$, $B = \lbrace 3, 4, 5, 6 \rbrace$ and $C = \lbrace 5, 6, 7 \rbrace$, find $(A \cup B) \cap C$.",
  st((A18 | B18) & C18), [st(A18 | (B18 & C18)), st(A18 & B18 & C18), st(A18 | B18 | C18)], "A", r"""
Bracket first:

$A \cup B = \lbrace 2, 3, 4, 5, 6 \rbrace$

Now keep only the elements that are also in $C = \lbrace 5, 6, 7 \rbrace$:

$(A \cup B) \cap C = \lbrace 5, 6 \rbrace$

Option $\lbrace 2, 3, 5, 6 \rbrace$ is $A \cup (B \cap C)$: the brackets have moved, which changes the answer. Option $\lbrace 5 \rbrace$ is $A \cap B \cap C$.
""", lambda: (A18 | B18) & C18 == {5, 6})

U20 = range(1, 21)
P20, Q20 = {n for n in U20 if is_prime(n)}, {n for n in U20 if n % 2}
q("hard", r"Given $U = \lbrace 1, 2, 3, \ldots, 20 \rbrace$, $P =$ {prime numbers} and $Q =$ {odd numbers}, find $n(Q) - n(P \cap Q)$.",
  f"${len(Q20) - len(P20 & Q20)}$", ["$2$", f"${len(P20 & Q20)}$", f"${len(Q20)}$"], "C", r"""
- $Q = \lbrace 1, 3, 5, 7, 9, 11, 13, 15, 17, 19 \rbrace$, so $n(Q) = 10$.
- $P \cap Q$ is the odd primes: $\lbrace 3, 5, 7, 11, 13, 17, 19 \rbrace$, so $n(P \cap Q) = 7$.

$n(Q) - n(P \cap Q) = 10 - 7 = 3$

These are the odd numbers that are not prime: $1, 9, 15$.

Option $2$ counts $1$ as a prime number. It is not: a prime has exactly two factors, and $1$ has only one.
""", lambda: len(Q20) - len(P20 & Q20) == 3 and sorted(Q20 - P20) == [1, 9, 15])

M19 = [x for x in range(0, 100) if 3 < 2 * x - 1 <= 15]
q("hard", "If $M =$ {whole numbers $x$ such that $3 < 2x - 1 \\le 15$}, find $n(M)$.",
  f"${len(M19)}$", ["$7$", "$5$", "$8$"], "B", r"""
Solve each side for $x$:

- $2x - 1 > 3$ gives $2x > 4$, so $x > 2$
- $2x - 1 \le 15$ gives $2x \le 16$, so $x \le 8$

So $M = \lbrace 3, 4, 5, 6, 7, 8 \rbrace$ and $n(M) = 6$.

Option $7$ includes $x = 2$, but $2(2) - 1 = 3$, and $3 < 3$ is false. Option $5$ leaves out $x = 8$, but $2(8) - 1 = 15$ and $15 \le 15$ is true.
""", lambda: M19 == [3, 4, 5, 6, 7, 8])

with_a = [s for s in subsets("abcde") if "a" in s]
q("hard", r"How many subsets of $\lbrace a, b, c, d, e \rbrace$ contain the element $a$?",
  f"${len(with_a)}$", ["$32$", "$31$", "$5$"], "D", r"""
Every subset that contains $a$ is $a$ together with a subset of the other four elements $\lbrace b, c, d, e \rbrace$.

$\lbrace b, c, d, e \rbrace$ has $2^4 = 16$ subsets, so there are $16$ subsets that contain $a$.

(The set has $2^5 = 32$ subsets in all; half of them contain $a$ and half do not.)

Option $32$ is the total number of subsets, and $31$ is the number of proper subsets.
""", lambda: len(with_a) == 16 and len(subsets("abcde")) == 32)

n21 = next(n for n in range(1, 20) if 2**n - 1 == 63)
q("hard", "A set has $63$ proper subsets. How many elements does it have?",
  f"${n21}$", ["$5$", "$7$", "$8$"], "A", r"""
A set with $n$ elements has $2^n$ subsets. Every subset except the whole set is a **proper** subset, so there are $2^n - 1$ proper subsets.

$2^n - 1 = 63$

$2^n = 64 = 2^6$

$n = 6$

Option $5$ forgets the $-1$ and tries $2^n = 63$, then takes the nearest power below ($2^5 = 32$).
""", lambda: n21 == 6)

# A ⊂ B with concrete sets confirms the rule
A26, B26 = {1, 2, 3, 4}, set(range(1, 10))
q("hard", "If $A \\subset B$, $n(A) = 4$ and $n(B) = 9$, find $n(A \\cup B)$ and $n(A \\cap B)$.",
  "$9$ and $4$", ["$13$ and $4$", "$9$ and $0$", "$13$ and $0$"], "B", r"""
$A \subset B$ means every element of $A$ is already in $B$.

- **Union:** adding the elements of $A$ to $B$ brings nothing new, so $A \cup B = B$ and $n(A \cup B) = 9$.
- **Intersection:** the elements in both sets are exactly the elements of $A$, so $A \cap B = A$ and $n(A \cap B) = 4$.

**Example:** $A = \lbrace 1, 2, 3, 4 \rbrace$ and $B = \lbrace 1, 2, \ldots, 9 \rbrace$.

Option $13$ adds $4 + 9$, which counts the $4$ shared elements twice.
""", lambda: A26 < B26 and len(A26 | B26) == 9 and len(A26 & B26) == 4)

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
    print(f"  {x[3]} {x[6]:<44} {x[1][:55]}")
