r"""SS3 Mendel's laws and genetic crosses questions (Modern Biology, Chapter 25, pages 543-552 and 558-559).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss3-mendel-and-genetic-crosses.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Genetics")
calc, idea = paper.calc, paper.idea

GT, GC = "Genetic terms and Mendel's laws", "Genetic crosses"

# ======================= EASY =======================
idea("easy", GT, "What is **genetics**?", "The study of heredity and variation",
     "It explains why children **resemble** their parents and yet differ from them.",
     {"The study of insects": "is entomology", "The study of the environment": "is ecology", "The study of tissues": "is histology"}, "Page 543")
idea("easy", GT, "Who is known as the **father of genetics**?", "Gregor Mendel",
     "He carried out breeding experiments with garden **peas**.",
     {"Charles Darwin": "is known for natural selection", "Louis Pasteur": "is known for his work on germs", "Robert Hooke": "first described cells"}, "Pages 543 and 551")
idea("easy", GT, "The **genetic make-up** of an organism is its", "genotype",
     "It is written in letters, for example **Tt**.",
     {"phenotype": "is what the organism looks like", "karyotype": "is the full set of chromosomes as seen in a picture", "habitat": "is the place where it lives"}, "Pages 544 and 549")
idea("easy", GT, "An organism with **two different alleles** of a gene, such as Tt, is", "heterozygous",
     "*Hetero-* means **different**.",
     {"homozygous": "means having two alleles that are the same", "haploid": "means having one set of chromosomes", "recessive": "describes an allele that is hidden by another"}, "Pages 547 and 549")
idea("easy", GT, "An allele that shows its effect even when **only one copy** is present is", "dominant",
     "It is written with a **capital** letter.",
     {"recessive": "shows its effect only when there are two copies", "acquired": "describes a change gained during life", "diploid": "describes a cell with two sets of chromosomes"}, "Pages 545 and 549")
idea("easy", GT, "Which plant did **Mendel** use in his experiments?", "Garden pea",
     "It grows quickly and has clear pairs of **contrasting** features, such as tall and dwarf.",
     {"Maize": "was not his main plant", "Hibiscus": "was not his plant", "Pawpaw": "was not his plant"}, "Page 551")
idea("easy", GT, "What does **phenotype** mean?", "The features of an organism that can be observed",
     "It results from the genes **and** the environment.",
     {"The pair of genes for a feature": "is the genotype", "The place of a gene on a chromosome": "is the locus", "The number of chromosomes in a cell": "is not the phenotype"}, "Pages 544 and 549")
idea("easy", GC, "Tall (T) is dominant to dwarf (t). What will all the offspring of **TT × tt** look like?", "Tall",
     "All of them are **Tt**.",
     {"Dwarf": "is wrong because each plant has a T allele", "Half tall, half dwarf": "is the result of Tt × tt", "Medium in height": "is wrong because T is fully dominant"}, "Pages 545-546")

# ======================= MEDIUM =======================
calc("medium", GC, "Two **Tt** pea plants are crossed (T = tall, t = dwarf). What fraction of the offspring is expected to be **dwarf**?", "$\\dfrac{1}{4}$",
     "The offspring are TT, Tt, Tt and tt. Only **tt** is dwarf.",
     {"$\\dfrac{3}{4}$": (F(3, 4), "is the fraction that is tall"), "$\\dfrac{1}{2}$": (F(1, 2), "is the fraction that is heterozygous"), "$\\dfrac{1}{3}$": (F(1, 3), "reads the ratio 3 : 1 as a fraction wrongly")}, share(cross("Tt", "Tt"), lambda g: "T" not in g))
calc("medium", GC, "A red-flowered plant **Rr** is crossed with a white-flowered plant **rr**. If 80 seeds grow, about how many plants should have **white** flowers?", "40",
     "Rr × rr gives half Rr (red) and half **rr** (white): $\\dfrac{1}{2} \\times 80 = 40$.",
     {"20": (F(80, 4), "uses the 3 : 1 ratio"), "60": (F(240, 4), "uses the 3 : 1 ratio for red"), "80": (80, "takes all the plants as white")}, 80 * share(cross("Rr", "rr"), lambda g: "R" not in g))
idea("medium", GC, "What is a **test cross**?", "Crossing an organism with a homozygous recessive one",
     "It shows whether an organism with the **dominant** feature is TT or Tt.",
     {"Crossing an organism with a homozygous dominant one": "is wrong because all the young would show the dominant feature", "Crossing two organisms of different species": "is not a test cross", "Crossing a plant with itself for many years": "is selfing"}, "Pages 547-549")
idea("medium", GT, "What does Mendel's **first law** (law of segregation) state?", "The two alleles of a gene separate when gametes form",
     "Each **gamete** gets only one allele of each pair.",
     {"The two alleles of a gene mix and become one": "is wrong because alleles do not blend", "Genes on one chromosome are always inherited together": "describes linkage", "Acquired features pass to the young": "is Lamarck's idea"}, "Page 551")
idea("medium", GT, "Mendel's **second law** says that pairs of alleles are inherited", "independently of one another",
     "This is true for genes on **different** chromosomes.",
     {"always in the same groups": "describes linkage", "only from the mother": "is wrong because each parent gives half", "in equal numbers of four": "is not what the law says"}, "Page 551")
idea("medium", GC, "Tall (T) is dominant to dwarf (t). Which cross always gives offspring of only **one phenotype**?", "Homozygous tall × heterozygous tall",
     "This is TT × Tt. Every one of the young gets at least one **T**.",
     {"Heterozygous tall × heterozygous tall": "gives tall and dwarf in the ratio 3 : 1", "Heterozygous tall × dwarf": "gives tall and dwarf in the ratio 1 : 1", "Any two plants that are tall": "is wrong because two heterozygous tall plants can have dwarf offspring"}, "Pages 546-549")
idea("medium", GC, "What is the **genotypic** ratio of the offspring of Aa × Aa?", "1 AA : 2 Aa : 1 aa",
     "The **phenotypic** ratio is 3 : 1.",
     {"3 AA : 1 aa": "leaves out the heterozygotes", "1 AA : 1 Aa": "is the result of AA × Aa", "All Aa": "is the result of AA × aa"}, "Page 547")
idea("medium", GT, "The **position** of a gene on a chromosome is its", "locus",
     "Alleles of the same gene are found at the same **locus** on a pair of chromosomes.",
     {"gamete": "is a sex cell", "centromere": "is the point where two chromatids join", "zygote": "is a fertilised egg"}, "Pages 544 and 549")
idea("medium", GT, "Why did Mendel **remove the anthers** from some pea flowers before crossing them?", "To prevent self-pollination",
     "He then dusted the stigma with pollen from the plant he had **chosen**.",
     {"To make the flowers larger": "is not the reason", "To kill harmful insects": "is not the reason", "To make the seeds dormant": "is not the reason"}, "Page 552")
idea("medium", GC, "Two **black** goats have a white kid. Black is dominant to white. What are the genotypes of the parents?", "Both heterozygous (Bb)",
     "The white kid is **bb**, so it got a b from each parent.",
     {"Both homozygous dominant (BB)": "is wrong because they could have only black kids", "One homozygous dominant (BB), one heterozygous (Bb)": "is wrong because they could have only black kids", "Both homozygous recessive (bb)": "is wrong because both parents would be white"}, "Page 547")
calc("medium", GC, "How many different kinds of **gametes** can an organism of genotype **AaBb** form, if the genes are on different chromosomes?", "4",
     "They are **AB, Ab, aB and ab**.",
     {"2": (2, "is the number for an organism that is Aa only"), "8": (8, "is the number for three pairs of alleles, AaBbCc"), "16": (16, "is the number of boxes in the square for AaBb × AaBb")}, len(set(gametes("AaBb"))))

# ======================= HARD =======================
calc("hard", GC, "In peas, round seed (R) is dominant to wrinkled (r), and yellow (Y) to green (y). Two **RrYy** plants are crossed. Out of 320 seeds, how many should be **wrinkled and green**?", "20",
     "The ratio is 9 : 3 : 3 : 1. Only 1 in 16 is **rryy**: $\\dfrac{1}{16} \\times 320 = 20$.",
     {"60": (320 * F(3, 16), "uses 3/16, the share that is wrinkled and yellow"), "80": (320 * F(1, 4), "considers only one of the two features"), "180": (320 * F(9, 16), "uses 9/16, the share that is round and yellow")}, 320 * share(cross("RrYy", "RrYy"), lambda g: g == "rryy"))
calc("hard", GC, "Two parents who are both carriers of albinism (**Aa**) have a child of **normal** skin colour. What is the chance that this child is a **carrier**?", "$\\dfrac{2}{3}$",
     "The normal children are AA, Aa and Aa. Two of these **three** are carriers.",
     {"$\\dfrac{1}{2}$": (F(1, 2), "counts the albino child as well"), "$\\dfrac{1}{4}$": (F(1, 4), "is the chance of an albino child"), "$\\dfrac{3}{4}$": (F(3, 4), "is the chance of a normal child")},
     share(cross("Aa", "Aa"), lambda g: g == "Aa") / share(cross("Aa", "Aa"), lambda g: "A" in g))
idea("hard", GC, """A tall plant of unknown genotype was crossed with a dwarf plant (tt). The results were:

| Tall | Dwarf |
|---|---|
| 52 | 48 |

What was the genotype of the tall parent?""", "Heterozygous (Tt)",
     "About **half** the offspring are dwarf, so the tall parent carried a t allele.",
     {"Homozygous dominant (TT)": "is wrong because it would give tall plants only", "Homozygous recessive (tt)": "is wrong because such a plant is dwarf", "It cannot be told from these results": "is wrong because only one genotype fits"}, "Pages 547-549")
calc("hard", GC, "The chance that a couple's child is an albino is **1/4**. What is the chance that their first **two** children are both albinos?", "$\\dfrac{1}{16}$",
     "Each birth is separate: $\\dfrac{1}{4} \\times \\dfrac{1}{4} = \\dfrac{1}{16}$.",
     {"$\\dfrac{1}{4}$": (F(1, 4), "is the chance for one child"), "$\\dfrac{1}{2}$": (F(1, 2), "adds the two chances"), "$\\dfrac{1}{8}$": (F(1, 8), "multiplies by 1/2 instead of 1/4")}, share(cross("Aa", "Aa"), lambda g: g == "aa") ** 2)
idea("hard", GC, "A couple have four children, and **all four** are girls. What is the chance that the next child is a boy?", "One in two",
     "The sex of each child is decided **afresh** by the sperm.",
     {"Four in five": "is wrong because earlier births do not affect the next", "Certain": "is wrong because the child may be a girl", "One in five": "is wrong because earlier births do not affect the next"}, "Pages 558-560")
idea("hard", GC, "Mendel counted **705** purple-flowered and **224** white-flowered plants in the F2. Why is this not exactly 3 : 1?", "Which gametes meet is a matter of chance",
     "The **larger** the number of plants, the closer the ratio comes to 3 : 1.",
     {"Some purple plants were really white": "is not the reason", "White flowers have fewer genes": "is not true", "The law of segregation does not hold for peas": "is not true"}, "Pages 552 and 558-559")
calc("hard", GC, "In maize, purple grain (P) is dominant to yellow (p). A cob from the cross **Pp × Pp** has 360 grains. How many are expected to be **purple but not true-breeding**?", "180",
     "These grains are **Pp**, which are half of the total: $\\dfrac{1}{2} \\times 360 = 180$.",
     {"270": (270, "counts all the purple grains"), "90": (90, "counts only the true-breeding purple grains"), "120": (120, "divides the total by 3")}, 360 * share(cross("Pp", "Pp"), lambda g: g == "Pp"))

paper.write(sys.argv[1])
