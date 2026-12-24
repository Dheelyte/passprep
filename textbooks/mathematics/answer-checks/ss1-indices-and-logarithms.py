"""SS1 Indices and Logarithms questions (New General Mathematics SS1, Chapter 1).

Original questions that follow the chapter's order and methods; none copy its examples or exercises,
or the questions already in prisma/seed-data/questions.csv.
Every answer key is checked by code, and the keyed option must show the computed answer.
Log values given in questions must equal the true value rounded to 4 d.p. (as in 4-figure tables).
Usage: python3 ss1-indices-and-logarithms.py <out.csv>
"""
import csv, sys
from fractions import Fraction as F
from math import log10, isclose

Q = []  # (subtopic, difficulty, stem, options, correct_letter, explanation, check, key)

def q(sub, diff, stem, options, correct, expl, check, key=None):
    Q.append((sub, diff, stem, options, correct, expl.strip(), check, key))

def lg(x):  # 4-figure table value
    return round(log10(x), 4)

def same(f, g, pts=((2, 3), (3, 5), (1.5, 0.7))):  # two expressions agree at sample points
    return all(isclose(f(*p), g(*p), rel_tol=1e-9) for p in pts)

S, T = "Mathematics", "Number and Numeration"
IND, LOG = "Indices", "Logarithms"

# ======================= INDICES =======================
# ---------- easy ----------
q(IND, "easy", r"Simplify $a^4 \times a^7 \div a^3$.", ["$a^{14}$", "$a^{8}$", "$a^{25}$", "$a^{6}$"], "B", r"""
When multiplying, **add** the indices. When dividing, **subtract** them.

$a^4 \times a^7 \div a^3 = a^{4 + 7 - 3} = a^{8}$

Option $a^{25}$ comes from multiplying $4 \times 7$ before subtracting $3$.
""", lambda: same(lambda a, _: a**4 * a**7 / a**3, lambda a, _: a**8), "$a^{8}$")

q(IND, "easy", r"Evaluate $7^0 + 7^{-1}$.", [r"$\frac{1}{7}$", "$0$", r"$\frac{8}{7}$", "$-6$"], "C", r"""
- Any non-zero number to the power $0$ is $1$: $7^0 = 1$
- A negative index means a reciprocal: $7^{-1} = \frac{1}{7}$

$7^0 + 7^{-1} = 1 + \frac{1}{7} = \frac{8}{7}$

Option $\frac{1}{7}$ treats $7^0$ as $0$.
""", lambda: F(7)**0 + F(7)**-1 == F(8, 7), r"$\frac{8}{7}$")

q(IND, "easy", r"Evaluate $2^{-5}$.", [r"$\frac{1}{32}$", "$-32$", "$-10$", r"$\frac{1}{10}$"], "A", r"""
A negative index means "one over" the positive power:

$2^{-5} = \frac{1}{2^5} = \frac{1}{2 \times 2 \times 2 \times 2 \times 2} = \frac{1}{32}$

A negative index does **not** make the answer negative, so $-32$ is wrong. And $2^5$ means $2$ multiplied by itself $5$ times, not $2 \times 5$.
""", lambda: F(2)**-5 == F(1, 32), r"$\frac{1}{32}$")

q(IND, "easy", r"Simplify $(2p^3)^4$.", ["$8p^{12}$", "$2p^{12}$", "$16p^{7}$", "$16p^{12}$"], "D", r"""
The power outside the bracket applies to **everything** inside:

$(2p^3)^4 = 2^4 \times (p^3)^4 = 16 \times p^{3 \times 4} = 16p^{12}$

Option $2p^{12}$ forgets to raise the $2$ to the power $4$, and $16p^{7}$ adds the indices instead of multiplying them.
""", lambda: same(lambda p, _: (2 * p**3)**4, lambda p, _: 16 * p**12), "$16p^{12}$")

q(IND, "easy", "Express $0.00052$ in standard form.",
  [r"$5.2 \times 10^{-3}$", r"$52 \times 10^{-5}$", r"$5.2 \times 10^{-4}$", r"$5.2 \times 10^{4}$"], "C", r"""
Standard form is $A \times 10^n$ where $1 \le A < 10$.

Move the decimal point to get $A = 5.2$: it moves **4** places to the right.

$0.00052 = 5.2 \times 0.0001 = 5.2 \times 10^{-4}$

$52 \times 10^{-5}$ has the right value, but $52$ is not between $1$ and $10$, so it is not standard form.
""", lambda: isclose(5.2e-4, 0.00052) and isclose(52e-5, 0.00052), r"$5.2 \times 10^{-4}$")

q(IND, "easy", r"Express $3\,080\,000$ in standard form.",
  [r"$3.08 \times 10^{6}$", r"$3.08 \times 10^{5}$", r"$30.8 \times 10^{5}$", r"$3.8 \times 10^{6}$"], "A", r"""
Put the decimal point after the first digit to get $A = 3.08$, then count how many places it moved: **6**.

$3\,080\,000 = 3.08 \times 1\,000\,000 = 3.08 \times 10^{6}$

The zero between $3$ and $8$ must stay, so $3.8 \times 10^6$ is wrong.
""", lambda: 3.08e6 == 3080000, r"$3.08 \times 10^{6}$")

# ---------- medium ----------
q(IND, "medium", r"Evaluate $64^{\frac{2}{3}}$.", ["$4$", "$32$", "$16$", "$4096$"], "C", r"""
$x^{\frac{a}{b}} = (\sqrt[b]{x})^a$: take the root first, then the power.

$64^{\frac{2}{3}} = \left(\sqrt[3]{64}\right)^2 = 4^2 = 16$

**Check:** $16^3 = 4096 = 64^2$ ✓

Option $4$ stops after the cube root, and $4096$ squares without taking the root.
""", lambda: isclose(64 ** (2 / 3), 16), "$16$")

q(IND, "medium", r"Evaluate $\left(\frac{27}{8}\right)^{-\frac{1}{3}}$.",
  [r"$\frac{3}{2}$", r"$\frac{2}{3}$", r"$-\frac{3}{2}$", r"$\frac{8}{27}$"], "B", r"""
**Step 1:** The negative index turns the fraction upside down.

$\left(\frac{27}{8}\right)^{-\frac{1}{3}} = \left(\frac{8}{27}\right)^{\frac{1}{3}}$

**Step 2:** The index $\frac{1}{3}$ means cube root.

$\sqrt[3]{\frac{8}{27}} = \frac{\sqrt[3]{8}}{\sqrt[3]{27}} = \frac{2}{3}$

Option $\frac{3}{2}$ forgets the negative sign in the index.
""", lambda: isclose((27 / 8) ** (-1 / 3), 2 / 3), r"$\frac{2}{3}$")

q(IND, "medium", r"Simplify $\dfrac{12x^5y^{-2}}{4x^{-1}y^{3}}$.",
  [r"$3x^4y$", r"$\frac{3x^4}{y^5}$", r"$8x^6y^5$", r"$\frac{3x^6}{y^5}$"], "D", r"""
Deal with the numbers, then each letter separately:

- Numbers: $12 \div 4 = 3$
- $x$: $x^{5 - (-1)} = x^{6}$
- $y$: $y^{-2 - 3} = y^{-5} = \frac{1}{y^5}$

$\dfrac{12x^5y^{-2}}{4x^{-1}y^{3}} = 3x^6y^{-5} = \frac{3x^6}{y^5}$

Option $\frac{3x^4}{y^5}$ comes from $5 - 1$ instead of $5 - (-1)$.
""", lambda: same(lambda x, y: 12 * x**5 * y**-2 / (4 * x**-1 * y**3), lambda x, y: 3 * x**6 / y**5), r"$\frac{3x^6}{y^5}$")

q(IND, "medium", r"Solve $9^x = 243$.", [r"$\frac{5}{2}$", "$27$", r"$\frac{2}{5}$", "$3$"], "A", r"""
Write both sides as powers of the same number, $3$:

- $9 = 3^2$, so $9^x = (3^2)^x = 3^{2x}$
- $243 = 3^5$

$3^{2x} = 3^5$

Equate the indices: $2x = 5$, so $x = \frac{5}{2}$

**Check:** $9^{\frac{5}{2}} = (\sqrt{9})^5 = 3^5 = 243$ ✓
""", lambda: isclose(9 ** 2.5, 243), r"$\frac{5}{2}$")

q(IND, "medium", r"Solve $x^{-\frac{1}{3}} = \frac{1}{2}$.", ["$6$", r"$\frac{1}{8}$", "$-8$", "$8$"], "D", r"""
**Step 1:** Remove the negative index by taking reciprocals of both sides.

$x^{\frac{1}{3}} = 2$, which means $\sqrt[3]{x} = 2$

**Step 2:** Cube both sides.

$x = 2^3 = 8$

**Check:** $8^{-\frac{1}{3}} = \frac{1}{\sqrt[3]{8}} = \frac{1}{2}$ ✓
""", lambda: isclose(8 ** (-1 / 3), 0.5), "$8$")

q(IND, "medium", r"Evaluate $(3.2 \times 10^{5}) \times (4 \times 10^{-2})$, giving your answer in standard form.",
  [r"$1.28 \times 10^{4}$", r"$12.8 \times 10^{3}$", r"$1.28 \times 10^{3}$", r"$1.28 \times 10^{-10}$"], "A", r"""
Multiply the numbers and add the powers of $10$:

$3.2 \times 4 = 12.8$ and $10^{5} \times 10^{-2} = 10^{5 + (-2)} = 10^{3}$

So the product is $12.8 \times 10^{3}$. This is **not** yet standard form, because $12.8$ is bigger than $10$:

$12.8 \times 10^{3} = 1.28 \times 10^{1} \times 10^{3} = 1.28 \times 10^{4}$

**Check:** $320\,000 \times 0.04 = 12\,800$ ✓
""", lambda: isclose(3.2e5 * 4e-2, 1.28e4), r"$1.28 \times 10^{4}$")

# ---------- hard ----------
q(IND, "hard", r"Simplify $\dfrac{3^{n+2} - 3^{n}}{8 \times 3^{n}}$.", ["$3^{2}$", "$3^{n}$", "$1$", r"$\frac{1}{8}$"], "C", r"""
**Step 1:** Write $3^{n+2}$ as $3^n \times 3^2 = 9 \times 3^n$.

**Step 2:** Take out the common factor $3^n$ in the numerator.

$3^{n+2} - 3^{n} = 9 \times 3^n - 3^n = 3^n(9 - 1) = 8 \times 3^n$

**Step 3:** Divide.

$\dfrac{8 \times 3^{n}}{8 \times 3^{n}} = 1$

**Check with $n = 1$:** $\dfrac{27 - 3}{8 \times 3} = \dfrac{24}{24} = 1$ ✓
""", lambda: all((3**(n + 2) - 3**n) == 8 * 3**n for n in range(-3, 8)), "$1$")

q(IND, "hard", r"Solve $25^{x} \times 5^{x-1} = 125$.", [r"$\frac{4}{3}$", "$1$", r"$\frac{2}{3}$", "$2$"], "A", r"""
Write everything as a power of $5$:

- $25^x = (5^2)^x = 5^{2x}$
- $125 = 5^3$

$5^{2x} \times 5^{x - 1} = 5^{3}$

Add the indices on the left: $5^{2x + x - 1} = 5^{3x - 1}$

Equate the indices: $3x - 1 = 3$, so $3x = 4$ and $x = \frac{4}{3}$

**Check:** $3 \times \frac{4}{3} - 1 = 3$ ✓
""", lambda: isclose(25 ** (4 / 3) * 5 ** (4 / 3 - 1), 125), r"$\frac{4}{3}$")

q(IND, "hard", r"Evaluate $\left(\frac{1}{32}\right)^{-\frac{3}{5}}$.", [r"$\frac{1}{8}$", "$8$", r"$-\frac{1}{8}$", r"$\frac{96}{5}$"], "B", r"""
**Step 1:** The negative index turns the fraction upside down.

$\left(\frac{1}{32}\right)^{-\frac{3}{5}} = 32^{\frac{3}{5}}$

**Step 2:** Take the fifth root, then cube.

$32^{\frac{3}{5}} = \left(\sqrt[5]{32}\right)^3 = 2^3 = 8$

**Check:** $2^5 = 32$, so $\sqrt[5]{32} = 2$ ✓

Option $\frac{1}{8}$ forgets to turn the fraction upside down.
""", lambda: isclose((1 / 32) ** (-3 / 5), 8), "$8$")

q(IND, "hard", r"Evaluate $\dfrac{0.0036 \times 450}{0.09 \times 2\,000}$, giving your answer in standard form.",
  [r"$9 \times 10^{-2}$", r"$9 \times 10^{-4}$", r"$9 \times 10^{3}$", r"$9 \times 10^{-3}$"], "D", r"""
Write each number in standard form:

$\dfrac{(3.6 \times 10^{-3}) \times (4.5 \times 10^{2})}{(9 \times 10^{-2}) \times (2 \times 10^{3})}$

**Numbers:** $\dfrac{3.6 \times 4.5}{9 \times 2} = \dfrac{16.2}{18} = 0.9$

**Powers of 10:** $\dfrac{10^{-3 + 2}}{10^{-2 + 3}} = \dfrac{10^{-1}}{10^{1}} = 10^{-2}$

Result: $0.9 \times 10^{-2} = 9 \times 10^{-1} \times 10^{-2} = 9 \times 10^{-3}$

**Check:** $\dfrac{1.62}{180} = 0.009$ ✓
""", lambda: isclose(0.0036 * 450 / (0.09 * 2000), 9e-3), r"$9 \times 10^{-3}$")

# ======================= LOGARITHMS =======================
# ---------- easy ----------
q(LOG, "easy", r"If $10^{x} = 10\,000$, what is the value of $x$?", ["$3$", "$4$", "$1000$", "$5$"], "B", r"""
$10\,000 = 10 \times 10 \times 10 \times 10 = 10^4$

So $x = 4$. In logarithm form: $\log 10\,000 = 4$.

The logarithm of a number is the power to which $10$ must be raised to give that number. A quick way: count the zeros in $10\,000$. There are $4$.
""", lambda: log10(10000) == 4, "$4$")

q(LOG, "easy", r"Which of the following is the same as $\log_2 64 = 6$?",
  ["$6^2 = 64$", "$2^6 = 64$", "$64^6 = 2$", "$2^{64} = 6$"], "B", r"""
In general, if $y = n^x$, then $x = \log_n y$.

So $\log_2 64 = 6$ means "$2$ raised to the power $6$ gives $64$":

$2^6 = 64$

**Check:** $2 \times 2 \times 2 \times 2 \times 2 \times 2 = 64$ ✓ ($6^2 = 36$, not $64$.)
""", lambda: 2**6 == 64 and 6**2 != 64, "$2^6 = 64$")

q(LOG, "easy", r"What is the integer (whole-number) part of $\log 4\,830$?", ["$4$", "$2$", "$3$", "$0$"], "C", r"""
Write the number in standard form:

$4\,830 = 4.83 \times 10^{3}$

The power of $10$ gives the integer part, so $\log 4\,830 = 3.\text{something}$.

**Quick rule:** the integer part is one less than the number of digits before the decimal point. $4\,830$ has $4$ digits, so the integer part is $3$.
""", lambda: int(log10(4830)) == 3, "$3$")

# ---------- medium ----------
q(LOG, "medium", r"Given that $\log 5.24 = 0.7193$, find $\log 52\,400$.", ["$5.7193$", "$4.7193$", "$3.7193$", "$0.7193$"], "B", r"""
Write $52\,400$ in standard form:

$52\,400 = 5.24 \times 10^{4} = 10^{0.7193} \times 10^{4} = 10^{4.7193}$

So $\log 52\,400 = 4.7193$.

The decimal part ($0.7193$) stays the same, because the digits $5, 2, 4$ are the same. Only the integer part changes. $52\,400$ has $5$ digits, so the integer part is $4$, not $5$.
""", lambda: lg(5.24) == 0.7193 and lg(52400) == 4.7193, "$4.7193$")

q(LOG, "medium", r"The logarithm of a number is $2.6128$. Given that $\log 4.1 = 0.6128$, what is the number?",
  ["$41$", "$4.1$", r"$4\,100$", "$410$"], "D", r"""
The decimal part, $0.6128$, gives the digits: $\log 4.1 = 0.6128$, so the digits are $4, 1$.

The integer part, $2$, places the decimal point. The number is $4.1 \times 10^{2}$:

$10^{2.6128} = 10^{0.6128} \times 10^{2} = 4.1 \times 100 = 410$

**Check:** $410$ has $3$ digits before the decimal point, and $3 - 1 = 2$ ✓
""", lambda: lg(4.1) == 0.6128 and isclose(10 ** 2.6128, 410, rel_tol=1e-3), "$410$")

q(LOG, "medium", r"Given that $\log 2.5 = 0.3979$ and $\log 1.6 = 0.2041$, use logarithms to evaluate $25 \times 1.6$. You may use $\log 4 = 0.6021$.",
  ["$40$", "$4$", "$400$", r"$4\,000$"], "A", r"""
To multiply numbers, **add** their logarithms.

$$\begin{array}{l|l} \text{No.} & \text{Log} \\ \hline 25 & 1.3979 \\ \times\ 1.6 & +\ 0.2041 \\ \hline 40.0 & 1.6020 \end{array}$$

($25 = 2.5 \times 10^1$, so $\log 25 = 1.3979$.)

The antilog of $1.6020$: the decimal part is almost exactly $\log 4$, and the integer part $1$ means two digits before the point. So the answer is $40.0$.

(The last digit differs slightly because 4-figure tables are rounded. They are only accurate to 3 significant figures.)

**Rough check:** $25 \times 1.6 = 25 \times 2 - 25 \times 0.4 = 50 - 10 = 40$ ✓
""", lambda: lg(2.5) == 0.3979 and lg(1.6) == 0.2041 and lg(4) == 0.6021
    and isclose(10 ** (1.3979 + 0.2041), 40, rel_tol=1e-3) and isclose(25 * 1.6, 40), "$40$")

q(LOG, "medium", r"Given that $\log 2 = 0.3010$, find $\log 8$.", ["$2.4080$", "$0.6020$", "$0.3010$", "$0.9030$"], "D", r"""
$8 = 2^3$

To raise a number to a power, **multiply** its logarithm by the power:

$\log 8 = \log 2^3 = 3 \times 0.3010 = 0.9030$

**Check:** $10^{0.9030} \approx 8$, and $\log 8$ must be between $0$ and $1$ because $8$ is between $1$ and $10$ ✓

Option $2.4080$ multiplies by $8$ instead of by the power $3$.
""", lambda: lg(2) == 0.3010 and isclose(3 * 0.3010, 0.9030) and abs(lg(8) - 0.9030) <= 0.0001, "$0.9030$")

q(LOG, "medium", r"The integer part of $\log x$ is $5$. How many digits does $x$ have before its decimal point?",
  ["$5$", "$6$", "$4$", "$10$"], "B", r"""
If the integer part of $\log x$ is $5$, then $x = A \times 10^{5}$, with $A$ between $1$ and $10$.

So $x$ is between $100\,000$ and $999\,999.\ldots$, which have **$6$ digits** before the decimal point.

**Rule:** the integer part is one less than the number of digits before the point, so the number of digits is $5 + 1 = 6$.
""", lambda: all(int(log10(x)) == 5 and len(str(int(x))) == 6 for x in (100000, 345678.9, 999999)), "$6$")

# ---------- hard ----------
q(LOG, "hard", r"Given that $\log 6.4 = 0.8062$ and $\log 4 = 0.6021$, use logarithms to find $\sqrt[3]{64\,000}$.",
  ["$4$", "$400$", "$40$", r"$21\,333$"], "C", r"""
To find a cube root, **divide** the logarithm by $3$.

$64\,000 = 6.4 \times 10^{4}$, so $\log 64\,000 = 4.8062$

$$\begin{array}{l|l} \text{No.} & \text{Log} \\ \hline 64\,000 & 4.8062 \\ \hline 64\,000^{\frac{1}{3}} & 4.8062 \div 3 = 1.6021 \\ \hline 40 & 1.6021 \end{array}$$

The decimal part $0.6021$ is $\log 4$, and the integer part $1$ means two digits before the point: the answer is $40$.

**Rough check:** $40^3 = 40 \times 40 \times 40 = 64\,000$ ✓
""", lambda: lg(6.4) == 0.8062 and lg(4) == 0.6021 and isclose(round(4.8062 / 3, 4), 1.6021) and isclose(64000 ** (1 / 3), 40), "$40$")

q(LOG, "hard", r"Given that $\log 7.2 = 0.8573$, $\log 2.4 = 0.3802$ and $\log 3 = 0.4771$, use logarithms to evaluate $7\,200 \div 2.4$.",
  ["$300$", r"$3\,000$", r"$30\,000$", "$3$"], "B", r"""
To divide, **subtract** the logarithms.

$7\,200 = 7.2 \times 10^{3}$, so $\log 7\,200 = 3.8573$

$$\begin{array}{l|l} \text{No.} & \text{Log} \\ \hline 7\,200 & 3.8573 \\ \div\ 2.4 & -\ 0.3802 \\ \hline 3\,000 & 3.4771 \end{array}$$

The decimal part $0.4771$ is $\log 3$, and the integer part $3$ means four digits before the point: the answer is $3\,000$.

**Rough check:** $7\,200 \div 2.4 = 72\,000 \div 24 = 3\,000$ ✓
""", lambda: lg(7.2) == 0.8573 and lg(2.4) == 0.3802 and lg(3) == 0.4771
    and isclose(3.8573 - 0.3802, 3.4771) and isclose(7200 / 2.4, 3000), r"$3\,000$")

# ---------- checks + write ----------
fail = 0
for i, (sub, diff, stem, opts, correct, expl, check, key) in enumerate(Q, 1):
    if not check():
        print(f"Q{i} FAILED check: {stem}"); fail += 1
    if len(set(opts)) != len(opts):
        print(f"Q{i} duplicate options"); fail += 1
    keyed = opts["ABCDE".index(correct)]
    if key is None or keyed != key:
        print(f"Q{i} keyed option {keyed!r} != computed {key!r}: {stem}"); fail += 1
if fail:
    sys.exit(1)

out = sys.argv[1]
with open(out, "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["subject","topic","subtopic","difficulty","question","option_a","option_b","option_c","option_d","option_e","correct","explanation","video_url","video_free"])
    for sub, diff, stem, opts, correct, expl, *_ in Q:
        o = opts + [""] * (5 - len(opts))
        w.writerow([S, T, sub, diff, stem, *o, correct, expl, "", "no"])

from collections import Counter
print(f"{len(Q)} questions written to {out}")
for sub in (IND, LOG):
    print(sub, dict(Counter(x[1] for x in Q if x[0] == sub)))
print("difficulty:", dict(Counter(x[1] for x in Q)))
print("answers:", dict(sorted(Counter(x[4] for x in Q).items())))
