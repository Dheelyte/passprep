r"""Builder and checker for Economics questions. Extends the Biology one (../../biology/answer-checks/bio.py).

`paper = Paper("Topic")`, then:
- `paper.idea(diff, subtopic, stem, answer, lead, {wrong option: reason, ...}, source)`: a question about facts or ideas.
  A script can't check these. `source` says where the fact was read: a book page or a syllabus item.
- `paper.calc(diff, subtopic, stem, answer, lead, {wrong option: (value, reason), ...}, truth, rounded=False)`: something to
  work out. `truth` is worked out from the question's data, and each `value` is what that wrong option's mistake gives.
  Options are text with numbers in it, such as "₦4,800", "−1.5", "25%", "₦20 and 60 units" or "2 : 3". The numbers are
  compared with `truth` (a number, or a tuple if there are several), and the words around them must be the same in all four.
- `paper.write(path)`: checks everything, then writes the import CSV.
The explanation is the lead, then "Option <wrong option> <reason>." for each wrong option, so none can be left out.
A subtopic from another main topic is written "Topic / Subtopic".

The builder gives out the answer letters evenly (never three the same in a row), and stops if the right answer is the
longest option in more than 10 questions of 26, since that gives answers away.

`python3 <file>.py <out.csv> --blind` writes nothing. It prints only the idea questions, with shuffled options and no key.
"""
import os, re, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "biology", "answer-checks"))
from fractions import Fraction as F
from statistics import mean, median, mode, pvariance, pstdev
import bio

NUM = r"[-−]?₦?\d[\d,]*(?:\.\d+)?"

def numbers(opt):
    return tuple(F(re.sub(r"[₦,]", "", n).replace("−", "-")) for n in re.findall(NUM, opt))

def words(opt):
    return re.sub(r"[-−]?(₦?)\d[\d,]*(?:\.\d+)?", r"\1#", opt)

def equal(opt, target, rounded=False):
    shown, target = numbers(opt), target if isinstance(target, tuple) else (target,)
    places = [len(m.partition(".")[2]) for m in re.findall(NUM, opt)]
    return len(shown) == len(target) and all(
        abs(float(a) - float(b)) <= (0.5 * 10 ** -p if rounded else 0) + 1e-9 * max(1, abs(float(b)))
        for a, b, p in zip(shown, target, places))

class Paper(bio.Paper):
    def __init__(self, topic):
        super().__init__(topic); self.subject = "Economics"

    def problems(self, it):
        if it["hand"]:
            return super().problems(it)
        r, out = it["rounded"], []
        if [equal(o, it["truth"], r) for o in it["opts"]] != [o == it["answer"] for o in it["opts"]]:
            out.append(f"key {it['answer']} does not match the computed answer {it['truth']}")
        if len(it["wrong"]) != 3 or len(it["distractors"]) != 3:
            out.append("needs exactly 3 distractors and 3 mistakes")
        out += [f"distractor {d} does not match its mistake ({w})" for d, w in zip(it["distractors"], it["wrong"]) if not equal(d, w, r)]
        if len({numbers(o) for o in it["opts"]}) != 4:
            out.append("two options show the same value")
        if len({words(o) for o in it["opts"]}) != 1:
            out.append(f"the options are not worded alike: {it['opts']}")
        return out
