r"""Builder and checker for Biology questions. Extends the Physics one (../../physics/answer-checks/physics.py).

`paper = Paper("Topic")`, then:
- `paper.idea(diff, subtopic, stem, answer, lead, {wrong option: reason, ...}, source)`: a question about facts or ideas.
  A script can't check these. `source` says where the fact was read: a book page or a syllabus item.
- `paper.calc(diff, subtopic, stem, answer, lead, {wrong option: (value, reason), ...}, truth, rounded=False)`: something to
  work out. `truth` is worked out from the question's data, and each `value` is what that wrong option's mistake gives.
- `paper.write(path)`: checks everything, then writes the import CSV.
The explanation is the lead, then "Option <wrong option> <reason>." for each wrong option, so none can be left out.
A subtopic from another main topic is written "Topic / Subtopic".

Answer letters are given out by the builder: 7, 7, 6 and 6 of A-D in 26 questions, never three the same in a row.
It also stops if the right answer is the longest option in more than 10 questions of 26, since that gives answers away.

Genetics: cross("Tt", "Tt") gives the genotypes of the offspring as a Counter, and share(cross, test) the fraction that
passes a test. Genes are pairs of letters: cross("RrYy", "rryy").

`python3 <file>.py <out.csv> --blind` writes nothing. It prints only the idea questions, with shuffled options and no key.
"""
import os, random, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "physics", "answer-checks"))
from collections import Counter
from fractions import Fraction as F
from itertools import product
import physics
from physics import Q
from mcq import Ratio

physics.UNITS.update({"μm": (F(1, 10 ** 6), physics._d(m=1)), "days": (86400, physics._d(s=1))})

def gametes(parent):
    return ["".join(g) for g in product(*[parent[i:i + 2] for i in range(0, len(parent), 2)])]

def cross(p1, p2):
    out = Counter()
    for a, b in product(gametes(p1), gametes(p2)):
        out["".join("".join(sorted(x + y)) for x, y in zip(a, b))] += 1
    return out

def share(offspring, test):
    return F(sum(n for g, n in offspring.items() if test(g)), sum(offspring.values()))

def letters(n, seed):
    """Balanced answer letters in a fixed random order for each file, never three the same in a row."""
    rng = random.Random(seed); order = rng.sample("ABCD", 4)
    pool = [order[i % 4] for i in range(n)]
    while True:
        rng.shuffle(pool)
        if all(len(set(pool[i:i + 3])) > 1 for i in range(n - 2)):
            return pool

class Paper(physics.Paper):
    def __init__(self, topic):
        super().__init__(topic); self.subject = "Biology"

    @staticmethod
    def _expl(lead, wrong):
        return lead.strip() + "\n\n" + " ".join(f"Option {d} {r.strip().rstrip('.')}." for d, r in wrong.items())

    def idea(self, diff, sub, stem, answer, lead, wrong, source):
        super().idea(diff, sub, stem, answer, list(wrong), "A", self._expl(lead, wrong), source)

    def calc(self, diff, sub, stem, answer, lead, wrong, truth, rounded=False):
        super().calc(diff, sub, stem, answer, list(wrong), "A", self._expl(lead, {d: r for d, (_, r) in wrong.items()}),
                     truth, [v for v, _ in wrong.values()], rounded=rounded)

    def write(self, path):
        assert all(len(it["opts"]) == 4 for it in self.items), [it["stem"] for it in self.items if len(it["opts"]) != 4]
        for it, letter in zip(self.items, letters(len(self.items), self.items[0]["stem"])):
            it["letter"] = letter; it["opts"] = list(it["distractors"]); it["opts"].insert("ABCD".index(letter), it["answer"])
        longest = [i for i, it in enumerate(self.items, 1) if len(it["answer"]) > max(map(len, it["distractors"])) + 3]
        if len(longest) > len(self.items) * 10 // 26:
            sys.exit(f"the right answer is the longest option too often: {longest}")
        levels = Counter(it["diff"] for it in self.items)
        assert levels == {"easy": 8, "medium": 11, "hard": 7}, levels
        super().write(path)
