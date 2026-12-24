"""SS1 Fractions, decimals and percentages questions (New General Mathematics SS1, Chapter 3, sections 3.1-3.3).

Original questions that follow the chapter's methods (common denominators, equal division of decimals,
unitary method, percentages on the original amount, I = PRT/100). None copy the book's examples or exercises.
Section 3.4-3.5 (number bases) is covered by questions-ss1-number-bases.csv.
Every answer key is checked by code, and the keyed option must show the computed answer.
Usage: python3 ss1-fractions-decimals-percentages.py <out.csv>
"""
import csv, sys
from fractions import Fraction as F
from decimal import Decimal as D, ROUND_HALF_UP

Q = []  # (subtopic, difficulty, stem, options, correct_letter, explanation, check, key)

def q(sub, diff, stem, answer, distractors, letter, expl, check):
    """Put the answer at `letter` among the distractors."""
    opts = list(distractors)
    opts.insert("ABCD".index(letter), answer)
    Q.append((sub, diff, stem, opts, letter, expl.strip(), check, answer))

def naira(x):
    x = F(x)
    assert x.denominator == 1, x
    return f"₦{int(x):,}"

def frac(x):  # Fraction -> KaTeX, mixed number when > 1
    x = F(x)
    w, r = divmod(x.numerator, x.denominator)
    if r == 0:
        return f"${w}$"
    return f"${w}\\frac{{{r}}}{{{x.denominator}}}$" if w else f"$\\frac{{{r}}}{{{x.denominator}}}$"

def pct(x):
    return f"${D(str(float(x))).normalize():f}\\%$"

S, T = "Mathematics", "Number and Numeration"
FD, PC = "Fractions, decimals and approximations", "Percentages"

# ======================= FRACTIONS AND DECIMALS =======================
q(FD, "easy", "Which of these fractions is the greatest?", frac(F(2, 3)),
  [frac(F(3, 5)), frac(F(5, 8)), frac(F(7, 11))], "D", r"""
Write each fraction as a decimal (or use a common denominator):

- $\frac{3}{5} = 0.6$
- $\frac{5}{8} = 0.625$
- $\frac{7}{11} = 0.636\ldots$
- $\frac{2}{3} = 0.666\ldots$

**Greatest: $\frac{2}{3}$**

**Check with cross-multiplying:** $\frac{2}{3}$ vs $\frac{7}{11}$: $2 \times 11 = 22 > 7 \times 3 = 21$, so $\frac{2}{3}$ is bigger ✓
""", lambda: max([F(3, 5), F(5, 8), F(7, 11), F(2, 3)]) == F(2, 3))

q(FD, "easy", r"Simplify $2\frac{3}{4} + 1\frac{5}{6}$.", frac(F(11, 4) + F(11, 6)),
  [r"$3\frac{8}{10}$", r"$4\frac{5}{12}$", r"$3\frac{7}{12}$"], "B", r"""
**Whole numbers:** $2 + 1 = 3$

**Fractions:** use the common denominator $12$:

$\frac{3}{4} + \frac{5}{6} = \frac{9}{12} + \frac{10}{12} = \frac{19}{12} = 1\frac{7}{12}$

**Total:** $3 + 1\frac{7}{12} = 4\frac{7}{12}$

Option $3\frac{8}{10}$ adds the tops and the bottoms separately, which is never allowed.
""", lambda: F(11, 4) + F(11, 6) == F(55, 12))

q(FD, "easy", "Express $0.375$ as a fraction in its lowest terms.", frac(F(3, 8)),
  [r"$\frac{15}{40}$", r"$\frac{3}{5}$", r"$\frac{37}{100}$"], "A", r"""
$0.375 = \frac{375}{1000}$

Divide the top and bottom by $125$:

$\frac{375 \div 125}{1000 \div 125} = \frac{3}{8}$

**Check:** $3 \div 8 = 0.375$ ✓

$\frac{15}{40}$ has the same value but is not in its lowest terms (divide both by $5$).
""", lambda: F("0.375") == F(3, 8) and F(15, 40) == F(3, 8))

q(FD, "medium", r"Simplify $\left(1\frac{2}{3} + 2\frac{1}{4}\right) \div 4\frac{2}{3}$.", frac((F(5, 3) + F(9, 4)) / F(14, 3)),
  [r"$\frac{56}{47}$", r"$1\frac{1}{4}$", r"$3\frac{11}{12}$"], "C", r"""
**Step 1:** Change to improper fractions and add inside the bracket.

$\frac{5}{3} + \frac{9}{4} = \frac{20}{12} + \frac{27}{12} = \frac{47}{12}$

**Step 2:** Divide by $4\frac{2}{3} = \frac{14}{3}$. To divide, multiply by the reciprocal:

$\frac{47}{12} \div \frac{14}{3} = \frac{47}{12} \times \frac{3}{14} = \frac{47}{56}$

Option $3\frac{11}{12}$ is the bracket alone ($\frac{47}{12}$), before dividing.
""", lambda: (F(5, 3) + F(9, 4)) / F(14, 3) == F(47, 56) and F(47, 12) == 3 + F(11, 12))

q(FD, "medium", r"Evaluate $\dfrac{0.36 \times 0.5}{0.009}$.", "$20$", ["$2$", "$200$", "$0.2$"], "A", r"""
**Numerator:** $0.36 \times 0.5 = 0.18$

**Divide:** make the denominator a whole number by multiplying top and bottom by $1000$:

$\dfrac{0.18}{0.009} = \dfrac{180}{9} = 20$

**Check:** $20 \times 0.009 = 0.18$ ✓
""", lambda: D("0.36") * D("0.5") / D("0.009") == 20)

q(FD, "medium", r"Evaluate $0.047 \times 85$, correct to $3$ significant figures.", "$4.00$", ["$3.99$", "$4.0$", "$3.995$"], "B", r"""
$0.047 \times 85 = 3.995$

To $3$ significant figures, look at the $4$th figure: $3.99\underline{5}$. It is $5$, so round **up**:

$3.99 + 0.01 = 4.00$

Write both zeros: $4.00$ has $3$ significant figures, but $4.0$ has only $2$.
""", lambda: (lambda v: v == D("3.995") and v.quantize(D("0.01"), rounding=ROUND_HALF_UP) == D("4.00"))(D("0.047") * 85))

q(FD, "medium", r"A trader had $360$ oranges. She sold $\frac{5}{12}$ of them in the morning and $\frac{3}{7}$ of the remainder in the afternoon. How many oranges were left?",
  "$120$", ["$90$", "$210$", "$60$"], "D", r"""
**Morning:** $\frac{5}{12} \times 360 = 150$ sold, leaving $360 - 150 = 210$

**Afternoon:** $\frac{3}{7}$ of the **remainder**: $\frac{3}{7} \times 210 = 90$ sold

**Left:** $210 - 90 = 120$ oranges

**Check:** $150 + 90 + 120 = 360$ ✓

Option $210$ is what was left after the morning only.
""", lambda: (lambda r: r - F(3, 7) * r == 120)(360 - F(5, 12) * 360))

q(FD, "medium", r"Given that $3.84 \times 2.5 = 9.6$, evaluate $38.4 \times 0.025$.", "$0.96$", ["$9.6$", "$0.096$", "$96$"], "A", r"""
Compare with the given product:

- $38.4 = 3.84 \times 10$
- $0.025 = 2.5 \div 100$

So $38.4 \times 0.025 = 9.6 \times 10 \div 100 = 9.6 \div 10 = 0.96$

**Rough check:** $40 \times 0.025 = 1$, and $0.96$ is close to $1$ ✓
""", lambda: D("38.4") * D("0.025") == D("0.96") and D("3.84") * D("2.5") == D("9.6"))

q(FD, "hard", r"Ngozi spends $\frac{1}{4}$ of her salary on rent and $\frac{2}{5}$ of the remainder on food. She has ₦27,000 left. What is her salary?",
  naira(27000 / (F(3, 4) * F(3, 5))), ["₦77,143", "₦36,000", "₦45,000"], "C", r"""
**After rent:** $1 - \frac{1}{4} = \frac{3}{4}$ of the salary is left.

**Food:** $\frac{2}{5}$ of **that remainder**, so $\frac{3}{5}$ of the remainder is left:

$\frac{3}{5} \times \frac{3}{4} = \frac{9}{20}$ of the salary is left.

$\frac{9}{20}$ of the salary $=$ ₦27,000

Salary $= 27\,000 \times \frac{20}{9} =$ ₦60,000

**Check:** rent ₦15,000, leaving ₦45,000; food $\frac{2}{5} \times 45\,000 =$ ₦18,000; left ₦27,000 ✓

Option ₦77,143 takes $\frac{2}{5}$ of the whole salary instead of the remainder.
""", lambda: (lambda s: s == 60000 and s - s / 4 - F(2, 5) * (s - s / 4) == 27000)(27000 / (F(3, 4) * F(3, 5))))

q(FD, "hard", r"Simplify $\dfrac{1\frac{1}{2} - \frac{2}{3}}{\frac{5}{6} + 1\frac{1}{4}}$.", frac((F(3, 2) - F(2, 3)) / (F(5, 6) + F(5, 4))),
  [r"$2\frac{1}{2}$", r"$\frac{125}{72}$", r"$\frac{1}{2}$"], "B", r"""
**Top:** $\frac{3}{2} - \frac{2}{3} = \frac{9}{6} - \frac{4}{6} = \frac{5}{6}$

**Bottom:** $\frac{5}{6} + \frac{5}{4} = \frac{10}{12} + \frac{15}{12} = \frac{25}{12}$

**Divide:** $\frac{5}{6} \div \frac{25}{12} = \frac{5}{6} \times \frac{12}{25} = \frac{60}{150} = \frac{2}{5}$

Option $2\frac{1}{2}$ divides the wrong way round ($\frac{25}{12} \div \frac{5}{6}$).
""", lambda: (F(3, 2) - F(2, 3)) / (F(5, 6) + F(5, 4)) == F(2, 5))

# ======================= PERCENTAGES =======================
q(PC, "easy", r"Express $\frac{3}{8}$ as a percentage.", pct(F(3, 8) * 100), [r"$38\%$", r"$3.8\%$", r"$0.375\%$"], "C", r"""
To change a fraction to a percentage, multiply by $100\%$:

$\frac{3}{8} \times 100\% = \frac{300}{8}\% = 37.5\%$

Option $0.375\%$ forgets to multiply by $100$: $\frac{3}{8} = 0.375$, which is $37.5\%$.
""", lambda: F(3, 8) * 100 == F(75, 2))

q(PC, "easy", "Find $35\\%$ of ₦2,400.", naira(F(35, 100) * 2400), ["₦84", "₦686", "₦1,560"], "A", r"""
$35\%$ of ₦2,400 $= \frac{35}{100} \times 2400 = 35 \times 24 =$ ₦840

**Check:** $10\%$ is ₦240, so $30\%$ is ₦720 and $5\%$ is ₦120. $720 + 120 = 840$ ✓

Option ₦1,560 is the $65\%$ that remains.
""", lambda: F(35, 100) * 2400 == 840)

q(PC, "easy", "A student scored $42$ out of $60$ in a test. What is the score as a percentage?", pct(F(42, 60) * 100),
  [r"$42\%$", r"$60\%$", r"$18\%$"], "D", r"""
Write the score as a fraction of the total, then multiply by $100\%$:

$\frac{42}{60} \times 100\% = \frac{7}{10} \times 100\% = 70\%$
""", lambda: F(42, 60) * 100 == 70)

q(PC, "easy", "Increase $250$ by $30\\%$.", "$325$", ["$280$", "$75$", "$175$"], "B", r"""
$30\%$ of $250 = \frac{30}{100} \times 250 = 75$

New value $= 250 + 75 = 325$

**Or in one step:** $130\%$ of $250 = \frac{130}{100} \times 250 = 325$

Option $75$ is only the increase, and $175$ is a **decrease** of $30\%$.
""", lambda: F(130, 100) * 250 == 325)

q(PC, "easy", "Find the simple interest on ₦8,000 for $3$ years at $5\\%$ per annum.", naira(F(8000 * 5 * 3, 100)),
  ["₦400", "₦9,200", "₦12,000"], "A", r"""
Use $I = \dfrac{PRT}{100}$ with $P = 8000$, $R = 5$, $T = 3$:

$I = \dfrac{8000 \times 5 \times 3}{100} = \dfrac{120\,000}{100} =$ ₦1,200

Option ₦400 is the interest for one year only, and ₦9,200 is the **amount** (principal + interest).
""", lambda: F(8000 * 5 * 3, 100) == 1200)

q(PC, "medium", "The price of a bag of rice rose from ₦1,600 to ₦1,880. Find the percentage increase.", pct(F(280, 1600) * 100),
  [r"$14.9\%$", r"$28\%$", r"$15\%$"], "C", r"""
**Increase:** ₦1,880 $-$ ₦1,600 $=$ ₦280

The percentage is always worked out on the **original** amount:

$\frac{280}{1600} \times 100\% = \frac{28}{160} \times 100\% = 17.5\%$

Option $14.9\%$ divides by the new price ($\frac{280}{1880}$) instead of the original price.
""", lambda: F(280, 1600) * 100 == F(35, 2))

q(PC, "medium", "A bag is bought for ₦3,200 and sold at a profit of $15\\%$. Find the selling price.", naira(F(115, 100) * 3200),
  ["₦3,215", "₦480", "₦2,720"], "D", r"""
Profit is worked out on the **cost price**.

Selling price $= 115\%$ of cost price

$= \frac{115}{100} \times 3200 = 115 \times 32 =$ ₦3,680

**Check:** profit $= 15\%$ of ₦3,200 $=$ ₦480, and $3200 + 480 = 3680$ ✓

Option ₦480 is the profit, not the selling price.
""", lambda: F(115, 100) * 3200 == 3680)

q(PC, "medium", "A trader buys a fan for ₦4,500 and sells it for ₦3,780. Find the percentage gain or loss.", r"A loss of $16\%$",
  [r"A loss of $19\%$", r"A gain of $16\%$", r"A loss of $84\%$"], "B", r"""
The selling price is less than the cost price, so there is a **loss**:

Loss $=$ ₦4,500 $-$ ₦3,780 $=$ ₦720

Loss per cent (on the cost price):

$\frac{720}{4500} \times 100\% = 16\%$

Option "$19\%$" divides by the selling price, and "$84\%$" is the selling price as a percentage of the cost price.
""", lambda: F(4500 - 3780, 4500) * 100 == 16)

q(PC, "medium", "After a $20\\%$ discount, a shirt costs ₦4,800. What was the original price?", naira(F(4800 * 100, 80)),
  ["₦5,760", "₦3,840", "₦5,000"], "A", r"""
After a $20\%$ discount, the customer pays $80\%$ of the original price.

$80\%$ of the original price $=$ ₦4,800

$1\%$ of the original price $= 4800 \div 80 =$ ₦60

$100\%$ of the original price $= 60 \times 100 =$ ₦6,000

**Check:** $20\%$ of ₦6,000 is ₦1,200, and $6000 - 1200 = 4800$ ✓

Option ₦5,760 adds $20\%$ of ₦4,800, but the discount was $20\%$ of the **original** price.
""", lambda: F(4800 * 100, 80) == 6000 and 6000 * F(80, 100) == 4800)

q(PC, "medium", "At what rate per cent per annum will ₦12,000 earn ₦2,160 simple interest in $3$ years?", pct(F(100 * 2160, 12000 * 3)),
  [r"$18\%$", r"$7.2\%$", r"$3\%$"], "D", r"""
Make $R$ the subject of $I = \dfrac{PRT}{100}$:

$R = \dfrac{100 \times I}{P \times T} = \dfrac{100 \times 2160}{12\,000 \times 3} = \dfrac{216\,000}{36\,000} = 6$

The rate is $6\%$ per annum.

**Check:** $\dfrac{12\,000 \times 6 \times 3}{100} = 2160$ ✓

Option $18\%$ is the total for all $3$ years.
""", lambda: F(100 * 2160, 12000 * 3) == 6)

q(PC, "medium", "For how many years must ₦5,000 be invested at $4.5\\%$ per annum to earn ₦900 simple interest?", "$4$ years",
  ["$2$ years", "$6$ years", "$4.5$ years"], "C", r"""
Make $T$ the subject of $I = \dfrac{PRT}{100}$:

$T = \dfrac{100 \times I}{P \times R} = \dfrac{100 \times 900}{5000 \times 4.5} = \dfrac{90\,000}{22\,500} = 4$

**Check:** $\dfrac{5000 \times 4.5 \times 4}{100} = 900$ ✓
""", lambda: F(100 * 900) / (5000 * F(9, 2)) == 4)

q(PC, "hard", "By selling a phone for ₦37,500, a dealer makes a profit of $25\\%$. Find the cost price.", naira(F(37500 * 100, 125)),
  ["₦28,125", "₦46,875", "₦12,500"], "B", r"""
Profit is on the cost price, so the selling price is $125\%$ of the cost price.

$125\%$ of cost price $=$ ₦37,500

$1\%$ of cost price $= 37\,500 \div 125 =$ ₦300

Cost price $= 300 \times 100 =$ ₦30,000

**Check:** $25\%$ of ₦30,000 is ₦7,500, and $30\,000 + 7\,500 = 37\,500$ ✓

Option ₦28,125 takes $25\%$ off the **selling** price, but the profit is $25\%$ of the cost price.
""", lambda: F(37500 * 100, 125) == 30000 and 30000 * F(125, 100) == 37500)

q(PC, "hard", "The price of a radio is increased by $20\\%$. Later, the new price is reduced by $20\\%$. What is the overall change in price?",
  r"A decrease of $4\%$", ["No change", r"An increase of $4\%$", r"A decrease of $2\%$"], "A", r"""
Take the original price as ₦100.

**After a $20\%$ increase:** $120\%$ of ₦100 $=$ ₦120

**After a $20\%$ decrease:** the $20\%$ is of the **new** price, ₦120:

$80\%$ of ₦120 $=$ ₦96

₦96 is ₦4 less than ₦100, so the price has **decreased by $4\%$**.

The two changes don't cancel out, because the second $20\%$ is of a bigger amount.
""", lambda: F(120, 100) * F(80, 100) == F(96, 100))

q(PC, "hard", "Find the amount when ₦15,000 is invested for $2$ years $6$ months at $8\\%$ simple interest per annum.",
  naira(15000 + F(15000 * 8, 100) * F(5, 2)), ["₦3,000", "₦17,400", "₦18,120"], "D", r"""
$T$ must be in years: $2$ years $6$ months $= 2\frac{1}{2}$ years.

$I = \dfrac{PRT}{100} = \dfrac{15\,000 \times 8 \times 2\frac{1}{2}}{100} = 150 \times 8 \times 2.5 =$ ₦3,000

**Amount** $=$ principal $+$ interest $= 15\,000 + 3\,000 =$ ₦18,000

Option ₦18,120 writes $2$ years $6$ months as $2.6$ years, and ₦17,400 uses $2$ years only.
""", lambda: 15000 + F(15000 * 8, 100) * F(5, 2) == 18000 and 15000 + F(15000 * 8, 100) * F(26, 10) == 18120)

q(PC, "hard", "A television costs ₦80,000 cash. On hire purchase, the buyer pays a deposit of ₦20,000 and $10$ monthly payments of ₦6,800. What percentage more is paid on hire purchase?",
  pct(F(20000 + 10 * 6800 - 80000, 80000) * 100), [r"$9.1\%$", r"$8\%$", r"$12\%$"], "C", r"""
**Hire purchase price:** ₦20,000 $+ 10 \times$ ₦6,800 $=$ ₦20,000 $+$ ₦68,000 $=$ ₦88,000

**Extra paid:** ₦88,000 $-$ ₦80,000 $=$ ₦8,000

As a percentage of the **cash price** (the original):

$\frac{8000}{80\,000} \times 100\% = 10\%$

Option $9.1\%$ divides by the hire purchase price instead.
""", lambda: F(20000 + 10 * 6800 - 80000, 80000) * 100 == 10)

q(PC, "hard", "A school has 1,200 students, and $45\\%$ of them are girls. If $30\\%$ of the girls and $40\\%$ of the boys wear glasses, what percentage of all the students wear glasses?",
  pct(F(1200 * 45 // 100 * 30 + (1200 - 1200 * 45 // 100) * 40, 1200)), [r"$35\%$", r"$70\%$", r"$36.5\%$"], "B", r"""
**Girls:** $45\%$ of $1200 = 540$. Boys: $1200 - 540 = 660$.

**With glasses:**

- Girls: $30\%$ of $540 = 162$
- Boys: $40\%$ of $660 = 264$
- Total: $162 + 264 = 426$

**Percentage of the school:** $\frac{426}{1200} \times 100\% = 35.5\%$

Option $35\%$ averages $30\%$ and $40\%$, which only works if there are equal numbers of boys and girls.
""", lambda: F(162 + 264, 1200) * 100 == F(71, 2) and F(45, 100) * 1200 == 540)

# ---------- checks + write ----------
fail = 0
for i, (sub, diff, stem, opts, correct, expl, check, key) in enumerate(Q, 1):
    if not check():
        print(f"Q{i} FAILED check: {stem}"); fail += 1
    if len(set(opts)) != len(opts):
        print(f"Q{i} duplicate options"); fail += 1
    if opts["ABCD".index(correct)] != key:
        print(f"Q{i} keyed option mismatch"); fail += 1
if fail:
    sys.exit(1)

out = sys.argv[1]
with open(out, "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["subject","topic","subtopic","difficulty","question","option_a","option_b","option_c","option_d","option_e","correct","explanation","video_url","video_free"])
    for sub, diff, stem, opts, correct, expl, *_ in Q:
        w.writerow([S, T, sub, diff, stem, *opts, "", correct, expl, "", "no"])

from collections import Counter
print(f"{len(Q)} questions written to {out}")
for sub in (FD, PC):
    print(sub, dict(Counter(x[1] for x in Q if x[0] == sub)))
print("difficulty:", dict(Counter(x[1] for x in Q)))
print("answers:", dict(sorted(Counter(x[4] for x in Q).items())))
for x in Q:  # show each computed key next to its stem, for a final read-through
    print(f"  {x[4]} {x[7]:<22} {x[2][:70]}")
