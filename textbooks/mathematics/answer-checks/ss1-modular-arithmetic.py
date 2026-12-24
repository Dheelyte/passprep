"""SS1 Modular arithmetic questions (New General Mathematics SS1, Chapter 20).

Original questions that follow the chapter's order and methods; none copy its examples or exercises.
Every answer key is checked by code before the CSV is written.
Usage: python3 ss1-modular-arithmetic.py <out.csv>
"""
import csv, sys, datetime
from math import lcm

DAYS = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
MARKETS = ["Eke", "Orie", "Afor", "Nkwo"]

def sols(n, f):  # all x in 0..n-1 with f(x) true
    return [x for x in range(n) if f(x)]

Q = []  # (difficulty, stem, options, correct_letter, explanation, check)

def q(diff, stem, options, correct, expl, check):
    Q.append((diff, stem, options, correct, expl.strip(), check))

def opt(options, correct):  # the option text of the keyed letter
    return options["ABCDE".index(correct)]

S, T, SUB = "Mathematics", "Number and Numeration", "Modular arithmetic"

# ---------- EASY ----------
q("easy", "Reduce $47$ to its simplest form, modulo $5$.", ["$2$", "$9$", "$7$", "$3$"], "A", r"""
Divide by the modulus and keep the **remainder**:

$47 \div 5 = 9$ remainder $2$

So $47 = 2 \pmod{5}$.

Option $9$ is the quotient, not the remainder.

**Check:** $5 \times 9 + 2 = 47$ ✓
""", lambda: 47 % 5 == 2)

q("easy", "Reduce $100$ to its simplest form, modulo $7$.", ["$14$", "$2$", "$3$", "$5$"], "B", r"""
$100 \div 7 = 14$ remainder $2$

So $100 = 2 \pmod{7}$.

**Check:** $7 \times 14 + 2 = 98 + 2 = 100$ ✓
""", lambda: 100 % 7 == 2)

q("easy", r"Evaluate $9 \oplus 8 \pmod{6}$.", ["$17$", "$3$", "$5$", "$2$"], "C", r"""
Add as usual, then reduce modulo $6$:

$9 + 8 = 17 = 6 \times 2 + 5$

So $9 \oplus 8 = 5 \pmod{6}$.

**Shortcut:** reduce first. $9 = 3$ and $8 = 2 \pmod{6}$, so $3 + 2 = 5$ ✓
""", lambda: (9 + 8) % 6 == 5)

q("easy", r"Which set contains numbers that are **all** equal to $3 \pmod{5}$?",
  [r"$6,\ 9,\ 12$", r"$3,\ 15,\ 35$", r"$13,\ 18,\ 25$", r"$8,\ 13,\ 23$"], "D", r"""
A number equals $3 \pmod{5}$ when it leaves remainder $3$ after dividing by $5$.

- $8 = 5 + 3$ → remainder $3$
- $13 = 10 + 3$ → remainder $3$
- $23 = 20 + 3$ → remainder $3$

The other sets fail: $6,\ 9,\ 12$ are multiples of $3$ (remainders $1, 4, 2$); $15$ and $35$ leave remainder $0$; $25$ leaves remainder $0$.

**Answer: $8,\ 13,\ 23$**
""", lambda: all(x % 5 == 3 for x in (8, 13, 23))
    and not all(x % 5 == 3 for x in (6, 9, 12))
    and not all(x % 5 == 3 for x in (3, 15, 35))
    and not all(x % 5 == 3 for x in (13, 18, 25)))

q("easy", "In arithmetic modulo $6$, every whole number can be reduced to one of which numbers?",
  ["$0, 1, 2, 3, 4, 5$", "$1, 2, 3, 4, 5, 6$", "$0, 1, 2, 3, 4, 5, 6$", "$1, 2, 3, 4, 5$"], "A", r"""
The remainder after dividing by $6$ can only be $0, 1, 2, 3, 4$ or $5$.

$6$ itself leaves remainder $0$ ($6 = 6 \times 1 + 0$), so $6$ is **not** in the list.

In modulo $n$, the numbers are $0, 1, 2, \dots, n - 1$.
""", lambda: sorted({x % 6 for x in range(200)}) == [0, 1, 2, 3, 4, 5])

q("easy", "Use the code Sunday $= 0$, Monday $= 1$, …, Saturday $= 6$. If today is Tuesday, what day will it be in $25$ days' time?",
  ["Friday", "Sunday", "Saturday", "Thursday"], "C", r"""
Days of the week repeat every $7$ days, so work modulo $7$.

Tuesday $= 2$

$2 + 25 = 27 = 7 \times 3 + 6$

$6$ is the code for **Saturday**.

**Check:** $25 = 21 + 4$. After $21$ days (3 weeks) it is Tuesday again, and $4$ more days gives Saturday ✓
""", lambda: DAYS[(2 + 25) % 7] == "Saturday")

q("easy", "The Igbo market week has four days, in this order: Eke, Orie, Afor, Nkwo. If today is Orie, which market day will it be in $30$ days' time?",
  ["Eke", "Orie", "Afor", "Nkwo"], "D", r"""
The market days repeat every $4$ days, so work modulo $4$. Code them Eke $= 0$, Orie $= 1$, Afor $= 2$, Nkwo $= 3$.

Orie $= 1$

$1 + 30 = 31 = 4 \times 7 + 3$

$3$ is the code for **Nkwo**.

**Check:** $28$ days is exactly $7$ market weeks, so day $28$ is Orie again. Two more days: Afor, then Nkwo ✓
""", lambda: MARKETS[(1 + 30) % 4] == "Nkwo")

q("easy", r"Evaluate $11 \otimes 5 \pmod{9}$.", ["$1$", "$7$", "$5$", "$6$"], "A", r"""
Multiply as usual, then reduce modulo $9$:

$11 \times 5 = 55 = 9 \times 6 + 1$

So $11 \otimes 5 = 1 \pmod{9}$.

**Shortcut:** $11 = 2 \pmod{9}$, so $2 \times 5 = 10 = 1 \pmod{9}$ ✓

Option $7$ comes from adding ($2 + 5$) instead of multiplying, and $6$ is the quotient.
""", lambda: (11 * 5) % 9 == 1)

# ---------- MEDIUM ----------
q("medium", r"Find the simplest positive form of $-17 \pmod{5}$.", ["$2$", "$3$", "$-2$", "$4$"], "B", r"""
Write $-17$ as a multiple of $5$ plus a remainder from $0$ to $4$:

$-17 = 5 \times (-4) + 3$

So $-17 = 3 \pmod{5}$.

Option $2$ is the remainder for $+17$, and $-2$ is not positive.

**Check:** $3 - (-17) = 20$, which is a multiple of $5$ ✓
""", lambda: -17 % 5 == 3)

q("medium", r"Evaluate $5 \ominus 9 \pmod{7}$.", ["$4$", "$-4$", "$3$", "$2$"], "C", r"""
$5 - 9 = -4$

Add the modulus to make it positive:

$-4 + 7 = 3$

So $5 \ominus 9 = 3 \pmod{7}$.

**Check:** $9 \oplus 3 = 12 = 5 \pmod{7}$ ✓

The order matters: $9 \ominus 5$ would give $4$.
""", lambda: (5 - 9) % 7 == 3)

q("medium", r"Evaluate $47 \otimes 38 \pmod{5}$.", ["$1$", "$0$", "$4$", "$3$"], "A", r"""
Reduce each number first:

- $47 = 5 \times 9 + 2$, so $47 = 2 \pmod{5}$
- $38 = 5 \times 7 + 3$, so $38 = 3 \pmod{5}$

Then multiply:

$2 \times 3 = 6 = 1 \pmod{5}$

**Check:** $47 \times 38 = 1786 = 5 \times 357 + 1$ ✓

Option $0$ comes from adding $2 + 3$ instead of multiplying.
""", lambda: (47 * 38) % 5 == 1)

q("medium", r"Solve $3x = 2 \pmod{5}$.", ["$x = 3$", "$x = 1$", "$x = 2$", "$x = 4$"], "D", r"""
We need a value of $x$ from $0$ to $4$ where $3x$ leaves remainder $2$ after dividing by $5$.

Try each value:

- $3 \times 1 = 3$
- $3 \times 2 = 6 = 1 \pmod{5}$
- $3 \times 3 = 9 = 4 \pmod{5}$
- $3 \times 4 = 12 = 2 \pmod{5}$ ✓

Or add multiples of $5$ to the right-hand side until it divides by $3$: $2 + 5 + 5 = 12$, so $3x = 12$ and $x = 4$.

**Answer: $x = 4$**
""", lambda: sols(5, lambda x: 3 * x % 5 == 2) == [4])

q("medium", r"Solve $x \oplus 6 = 2 \pmod{8}$.", ["$x = -4$", "$x = 4$", "$x = 8$", "$x = 2$"], "B", r"""
$x = 2 - 6 = -4$

Make it positive by adding $8$:

$-4 + 8 = 4$

So $x = 4 \pmod{8}$. ($-4$ is the same number in modulo $8$, but it is not in simplest positive form.)

**Check:** $4 + 6 = 10 = 8 + 2 = 2 \pmod{8}$ ✓
""", lambda: sols(8, lambda x: (x + 6) % 8 == 2) == [4])

q("medium", "The hour hand of a clock points to $9$. Where will it point $40$ hours later?",
  ["$1$", "$4$", "$5$", "$2$"], "A", r"""
A clock face repeats every $12$ hours, so work modulo $12$.

$9 + 40 = 49 = 12 \times 4 + 1$

The hand points to **1**.

**Check:** $36$ hours is three full turns, so after $36$ hours it is back at $9$. Four more hours: $10, 11, 12, 1$ ✓

Option $4$ forgets to start from $9$ ($40 = 4 \pmod{12}$).
""", lambda: (9 + 40) % 12 == 1)

q("medium", "Use the code Sunday $= 0$, Monday $= 1$, …, Saturday $= 6$. Today is Wednesday. What day was it $45$ days ago?",
  ["Saturday", "Sunday", "Monday", "Wednesday"], "B", r"""
Going back in time means subtracting, modulo $7$.

Wednesday $= 3$

$3 - 45 = -42 = 7 \times (-6) + 0$

$0$ is the code for **Sunday**.

**Check:** $45 = 42 + 3$. Going back $42$ days (6 weeks) gives Wednesday again; $3$ more days back gives Tuesday, Monday, Sunday ✓

Option Saturday comes from counting $45$ days **forward** instead of back.
""", lambda: DAYS[(3 - 45) % 7] == "Sunday")

q("medium", "Which of the following is true in modulo $7$?",
  [r"$6 \otimes 3 = 5$", r"$2 \ominus 5 = 3$", r"$4 \otimes 4 = 3$", r"$5 \oplus 4 = 2$"], "D", r"""
Work out each one in modulo $7$:

- $6 \times 3 = 18 = 14 + 4$, so $6 \otimes 3 = 4$, not $5$ ✗
- $2 - 5 = -3 = -3 + 7 = 4$, so $2 \ominus 5 = 4$, not $3$ ✗ ($3$ is $5 \ominus 2$)
- $4 \times 4 = 16 = 14 + 2$, so $4 \otimes 4 = 2$, not $3$ ✗
- $5 + 4 = 9 = 7 + 2$, so $5 \oplus 4 = 2$ ✓

**Answer: $5 \oplus 4 = 2$**
""", lambda: (6 * 3) % 7 != 5 and (2 - 5) % 7 != 3 and (4 * 4) % 7 != 3 and (5 + 4) % 7 == 2)

q("medium", r"Evaluate $(7 \otimes 8) \ominus 9$ in modulo $5$.", ["$2$", "$1$", "$3$", "$4$"], "A", r"""
Reduce each number first: $7 = 2$, $8 = 3$ and $9 = 4 \pmod{5}$.

**Brackets first:** $7 \otimes 8 = 2 \times 3 = 6 = 1 \pmod{5}$

**Then subtract:** $1 \ominus 4 = 1 - 4 = -3 = -3 + 5 = 2 \pmod{5}$

**Check:** $7 \times 8 - 9 = 47 = 45 + 2 = 2 \pmod{5}$ ✓

Option $1$ stops after the multiplication.
""", lambda: (7 * 8 - 9) % 5 == 2)

q("medium", r"Solve $2x \oplus 3 = 1 \pmod{5}$.", ["$x = 1$", "$x = 3$", "$x = 4$", "$x = 2$"], "C", r"""
**Step 1:** Subtract $3$ from both sides.

$2x = 1 - 3 = -2 = -2 + 5 = 3 \pmod{5}$

**Step 2:** Solve $2x = 3$. Add $5$ to the right-hand side to get an even number:

$2x = 3 + 5 = 8$, so $x = 4$

**Check:** $2 \times 4 + 3 = 11 = 10 + 1 = 1 \pmod{5}$ ✓
""", lambda: sols(5, lambda x: (2 * x + 3) % 5 == 1) == [4])

q("medium", "Ada takes a tablet every $8$ hours. She takes her first tablet at 6 a.m. At what time will she take her $10$th tablet?",
  ["2 p.m.", "10 p.m.", "6 a.m.", "2 a.m."], "C", r"""
Between the 1st and the 10th tablet there are $9$ gaps of $8$ hours:

$9 \times 8 = 72$ hours

A day has $24$ hours, so work modulo $24$, with 6 a.m. as hour $6$:

$6 + 72 = 78 = 24 \times 3 + 6$

Hour $6$ is **6 a.m.** (three days later).

Option 2 p.m. counts $10$ gaps instead of $9$: $6 + 80 = 86 = 14 \pmod{24}$.
""", lambda: (6 + 9 * 8) % 24 == 6 and (6 + 10 * 8) % 24 == 14)

# ---------- HARD ----------
q("hard", r"In modulo $6$, find all the values of $x$ such that $2x = 4$.",
  ["$x = 2$ only", "$x = 2$ or $x = 5$", "$x = 2$ or $x = 4$", "There is no value of $x$"], "B", r"""
Test every value from $0$ to $5$:

$$\begin{array}{c|cccccc} x & 0 & 1 & 2 & 3 & 4 & 5 \\ \hline 2x \pmod{6} & 0 & 2 & 4 & 0 & 2 & 4 \end{array}$$

$2x = 4$ when $x = 2$ **and** when $x = 5$ ($2 \times 5 = 10 = 6 + 4$).

Division in modular arithmetic can give **more than one** value, so you must check them all.
""", lambda: sols(6, lambda x: 2 * x % 6 == 4) == [2, 5])

q("hard", r"Which of these equations has **no** solution in modulo $8$?",
  ["$3x = 5$", "$5x = 1$", "$2x = 6$", "$4x = 6$"], "D", r"""
Check each equation:

- $3x = 5$: $3 \times 7 = 21 = 16 + 5$, so $x = 7$ ✓
- $5x = 1$: $5 \times 5 = 25 = 24 + 1$, so $x = 5$ ✓
- $2x = 6$: $x = 3$ (and also $x = 7$, since $14 = 8 + 6$) ✓
- $4x = 6$: $4x$ can only be $0$ or $4$ in modulo $8$ ($4, 8 = 0, 12 = 4, \dots$), so it can never equal $6$ ✗

**Answer: $4x = 6$**
""", lambda: sols(8, lambda x: 4 * x % 8 == 6) == []
    and sols(8, lambda x: 3 * x % 8 == 5) and sols(8, lambda x: 5 * x % 8 == 1) and sols(8, lambda x: 2 * x % 8 == 6))

q("hard", r"Solve $4x \oplus 3 = 2 \pmod{7}$.", ["$x = 5$", "$x = 2$", "$x = 6$", "$x = 3$"], "A", r"""
**Step 1:** Subtract $3$ from both sides.

$4x = 2 - 3 = -1 = -1 + 7 = 6 \pmod{7}$

**Step 2:** Solve $4x = 6$. Add $7$ to the right-hand side until it divides by $4$:

$6,\ 13,\ 20$ → $4x = 20$, so $x = 5$

**Check:** $4 \times 5 + 3 = 23 = 21 + 2 = 2 \pmod{7}$ ✓
""", lambda: sols(7, lambda x: (4 * x + 3) % 7 == 2) == [5])

q("hard", "1 January 2026 was a Thursday. On which day of the week was 1 March 2026? (2026 is not a leap year.)",
  ["Saturday", "Sunday", "Monday", "Tuesday"], "B", r"""
Count the days from 1 January to 1 March:

$31$ (January) $+ 28$ (February) $= 59$ days

Use the code Sunday $= 0$, …, Saturday $= 6$, so Thursday $= 4$. Work modulo $7$:

$4 + 59 = 63 = 7 \times 9 + 0$

$0$ is the code for **Sunday**.

Option Monday would be right in a leap year, when February has $29$ days.
""", lambda: datetime.date(2026, 1, 1).weekday() == 3 and datetime.date(2026, 3, 1).strftime("%A") == "Sunday"
    and DAYS[(4 + 59) % 7] == "Sunday")

q("hard", r"Find the truth set of $x \otimes x = 2$ in modulo $7$.",
  [r"$\lbrace 3 \rbrace$", r"$\lbrace 2, 5 \rbrace$", r"$\lbrace 3, 4 \rbrace$", "There is no value of $x$"], "C", r"""
Square every value from $0$ to $6$ and reduce modulo $7$:

$$\begin{array}{c|ccccccc} x & 0 & 1 & 2 & 3 & 4 & 5 & 6 \\ \hline x \otimes x & 0 & 1 & 4 & 2 & 2 & 4 & 1 \end{array}$$

$3 \times 3 = 9 = 2$ and $4 \times 4 = 16 = 14 + 2 = 2$

**Truth set: $\lbrace 3, 4 \rbrace$**

Stopping at the first answer, $x = 3$, misses $x = 4$.
""", lambda: sols(7, lambda x: x * x % 7 == 2) == [3, 4])

q("hard", r"Evaluate $\big((-13) \otimes 11\big) \ominus 20$ in modulo $6$.", ["$1$", "$3$", "$4$", "$5$"], "D", r"""
Reduce each number to its simplest positive form first:

- $-13 = 6 \times (-3) + 5$, so $-13 = 5 \pmod{6}$
- $11 = 6 + 5$, so $11 = 5 \pmod{6}$
- $20 = 18 + 2$, so $20 = 2 \pmod{6}$

**Brackets first:** $5 \otimes 5 = 25 = 24 + 1 = 1 \pmod{6}$

**Then subtract:** $1 \ominus 2 = -1 = -1 + 6 = 5 \pmod{6}$

**Check:** $(-13) \times 11 - 20 = -163 = 6 \times (-28) + 5$ ✓
""", lambda: ((-13) * 11 - 20) % 6 == 5)

q("hard", "Today is Monday, and it is also Eke day in the Igbo four-day market week (Eke, Orie, Afor, Nkwo). After how many days will it next be both Monday and Eke?",
  ["$11$", "$28$", "$14$", "$21$"], "B", r"""
- It is Monday again every $7$ days: after $7, 14, 21, 28, \dots$ days.
- It is Eke again every $4$ days: after $4, 8, 12, 16, 20, 24, 28, \dots$ days.

The first number in **both** lists is the LCM of $4$ and $7$:

$\text{LCM}(4, 7) = 28$ days

**Check:** $28 = 0 \pmod{7}$ (Monday) and $28 = 0 \pmod{4}$ (Eke) ✓. $14$ and $21$ are Mondays, but $14 = 2$ and $21 = 1 \pmod{4}$, so they are not Eke.
""", lambda: lcm(4, 7) == 28 and min(d for d in range(1, 100) if d % 7 == 0 and d % 4 == 0) == 28)

# ---------- the keyed option must show the computed answer ----------
n = lambda v: f"${v}$"
x_is = lambda xs: f"$x = {xs[0]}$" if len(xs) == 1 else None
KEYS = {
    1: n(47 % 5), 2: n(100 % 7), 3: n((9 + 8) % 6), 6: DAYS[(2 + 25) % 7], 7: MARKETS[(1 + 30) % 4], 8: n(55 % 9),
    9: n(-17 % 5), 10: n((5 - 9) % 7), 11: n(47 * 38 % 5), 12: x_is(sols(5, lambda x: 3 * x % 5 == 2)),
    13: x_is(sols(8, lambda x: (x + 6) % 8 == 2)), 14: n((9 + 40) % 12), 15: DAYS[(3 - 45) % 7],
    16: r"$5 \oplus 4 = 2$", 17: n((7 * 8 - 9) % 5), 18: x_is(sols(5, lambda x: (2 * x + 3) % 5 == 1)),
    19: f"{(6 + 9 * 8) % 24 % 12 or 12} {'a.m.' if (6 + 9 * 8) % 24 < 12 else 'p.m.'}",
    20: "$x = {}$ or $x = {}$".format(*sols(6, lambda x: 2 * x % 6 == 4)),
    21: "$4x = 6$", 22: x_is(sols(7, lambda x: (4 * x + 3) % 7 == 2)), 23: datetime.date(2026, 3, 1).strftime("%A"),
    24: r"$\lbrace " + ", ".join(map(str, sols(7, lambda x: x * x % 7 == 2))) + r" \rbrace$",
    25: n(((-13) * 11 - 20) % 6), 26: n(lcm(4, 7)),
}

# ---------- checks + write ----------
fail = 0
for i, key in KEYS.items():
    diff, stem, opts, correct, *_ = Q[i - 1]
    if opt(opts, correct) != key:
        print(f"Q{i} keyed option {opt(opts, correct)!r} != computed {key!r}: {stem}"); fail += 1
for i, (diff, stem, opts, correct, expl, check) in enumerate(Q, 1):
    if not check():
        print(f"Q{i} FAILED check: {stem}"); fail += 1
    if len(set(opts)) != len(opts):
        print(f"Q{i} duplicate options"); fail += 1
if fail:
    sys.exit(1)

out = sys.argv[1]
with open(out, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["subject","topic","subtopic","difficulty","question","option_a","option_b","option_c","option_d","option_e","correct","explanation","video_url","video_free"])
    for diff, stem, opts, correct, expl, _ in Q:
        o = opts + [""] * (5 - len(opts))
        w.writerow([S, T, SUB, diff, stem, *o, correct, expl, "", "no"])

from collections import Counter
print(f"{len(Q)} questions written to {out}")
print("difficulty:", dict(Counter(x[0] for x in Q)))
print("answers:", dict(sorted(Counter(x[3] for x in Q).items())))
