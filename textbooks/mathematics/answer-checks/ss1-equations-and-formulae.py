"""SS1 Equations and formulae questions (New General Mathematics SS1, Chapter 6).

Original questions that follow the chapter's methods: the balance method, equations with brackets
and fractions (clear fractions with the LCM), equations from word problems, substituting into a
formula, and changing the subject of a formula. None copy the book's examples or exercises.

Checks (algebra_check.py), all on the options exactly as displayed:
- equations: the keyed value makes the equation true and no other option does;
- word problems: the keyed value meets every condition in the story and no other option does;
- change of subject: putting the keyed formula back into the original formula makes it true at
  random positive values, and every other option fails somewhere.
Usage: python3 ss1-equations-and-formulae.py <out.csv>
"""
import csv, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from algebra_check import ev, solves, subject_ok

Q = []  # (subtopic, difficulty, stem, options, letter, explanation, kind, data)

def add(sub, diff, stem, answer, distractors, letter, expl, kind, data):
    opts = list(distractors)
    opts.insert("ABCD".index(letter), answer)
    Q.append((sub, diff, stem, opts, letter, expl.strip(), kind, data))

def equation(diff, stem, eq, var, answer, distractors, letter, expl):
    add(LE, diff, stem, answer, distractors, letter, expl, "equation", (eq, var))

def story(diff, stem, answer, distractors, letter, expl, cond):
    """cond(value) is True only for a number that fits every fact in the story."""
    add(LE, diff, stem, answer, distractors, letter, expl, "story", cond)

def subject(diff, stem, formula, subj, answer, distractors, letter, expl):
    add(CS, diff, stem, answer, distractors, letter, expl, "subject", (formula, subj))

S, T = "Mathematics", "Algebra"
LE, CS = "Linear equations", "Change of subject of a formula"

# ======================= LINEAR EQUATIONS =======================
equation("easy", "Solve $7y - 4 = 3y + 16$.", "7y - 4 = 3y + 16", "y",
  "$y = 5$", ["$y = 3$", "$y = 2$", "$y = 20$"], "B", r"""
Get the $y$ terms on one side and the numbers on the other (balance method):

- Subtract $3y$ from both sides: $4y - 4 = 16$
- Add $4$ to both sides: $4y = 20$
- Divide both sides by $4$: $y = 5$

**Check:** $7(5) - 4 = 31$ and $3(5) + 16 = 31$ ✓

Option $y = 3$ subtracts $4$ from $16$ instead of adding it. Option $y = 2$ adds $7y + 3y$ instead of subtracting.
""")

equation("easy", r"Solve $\frac{2}{5}m = 14$.", r"\frac{2}{5}m = 14", "m",
  "$m = 35$", [r"$m = \frac{28}{5}$", "$m = 28$", "$m = 7$"], "D", r"""
Multiply both sides by $5$: $2m = 70$

Divide both sides by $2$: $m = 35$

(Or multiply both sides by $\frac{5}{2}$ in one step: $14 \times \frac{5}{2} = 35$.)

**Check:** $\frac{2}{5} \times 35 = 14$ ✓

Option $\frac{28}{5}$ multiplies $14$ by $\frac{2}{5}$ instead of dividing by it.
""")

equation("easy", "Solve $5 - 2(k - 3) = 1$.", "5 - 2(k - 3) = 1", "k",
  "$k = 5$", ["$k = -1$", r"$k = \frac{10}{3}$", "$k = -5$"], "A", r"""
Remove the bracket first. The $-2$ multiplies both terms inside:

$-2(k - 3) = -2k + 6$

So $5 - 2k + 6 = 1$, which gives $11 - 2k = 1$.

- Subtract $11$ from both sides: $-2k = -10$
- Divide both sides by $-2$: $k = 5$

**Check:** $5 - 2(5 - 3) = 5 - 4 = 1$ ✓

Option $k = -1$ writes $-2 \times -3$ as $-6$. Option $\frac{10}{3}$ works out $5 - 2$ first, but multiplication by the bracket comes before subtraction.
""")

equation("easy", "Solve $4(2x + 1) = 3(x - 2)$.", "4(2x + 1) = 3(x - 2)", "x",
  "$x = -2$", ["$x = 2$", r"$x = -\frac{3}{5}$", r"$x = -\frac{10}{11}$"], "C", r"""
Remove the brackets: $8x + 4 = 3x - 6$

- Subtract $3x$ from both sides: $5x + 4 = -6$
- Subtract $4$ from both sides: $5x = -10$
- Divide by $5$: $x = -2$

**Check:** $4(2(-2) + 1) = 4(-3) = -12$ and $3(-2 - 2) = 3(-4) = -12$ ✓

Option $-\frac{3}{5}$ multiplies only the first term in each bracket. Option $-\frac{10}{11}$ adds $3x$ to both sides instead of subtracting it.
""")

story("easy", "When a number is multiplied by $5$ and $8$ is then subtracted, the result is $37$. Find the number.",
  "$9$", ["$45$", r"$\frac{29}{5}$", "$6$"], "B", r"""
Let the number be $n$:

$5n - 8 = 37$

- Add $8$ to both sides: $5n = 45$
- Divide by $5$: $n = 9$

**Check:** $5 \times 9 - 8 = 45 - 8 = 37$ ✓

Option $45$ stops before dividing by $5$. Option $\frac{29}{5}$ subtracts $8$ from $37$ instead of adding it.
""", lambda n: 5 * n - 8 == 37)

equation("medium", r"Solve $\frac{x + 4}{3} - \frac{x - 2}{5} = 2$.", r"\frac{x + 4}{3} - \frac{x - 2}{5} = 2", "x",
  "$x = 2$", ["$x = 8$", "$x = -12$", "$x = -2$"], "A", r"""
Clear the fractions: multiply **every** term by the LCM of $3$ and $5$, which is $15$:

$5(x + 4) - 3(x - 2) = 30$

Remove brackets: $5x + 20 - 3x + 6 = 30$

$2x + 26 = 30$, so $2x = 4$ and $x = 2$

**Check:** $\frac{6}{3} - \frac{0}{5} = 2$ ✓

Option $x = 8$ writes $-3 \times -2$ as $-6$. Option $x = -12$ forgets to multiply the right-hand side by $15$.
""")

equation("medium", r"Solve $\frac{2}{3}(3a - 6) = \frac{1}{2}(a + 8)$.", r"\frac{2}{3}(3a - 6) = \frac{1}{2}(a + 8)", "a",
  r"$a = \frac{16}{3}$", [r"$a = \frac{16}{5}$", "$a = 8$", r"$a = \frac{28}{3}$"], "D", r"""
Remove the brackets:

- $\frac{2}{3}(3a - 6) = 2a - 4$
- $\frac{1}{2}(a + 8) = \frac{a}{2} + 4$

So $2a - 4 = \frac{a}{2} + 4$. Multiply every term by $2$ to clear the fraction:

$4a - 8 = a + 8$

$3a = 16$, so $a = \frac{16}{3} = 5\frac{1}{3}$

**Check:** $\frac{2}{3}(16 - 6) = \frac{20}{3}$ and $\frac{1}{2}\left(\frac{16}{3} + 8\right) = \frac{1}{2} \times \frac{40}{3} = \frac{20}{3}$ ✓

Option $a = 8$ halves the $8$ but not the $a$. Option $\frac{16}{5}$ adds $a$ to $4a$ instead of subtracting it.
""")

equation("medium", "Solve $0.4(p - 5) = 0.3p + 1$.", "0.4(p - 5) = 0.3p + 1", "p",
  "$p = 30$", ["$p = 60$", "$p = 3$", "$p = -10$"], "C", r"""
Remove the bracket: $0.4p - 2 = 0.3p + 1$

- Subtract $0.3p$ from both sides: $0.1p - 2 = 1$
- Add $2$: $0.1p = 3$
- Divide by $0.1$ (the same as multiplying by $10$): $p = 30$

(You can also multiply every term by $10$ first to clear the decimals: $4(p - 5) = 3p + 10$.)

**Check:** $0.4(25) = 10$ and $0.3(30) + 1 = 10$ ✓

Option $p = 60$ forgets to multiply the $5$ by $0.4$. Option $p = 3$ stops at $0.1p = 3$.
""")

story("medium", "Ngozi is $4$ times as old as her son. In $16$ years' time, she will be twice as old as him. How old is her son now?",
  "$8$", ["$16$", "$4$", "$32$"], "B", r"""
Let the son's age now be $s$ years, so Ngozi is $4s$ years.

In $16$ years: son $s + 16$, Ngozi $4s + 16$.

She will then be twice as old as him:

$4s + 16 = 2(s + 16)$

$4s + 16 = 2s + 32$

$2s = 16$, so $s = 8$

**Check:** now $8$ and $32$; in $16$ years $24$ and $48$, and $48 = 2 \times 24$ ✓

Option $32$ is Ngozi's age, not her son's.
""", lambda s: 4 * s + 16 == 2 * (s + 16))

story("medium", "A bag contains only ₦50 and ₦20 notes, worth ₦2,360 in all. There are $13$ more ₦20 notes than ₦50 notes. How many ₦50 notes are there?",
  "$30$", ["$43$", "$13$", "$47$"], "A", r"""
Let the number of ₦50 notes be $n$. Then there are $n + 13$ ₦20 notes.

**Value in naira:** $50n + 20(n + 13) = 2360$

$50n + 20n + 260 = 2360$

$70n = 2100$, so $n = 30$

**Check:** $30$ ₦50 notes make ₦1,500 and $43$ ₦20 notes make ₦860. ₦1,500 $+$ ₦860 $=$ ₦2,360 ✓

Option $43$ is the number of ₦20 notes.
""", lambda n: 50 * n + 20 * (n + 13) == 2360)

story("medium", "The cost, $C$ naira, of hiring a canopy for $d$ days is given by $C = 1500 + 800d$. Tola paid ₦8,700. For how many days did she hire the canopy?",
  "$9$", ["$12.75$", "$10.875$", "$5.8$"], "D", r"""
Substitute $C = 8700$ into the formula and solve for $d$:

$8700 = 1500 + 800d$

- Subtract $1500$: $7200 = 800d$
- Divide by $800$: $d = 9$

**Check:** $1500 + 800 \times 9 = 1500 + 7200 = 8700$ ✓

Option $10.875$ divides ₦8,700 by $800$ without first taking away the fixed ₦1,500. Option $12.75$ adds the ₦1,500 instead of taking it away.
""", lambda d: 1500 + 800 * d == 8700)

story("medium", "The sum of three consecutive odd numbers is $87$. What is the largest of the three numbers?",
  "$31$", ["$29$", "$27$", "$30$"], "C", r"""
Consecutive odd numbers go up in steps of $2$. Let them be $n$, $n + 2$ and $n + 4$:

$n + (n + 2) + (n + 4) = 87$

$3n + 6 = 87$

$3n = 81$, so $n = 27$

The numbers are $27$, $29$ and $31$, so the largest is $31$.

**Check:** $27 + 29 + 31 = 87$ ✓

Option $27$ is the smallest number and $29$ is the middle one. Option $30$ uses steps of $1$ ($28, 29, 30$), but those are not all odd.
""", lambda x: x % 2 == 1 and (x - 4) + (x - 2) + x == 87)

story("hard", "A man walks at $5$ km/h for part of a $23$ km journey and runs at $9$ km/h for the rest. The whole journey takes $3$ hours. How many kilometres does he run?",
  "$18$", ["$5$", "$2$", "$12$"], "B", r"""
Let the distance he runs be $r$ km. Then he walks $(23 - r)$ km.

Time $= \frac{\text{distance}}{\text{speed}}$, so the total time is:

$\frac{23 - r}{5} + \frac{r}{9} = 3$

Multiply every term by $45$ (the LCM of $5$ and $9$):

$9(23 - r) + 5r = 135$

$207 - 9r + 5r = 135$

$-4r = -72$, so $r = 18$

**Check:** walking $5$ km at $5$ km/h takes $1$ hour; running $18$ km at $9$ km/h takes $2$ hours. Total $3$ hours ✓

Option $5$ is the distance he walks. Option $2$ is the time he spends running.
""", lambda r: F(23 - r, 5) + F(r, 9) == 3)

equation("hard", r"Solve $\frac{3x - 1}{4} - \frac{x + 2}{6} = \frac{x}{3}$.", r"\frac{3x - 1}{4} - \frac{x + 2}{6} = \frac{x}{3}", "x",
  r"$x = \frac{7}{3}$", [r"$x = -\frac{1}{3}$", r"$x = \frac{7}{6}$", r"$x = \frac{7}{11}$"], "A", r"""
The LCM of $4$, $6$ and $3$ is $12$. Multiply every term by $12$:

$3(3x - 1) - 2(x + 2) = 4x$

Remove brackets: $9x - 3 - 2x - 4 = 4x$

$7x - 7 = 4x$

$3x = 7$, so $x = \frac{7}{3} = 2\frac{1}{3}$

**Check:** with $x = \frac{7}{3}$, the left side is $\frac{6}{4} - \frac{13}{18} = \frac{27}{18} - \frac{13}{18} = \frac{14}{18} = \frac{7}{9}$, and $\frac{x}{3} = \frac{7}{9}$ ✓

Option $-\frac{1}{3}$ writes $-2 \times 2$ as $+4$. Option $\frac{7}{6}$ forgets to multiply the right-hand side by $12$.
""")

equation("hard", r"The formula $\frac{1}{f} = \frac{1}{u} + \frac{1}{v}$ is used for lenses. Find $v$ when $f = 6$ and $u = 10$.",
  r"\frac{1}{6} = \frac{1}{10} + \frac{1}{v}", "v",
  "$v = 15$", ["$v = 4$", r"$v = \frac{1}{15}$", r"$v = \frac{15}{4}$"], "D", r"""
Substitute $f = 6$ and $u = 10$:

$\frac{1}{6} = \frac{1}{10} + \frac{1}{v}$

$\frac{1}{v} = \frac{1}{6} - \frac{1}{10} = \frac{5}{30} - \frac{3}{30} = \frac{2}{30} = \frac{1}{15}$

So $v = 15$.

**Check:** $\frac{1}{10} + \frac{1}{15} = \frac{3}{30} + \frac{2}{30} = \frac{5}{30} = \frac{1}{6}$ ✓

Option $\frac{1}{15}$ is the value of $\frac{1}{v}$; turn it upside down to get $v$. Option $4$ works out $10 - 6$, but you cannot subtract the bottoms of fractions. Option $\frac{15}{4}$ adds $\frac{1}{6}$ and $\frac{1}{10}$ instead of subtracting.
""")

# ======================= CHANGE OF SUBJECT =======================
subject("easy", "Make $x$ the subject of the formula $y = mx + c$.", "y = mx + c", "x",
  r"$x = \frac{y - c}{m}$", [r"$x = \frac{y + c}{m}$", r"$x = \frac{y}{m} - c$", r"$x = \frac{m}{y - c}$"], "C", r"""
Treat it like an equation in $x$:

- Subtract $c$ from both sides: $y - c = mx$
- Divide both sides by $m$: $x = \frac{y - c}{m}$

Option $\frac{y}{m} - c$ divides $y$ by $m$ but forgets to divide the $c$ as well; take $c$ away **before** dividing.
""")

subject("easy", r"Make $h$ the subject of the formula $V = \pi r^2 h$.", r"V = \pi r^2 h", "h",
  r"$h = \frac{V}{\pi r^2}$", [r"$h = V - \pi r^2$", r"$h = \frac{\pi r^2}{V}$", r"$h = \frac{V}{\pi r}$"], "A", r"""
$h$ is **multiplied** by $\pi r^2$, so divide both sides by $\pi r^2$:

$h = \frac{V}{\pi r^2}$

Option $V - \pi r^2$ subtracts, but $\pi r^2 h$ means $\pi r^2 \times h$. Option $\frac{\pi r^2}{V}$ is upside down.
""")

subject("easy", "Make $u$ the subject of the formula $v = u + at$.", "v = u + at", "u",
  "$u = v - at$", ["$u = v + at$", r"$u = \frac{v - a}{t}$", "$u = at - v$"], "B", r"""
Subtract $at$ from both sides:

$v - at = u$, so $u = v - at$

**Check:** $u + at = (v - at) + at = v$ ✓

Option $at - v$ has every sign the wrong way round.
""")

subject("medium", "Make $b$ the subject of the formula $P = 2(l + b)$.", "P = 2(l + b)", "b",
  r"$b = \frac{P - 2l}{2}$", [r"$b = \frac{P - l}{2}$", r"$b = \frac{P}{2} + l$", "$b = P - 2l$"], "D", r"""
**Either** divide both sides by $2$ first: $\frac{P}{2} = l + b$, so $b = \frac{P}{2} - l$

**or** remove the bracket first: $P = 2l + 2b$, so $2b = P - 2l$ and $b = \frac{P - 2l}{2}$

Both answers are the same: $\frac{P - 2l}{2} = \frac{P}{2} - l$.

Option $\frac{P - l}{2}$ takes away $l$ instead of $2l$. Option $P - 2l$ forgets to divide by $2$.
""")

subject("medium", r"Make $v$ the subject of the formula $s = \frac{(u + v)t}{2}$.", r"s = \frac{(u + v)t}{2}", "v",
  r"$v = \frac{2s - ut}{t}$", [r"$v = \frac{2s}{t} + u$", r"$v = \frac{s}{2t} - u$", r"$v = \frac{2s - u}{t}$"], "A", r"""
- Multiply both sides by $2$: $2s = (u + v)t$
- Divide both sides by $t$: $\frac{2s}{t} = u + v$
- Subtract $u$: $v = \frac{2s}{t} - u = \frac{2s - ut}{t}$

Option $\frac{2s}{t} + u$ adds $u$ instead of subtracting it. Option $\frac{s}{2t} - u$ divides by $2$ instead of multiplying. Option $\frac{2s - u}{t}$ writes $\frac{2s}{t} - u$ as $\frac{2s - u}{t}$; over a common denominator it is $\frac{2s - ut}{t}$.
""")

subject("medium", r"Make $v$ the subject of the formula $E = \frac{1}{2}mv^2$, where $v$ is positive.", r"E = \frac{1}{2}mv^2", "v",
  r"$v = \sqrt{\frac{2E}{m}}$", [r"$v = \sqrt{\frac{E}{2m}}$", r"$v = \frac{2E}{m}$", r"$v = \sqrt{2Em}$"], "C", r"""
- Multiply both sides by $2$: $2E = mv^2$
- Divide both sides by $m$: $v^2 = \frac{2E}{m}$
- Take the square root: $v = \sqrt{\frac{2E}{m}}$

Option $\frac{2E}{m}$ is $v^2$, not $v$; the last step (square root) is missing. Option $\sqrt{\frac{E}{2m}}$ divides by $2$ instead of multiplying.
""")

subject("medium", r"Make $h$ the subject of the formula $A = 2\pi r^2 + 2\pi rh$.", r"A = 2\pi r^2 + 2\pi rh", "h",
  r"$h = \frac{A - 2\pi r^2}{2\pi r}$", [r"$h = A - 2\pi r^2 - 2\pi r$", r"$h = \frac{A - 2\pi r^2}{2\pi}$", r"$h = \frac{A}{2\pi r} - 2\pi r^2$"], "B", r"""
- Subtract $2\pi r^2$ from both sides: $A - 2\pi r^2 = 2\pi rh$
- $h$ is multiplied by $2\pi r$, so divide both sides by $2\pi r$:

$h = \frac{A - 2\pi r^2}{2\pi r}$

Option $\frac{A - 2\pi r^2}{2\pi}$ divides by $2\pi$ but forgets the $r$. Option $A - 2\pi r^2 - 2\pi r$ subtracts $2\pi r$, but $2\pi rh$ means $2\pi r \times h$.
""")

subject("hard", r"Make $x$ the subject of the formula $y = \frac{x + 2}{x - 3}$.", r"y = \frac{x + 2}{x - 3}", "x",
  r"$x = \frac{3y + 2}{y - 1}$", [r"$x = \frac{3y - 2}{y - 1}$", r"$x = \frac{3y + 2}{y + 1}$", r"$x = \frac{2 - 3y}{y - 1}$"], "A", r"""
$x$ appears twice, so collect the $x$ terms and then factorise.

- Multiply both sides by $(x - 3)$: $y(x - 3) = x + 2$
- Remove the bracket: $xy - 3y = x + 2$
- Put the $x$ terms on one side: $xy - x = 3y + 2$
- Factorise: $x(y - 1) = 3y + 2$
- Divide by $(y - 1)$: $x = \frac{3y + 2}{y - 1}$

**Check with numbers:** $x = 4$ gives $y = \frac{6}{1} = 6$, and $\frac{3(6) + 2}{6 - 1} = \frac{20}{5} = 4$ ✓

Option $\frac{3y - 2}{y - 1}$ gets the sign of $2$ wrong when moving it across.
""")

subject("hard", r"Make $x$ the subject of the formula $y = \sqrt{\frac{x - a}{b}}$.", r"y = \sqrt{\frac{x - a}{b}}", "x",
  "$x = by^2 + a$", ["$x = by^2 - a$", r"$x = \frac{y^2}{b} + a$", "$x = by + a$"], "D", r"""
Undo each step in reverse order:

- Square both sides to remove the root: $y^2 = \frac{x - a}{b}$
- Multiply both sides by $b$: $by^2 = x - a$
- Add $a$ to both sides: $x = by^2 + a$

Option $by + a$ forgets to square $y$ when removing the root. Option $\frac{y^2}{b} + a$ divides by $b$ instead of multiplying.
""")

subject("hard", r"Make $x$ the subject of the formula $\frac{a}{x} + \frac{b}{2} = c$.", r"\frac{a}{x} + \frac{b}{2} = c", "x",
  r"$x = \frac{2a}{2c - b}$", [r"$x = \frac{2c - b}{2a}$", r"$x = \frac{a}{2c - b}$", r"$x = \frac{2a}{2c + b}$"], "B", r"""
Clear the fractions: multiply every term by $2x$:

$2a + bx = 2cx$

Put the $x$ terms together: $2a = 2cx - bx$

Factorise: $2a = x(2c - b)$

Divide by $(2c - b)$: $x = \frac{2a}{2c - b}$

Option $\frac{2c - b}{2a}$ is upside down: it is $\frac{1}{x}$. Option $\frac{a}{2c - b}$ forgets to multiply $a$ by $2$.
""")

equation("hard", r"The volume of a cone is $V = \frac{1}{3}\pi r^2 h$. Find the height $h$ of a cone with $V = 154$ cm³ and $r = 3.5$ cm. Take $\pi = \frac{22}{7}$.",
  r"154 = \frac{1}{3} \times \frac{22}{7} \times 3.5^2 h", "h",
  "$h = 12$", ["$h = 4$", "$h = 36$", "$h = 21$"], "C", r"""
**Make $h$ the subject** first: multiply both sides by $3$, then divide by $\pi r^2$:

$h = \frac{3V}{\pi r^2}$

**Substitute:** $\pi r^2 = \frac{22}{7} \times 3.5 \times 3.5 = 38.5$

$h = \frac{3 \times 154}{38.5} = \frac{462}{38.5} = 12$ cm

**Check:** $\frac{1}{3} \times 38.5 \times 12 = 154$ ✓

Option $4$ forgets the $\frac{1}{3}$, so it works out $\frac{154}{38.5}$. Option $21$ uses $r^2 = 3.5 \times 2 = 7$ in place of $3.5 \times 3.5$.
""")
# The last question is filed under Change of subject: it is solved by making h the subject first.
Q[-1] = (CS,) + Q[-1][1:]

# ---------- checks + write ----------
fail = 0
for i, (sub, diff, stem, opts, letter, expl, kind, data) in enumerate(Q, 1):
    key = opts["ABCD".index(letter)]
    if len(set(opts)) != len(opts):
        print(f"Q{i} duplicate options"); fail += 1
    if kind == "equation":
        ok = [solves(data[0], data[1], o) for o in opts]
    elif kind == "story":
        ok = [data(ev(o, {})) for o in opts]
    else:
        ok = [subject_ok(data[0], data[1], o) for o in opts]
    if ok != [o == key for o in opts]:
        print(f"Q{i} check failed {ok}: {stem}"); fail += 1
if fail:
    sys.exit(1)

out = sys.argv[1]
with open(out, "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["subject","topic","subtopic","difficulty","question","option_a","option_b","option_c","option_d","option_e","correct","explanation","video_url","video_free"])
    for sub, diff, stem, opts, letter, expl, *_ in Q:
        w.writerow([S, T, sub, diff, stem, *opts, "", letter, expl, "", "no"])

from collections import Counter
print(f"{len(Q)} questions written to {out}")
for sub in (LE, CS):
    print(sub, dict(Counter(x[1] for x in Q if x[0] == sub)))
print("difficulty:", dict(Counter(x[1] for x in Q)))
print("answers:", dict(sorted(Counter(x[4] for x in Q).items())))
for x in Q:
    print(f"  {x[4]} {x[3]['ABCD'.index(x[4])]:<36} {x[2][:58]}")
