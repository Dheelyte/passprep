r"""SS2 Valid argument questions (New General Mathematics SS2, Chapter 20).

Original questions that follow the chapter: premises, conclusions, valid arguments and fallacies,
the chain rule, and arguments shown with Venn diagrams.
None copy the book's examples or exercises, and none repeat the SS1 logical reasoning questions.

Checks: see mcq.py. follows() tests a conclusion in every possible case: a "world" is any
non-empty choice of kinds of people or things (each kind is in or out of every set), and x is
the one person or thing that the argument names. A conclusion is valid only if it is true in
every world where all the premises are true.
Usage: python3 ss2-valid-argument.py <out.csv>
"""
import itertools, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mcq import Paper

paper = Paper("Mathematics", "Sets and Venn Diagrams")
def q(diff, *rest, **kw): paper.q(diff, "Logical reasoning", *rest, **kw)

# --- arguments about sets, such as "All A are B" ---
def All(a, b): return lambda w, x: all(b(t) for t in w if a(t))
def No(a, b): return lambda w, x: not any(a(t) and b(t) for t in w)
def Some(a, b): return lambda w, x: any(a(t) and b(t) for t in w)
def Is(a): return lambda w, x: a(x)
def Not(a): return lambda t: not a(t)
A, B, C = (lambda i: lambda t: t[i])(0), (lambda i: lambda t: t[i])(1), (lambda i: lambda t: t[i])(2)
KINDS = list(itertools.product([True, False], repeat=3))
WORLDS = [[k for i, k in enumerate(KINDS) if n >> i & 1] for n in range(1, 256)]
def follows(premises, conclusion):
    return all(conclusion(w, x) for w in WORLDS for x in w if all(p(w, x) for p in premises))

# --- arguments in symbols, tested on every row of a truth table ---
def imp(p, r): return (not p) or r
def proves(premises, conclusion, n=3):
    return all(conclusion(*row) for row in itertools.product([True, False], repeat=n) if all(p(*row) for p in premises))

def only_first(results):
    results = list(results)
    assert results == [True, False, False, False], results

# ======================= EASY =======================
a_, d_ = "The statements that the argument starts from", ["The statement that the argument tries to prove", "An argument that is not valid", "A rule for joining two implications"]
q("easy", "In an argument, what are the **premises**?", a_, d_, "A", r"""
An argument starts from statements that are taken as true. These are the **premises**. The statement that is drawn from them is the **conclusion**.

Option "The statement that the argument tries to prove" is the conclusion. Option "An argument that is not valid" is a fallacy. Option "A rule for joining two implications" is the chain rule.
""", a_, d_, hand=True)

only_first(proves([lambda p, q, r: imp(p, q), lambda p, q, r: imp(q, r)], c) for c in [
    lambda p, q, r: imp(p, r), lambda p, q, r: imp(r, p), lambda p, q, r: imp(q, p), lambda p, q, r: imp(not p, not r)])
a_, d_ = r"$p \Rightarrow r$", [r"$r \Rightarrow p$", r"$q \Rightarrow p$", r"$\sim p \Rightarrow \sim r$"]
q("easy", r"$p \Rightarrow q$ and $q \Rightarrow r$ are both true. Which conclusion follows?", a_, d_, "B", r"""
This is the **chain rule**. The arrows point the same way, so follow them:

$p \Rightarrow q \Rightarrow r$, so $p \Rightarrow r$

Option $r \Rightarrow p$ goes against the arrows; it is the converse of the conclusion. Option $q \Rightarrow p$ is the converse of the first premise. Option $\sim p \Rightarrow \sim r$ doesn't follow, because $r$ may be true for another reason.
""", a_, d_)

only_first(follows([All(A, B), All(B, C)], c) for c in [All(A, C), All(B, A), All(C, B), All(C, A)])
a_, d_ = "All goats need water.", ["All animals are goats.", "Everything that needs water is an animal.", "Only goats need water."]
q("easy", "**Premises:** All goats are animals. All animals need water.\n\nWhich conclusion follows?", a_, d_, "C", r"""
Use the chain rule:

goat $\Rightarrow$ animal $\Rightarrow$ needs water

So all goats need water.

Option "All animals are goats." is the converse of the first premise. Option "Everything that needs water is an animal." is the converse of the second premise; plants need water too. Option "Only goats need water." doesn't follow, because the other animals also need water.
""", a_, d_)

a_, d_ = "An argument that is not valid", ["A statement that is false", "A premise that is false", "The negation of a conclusion"]
q("easy", "What is a **fallacy**?", a_, d_, "D", r"""
In a valid argument, the conclusion must be true whenever all the premises are true. An argument that fails this test is a **fallacy**.

Option "A statement that is false" and option "A premise that is false" are about single statements, not arguments. A valid argument can even have a false premise. Option "The negation of a conclusion" is just the opposite of the conclusion.
""", a_, d_, hand=True)

only_first(follows([No(A, B), Is(B)], c) for c in [Is(Not(A)), Is(A), All(Not(B), A), All(Not(A), B)])
a_, d_ = "Tunde's pet is not a fish.", ["Tunde's pet is a fish.", "Everything without legs is a fish.", "Everything that is not a fish has legs."]
q("easy", "**Premises:** No fish has legs. Tunde's pet has legs.\n\nWhich conclusion follows?", a_, d_, "A", r"""
On a Venn diagram, {fish} and {things with legs} do not overlap. Tunde's pet is in {things with legs}, so it is outside {fish}.

Option "Tunde's pet is a fish." goes against the premises. Option "Everything without legs is a fish." doesn't follow; a snake has no legs. Option "Everything that is not a fish has legs." doesn't follow; a stone is not a fish, and it has no legs.
""", a_, d_)

only_first(proves([lambda p, q: imp(p, q), lambda p, q: not q], c, 2) for c in [
    lambda p, q: not p, lambda p, q: p, lambda p, q: p and q, lambda p, q: p or q])
a_, d_ = "$p$ is false", ["$p$ is true", "$p$ and $q$ are both true", "At least one of $p$ and $q$ is true"]
q("easy", r"$p \Rightarrow q$ is true, but $q$ is false. What follows?", a_, d_, "B", r"""
If $p$ were true, then $q$ would also be true. But $q$ is false, so $p$ must be false.

(This is the rule: if $p \Rightarrow q$, then $\sim q \Rightarrow \sim p$.)

Option "$p$ is true" would make $q$ true. Option "$p$ and $q$ are both true" and option "At least one of $p$ and $q$ is true" can't be right, because $q$ is false and so is $p$.
""", a_, d_)

q("easy", "A truth table is drawn for three statements $p$, $q$ and $r$. How many rows does it need, to show every combination of true and false?",
  "$8$", ["$3$", "$6$", "$9$"], "C", r"""
Each statement can be true or false, which is $2$ ways:

$2 \times 2 \times 2 = 2^3 = 8$ rows

Option $3$ is the number of statements. Option $6$ adds, $2 + 2 + 2$, instead of multiplying. Option $9$ uses $3^2$ instead of $2^3$.
""", len(list(itertools.product("TF", repeat=3))), [3, 2 * 3, 3**2])

table = lambda f: [f(*row) for row in itertools.product([True, False], repeat=2)]
sentence = table(lambda n, h: h == n)
only_first(table(f) == sentence for f in [lambda n, h: imp(n, h) and imp(h, n), lambda n, h: imp(n, h), lambda n, h: imp(h, n), lambda n, h: n and h])
a_, d_ = r"$N \Leftrightarrow H$", [r"$N \Rightarrow H$", r"$H \Rightarrow N$", r"$N \land H$"]
q("easy", "$N$ is the statement \"The number is even\" and $H$ is the statement \"The number is divisible by 2\". Which is the symbol form of \"The number is even **if and only if** it is divisible by 2\"?",
  a_, d_, "D", r"""
"If and only if" means that each statement implies the other: $N \Rightarrow H$ and $H \Rightarrow N$. The two statements are **equivalent**, which is written $N \Leftrightarrow H$.

Option $N \Rightarrow H$ is only "If the number is even, then it is divisible by 2". Option $H \Rightarrow N$ is only the converse of this. Option $N \land H$ means "The number is even **and** it is divisible by 2".
""", a_, d_)

# ======================= MEDIUM =======================
only_first(follows([All(A, B), Some(C, A)], c) for c in [Some(C, B), All(C, B), All(B, A), Some(C, Not(B))])
a_, d_ = "Some people in Kano are trained.", ["All people in Kano are trained.", "All trained people are nurses.", "Some people in Kano are not trained."]
q("medium", "**Premises:** All nurses are trained. Some people in Kano are nurses.\n\nWhich conclusion **must** follow?", a_, d_, "A", r"""
{nurses} is inside {trained people}. The people in Kano who are nurses are therefore trained, so some people in Kano are trained.

Option "All people in Kano are trained." says too much; the premises are only about **some** of the people. Option "All trained people are nurses." is the converse of the first premise. Option "Some people in Kano are not trained." may be true in real life, but the premises don't say anything about the people who are not nurses.
""", a_, d_)

tests = [follows([All(A, B), Is(A)], Is(B)), follows([All(A, B), Is(B)], Is(A)), follows([All(A, B), Is(Not(B))], Is(Not(A))), follows([No(A, B), Is(A)], Is(Not(B)))]
wrong = [i for i, ok in enumerate(tests, 1) if not ok]; assert wrong == [2]
q("medium", "Which of these arguments is a **fallacy**?\n\n- Argument 1: All cats are animals. Tom is a cat. So Tom is an animal.\n- Argument 2: All cats are animals. Rex is an animal. So Rex is a cat.\n- Argument 3: All cats are animals. A stone is not an animal. So a stone is not a cat.\n- Argument 4: No cat is a bird. Tom is a cat. So Tom is not a bird.",
  "Argument 2", ["Argument 1", "Argument 3", "Argument 4"], "B", r"""
{cats} is inside {animals}. Rex is somewhere in {animals}, but Rex may be outside {cats}; Rex could be a dog. The conclusion doesn't have to be true, so Argument 2 is a fallacy.

Option "Argument 1" is valid: Tom is in {cats}, so Tom is in {animals}. Option "Argument 3" is valid: a stone is outside {animals}, so it is outside {cats}. Option "Argument 4" is valid: {cats} and {birds} do not overlap.
""", f"Argument {wrong[0]}", [f"Argument {i}" for i, ok in enumerate(tests, 1) if ok])

only_first(proves([lambda p, q, r: imp(p, q), lambda p, q, r: imp(q, not r)], c) for c in [
    lambda p, q, r: imp(p, not r), lambda p, q, r: imp(p, r), lambda p, q, r: imp(not r, p), lambda p, q, r: imp(not p, r)])
a_, d_ = r"$p \Rightarrow \sim r$", [r"$p \Rightarrow r$", r"$\sim r \Rightarrow p$", r"$\sim p \Rightarrow r$"]
q("medium", r"$p \Rightarrow q$ and $q \Rightarrow \sim r$ are both true. Which conclusion follows?", a_, d_, "C", r"""
Follow the arrows:

$p \Rightarrow q \Rightarrow \sim r$, so $p \Rightarrow \sim r$

Option $p \Rightarrow r$ loses the $\sim$ sign. Option $\sim r \Rightarrow p$ goes against the arrows; it is the converse of the conclusion. Option $\sim p \Rightarrow r$ negates both sides; the premises don't say what happens when $p$ is false.
""", a_, d_)

only_first(follows([All(A, B), Is(Not(B))], c) for c in [Is(Not(A)), Is(A), All(B, A), Some(A, Not(B))])
a_, d_ = "Bola did not finish the course.", ["Bola finished the course.", "Everyone who got a certificate finished the course.", "Some people finished the course but did not get a certificate."]
q("medium", "**Premises:** Everyone who finished the course got a certificate. Bola did not get a certificate.\n\nWhich conclusion follows?", a_, d_, "D", r"""
If Bola had finished the course, Bola would have a certificate. Bola has no certificate, so Bola did not finish the course.

Option "Bola finished the course." goes against the premises. Option "Everyone who got a certificate finished the course." is the converse of the first premise. Option "Some people finished the course but did not get a certificate." says that the first premise is false.
""", a_, d_)

assert not follows([All(A, B), All(C, B)], All(C, A))
a_, d_ = "It is not valid, because other shapes also have four sides.", ["It is valid, because both premises are true.", "It is valid, because every square is a rectangle.", "It is not valid, because the first premise is false."]
q("medium", "**Argument:** All squares have four sides. All rectangles have four sides. Therefore all rectangles are squares.\n\nWhich statement about this argument is correct?", a_, d_, "A", r"""
{squares} and {rectangles} are both inside {shapes with four sides}, but that doesn't put {rectangles} inside {squares}. The conclusion doesn't follow, so the argument is not valid.

Option "It is valid, because both premises are true." forgets that true premises are not enough; the conclusion must **follow** from them. Option "It is valid, because every square is a rectangle." gives a true fact, but the conclusion is the converse of it. Option "It is not valid, because the first premise is false." is wrong, because all squares do have four sides.
""", a_, d_, hand=True)

assert follows([All(A, B), All(C, A)], All(C, B))
a_, d_ = "The argument is valid, but its first premise is false.", ["The argument is a fallacy, because its conclusion is false.", "The argument is valid, so its conclusion must be true.", "The argument is not valid, because its first premise is false."]
q("medium", "**Argument:** All birds live in water. All eagles are birds. Therefore all eagles live in water.\n\nWhich statement about this argument is correct?", a_, d_, "B", r"""
If both premises were true, the conclusion would have to be true: eagle $\Rightarrow$ bird $\Rightarrow$ lives in water. So the argument is **valid**. The conclusion is untrue only because the first premise is untrue.

Option "The argument is a fallacy, because its conclusion is false." and option "The argument is not valid, because its first premise is false." mix up truth and validity. Validity is only about whether the conclusion follows. Option "The argument is valid, so its conclusion must be true." would need all the premises to be true as well.
""", a_, d_, hand=True)

prem = [lambda p, q, r, s: imp(p, q), lambda p, q, r, s: imp(r, s), lambda p, q, r, s: imp(q, r)]
only_first(proves(prem, c, 4) for c in [lambda p, q, r, s: imp(p, s), lambda p, q, r, s: imp(s, p), lambda p, q, r, s: imp(r, q), lambda p, q, r, s: imp(not p, not s)])
a_, d_ = r"$p \Rightarrow s$", [r"$s \Rightarrow p$", r"$r \Rightarrow q$", r"$\sim p \Rightarrow \sim s$"]
q("medium", r"$p \Rightarrow q$, $r \Rightarrow s$ and $q \Rightarrow r$ are all true. Which conclusion follows?", a_, d_, "C", r"""
Put the implications in order, so that each one starts where the one before it ends:

$p \Rightarrow q$, $q \Rightarrow r$, $r \Rightarrow s$

By the chain rule, $p \Rightarrow s$.

Option $s \Rightarrow p$ goes against all the arrows. Option $r \Rightarrow q$ is the converse of one of the premises. Option $\sim p \Rightarrow \sim s$ doesn't follow, because $s$ may be true even when $p$ is false.
""", a_, d_)

only_first(follows([No(A, B), All(C, B)], c) for c in [No(A, C), All(Not(B), A), All(B, C), Some(A, C)])
a_, d_ = "No snake is a bird.", ["Every animal without feathers is a snake.", "Every animal with feathers is a bird.", "Some snakes are birds."]
q("medium", "**Premises:** No snake has feathers. All birds have feathers.\n\nWhich conclusion follows from these premises?", a_, d_, "D", r"""
{birds} is inside {animals with feathers}, and {snakes} is completely outside it. So {snakes} and {birds} do not overlap: no snake is a bird.

Option "Every animal without feathers is a snake." is not in the premises; a goat has no feathers either. Option "Every animal with feathers is a bird." is the converse of the second premise. It may be true in real life, but it doesn't follow from these premises. Option "Some snakes are birds." goes against the premises.
""", a_, d_)

div = lambda k: lambda n: n % k == 0
holds = lambda f, g: all(g(n) for n in range(1, 500) if f(n))
only_first([holds(div(12), div(3)), holds(div(3), div(12)), holds(div(3), div(6)), holds(lambda n: n % 12, lambda n: n % 3 != 0)])
a_, d_ = r"$n$ is divisible by $12 \Rightarrow n$ is divisible by $3$", [r"$n$ is divisible by $3 \Rightarrow n$ is divisible by $12$", r"$n$ is divisible by $3 \Rightarrow n$ is divisible by $6$", r"$n$ is not divisible by $12 \Rightarrow n$ is not divisible by $3$"]
q("medium", "**Premises:**\n\n- $n$ is divisible by $12 \\Rightarrow n$ is divisible by $6$\n- $n$ is divisible by $6 \\Rightarrow n$ is divisible by $3$\n\nWhich conclusion follows?", a_, d_, "A", rf"""
By the chain rule: divisible by $12 \Rightarrow$ divisible by $6 \Rightarrow$ divisible by $3$.

The number $9$ shows that the others are not true. It is divisible by $3$, but not by $6$ or $12$:

- Option "{d_[0]}" is the converse of the conclusion.
- Option "{d_[1]}" is the converse of the second premise.
- Option "{d_[2]}" negates both sides of the conclusion.
""", a_, d_)

col = lambda f: "$" + ", ".join(r"\text{" + "FT"[bool(v)] + "}" for v in table(f)) + "$"
q("medium", r"In a truth table, the rows for $(p, q)$ are (T, T), (T, F), (F, T) and (F, F), in that order. Which column gives the truth values of $p \Rightarrow q$?",
  r"$\text{T}, \text{F}, \text{T}, \text{T}$", [r"$\text{T}, \text{F}, \text{F}, \text{T}$", r"$\text{T}, \text{F}, \text{F}, \text{F}$", r"$\text{T}, \text{T}, \text{T}, \text{F}$"], "B", r"""
An implication $p \Rightarrow q$ is false only when $p$ is true and $q$ is false. That is the **second** row, so the column is $\text{T}, \text{F}, \text{T}, \text{T}$.

When $p$ is false, the implication is not broken, so it counts as true.

Option $\text{T}, \text{F}, \text{F}, \text{T}$ is the column for $p \Leftrightarrow q$. Option $\text{T}, \text{F}, \text{F}, \text{F}$ is the column for $p \land q$. Option $\text{T}, \text{T}, \text{T}, \text{F}$ is the column for $p \lor q$.
""", col(imp), [col(lambda p, q: p == q), col(lambda p, q: p and q), col(lambda p, q: p or q)])

same = lambda w, x: all((t[0] or t[2]) == t[1] for t in w)
only_first(follows([All(A, B), No(B, C)], c) for c in [No(A, C), same, All(C, A), All(B, A)])
a_, d_ = r"$P \cap R = \varnothing$", [r"$P \cup R = Q$", r"$R \subset P$", r"$Q \subset P$"]
q("medium", r"$P$, $Q$ and $R$ are non-empty sets with $P \subset Q$ and $Q \cap R = \varnothing$. Which conclusion follows?", a_, d_, "C", r"""
On a Venn diagram, circle $P$ is inside circle $Q$, and circle $R$ is completely outside circle $Q$. So $P$ and $R$ can't overlap:

$P \cap R = \varnothing$

Option $P \cup R = Q$ can't be right, because $R$ is outside $Q$. Option $R \subset P$ would put $R$ inside $Q$. Option $Q \subset P$ is the converse of the first statement.
""", a_, d_)

# ======================= HARD =======================
only_first(follows([No(A, B), Some(C, A)], c) for c in [Some(C, Not(B)), No(C, B), Some(C, B), All(lambda t: t[2] and not t[0], B)])
a_, d_ = "Some traders do not own a car.", ["No trader owns a car.", "Some traders own a car.", "Every trader who is not a farmer owns a car."]
q("hard", "**Premises:** No farmer in the village owns a car. Some traders in the village are farmers.\n\nWhich conclusion **must** follow?", a_, d_, "D", r"""
Some traders are in {farmers}, and {farmers} does not overlap {car owners}. Those traders do not own a car.

The premises say nothing about the traders who are **not** farmers. They may or may not own cars, so:

- Option "No trader owns a car." says too much.
- Option "Some traders own a car." may be false.
- Option "Every trader who is not a farmer owns a car." may also be false.
""", a_, d_)

only_first(proves([lambda p, q, r: imp(p, q), lambda p, q, r: imp(r, not q)], c) for c in [
    lambda p, q, r: imp(p, not r), lambda p, q, r: imp(p, r), lambda p, q, r: imp(not p, r), lambda p, q, r: imp(not r, p)])
a_, d_ = r"$p \Rightarrow \sim r$", [r"$p \Rightarrow r$", r"$\sim p \Rightarrow r$", r"$\sim r \Rightarrow p$"]
q("hard", r"$p \Rightarrow q$ and $r \Rightarrow \sim q$ are both true. Which conclusion follows?", a_, d_, "A", r"""
The second implication ends in $\sim q$, so it doesn't join on to the first one yet. Rewrite it with the rule "if $x \Rightarrow y$, then $\sim y \Rightarrow \sim x$":

$r \Rightarrow \sim q$ is equivalent to $q \Rightarrow \sim r$

Now use the chain rule: $p \Rightarrow q \Rightarrow \sim r$, so $p \Rightarrow \sim r$.

Option $p \Rightarrow r$ loses the $\sim$ sign; $p$ and $r$ can't both be true. Option $\sim p \Rightarrow r$ and option $\sim r \Rightarrow p$ both fail when $p$ and $r$ are false, which the premises allow.
""", a_, d_)

q("hard", "There are $40$ adults at a meeting. $25$ of them are graduates, $12$ are teachers and $9$ are farmers. All the teachers are graduates, and no graduate is a farmer. How many of the adults are neither graduates nor farmers?",
  "$6$", ["$15$", "$31$", "$19$"], "B", r"""
On a Venn diagram, {teachers} is **inside** {graduates}, and {farmers} is separate from {graduates}. The $12$ teachers are already counted in the $25$ graduates.

Graduates or farmers: $25 + 9 = 34$

Neither: $40 - 34 = 6$

Option $15$ takes away only the graduates. Option $31$ takes away only the farmers. Option $19$ takes away the teachers and the farmers, and forgets the graduates who are not teachers.
""", 40 - (25 + 9), [40 - 25, 40 - 9, 40 - 12 - 9])

only_first(follows([All(A, B), Some(C, Not(B))], c) for c in [Some(C, Not(A)), No(C, A), Some(A, Not(C)), All(lambda t: t[2] and t[1], A)])
a_, d_ = "Some SS2 students are not in the chess club.", ["No SS2 student is in the chess club.", "Some members of the chess club are not in SS2.", "Every SS2 student who offers Physics is in the chess club."]
q("hard", "**Premises:** Every member of the chess club offers Physics. Some SS2 students do not offer Physics.\n\nWhich conclusion **must** follow?", a_, d_, "C", r"""
{chess club} is inside {students who offer Physics}. The SS2 students who do not offer Physics are outside this set, so they are outside {chess club}.

Option "No SS2 student is in the chess club." says too much; the SS2 students who do offer Physics may be in the club. Option "Some members of the chess club are not in SS2." doesn't follow; all the members may be in SS2. Option "Every SS2 student who offers Physics is in the chess club." doesn't follow; offering Physics doesn't make a student a member.
""", a_, d_)

only_first(follows([All(A, B), extra], Is(B)) for extra in [Is(A), All(B, A), Is(Not(A)), Some(B, A)])
a_, d_ = "Ngozi is a dentist.", ["All graduates are dentists.", "Ngozi is not a dentist.", "Some graduates are dentists."]
q("hard", "**Argument:** All dentists are graduates. ______ Therefore Ngozi is a graduate.\n\nWhich premise fills the gap so that the argument is valid?", a_, d_, "D", r"""
With this premise, Ngozi is in {dentists}, which is inside {graduates}. So Ngozi must be a graduate.

Option "All graduates are dentists." and option "Some graduates are dentists." don't say anything about Ngozi. Option "Ngozi is not a dentist." doesn't help; a person who is not a dentist may or may not be a graduate.
""", a_, d_)

prem = [lambda p, q, r: p or q, lambda p, q, r: imp(p, r), lambda p, q, r: imp(q, r)]
only_first(proves(prem, c) for c in [lambda p, q, r: r, lambda p, q, r: p, lambda p, q, r: q, lambda p, q, r: p and q])
a_, d_ = "$r$ is true", ["$p$ is true", "$q$ is true", "$p$ and $q$ are both true"]
q("hard", r"$p \lor q$, $p \Rightarrow r$ and $q \Rightarrow r$ are all true. Which conclusion **must** follow?", a_, d_, "A", r"""
$p \lor q$ is true, so at least one of $p$ and $q$ is true.

- If $p$ is true, then $r$ is true, because $p \Rightarrow r$.
- If $q$ is true, then $r$ is true, because $q \Rightarrow r$.

In every case, $r$ is true.

Option "$p$ is true" fails when only $q$ is true. Option "$q$ is true" fails when only $p$ is true. Option "$p$ and $q$ are both true" fails in both of these cases; $p \lor q$ needs only one of them.
""", a_, d_)

prem = [lambda m, c, h: imp(m, c), lambda m, c, h: imp(c, h), lambda m, c, h: not h]
only_first([proves(prem, lambda m, c, h: not c and not m), proves(prem, lambda m, c, h: m and not c), proves(prem, lambda m, c, h: c and not m),
            not proves(prem, lambda m, c, h: m) and not proves(prem, lambda m, c, h: not m)])
a_, d_ = "The market is open, and it is not Monday.", ["The market is open, but it is Monday.", "The market is closed, but it is not Monday.", "We can't tell whether it is Monday."]
q("hard", "**Premises:** If it is Monday, then the market is closed. If the market is closed, then Amaka stays at home. Today Amaka is not at home.\n\nWhich conclusion follows?", a_, d_, "B", r"""
Work backwards with the rule "if $p \Rightarrow q$, then $\sim q \Rightarrow \sim p$":

- Amaka is not at home, so the market is not closed: it is open.
- The market is not closed, so it is not Monday.

Option "The market is open, but it is Monday." goes against the first premise. Option "The market is closed, but it is not Monday." goes against the second premise, because Amaka would be at home. Option "We can't tell whether it is Monday." stops too early; the second step settles it.
""", a_, d_)

paper.write(sys.argv[1])
