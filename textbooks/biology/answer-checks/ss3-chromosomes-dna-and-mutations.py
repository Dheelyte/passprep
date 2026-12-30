r"""SS3 Chromosomes, DNA and mutations questions (Modern Biology, Chapter 25, pages 553-558 and 563).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss3-chromosomes-dna-and-mutations.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Genetics")
calc, idea = paper.calc, paper.idea

CD, MU = "Chromosomes and DNA", "Mutations"

# ======================= EASY =======================
idea("easy", CD, "Where are **chromosomes** found in a human cell?", "In the nucleus",
     "They can be seen as threads when the cell is **dividing**.",
     {"In the cell membrane": "controls what enters and leaves the cell", "In the vacuole": "stores fluid", "In the ribosomes": "are where proteins are made"}, "Page 553")
idea("easy", CD, "How many pairs of **autosomes** (chromosomes that are not sex chromosomes) does a human body cell have?", "22",
     "The **23rd** pair is the sex chromosomes.",
     {"23": "counts the sex chromosomes as well", "46": "is the total number of single chromosomes", "44": "is the number of single autosomes, not pairs"}, "Page 553")
idea("easy", CD, "What are genes **made of**?", "DNA",
     "A gene is a short length of a **DNA** molecule.",
     {"Starch": "is a food store in plants", "Cellulose": "makes up plant cell walls", "Fat": "is a food store"}, "Pages 549 and 554")
idea("easy", CD, "What is the **shape** of a DNA molecule?", "A double helix",
     "It looks like a **twisted ladder**.",
     {"A flat sheet": "is not its shape", "A hollow ball": "is not its shape", "A closed cube": "is not its shape"}, "Pages 554-555")
idea("easy", MU, "What is a **mutation**?", "A sudden change in a gene or chromosome",
     "It may be harmful, **harmless** or, rarely, useful.",
     {"A normal division of the cell": "is mitosis or meiosis", "The joining of two gametes": "is fertilisation", "A disease caught from another person": "is an infection"}, "Page 563")
idea("easy", MU, "Which of these can **cause** mutations?", "X-rays",
     "Radiation and some **chemicals** raise the rate of mutation.",
     {"Clean water": "does not cause mutations", "Vitamins in food": "do not cause mutations", "Sound sleep": "does not cause mutations"}, "Pages 151 and 563")
idea("easy", CD, "Two **chromatids** of a chromosome are held together at the", "centromere",
     "They separate when the cell **divides**.",
     {"nucleolus": "is a round body in the nucleus", "locus": "is the position of a gene", "cell wall": "is found round plant cells"}, "Page 554")
idea("easy", MU, "Which condition results from an **extra chromosome 21**?", "Down's syndrome",
     "The person has **47** chromosomes instead of 46.",
     {"Malaria": "is caused by a parasite", "Kwashiorkor": "is caused by lack of protein", "Tetanus": "is caused by a bacterium"}, "Page 563")

# ======================= MEDIUM =======================
idea("medium", CD, "In DNA, which base always pairs with **adenine**?", "Thymine",
     "**Guanine** pairs with cytosine.",
     {"Guanine": "pairs with cytosine", "Cytosine": "pairs with guanine", "Uracil": "is found in RNA, not in DNA"}, "Page 555")
idea("medium", CD, "One strand of DNA has the bases **A T G C C A**. What are the bases on the other strand?", "T A C G G T",
     "A pairs with **T**, and G pairs with **C**.",
     {"A T G C C A": "copies the first strand", "G C A T T G": "pairs A with G and C with T", "U A C G G U": "uses uracil, which is found in RNA"}, "Page 555")
idea("medium", CD, "What is the **main job** of a gene?", "It carries the instructions for making a protein",
     "The **order of the bases** gives the order of the amino acids.",
     {"It supplies the cell with energy": "is the work of the mitochondria", "It moves the chromosomes apart": "is the work of the spindle", "It digests worn-out parts of the cell": "is the work of lysosomes"}, "Pages 555-556")
calc("medium", CD, "**Three** bases code for one amino acid. How many bases code for a chain of **51** amino acids?", "153",
     "$51 \\times 3 = 153$ bases.",
     {"17": (F(51, 3), "divides by 3 instead of multiplying"), "54": (54, "adds 3"), "51": (51, "allows one base for each amino acid")}, 51 * 3)
idea("medium", CD, "What are **homologous** chromosomes?", "A pair with the same genes, one from each parent",
     "They may carry different **alleles** of these genes.",
     {"Two chromosomes from the same parent": "is wrong because one comes from each parent", "Two halves of one chromosome": "are chromatids", "Chromosomes of two different species": "is not the meaning"}, "Pages 544 and 553")
idea("medium", CD, "What is **replication** of DNA?", "The making of an exact copy",
     "The two strands separate, and each one is a **pattern** for a new strand. This happens before a cell divides.",
     {"The breaking down of DNA by enzymes": "is digestion", "The making of protein from amino acids": "is protein synthesis", "The movement of DNA out of the cell": "is not replication"}, "Pages 554-555")
idea("medium", CD, "Which process gives rise to **new combinations** of genes when gametes are formed?", "Crossing over in meiosis",
     "Matching chromosomes **exchange** pieces.",
     {"Copying in mitosis": "gives identical cells", "Growth of the zygote": "does not mix genes", "Division of the cytoplasm": "does not mix genes"}, "Page 557")
idea("medium", MU, "Which mutation can be **passed on** to the children?", "One in a sperm or egg cell",
     "Changes in other body cells **die** with the person.",
     {"One in a skin cell": "affects only that person", "One in a liver cell": "affects only that person", "One in a muscle cell": "affects only that person"}, "Page 563")
idea("medium", MU, "**Sickle-cell** haemoglobin differs from normal haemoglobin in", "one amino acid",
     "A change in a **single base** of the gene causes it.",
     {"the metal it contains": "is wrong because both contain iron", "the number of its chains": "is wrong because both have four chains", "all of its amino acids": "is wrong because only one kind is changed"}, "Pages 540-541")
idea("medium", CD, "How does a human **sperm** differ from a skin cell?", "It has half the number of chromosomes",
     "It has **23**. Fertilisation brings the number back to 46.",
     {"It has twice the number of chromosomes": "is the wrong way round", "It has no DNA": "is wrong because its nucleus is full of DNA", "It has two nuclei": "is wrong because it has one"}, "Pages 544 and 556")
idea("medium", MU, "Plants with **extra sets** of chromosomes (polyploids) often have", "larger fruits and seeds",
     "Modern bread **wheat** is an example. It has 42 chromosomes, while its wild ancestor had 14.",
     {"no leaves at all": "is not true", "no DNA in their cells": "is not possible", "smaller cells than normal": "is wrong because their cells are usually larger"}, "Page 566")

# ======================= HARD =======================
calc("hard", CD, "In a piece of DNA, **30%** of the bases are adenine. What percentage are **guanine**?", "20%",
     "Thymine is also 30%, so A + T = 60%. The other 40% is shared **equally** by G and C.",
     {"30%": (Q(30, "%"), "is the percentage of thymine"), "40%": (Q(40, "%"), "is guanine and cytosine together"), "70%": (Q(70, "%"), "takes 30 from 100")}, Q(F(100 - 2 * 30, 2), "%"))
idea("hard", MU, "During the formation of an egg, the two **X chromosomes** do not separate. What sex chromosomes may a child have if this egg (XX) is joined by a **Y** sperm?", "XXY",
     "Such a person is a male with **Klinefelter's** syndrome.",
     {"XY": "is a normal male", "XO": "comes from an egg with no X chromosome", "XXX": "would need an X sperm"}, "Page 563")
idea("hard", MU, "A change in **one base** of a gene sometimes has no effect on the protein. Why?", "Several base triplets can code for the same amino acid",
     "There are 64 triplets but only **20** amino acids.",
     {"Proteins do not depend on genes": "is not true", "The base always changes back": "is not true", "Only two bases are needed for each amino acid": "is wrong because three are needed"}, "Pages 555-556")
idea("hard", MU, "The risk of having a child with **Down's syndrome** rises with the age of the mother. What goes wrong?", "Chromosome 21 fails to separate when the egg forms",
     "The egg then has **two** copies, and the sperm adds a third.",
     {"The baby gets too little oxygen at birth": "is not the cause", "The sperm loses all its chromosomes": "is not the cause", "The mother's blood mixes with the baby's": "is not the cause"}, "Page 563")
idea("hard", CD, "Which row is **correct** for an organism whose body cells have 20 chromosomes?", "Gamete 10, zygote 20, body cell after mitosis 20",
     "**Meiosis** halves the number, and mitosis keeps it the same.",
     {"Gamete 20, zygote 40, body cell after mitosis 20": "is wrong because gametes have half the number", "Gamete 10, zygote 20, body cell after mitosis 10": "is wrong because mitosis does not halve the number", "Gamete 5, zygote 10, body cell after mitosis 20": "is wrong because half of 20 is 10"}, "Pages 544 and 556")
idea("hard", MU, "Workers who handle **radioactive** materials wear a badge that shows how much radiation they have received. Why does this matter even if they feel well?", "Damage to genes may show only years later",
     "It may lead to **cancer**, or to disorders in their children.",
     {"Radiation always causes pain at once": "is not true", "Radiation makes them lose weight in an hour": "is not true", "The badge stops the radiation": "is wrong because it only records it"}, "Pages 151 and 563")
calc("hard", CD, "A cell with **8** chromosomes divides by meiosis, and one of the new cells then divides by mitosis. How many chromosomes are in each cell at the end?", "4",
     "Meiosis: $8 \\div 2 = 4$. **Mitosis** does not change this number.",
     {"2": (2, "halves the number twice"), "8": (8, "forgets that meiosis halves the number"), "16": (16, "doubles the number")}, F(8, 2))

paper.write(sys.argv[1])
