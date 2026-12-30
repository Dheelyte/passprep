r"""SS3 Variation and its uses questions (Modern Biology, Chapter 24, pages 511-517).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss3-variation.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Variation and Evolution")
calc, idea = paper.calc, paper.idea

MV, PV, UV = "Morphological variation", "Physiological variation", "Uses of variation"

# ======================= EASY =======================
idea("easy", MV, "What is **variation**?", "Differences among members of the same species",
     "For example, people differ in **height**, colour and blood group.",
     {"Differences between plants and stones": "is not about one species", "The growth of an organism": "is an increase in size", "The movement of a species to a new place": "is migration"}, "Page 511")
idea("easy", MV, "Which of these is a **morphological** variation?", "Height",
     "**Morphology** is about form and structure, which can be seen.",
     {"Blood group": "is physiological; it cannot be seen", "Ability to taste PTC": "is physiological", "Rate of heartbeat": "is physiological"}, "Pages 511-512")
idea("easy", PV, "Which of these is a **physiological** variation?", "Blood group",
     "**Physiology** is about how the body works.",
     {"Skin colour": "is morphological", "Fingerprints": "are morphological", "Body weight": "is morphological"}, "Pages 512-513")
idea("easy", PV, "Which are the four **ABO** blood groups?", "A, B, AB and O",
     "They depend on the **antigens** on the red blood cells.",
     {"A, B, C and D": "is wrong because there are no groups C and D", "A, O, AO and OO": "is wrong because AO and OO are genotypes", "Positive, negative, high and low": "mixes other terms"}, "Page 513")
idea("easy", UV, "What can the **police** use to identify a thief from marks left on a glass?", "Fingerprints",
     "No two people have the **same** set of fingerprints.",
     {"Height": "is shared by many people", "Shoe size": "is shared by many people", "Hair colour": "is shared by many people"}, "Pages 512 and 514")
idea("easy", PV, "Which blood group is the **universal donor** in the ABO system?", "O",
     "Its red cells carry **neither** A nor B antigens.",
     {"AB": "is the universal receiver", "A": "has the A antigen", "B": "has the B antigen"}, "Pages 514-515")
idea("easy", MV, "Which of these shows **continuous** variation?", "Body weight",
     "There is a **range** of values from very light to very heavy.",
     {"Blood group": "has four separate groups", "Ability to roll the tongue": "has two separate groups", "Sex": "has separate groups"}, "Pages 511-512")
idea("easy", PV, "Which of these shows **discontinuous** variation?", "Ability to roll the tongue",
     "A person can either do it or not. There is nothing in **between**.",
     {"Length of the foot": "is continuous", "Skin colour": "is continuous", "Mass of maize cobs": "is continuous"}, "Pages 511-513")

# ======================= MEDIUM =======================
idea("medium", MV, "The heights of 200 students are drawn as a graph. What **shape** is expected?", "A bell-shaped curve",
     "Most students are of **middle** height, and few are very short or very tall.",
     {"Two separate bars": "is seen in discontinuous variation", "A straight line rising all the way": "would mean most students are very tall", "A flat line": "would mean equal numbers at every height"}, "Page 512")
idea("medium", MV, "Two **identical twins** are brought up in different homes. One is much heavier. What causes this difference?", "Their environment",
     "They have the same genes, but their **food and exercise** differ.",
     {"Their genes": "are the same in identical twins", "Their blood group": "is the same and does not affect weight", "Their sex": "is the same in identical twins"}, "Pages 490 and 511")
idea("medium", PV, "Which antibodies are in the plasma of a person of blood group **A**?", "Anti-B",
     "The body does not make antibodies against its **own** antigen.",
     {"Anti-A": "would clump the person's own red cells", "Both anti-A and anti-B": "are found in group O", "Neither": "is true of group AB"}, "Page 513")
idea("medium", PV, """A drop of a person's blood is mixed with two test sera.

| Serum | Result |
|---|---|
| Anti-A | Clumps |
| Anti-B | Clumps |

What is the person's blood group?""", "AB",
     "Clumping with both sera shows that **both antigens** are present.",
     {"O": "gives no clumping with either serum", "A": "clumps with anti-A only", "B": "clumps with anti-B only"}, "Page 513")
idea("medium", UV, "To which patients can **group B** blood safely be given in the ABO system?", "Those of groups B and AB",
     "Neither of them has **anti-B** antibodies.",
     {"Those of groups A and O": "have anti-B antibodies", "Those of groups B and O": "is wrong because group O has anti-B", "Those of all four groups": "is true of group O blood only"}, "Page 514")
idea("medium", UV, "Which test can best **prove** that a man is the father of a child?", "DNA test",
     "Half of the child's **DNA** comes from the father.",
     {"Blood group test": "can only rule a man out", "Fingerprint test": "does not show parentage", "Eyesight test": "does not show parentage"}, "Page 515")
idea("medium", MV, "Which is a cause of **inherited** variation?", "Mixing of genes at fertilisation",
     "**Crossing over** in meiosis and mutation are other causes.",
     {"Training in a gym": "causes acquired changes", "A poor diet": "causes changes that are not inherited", "Hours spent in the sun": "darken the skin, but this is not inherited"}, "Pages 511 and 445-446")
idea("medium", UV, "Which use of variation helps **farmers** to get better crops?", "Choosing the best plants for breeding",
     "Seeds are saved from plants that give a high **yield** or resist disease.",
     {"Giving all the plants the same amount of water": "does not use variation", "Planting only the smallest seeds": "would not improve the crop", "Mixing all the seeds together": "does not use variation"}, "Page 514; WAEC syllabus, Section C")
idea("medium", PV, "A dilute solution of **PTC** is given to a class. Some students find it bitter and others taste nothing. This difference is", "physiological and discontinuous",
     "It cannot be **seen**, and there are only two groups.",
     {"morphological and continuous": "is wrong because it cannot be seen and has no range", "physiological and continuous": "is wrong because there is no range between tasters and non-tasters", "morphological and discontinuous": "is wrong because it is not about form"}, "Pages 512-513")
idea("medium", PV, "A person whose red cells carry the **Rhesus** antigen is described as", "Rhesus positive",
     "Most Nigerians (over 90%) are Rhesus **positive**.",
     {"Rhesus negative": "means that the antigen is absent", "a universal donor": "is used of group O blood", "a carrier": "means someone who has one hidden recessive gene"}, "Pages 513-514")
idea("medium", MV, "Which list contains only the main **types of fingerprint**?", "Arch, loop, whorl",
     "A fourth type is the **compound** (double whorl).",
     {"Round, wrinkled, smooth": "describes seeds", "Arch, wave, square": "is wrong because wave and square are not types", "Loop, leaf, star": "is wrong because leaf and star are not types"}, "Page 512")

# ======================= HARD =======================
calc("hard", PV, "In a school of **800** students, the blood groups are: A 21%, B 23%, AB 4%, and the rest are O. How many students are **group O**?", "416",
     "Group O: $100 - 21 - 23 - 4 = 52\\%$. $0.52 \\times 800 = 416$.",
     {"384": (384, "gives the number who are not group O"), "32": (32, "gives the number of group AB"), "448": (800 * F(56, 100), "leaves out group AB in the total")}, 800 * F(52, 100))
idea("hard", UV, "A mother is group **O** and her baby is group **B**. Which man could **not** be the father?", "A group A man",
     "The baby got a B gene that the mother does not have, so the father must have **B or AB** blood.",
     {"A group B man": "could have given the B gene", "A group AB man": "could have given the B gene", "Any man at all": "is wrong because men of groups B and AB are possible"}, "Page 515")
idea("hard", UV, "Why is a couple advised to know their **genotypes** (such as AA, AS, SS) before marriage?", "Two AS parents may have a child with sickle-cell disease",
     "Each child of such parents has a **one in four** chance of being SS.",
     {"Two AA parents may have a child with sickle-cell disease": "is wrong because they have no S gene", "Two AS parents cannot have any children": "is not true", "Two AS parents always have only SS children": "is wrong because the chance is one in four"}, "Page 514; WAEC syllabus, Section D")
idea("hard", MV, "The leaves at the **bottom** of a tree are larger than those at the top. All have the same genes. What is the best explanation?", "Shade makes leaves grow broader",
     "Larger leaves catch more of the weak **light**. This variation is due to the environment.",
     {"Lower leaves have more chromosomes": "is wrong because all the body cells have the same number", "Upper leaves come from other parents": "is not possible", "Lower leaves are a different species": "is not possible"}, "Pages 511-512")
idea("hard", UV, "A mother is **Rhesus negative** and her second baby is Rhesus positive. Why may this baby be in danger when the first Rhesus-positive baby was not?", "She made antibodies when the first baby was born",
     "Some of the first baby's red cells entered her blood at **birth**. Her antibodies can cross to the second baby.",
     {"She has run out of red blood cells": "is not true", "The second baby always has a different father": "is not the reason", "Her blood group changed after the first birth": "is wrong because blood groups do not change"}, "WAEC and JAMB syllabuses")
idea("hard", MV, """Two sets of data were collected from the same class.

| Set 1 | 148, 151, 153, 156, 158, 160, 163, 167 cm |
|---|---|
| Set 2 | 21 can roll the tongue, 9 cannot |

Which charts suit them best?""", "Set 1 histogram, set 2 bar chart",
     "A **histogram** suits continuous values. Separate bars suit separate groups.",
     {"Set 1 bar chart, set 2 histogram": "is the wrong way round", "Both histograms": "is wrong because set 2 has separate groups", "Both line graphs against time": "is wrong because nothing was measured over time"}, "Pages 512-513")
idea("hard", UV, "Bananas are grown from suckers, so all the plants on a farm have the **same genes**. What is the danger?", "One disease could destroy the whole farm",
     "Without **variation**, no plant is likely to be resistant.",
     {"The plants will compete less for light": "is not a danger", "The fruits will be of many different sizes": "is wrong because they will be alike", "The plants will change into another crop": "is not possible"}, "Pages 446 and 511")

paper.write(sys.argv[1])
