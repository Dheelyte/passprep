r"""SS3 Numerical processes (revision) questions (New General Mathematics SS3, Chapter 13).

Original questions that follow the chapter: mixed exam-style questions on fractions, percentages, money, number bases, modular
arithmetic, ratio, mixtures, sets and progressions.
None copy the book's examples or exercises, and none repeat earlier questions.

Checks: see mcq.py.
Usage: python3 ss3-numerical-processes.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from mcq import Paper, formula

paper = Paper("Mathematics", "Number and Numeration")
q = paper.q
FR, PC, FA = "Fractions, decimals and approximations", "Percentages", "Financial arithmetic"
NB, MO, RA, SQ = "Number bases", "Modular arithmetic", "Ratio, proportion and rates", "Sequence and series"
ST, VD = "Sets and Venn Diagrams / Types of sets and set notation", "Sets and Venn Diagrams / Venn diagrams"
def prime(n): return n > 1 and all(n % d for d in range(2, n))

# ======================= EASY =======================
q("easy", FR, r"Simplify $2\frac{1}{2} - \frac{3}{4} \times \frac{2}{3}$.",
  "$2$", [r"$\frac{7}{6}$", r"$\frac{1}{2}$", "$3$"], "A", r"""
Multiply before you subtract:

$\dfrac{3}{4} \times \dfrac{2}{3} = \dfrac{1}{2}$

$2\dfrac{1}{2} - \dfrac{1}{2} = 2$

Option $\frac{7}{6}$ subtracts first. Option $\frac{1}{2}$ takes $2\frac{1}{2}$ as $2 \times \frac{1}{2} = 1$. Option $3$ adds $\frac{1}{2}$ instead of subtracting it.
""", F(5, 2) - F(3, 4) * F(2, 3), [(F(5, 2) - F(3, 4)) * F(2, 3), 1 - F(1, 2), F(5, 2) + F(1, 2)])

q("easy", PC, "What percentage of $80$ is $28$?",
  r"$35\%$", [r"$28\%$", r"$52\%$", r"$22.4\%$"], "B", r"""
$\dfrac{28}{80} \times 100\% = 35\%$

Option $28\%$ uses the number $28$ as the percentage. Option $52\%$ subtracts: $80 - 28$. Option $22.4\%$ finds $28\%$ **of** $80$.
""", next(F(p, 10) for p in range(1001) if F(p, 1000) * 80 == 28), [28, 52, F(28 * 80, 100)])

q("easy", NB, "What is the greatest number, in base ten, that can be written with **three** digits in base six?",
  "$215$", ["$555$", "$216$", "$125$"], "C", r"""
The greatest digit in base six is $5$, so the number is $555_6$:

$5 \times 36 + 5 \times 6 + 5 = 180 + 30 + 5 = 215$

(This is one less than $1000_6 = 6^3 = 216$.)

Option $555$ is the number still in base six. Option $216$ is $1000_6$, which has four digits. Option $125$ is $5^3$.
""", max(int(f"{a}{b}{c}", 6) for a in range(1, 6) for b in range(6) for c in range(6)), [555, int("1000", 6), 5**3])

q("easy", RA, "$6$ books cost ₦4,200. How many of these books can be bought for ₦9,800?",
  "$14$", ["$8$", "$20$", "$700$"], "D", r"""
One book costs ₦$4\,200 \div 6 =$ ₦$700$.

$9\,800 \div 700 = 14$ books

Option $8$ counts only the **extra** books that the extra ₦5,600 can buy. Option $20$ adds $6$ to the answer. Option $700$ is the price of one book.
""", next(n for n in range(1, 1000) if n * F(4200, 6) == 9800), [14 - 6, 14 + 6, 700])

months = "January February March April May June July August September October November December".split()
q("easy", MO, "It is now May. Which month will it be in $40$ months' time?",
  "September", ["August", "October", "April"], "A", r"""
The months repeat every $12$, so work in modulo $12$:

$40 = 3 \times 12 + 4$

$40$ months is $3$ whole years and $4$ months. Four months after May is **September**.

Option "August" counts May as the first of the $4$ months. Option "October" counts one month too many. Option "April" takes the remainder, $4$, as the $4$th month of the year.
""", months[(months.index("May") + 40) % 12], ["August", "October", months[4 - 1]])

ap = [40 - 3 * k for k in range(30)]
q("easy", SQ, "Find the 15th term of the arithmetic progression $40, 37, 34, \\dots$",
  "$-2$", ["$-5$", "$82$", "$2$"], "B", r"""
$a = 40$ and $d = 37 - 40 = -3$

15th term $= a + 14d = 40 + 14 \times (-3) = 40 - 42 = -2$

Option $-5$ uses $15d$ instead of $14d$. Option $82$ uses $d = +3$. Option $2$ loses the minus sign.
""", ap[14], [ap[15], 40 + 42, 2])

P, Q = {n for n in range(1, 30) if n % 3 == 0}, {n for n in range(1, 30) if n % 2}
q("easy", ST, r"$P =$ {multiples of $3$ less than $30$} and $Q =$ {odd numbers less than $30$}. All the numbers are positive. Find $n(P \cap Q)$.",
  "$5$", ["$9$", "$15$", "$19$"], "C", r"""
$P = \lbrace 3, 6, 9, 12, 15, 18, 21, 24, 27 \rbrace$

The odd numbers in $P$ are $3, 9, 15, 21, 27$, so $n(P \cap Q) = 5$.

Option $9$ is $n(P)$. Option $15$ is $n(Q)$. Option $19$ is $n(P \cup Q) = 9 + 15 - 5$.
""", len(P & Q), [len(P), len(Q), len(P | Q)])

q("easy", PC, r"$7\%$ of a number is $42$. Find the number.",
  "$600$", ["$2.94$", "$294$", "$49$"], "D", r"""
$1\%$ of the number is $42 \div 7 = 6$

$100\%$ of the number is $6 \times 100 = 600$

Option $2.94$ finds $7\%$ of $42$. Option $294$ multiplies $42$ by $7$. Option $49$ adds $7$ to $42$.
""", next(n for n in range(1, 5000) if F(7, 100) * n == 42), [F(7 * 42, 100), 294, 49])

# ======================= MEDIUM =======================
def tax(income, free=200000): t = income - free; return min(t, 300000) * F(7, 100) + max(t - 300000, 0) * F(11, 100)
q("medium", FA, r"In a certain country, the first ₦200,000 of a yearly income is free of tax. The next ₦300,000 is taxed at $7\%$, and the rest is taxed at $11\%$. How much tax is paid on a yearly income of ₦600,000?",
  "₦32,000", ["₦42,000", "₦28,000", "₦44,000"], "A", r"""
Taxable income: ₦600,000 $-$ ₦200,000 $=$ ₦400,000

- $7\%$ of ₦300,000 $=$ ₦21,000
- $11\%$ of the other ₦100,000 $=$ ₦11,000

Total tax: ₦21,000 $+$ ₦11,000 $=$ ₦32,000

Option ₦42,000 is $7\%$ of the whole income. Option ₦28,000 taxes all ₦400,000 at $7\%$. Option ₦44,000 taxes all ₦400,000 at $11\%$.
""", tax(600000), [F(7, 100) * 600000, F(7, 100) * 400000, F(11, 100) * 400000])

q("medium", NB, "Evaluate $324_5 + 143_5$, giving your answer in base five.",
  "$1022_5$", ["$1012_5$", "$422_5$", "$1122_5$"], "B", r"""
Add from the right. Carry $1$ for every group of $5$:

- $4 + 3 = 7 = 1 \times 5 + 2$: write $2$, carry $1$
- $2 + 4 + 1 = 7 = 1 \times 5 + 2$: write $2$, carry $1$
- $3 + 1 + 1 = 5 = 1 \times 5 + 0$: write $0$, carry $1$

The answer is $1022_5$.

Option $1012_5$ forgets the first carry. Option $422_5$ forgets the second carry. Option $1122_5$ carries $2$ instead of $1$ from the second column.
""", int("324", 5) + int("143", 5), [int("1012", 5), int("422", 5), int("1122", 5)])

q("medium", MO, r"Solve $5x \oplus 2 = 3 \pmod{6}$.",
  "$x = 5$", [r"$x = \frac{1}{5}$", "$x = 1$", "$x = 3$"], "C", r"""
Subtract $2$ from both sides: $5x = 1 \pmod{6}$

Try $x = 0, 1, 2, 3, 4, 5$ in $5x$. In modulo $6$, this gives $0, 5, 4, 3, 2, 1$.

So $5x = 1$ when $x = 5$.

**Check:** $5 \times 5 + 2 = 27 = 4 \times 6 + 3$ ✓

Option $x = \frac{1}{5}$ solves it as an ordinary equation, but modulo $6$ uses only whole numbers. Option $x = 1$ adds $2$ instead of subtracting it: $5x = 5$. Option $x = 3$ ignores the $2$: $5x = 3$.
""", next(formula("x", lambda _: F(x)) for x in range(6) if (5 * x + 2) % 6 == 3), [formula("x", lambda _: F(1, 5)), formula("x", lambda _: F(1)), formula("x", lambda _: F(3))])

from mcq import Ratio
q("medium", RA, "In what ratio must rice costing ₦1,500 per kg be mixed with rice costing ₦2,000 per kg, so that the mixture costs ₦1,800 per kg?",
  "$2 : 3$", ["$3 : 2$", "$3 : 4$", "$1 : 1$"], "D", r"""
Mix $x$ kg of the first rice with $y$ kg of the second:

$1\,500x + 2\,000y = 1\,800(x + y)$

$200y = 300x$

$\dfrac{x}{y} = \dfrac{200}{300}$, so $x : y = 2 : 3$

**Check:** $2$ kg and $3$ kg cost $3\,000 + 6\,000 = 9\,000$, and $9\,000 \div 5 = 1\,800$ ✓

Option $3 : 2$ is the wrong way round; there must be more of the dearer rice. Option $3 : 4$ is the ratio of the prices. Option $1 : 1$ gives a mixture that costs ₦1,750 per kg.
""", next(Ratio(x, y) for x in range(1, 20) for y in range(1, 20) if 1500 * x + 2000 * y == 1800 * (x + y)), [Ratio(3, 2), Ratio(1500, 2000), Ratio(1, 1)])

q("medium", PC, r"By selling a bag for ₦6,650, a trader makes a loss of $5\%$. At what price should the trader sell it to make a **profit** of $5\%$?",
  "₦7,350", ["₦7,000", "₦6,982.50", "₦7,315"], "A", r"""
₦6,650 is $95\%$ of the cost price, so the cost price is

$6\,650 \times \dfrac{100}{95} = 7\,000$

For a profit of $5\%$: $105\%$ of $7\,000 = 7\,350$

Option ₦7,000 is only the cost price. Option ₦6,982.50 adds $5\%$ to the first selling price. Option ₦7,315 adds $10\%$ to the first selling price.
""", F(105, 100) * next(c for c in range(1, 20000) if F(95, 100) * c == 6650), [7000, F(105, 100) * 6650, F(110, 100) * 6650])

q("medium", SQ, "The sum of the first $9$ terms of an arithmetic progression is $171$. Find the 5th term.",
  "$19$", ["$38$", "$34.2$", "$85.5$"], "B", r"""
The 5th term is the middle one of the $9$ terms. In an arithmetic progression, the middle term is the mean of all the terms:

$171 \div 9 = 19$

(With the formula: $\frac{9}{2}(2a + 8d) = 171$, so $a + 4d = 19$, and $a + 4d$ is the 5th term.)

Option $38$ is the first term plus the last term. Option $34.2$ divides by $5$. Option $85.5$ halves the sum.
""", next(iter({a + 4 * d for a in range(-99, 100) for d in range(-20, 21) if sum(a + k * d for k in range(9)) == 171})), [38, F(171, 5), F(171, 2)])

both = next(b for b in range(39) if 45 + 38 - b == 80)
q("medium", VD, "Each of $80$ people reads at least one of two newspapers. $45$ people read the first newspaper and $38$ read the second. How many people read **exactly one** newspaper?",
  "$77$", ["$3$", "$83$", "$74$"], "C", r"""
$45 + 38 = 83$, which is $3$ more than $80$. So $3$ people read both and were counted twice.

Exactly one: $80 - 3 = 77$

**Check:** $(45 - 3) + (38 - 3) = 42 + 35 = 77$ ✓

Option $3$ is the number who read both. Option $83$ adds the two groups. Option $74$ subtracts $3$ twice.
""", (45 - both) + (38 - both), [both, 45 + 38, 80 - 2 * both])

q("medium", FR, "A car travels $12.5$ km on $1$ litre of petrol. How many litres does it need for a journey of $340$ km?",
  "$27.2$ litres", ["$4\\,250$ litres", "$2.72$ litres", "$272$ litres"], "D", r"""
$340 \div 12.5 = \dfrac{3\,400}{125} = 27.2$ litres

**Rough check:** $340 \div 10 = 34$, so the answer should be a little less than $34$.

Option $4\,250$ litres multiplies instead of dividing. Option $2.72$ litres and option $272$ litres have the decimal point in the wrong place.
""", F(340) / F("12.5"), [340 * F("12.5"), F("2.72"), 272])

q("medium", RA, "$5$ machines fill $300$ bottles in $4$ hours. How long will $8$ of these machines take to fill $720$ bottles?",
  "$6$ hours", ["$9.6$ hours", "$2.5$ hours", "$15.36$ hours"], "A", r"""
In $1$ hour, $1$ machine fills $300 \div (5 \times 4) = 15$ bottles.

In $1$ hour, $8$ machines fill $8 \times 15 = 120$ bottles.

Time: $720 \div 120 = 6$ hours

Option $9.6$ hours forgets that there are more machines. Option $2.5$ hours forgets that there are more bottles. Option $15.36$ hours takes more machines as needing **more** time: $4 \times \frac{720}{300} \times \frac{8}{5}$.
""", F(720) / (8 * F(300, 5 * 4)), [F(720, 75), F(5 * 4, 8), 4 * F(720, 300) * F(8, 5)])

q("medium", NB, "Find the base two number that gives $11110_2$ when it is multiplied by $101_2$.",
  "$110_2$", ["$11001_2$", "$111_2$", "$100_2$"], "B", r"""
Change to base ten: $11110_2 = 16 + 8 + 4 + 2 = 30$ and $101_2 = 4 + 1 = 5$

$30 \div 5 = 6 = 110_2$

Option $11001_2$ subtracts $101_2$ instead of dividing by it. Option $111_2$ is $7$, and $7 \times 5 = 35$. Option $100_2$ is $4$, and $4 \times 5 = 20$.
""", next(n for n in range(100) if n * 0b101 == 0b11110), [30 - 5, 7, 4])

U = set(range(1, 21)); A = {x for x in U if x < 8}; B = {x for x in U if prime(x)}
q("medium", ST, r"$U =$ {whole numbers from $1$ to $20$}, $A = \lbrace x : x < 8 \rbrace$ and $B =$ {prime numbers}. Find $n(A' \cap B')$.",
  "$9$", ["$13$", "$12$", "$11$"], "C", r"""
$A' \cap B'$ contains the numbers from $8$ to $20$ that are **not** prime.

There are $13$ numbers from $8$ to $20$. Four of them are prime: $11, 13, 17, 19$.

$13 - 4 = 9$

Option $13$ is $n(A')$. Option $12$ is $n(B')$. Option $11$ is $n(A \cup B)$.
""", len((U - A) & (U - B)), [len(U - A), len(U - B), len(A | B)])

# ======================= HARD =======================
buy, sell = 5000 * 12, 5000 * 15
q("hard", FA, r"An investor buys $5\,000$ shares at ₦12 each, and later sells them all at ₦15 each. A broker charges $2\%$ of the value of the shares each time, when they are bought and when they are sold. Find the investor's profit.",
  "₦12,300", ["₦15,000", "₦13,800", "₦13,500"], "D", r"""
- Buying: $5\,000 \times 12 = 60\,000$. The broker charges $2\%$, which is $1\,200$, so the investor pays $61\,200$.
- Selling: $5\,000 \times 15 = 75\,000$. The broker charges $2\%$, which is $1\,500$, so the investor receives $73\,500$.

Profit: $73\,500 - 61\,200 = 12\,300$

Option ₦15,000 leaves out the broker's charges. Option ₦13,800 leaves out the charge on the sale. Option ₦13,500 leaves out the charge on the purchase.
""", sell * F(98, 100) - buy * F(102, 100), [sell - buy, sell - buy * F(102, 100), sell * F(98, 100) - buy])

d, h = 20.0, 20.0
for _ in range(300): h *= 0.6; d += 2 * h
q("hard", SQ, r"A ball is dropped from a height of $20$ m. After each bounce it rises to $\frac{3}{5}$ of the height it fell from. Find the **total** distance that it travels before it comes to rest.",
  "$80$ m", ["$50$ m", "$100$ m", "$30$ m"], "A", r"""
The ball falls $20$ m. Then it goes up and down $12$ m, up and down $7.2$ m, and so on.

The heights after the bounces, $12 + 7.2 + \dots$, form a geometric series with $a = 12$ and $r = \dfrac{3}{5}$:

$S_\infty = \dfrac{12}{1 - \frac{3}{5}} = 12 \div \dfrac{2}{5} = 30$ m

Each of these heights is travelled twice: $20 + 2 \times 30 = 80$ m

Option $50$ m counts only the distances **down**: $20 + 30$. Option $100$ m also counts the first $20$ m twice. Option $30$ m counts only the distances **up**.
""", round(d, 9), [50, 100, 30])

q("hard", VD, r"If $n(U) = 50$, $n(A) = 30$ and $n(B) = 28$, find the **greatest** possible value of $n\big((A \cup B)'\big)$.",
  "$20$", ["$0$", "$8$", "$22$"], "B", r"""
$(A \cup B)'$ is greatest when $A \cup B$ is as small as possible. This happens when the smaller set is completely inside the larger one, so that $A \cup B = A$:

$n(A \cup B) = 30$

$n\big((A \cup B)'\big) = 50 - 30 = 20$

Option $0$ is the **least** possible value. Option $8$ is the least possible value of $n(A \cap B)$: $30 + 28 - 50$. Option $22$ uses the smaller set: $50 - 28$.
""", max(50 - (30 + 28 - x) for x in range(0, 29) if 30 + 28 - x <= 50), [min(50 - (58 - x) for x in range(8, 29)), 58 - 50, 50 - 28])

fa, ch = next((7 * k, 2 * k) for k in range(1, 50) if F(7 * k + 10, 2 * k + 10) == F(9, 4))
q("hard", RA, "The ages of a parent and a child are in the ratio $7 : 2$. In $10$ years' time, the ratio will be $9 : 4$. How old is the child now?",
  "$10$ years", ["$35$ years", "$5$ years", "$20$ years"], "C", r"""
Let the ages be $7k$ and $2k$. In $10$ years:

$\dfrac{7k + 10}{2k + 10} = \dfrac{9}{4}$

$28k + 40 = 18k + 90$

$10k = 50$, so $k = 5$

The child is $2 \times 5 = 10$ years old.

**Check:** the ages are $35$ and $10$. In $10$ years they will be $45$ and $20$, and $45 : 20 = 9 : 4$ ✓

Option $35$ years is the age of the parent. Option $5$ years is the value of $k$. Option $20$ years is the child's age in $10$ years' time.
""", ch, [fa, 5, ch + 10])

q("hard", PC, r"The price of a kettle goes up by $25\%$. By what percentage must the **new** price be reduced to bring it back to the old price?",
  r"$20\%$", [r"$25\%$", r"$75\%$", r"$80\%$"], "D", r"""
Take the old price as $100$. The new price is $125$.

It must come down by $25$, but this is now a percentage of $125$:

$\dfrac{25}{125} \times 100\% = 20\%$

Option $25\%$ would reduce $125$ to $93.75$, which is too low. Option $75\%$ is $100\% - 25\%$. Option $80\%$ is the old price as a percentage of the new price.
""", next(p for p in range(101) if F(125, 100) * (1 - F(p, 100)) == 1), [25, 75, 80])

q("hard", NB, "Find the base $n$ in which $23_n \\times 3_n = 113_n$.",
  "$6$", ["$5$", "$7$", "$4$"], "A", r"""
Write each number in base ten:

$3(2n + 3) = n^2 + n + 3$

$6n + 9 = n^2 + n + 3$

$n^2 - 5n - 6 = 0$

$(n - 6)(n + 1) = 0$, so $n = 6$ (a base can't be negative)

**Check:** $23_6 = 15$, $15 \times 3 = 45$ and $113_6 = 36 + 6 + 3 = 45$ ✓

Option $5$ gives $13 \times 3 = 39$, but $113_5 = 33$. Option $7$ gives $17 \times 3 = 51$, but $113_7 = 59$. Option $4$ gives $11 \times 3 = 33$, but $113_4 = 23$.
""", next(n for n in range(4, 37) if int("23", n) * 3 == int("113", n)), [5, 7, 4])

aa, dd = next((a, d) for a in range(-50, 51) for d in range(-20, 21) if sum(a + k * d for k in range(10)) == 145 and sum(a + k * d for k in range(20)) == 590)
q("hard", SQ, "The sum of the first $10$ terms of an arithmetic progression is $145$. The sum of the first $20$ terms is $590$. Find the common difference.",
  "$3$", ["$1$", "$6$", "$44.5$"], "B", r"""
Use $S = \dfrac{n}{2}\big(2a + (n - 1)d\big)$:

- $5(2a + 9d) = 145$, so $2a + 9d = 29$
- $10(2a + 19d) = 590$, so $2a + 19d = 59$

Subtract: $10d = 30$, so $d = 3$

Option $1$ is the first term: $2a = 29 - 27 = 2$. Option $6$ divides $30$ by $5$. Option $44.5$ divides the difference between the sums by $10$.
""", dd, [aa, F(30, 5), F(590 - 145, 10)])

paper.write(sys.argv[1])
