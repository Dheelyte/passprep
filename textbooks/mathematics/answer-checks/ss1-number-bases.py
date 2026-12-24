"""SS1 Number bases questions. Every answer key is checked by code before the CSV is written."""
import csv, sys
from fractions import Fraction as F

def b(s, base):  # integer string in base -> int
    return int(s, base)

def to_base(n, base):
    d = ""
    while n:
        d = str(n % base) + d
        n //= base
    return d or "0"

def frac(s, base):  # "12.2" in base -> Fraction
    whole, _, part = s.partition(".")
    v = F(int(whole, base))
    for i, ch in enumerate(part, 1):
        v += F(int(ch), base**i)
    return v

Q = []  # (difficulty, stem, options, correct_letter, explanation, check)

def q(diff, stem, options, correct, expl, check):
    Q.append((diff, stem, options, correct, expl.strip(), check))

S, T = "Mathematics", "Number and Numeration"

# ---------- EASY ----------
q("easy", "Convert $234_5$ to base ten.", ["69", "59", "64", "79"], "A", r"""
Multiply each digit by its place value (powers of 5), starting from the right:

$2\times5^2 + 3\times5^1 + 4\times5^0 = 50 + 15 + 4 = 69$

**Answer: 69**
""", lambda: b("234", 5) == 69)

q("easy", "Express $47_{10}$ in base two.", ["$111101_2$", "$101111_2$", "$110111_2$", "$101011_2$"], "B", r"""
Divide by 2 repeatedly and record the remainders:

- $47 \div 2 = 23$ r $1$
- $23 \div 2 = 11$ r $1$
- $11 \div 2 = 5$ r $1$
- $5 \div 2 = 2$ r $1$
- $2 \div 2 = 1$ r $0$
- $1 \div 2 = 0$ r $1$

Read the remainders from bottom to top: $101111_2$.

**Check:** $32 + 8 + 4 + 2 + 1 = 47$ ✓
""", lambda: to_base(47, 2) == "101111")

q("easy", "Which of the following is **not** a valid base five number?", ["$1234$", "$4021$", "$3150$", "$2003$"], "C", r"""
In base five, the only digits allowed are $0, 1, 2, 3$ and $4$.

$3150$ contains the digit $5$, so it cannot be a base five number.

**Answer: $3150$**
""", lambda: all(int(c) < 5 for c in "1234" + "4021" + "2003") and "5" in "3150")

q("easy", "Convert $157_8$ to base ten.", ["109", "111", "113", "117"], "B", r"""
Use powers of 8 as place values:

$1\times8^2 + 5\times8^1 + 7\times8^0 = 64 + 40 + 7 = 111$

**Answer: 111**
""", lambda: b("157", 8) == 111)

q("easy", "Express $38_{10}$ in base three.", ["$1102_3$", "$1022_3$", "$1201_3$", "$2011_3$"], "A", r"""
Divide by 3 repeatedly and record the remainders:

- $38 \div 3 = 12$ r $2$
- $12 \div 3 = 4$ r $0$
- $4 \div 3 = 1$ r $1$
- $1 \div 3 = 0$ r $1$

Read the remainders from bottom to top: $1102_3$.

**Check:** $1\times27 + 1\times9 + 0\times3 + 2 = 38$ ✓
""", lambda: to_base(38, 3) == "1102")

q("easy", "Convert $11011_2$ to base ten.", ["25", "26", "27", "29"], "C", r"""
Use powers of 2 as place values, starting from the right:

$1\times2^4 + 1\times2^3 + 0\times2^2 + 1\times2^1 + 1\times2^0$

$= 16 + 8 + 0 + 2 + 1 = 27$

**Answer: 27**
""", lambda: b("11011", 2) == 27)

q("easy", "What is the value, in base ten, of the digit $3$ in $2341_5$?", ["3", "15", "75", "375"], "C", r"""
Place values in base five, from the right, are $5^0 = 1$, $5^1 = 5$, $5^2 = 25$, $5^3 = 125$.

In $2341_5$ the digit $3$ is in the $5^2$ place, so its value is:

$3 \times 25 = 75$

**Answer: 75**
""", lambda: 3 * 5**2 == 75 and "2341"[1] == "3")

q("easy", "Express $100_{10}$ in base eight.", ["$144_8$", "$124_8$", "$410_8$", "$154_8$"], "A", r"""
Divide by 8 repeatedly and record the remainders:

- $100 \div 8 = 12$ r $4$
- $12 \div 8 = 1$ r $4$
- $1 \div 8 = 0$ r $1$

Read the remainders from bottom to top: $144_8$.

**Check:** $1\times64 + 4\times8 + 4 = 100$ ✓

Tip: option C ($410_8$) is the remainders read in the wrong order.
""", lambda: to_base(100, 8) == "144")

# ---------- MEDIUM ----------
q("medium", "Convert $1011101_2$ to base eight.", ["$531_8$", "$153_8$", "$145_8$", "$135_8$"], "D", r"""
**Shortcut:** $8 = 2^3$, so group the binary digits in threes, starting from the right:

$1\;011\;101$

- $1_2 = 1$
- $011_2 = 3$
- $101_2 = 5$

So $1011101_2 = 135_8$.

**Check:** $1011101_2 = 64 + 16 + 8 + 4 + 1 = 93$ and $135_8 = 64 + 24 + 5 = 93$ ✓
""", lambda: to_base(b("1011101", 2), 8) == "135")

q("medium", "Convert $345_6$ to base four.", ["$2102_4$", "$2021_4$", "$2201_4$", "$1221_4$"], "B", r"""
**Step 1: change to base ten.**

$3\times36 + 4\times6 + 5 = 108 + 24 + 5 = 137$

**Step 2: change 137 to base four.**

- $137 \div 4 = 34$ r $1$
- $34 \div 4 = 8$ r $2$
- $8 \div 4 = 2$ r $0$
- $2 \div 4 = 0$ r $2$

Reading from bottom to top: $2021_4$.

**Check:** $2\times64 + 0\times16 + 2\times4 + 1 = 137$ ✓
""", lambda: to_base(b("345", 6), 4) == "2021")

q("medium", "Evaluate $1011_2 + 111_2$, giving your answer in base two.", ["$10100_2$", "$11010_2$", "$10010_2$", "$10001_2$"], "C", r"""
Add column by column from the right. In base two, $1 + 1 = 10_2$ (write 0, carry 1).

$$\begin{array}{r} 1011 \\ +\;\;111 \\ \hline 10010 \end{array}$$

- $1 + 1 = 10$: write 0, carry 1
- $1 + 1 + 1 = 11$: write 1, carry 1
- $0 + 1 + 1 = 10$: write 0, carry 1
- $1 + 1 = 10$: write 0, carry 1
- bring down the carry: 1

**Check:** $1011_2 = 11$, $111_2 = 7$, $11 + 7 = 18 = 16 + 2 = 10010_2$ ✓
""", lambda: to_base(b("1011", 2) + b("111", 2), 2) == "10010")

q("medium", "Evaluate $432_5 - 243_5$, giving your answer in base five.", ["$134_5$", "$144_5$", "$234_5$", "$124_5$"], "A", r"""
**Method: change to base ten, subtract, change back.**

$432_5 = 4\times25 + 3\times5 + 2 = 117$

$243_5 = 2\times25 + 4\times5 + 3 = 73$

$117 - 73 = 44$

Change 44 to base five: $44 = 1\times25 + 3\times5 + 4$, so $44 = 134_5$.

**Answer: $134_5$**
""", lambda: to_base(b("432", 5) - b("243", 5), 5) == "134")

q("medium", "Evaluate $23_4 \\times 12_4$, giving your answer in base four.", ["$312_4$", "$1020_4$", "$1102_4$", "$1002_4$"], "D", r"""
**Method: change to base ten, multiply, change back.**

$23_4 = 2\times4 + 3 = 11$

$12_4 = 1\times4 + 2 = 6$

$11 \times 6 = 66$

Change 66 to base four:

- $66 \div 4 = 16$ r $2$
- $16 \div 4 = 4$ r $0$
- $4 \div 4 = 1$ r $0$
- $1 \div 4 = 0$ r $1$

Reading from bottom to top: $1002_4$.

**Check:** $64 + 2 = 66$ ✓
""", lambda: to_base(b("23", 4) * b("12", 4), 4) == "1002")

q("medium", "Find $x$ if $32_x = 23_{10}$.", ["5", "6", "7", "8"], "C", r"""
Expand $32_x$ using place values in base $x$:

$3\times x + 2 = 23$

$3x = 21$

$x = 7$

**Check:** $32_7 = 3\times7 + 2 = 23$ ✓ (and the digits 3 and 2 are both less than 7)
""", lambda: b("32", 7) == 23)

q("medium", "If $2y3_5 = 73_{10}$, find the digit $y$.", ["1", "2", "3", "4"], "D", r"""
Expand using powers of 5:

$2\times25 + y\times5 + 3 = 73$

$50 + 5y + 3 = 73$

$5y = 20$

$y = 4$

**Check:** $243_5 = 50 + 20 + 3 = 73$ ✓
""", lambda: b("243", 5) == 73)

q("medium", "A computer stores the number of students in a school as $1100100_2$. How many students are in the school?", ["100", "98", "104", "96"], "A", r"""
Convert $1100100_2$ to base ten using powers of 2:

$1\times2^6 + 1\times2^5 + 0\times2^4 + 0\times2^3 + 1\times2^2 + 0\times2^1 + 0\times2^0$

$= 64 + 32 + 4 = 100$

**Answer: 100 students**
""", lambda: b("1100100", 2) == 100)

q("medium", "Evaluate $54_8 - 37_8$, giving your answer in base eight.", ["$17_8$", "$15_8$", "$13_8$", "$25_8$"], "B", r"""
Subtract column by column from the right.

- Units: $4 - 7$ is not possible, so borrow 1 eight from the next column: $4 + 8 = 12$, and $12 - 7 = 5$.
- Eights: $5$ became $4$ after borrowing, and $4 - 3 = 1$.

So $54_8 - 37_8 = 15_8$.

**Check:** $54_8 = 44$, $37_8 = 31$, $44 - 31 = 13 = 1\times8 + 5 = 15_8$ ✓

Tip: option C ($13_8$) is the base ten answer, not yet converted to base eight.
""", lambda: to_base(b("54", 8) - b("37", 8), 8) == "15")

q("medium", "Convert $0.101_2$ to base ten.", ["0.625", "0.505", "0.75", "0.375"], "A", r"""
Digits after the point have place values $2^{-1}, 2^{-2}, 2^{-3}, \dots$

$0.101_2 = 1\times\frac{1}{2} + 0\times\frac{1}{4} + 1\times\frac{1}{8}$

$= 0.5 + 0 + 0.125 = 0.625$

**Answer: 0.625**
""", lambda: frac("0.101", 2) == F(5, 8))

q("medium", "Which of the following numbers is the largest?", ["$1111_2$", "$101_4$", "$22_5$", "$16_8$"], "B", r"""
Change each number to base ten:

- $1111_2 = 8 + 4 + 2 + 1 = 15$
- $101_4 = 16 + 0 + 1 = 17$
- $22_5 = 10 + 2 = 12$
- $16_8 = 8 + 6 = 14$

The largest is $17$, which is $101_4$.

**Answer: $101_4$**
""", lambda: max([b("1111", 2), b("101", 4), b("22", 5), b("16", 8)]) == b("101", 4))

# ---------- HARD ----------
q("hard", "Find the base $b$ if $213_b = 58_{10}$.", ["4", "5", "6", "7"], "B", r"""
Expand $213_b$ in powers of $b$:

$2b^2 + b + 3 = 58$

$2b^2 + b - 55 = 0$

Factorise: $(2b + 11)(b - 5) = 0$

So $b = 5$ or $b = -\frac{11}{2}$. A base must be a positive whole number, so $b = 5$.

**Check:** $213_5 = 50 + 5 + 3 = 58$ ✓ (and every digit is less than 5)
""", lambda: b("213", 5) == 58)

q("hard", "Find $x$ if $121_x = 100_{10}$.", ["7", "11", "9", "8"], "C", r"""
Expand $121_x$:

$x^2 + 2x + 1 = 100$

The left side is a perfect square: $(x + 1)^2 = 100$

$x + 1 = 10$ (a base cannot be negative)

$x = 9$

**Check:** $121_9 = 81 + 18 + 1 = 100$ ✓
""", lambda: b("121", 9) == 100)

q("hard", "Evaluate $1101_2 \\times 101_2$, giving your answer in base two.", ["$1000011_2$", "$1100001_2$", "$1001001_2$", "$1000001_2$"], "D", r"""
**Method 1: long multiplication in base two.**

$$\begin{array}{r} 1101 \\ \times\;\;101 \\ \hline 1101 \\ 110100 \\ \hline 1000001 \end{array}$$

Multiplying by 1 copies the number; multiplying by the 1 in the $2^2$ place shifts it two places left. Then add in base two.

**Method 2 (check): via base ten.**

$1101_2 = 13$, $101_2 = 5$, $13 \times 5 = 65 = 64 + 1 = 1000001_2$ ✓
""", lambda: to_base(b("1101", 2) * b("101", 2), 2) == "1000001")

q("hard", "Convert $12.2_3$ to base ten.", ["$5\\frac{2}{3}$", "$5\\frac{1}{3}$", "$5.2$", "$6\\frac{2}{3}$"], "A", r"""
Digits before the point use $3^1, 3^0$; digits after the point use $3^{-1}, 3^{-2}, \dots$

$12.2_3 = 1\times3 + 2\times1 + 2\times\frac{1}{3}$

$= 3 + 2 + \frac{2}{3} = 5\frac{2}{3}$

**Answer: $5\frac{2}{3}$**

Tip: option C ($5.2$) wrongly treats the digit after the point as tenths.
""", lambda: frac("12.2", 3) == F(17, 3))

q("hard", "Evaluate $1210_3 \\div 11_3$, giving your answer in base three.", ["$101_3$", "$120_3$", "$110_3$", "$1010_3$"], "C", r"""
**Method: change to base ten, divide, change back.**

$1210_3 = 1\times27 + 2\times9 + 1\times3 + 0 = 48$

$11_3 = 1\times3 + 1 = 4$

$48 \div 4 = 12$

Change 12 to base three: $12 = 1\times9 + 1\times3 + 0$, so $12 = 110_3$.

**Check:** $110_3 \times 11_3 = 12 \times 4 = 48 = 1210_3$ ✓
""", lambda: b("1210", 3) % b("11", 3) == 0 and to_base(b("1210", 3) // b("11", 3), 3) == "110")

q("hard", "If $25_n + 13_n = 41_n$, find $n$.", ["8", "9", "6", "7"], "D", r"""
Expand each number in base $n$:

$(2n + 5) + (n + 3) = 4n + 1$

$3n + 8 = 4n + 1$

$n = 7$

**Check:** $25_7 = 19$, $13_7 = 10$, $41_7 = 29$, and $19 + 10 = 29$ ✓ (the largest digit, 5, is less than 7)
""", lambda: b("25", 7) + b("13", 7) == b("41", 7))

q("hard", "Convert $0.375_{10}$ to base two.", ["$0.011_2$", "$0.101_2$", "$0.110_2$", "$0.0011_2$"], "A", r"""
For the part after the point, **multiply by 2** repeatedly and record the whole-number parts:

- $0.375 \times 2 = 0.75$ → $0$
- $0.75 \times 2 = 1.5$ → $1$
- $0.5 \times 2 = 1.0$ → $1$ (stop: nothing left after the point)

Read the whole-number parts from **top to bottom**: $0.011_2$.

**Check:** $\frac{1}{4} + \frac{1}{8} = 0.375$ ✓
""", lambda: frac("0.011", 2) == F(3, 8))

# ---------- checks + write ----------
LETTERS = "ABCDE"
fail = 0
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
        w.writerow([S, T, "Number bases", diff, stem, *o, correct, expl, "", "no"])

from collections import Counter
print(f"{len(Q)} questions written to {out}")
print("difficulty:", dict(Counter(x[0] for x in Q)))
print("answers:", dict(sorted(Counter(x[3] for x in Q).items())))
