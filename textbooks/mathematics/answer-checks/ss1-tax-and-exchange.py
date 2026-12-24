"""SS1 Tax and monetary exchange questions (New General Mathematics SS1, Chapter 19).

Original questions that follow the chapter: income tax (PAYE) with allowances and tax bands,
Value Added Tax, and changing money from one currency to another.
None copy the book's examples or exercises, and none repeat the seed questions.

Tax rates, VAT rates and exchange rates change, and the book's are out of date. Every question
gives the rates it needs. They are for practice only, not today's rates.
Foreign money is written in words ("40 dollars"), because the app reads a dollar sign as maths.

Checks: see mcq.py. Tax is worked out band by band by `tax`.
Usage: python3 ss1-tax-and-exchange.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from mcq import Paper

paper = Paper("Mathematics", "Number and Numeration")
def q(diff, *rest, **kw): paper.q(diff, "Financial arithmetic", *rest, **kw)
pc = lambda p, amount: F(str(p)) / 100 * amount

def tax(income, bands):
    """Tax on a taxable income. bands: (size of band, rate %), with None for "the rest"."""
    total = 0
    for size, rate in bands:
        part = income if size is None else min(income, size)
        total += pc(rate, part)
        income -= part
    return total

# ======================= EASY =======================
q("easy", "A teacher earns ₦1,500,000 in a year and has tax allowances of ₦420,000. Find the teacher's taxable income.",
  "₦1,080,000", ["₦1,920,000", "₦1,500,000", "₦420,000"], "A", r"""
Taxable income $=$ total income $-$ allowances

$1\,500\,000 - 420\,000 = 1\,080\,000$

The taxable income is ₦1,080,000.

Option ₦1,920,000 adds the allowances. Option ₦1,500,000 is the total income, with no allowances taken away. Option ₦420,000 is the part on which **no** tax is paid.
""", 1500000 - 420000, [1500000 + 420000, 1500000, 420000])

q("easy", r"A worker's taxable income is ₦350,000. All of it is taxed at $10\%$. How much tax does the worker pay?",
  "₦35,000", ["₦3,500", "₦315,000", "₦385,000"], "B", r"""
Tax $= 10\%$ of $350\,000 = \dfrac{10}{100} \times 350\,000 = 35\,000$

The tax is ₦35,000.

Option ₦3,500 is $1\%$ of the income. Option ₦315,000 is what is left after the tax. Option ₦385,000 adds the tax to the income.
""", pc(10, 350000), [pc(1, 350000), 350000 - pc(10, 350000), 350000 + pc(10, 350000)])

q("easy", r"The price of a school bag is ₦8,000 plus $7.5\%$ VAT. How much does the customer pay?",
  "₦8,600", ["₦600", "₦7,400", "₦8,060"], "C", r"""
VAT $= \dfrac{7.5}{100} \times 8\,000 = 600$

Amount paid $= 8\,000 + 600 = 8\,600$

The customer pays ₦8,600.

Option ₦600 is the VAT only. Option ₦7,400 subtracts the VAT; it is a tax, not a discount. Option ₦8,060 uses $0.75\%$ instead of $7.5\%$.
""", 8000 + pc(7.5, 8000), [pc(7.5, 8000), 8000 - pc(7.5, 8000), 8000 + pc(0.75, 8000)])

q("easy", "If 1 US dollar is exchanged for ₦1,500, how many dollars can be bought with ₦60,000?",
  "40 dollars", ["90,000,000 dollars", "400 dollars", "0.025 dollars"], "D", r"""
Every ₦1,500 buys $1$ dollar, so **divide**:

$60\,000 \div 1\,500 = 40$

₦60,000 buys 40 dollars.

**Check:** $40 \times 1\,500 = 60\,000$ ✓

Option 90,000,000 multiplies instead of dividing. Option 400 has a place-value mistake: it divides by $150$. Option 0.025 divides the wrong way round, $1\,500 \div 60\,000$.
""", F(60000, 1500), [60000 * 1500, F(60000, 150), F(1500, 60000)])

q("easy", "If 1 British pound is exchanged for ₦1,900, how many naira are exchanged for 250 pounds?",
  "₦475,000", ["₦47,500", "₦2,150", "₦4,750,000"], "A", r"""
$1$ pound gives ₦1,900, so $250$ pounds give

$250 \times 1\,900 = 475\,000$

The amount is ₦475,000.

Option ₦47,500 loses a zero: it is the amount for only $25$ pounds. Option ₦2,150 adds the two numbers. Option ₦4,750,000 has one zero too many: it is the amount for $2\,500$ pounds.
""", 250 * 1900, [25 * 1900, 250 + 1900, 2500 * 1900])

q("easy", "A nurse's monthly salary is ₦180,000. Each month ₦14,500 is taken off for PAYE income tax and ₦14,400 for pension. How much does the nurse take home each month?",
  "₦151,100", ["₦165,500", "₦208,900", "₦165,600"], "B", r"""
Total deductions $= 14\,500 + 14\,400 = 28\,900$

Take-home pay $= 180\,000 - 28\,900 = 151\,100$

The nurse takes home ₦151,100.

Option ₦165,500 takes off the tax only. Option ₦208,900 adds the deductions to the salary. Option ₦165,600 takes off the pension only.
""", 180000 - 14500 - 14400, [180000 - 14500, 180000 + 14500 + 14400, 180000 - 14400])

q("easy", "A worker has to pay ₦162,000 in income tax for the year. The tax is taken from the salary in equal amounts every month. How much is taken each month?",
  "₦13,500", ["₦16,200", "₦1,944,000", "₦40,500"], "C", r"""
There are $12$ months in a year:

$162\,000 \div 12 = 13\,500$

₦13,500 is taken each month. This system is called **PAYE** (Pay As You Earn).

Option ₦16,200 divides by $10$. Option ₦1,944,000 multiplies by $12$. Option ₦40,500 divides by $4$, which gives the tax for three months.
""", F(162000, 12), [F(162000, 10), 162000 * 12, F(162000, 4)])

q("easy", "In a certain country, the VAT on a jacket is ₦3,000. The price of the jacket before VAT is ₦12,000. What is the rate of VAT?",
  r"$25\%$", [r"$20\%$", r"$4\%$", r"$0.25\%$"], "D", r"""
VAT is a percentage of the price **before** VAT:

rate $= \dfrac{3\,000}{12\,000} \times 100\% = 25\%$

Option $20\%$ divides by the price with VAT, ₦15,000. Option $4\%$ divides the wrong way round, $12\,000 \div 3\,000$. Option $0.25\%$ forgets to multiply by $100$.
""", F(3000, 12000) * 100, [F(3000, 15000) * 100, F(12000, 3000), F(3000, 12000)])

# ======================= MEDIUM =======================
two = [(500000, 10), (None, 15)]
q("medium", r"In a certain year, tax is $10\%$ on the first ₦500,000 of taxable income and $15\%$ on the rest. Find the tax on a taxable income of ₦900,000.",
  "₦110,000", ["₦135,000", "₦90,000", "₦60,000"], "A", r"""
Split the income into the two bands: $900\,000 = 500\,000 + 400\,000$

- $10\%$ of $500\,000 = 50\,000$
- $15\%$ of $400\,000 = 60\,000$

Total tax $= 50\,000 + 60\,000 = 110\,000$

The tax is ₦110,000.

Option ₦135,000 charges $15\%$ on the whole income; the higher rate is only for the part above ₦500,000. Option ₦90,000 charges $10\%$ on the whole income. Option ₦60,000 is the tax on the second band only.
""", tax(900000, two), [pc(15, 900000), pc(10, 900000), pc(15, 400000)])

q("medium", r"The price of a chair is ₦43,000, **including** VAT at $7.5\%$. How much of this price is VAT?",
  "₦3,000", ["₦3,225", "₦40,000", "₦39,775"], "B", r"""
The price before VAT is $100\%$, so ₦43,000 is $107.5\%$ of it.

VAT $= \dfrac{7.5}{107.5} \times 43\,000 = 3\,000$

The VAT is ₦3,000.

**Check:** the price before VAT is ₦40,000, and $7.5\%$ of $40\,000$ is $3\,000$ ✓

Option ₦3,225 is $7.5\%$ of ₦43,000, but that price already includes VAT. Option ₦40,000 is the price before VAT. Option ₦39,775 takes $7.5\%$ off ₦43,000.
""", F(75, 1075) * 43000, [pc(7.5, 43000), F(1000, 1075) * 43000, 43000 - pc(7.5, 43000)])

q("medium", r"A phone costs ₦25,200, including VAT at $5\%$. What was the price before VAT was added?",
  "₦24,000", ["₦23,940", "₦1,200", "₦26,460"], "C", r"""
₦25,200 is $105\%$ of the price before VAT.

Price before VAT $= \dfrac{100}{105} \times 25\,200 = 24\,000$

The price before VAT was ₦24,000.

**Check:** $5\%$ of $24\,000$ is $1\,200$, and $24\,000 + 1\,200 = 25\,200$ ✓

Option ₦23,940 takes $5\%$ off the price that **includes** VAT. Option ₦1,200 is the VAT. Option ₦26,460 adds VAT a second time.
""", F(100, 105) * 25200, [25200 - pc(5, 25200), F(5, 105) * 25200, 25200 + pc(5, 25200)])

q("medium", r"In a certain country, each worker has a tax-free allowance of ₦200,000 **plus** $20\%$ of total income. Find the taxable income of a worker who earns ₦1,600,000.",
  "₦1,080,000", ["₦1,280,000", "₦1,400,000", "₦520,000"], "D", r"""
$20\%$ of $1\,600\,000 = 320\,000$

Allowance $= 200\,000 + 320\,000 = 520\,000$

Taxable income $= 1\,600\,000 - 520\,000 = 1\,080\,000$

The taxable income is ₦1,080,000.

Option ₦1,280,000 takes away only the $20\%$ part. Option ₦1,400,000 takes away only the ₦200,000. Option ₦520,000 is the allowance, not the taxable income.
""", 1600000 - 200000 - pc(20, 1600000), [1600000 - pc(20, 1600000), 1400000, 200000 + pc(20, 1600000)])

q("medium", "1 US dollar is worth ₦1,500, and 1 US dollar is also worth 12 Ghana cedis. How many cedis can be exchanged for ₦45,000?",
  "360 cedis", ["30 cedis", "5,625,000 cedis", "3,750 cedis"], "A", r"""
**Naira to dollars:** $45\,000 \div 1\,500 = 30$ dollars

**Dollars to cedis:** $30 \times 12 = 360$ cedis

Option 30 is the number of dollars; it still has to be changed to cedis. Option 5,625,000 multiplies by $1\,500$ and divides by $12$, which is the wrong way round. Option 3,750 divides ₦45,000 by $12$, as if 1 cedi were worth ₦12.
""", F(45000, 1500) * 12, [F(45000, 1500), F(45000 * 1500, 12), F(45000, 12)])

q("medium", "A bank **buys** dollars at ₦1,480 each and **sells** dollars at ₦1,520 each. A traveller takes 300 dollars to the bank to change into naira. How much does the traveller receive?",
  "₦444,000", ["₦456,000", "₦450,000", "₦12,000"], "B", r"""
The traveller is giving dollars to the bank, so the bank is **buying** dollars. Use the buying rate, ₦1,480:

$300 \times 1\,480 = 444\,000$

The traveller receives ₦444,000.

Option ₦456,000 uses the selling rate, which is for people who want to get dollars. Option ₦450,000 uses the average of the two rates. Option ₦12,000 is the difference between the two amounts, which is the bank's gain.
""", 300 * 1480, [300 * 1520, 300 * 1500, 300 * (1520 - 1480)])

q("medium", r"A bank first takes a commission of $2\%$ of the money to be changed. It then changes the rest at ₦2,000 to 1 British pound. How many pounds will a customer get for ₦500,000?",
  "245 pounds", ["250 pounds", "255 pounds", "5 pounds"], "C", r"""
Commission $= 2\%$ of $500\,000 = 10\,000$

Money left to change $= 500\,000 - 10\,000 = 490\,000$

$490\,000 \div 2\,000 = 245$ pounds

Option 250 forgets the commission. Option 255 adds the commission instead of taking it away. Option 5 is the value of the commission in pounds.
""", (500000 - pc(2, 500000)) / 2000, [F(500000, 2000), (500000 + pc(2, 500000)) / 2000, pc(2, 500000) / 2000])

q("medium", r"A school buys 4 chairs at ₦6,500 each and a table for ₦24,000. VAT at $7.5\%$ is added to the whole bill. How much does the school pay?",
  "₦53,750", ["₦50,000", "₦51,800", "₦51,950"], "D", r"""
- Chairs: $4 \times 6\,500 = 26\,000$
- Table: $24\,000$

Bill before VAT $= 26\,000 + 24\,000 = 50\,000$

VAT $= 7.5\%$ of $50\,000 = 3\,750$

Total $= 50\,000 + 3\,750 = 53\,750$

The school pays ₦53,750.

Option ₦50,000 leaves out the VAT. Option ₦51,800 adds VAT on the table only. Option ₦51,950 adds VAT on the chairs only.
""", F("1.075") * (4 * 6500 + 24000), [4 * 6500 + 24000, 50000 + pc(7.5, 24000), 50000 + pc(7.5, 26000)])

q("medium", r"An engineer earns ₦2,400,000 in a year. The taxable income is ₦1,800,000, and it is all taxed at $15\%$. What percentage of the engineer's **total** income is paid as tax?",
  r"$11.25\%$", [r"$15\%$", r"$20\%$", r"$25\%$"], "A", r"""
Tax $= 15\%$ of $1\,800\,000 = 270\,000$

As a percentage of the total income:

$\dfrac{270\,000}{2\,400\,000} \times 100\% = 11.25\%$

Option $15\%$ is the rate on the **taxable** income only. Option $20\%$ is $15\% \times \frac{2\,400\,000}{1\,800\,000}$, with the fraction upside down. Option $25\%$ is the percentage of the income that is **not** taxed.
""", pc(15, 1800000) / 2400000 * 100, [15, 15 * F(24, 18), F(600000, 2400000) * 100])

q("medium", "In a certain country, a worker's tax-free allowances are ₦250,000 for the worker and ₦30,000 for each child, for **at most 3** children. A worker with 5 children earns ₦1,200,000. Find the worker's taxable income.",
  "₦860,000", ["₦800,000", "₦920,000", "₦950,000"], "B", r"""
The child allowance is for only $3$ of the $5$ children:

- worker: $250\,000$
- children: $3 \times 30\,000 = 90\,000$

Total allowances $= 340\,000$

Taxable income $= 1\,200\,000 - 340\,000 = 860\,000$

The taxable income is ₦860,000.

Option ₦800,000 claims for all $5$ children. Option ₦920,000 claims for only one child. Option ₦950,000 leaves out the child allowance.
""", 1200000 - 250000 - min(5, 3) * 30000, [1200000 - 250000 - 5 * 30000, 1200000 - 250000 - 30000, 1200000 - 250000])

q("medium", "The cost of 1 US dollar rises from ₦1,450 to ₦1,525. How much more does it now cost to buy 400 dollars?",
  "₦30,000", ["₦610,000", "₦75", "₦1,190,000"], "C", r"""
The increase for each dollar is $1\,525 - 1\,450 = 75$ naira.

For $400$ dollars: $400 \times 75 = 30\,000$

It costs ₦30,000 more.

Option ₦610,000 is the new cost of 400 dollars, not the increase. Option ₦75 is the increase for one dollar only. Option ₦1,190,000 adds the old and new costs instead of subtracting.
""", 400 * (1525 - 1450), [400 * 1525, 1525 - 1450, 400 * (1525 + 1450)])

# ======================= HARD =======================
three = [(300000, 5), (500000, 10), (None, 20)]
q("hard", r"In a certain country, tax is $5\%$ on the first ₦300,000 of taxable income, $10\%$ on the next ₦500,000 and $20\%$ on the rest. A manager earns ₦1,850,000 in a year and has allowances of ₦650,000. How much tax does the manager pay for the year?",
  "₦145,000", ["₦240,000", "₦275,000", "₦80,000"], "D", r"""
Taxable income $= 1\,850\,000 - 650\,000 = 1\,200\,000$

Split it into the bands: $1\,200\,000 = 300\,000 + 500\,000 + 400\,000$

- $5\%$ of $300\,000 = 15\,000$
- $10\%$ of $500\,000 = 50\,000$
- $20\%$ of $400\,000 = 80\,000$

Total tax $= 15\,000 + 50\,000 + 80\,000 = 145\,000$

The manager pays ₦145,000.

Option ₦240,000 charges $20\%$ on all the taxable income. Option ₦275,000 forgets to take away the allowances. Option ₦80,000 is the tax on the last band only.
""", tax(1850000 - 650000, three), [pc(20, 1200000), tax(1850000, three), pc(20, 400000)])

two2 = [(500000, 10), (None, 20)]
assert tax(900000, two2) == 130000
q("hard", r"Tax is $10\%$ on the first ₦500,000 of taxable income and $20\%$ on the rest. A worker pays ₦130,000 in tax. What is the worker's taxable income?",
  "₦900,000", ["₦650,000", "₦1,300,000", "₦1,150,000"], "A", r"""
Tax on the first ₦500,000 $= 10\%$ of $500\,000 = 50\,000$

Tax on the rest $= 130\,000 - 50\,000 = 80\,000$

This is $20\%$ of the rest, so the rest is $80\,000 \div 0.2 = 400\,000$.

Taxable income $= 500\,000 + 400\,000 = 900\,000$

The taxable income is ₦900,000.

Option ₦650,000 divides all the tax by $20\%$. Option ₦1,300,000 divides all the tax by $10\%$. Option ₦1,150,000 forgets to take off the ₦50,000 tax on the first band before dividing by $20\%$.
""", 500000 + (130000 - pc(10, 500000)) / F(1, 5), [130000 / F(1, 5), 130000 / F(1, 10), 500000 + 130000 / F(1, 5)])

base = F(100, 105) * 21000
q("hard", r"The price of a fan is ₦21,000, including VAT at $5\%$. The rate of VAT is then increased to $7.5\%$, but the price before VAT stays the same. What is the new price, including VAT?",
  "₦21,500", ["₦21,525", "₦22,575", "₦20,000"], "B", r"""
**Price before VAT:** ₦21,000 is $105\%$ of it, so it is $\dfrac{100}{105} \times 21\,000 = 20\,000$.

**New VAT:** $7.5\%$ of $20\,000 = 1\,500$

New price $= 20\,000 + 1\,500 = 21\,500$

The new price is ₦21,500.

Option ₦21,525 adds the extra $2.5\%$ to ₦21,000, which already includes VAT. Option ₦22,575 adds $7.5\%$ to ₦21,000, so VAT is charged twice. Option ₦20,000 is the price before VAT.
""", base * F("1.075"), [21000 * F("1.025"), 21000 * F("1.075"), base])

got = F(1520000, 1520)
q("hard", "A bank sells dollars at ₦1,520 each and buys them at ₦1,480 each. A trader changes ₦1,520,000 into dollars, spends 600 dollars, and then changes the rest back into naira. How much naira does the trader get back?",
  "₦592,000", ["₦608,000", "₦888,000", "₦912,000"], "C", r"""
**Naira to dollars:** the bank **sells** dollars at ₦1,520.

$1\,520\,000 \div 1\,520 = 1\,000$ dollars

**After spending:** $1\,000 - 600 = 400$ dollars

**Dollars to naira:** the bank **buys** dollars at ₦1,480.

$400 \times 1\,480 = 592\,000$

The trader gets back ₦592,000.

Option ₦608,000 uses the selling rate to change the money back. Option ₦888,000 changes the $600$ dollars that were spent. Option ₦912,000 changes the $600$ dollars that were spent, and also uses the selling rate.
""", (got - 600) * 1480, [(got - 600) * 1520, 600 * 1480, 600 * 1520])

q("hard", r"A machine is bought abroad for 300 dollars, when 1 dollar is ₦1,500. An import duty of $20\%$ of the cost is paid. Then VAT at $7.5\%$ is charged on the cost **and** the duty together. Find the total amount paid in naira.",
  "₦580,500", ["₦573,750", "₦540,000", "₦483,750"], "D", r"""
- Cost in naira: $300 \times 1\,500 = 450\,000$
- Duty: $20\%$ of $450\,000 = 90\,000$
- Cost and duty: $450\,000 + 90\,000 = 540\,000$
- VAT: $7.5\%$ of $540\,000 = 40\,500$

Total $= 540\,000 + 40\,500 = 580\,500$

The total amount paid is ₦580,500.

Option ₦573,750 adds $27.5\%$ to the cost, but VAT is charged on the duty too. Option ₦540,000 leaves out the VAT. Option ₦483,750 leaves out the duty.
""", 300 * 1500 * F("1.2") * F("1.075"), [450000 * F("1.275"), 450000 * F("1.2"), 450000 * F("1.075")])

q("hard", "A traveller buys dollars at ₦1,600 each. The trip is cancelled, and the traveller sells all the dollars at ₦1,520 each. What percentage of the money is lost?",
  r"$5\%$", [r"$5.3\%$", r"$95\%$", r"$80\%$"], "A", r"""
The traveller loses $1\,600 - 1\,520 = 80$ naira on each dollar.

Compare the loss with the amount **paid**, ₦1,600:

$\dfrac{80}{1\,600} \times 100\% = 5\%$

The number of dollars does not matter, because the percentage is the same for every dollar.

Option $5.3\%$ divides the loss by the selling price, ₦1,520, and rounds. Option $95\%$ is the percentage of the money that is **left**. Option $80\%$ takes the loss of ₦80 on each dollar as a percentage.
""", F(80, 1600) * 100, [F(80, 1520) * 100, F(1520, 1600) * 100, 1600 - 1520], rounded=True)

net = 1116000
x = (net - pc(10, 360000)) / F(9, 10)
assert x - pc(10, x - 360000) == net
q("hard", r"The first ₦360,000 of a worker's yearly income is free of tax. The rest is taxed at $10\%$. After paying tax, the worker has ₦1,116,000 left. Find the worker's total income before tax.",
  "₦1,200,000", ["₦1,240,000", "₦1,227,600", "₦1,280,000"], "B", r"""
Take off the part that is free of tax:

$1\,116\,000 - 360\,000 = 756\,000$

This is what is left of the taxable income after $10\%$ tax, so it is $90\%$ of the taxable income.

Taxable income $= 756\,000 \div 0.9 = 840\,000$

Total income $= 840\,000 + 360\,000 = 1\,200\,000$

The total income is ₦1,200,000.

**Check:** tax $= 10\%$ of $840\,000 = 84\,000$, and $1\,200\,000 - 84\,000 = 1\,116\,000$ ✓

Option ₦1,240,000 divides ₦1,116,000 by $0.9$, as if all the income were taxed. Option ₦1,227,600 adds $10\%$ to ₦1,116,000. Option ₦1,280,000 adds the tax saved on the free part (₦36,000) before dividing by $0.9$; it should be subtracted.
""", x, [net / F(9, 10), net * F(11, 10), (net + pc(10, 360000)) / F(9, 10)])

paper.write(sys.argv[1])
