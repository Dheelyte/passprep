r"""Builder and checker for Chemistry questions. Extends the Physics one (../../physics/answer-checks/physics.py) with formulas and equations.

Chemistry is typed as [[...]] in any question, option or explanation and written to the CSV as LaTeX:
  [[H2SO4]]  [[SO4^2-]]  [[CuSO4.5H2O]]  [[2Mg(s) + O2(g) -> 2MgO(s)]]  [[N2 + 3H2 <=> 2NH3]]
  An electron is e^-: [[Fe^3+ + e^- -> Fe^2+]]
- Every equation is checked: the atoms and the charges must balance. An option or a stem that is unbalanced on purpose
  is typed [[! ... ]], which must NOT balance.
Helpers that work out an answer from the data:
  Mr("CaCO3")              relative molecular mass, from the AR table below (school values: Cl 35.5, Cu 64, ...)
  ox("H2SO4", "S")         oxidation number, as "+6" (the other elements by the usual rules)
  shells(17)               electron arrangement of the first 20 elements, as "2, 8, 7"
  empirical({"C": 40, ...})simplest formula from masses or percentages, as Fm("CH2O")
  Fm("CH2O")               a formula, for options that are formulas
`Paper(topic).calc(...)` and `.idea(...)` work as in physics.py.
"""
import os, re, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "physics", "answer-checks"))
from collections import Counter
from fractions import Fraction as F
import physics
from physics import Q
from mcq import Ratio

physics.UNITS.update({"atm": (101325, physics._d(kg=1, m=-1, s=-2)), "mmHg": (F(101325, 760), physics._d(kg=1, m=-1, s=-2)),
                      "atoms": (1, physics._d()), "molecules": (1, physics._d()), "ions": (1, physics._d()), "electrons": (1, physics._d())})

AR = {k: F(v) for k, v in dict(H=1, He=4, Li=7, Be=9, B=11, C=12, N=14, O=16, F=19, Ne=20, Na=23, Mg=24, Al=27, Si=28, P=31, S=32, Cl="35.5",
      Ar=40, K=39, Ca=40, Cr=52, Mn=55, Fe=56, Ni=59, Cu=64, Zn=65, Br=80, Ag=108, I=127, Ba=137, Pb=207, Sn=119, Hg=201, Au=197).items()}
Z = {s: i for i, s in enumerate("H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca".split(), 1)}

def atoms(formula):
    """Counter of the atoms in a formula such as "Ca(OH)2" or "CuSO4.5H2O"."""
    total = Counter()
    for part in formula.split("."):
        k, part = re.fullmatch(r"(\d*)(.+)", part).groups()
        stack = [Counter()]
        pos = 0
        for m in re.finditer(r"([A-Z][a-z]?)(\d*)|(\()|\)(\d*)", part):
            assert m.start() == pos, f"can't read the formula {formula}"; pos = m.end()
            if m.group(1):
                assert m.group(1) in AR, f"unknown element {m.group(1)} in {formula}"
                stack[-1][m.group(1)] += int(m.group(2) or 1)
            elif m.group(3):
                stack.append(Counter())
            else:
                inner = stack.pop()
                for e, n in inner.items(): stack[-1][e] += n * int(m.group(4) or 1)
        assert pos == len(part) and len(stack) == 1, f"can't read the formula {formula}"
        for e, n in stack[0].items(): total[e] += n * int(k or 1)
    return total

def Mr(formula, **given):
    """Relative molecular mass. Give other atomic masses by name: Mr("CuO", Cu=F("63.5"))."""
    ar = {**AR, **{k: F(v) for k, v in given.items()}}
    return sum(ar[e] * n for e, n in atoms(formula).items())

def ox(formula, element, charge=0, **known):
    """Oxidation number of one element, from the others: O is -2, H is +1, Group 1 is +1, Group 2 is +2, F and Cl are -1."""
    rules = {**dict(O=-2, H=1, Li=1, Na=1, K=1, Mg=2, Ca=2, Ba=2, Al=3, F=-1, Cl=-1), **known}
    n = atoms(formula)
    v = F(charge - sum(rules[e] * k for e, k in n.items() if e != element), n[element])
    return "0" if v == 0 else f"{'+' if v > 0 else '-'}{abs(v)}"

def shells(z, charge=0):
    n = z - charge; assert z <= 20
    out = []
    for size in (2, 8, 8, 2):
        if n > 0: out.append(min(size, n)); n -= size
    return ", ".join(map(str, out))

class Fm(str):
    """A formula, compared with an option by its text."""

def empirical(parts, order=None):
    mol = {e: F(str(v)) / AR[e] for e, v in parts.items()}
    low = min(mol.values())
    for k in range(1, 7):
        r = {e: v / low * k for e, v in mol.items()}
        if all(abs(v - round(v)) < F(6, 100) * k ** 0 for v in r.values()):
            return Fm("".join(e + (str(round(v)) if round(v) > 1 else "") for e, v in r.items()))
    raise ValueError(parts)

SPECIES = re.compile(r"(\d*)((?:[A-Z][a-z]?\d*|\((?!s\)|l\)|g\)|aq\))|\)\d*|\.\d*)+|e)(?:\^(\d*[+-]))?(\((?:s|l|g|aq)\))?")
def _species(tok):
    m = SPECIES.fullmatch(tok)
    assert m, f"can't read {tok!r}"
    k, f, ch, st = m.groups()
    n = Counter() if f == "e" else atoms(f)
    q = 0 if not ch else (1 if ch[-1] == "+" else -1) * int(ch[:-1] or 1)
    tex = re.sub(r"\.(\d*)", r" \\cdot \1", re.sub(r"(?<=[A-Za-z)])(\d+)", r"_{\1}", f))
    tex = re.sub(r"_\{(\d)\}", r"_\1", tex) + (f"^{{{ch}}}" if ch and len(ch) > 1 else f"^{ch}" if ch else "")
    return int(k or 1), n, q, k + tex + (st or "")

def _side(text):
    n, q, tex = Counter(), 0, []
    for tok in text.split(" + "):
        k, a, c, t = _species(tok.strip())
        for e, v in a.items(): n[e] += k * v
        q += k * c; tex.append(t)
    return n, q, " + ".join(tex)

EQUATIONS = 0
def chem(text):
    """[[...]] to LaTeX. Checks that each equation balances."""
    def one(m):
        global EQUATIONS
        body, bad = m.group(1).strip(), False
        if body.startswith("!"): body, bad = body[1:].strip(), True
        for arrow, tex in ((" <=> ", r"\rightleftharpoons"), (" -> ", r"\rightarrow")):
            if arrow in body:
                (a, qa, ta), (b, qb, tb) = map(_side, body.split(arrow))
                assert ((a, qa) == (b, qb)) != bad, f"{'balances but is marked wrong' if bad else 'does not balance'}: {body}"
                EQUATIONS += 1
                return rf"$\mathrm{{{ta} {tex} {tb}}}$".replace(" + ", r" \,+\, ")
        assert not bad, body
        return rf"$\mathrm{{{_side(body)[2]}}}$".replace(" + ", r" \,+\, ")
    return re.sub(r"\[\[(.+?)\]\]", one, text)

_shown = physics.shown
def shown(opt):
    if opt.startswith(r"$\mathrm{") or re.fullmatch(r"\d+(, \d+)+|[+-]\d+|\+?0", opt):
        return opt
    return _shown(re.sub(r"^\$\+(?=\d)", "$", opt))  # an enthalpy change may be written $+90\text{ kJ/mol}$
physics.shown = shown

_equal = physics.equal
def equal(opt, target, rounded=False):
    """Formulas, electron arrangements and oxidation numbers are compared as text; everything else as in physics.py."""
    text = lambda t: opt.startswith(r"$\mathrm{") or re.fullmatch(r"\d+(, \d+)+|[+-]\d+", t)
    if isinstance(target, str) or text(opt):
        return str(target) == opt
    return _equal(opt, target, rounded)
physics.equal = equal

class Paper(physics.Paper):
    def __init__(self, topic):
        super().__init__(topic); self.subject = "Chemistry"
    def q(self, diff, sub, stem, answer, distractors, letter, expl, truth, wrong, rounded=False, hand=False):
        fix = lambda v: chem(f"[[{v}]]") if isinstance(v, Fm) else chem(v) if isinstance(v, str) else v
        super().q(diff, sub, chem(stem), chem(answer), [chem(d) for d in distractors], letter, chem(expl), fix(truth), [fix(w) for w in wrong], rounded=rounded, hand=hand)
    def write(self, path):
        super().write(path)
        if "--blind" not in sys.argv: print("equations checked for balance:", EQUATIONS)
