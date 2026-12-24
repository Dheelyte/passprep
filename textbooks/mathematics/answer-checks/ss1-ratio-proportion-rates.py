"""SS1 Ratio, rate and proportion questions (New General Mathematics SS1, Chapter 13).

Original questions that follow the chapter: simplifying and completing ratios, increasing and
decreasing in a ratio, comparing ratios, scales, rates (pay, speed, density, birth rate),
direct and inverse proportion, and proportional division, including naira-months.
None copy the book's examples or exercises, and none repeat the seed questions.

Checks: see mcq.py. Every key and every distractor's mistake is computed from the data.
Usage: python3 ss1-ratio-proportion-rates.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from mcq import Paper, Ratio

paper = Paper("Mathematics", "Number and Numeration")
SUB = "Ratio, proportion and rates"
def q(diff, *rest, **kw): paper.q(diff, SUB, *rest, **kw)

# ======================= EASY =======================
q("easy", "Express the ratio 45 cm to 1.2 m in its simplest form.",
  "$3 : 8$", ["$8 : 3$", "$75 : 2$", "$3 : 5$"], "A", r"""
Both quantities must be in the **same unit** first: $1.2$ m $= 120$ cm.

$45 : 120 = \dfrac{45}{15} : \dfrac{120}{15} = 3 : 8$

Option $8 : 3$ is in the wrong order; 45 cm comes first in the question. Option $75 : 2$ compares $45$ with $1.2$ without changing the units. Option $3 : 5$ compares $45$ cm with the remaining $75$ cm, not with the whole $120$ cm.
""", Ratio(45, 120), [Ratio(120, 45), Ratio(45, F(12, 10)), Ratio(45, 120 - 45)])

q("easy", "If $18 : x = 3 : 7$, find $x$.",
  "$42$", ["$22$", "$126$", "$6$"], "B", r"""
Write the ratios as fractions:

$\dfrac{18}{x} = \dfrac{3}{7}$

$3x = 18 \times 7 = 126$, so $x = 42$

**Check:** $18 : 42 = 3 : 7$ (divide both by $6$) ✓

Option $22$ adds $4$ because $7$ is $4$ more than $3$; ratios are about multiplying, not adding. Option $126$ forgets to divide by $3$. Option $6$ is the multiplier $18 \div 3$, not $x$.
""", F(18 * 7, 3), [18 + (7 - 3), 18 * 7, F(18, 3)])

q("easy", "₦4,500 is shared between two sisters in the ratio $4 : 5$. How much is the larger share?",
  "₦2,500", ["₦2,000", "₦900", "₦500"], "C", r"""
$4 + 5 = 9$ equal parts.

One part $=$ ₦4,500 $\div\ 9 =$ ₦500

Larger share $= 5$ parts $=$ ₦2,500

**Check:** ₦2,000 $+$ ₦2,500 $=$ ₦4,500 ✓

Option ₦2,000 is the smaller share. Option ₦900 divides by $5$ instead of by the total number of parts. Option ₦500 is only one part.
""", F(5, 9) * 4500, [F(4, 9) * 4500, F(4500, 5), F(4500, 9)])

q("easy", "A painter is paid ₦8,400 for 6 hours of work. At the same rate, how much is the painter paid for 10 hours?",
  "₦14,000", ["₦5,040", "₦84,000", "₦1,400"], "D", r"""
Find the rate for **one** hour first:

₦8,400 $\div\ 6 =$ ₦1,400 per hour

For $10$ hours: $10 \times$ ₦1,400 $=$ ₦14,000

Option ₦5,040 multiplies by $\frac{6}{10}$ instead of $\frac{10}{6}$; more hours should give more pay. Option ₦84,000 multiplies the 6-hour pay by $10$. Option ₦1,400 is the pay for one hour.
""", F(8400, 6) * 10, [8400 * F(6, 10), 8400 * 10, F(8400, 6)])

q("easy", "A generator uses 15 litres of petrol in 6 hours. How many litres will it use in 10 hours at the same rate?",
  "$25$ litres", ["$9$ litres", "$19$ litres", "$2.5$ litres"], "A", r"""
In $1$ hour it uses $15 \div 6 = 2.5$ litres.

In $10$ hours it uses $10 \times 2.5 = 25$ litres.

Option $9$ litres uses $\frac{6}{10}$ instead of $\frac{10}{6}$. Option $19$ litres adds $4$ because the time is $4$ hours longer. Option $2.5$ litres is the amount for one hour only.
""", F(15, 6) * 10, [15 * F(6, 10), 15 + (10 - 6), F(15, 6)])

q("easy", "A town has 54,000 people and an area of 45 km². What is its population density?",
  "1,200 people per km²", ["12,000 people per km²", "2,430,000 people per km²", "120 people per km²"], "B", r"""
Population density is the number of people **per** square kilometre, so divide people by area:

$\dfrac{54\,000}{45} = 1\,200$ people per km²

**Check:** $1\,200 \times 45 = 54\,000$ ✓

Option 12,000 has the decimal point one place out; it would need an area of $4.5$ km². Option 2,430,000 multiplies instead of dividing. Option 120 would need an area of $450$ km².
""", F(54000, 45), [54000 / F(45, 10), 54000 * 45, F(54000, 450)])

q("easy", "A trader increases the price of a chair in the ratio $5 : 4$. The old price was ₦6,400. What is the new price?",
  "₦8,000", ["₦5,120", "₦32,000", "₦1,600"], "C", r"""
Increasing in the ratio $5 : 4$ means new price $:$ old price $= 5 : 4$.

New price $= \dfrac{5}{4} \times$ ₦6,400 $= 5 \times$ ₦1,600 $=$ ₦8,000

Option ₦5,120 multiplies by $\frac{4}{5}$, which is a **decrease**. Option ₦32,000 multiplies by $5$ and forgets to divide by $4$. Option ₦1,600 is only the amount of the increase.
""", F(5, 4) * 6400, [F(4, 5) * 6400, 5 * 6400, F(1, 4) * 6400])

q("easy", r"The scale of a map is $1 : 50\,000$. Two villages are 6 cm apart on the map. How far apart are they on the ground?",
  "$3$ km", ["$30$ km", "$0.3$ km", "$300$ km"], "D", r"""
$1$ cm on the map is $50\,000$ cm on the ground, so $6$ cm is

$6 \times 50\,000 = 300\,000$ cm

$1$ km $= 1\,000$ m $= 100\,000$ cm, so the distance is $\dfrac{300\,000}{100\,000} = 3$ km

The other options change cm to km wrongly. Option $30$ km divides by $10\,000$. Option $0.3$ km divides by $1\,000\,000$. Option $300$ km divides by $1\,000$.
""", F(6 * 50000, 100000), [F(300000, 10000), F(300000, 1000000), F(300000, 1000)])

# ======================= MEDIUM =======================
four = {"$5 : 8$": F(5, 8), "$7 : 12$": F(7, 12), "$3 : 5$": F(3, 5), "$11 : 20$": F(11, 20)}
top = max(four.values())
q("medium", "Which of these ratios is the greatest?",
  "$5 : 8$", ["$7 : 12$", "$3 : 5$", "$11 : 20$"], "A", r"""
Write each ratio as a fraction, then as a decimal (this is the form $n : 1$):

- $5 : 8 = \frac{5}{8} = 0.625$
- $7 : 12 = \frac{7}{12} \approx 0.583$
- $3 : 5 = \frac{3}{5} = 0.6$
- $11 : 20 = \frac{11}{20} = 0.55$

The greatest is $5 : 8$.

Option $11 : 20$ has the biggest numbers but is actually the smallest ratio. Option $7 : 12$ and option $3 : 5$ are both less than $0.625$.
""", Ratio(top.numerator, top.denominator), [Ratio(7, 12), Ratio(3, 5), Ratio(11, 20)])

q("medium", "On a plan, 4 cm represents 3 km. Write the scale in the form $1 : n$.",
  r"$1 : 75\,000$", ["$1 : 750$", r"$1 : 300\,000$", r"$1 : 7\,500$"], "B", r"""
Put both lengths in cm: $3$ km $= 3 \times 100\,000 = 300\,000$ cm.

$4 : 300\,000 = 1 : \dfrac{300\,000}{4} = 1 : 75\,000$

Option $1 : 300\,000$ forgets to divide by $4$. Option $1 : 750$ takes $1$ km as $1\,000$ cm (it is $1\,000$ **metres**). Option $1 : 7\,500$ takes $1$ km as $10\,000$ cm.
""", Ratio(4, 300000), [Ratio(4, 3 * 1000), Ratio(1, 300000), Ratio(4, 3 * 10000)])

q("medium", r"Express $\frac{2}{3} : \frac{5}{6} : \frac{1}{2}$ as a ratio of whole numbers in its simplest form.",
  "$4 : 5 : 3$", ["$2 : 5 : 1$", "$3 : 6 : 2$", "$3 : 5 : 4$"], "C", r"""
Multiply every fraction by the LCM of the denominators. The LCM of $3$, $6$ and $2$ is $6$:

$\dfrac{2}{3} \times 6 = 4, \quad \dfrac{5}{6} \times 6 = 5, \quad \dfrac{1}{2} \times 6 = 3$

The ratio is $4 : 5 : 3$.

Option $2 : 5 : 1$ uses the numerators only. Option $3 : 6 : 2$ uses the denominators only. Option $3 : 5 : 4$ has the parts in reverse order.
""", Ratio(F(2, 3), F(5, 6), F(1, 2)), [Ratio(2, 5, 1), Ratio(3, 6, 2), Ratio(F(1, 2), F(5, 6), F(2, 3))])

q("medium", "If $a : b = 2 : 3$ and $b : c = 4 : 5$, find $a : c$.",
  "$8 : 15$", ["$2 : 5$", "$5 : 6$", "$15 : 8$"], "D", r"""
Make $b$ the same in both ratios. The LCM of $3$ and $4$ is $12$:

- $a : b = 2 : 3 = 8 : 12$
- $b : c = 4 : 5 = 12 : 15$

So $a : b : c = 8 : 12 : 15$ and $a : c = 8 : 15$.

**Check:** $\dfrac{a}{c} = \dfrac{a}{b} \times \dfrac{b}{c} = \dfrac{2}{3} \times \dfrac{4}{5} = \dfrac{8}{15}$ ✓

Option $2 : 5$ takes the first and last numbers, but $b$ is $3$ in one ratio and $4$ in the other. Option $5 : 6$ divides the fractions instead of multiplying: $\frac{2}{3} \div \frac{4}{5}$. Option $15 : 8$ is $c : a$.
""", Ratio(2 * 4, 3 * 5), [Ratio(2, 5), Ratio(F(2, 3) / F(4, 5), 1), Ratio(15, 8)])

q("medium", "8 workers can build a wall in 15 days. Working at the same rate, how many days will 12 workers take?",
  "$10$ days", ["$22.5$ days", "$11$ days", "$120$ days"], "A", r"""
More workers take **less** time, so this is inverse proportion. The total work stays the same:

$8 \times 15 = 120$ worker-days

$12$ workers take $120 \div 12 = 10$ days.

Option $22.5$ days treats it as direct proportion, $15 \times \frac{12}{8}$; more workers should not take longer. Option $11$ days takes off $4$ days for the $4$ extra workers. Option $120$ days is the time for one worker.
""", F(8 * 15, 12), [15 * F(12, 8), 15 - (12 - 8), 8 * 15])

q("medium", "A bus travels 54 km in 40 minutes. What is its average speed in km/h?",
  "$81$ km/h", ["$36$ km/h", "$135$ km/h", "$94$ km/h"], "B", r"""
In $1$ minute the bus goes $\dfrac{54}{40}$ km, so in $60$ minutes it goes

$\dfrac{54}{40} \times 60 = 81$ km

Its speed is $81$ km/h.

**Check:** $40$ minutes is $\frac{2}{3}$ of an hour, and $\frac{2}{3} \times 81 = 54$ ✓

Option $36$ km/h multiplies by $\frac{40}{60}$ instead of dividing. Option $135$ km/h writes $40$ minutes as $0.4$ hours; it is $\frac{2}{3}$ of an hour. Option $94$ km/h adds the two numbers.
""", F(54, 40) * 60, [54 * F(40, 60), 54 / F(4, 10), 54 + 40])

q("medium", "₦72,000 is shared among Ada, Bisi and Chika in the ratio $2 : 3 : 4$. How much more does Chika get than Ada?",
  "₦16,000", ["₦8,000", "₦32,000", "₦48,000"], "C", r"""
$2 + 3 + 4 = 9$ parts, so one part $=$ ₦72,000 $\div\ 9 =$ ₦8,000.

Chika has $4 - 2 = 2$ parts more than Ada:

$2 \times$ ₦8,000 $=$ ₦16,000

**Check:** Chika gets ₦32,000 and Ada gets ₦16,000; the difference is ₦16,000 ✓

Option ₦8,000 is one part. Option ₦32,000 is all of Chika's share. Option ₦48,000 adds Ada's and Chika's shares instead of subtracting.
""", F(4 - 2, 9) * 72000, [F(72000, 9), F(4, 9) * 72000, F(4 + 2, 9) * 72000])

q("medium", "An alloy is made of copper and zinc in the ratio $7 : 3$ by mass. A piece of the alloy contains 84 g of copper. What is the mass of the whole piece?",
  "$120$ g", ["$36$ g", "$196$ g", "$58.8$ g"], "D", r"""
Copper is $7$ parts out of $7 + 3 = 10$.

$7$ parts $= 84$ g, so $1$ part $= 12$ g and $10$ parts $= 120$ g.

**Check:** the zinc is $36$ g, and $84 : 36 = 7 : 3$ ✓

Option $36$ g is the zinc only. Option $196$ g is $84 \times \frac{7}{3}$, which treats $84$ g as the zinc and finds the copper. Option $58.8$ g is $\frac{7}{10}$ of $84$, which treats $84$ g as the whole piece.
""", 84 / F(7, 10), [84 * F(3, 7), 84 * F(7, 3), 84 * F(7, 10)])

q("medium", "In a sale, prices are reduced in the ratio $7 : 10$. A bag now costs ₦4,900. What was its price before the sale?",
  "₦7,000", ["₦3,430", "₦2,100", "₦8,330"], "A", r"""
New price $:$ old price $= 7 : 10$, so ₦4,900 is $7$ parts.

One part $=$ ₦4,900 $\div\ 7 =$ ₦700

Old price $= 10$ parts $=$ ₦7,000

Option ₦3,430 reduces ₦4,900 again; the old price must be **more** than the sale price. Option ₦2,100 is the amount taken off. Option ₦8,330 adds $\frac{7}{10}$ of ₦4,900 to it.
""", 4900 / F(7, 10), [4900 * F(7, 10), 4900 / F(7, 10) - 4900, 4900 + 4900 * F(7, 10)])

q("medium", "In a town of 45,000 people, 936 babies were born in one year. Find the birth rate per 1,000 people.",
  "$20.8$", ["$2.08$", "$0.0208$", "$208$"], "B", r"""
$45\,000$ people is $45$ groups of $1\,000$:

$\dfrac{936}{45} = 20.8$ births per $1\,000$ people

This is the same as $\dfrac{936}{45\,000} \times 1\,000$.

Option $0.0208$ is the rate per **person**. Option $2.08$ is the rate per $100$ people. Option $208$ is the rate per $10\,000$ people.
""", F(936, 45000) * 1000, [F(936, 45000) * 100, F(936, 45000), F(936, 45000) * 10000])

q("medium", "An athlete runs 100 m in 16 seconds. What is this speed in km/h?",
  "$22.5$ km/h", ["$6.25$ km/h", "$375$ km/h", r"$22\,500$ km/h"], "C", r"""
Speed $= \dfrac{100}{16} = 6.25$ m/s

There are $3\,600$ seconds in an hour, so in one hour the athlete would run

$6.25 \times 3\,600 = 22\,500$ m $= 22.5$ km

The speed is $22.5$ km/h.

Option $6.25$ is the speed in m/s. Option $375$ is the speed in metres per **minute**. Option $22\,500$ is in metres per hour; it still has to be divided by $1\,000$.
""", F(100, 16) * 3600 / 1000, [F(100, 16), F(100, 16) * 60, F(100, 16) * 3600])

# ======================= HARD =======================
x, y, z = 2 * 2, 5 * 2, 5 * 3   # X:Y = 2:5 and Y:Z = 2:3 with Y = 10 parts
assert F(x, y) == F(2, 5) and F(y, z) == F(2, 3)
q("hard", "X, Y and Z share ₦87,000. For every ₦2 that X gets, Y gets ₦5. For every ₦2 that Y gets, Z gets ₦3. How much does Y get?",
  "₦30,000", ["₦12,000", "₦45,000", "₦43,500"], "D", r"""
$X : Y = 2 : 5$ and $Y : Z = 2 : 3$. Make Y the same in both; the LCM of $5$ and $2$ is $10$:

- $X : Y = 4 : 10$
- $Y : Z = 10 : 15$

So $X : Y : Z = 4 : 10 : 15$, which is $29$ parts.

One part $=$ ₦87,000 $\div\ 29 =$ ₦3,000, so Y gets $10 \times$ ₦3,000 $=$ ₦30,000.

**Check:** ₦12,000 $+$ ₦30,000 $+$ ₦45,000 $=$ ₦87,000 ✓

Option ₦12,000 is X's share and option ₦45,000 is Z's share. Option ₦43,500 uses the ratio $2 : 5 : 3$, but Y is $5$ parts in one ratio and $2$ parts in the other.
""", F(y, x + y + z) * 87000, [F(x, x + y + z) * 87000, F(z, x + y + z) * 87000, F(5, 2 + 5 + 3) * 87000])

am, bo = 300 * 12, 400 * 6
q("hard", "Amina starts a business with ₦300,000. Six months later, Bola joins with ₦400,000. At the end of the first year the profit is ₦210,000, shared according to the money invested and the time it was invested. How much does Amina get?",
  "₦126,000", ["₦90,000", "₦84,000", "₦140,000"], "A", r"""
Multiply each amount by the number of months it was invested ("naira-months"):

- Amina: ₦300,000 for $12$ months gives $300\,000 \times 12 = 3\,600\,000$
- Bola: ₦400,000 for $6$ months gives $400\,000 \times 6 = 2\,400\,000$

Ratio $= 36 : 24 = 3 : 2$

Amina gets $\dfrac{3}{5} \times$ ₦210,000 $=$ ₦126,000

Option ₦90,000 ignores the time and shares in the ratio $3 : 4$. Option ₦84,000 is Bola's share. Option ₦140,000 ignores the amounts and shares by time only, $12 : 6$.
""", F(am, am + bo) * 210000, [F(3, 7) * 210000, F(bo, am + bo) * 210000, F(12, 18) * 210000])

q("hard", "6 men can clear a field in 10 days. After 4 days, 3 more men join them. If all the men work at the same rate, how many **more** days will it take to finish?",
  "$4$ days", ["$6$ days", "$8$ days", r"$\frac{20}{3}$ days"], "B", r"""
The whole job is $6 \times 10 = 60$ man-days.

In the first $4$ days, $6 \times 4 = 24$ man-days are done, so $60 - 24 = 36$ are left.

Now there are $6 + 3 = 9$ men: $36 \div 9 = 4$ more days.

Option $6$ days is the time left if nobody joins. Option $8$ days is the total time, including the first $4$ days. Option $\frac{20}{3}$ days is $60 \div 9$, the time for $9$ men to do the **whole** job.
""", F(60 - 24, 9), [10 - 4, 4 + F(60 - 24, 9), F(60, 9)])

q("hard", "A driver goes from Town P to Town Q, 120 km away, at 60 km/h. She returns by the same road at 40 km/h. Find her average speed for the whole journey.",
  "$48$ km/h", ["$50$ km/h", "$100$ km/h", "$24$ km/h"], "C", r"""
Average speed $= \dfrac{\text{total distance}}{\text{total time}}$

- Going: $120 \div 60 = 2$ hours
- Returning: $120 \div 40 = 3$ hours

Average speed $= \dfrac{120 + 120}{2 + 3} = \dfrac{240}{5} = 48$ km/h

Option $50$ km/h is the mean of $60$ and $40$. That is wrong because she spends more time at the slower speed. Option $100$ km/h adds the speeds. Option $24$ km/h uses the distance one way only, $120 \div 5$.
""", F(240) / (F(120, 60) + F(120, 40)), [F(60 + 40, 2), 60 + 40, F(120) / (F(120, 60) + F(120, 40))])

sal = F(10, 100) * 250000
rest = 250000 - sal
q("hard", r"X and Y invest ₦200,000 and ₦300,000 in a business. X, the manager, first takes $10\%$ of the profit. The rest is shared in the ratio of their investments. If the profit is ₦250,000, how much does X get altogether?",
  "₦115,000", ["₦90,000", "₦100,000", "₦125,000"], "D", r"""
**As manager:** $10\%$ of ₦250,000 $=$ ₦25,000

**The rest:** ₦250,000 $-$ ₦25,000 $=$ ₦225,000, shared in the ratio $200\,000 : 300\,000 = 2 : 3$

X's part of the rest $= \dfrac{2}{5} \times$ ₦225,000 $=$ ₦90,000

**Altogether:** ₦25,000 $+$ ₦90,000 $=$ ₦115,000

Option ₦90,000 leaves out the manager's $10\%$. Option ₦100,000 shares the whole profit in the ratio $2 : 3$ and ignores the $10\%$. Option ₦125,000 shares the whole profit and then adds ₦25,000, so the ₦25,000 is counted twice.
""", sal + F(2, 5) * rest, [F(2, 5) * rest, F(2, 5) * 250000, F(2, 5) * 250000 + sal])

k = [k for k in range(1, 200) if F(5 * k, 3 * k + 6) == F(5, 4)]
assert len(k) == 1; k = k[0]
q("hard", "In a class, the ratio of boys to girls is $5 : 3$. When 6 more girls join, the ratio becomes $5 : 4$. How many boys are in the class?",
  "$30$", ["$18$", "$24$", "$48$"], "A", r"""
The number of boys does not change, and it is $5$ parts in both ratios. So the parts are the same size, and the girls go from $3$ parts to $4$ parts.

$1$ part $= 6$ girls, so the number of boys is $5 \times 6 = 30$.

**Check:** before, $30 : 18 = 5 : 3$; after, $30 : 24 = 5 : 4$ ✓

Option $18$ is the number of girls before, and option $24$ is the number of girls after. Option $48$ is the size of the whole class before the $6$ girls joined.
""", 5 * k, [3 * k, 3 * k + 6, 8 * k])

km = F(20000, 100000)
q("hard", r"A map has a scale of $1 : 20\,000$. A farm covers 15 cm² on the map. What is the area of the farm on the ground?",
  "$0.6$ km²", ["$3$ km²", "$0.04$ km²", "$75$ km²"], "B", r"""
$1$ cm on the map $= 20\,000$ cm $= 0.2$ km on the ground.

For **area**, square the length scale:

$1$ cm² $= 0.2 \times 0.2 = 0.04$ km²

$15$ cm² $= 15 \times 0.04 = 0.6$ km²

Option $3$ km² multiplies by $0.2$, which is the scale for lengths, not areas. Option $0.04$ km² is the area shown by $1$ cm² only. Option $75$ km² divides $15$ by $0.2$.
""", 15 * km ** 2, [15 * km, km ** 2, 15 / km])

paper.write(sys.argv[1])
