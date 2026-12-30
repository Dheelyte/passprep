r"""SS2 Animal and plant hormones questions (Modern Biology, Chapter 19, pages 394-402).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss2-animal-and-plant-hormones.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Regulation and Hormones")
calc, idea = paper.calc, paper.idea

AH, PH = "Animal hormones", "Plant hormones"

# ======================= EASY =======================
idea("easy", AH, "Which hormone **lowers** the level of sugar in the blood?", "Insulin",
     "It is made in the **pancreas**.",
     {"Glucagon": "raises the level of sugar", "Thyroxine": "controls the rate of respiration", "Oestrogen": "is a female sex hormone"}, "Pages 397-398")
idea("easy", AH, "How are hormones carried round the body?", "In the blood",
     "Endocrine glands have no **ducts**, so they release hormones straight into the blood.",
     {"In the nerves": "is how electrical messages travel", "In the windpipe": "is how air travels", "In the urine": "is how some used hormones leave the body"}, "Page 394")
idea("easy", AH, "Which gland is called the **master gland**?", "Pituitary",
     "Its hormones control many **other glands**.",
     {"Thyroid": "is in the neck and is itself controlled by the pituitary", "Adrenal": "lies above the kidney", "Pancreas": "lies near the stomach"}, "Page 395")
idea("easy", AH, "Which hormone prepares the body for **danger**?", "Adrenaline",
     "It makes the heart beat faster and gives the **muscles** more sugar.",
     {"Insulin": "lowers the blood sugar", "Progesterone": "keeps the lining of the uterus ready for pregnancy", "ADH": "controls water in the body"}, "Pages 398-399")
idea("easy", AH, "Which hormone makes a boy's **voice** become deep?", "Testosterone",
     "It is made in the **testes** from puberty.",
     {"Oestrogen": "brings about the changes in girls", "Prolactin": "causes milk to be made", "Glucagon": "raises the blood sugar"}, "Page 399")
idea("easy", PH, "Which plant hormone makes shoots **bend towards light**?", "Auxin",
     "It gathers on the **shaded** side, where the cells grow longer.",
     {"Ethene": "makes fruits ripen", "Abscisic acid": "slows growth and helps leaves to fall", "Insulin": "is an animal hormone"}, "Pages 400-401")
idea("easy", PH, "Which plant hormone is a **gas** that ripens fruits?", "Ethene",
     "One ripe fruit gives off **ethene** and makes others near it ripen.",
     {"Auxin": "is not a gas", "Gibberellin": "is not a gas", "Cytokinin": "is not a gas"}, "Page 401")
idea("easy", AH, "Lack of which **mineral** causes the thyroid gland to swell (goitre)?", "Iodine",
     "The thyroid needs **iodine** to make thyroxine. Iodised salt prevents goitre.",
     {"Iron": "is needed for haemoglobin", "Calcium": "is needed for bones and teeth", "Zinc": "is needed for some enzymes"}, "Page 397")

# ======================= MEDIUM =======================
idea("medium", AH, "Which row matches the **gland and its hormone**?", "Thyroid - thyroxine",
     "**Thyroxine** controls how fast the cells respire.",
     {"Pancreas - adrenaline": "is wrong because the pancreas makes insulin and glucagon", "Ovary - testosterone": "is wrong because the testis makes most testosterone", "Adrenal - insulin": "is wrong because the adrenal makes adrenaline"}, "Pages 396-399")
idea("medium", AH, "What causes **diabetes mellitus**?", "Too little insulin, or cells that do not respond to it",
     "Glucose stays in the **blood** and some is lost in the urine.",
     {"Too much insulin, so that no sugar is left in the blood": "would make the blood sugar too low", "Too little salt in the food": "is not a cause", "Germs passed on by drinking dirty water": "is wrong because diabetes is not an infection"}, "Page 398")
idea("medium", AH, "A child who makes too little **thyroxine** may become", "short and slow to learn",
     "This condition is called **cretinism**. Early treatment with thyroxine prevents it.",
     {"very tall with long bones": "is caused by too much growth hormone", "thin, restless and with bulging eyes": "is caused by too much thyroxine", "thirsty, with sugar in the urine": "is a sign of diabetes"}, "Page 397")
idea("medium", AH, "Which is a **difference** between hormonal and nervous control?", "Hormones act more slowly but for longer",
     "**Nerve** messages are fast, and their effect is short.",
     {"Hormones travel along nerve fibres": "is wrong because they travel in the blood", "Nerves release their messages into bile": "is not true", "Nerves act more slowly but for longer": "is the wrong way round"}, "Page 405")
idea("medium", AH, "Too much **growth hormone** in childhood leads to", "gigantism",
     "The long **bones** go on growing for too long.",
     {"dwarfism": "is caused by too little of it", "goitre": "is caused mostly by lack of iodine", "rickets": "is caused by lack of vitamin D or calcium"}, "Page 396")
idea("medium", AH, "Which pair of hormones have **opposite** effects?", "Insulin and glucagon",
     "One lowers the blood sugar and the other **raises** it.",
     {"Oestrogen and progesterone": "work together in the menstrual cycle", "ADH and oxytocin": "act on different organs", "Adrenaline and noradrenaline": "have similar effects"}, "Pages 387 and 397-398")
idea("medium", PH, "A farmer wants stem cuttings of hibiscus to **root quickly**. What should the cut ends be dipped in?", "Rooting powder that contains auxin",
     "**Auxin** helps new roots to form.",
     {"Ethene gas": "ripens fruits and helps leaves to fall", "Weedkiller at full strength": "would kill the cuttings", "Abscisic acid": "slows down growth"}, "Page 402")
idea("medium", PH, "Which plant hormone keeps buds and seeds **resting** and closes the stomata when water is short?", "Abscisic acid",
     "It mostly **slows down** growth.",
     {"Gibberellin": "makes stems grow and helps seeds to germinate", "Cytokinin": "makes cells divide", "Auxin": "makes shoot cells grow longer"}, "Page 401; WAEC syllabus, Section C")
idea("medium", PH, "Which hormone makes **dwarf** plants grow tall and helps seeds to germinate?", "Gibberellin",
     "It makes stem cells **longer** and wakes dormant seeds.",
     {"Abscisic acid": "keeps seeds dormant", "Ethene": "ripens fruits", "Thyroxine": "is an animal hormone"}, "Page 401")
idea("medium", PH, "**Seedless** fruits can be produced by spraying flowers with auxin. Why are there no seeds?", "The fruit forms without fertilisation",
     "This is called **parthenocarpy**.",
     {"The seeds are digested by the auxin": "is not true", "The fruit has no cells": "is not possible", "The seeds move into the stem": "is not possible"}, "Page 402")
idea("medium", PH, "How are plant hormones **different** from animal hormones?", "They are not made in special glands",
     "Growing parts such as **shoot tips**, young leaves and fruits make them.",
     {"They are needed in very large amounts": "is wrong because tiny amounts are enough", "They act within a second": "is wrong because plant responses are slow", "They travel in red blood cells": "is wrong because plants have no blood"}, "Page 400")

# ======================= HARD =======================
idea("hard", AH, "Why must **insulin** be injected and not swallowed?", "It would be digested as a protein",
     "Pepsin and trypsin would break it into **amino acids**.",
     {"It would make the stomach too acidic": "is not the reason", "It would turn into glucose in the mouth": "is not possible", "It would be too sweet to swallow": "is wrong because insulin is not a sugar"}, "Pages 292 and 398")
idea("hard", AH, "Just before a race, an athlete's **digestion slows down**. How does this help?", "More blood can go to the muscles",
     "**Adrenaline** narrows the vessels to the gut and widens those to the muscles.",
     {"The stomach can store more oxygen": "is wrong because the stomach does not store oxygen", "The food turns directly into muscle": "is not possible", "The liver can stop working": "is wrong because the liver releases more glucose"}, "Page 398")
idea("hard", AH, "A person who has had the **thyroid gland** removed is given tablets for life. What would happen without them?", "The person would become slow, cold and overweight",
     "Without **thyroxine**, respiration in the cells slows down.",
     {"The person would become thin, hot and restless": "is caused by too much thyroxine", "The person would grow very tall": "is wrong because this is due to growth hormone in childhood", "The person would pass sugar in the urine": "is a sign of diabetes"}, "Page 397")
idea("hard", PH, "The **weedkiller** 2,4-D is a man-made auxin. It kills the weeds in a maize farm but not the maize. Why?", "It affects broad-leaved plants far more than grasses",
     "The weeds are mostly **dicotyledons** and grow themselves to death. Maize is a monocotyledon.",
     {"It affects only plants that have no roots": "is wrong because the weeds have roots", "It affects plants only in the dark": "is not true", "It affects grasses far more than broad-leaved plants": "is the wrong way round"}, "Page 402")
idea("hard", PH, """Hibiscus cuttings were dipped in auxin solutions of different strengths.

| Auxin (mg per litre) | Roots per cutting |
|---|---|
| 0 | 3 |
| 10 | 12 |
| 100 | 26 |
| 1,000 | 1 |

What do the results show?""", "Auxin helps rooting, but too much stops it",
     "Rooting is best at **100** mg per litre and almost stops at 1,000.",
     {"The more auxin there is, the more roots will form": "is wrong because 1,000 gives the fewest roots", "Cuttings cannot form roots without auxin": "is wrong because 3 roots form with none", "Auxin has no effect on the number of roots": "is wrong because the numbers differ greatly"}, "Pages 400-401")
idea("hard", AH, "A patient eats a lot but **loses weight**, feels hot and has a fast heartbeat. Which gland is most likely overactive?", "Thyroid",
     "Too much **thyroxine** speeds up the use of food in the cells.",
     {"Ovary": "controls female features and the menstrual cycle", "Pancreas": "makes insulin and glucagon, which control blood sugar", "Pituitary, making too much ADH": "would cause little urine to be passed"}, "Pages 396-398")
idea("hard", PH, "A trader puts one ripe mango in a closed bag with **unripe** ones. After three days they are all ripe. In an open basket this takes longer. Why?", "The bag keeps in the ethene from the ripe fruit",
     "**Ethene** starts ripening and is lost quickly in moving air.",
     {"The bag keeps out all the oxygen": "would slow down ripening", "The ripe fruit passes sugar to the others": "is not possible through the skins", "The bag lets in more light": "is not what causes ripening"}, "Pages 401-402")

paper.write(sys.argv[1])
