r"""SS3 Commercial arithmetic questions (New General Mathematics SS3, Chapter 5).

Original questions that follow the chapter: compound interest, depreciation, inflation, shares, annuities,
income tax and VAT. Tax rules are made up for each question and stated in it.
None copy the book's examples or exercises, and none repeat earlier questions.

Checks: see mcq.py.
Usage: python3 ss3-commercial-arithmetic.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from mcq import Paper, LETTERS as L

paper = Paper("Mathematics", "Number and Numeration")
def q(diff, *rest, **kw): paper.q(diff, "Financial arithmetic", *rest, **kw)

def grow(p, rates):
    """The amount after each period's percentage change, one period at a time."""
    p = F(p)
    for r in rates: p += p * F(r) / 100
    return p

# ======================= EASY =======================
q("easy", r"₦20,000 is invested for $2$ years at $10\%$ per annum **compound** interest. Find the amount.",
  "₦24,200", ["₦24,000", "₦22,000", "₦4,200"], "A", r"""
- After $1$ year: $20\,000 + 10\%$ of $20\,000 = 22\,000$
- After $2$ years: $22\,000 + 10\%$ of $22\,000 = 24\,200$

Option ₦24,000 uses simple interest, ₦2,000 each year. Option ₦22,000 is the amount after only $1$ year. Option ₦4,200 is the interest, not the amount.
""", grow(20000, [10, 10]), [20000 + 2 * 2000, 22000, 4200])

q("easy", r"A car costs ₦4,000,000. In the first year its value depreciates by $15\%$. Find its value at the end of the year.",
  "₦3,400,000", ["₦4,600,000", "₦600,000", "₦2,890,000"], "B", r"""
Depreciation is a **loss** in value.

$15\%$ of $4\,000\,000 = 600\,000$

Value: $4\,000\,000 - 600\,000 = 3\,400\,000$

Option ₦4,600,000 adds the depreciation. Option ₦600,000 is the loss, not the value. Option ₦2,890,000 is the value after $2$ years at this rate.
""", grow(4000000, [-15]), [grow(4000000, [15]), 600000, grow(4000000, [-15, -15])])

q("easy", r"A bag of cement costs ₦9,000 this year. If the rate of inflation is $20\%$, how much will it cost in one year's time?",
  "₦10,800", ["₦7,200", "₦1,800", "₦9,020"], "C", r"""
Inflation makes prices **rise**.

$20\%$ of $9\,000 = 1\,800$

New cost: $9\,000 + 1\,800 = 10\,800$

Option ₦7,200 takes $20\%$ off. Option ₦1,800 is only the increase. Option ₦9,020 adds ₦20 instead of $20\%$.
""", grow(9000, [20]), [grow(9000, [-20]), 1800, 9020])

q("easy", "An investor has ₦45,000. How many shares can be bought at ₦2.50 each?",
  "$18000$", ["$112500$", "$45000$", "$1800$"], "D", r"""
Number of shares $= \dfrac{45\,000}{2.50} = 18\,000$

Option $112500$ multiplies by $2.50$. Option $45000$ would need a price of ₦1 for each share. Option $1800$ has the decimal point in the wrong place.
""", 45000 / F("2.5"), [45000 * F("2.5"), 45000, 1800])

q("easy", "A company pays a dividend of $12$ kobo per share. How much does a person with $6\\,000$ shares receive? (₦1 = $100$ kobo.)",
  "₦720", ["₦72,000", "₦7,200", "₦500"], "A", r"""
$6\,000 \times 12$ kobo $= 72\,000$ kobo

$72\,000 \div 100 = 720$, so the dividend is ₦720.

Option ₦72,000 forgets to change kobo to naira. Option ₦7,200 divides by $10$ instead of $100$. Option ₦500 divides $6\,000$ by $12$.
""", F(6000 * 12, 100), [72000, 7200, F(6000, 12)])

P = L["P"]
q("easy", r"₦$P$ is invested at $7\%$ per annum compound interest. Which expression gives the amount, in naira, after $4$ years?",
  "$P(1.07)^4$", ["$P(1.7)^4$", r"$P(1 + 0.07 \times 4)$", r"$P(0.07)^4$"], "B", r"""
Use $A = P\left(1 + \dfrac{r}{100}\right)^n$ with $r = 7$ and $n = 4$:

$A = P(1 + 0.07)^4 = P(1.07)^4$

Option $P(1.7)^4$ writes $7\%$ as $0.7$. Option $P(1 + 0.07 \times 4)$ gives **simple** interest. Option $P(0.07)^4$ leaves out the $1$.
""", grow(P, [7] * 4), [P * F("1.7") ** 4, P * (1 + F("0.28")), P * F("0.07") ** 4])

q("easy", r"₦50,000 is saved at $8\%$ per annum compound interest. How much interest is earned **in the second year**?",
  "₦4,320", ["₦4,000", "₦8,320", "₦8,000"], "C", r"""
- After the first year, the amount is $50\,000 + 4\,000 = 54\,000$.
- The second year's interest is $8\%$ of $54\,000 = 4\,320$.

Option ₦4,000 is the interest in the first year. Option ₦8,320 is the interest for both years together. Option ₦8,000 is the simple interest for $2$ years.
""", grow(50000, [8, 8]) - grow(50000, [8]), [4000, 8320, 8000])

q("easy", "An investor buys $1\\,500$ shares at ₦4.20 each and sells them all at ₦5.00 each. Find the profit.",
  "₦1,200", ["₦7,500", "₦6,300", "₦13,800"], "D", r"""
Profit on each share: $5.00 - 4.20 = 0.80$

Total profit: $1\,500 \times 0.80 = 1\,200$

Option ₦7,500 is the money from selling. Option ₦6,300 is the cost of buying. Option ₦13,800 adds the two amounts.
""", 1500 * (5 - F("4.2")), [7500, 6300, 13800])

# ======================= MEDIUM =======================
q("medium", r"Find the compound **interest** on ₦80,000 for $3$ years at $5\%$ per annum.",
  "₦12,610", ["₦12,000", "₦92,610", "₦8,200"], "A", r"""
- After $1$ year: $80\,000 \times 1.05 = 84\,000$
- After $2$ years: $84\,000 \times 1.05 = 88\,200$
- After $3$ years: $88\,200 \times 1.05 = 92\,610$

Interest: $92\,610 - 80\,000 = 12\,610$

Option ₦12,000 is the simple interest. Option ₦92,610 is the amount. Option ₦8,200 is the interest for only $2$ years.
""", grow(80000, [5] * 3) - 80000, [12000, 92610, 8200])

q("medium", r"A bank pays interest at $12\%$ **per annum**, added every half-year. Find the amount after one year if ₦200,000 is saved.",
  "₦224,720", ["₦224,000", "₦250,880", "₦212,000"], "B", r"""
The rate for half a year is $12\% \div 2 = 6\%$.

- After $6$ months: $200\,000 \times 1.06 = 212\,000$
- After $12$ months: $212\,000 \times 1.06 = 224\,720$

Option ₦224,000 adds the interest only once, at the end of the year. Option ₦250,880 uses $12\%$ for each half-year. Option ₦212,000 is the amount after $6$ months.
""", grow(200000, [6, 6]), [grow(200000, [12]), grow(200000, [12, 12]), grow(200000, [6])])

q("medium", r"A machine costs ₦600,000. Its value depreciates by $20\%$ in the first year and by $10\%$ in the second year. Find its value after $2$ years.",
  "₦432,000", ["₦420,000", "₦480,000", "₦486,000"], "C", r"""
Each percentage is of the value at the **beginning** of that year.

- After $1$ year: $80\%$ of $600\,000 = 480\,000$
- After $2$ years: $90\%$ of $480\,000 = 432\,000$

Option ₦420,000 takes $30\%$ off the first cost. Option ₦480,000 is the value after $1$ year. Option ₦486,000 uses $10\%$ in both years.
""", grow(600000, [-20, -10]), [grow(600000, [-30]), 480000, grow(600000, [-10, -10])])

q("medium", r"A trader borrows ₦300,000 at $10\%$ per annum compound interest and pays back ₦100,000 at the end of each year. How much is still owed just after the **second** payment?",
  "₦153,000", ["₦163,000", "₦160,000", "₦253,000"], "D", r"""
- End of year $1$: $300\,000 \times 1.1 - 100\,000 = 230\,000$
- End of year $2$: $230\,000 \times 1.1 - 100\,000 = 153\,000$

Option ₦163,000 takes off both payments at the end, so the first payment saves no interest. Option ₦160,000 uses simple interest: $360\,000 - 200\,000$. Option ₦253,000 is the debt just **before** the second payment.
""", grow(grow(300000, [10]) - 100000, [10]) - 100000, [grow(300000, [10, 10]) - 200000, 160000, 253000])

q("medium", r"₦1 shares are sold at ₦1.60 each. The company pays a dividend of $12\%$ of the ₦1 value of each share. Find the percentage **yield** on the money invested.",
  r"$7.5\%$", [r"$12\%$", r"$19.2\%$", r"$20\%$"], "A", r"""
Dividend on one share: $12\%$ of ₦1 $= 12$ kobo

Money invested in one share: $160$ kobo

Yield: $\dfrac{12}{160} \times 100\% = 7.5\%$

Option $12\%$ is the rate of dividend, on ₦1 and not on ₦1.60. Option $19.2\%$ multiplies $12\%$ by $1.60$. Option $20\%$ divides $12$ by the extra $60$ kobo.
""", F(12, 160) * 100, [12, 12 * F("1.6"), F(12, 60) * 100])

q("medium", r"₦50,000 is paid into a savings plan at the **end** of each year for $3$ years. The plan pays $10\%$ per annum compound interest. Find the total amount just after the third payment.",
  "₦165,500", ["₦150,000", "₦182,050", "₦115,500"], "B", r"""
- The first payment earns interest for $2$ years: $50\,000 \times 1.1^2 = 60\,500$
- The second earns interest for $1$ year: $50\,000 \times 1.1 = 55\,000$
- The third earns no interest: $50\,000$

Total: $165\,500$

Option ₦150,000 has no interest. Option ₦182,050 gives each payment one year too many, as if it were made at the **start** of the year. Option ₦115,500 forgets the last payment.
""", grow(grow(50000, [10]) + 50000, [10]) + 50000, [150000, grow(165500, [10]), 60500 + 55000])

q("medium", "₦25,000 amounts to ₦27,040 in $2$ years at compound interest. Find the rate per cent per annum.",
  r"$4\%$", [r"$8.16\%$", r"$4.08\%$", r"$2\%$"], "C", r"""
$25\,000\left(1 + \dfrac{r}{100}\right)^2 = 27\,040$

$\left(1 + \dfrac{r}{100}\right)^2 = 1.0816$

$1 + \dfrac{r}{100} = \sqrt{1.0816} = 1.04$

$r = 4$

Option $8.16\%$ is the total increase in $2$ years. Option $4.08\%$ is half of that, which is the **simple** interest rate. Option $2\%$ halves the correct rate again.
""", next(r for r in range(1, 50) if grow(25000, [r, r]) == 27040), [F("8.16"), F("4.08"), 2])

q("medium", r"After a year in which inflation was $25\%$, a chair costs ₦15,000. What did it cost at the beginning of the year?",
  "₦12,000", ["₦11,250", "₦18,750", "₦14,975"], "D", r"""
₦15,000 is $125\%$ of the old price:

old price $= 15\,000 \times \dfrac{100}{125} = 12\,000$

**Check:** $12\,000 + 25\%$ of $12\,000 = 15\,000$ ✓

Option ₦11,250 takes $25\%$ off the **new** price. Option ₦18,750 adds another $25\%$. Option ₦14,975 subtracts ₦25.
""", 15000 / F("1.25"), [grow(15000, [-25]), grow(15000, [25]), 14975])

q("medium", r"An investor buys $2\,000$ shares, each with a nominal value of $50$ kobo, at ₦1.20 each. The company pays a dividend of $10\%$ of the nominal value. The investor then sells all the shares at ₦1.35 each. Find the total gain.",
  "₦400", ["₦300", "₦500", "₦540"], "A", r"""
- Gain from selling: $2\,000 \times (1.35 - 1.20) = 300$
- Dividend: $10\%$ of $50$ kobo $= 5$ kobo per share, and $2\,000 \times 5$ kobo $= 10\,000$ kobo, which is ₦100

Total gain: ₦400

Option ₦300 leaves out the dividend. Option ₦500 uses $10\%$ of ₦1. Option ₦540 uses $10\%$ of the price paid, ₦1.20.
""", 2000 * (F("1.35") - F("1.2")) + 2000 * F("0.05"), [300, 300 + 200, 300 + 240])

free = 200000 + F(1800000, 10) + 2 * 50000
def tax(t): return min(t, 400000) * F(1, 10) + max(t - 400000, 0) * F(1, 5)
q("medium", r"In a certain country, a worker's tax-free allowances are ₦200,000 plus $10\%$ of total income, and ₦50,000 for each child. Tax is $10\%$ on the first ₦400,000 of taxable income and $20\%$ on the rest. Find the yearly tax of a worker who earns ₦1,800,000 a year and has $2$ children.",
  "₦224,000", ["₦320,000", "₦264,000", "₦132,000"], "B", r"""
**Allowances:** $200\,000 + 180\,000 + 2 \times 50\,000 = 480\,000$

**Taxable income:** $1\,800\,000 - 480\,000 = 1\,320\,000$

**Tax:**

- $10\%$ of $400\,000 = 40\,000$
- $20\%$ of $920\,000 = 184\,000$

Total: ₦224,000

Option ₦320,000 forgets the allowances. Option ₦264,000 taxes all the taxable income at $20\%$. Option ₦132,000 taxes all of it at $10\%$.
""", tax(1800000 - free), [tax(1800000), F(1320000, 5), F(1320000, 10)])

q("medium", r"A shop charges VAT at $7.5\%$ on everything it sells. In one month it collects ₦90,000 in VAT. What was the total value of its sales **before** VAT?",
  "₦1,200,000", ["₦1,290,000", "₦675,000", "₦1,110,000"], "C", r"""
Let the sales before VAT be ₦$x$:

$7.5\%$ of $x = 90\,000$

$x = 90\,000 \times \dfrac{100}{7.5} = 1\,200\,000$

Option ₦1,290,000 includes the VAT. Option ₦675,000 multiplies $90\,000$ by $7.5$. Option ₦1,110,000 subtracts the VAT, but ₦1,200,000 is already the value before VAT.
""", 90000 * 100 / F("7.5"), [1290000, 90000 * F("7.5"), 1110000])

# ======================= HARD =======================
q("hard", r"The rate of inflation is $20\%$ per annum. After how many complete years will prices first be **more than double** what they are now?",
  "$4$", ["$5$", "$3$", "$10$"], "D", r"""
Multiply by $1.2$ for each year:

- $1$ year: $1.2$
- $2$ years: $1.44$
- $3$ years: $1.728$
- $4$ years: $2.0736$

The number first passes $2$ after $4$ years.

Option $5$ adds $20\%$ of the **first** price each year: $5 \times 20\% = 100\%$. Option $3$ stops too early, at $1.728$. Option $10$ divides $200$ by $20$.
""", next(n for n in range(1, 50) if grow(1, [20] * n) > 2), [F(100, 20), 3, F(200, 20)])

q("hard", r"For a certain sum of money, the compound interest for $2$ years at $5\%$ per annum is ₦150 more than the simple interest. Find the sum of money.",
  "₦60,000", ["₦3,000", "₦30,000", "₦1,500"], "A", r"""
Let the sum be ₦$P$.

- Simple interest for $2$ years: $0.05P \times 2 = 0.1P$
- Compound interest for $2$ years: $1.05^2P - P = 0.1025P$

The difference is $0.0025P$:

$0.0025P = 150$, so $P = 60\,000$

(The extra money is the interest on the first year's interest: $5\%$ of $5\%$ of $P$.)

Option ₦3,000 takes $5\%$ of $P$ as ₦150. Option ₦30,000 uses $0.005P$. Option ₦1,500 takes $10\%$ of $P$ as ₦150.
""", next(p for p in range(1000, 100000, 500) if grow(p, [5, 5]) - p - F(p, 10) == 150), [150 / F("0.05"), 150 / F("0.005"), 150 / F("0.1")])

x = next(x for x in range(1000, 400000, 1000) if grow(grow(420000, [10]) - x, [10]) == x)
q("hard", r"A loan of ₦420,000 is charged compound interest at $10\%$ per annum. It is paid back in two **equal** payments, one at the end of each year. Find each payment.",
  "₦242,000", ["₦210,000", "₦231,000", "₦254,100"], "B", r"""
Let each payment be ₦$x$.

- After the first payment, the debt is $462\,000 - x$.
- One year later it is $1.1(462\,000 - x)$, and the second payment clears it:

$1.1(462\,000 - x) = x$

$508\,200 = 2.1x$

$x = 242\,000$

Option ₦210,000 has no interest. Option ₦231,000 charges interest for only $1$ year. Option ₦254,100 charges $2$ years' interest on the **whole** loan, although part of it is paid back after $1$ year.
""", x, [210000, grow(420000, [10]) / 2, grow(420000, [10, 10]) / 2])

q("hard", r"Bank A adds interest once a year at $8\%$ per annum. Bank B also pays $8\%$ per annum, but adds the interest every half-year. How much **more** does ₦100,000 earn in one year in Bank B than in Bank A?",
  "₦160", ["₦8,160", "₦4,000", "₦4,160"], "C", r"""
- Bank A: $8\%$ of $100\,000 = 8\,000$
- Bank B pays $4\%$ each half-year: $100\,000 \times 1.04^2 = 108\,160$, so the interest is $8\,160$

Difference: $8\,160 - 8\,000 = 160$

Option ₦8,160 is all the interest from Bank B. Option ₦4,000 is Bank B's interest for the first half-year. Option ₦4,160 is Bank B's interest for the second half-year.
""", grow(100000, [4, 4]) - grow(100000, [8]), [8160, 4000, 4160])

q("hard", "An investor buys $1\\,000$ shares at ₦6.00 each and sells $400$ of them at ₦7.50 each. At what price should each of the remaining shares be sold, so that there is no gain or loss altogether?",
  "₦5.00", ["₦4.50", "₦7.50", "₦3.00"], "D", r"""
- Total cost: $1\,000 \times 6.00 = 6\,000$
- Already received: $400 \times 7.50 = 3\,000$
- Still needed: $6\,000 - 3\,000 = 3\,000$

This must come from $600$ shares:

$3\,000 \div 600 = 5$, so the price is ₦5.00.

Option ₦4.50 takes ₦1.50 off the cost of each share, but the numbers of shares are not equal. Option ₦7.50 divides ₦3,000 by $400$. Option ₦3.00 divides it by $1\,000$.
""", F(6000 - 3000, 600), [6 - F("1.5"), F(3000, 400), F(3000, 1000)])

q("hard", r"₦270,000 is invested in two companies. Company A's ₦1 shares are bought at ₦1.50 each, and Company B's ₦1 shares at ₦1.20 each. Both pay a dividend of $10\%$ of the ₦1 value. The investor receives the **same** dividend from each company. How much was invested in Company A?",
  "₦150,000", ["₦120,000", "₦135,000", "₦180,000"], "A", r"""
Both companies pay $10$ kobo per share. The dividends are equal, so the **numbers of shares** are equal. Let there be $n$ shares of each:

$1.50n + 1.20n = 270\,000$

$2.70n = 270\,000$, so $n = 100\,000$

Money invested in Company A: $1.50 \times 100\,000 = 150\,000$

Option ₦120,000 was invested in Company B. Option ₦135,000 shares the money equally, which gives unequal numbers of shares. Option ₦180,000 is $270\,000 \div 1.50$.
""", next(a for a in range(1000, 270000, 1000) if a / F("1.5") == (270000 - a) / F("1.2")), [120000, 135000, 180000])

q("hard", r"The value of a machine falls by $20\%$ every year. After $3$ years it is worth ₦256,000. What did it cost when it was new?",
  "₦500,000", ["₦640,000", "₦409,600", "₦442,368"], "B", r"""
Each year the value is multiplied by $0.8$:

$C \times 0.8^3 = 256\,000$

$0.512C = 256\,000$

$C = 500\,000$

**Check:** $500\,000 \to 400\,000 \to 320\,000 \to 256\,000$ ✓

Option ₦640,000 takes off $60\%$ of the first cost: $256\,000 \div 0.4$. Option ₦409,600 adds $60\%$ of ₦256,000. Option ₦442,368 adds $20\%$ three times; adding $20\%$ doesn't undo taking off $20\%$.
""", next(c for c in range(1000, 10**6, 1000) if grow(c, [-20] * 3) == 256000), [256000 / F("0.4"), 256000 * F("1.6"), grow(256000, [20] * 3)])

paper.write(sys.argv[1])
