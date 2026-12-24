r"""Shared checker for algebra questions.

`ev(tex, env)` evaluates the maths inside a KaTeX option exactly as it is displayed, so a check
tests what students will see, not a separate copy of it. It understands numbers, single-letter
variables, + - ( ), implicit multiplication, ^, \frac, \dfrac, \overline (as a bracket),
\times, \div and \left/\right. Anything else raises an error, so a typo can't slip through.

`same(a, b)` tests two expressions for equality at several random rational points.
"""
import math, random, re
from fractions import Fraction as F

def _group(s, i):
    """Return (contents, next index) of the {...} group starting at s[i]."""
    assert s[i] == "{", s
    depth, j = 0, i
    while True:
        if s[j] == "{":
            depth += 1
        elif s[j] == "}":
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
        j += 1

def _convert(s):
    out, i = [], 0
    while i < len(s):
        c = s[i]
        if s.startswith(("\\frac", "\\dfrac", "\\tfrac"), i):
            assert not (out and out[-1][-1:].isdigit()), f"mixed number in {s!r}: write it as an improper fraction"
            i = s.index("{", i)
            a, i = _group(s, i)
            b, i = _group(s, i)
            out.append(f"(({_convert(a)})/({_convert(b)}))")
        elif s.startswith("\\sqrt", i):
            a, i = _group(s, i + len("\\sqrt"))
            out.append(f"√({_convert(a)})")
        elif s.startswith("\\pi", i):
            out.append("π"); i += 3
        elif s.startswith("\\overline", i):
            a, i = _group(s, i + len("\\overline"))
            out.append(f"({_convert(a)})")
        elif c == "^":
            if s[i + 1] == "{":
                a, i = _group(s, i + 1)
                out.append(f"**({_convert(a)})")
            else:
                out.append("**" + s[i + 1]); i += 2
        elif c == "\\":
            raise ValueError(f"unsupported command in {s!r} at {s[i:i+10]!r}")
        elif c in "{}":
            out.append("(" if c == "{" else ")"); i += 1
        else:
            out.append(c); i += 1
    return "".join(out)

def to_py(tex):
    s = tex.strip()
    m = re.fullmatch(r"\$([^$]+)\$", s)
    assert m, f"option must be a single $...$ expression: {tex!r}"
    s = re.sub(r"^\s*[a-zA-Z]\s*=\s*", "", m.group(1))  # an option may be written "x = ..."
    for a, b in [("\\left", ""), ("\\right", ""), ("\\,", ""), ("\\times", "*"), ("\\div", "/"), ("\\big", "")]:
        s = s.replace(a, b)
    s = _convert(s).replace(" ", "")
    toks = re.findall(r"\d+\.\d+|\d+|[a-zA-Zπ]|√|\*\*|[-+*/()]", s)
    assert "".join(toks) == s, f"could not read {tex!r} (got {s!r})"
    out, prev = [], None
    for t in toks:
        kind = "num" if t[0].isdigit() else "var" if t.isalpha() else t
        if prev in ("num", "var", ")") and kind in ("var", "(", "√") or prev in ("var", ")") and kind == "num":
            out.append("*")
        out.append(f"F('{t}')" if kind == "num" else f"V['{t}']" if kind == "var" else "_sqrt" if kind == "√" else t)
        prev = kind
    return "".join(out)

def letters(tex):
    return set(re.findall(r"V\['(\w)'\]", to_py(tex)))

def _sqrt(x):
    """Exact square root when x is a perfect square fraction, otherwise a float."""
    if x < 0:
        raise ValueError("square root of a negative number")
    x = F(x)
    n, d = math.isqrt(x.numerator), math.isqrt(x.denominator)
    return F(n, d) if n * n == x.numerator and d * d == x.denominator else math.sqrt(x)

def ev(tex, env):
    return eval(to_py(tex), {"F": F, "V": env, "_sqrt": _sqrt})

def close(x, y):
    if isinstance(x, F) and isinstance(y, F):
        return x == y
    return abs(x - y) <= 1e-9 * max(1, abs(x), abs(y))

_rng = random.Random(2026)

def _points(names, n=8, positive=False):
    pool = range(1, 20) if positive else [x for x in range(-19, 20) if x]
    for _ in range(n):
        yield {v: F(_rng.choice(pool), _rng.randint(1, 7)) for v in sorted(names)}

def value(target, env):
    return target(env) if callable(target) else ev(target, env)

def same(a, b, names):
    """True if a and b agree at every random point where both are defined (at least 5 points)."""
    ok = 0
    for env in _points(names, 12):
        try:
            x, y = value(a, env), value(b, env)
        except (ZeroDivisionError, ValueError):
            continue
        if not close(x, y):
            return False
        ok += 1
    assert ok >= 5, "too few usable test points"
    return True


def _sides(eq_tex):
    sides = eq_tex.strip().strip("$").split("=")
    assert len(sides) == 2, eq_tex
    return [f"${x.strip()}$" for x in sides]

def solves(eq_tex, var, opt_tex):
    """True if the value in opt_tex (e.g. "$x = 5$") makes the equation true."""
    lhs, rhs = _sides(eq_tex)
    env = {var: ev(opt_tex, {})}
    return close(ev(lhs, env), ev(rhs, env))

def subject_ok(formula_tex, subject, opt_tex, n=20):
    """True if subject = opt_tex satisfies the formula at every usable random positive point."""
    lhs, rhs = _sides(formula_tex)
    names = (letters(lhs) | letters(rhs) | letters(opt_tex)) - {subject}
    ok = 0
    for env in _points(names, n, positive=True):
        try:
            env[subject] = ev(opt_tex, env)
            good = close(ev(lhs, env), ev(rhs, env))
        except (ZeroDivisionError, ValueError, TypeError):
            continue
        if not good:
            return False
        ok += 1
    assert ok >= 5, f"too few usable test points for {opt_tex}"
    return True
