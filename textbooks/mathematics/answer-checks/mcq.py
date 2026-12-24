r"""Shared builder and checker for number-answer questions (used from Chapter 13 on).

`Paper(subject, topic).q(...)` records a question; `.write(path)` checks everything, then writes
the import CSV. For each question:
- `truth` is the answer worked out from the question's data; only the keyed option may show it;
- `wrong` lists the value each distractor's stated mistake gives, in the same order as the
  distractors; each must match its option;
- all four options must show different values, and the explanation must mention every wrong option.

An option can be a number in $...$ (units after it), an amount such as ₦4,800, a plain number
such as "1,200 people", a ratio such as $3 : 4$ (equivalent ratios count as equal), a formula such as $C = 9n$, or words.
Values are compared exactly unless the question passes `rounded=True`. A question about words or
methods, with nothing to compute, passes `hand=True`; those are listed when the file is written.
"""
import csv, math, re, sys
from collections import Counter
from fractions import Fraction as F
from algebra_check import ev

HEADER = ["subject","topic","subtopic","difficulty","question","option_a","option_b","option_c","option_d","option_e","correct","explanation","video_url","video_free"]

class Ratio(tuple):
    """A ratio reduced so that equivalent ratios compare equal."""
    def __new__(cls, *parts):
        parts = [F(p) for p in parts]
        return super().__new__(cls, [p / sum(parts) for p in parts])

class Formula(tuple):
    """A formula such as $C = 9n$ or $y \\propto z$: its left side, its sign, and its value at LETTERS."""

# A fixed, different value for every letter, so that two different formulas give different values.
LETTERS = {c: F(p) for c, p in zip("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ",
           [n for n in range(11, 300) if all(n % d for d in range(2, n))])}

def formula(left, f, sign="="):
    """The value of a formula worked out in a script: formula("C", lambda v: 9 * v["n"])."""
    return Formula((left, sign, f(LETTERS)))

def shown(opt):
    """The value an option shows to the student."""
    m = re.match(r"^₦?(\d[\d,]*(?:\.\d+)?)(?= |$)", opt)
    if m:
        return F(m.group(1).replace(",", ""))
    m = re.match(r"^\$([^$]+)\$(?: [^$]*)?$", opt)
    if not m:
        return opt
    body = m.group(1).replace(r"^\circ", "").replace(r"\%", "").replace(r"\,", "")
    m = re.match(r"^(-?)\\(sin|cos|tan) (\d+)$", body)
    if m:
        return (-1 if m.group(1) else 1) * getattr(math, m.group(2))(math.radians(int(m.group(3))))
    m = re.match(r"^([A-Za-z]) (=|\\propto) (.+)$", body)
    if m:
        return Formula((m.group(1), m.group(2), ev(f"${m.group(3)}$", LETTERS)))
    if " : " in body:
        return Ratio(*[ev(f"${p}$", {}) for p in body.split(" : ")])
    if "," in body or "\\text" in body:
        return opt
    return ev(f"${body}$", {"π": math.pi})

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
    m = re.match(r"^(₦?[\d,.]+|\$[^$]+\$)", opt)
    return m.group(1) if m else opt

class Paper:
    def __init__(self, subject, topic):
        self.subject, self.topic, self.items = subject, topic, []

    def q(self, diff, sub, stem, answer, distractors, letter, expl, truth, wrong, rounded=False, hand=False):
        opts = list(distractors)
        opts.insert("ABCD".index(letter), answer)
        self.items.append(dict(diff=diff, sub=sub, stem=stem, answer=answer, distractors=distractors, letter=letter,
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
                w.writerow([self.subject, self.topic, it["sub"], it["diff"], it["stem"], *it["opts"], "", it["letter"], it["expl"], "", "no"])
        print(f"{len(self.items)} questions written to {path}")
        for name, key in [("difficulty", "diff"), ("subtopics", "sub"), ("answers", "letter")]:
            print(f"{name}:", dict(sorted(Counter(it[key] for it in self.items).items())))
        by_hand = [i for i, it in enumerate(self.items, 1) if it["hand"]]
        if by_hand:
            print("checked by hand (words, nothing to compute):", by_hand)
        for it in self.items:
            print(f"  {it['letter']} {it['answer']:<24} {it['stem'][:70]!r}")
