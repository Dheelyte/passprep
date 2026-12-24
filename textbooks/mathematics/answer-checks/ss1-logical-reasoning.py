"""SS1 Logical reasoning questions (New General Mathematics SS1, Chapter 9: simple and compound statements).

Original questions that follow the chapter: statements (open, closed, not a statement), negation
(including opposites that are not negations, and double negatives), implication (antecedent,
consequent, "only if", necessary and sufficient), implications shown by Venn diagrams, converse,
the equivalent form ~q => ~p, equivalence, and truth tables for "and" and "or".
None copy the book's examples or exercises.

Symbols: ~ (not), ∧ (and), ∨ (or), => and <=>. The book writes "and" as ∩ and "or" as ∪; the
explanations mention this.

Checks: truth-table questions are evaluated on all four rows; equivalences are tested on every row;
Venn-diagram implications are tested on every pair of sets A ⊆ B (or disjoint sets) in a small
universal set; number equivalences are tested on 1 to 1000. Questions that are about the meaning of
English sentences are marked "checked by hand".
Usage: python3 ss1-logical-reasoning.py <out.csv>
"""
import csv, sys
from itertools import combinations, product

Q = []

def q(diff, stem, answer, distractors, letter, expl, check):
    opts = list(distractors)
    opts.insert("ABCD".index(letter), answer)
    Q.append((diff, stem, opts, letter, expl.strip(), check, answer))

ROWS = list(product([True, False], repeat=2))  # (p, q): TT, TF, FT, FF
imp = lambda a, b: (not a) or b

def equivalent(f, g):
    return all(f(p, q) == g(p, q) for p, q in ROWS)

U = range(5)
SUBSETS = [set(c) for r in range(6) for c in combinations(U, r)]
NESTED = [(a, b) for a in SUBSETS for b in SUBSETS if a <= b]          # A ⊆ B
DISJOINT = [(a, b) for a in SUBSETS for b in SUBSETS if not (a & b)]  # A ∩ B = ∅

def always(models, stmt):
    """stmt(in_a, in_b) holds for every element of every model."""
    return all(stmt(x in a, x in b) for a, b in models for x in U)

S, T, SUB = "Mathematics", "Sets and Venn Diagrams", "Logical reasoning"
HAND = lambda: True  # meaning of English sentences: checked by hand

# ======================= STATEMENTS =======================
q("easy", "Which of these is a statement?",
  "Abuja is the capital of Nigeria.", ["Close the door.", "Who is your teacher?", "What a beautiful day!"], "A", r"""
In logic, a **statement** is a sentence that gives information and can be true or false.

"Abuja is the capital of Nigeria" gives information, and it is true.

The others are not statements: "Close the door" is a command, "Who is your teacher?" is a question, and "What a beautiful day!" is an exclamation. None of them can be called true or false.
""", HAND)

q("easy", "Which of these is an **open** statement?",
  "He is the tallest boy in the class.", ["Lagos is in Nigeria.", "$5 + 3 = 9$", "Come here."], "B", r"""
An **open** statement is about something that is not clearly defined, so we cannot say whether it is true or false. We don't know who "he" is, so "He is the tallest boy in the class" is open.

- "Lagos is in Nigeria" is a **closed** statement (true).
- "$5 + 3 = 9$" is a **closed** statement (false). A false statement is still a statement.
- "Come here" is a command, not a statement.
""", HAND)

q("easy", "What is the negation of the statement \"Ada is a doctor\"?",
  "Ada is not a doctor.", ["Ada is a nurse.", "Ada is not a nurse.", "Ada was a doctor."], "C", r"""
To form the negation, put "not" in the right place (or write "It is false that ..." in front):

"Ada is **not** a doctor."

If the statement is true, its negation is false, and the other way round.

"Ada is a nurse" is not the negation: Ada could be neither a doctor nor a nurse (for example, a teacher), and then both statements would be false.
""", HAND)

q("easy", "What is the negation of the statement \"Bisi does not like rice\"?",
  "Bisi likes rice.", ["Bisi does not like beans.", "Bisi hates rice.", "Bisi does not like rice at all."], "D", r"""
Negating a statement that already contains "not" removes the "not". Two negatives make a positive:

$\sim$(Bisi does not like rice) $=$ Bisi likes rice.

"Bisi hates rice" is stronger than "does not like", so it says the same kind of thing as the original statement; it does not deny it.
""", HAND)

q("easy", "In the implication \"If it rains, then the ground is wet\", which part is the antecedent?",
  "It rains", ["The ground is wet", "If it rains, then the ground is wet", "The ground is not wet"], "A", r"""
In an implication $X \Rightarrow Y$ ("if $X$, then $Y$"):

- $X$, the part after "if", is the **antecedent**: it rains.
- $Y$, the part after "then", is the **consequent**: the ground is wet.

The whole sentence is the implication itself, not one of its parts.
""", HAND)

# ======================= TRUTH TABLES (easy) =======================
rows15 = {"Only when $p$ and $q$ are both true": [True, False, False, False],
          "When at least one of $p$ and $q$ is true": [True, True, True, False],
          "Only when $p$ and $q$ are both false": [False, False, False, True],
          "When exactly one of $p$ and $q$ is true": [False, True, True, False]}
names15 = list(rows15)
q("easy", "When is the compound statement \"$p$ and $q$\" ($p \\land q$) true?",
  names15[0], names15[1:], "B", r"""
A **conjunction** ("and") is true only if **both** parts are true:

- $p$ true, $q$ true: $p \land q$ is **true**
- $p$ true, $q$ false: false
- $p$ false, $q$ true: false
- $p$ false, $q$ false: false

"At least one is true" describes "or" ($p \lor q$), not "and". (The textbook writes $p \land q$ as $p \cap q$, like the intersection of two sets.)
""", lambda: [r == [p and q for p, q in ROWS] for r in rows15.values()] == [True, False, False, False])

p16, q16 = True, False  # p: 3 is odd (true); q: 3 > 5 (false)
opts16 = {r"$p \lor q$": p16 or q16, r"$p \land q$": p16 and q16, r"$\sim p$": not p16, r"$\sim p \lor q$": (not p16) or q16}
q("easy", r'Let $p$ be the statement "$3$ is an odd number" and $q$ be the statement "$3 > 5$". Which of these is true?',
  r"$p \lor q$", [r"$p \land q$", r"$\sim p$", r"$\sim p \lor q$"], "C", r"""
First decide each part: $p$ is **true** ($3$ is odd) and $q$ is **false** ($3$ is not greater than $5$).

- $p \lor q$ (true or false): an "or" statement is true when at least one part is true, so it is **true** ✓
- $p \land q$ (true and false): false, because "and" needs both parts true
- $\sim p$: false, because $p$ is true
- $\sim p \lor q$ (false or false): false
""", lambda: list(opts16.values()) == [True, False, False, False])

q("easy", "The statement \"If a shape is a square, then it has four equal sides\" is true. ABCD is a square. Which conclusion follows?",
  "ABCD has four equal sides.", ["Every shape with four equal sides is a square.", "ABCD has no equal sides.", "ABCD is not a square."], "D", r"""
The implication says: square $\Rightarrow$ four equal sides. We are told the antecedent is true (ABCD **is** a square), so the consequent must be true:

ABCD has four equal sides.

"Every shape with four equal sides is a square" is the **converse** of the given implication. It does not follow, and it is false: a rhombus has four equal sides but need not be a square.
""", lambda: always(NESTED, lambda sq, four: imp(sq, four)))

# ======================= MEDIUM =======================
q("medium", "Which of these is a closed statement that is **false**?",
  "$7$ is an even number.", ["A triangle has three sides.", "$x$ is an odd number.", "Is $7$ an odd number?"], "A", r"""
A **closed** statement is about something clearly defined, so it is definitely true or definitely false.

"$7$ is an even number" is closed, and it is **false** ✓

- "A triangle has three sides" is closed but **true**.
- "$x$ is an odd number" is **open**: we can't say until we know $x$.
- "Is $7$ an odd number?" is a question, not a statement.
""", lambda: 7 % 2 == 1)

nums5 = [x / 4 for x in range(-40, 41)]
opts5 = {r"$x \le 5$": lambda x: x <= 5, r"$x < 5$": lambda x: x < 5, r"$x \ge 5$": lambda x: x >= 5, r"$x \ne 5$": lambda x: x != 5}
q("medium", r'What is the negation of the statement "$x > 5$"?',
  r"$x \le 5$", [r"$x < 5$", r"$x \ge 5$", r"$x \ne 5$"], "B", r"""
The negation of "$x$ is greater than $5$" is "$x$ is **not** greater than $5$". A number that is not greater than $5$ is either less than $5$ **or equal to** $5$:

$\sim(x > 5)$ is $x \le 5$

Option $x < 5$ forgets the case $x = 5$: when $x = 5$, both "$x > 5$" and "$x < 5$" are false, so they cannot be negations of each other.
""", lambda: [all(f(x) == (not x > 5) for x in nums5) for f in opts5.values()] == [True, False, False, False])

q("medium", "In which pair is statement B the negation of statement A?",
  "A: The light is on. B: The light is off.",
  ["A: Tola is tall. B: Tola is short.", "A: The water is hot. B: The water is cold.", "A: Musa came first. B: Musa came last."], "C", r"""
B is the negation of A only if exactly one of them is true in **every** situation.

A light is either on or off; there is no third possibility. So "The light is off" is the negation of "The light is on" ✓

The other pairs are opposites with a middle ground:

- Tola could be of medium height: neither tall nor short.
- Water could be warm: neither hot nor cold.
- Musa could have come second: neither first nor last.

In each of those cases A and B are both false, so B is not the negation of A. The correct negations use "not": "Tola is not tall", and so on.
""", HAND)

q("medium", "What is the converse of the implication \"If a number is divisible by 4, then it is even\"?",
  "If a number is even, then it is divisible by 4.",
  ["If a number is not even, then it is not divisible by 4.", "If a number is not divisible by 4, then it is not even.", "A number is divisible by 4 and it is even."], "D", r"""
The **converse** of $X \Rightarrow Y$ is $Y \Rightarrow X$: swap the antecedent and the consequent.

- $X$: a number is divisible by $4$
- $Y$: it is even

Converse: "If a number is even, then it is divisible by $4$."

Notice that the converse is **false** ($6$ is even but not divisible by $4$), even though the original implication is true. A converse does not always follow from the implication.

Option "If a number is not even, then it is not divisible by 4" is $\sim Y \Rightarrow \sim X$, which is equivalent to the original, not its converse.
""", lambda: all(imp(n % 4 == 0, n % 2 == 0) for n in range(1, 1001)) and not all(imp(n % 2 == 0, n % 4 == 0) for n in range(1, 1001)))

opts10 = {r"$\sim q \Rightarrow \sim p$": lambda p, q: imp(not q, not p), r"$q \Rightarrow p$": lambda p, q: imp(q, p),
          r"$\sim p \Rightarrow \sim q$": lambda p, q: imp(not p, not q), r"$p \Rightarrow \sim q$": lambda p, q: imp(p, not q)}
q("medium", r"Which of these is equivalent to the implication $p \Rightarrow q$?",
  r"$\sim q \Rightarrow \sim p$", [r"$q \Rightarrow p$", r"$\sim p \Rightarrow \sim q$", r"$p \Rightarrow \sim q$"], "A", r"""
If $p \Rightarrow q$ is true, then whenever $q$ is false, $p$ must be false too (otherwise $p$ would be true without $q$). So:

$p \Rightarrow q$ is equivalent to $\sim q \Rightarrow \sim p$

**Example:** "If it is a cow, then it is an animal" is equivalent to "If it is not an animal, then it is not a cow."

Option $q \Rightarrow p$ is the converse ("If it is an animal, then it is a cow"), which is not equivalent. Option $\sim p \Rightarrow \sim q$ ("If it is not a cow, then it is not an animal") is not equivalent either.
""", lambda: [equivalent(f, imp) for f in opts10.values()] == [True, False, False, False])

cols18 = {"F, T, F, F": [False, True, False, False], "T, F, F, F": [True, False, False, False],
          "F, F, T, F": [False, False, True, False], "T, T, T, F": [True, True, True, False]}
names18 = list(cols18)
q("medium", r"In a truth table, the rows for $(p, q)$ are (T, T), (T, F), (F, T) and (F, F), in that order. Which column gives the truth values of $p \land \sim q$?",
  names18[0], names18[1:], "B", r"""
Work out $\sim q$ first, then combine it with $p$ using "and":

- (T, T): $\sim q$ is F, so T and F $=$ **F**
- (T, F): $\sim q$ is T, so T and T $=$ **T**
- (F, T): $\sim q$ is F, so F and F $=$ **F**
- (F, F): $\sim q$ is T, so F and T $=$ **F**

Column: F, T, F, F

Option T, F, F, F is the column for $p \land q$. Option T, T, T, F is the column for $p \lor q$.
""", lambda: [c == [p and not q for p, q in ROWS] for c in cols18.values()] == [True, False, False, False])

ev21 = {"Uche fails Mathematics and fails English.": (False, False), "Uche passes both subjects.": (True, True),
        "Uche passes Mathematics but fails English.": (True, False), "Uche fails Mathematics but passes English.": (False, True)}
names21 = list(ev21)
q("medium", "Consider the statement: \"Either Uche will pass Mathematics or he will pass English, or both.\" In which case is the statement **false**?",
  names21[0], names21[1:], "C", r"""
Let $m$: Uche passes Mathematics, and $e$: Uche passes English. The statement is the **disjunction** $m \lor e$ ("or both" means it is the inclusive "or").

A disjunction is true when **at least one** part is true. It is false only when both parts are false:

Uche fails Mathematics **and** fails English.

(The textbook writes $m \lor e$ as $m \cup e$, like the union of two sets.)
""", lambda: [not (m or e) for m, e in ev21.values()] == [True, False, False, False])

q("medium", "Which statement is equivalent to \"If a triangle is equilateral, then it is isosceles\"?",
  "If a triangle is not isosceles, then it is not equilateral.",
  ["If a triangle is isosceles, then it is equilateral.", "If a triangle is not equilateral, then it is not isosceles.", "Some equilateral triangles are not isosceles."], "D", r"""
An implication $X \Rightarrow Y$ is equivalent to $\sim Y \Rightarrow \sim X$.

- $X$: the triangle is equilateral
- $Y$: the triangle is isosceles

$\sim Y \Rightarrow \sim X$: "If a triangle is not isosceles, then it is not equilateral."

Option "If a triangle is isosceles, then it is equilateral" is the converse, which is false: a triangle with sides $5$, $5$ and $8$ cm is isosceles but not equilateral. Option "If a triangle is not equilateral, then it is not isosceles" is false for the same triangle.
""", lambda: always(NESTED, lambda equi, isos: imp(not isos, not equi)))

q("medium", "Let $p$ be \"Musa is tall\" and $q$ be \"Musa is strong\". Which is the statement \"Musa is tall but not strong\" written in symbols?",
  r"$p \land \sim q$", [r"$\sim p \land q$", r"$p \lor \sim q$", r"$p \Rightarrow \sim q$"], "A", r"""
- "Musa is tall" is $p$.
- "not strong" is $\sim q$.
- "but" joins two facts that are both true, so it means "and": $\land$.

$p \land \sim q$

Option $p \lor \sim q$ uses "or", which would be true even if Musa were short and weak. Option $\sim p \land q$ says Musa is strong but not tall.
""", HAND)

q("medium", "Which implication means the same as \"No lazy student passes the examination\"?",
  "If a student is lazy, then the student does not pass.",
  ["If a student does not pass, then the student is lazy.", "If a student is not lazy, then the student passes.", "If a student passes, then the student is lazy."], "B", r"""
"No lazy student passes" says that being lazy and passing never happen together. So if a student is lazy, that student does not pass:

lazy $\Rightarrow$ does not pass

Option "If a student does not pass, then the student is lazy" is the converse; a hard-working student could still fail. Option "If a student is not lazy, then the student passes" does not follow either: the statement says nothing about students who are not lazy.
""", lambda: always(DISJOINT, lambda lazy, passes: imp(lazy, not passes))
             and not always(DISJOINT, lambda lazy, passes: imp(not passes, lazy))
             and not always(DISJOINT, lambda lazy, passes: imp(not lazy, passes)))

rel26 = {r"$A \cap B = \varnothing$ ($A$ and $B$ are disjoint)": DISJOINT, r"$A \subset B$": NESTED,
         r"$B \subset A$": [(b, a) for a, b in NESTED], r"$A = B$": [(a, a) for a in SUBSETS]}
names26 = list(rel26)
q("medium", r"The implication $x \in A \Rightarrow x \notin B$ is true for every $x$. Which describes sets $A$ and $B$?",
  names26[0], names26[1:], "C", r"""
"If $x$ is in $A$, then $x$ is not in $B$" means no element is in both sets. So $A$ and $B$ do not overlap:

$A \cap B = \varnothing$

On a Venn diagram, the circles for $A$ and $B$ are drawn apart.

If $A \subset B$, every element of $A$ **is** in $B$, which is the implication $x \in A \Rightarrow x \in B$ instead.
""", lambda: [always(m, lambda a, b: imp(a, not b)) for m in rel26.values()] == [True, False, False, False])

# ======================= HARD =======================
opts11 = {"If a person is not a graduate, then the person is not a teacher.": lambda t, g: imp(not g, not t),
          "If a person is a graduate, then the person is a teacher.": lambda t, g: imp(g, t),
          "If a person is not a teacher, then the person is not a graduate.": lambda t, g: imp(not t, not g),
          "No teacher is a graduate.": lambda t, g: imp(t, not g)}
names11 = list(opts11)
q("hard", r"$U =$ {people in Ibadan}, $T =$ {teachers} and $G =$ {graduates}. A Venn diagram shows $T \subset G$. Which statement **must** be true?",
  names11[0], names11[1:], "A", r"""
$T \subset G$ means every teacher is a graduate: teacher $\Rightarrow$ graduate.

An implication is equivalent to $\sim$consequent $\Rightarrow$ $\sim$antecedent, so:

not a graduate $\Rightarrow$ not a teacher ✓

On the diagram: anyone outside circle $G$ is also outside circle $T$, because $T$ is inside $G$.

Option "If a person is a graduate, then the person is a teacher" is the converse. It is not certain: the diagram allows graduates (inside $G$ but outside $T$) who are not teachers.
""", lambda: [always(NESTED, f) for f in opts11.values()] == [True, False, False, False])

q("hard", "The statement \"You can vote only if you are 18 or older\" means the same as which of these?",
  "If you can vote, then you are 18 or older.",
  ["If you are 18 or older, then you can vote.", "If you cannot vote, then you are under 18.", "You can vote if and only if you are under 18."], "B", r"""
"$X$ only if $Y$" means $X \Rightarrow Y$: $X$ can happen only when $Y$ is true.

- $X$: you can vote
- $Y$: you are 18 or older

So the statement is "If you can vote, then you are 18 or older."

Option "If you are 18 or older, then you can vote" is the converse ($Y \Rightarrow X$). It does not follow: being old enough is **necessary** for voting but might not be enough (you may also need to register). Option "If you cannot vote, then you are under 18" is $\sim X \Rightarrow \sim Y$, which does not follow either.
""", HAND)

q("hard", "Every square is a rectangle, but not every rectangle is a square. Being a square is ______ for being a rectangle.",
  "sufficient but not necessary",
  ["necessary but not sufficient", "both necessary and sufficient", "neither necessary nor sufficient"], "D", r"""
The true implication is: square $\Rightarrow$ rectangle.

In $X \Rightarrow Y$, $X$ is **sufficient** for $Y$ (knowing $X$ is enough to be sure of $Y$), and $Y$ is **necessary** for $X$.

- Being a square is **sufficient** for being a rectangle: every square is a rectangle.
- It is **not necessary**: a $2$ cm by $5$ cm rectangle is not a square.

So being a square is sufficient but not necessary. (Being a rectangle is necessary, but not sufficient, for being a square.)
""", HAND)

N = range(1, 1001)
eq14 = {r"$n$ is divisible by $6 \Leftrightarrow n$ is divisible by both $2$ and $3$": lambda n: (n % 6 == 0) == (n % 2 == 0 and n % 3 == 0),
        r"$n$ is divisible by $4 \Leftrightarrow n$ is even": lambda n: (n % 4 == 0) == (n % 2 == 0),
        r"$n$ is prime $\Leftrightarrow n$ is odd": lambda n: (n > 1 and all(n % d for d in range(2, int(n**0.5) + 1))) == (n % 2 == 1),
        r"$n$ ends in $0 \Leftrightarrow n$ is divisible by $5$": lambda n: (n % 10 == 0) == (n % 5 == 0)}
names14 = list(eq14)
q("hard", r"For counting numbers $n$, which of these equivalences is true?",
  names14[0], names14[1:], "A", r"""
$X \Leftrightarrow Y$ is true only if $X \Rightarrow Y$ **and** $Y \Rightarrow X$ are both true.

- Divisible by $6$ $\Rightarrow$ divisible by $2$ and by $3$, because $6 = 2 \times 3$. And a number divisible by both $2$ and $3$ is divisible by $6$, because $2$ and $3$ have no common factor. Both directions hold ✓
- Divisible by $4$ $\Rightarrow$ even is true, but $6$ is even and not divisible by $4$, so the reverse fails.
- $2$ is prime but not odd, and $9$ is odd but not prime.
- $15$ is divisible by $5$ but ends in $5$, not $0$.
""", lambda: [all(f(n) for n in N) for f in eq14.values()] == [True, False, False, False])

opts19 = {r"$\sim p \lor \sim q$": lambda p, q: (not p) or (not q), r"$\sim p \land \sim q$": lambda p, q: (not p) and (not q),
          r"$\sim p \lor q$": lambda p, q: (not p) or q, r"$p \lor q$": lambda p, q: p or q}
q("hard", r"Which of these is equivalent to $\sim (p \land q)$?",
  r"$\sim p \lor \sim q$", [r"$\sim p \land \sim q$", r"$\sim p \lor q$", r"$p \lor q$"], "B", r"""
$p \land q$ is true only when both are true. So $\sim(p \land q)$ is true whenever **at least one** of $p$, $q$ is false:

$\sim(p \land q)$ is equivalent to $\sim p \lor \sim q$

**Truth table** for rows (T, T), (T, F), (F, T), (F, F):

- $\sim(p \land q)$: F, T, T, T
- $\sim p \lor \sim q$: F, T, T, T ✓
- $\sim p \land \sim q$: F, F, F, T ✗

This matches the set rule $(A \cap B)' = A' \cup B'$ from Venn diagrams.
""", lambda: [equivalent(f, lambda p, q: not (p and q)) for f in opts19.values()] == [True, False, False, False])

cases20 = {"$p$ is true and $q$ is false": [(True, False)], "$p$ is false and $q$ is true": [(False, True)],
           "$p$ and $q$ are both false": [(False, False)], "$p$ is false, whatever $q$ is": [(False, True), (False, False)]}
names20 = list(cases20)
q("hard", r"An implication $p \Rightarrow q$ is false in exactly one case. Which case is it?",
  names20[0], names20[1:], "D", r"""
$p \Rightarrow q$ promises: "whenever $p$ is true, $q$ is true". The promise is broken only if $p$ is true and $q$ is **false**.

**Example:** "If it rains, then the match is cancelled."

- It rains and the match is cancelled: promise kept.
- It does not rain: the promise says nothing about this case, so it is not broken, whatever happens to the match.
- It rains but the match goes ahead: promise **broken**. This is the only case where the implication is false.
""", lambda: [all(not imp(p, q) for p, q in c) and sum(not imp(p, q) for p, q in ROWS) == len(c) for c in cases20.values()] == [True, False, False, False])

# Kemi is a graduate; D ⊆ G. Can she be a doctor? Can she be not a doctor?
can_be_doctor = any(x in a for a, b in NESTED for x in U if x in b)
can_be_non_doctor = any(True for a, b in NESTED for x in U if x in b and x not in a)
q("hard", "\"All doctors are graduates\" is true. Kemi is a graduate. Which conclusion is correct?",
  "Kemi may or may not be a doctor.", ["Kemi is a doctor.", "Kemi is not a doctor.", "Kemi is not a graduate."], "C", r"""
"All doctors are graduates" is the implication doctor $\Rightarrow$ graduate. On a Venn diagram, the doctors' circle is inside the graduates' circle.

Kemi is in the graduates' circle, but we are not told whether she is inside the doctors' circle or in the rest of the graduates' circle. Both are possible.

So Kemi may or may not be a doctor.

Option "Kemi is a doctor" uses the converse (graduate $\Rightarrow$ doctor), which does not follow from the statement.
""", lambda: can_be_doctor and can_be_non_doctor)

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
print("checked by hand:", sum(1 for x in Q if x[5] is HAND))
for x in Q:
    print(f"  {x[3]} {'(hand) ' if x[5] is HAND else ''}{x[6][:46]:<46} {x[1][:45]}")
