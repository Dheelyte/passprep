r"""Shared builder and checker for number-answer questions (used from Chapter 13 on).

`Paper(subject, topic).q(...)` records a question (a subtopic from another main topic is written "Topic / Subtopic"); `.write(path)` checks everything, then writes
the import CSV. For each question:
- `truth` is the answer worked out from the question's data; only the keyed option may show it;
- `wrong` lists the value each distractor's stated mistake gives, in the same order as the
  distractors; each must match its option;
- all four options must show different values, and the explanation must mention every wrong option.

An option can be a number in $...$ (units after it), an amount such as ₦4,800, a plain number
such as "1,200 people", a ratio such as $3 : 4$ (equivalent ratios count as equal), a formula such as $C = 9n$,
a pair such as $x = 4, y = 2$, a bar logarithm such as $\bar{2}.5682$ (meaning $-2 + 0.5682$), the roots of an
equation such as $x = 5$ or $x = -1$, or $x = 3 \pm \sqrt{7}$, a quadratic equation such as $x^2 - 3x + 1 = 0$
(a multiple of an equation counts as equal), inequalities in x and y such as $-3 < x \le 2$,
a column vector, a 2 x 2 matrix, a whole number in another base such as $1022_5$, an expression in letters, or words.
Values are compared exactly unless the question passes `rounded=True`. A question about words or
methods, with nothing to compute, passes `hand=True`; those are listed when the file is written.
"""
import csv, math, re, sys
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from algebra_check import ev

HEADER = ["subject","topic","subtopic","difficulty","question","option_a","option_b","option_c","option_d","option_e","correct","explanation","video_url","video_free"]

class Ratio(tuple):
    """A ratio reduced so that equivalent ratios compare equal."""
    def __new__(cls, *parts):
        parts = [F(p) for p in parts]
        return super().__new__(cls, [p / sum(parts) for p in parts])

class Formula(tuple):
    """A formula such as $C = 9n$ or $y \\propto z$: its left side, its sign, and its value at LETTERS."""
    def __new__(cls, parts):
        left, sign, v = parts
        return super().__new__(cls, (left, sign, float(f"{v:.10g}") if isinstance(v, float) else v))

# A fixed, different value for every letter, so that two different formulas give different values.
LETTERS = {c: F(p) for c, p in zip("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ",
           [n for n in range(11, 300) if all(n % d for d in range(2, n))])}

def formula(left, f, sign="="):
    """The value of a formula worked out in a script: formula("C", lambda v: 9 * v["n"])."""
    return Formula((left, sign, f(LETTERS)))

class Pair(tuple):
    """The solution of two equations, such as $x = 4, y = 2$: Pair((4, 2))."""

class Roots(tuple):
    """The roots of an equation, in any order: Roots(5, -1)."""
    def __new__(cls, *rs):
        return super().__new__(cls, sorted(round(float(r), 9) for r in rs))

class Equation(tuple):
    """A quadratic equation ax^2 + bx + c = 0, scaled so that a = 1: Equation(2, -3, 1)."""
    def __new__(cls, a, b, c):
        return super().__new__(cls, (F(1), F(b) / F(a), F(c) / F(a)))

class Column(tuple):
    """A column vector such as $\\begin{pmatrix} 3 \\\\ -2 \\end{pmatrix}$: Column((3, -2))."""
    def __new__(cls, parts):
        return super().__new__(cls, (round(float(p), 9) for p in parts))

class Matrix(tuple):
    """A 2 x 2 matrix such as $\\begin{pmatrix} 3 & 1 \\\\ 2 & 4 \\end{pmatrix}$, with or without a number in front: Matrix((3, 1, 2, 4))."""
    def __new__(cls, parts):
        parts = tuple(F(p) for p in parts); assert len(parts) == 4
        return super().__new__(cls, parts)

class Region(tuple):
    """The points that satisfy an inequality: region(lambda x: x > 3) or region(lambda x, y: x + y < 5)."""

LINE = [F(n, 12) for n in range(-720, 721)]
PLANE = [(F(x), F(y)) for x in range(-20, 21) for y in range(-20, 21)]

def region(f):
    one = f.__code__.co_argcount == 1
    return Region(("line" if one else "plane", frozenset(p for p in (LINE if one else PLANE) if (f(p) if one else f(*p)))))

def _linear(text):
    """A linear expression in x and y as a function of both."""
    at = lambda x, y: F(ev(f"${text}$", {"x": F(x), "y": F(y)}))
    c = at(0, 0); a, b = at(1, 0) - c, at(0, 1) - c
    assert at(2, 3) == 2 * a + 3 * b + c, f"not linear: {text}"
    return lambda x, y: a * x + b * y + c

def _inequalities(bodies):
    """The points satisfying any of the given inequalities, such as "-3 < x \\le 2"."""
    ops = {"<": lambda a, b: a < b, ">": lambda a, b: a > b, r"\le": lambda a, b: a <= b, r"\ge": lambda a, b: a >= b}
    chains = []
    for body in bodies:
        parts = re.split(r"\s*(<|>|\\le(?![a-z])|\\ge(?![a-z]))\s*", body)
        chains.append(([_linear(p) for p in parts[::2]], [ops[o] for o in parts[1::2]]))
    ok = lambda x, y: any(all(op(a(x, y), b(x, y)) for a, op, b in zip(es, os, es[1:])) for es, os in chains)
    return region(ok if any("y" in b for b in bodies) and any("x" in b for b in bodies)
                  else (lambda y: ok(0, y)) if "y" in bodies[0] else (lambda x: ok(x, 0)))

def _roots(body):
    """The values in "3 \\pm \\sqrt{7}", or the single value in "5"."""
    if r"\pm" not in body:
        return [ev(f"${body}$", {})]
    return [ev("$" + body.replace(r"\pm", s) + "$", {}) for s in "+-"]

@lru_cache(maxsize=None)
def shown(opt):
    """The value an option shows to the student."""
    if re.search(r"[<>]|\\[lg]e(?![a-z])", opt) and re.match(r"^\$[^$]+\$( or \$[^$]+\$)*$", opt):
        return _inequalities(opt.strip("$").split("$ or $"))
    m = re.match(r"^\$([a-z]) = ([^$=,]+)\$ or \$\1 = ([^$=,]+)\$$", opt)
    if m:
        return Roots(*_roots(m.group(2)), *_roots(m.group(3)))
    m = re.match(r"^\$[a-z] = ([^$]*\\pm[^$]*)\$$", opt)
    if m:
        return Roots(*_roots(m.group(1)))
    m = re.match(r"^\$(.*)\\begin\{pmatrix\} (.+) & (.+) \\\\ (.+) & (.+) \\end\{pmatrix\}\$$", opt)
    if m and opt.count("pmatrix") == 2:
        k = ev(f"${m.group(1)}$", {}) if m.group(1) else 1
        return Matrix(k * ev(f"${p}$", LETTERS) for p in m.groups()[1:])
    m = re.match(r"^\$\\begin\{pmatrix\} (.+) \\\\ (.+) \\end\{pmatrix\}\$$", opt)
    if m and opt.count("pmatrix") == 2:
        return Column(ev(f"${p}$", {}) for p in m.groups())
    m = re.match(r"^\$\\bar\{(\d+)\}(\.\d+)?\$$", opt)
    if m:
        return -F(m.group(1)) + F("0" + (m.group(2) or ".0"))
    m = re.match(r"^\$([^$=]*x\^2[^$=]*) = 0\$$", opt)
    if m:
        at = [ev(f"${m.group(1)}$", {"x": F(v)}) for v in (0, 1, -1, 2)]
        a, b, c = (at[1] + at[2]) / 2 - at[0], (at[1] - at[2]) / 2, at[0]
        assert at[3] == 4 * a + 2 * b + c, f"not a quadratic: {opt}"
        return Equation(a, b, c)
    m = re.match(r"^₦?(\d[\d,]*(?:\.\d+)?)(?= |$)", opt)
    if m:
        return F(m.group(1).replace(",", ""))
    m = re.match(r"^\$([^$]+)\$(?:C| [^$]*)?$", opt)
    if not m or re.match(r"^\$[a-z]\$ is (true|false)$", opt):
        return opt
    body = m.group(1).replace(r"^\circ", "").replace(r"\%", "").replace(r"\,", "")
    body = re.sub(r"\\mathbf\{(.)\}", r"\1", body)
    m = re.match(r"^(\d+)_(\d)$", body)
    if m:  # a whole number written in another base, such as 1022_5
        return F(int(m.group(1), int(m.group(2))))
    m = re.match(r"^(-?)\\(sin|cos|tan) (\d+)$", body)
    if m:
        return (-1 if m.group(1) else 1) * getattr(math, m.group(2))(math.radians(int(m.group(3))))
    m = re.match(r"^(-?\d*)\\log ([^=]+)$", body)
    if m:  # a logarithm to base 10, such as 2\log 3
        return float(m.group(1) + "1" if m.group(1) in ("", "-") else m.group(1)) * math.log10(ev(f"${m.group(2)}$", {}))
    m = re.match(r"^x = ([^,=]+), y = ([^,=]+)$", body)
    if m:
        return Pair(ev(f"${v}$", {}) for v in m.groups())
    m = re.match(r"^([A-Za-z]) (=|\\propto) (.+)$", body)
    if m:
        return Formula((m.group(1), m.group(2), ev(f"${m.group(3)}$", {**LETTERS, "π": math.pi})))
    if " : " in body:
        return Ratio(*[ev(f"${p}$", {}) for p in body.split(" : ")])
    if any(t in body for t in (",", "=", "\\over", "\\L", "\\R", "\\land", "\\lor", "\\sim", "\\subset", "\\text", "\\sin", "\\cos", "\\tan")):
        return opt
    return ev(f"${body}$", {**LETTERS, "π": math.pi})

def equal(opt, target, rounded=False):
    v = shown(opt)
    if isinstance(v, (str, tuple)) or isinstance(target, (str, tuple)):
        return type(v) is type(target) and v == target
    if rounded:
        places = re.search(r"\.(\d+)", opt)
        n = len(places.group(1)) if places else 0
        return abs(float(target) - float(v)) <= 0.5 * 10 ** -n + 1e-9
    if isinstance(v, F) and isinstance(target, (int, F)):
        return v == target
    return abs(float(v) - float(target)) <= 1e-9 * max(1, abs(float(target)))

def core(opt):
    if "$ or $" in opt:
        return opt
    m = re.match(r"^(₦?[\d,.]+|\$[^$]+\$)", opt)
    return m.group(1) if m else opt

class Paper:
    def __init__(self, subject, topic):
        self.subject, self.topic, self.items = subject, topic, []

    def q(self, diff, sub, stem, answer, distractors, letter, expl, truth, wrong, rounded=False, hand=False):
        opts = list(distractors)
        opts.insert("ABCD".index(letter), answer)
        topic, sub = sub.split(" / ") if " / " in sub else (self.topic, sub)
        self.items.append(dict(diff=diff, topic=topic, sub=sub, stem=stem, answer=answer, distractors=distractors, letter=letter,
                               expl=expl.strip(), truth=truth, wrong=wrong, rounded=rounded, hand=hand, opts=opts))

    def problems(self, it):
        out, r = [], it["rounded"]
        if [equal(o, it["truth"], r) for o in it["opts"]] != [o == it["answer"] for o in it["opts"]]:
            out.append(f"key {it['answer']} does not match the computed answer {it['truth']}")
        if len(it["wrong"]) != 3 or len(it["distractors"]) != 3:
            out.append("needs exactly 3 distractors and 3 mistakes")
        for d, w in zip(it["distractors"], it["wrong"]):
            if not equal(d, w, r):
                out.append(f"distractor {d} does not match its mistake ({w})")
        vals = [round(v, 9) if isinstance(v, float) else v for v in map(shown, it["opts"])]
        if len(set(vals)) != 4:
            out.append("two options show the same value")
        tail = it["expl"].lower().partition("option ")[2]
        out += [f"wrong option {d} is not explained" for d in it["distractors"] if core(d).lower() not in tail]
        return out

    def write(self, path):
        fail = False
        for i, it in enumerate(self.items, 1):
            for p in self.problems(it):
                print(f"Q{i} FAILED: {p}  [{it['stem'][:60]}]"); fail = True
        if len({it["stem"] for it in self.items}) != len(self.items):
            print("duplicate stems"); fail = True
        if fail:
            sys.exit(1)
        with open(path, "w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(HEADER)
            for it in self.items:
                w.writerow([self.subject, it["topic"], it["sub"], it["diff"], it["stem"], *it["opts"], "", it["letter"], it["expl"], "", "no"])
        print(f"{len(self.items)} questions written to {path}")
        for name, key in [("difficulty", "diff"), ("subtopics", "sub"), ("answers", "letter")]:
            print(f"{name}:", dict(sorted(Counter(it[key] for it in self.items).items())))
        by_hand = [i for i, it in enumerate(self.items, 1) if it["hand"]]
        if by_hand:
            print("checked by hand (words, nothing to compute):", by_hand)
        for it in self.items:
            print(f"  {it['letter']} {it['answer']:<24} {it['stem'][:70]!r}")
