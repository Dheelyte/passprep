r"""SS3 Dominance, linkage and sex-linked characters questions (Modern Biology, Chapter 25, pages 559-563).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss3-dominance-linkage-and-sex-linked-characters.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Genetics")
calc, idea = paper.calc, paper.idea

DM, LS = "Dominance and multiple alleles", "Linkage, sex determination and sex-linked characters"
both = lambda g: "A" in g and "B" in g

# ======================= EASY =======================
idea("easy", LS, "Which sex chromosomes does a normal **man** have?", "XY",
     "A woman has **XX**.",
     {"XX": "is found in a normal woman", "YY": "is not found in normal people", "XO": "is found in Turner's syndrome"}, "Page 560")
idea("easy", LS, "Which parent's gamete decides the **sex** of a child?", "The father's",
     "A sperm carries either **X or Y**. All eggs carry X.",
     {"The mother's": "is wrong because all eggs carry an X", "Both equally": "is wrong because only the sperm can carry a Y", "Neither": "is wrong because the sperm decides it"}, "Page 560")
idea("easy", LS, "Which condition is **sex-linked**?", "Colour blindness",
     "Its gene is on the **X chromosome**.",
     {"Malaria": "is an infection", "Albinism": "is inherited, but its gene is not on a sex chromosome", "Sickle-cell disease": "is inherited, but its gene is not on a sex chromosome"}, "Page 561")
idea("easy", LS, "**Haemophilia** is a condition in which", "the blood does not clot properly",
     "Even a small cut may **bleed** for a long time.",
     {"the skin has no colour": "is albinism", "the red cells are sickle-shaped": "is sickle-cell disease", "the eyes cannot see far objects": "is short sight"}, "Page 562")
idea("easy", DM, "How many **alleles** control the ABO blood groups?", "Three",
     "They are **A, B and O**. Each person has only two of them.",
     {"One": "is too few", "Two": "is the number that each person has", "Four": "is the number of blood groups"}, "Pages 562-563")
idea("easy", DM, "What is the **genotype** of a person of blood group O?", "OO",
     "The O allele is **recessive**, so two copies are needed.",
     {"AO": "is group A", "BO": "is group B", "AB": "is group AB"}, "Pages 562-563")
idea("easy", DM, "A red flower crossed with a white flower gives all **pink** flowers. This is an example of", "incomplete dominance",
     "**Neither** allele fully hides the other.",
     {"complete dominance": "would give all red or all white flowers", "sex linkage": "is about genes on the sex chromosomes", "natural selection": "is about survival"}, "Pages 559-560")
idea("easy", LS, "What is the chance that a baby will be a **girl**?", "One in two",
     "Half of the sperms carry an **X** chromosome.",
     {"One in four": "is too small", "Three in four": "is too large", "One in three": "is too small"}, "Page 560")

# ======================= MEDIUM =======================
calc("medium", DM, "Two **pink** four o'clock flowers (Rr) are crossed. What percentage of the offspring should be **pink**?", "50%",
     "Rr × Rr gives 1 RR (red) : 2 **Rr** (pink) : 1 rr (white).",
     {"25%": (Q(25, "%"), "is the percentage of white, or of red"), "75%": (Q(75, "%"), "treats red as completely dominant"), "100%": (Q(100, "%"), "is the result of RR × rr")}, Q(100 * share(cross("Rr", "Rr"), lambda g: g == "Rr"), "%"))
idea("medium", DM, "In a person of group **AB**, both the A and the B alleles show their effect. This is called", "co-dominance",
     "The red cells carry **both** antigens.",
     {"incomplete dominance": "gives a blend, as in pink flowers", "recessiveness": "means that the allele is hidden", "linkage": "is about genes on one chromosome"}, "Page 560")
idea("medium", DM, "A man of group **O** marries a woman of group **AB**. Which blood groups can their children have?", "A or B only",
     "Each child gets **O** from the father and either A or B from the mother.",
     {"AB or O only": "is wrong because no child gets both A and B, or two O's", "O only": "is wrong because the mother has no O allele", "A, B, AB or O": "is possible only for AO × BO"}, "Pages 562-563")
idea("medium", LS, "Why are more **men** than women colour-blind?", "Men have only one X chromosome",
     "One **recessive** allele is enough to show in a man. A woman needs two.",
     {"Men have two Y chromosomes": "is wrong because they have one", "The gene is on the Y chromosome": "is wrong because it is on the X", "Men use their eyes more": "is not the reason"}, "Page 561")
idea("medium", LS, "A woman who has one normal allele and one allele for haemophilia is called a", "carrier",
     "Her own blood **clots**, but she may pass the allele to her children.",
     {"sufferer": "would show the disease", "donor": "gives blood", "mutant": "is an organism with a new, changed gene"}, "Pages 561-562")
idea("medium", LS, "What is **linkage**?", "Genes on the same chromosome being inherited together",
     "Linked genes do **not** follow Mendel's law of independent assortment.",
     {"Two alleles showing their effects together": "is co-dominance", "A pair of chromosomes failing to separate": "is non-disjunction", "Genes on different chromosomes moving separately": "is independent assortment"}, "Page 560")
idea("medium", DM, "**Skin colour** in humans ranges from very dark to very light. Why?", "Many genes control it",
     "This is **polygenic** inheritance. It gives continuous variation.",
     {"One gene with two alleles controls it": "would give only two or three types", "It is linked to the Y chromosome": "is not true", "It is controlled by the blood group": "is not true"}, "Page 563")
idea("medium", LS, "A colour-blind man marries a woman who is **not a carrier**. What will their children be like?", "All normal, but the daughters are carriers",
     "Daughters get the father's **X**. Sons get his Y.",
     {"All the sons are colour-blind": "is wrong because sons get his Y, not his X", "All the children are colour-blind": "is wrong because each has a normal allele from the mother", "Half of the daughters are colour-blind": "is wrong because they have one normal allele each"}, "Page 561")
idea("medium", LS, "From which parent does a **son** inherit haemophilia?", "Mother",
     "His only **X** chromosome comes from her.",
     {"Father": "gives him a Y chromosome", "Both parents": "is wrong because the Y does not carry the gene", "Either parent": "is wrong because the father gives a Y to a son"}, "Pages 561-562")
idea("medium", DM, "Which genotypes can a person of blood group **A** have?", "AA or AO",
     "**A** is dominant to O.",
     {"AB or AO": "is wrong because AB is group AB", "AA only": "leaves out AO", "AO or OO": "is wrong because OO is group O"}, "Pages 562-563")
calc("medium", LS, "A maternity home recorded **640** births in a year. About how many of the babies are expected to be **boys**?", "320",
     "XX × XY gives half XX and half XY: $\\dfrac{1}{2} \\times 640 = 320$.",
     {"160": (160, "takes a quarter"), "480": (480, "takes three-quarters"), "213": (F(640, 3), "divides by 3")}, 640 * share(cross("XX", "XY"), lambda g: "Y" in g), rounded=True)

# ======================= HARD =======================
calc("hard", DM, "A man is group A (**AO**) and his wife is group B (**BO**). What is the chance that their child is group **O**?", "$\\dfrac{1}{4}$",
     "The children may be AB, AO, BO or **OO**, each with the same chance.",
     {"0": (0, "assumes that an A parent and a B parent cannot have an O child"), "$\\dfrac{1}{2}$": (F(1, 2), "counts only one parent's alleles"), "$\\dfrac{3}{4}$": (F(3, 4), "is the chance of not being group O")}, share(cross("AO", "BO"), lambda g: g == "OO"))
calc("hard", LS, "A woman who is a **carrier** of colour blindness marries a man with normal sight. What is the chance that a **son** of theirs is colour-blind?", "$\\dfrac{1}{2}$",
     "Each son gets **one** of the mother's two X chromosomes, and half of these carry the allele.",
     {"$\\dfrac{1}{4}$": (F(1, 4), "is the chance for any child, son or daughter"), "1": (1, "assumes that both her X chromosomes carry the allele"), "0": (0, "looks only at the father's normal sight")},
     share(cross("Cc", "CY"), lambda g: g == "Yc") / share(cross("Cc", "CY"), lambda g: "Y" in g))
idea("hard", LS, "A girl is **colour-blind**. What must be true of her parents?", "Her father is colour-blind, and her mother has the allele",
     "She needs the recessive allele on **both** X chromosomes, one from each parent.",
     {"Her father has normal sight, and her mother is colour-blind": "is wrong because she would get a normal allele from him", "Both her parents have two normal alleles": "is not possible", "Only her mother has the allele": "is wrong because she needs one from each parent"}, "Page 561")
idea("hard", DM, "In a hospital, baby 1 is group **O** and baby 2 is group **AB**. The Bello parents are A and B. The Okafor parents are both O. Which baby belongs to the Okafors?", "Baby 1",
     "Two O parents can have only **O** children.",
     {"Baby 2": "is wrong because an AB child needs an A and a B allele", "Either baby": "is wrong because baby 2 is not possible for them", "Neither baby": "is wrong because baby 1 is possible"}, "Pages 515 and 562-563")
idea("hard", LS, "In fruit flies, grey body (G) and long wing (L) are on the **same chromosome**. A fly GgLl is crossed with ggll. The offspring are nearly all grey-long or black-short, in equal numbers. A few are grey-short or black-long. What explains the **few**?", "Crossing over between the two genes",
     "The nearer two genes are on a chromosome, the **fewer** such new combinations appear.",
     {"Independent assortment of the genes": "would give four equal groups", "The few flies had poor food": "is not a likely cause of the pattern", "Incomplete dominance of grey": "would give an in-between colour"}, "Pages 557 and 560")
calc("hard", DM, "In some cattle, red (RR) crossed with white (WW) gives **roan** (RW). A farmer crosses two roan animals and gets 24 calves. How many are expected **not** to be roan?", "12",
     "RW × RW gives 1 red : 2 roan : 1 white. Half are **not** roan: $\\dfrac{1}{2} \\times 24 = 12$.",
     {"6": (6, "counts only the red ones or only the white ones"), "18": (18, "treats one colour as completely dominant"), "24": (24, "takes all the calves as not roan")}, 24 * share(cross("RW", "RW"), lambda g: g != "RW"))
idea("hard", LS, "A man blames his wife because they have **only daughters**. What is the correct answer to him?", "His own sperms decide the sex of each child",
     "By **chance**, an X-bearing sperm reached the egg each time.",
     {"Her eggs carry only Y chromosomes": "is wrong because eggs carry X", "Her food decides the sex of the child": "is not true", "Both of them carry two X chromosomes": "is wrong because he has X and Y"}, "Page 560")

paper.write(sys.argv[1])
