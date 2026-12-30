r"""SS3 Human reproduction, pregnancy and birth questions (Modern Biology, Chapter 22, pages 450-455 and Chapter 23, pages 487-491).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss3-human-reproduction-and-birth.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Reproduction")
calc, idea = paper.calc, paper.idea

HR, FP, BC = "Human reproductive system", "Fertilisation, pregnancy and birth", "Birth control"

# ======================= EASY =======================
idea("easy", HR, "Where are human **eggs** (ova) made?", "Ovary",
     "There are two **ovaries**, one on each side. They usually release one egg each month.",
     {"Uterus": "is where the baby develops", "Vagina": "is the birth canal", "Cervix": "is the neck of the womb"}, "Page 452")
idea("easy", FP, "In which part does **fertilisation** normally take place in humans?", "Oviduct",
     "The **oviduct** (Fallopian tube) carries the egg from the ovary to the uterus.",
     {"Ovary": "releases the egg", "Uterus": "is where the embryo is implanted", "Vagina": "receives the sperms"}, "Page 487")
idea("easy", FP, "About how long does human **pregnancy** last?", "Nine months",
     "This is about **38 weeks** from fertilisation.",
     {"Six months": "is too short; the baby would be born too early", "Twelve months": "is too long", "Three months": "is only the first part of pregnancy"}, "Page 488")
idea("easy", FP, "Which cord joins the unborn baby to the **placenta**?", "Umbilical cord",
     "Its blood vessels carry food and oxygen in, and **wastes** out.",
     {"Spinal cord": "is part of the nervous system", "Vocal cord": "makes sound", "Sperm duct": "carries sperms"}, "Page 489")
idea("easy", HR, "The monthly **loss of blood** and lining from the uterus is called", "menstruation",
     "It happens when the egg has not been **fertilised**.",
     {"ovulation": "is the release of an egg", "gestation": "is the time of pregnancy", "lactation": "is the making of milk"}, "Page 454")
idea("easy", HR, "What is the **scrotum**?", "The bag of skin that holds the testes",
     "It keeps the testes a little **cooler** than the rest of the body.",
     {"The tube that carries urine and semen": "is the urethra", "The gland that adds fluid to the sperms": "is the prostate gland", "The coiled tube that stores the sperms": "is the epididymis"}, "Page 450")
idea("easy", FP, "What is the best **first food** for a newborn baby?", "Breast milk",
     "It contains the right nutrients and **antibodies** against disease.",
     {"Pap": "should not be given in the first six months", "Glucose water": "has few nutrients and may carry germs", "Cow's milk": "is hard for a newborn to digest"}, "Page 490")
idea("easy", HR, "The age at which boys and girls become able to **reproduce** is", "puberty",
     "Sex hormones cause changes such as a **deeper voice** in boys and breasts in girls.",
     {"menopause": "is when a woman's periods stop", "infancy": "is the time of babyhood", "old age": "comes much later"}, "Pages 399-400 and 452")

# ======================= MEDIUM =======================
idea("medium", HR, "In a **28-day** menstrual cycle, on about which day is the egg released?", "Day 14",
     "Counting begins on the first day of **bleeding**.",
     {"Day 1": "is when bleeding starts", "Day 5": "is about when bleeding ends", "Day 28": "is the last day of the cycle"}, "Page 454")
idea("medium", FP, "What is **implantation**?", "The embryo sinking into the lining of the uterus",
     "It takes place about **a week** after fertilisation.",
     {"The sperm entering the egg": "is fertilisation", "The egg leaving the ovary": "is ovulation", "The baby passing through the birth canal": "is birth"}, "Page 488")
idea("medium", FP, "What is the function of the **amniotic fluid**?", "It cushions the baby against knocks",
     "It is held in a sac called the **amnion**. The breaking of this 'water' is a sign of birth.",
     {"It carries oxygen to the baby": "is done by blood from the placenta", "It feeds the baby with milk": "is wrong because milk is made after birth", "It digests the baby's waste": "is not its work"}, "Page 488")
idea("medium", FP, "Which substance should **not** cross the placenta if the baby is to stay healthy?", "Alcohol",
     "**Alcohol**, nicotine and some drugs and viruses can cross it and harm the baby.",
     {"Glucose": "is needed by the baby for energy", "Oxygen": "is needed by the baby for respiration", "Amino acids": "are needed by the baby for growth"}, "Page 489")
idea("medium", HR, "Which path do **sperms** take to leave the body?", "Testis, epididymis, sperm duct, urethra",
     "Glands along the way add fluid to form **semen**.",
     {"Testis, ureter, bladder, urethra": "is wrong because the ureter carries urine", "Epididymis, testis, urethra, sperm duct": "is wrong because sperms are made in the testis first", "Testis, sperm duct, epididymis, urethra": "is wrong because the epididymis comes before the sperm duct"}, "Pages 450-452")
idea("medium", HR, "Which part of a sperm supplies the **energy** for swimming?", "Middle piece",
     "It is packed with **mitochondria**.",
     {"Head": "carries the nucleus", "Tail": "moves the sperm but does not release the energy", "Acrosome": "holds enzymes for entering the egg"}, "Page 452")
idea("medium", HR, "Which hormone keeps the **lining of the uterus** thick during pregnancy?", "Progesterone",
     "It also stops new eggs from being **released**.",
     {"Testosterone": "is the male sex hormone", "Insulin": "controls blood sugar", "Oxytocin": "makes the uterus contract at birth"}, "Pages 455 and 488-490")
idea("medium", FP, "How are **identical** twins formed?", "One fertilised egg splits into two",
     "They have the same genes and are always of the **same sex**.",
     {"Two eggs are fertilised by two sperms": "gives fraternal twins", "One egg is fertilised by two sperms": "does not give normal twins", "Two eggs join before fertilisation": "is not how twins form"}, "Page 490")
idea("medium", FP, "What is the first stage of **birth**?", "The cervix widens",
     "The uterus begins to **contract** regularly. This is labour.",
     {"The placenta comes out": "is the last stage", "The baby begins to breathe": "follows the birth of the baby", "The cord is cut": "is done after the baby is born"}, "Page 490")
idea("medium", FP, "Why should a pregnant woman eat foods rich in **iron**?", "To make haemoglobin for herself and the baby",
     "Lack of **iron** leads to anaemia.",
     {"To make the bones of the baby harder": "is the use of calcium", "To stop the baby from growing too big": "is not the reason", "To give the baby vitamins": "is wrong because iron is a mineral"}, "Pages 306 and 488-489")
idea("medium", BC, "Which method prevents pregnancy by stopping the sperms from **entering the uterus**?", "Diaphragm",
     "It is a rubber cap placed over the **cervix**, often used with a cream that kills sperms.",
     {"Contraceptive pill": "stops the release of eggs", "Tubal ligation": "stops the egg from meeting the sperms in the oviduct", "Injection of hormones": "stops the release of eggs"}, "Page 378")

# ======================= HARD =======================
idea("hard", FP, "The blood of the mother and the baby **do not mix**. Why is this important?", "Their blood groups may be different",
     "The mother's high **blood pressure** could also harm the baby's thin vessels.",
     {"The baby's blood has no red cells": "is not true", "The mother's blood has no food in it": "is not true", "The baby does not need oxygen": "is not true"}, "Page 489")
idea("hard", HR, "A woman's last period **began on 1 March**. Her cycle is always 28 days. When is she most likely to become pregnant?", "About 12 to 16 March",
     "Ovulation is about day 14, and sperms can live for a few **days** in the oviduct.",
     {"About 1 to 5 March": "is the time of bleeding", "About 20 to 24 March": "is too late, because the egg has died", "About 25 to 28 March": "is just before the next period"}, "Pages 454 and 469")
idea("hard", HR, "Only **one** sperm fertilises the egg. Why does a man with very few sperms often have no children?", "Most sperms die before they reach the egg",
     "The journey is long, and many sperms are needed so that a few **arrive**.",
     {"Many sperms must enter the egg together": "is wrong because only one enters", "The egg needs sperms as food": "is not true", "Sperms can swim only in large groups": "is not true"}, "Pages 469 and 487")
idea("hard", FP, "A woman has **blocked oviducts** but healthy ovaries and uterus. How can doctors help her to have a baby?", "Join egg and sperm in a dish, then place the embryo in her uterus",
     "This is **in-vitro fertilisation** (IVF).",
     {"Place sperms directly in her ovary and close the uterus": "is wrong because the embryo must grow in the uterus", "Give her pills that stop ovulation": "would prevent pregnancy", "Remove her uterus and let the embryo grow in the ovary": "is not possible"}, "Pages 490-491")
idea("hard", FP, "Fraternal twins may be a **boy and a girl**, but identical twins cannot. Why?", "Identical twins come from one zygote with one set of sex chromosomes",
     "**Fraternal** twins come from two different sperms, one of which may carry X and the other Y.",
     {"Identical twins share the same bed in the womb": "is not the reason", "Fraternal twins come from one egg that splits late in pregnancy": "is wrong because they come from two eggs", "Identical twins have no sex chromosomes at all": "is not true"}, "Page 490")
idea("hard", HR, "Doctors give **oxytocin** to a mother whose labour is too slow. What does it do?", "Makes the uterus contract more strongly",
     "It is normally released by the **pituitary** gland at birth.",
     {"Makes the uterus relax completely": "would slow the birth further", "Makes the ovary release an egg": "is the work of LH", "Makes the cervix close tightly": "would prevent the birth"}, "Pages 397 and 490")
idea("hard", FP, "A baby is given only breast milk and gets **fewer infections** than one fed on formula. What is the best explanation?", "Breast milk contains the mother's antibodies",
     "It is also clean and at the right **temperature**.",
     {"Breast milk contains antibiotics made by a mould": "is not true", "Breast milk has no sugar for germs to feed on": "is wrong because it contains lactose", "Formula always contains live germs": "is wrong because it is safe if made with clean water"}, "Page 490")

paper.write(sys.argv[1])
