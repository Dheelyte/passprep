r"""SS3 Heredity in agriculture and medicine, and biotechnology questions (Modern Biology, Chapter 25, pages 540-541, 552-553 and 566; JAMB syllabus, Section D).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss3-applications-of-genetics.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Genetics")
calc, idea = paper.calc, paper.idea

HA, HM, BT = "Heredity in agriculture", "Heredity in medicine", "Biotechnology"

# ======================= EASY =======================
idea("easy", HM, "Which genotype has **sickle-cell disease**?", "SS",
     "The red blood cells become **sickle-shaped** when oxygen is low.",
     {"AA": "is normal", "AS": "is a carrier and is usually healthy", "AO": "is a genotype for blood group A, not for haemoglobin"}, "Pages 541 and 552")
idea("easy", HM, "**Albinism** is caused by lack of which pigment?", "Melanin",
     "The person must protect the skin and eyes from strong **sunlight**.",
     {"Haemoglobin": "is the red pigment in blood", "Chlorophyll": "is found in green plants", "Bilirubin": "is a yellow pigment in bile"}, "Page 552")
idea("easy", HA, "Choosing the **best** plants or animals as parents for the next generation is called", "selective breeding",
     "It is also called **artificial selection**.",
     {"natural selection": "is done by nature, not by people", "crop rotation": "is planting different crops in turn", "vegetative propagation": "is growing plants without seeds"}, "Page 566")
idea("easy", HA, "The mating of **closely related** animals is called", "inbreeding",
     "It keeps good features in a herd, but **harmful** recessive genes may also show up.",
     {"outbreeding": "is the mating of unrelated animals", "migration": "is a journey to another area", "grafting": "is joining parts of two plants"}, "Page 566; JAMB syllabus, Section D")
idea("easy", BT, "What is **biotechnology**?", "The use of living things to make useful products",
     "Making **bread, yoghurt** and insulin are examples.",
     {"The study of rocks with machines": "is not about living things", "The repair of computers in hospitals": "is not biotechnology", "The hunting of wild animals for food": "is not biotechnology"}, "JAMB syllabus, Section D")
idea("easy", BT, "Which product of biotechnology is used as a **fuel**?", "Biogas",
     "**Bacteria** make it from dung and plant waste. It is mostly methane.",
     {"Yoghurt": "is a food made from milk", "Insulin": "is used to treat diabetes", "Penicillin": "is an antibiotic"}, "JAMB syllabus, Section D")
idea("easy", HM, "Why should a couple do a **genotype test** before marriage?", "To know the risk of having an SS child",
     "Two **AS** people can have children with sickle-cell disease.",
     {"To choose the sex of their children": "is not what the test shows", "To find out whether they have malaria": "needs a different blood test", "To know how tall their children will be": "is not what the test shows"}, "Page 541")
idea("easy", HA, "What do farmers mean by a **hybrid**?", "The offspring of two different varieties",
     "**Hybrid maize** often gives a high yield.",
     {"A plant without any roots": "is not the meaning", "A seed that has been boiled": "is not the meaning", "A crop grown without manure": "is not the meaning"}, "Page 566; JAMB syllabus, Section D")

# ======================= MEDIUM =======================
calc("medium", HM, "Both parents are **AS**. What is the chance that their next child will be **SS**?", "25%",
     "AS × AS gives AA, AS, AS and **SS**: one in four.",
     {"50%": (Q(50, "%"), "is the chance of an AS child"), "75%": (Q(75, "%"), "is the chance of a child who is not SS"), "100%": (Q(100, "%"), "would need both parents to be SS")}, Q(100 * share(cross("AS", "AS"), lambda g: g == "SS"), "%"))
idea("medium", HM, "Which marriage can **never** produce a child with sickle-cell disease?", "AA × SS",
     "All their children are **AS**, because each gets an A from the AA parent.",
     {"AS × AS": "gives a one in four chance of SS", "AS × SS": "gives a one in two chance of SS", "SS × SS": "gives only SS children"}, "Page 541")
idea("medium", HA, "What is the main **advantage** of outbreeding (cross-breeding)?", "The offspring are often stronger than either parent",
     "This is called **hybrid vigour**.",
     {"The offspring are all exactly like the parents": "is wrong because they vary", "Harmful recessive genes show up more often": "is a danger of inbreeding", "No parents are needed": "is not possible"}, "Page 566; JAMB syllabus, Section D")
idea("medium", HA, "What is a **danger** of repeated inbreeding?", "Harmful recessive features appear more often",
     "Related parents are more likely to carry the **same** recessive allele.",
     {"The offspring become a new species at once": "is not true", "The number of chromosomes doubles": "is not true", "The offspring show too much variation": "is wrong because they show less"}, "Page 566; JAMB syllabus, Section D")
idea("medium", BT, "Human **insulin** for diabetics is now made by", "bacteria that carry the human insulin gene",
     "This is an example of **genetic engineering**, using recombinant DNA.",
     {"yeast that feeds on the blood of patients": "is not true", "plants that grow in very salty soil": "is not the method", "boiling the leaves of a medicinal plant": "is not the method"}, "JAMB syllabus, Section D")
idea("medium", BT, "What is a **genetically modified** organism (GMO)?", "One whose DNA has been changed by scientists",
     "A gene from **another species** may be added, for example for resistance to insects.",
     {"One that has grown very old": "is not the meaning", "One that is fed on chemicals": "is not the meaning", "One that has lost all its genes": "is not possible"}, "JAMB syllabus, Section D")
idea("medium", BT, "**DNA fingerprinting** is used in", "finding out who was at the scene of a crime",
     "A little blood, **hair** or saliva is enough. It is also used to settle who a child's father is.",
     {"measuring the pressure of the blood": "is done with a different instrument", "counting the red blood cells": "is done with a microscope", "testing the soil for minerals": "is a chemical test"}, "Pages 514-515; JAMB syllabus, Section D")
idea("medium", HA, "A farmer has one cow that gives **much milk** and another that **resists disease**. How can both features be brought together?", "Cross the two lines and select the best calves",
     "The chosen calves are then bred for **several** generations.",
     {"Feed both cows on the same grass": "does not change their genes", "Keep the two cows in one shed": "does not change their genes", "Give the milk of one to the other": "does not pass on genes"}, "Page 566; WAEC syllabus, Section D")
idea("medium", HM, "A woman is **Rh-negative** and her husband is **Rh-positive**. Why should the doctor know this before their baby is born?", "She may make antibodies that harm a later baby",
     "An injection of anti-D given to her around the birth can **prevent** this.",
     {"She cannot have any children with him": "is not true", "Her blood group may change during birth": "is wrong because blood groups do not change", "The baby will be born with no red blood cells": "is not possible"}, "JAMB and WAEC syllabuses, Section D")
idea("medium", BT, "Which product is made with the help of **bacteria**?", "Yoghurt",
     "The bacteria change the sugar in milk to **lactic acid**.",
     {"Palm oil": "is pressed from the fruit", "Table salt": "is got from sea water or rock", "Groundnut paste": "is made by grinding"}, "Page 180; JAMB syllabus, Section D")
idea("medium", HA, "Which list contains features that a **crop breeder** would select?", "High yield, early ripening, disease resistance",
     "These help to give more food in a **shorter** time.",
     {"Low yield, late ripening, weak stems": "are not wanted", "Many thorns, bitter taste, few seeds": "are not wanted", "Slow growth, small fruits, short storage life": "are not wanted"}, "Page 566; WAEC syllabus, Section C")

# ======================= HARD =======================
calc("hard", HM, "A woman of genotype **AS** marries a man who is **SS**. They have 4 children. On average, how many would be expected to be **SS**?", "2",
     "AS × SS gives half AS and half **SS**: $\\dfrac{1}{2} \\times 4 = 2$. The actual number may differ, by chance.",
     {"1": (1, "uses the result for AS × AS"), "4": (4, "takes all the children as SS"), "3": (3, "uses three-quarters")}, 4 * share(cross("AS", "SS"), lambda g: g == "SS"))
idea("hard", HM, "Parents of **normal** skin colour have an albino child. A neighbour says that the mother must have broken a taboo. What is the correct explanation?", "Both parents carry the recessive allele",
     "Each child of such parents has a **one in four** chance of being an albino.",
     {"Only the mother carries the allele": "is wrong because the child needs one from each parent", "The child lay in the sun too long": "is wrong because albinism is present from birth", "The child caught it from another albino": "is wrong because it is not an infection"}, "Page 552")
idea("hard", BT, "In which order is a gene moved from a human cell into a **bacterium**?", "Cut out the gene, join it to bacterial DNA, put it in the cell, grow the cells",
     "**Enzymes** are used to cut and to join the DNA.",
     {"Grow the cells, cut out the gene, put it in the cell, join it to bacterial DNA": "is wrong because the gene must be cut and joined first", "Join the gene to bacterial DNA, cut out the gene, grow the cells, put it in the cell": "is wrong because cutting comes first", "Put the gene in the cell, grow the cells, join it to bacterial DNA, cut out the gene": "is nearly the reverse order"}, "JAMB syllabus, Section D")
idea("hard", BT, "Some people fear **GM crops** with a gene for resistance to weedkillers. Which concern is based on sound biology?", "The gene may spread to wild plants by pollen",
     "The weeds would then become hard to **control**.",
     {"Eating the crop will change a person's genes": "is wrong because DNA in food is digested", "Only GM crops contain genes": "is wrong because all living things contain genes", "The crop will turn into an animal": "is not possible"}, "JAMB syllabus, Section D")
idea("hard", HA, "**Hybrid maize** seed gives a high yield, but farmers are advised not to save its grains for planting. Why?", "The next generation will vary, and many plants will yield less",
     "The hybrids are **heterozygous**, so their good combination of genes breaks up.",
     {"The saved grains have no embryo and cannot germinate": "is wrong because they can germinate", "The saved grains lose all their genes in storage": "is not true", "The next generation will all be exactly like the hybrid": "is wrong because they vary"}, "Pages 547 and 566")
idea("hard", HM, "**Gene therapy** in lung cells has helped a patient with an inherited lung disease. Can the patient's future children still inherit the disease?", "Yes, because the sex cells were not changed",
     "Only changes in **sperms or eggs** are passed on.",
     {"No, because all the patient's cells were changed": "is wrong because only lung cells were treated", "No, because genes in the lungs move to the sex cells": "is not possible", "Yes, because the disease is an infection": "is wrong because it is inherited"}, "JAMB syllabus, Section D; page 563")
idea("hard", HA, """A breeder crossed two cassava varieties.

| Variety | Yield (t per hectare) | Resistance to mosaic disease |
|---|---|---|
| P | 25 | None |
| Q | 9 | High |

The offspring vary. Once the **best** plant is found, how should it be multiplied to keep all its good features?""", "From stem cuttings",
     "Cuttings have exactly the **same genes** as the parent plant.",
     {"From its seeds": "is wrong because the seedlings would vary again", "By crossing it again with P": "would mix its genes again", "By crossing it again with Q": "would mix its genes again"}, "Page 566; Chapter 11")

paper.write(sys.argv[1])
