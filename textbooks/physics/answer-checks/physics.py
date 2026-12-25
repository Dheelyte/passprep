r"""Builder and checker for Physics questions. Extends the Maths one (../../mathematics/answer-checks/mcq.py) with units.

`Paper(topic)`:
- `.calc(diff, subtopic, stem, answer, distractors, letter, expl, truth, wrong, rounded=False)`: a question with something to
  work out. `truth` is worked out from the question's data and `wrong` lists what each distractor's stated mistake gives.
  Options are compared as quantities, number and unit together: 50 cm equals 0.5 m, and 5 m does not equal 5 s.
  Write values as Q(2.46, "cm"); options as "2.46 cm", "$25\text{ cm}^3$", "$2.5 \times 10^{-6}\text{ m}^2$",
  "12 kg and 19.2 N", or a unit on its own such as "$\text{kg m}^2\text{ s}^{-2}$".
  Dimensions such as $ML^2T^{-2}$ are compared with dim("J").
- `.idea(diff, subtopic, stem, answer, distractors, letter, expl, source)`: a question about facts or ideas. A script can't
  check these. `source` says where the fact was read: a book page or a syllabus item.
Every explanation must name every wrong option, as in the Maths files.

`python3 <file>.py <out.csv> --blind` writes nothing. It prints only the idea questions, with shuffled options and no key, for answering again.
"""
import os, random, re, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "mathematics", "answer-checks"))
from fractions import Fraction as F
import mcq
from algebra_check import ev

BASE = ["kg", "m", "s", "A", "K", "mol", "cd"]
def _d(**k): return tuple(F(k.get(b, 0)) for b in BASE)
# unit: (size in S.I., dimensions). The gram, litre, minute, hour, tonne, kWh and electronvolt are kept separate from prefixes.
UNITS = {"m": (1, _d(m=1)), "g": (F(1, 1000), _d(kg=1)), "s": (1, _d(s=1)), "A": (1, _d(A=1)), "K": (1, _d(K=1)),
         "°C": (1, _d(K=1)), "mol": (1, _d(mol=1)), "cd": (1, _d(cd=1)), "N": (1, _d(kg=1, m=1, s=-2)),
         "J": (1, _d(kg=1, m=2, s=-2)), "W": (1, _d(kg=1, m=2, s=-3)), "Pa": (1, _d(kg=1, m=-1, s=-2)), "Hz": (1, _d(s=-1)),
         "C": (1, _d(A=1, s=1)), "V": (1, _d(kg=1, m=2, s=-3, A=-1)), "Ω": (1, _d(kg=1, m=2, s=-3, A=-2)),
         "F": (1, _d(kg=-1, m=-2, s=4, A=2)), "T": (1, _d(kg=1, s=-2, A=-1)), "Wb": (1, _d(kg=1, m=2, s=-2, A=-1)),
         "H": (1, _d(kg=1, m=2, s=-2, A=-2)), "rad": (1, _d()), "min": (60, _d(s=1)), "minutes": (60, _d(s=1)),
         "h": (3600, _d(s=1)), "hours": (3600, _d(s=1)), "days": (86400, _d(s=1)), "years": (31557600, _d(s=1)),
         "litres": (F(1, 1000), _d(m=3)), "tonnes": (1000, _d(kg=1)), "eV": (F("1.6e-19"), _d(kg=1, m=2, s=-2)),
         "kWh": (3600000, _d(kg=1, m=2, s=-2)), "%": (1, _d()), "dioptres": (1, _d(m=-1))}
PREFIX = {"G": F(10) ** 9, "M": F(10) ** 6, "k": F(1000), "d": F(1, 10), "c": F(1, 100), "m": F(1, 1000), "μ": F(1, 10 ** 6),
          "n": F(1, 10 ** 9), "p": F(1, 10 ** 12)}

def _one(name):
    if name in UNITS:
        return UNITS[name]
    if name[:1] in PREFIX and name[1:] in UNITS and name[1:] in ("m", "g", "s", "A", "K", "N", "J", "W", "Pa", "Hz", "C", "V", "Ω", "F", "T", "Wb", "H", "eV"):
        size, d = UNITS[name[1:]]
        return PREFIX[name[0]] * F(size), d
    raise KeyError(name)

def unit(text):
    """(size, dimensions) of a unit such as "m/s^2", "kg m^2 s^{-2}" or "J/(kg K)"."""
    size, dims, sign = F(1), _d(), 1
    for part in re.findall(r"/|\(|\)|[^\s/()]+", text):
        if part == "/":
            sign = -1; continue
        if part in "()":
            continue
        m = re.fullmatch(r"([^\^]+)(?:\^\{?(-?\d+)\}?)?", part)
        s, d = _one(m.group(1)); p = sign * int(m.group(2) or 1)
        size *= F(s) ** p; dims = tuple(a + p * b for a, b in zip(dims, d))
    return size, dims

class Quantity(tuple):
    """A number with a unit, kept in S.I.: (value, dimensions). `size` is the size of the unit it was written in."""
def Q(value, u):
    size, d = unit(u)
    q = Quantity((float(value) * float(size), d)); q.size = float(size); q.step = 0
    return q

def dim(u):
    """The dimensions of a unit as an expression in M, L and T, to compare with options such as $MLT^{-2}$."""
    d = unit(u)[1]; assert not any(d[3:]), u
    M, L, T = (mcq.LETTERS[c] for c in "MLT")
    return M ** int(d[0]) * L ** int(d[1]) * T ** int(d[2])

NUMBER = r"-?\d[\d,]*(?:\.\d+)?(?: \\times 10\^(?:\{-?\d+\}|\d))?|\\[dt]?frac\{[^{}]+\}\{[^{}]+\}"
def _quantity(text):
    """Reads "2.46 cm" or "2.5 \\times 10^{-6} m^2"; None if it isn't a number with a unit, or a unit alone."""
    if text.startswith("$") and "\\" not in text and "$ " not in text:
        return None  # letters only, such as $MT^{-2}$: dimensions, not a unit
    s = re.sub(r"\\text\{([^{}]*)\}", r"\1", text.replace("$", "")).replace(r"\Omega", "Ω").replace(r"\,", "").replace("\\ ", " ").replace(r"\%", " %")
    s = re.sub(r"\\mu ?", "μ", s).replace(r"^\circ", "°").strip()
    m = re.fullmatch(rf"({NUMBER})?\s*(.*)", s)
    try:
        size, d = unit(m.group(2)) if m and m.group(2) else (None, None)
    except (KeyError, AttributeError):
        return None
    if size is None:
        return None
    num = (m.group(1) or "1").replace(",", "")
    q = Q(ev(f"${num}$", {}), m.group(2))
    places = re.match(r"-?\d+\.(\d+)", num); power = re.search(r"10\^\{?(-?\d+)", num)
    q.step = 10.0 ** (int(power.group(1)) if power else 0) * 10.0 ** -(len(places.group(1)) if places else 0) * float(size)
    return q

def shown(opt):
    parts = [_quantity(p) for p in opt.split(" and ")]
    if all(parts):
        return parts[0] if len(parts) == 1 else tuple(parts)
    return mcq.shown(opt)

def _same(a, b, tol=0.0):
    return a[1] == b[1] and abs(a[0] - b[0]) <= max(tol, 1e-9 * max(abs(a[0]), abs(b[0])))

def equal(opt, target, rounded=False):
    v = shown(opt)
    if isinstance(v, Quantity) or isinstance(target, Quantity):
        return isinstance(v, Quantity) and isinstance(target, Quantity) and _same(v, target, 0.500001 * v.step if rounded else 0)
    if type(v) is tuple and type(target) is tuple:
        return len(v) == len(target) and all(_same(a, b) for a, b in zip(v, target))
    return mcq.equal(opt, target, rounded)

class Paper(mcq.Paper):
    def __init__(self, topic):
        super().__init__("Physics", topic)

    def calc(self, diff, sub, stem, answer, distractors, letter, expl, truth, wrong, rounded=False):
        self.q(diff, sub, stem, answer, distractors, letter, expl, truth, wrong, rounded=rounded)
        self.items[-1]["source"] = None

    def idea(self, diff, sub, stem, answer, distractors, letter, expl, source):
        assert source, stem
        self.q(diff, sub, stem, answer, distractors, letter, expl, answer, list(distractors), hand=True)
        self.items[-1]["source"] = source

    def problems(self, it):
        if it["hand"]:
            out = [] if len(set(o.lower() for o in it["opts"])) == 4 else ["two options are the same"]
            if it["answer"] != it["truth"]:
                out.append("key changed")
        else:
            out, r = [], it["rounded"]
            if [equal(o, it["truth"], r) for o in it["opts"]] != [o == it["answer"] for o in it["opts"]]:
                out.append(f"key {it['answer']} does not match the computed answer {it['truth']}")
            if len(it["wrong"]) != 3 or len(it["distractors"]) != 3:
                out.append("needs exactly 3 distractors and 3 mistakes")
            out += [f"distractor {d} does not match its mistake ({w})" for d, w in zip(it["distractors"], it["wrong"]) if not equal(d, w, r)]
            vals = [shown(o) for o in it["opts"]]
            if any(equal(o, v) for i, o in enumerate(it["opts"]) for v in vals[:i]):
                out.append("two options show the same value")
        tail = it["expl"].partition("Option ")[2].lower()
        return out + [f"wrong option {d} is not explained" for d in it["distractors"] if d.lower() not in tail]

    def write(self, path):
        if "--blind" in sys.argv:  # only the questions, so that the key isn't seen before answering
            rng = random.Random("".join(it["stem"] for it in self.items))  # a different order in every file
            for i, it in enumerate(self.items, 1):
                if it["hand"]:
                    opts = rng.sample(it["opts"], 4)
                    print(f"BLIND Q{i}. {it['stem']}\n   " + "  |  ".join(f"({n}) {o}" for n, o in enumerate(opts, 1)))
            return
        super().write(path)
        print("sources for the idea questions:")
        for i, it in enumerate(self.items, 1):
            if it["hand"]:
                print(f"  Q{i}: {it['source']}")
