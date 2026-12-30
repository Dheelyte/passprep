r"""SS1 Control of micro-organisms, public health and drug abuse questions (Modern Biology, Chapter 9, pages 191-208).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss1-disease-control-and-public-health.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Micro-organisms and Health")
calc, idea = paper.calc, paper.idea

CM, PH, DA = "Control of micro-organisms and vectors", "Public health and sanitation", "Drug abuse"

# ======================= EASY =======================
idea("easy", CM, "Which is the simplest way to kill germs in **drinking water** at home?", "Boiling it",
     "**Heat** kills nearly all harmful microbes. The water should then be kept in a clean, covered container.",
     {"Leaving it in an open bucket": "lets more germs in", "Adding sugar to it": "does not kill germs", "Cooling it with ice": "does not kill germs"}, "Page 201")
idea("easy", CM, "How does sleeping under a **treated net** prevent malaria?", "It keeps mosquitoes from biting",
     "The **insecticide** on the net also kills mosquitoes that touch it.",
     {"It kills the parasites in the blood": "is done by drugs", "It keeps the body warm": "does not prevent malaria", "It cleans the air in the room": "does not prevent malaria"}, "Page 194")
idea("easy", CM, "Which is a **chemical** used to clean a cut and kill germs on it?", "Antiseptic",
     "An **antiseptic** is mild enough to be used on the skin.",
     {"Antibody": "is made by the body's own defence cells", "Fertiliser": "feeds plants", "Herbicide": "kills weeds"}, "Pages 190-191 and 196")
idea("easy", PH, "Why should people **wash their hands** after using the toilet?", "To remove germs from faeces",
     "This breaks the path of diseases such as **cholera and typhoid**.",
     {"To make the skin softer": "is not the health reason", "To stop sweating": "is wrong because washing does not stop sweat", "To get vitamins": "is wrong because soap has none for the body"}, "Pages 196 and 204")
idea("easy", PH, "What should be done with household **refuse** before it is collected?", "Put it in a covered bin",
     "A **cover** keeps out flies and rats.",
     {"Throw it in the gutter": "blocks drains and helps mosquitoes to breed", "Spread it in the yard": "attracts flies and rats", "Pour it into a stream": "pollutes the water"}, "Page 197")
idea("easy", PH, "Which **international organisation** works to improve health in all countries?", "World Health Organization (WHO)",
     "**WHO** has its headquarters in Geneva. It led the campaign that wiped out smallpox.",
     {"World Trade Organization (WTO)": "deals with trade", "Universal Postal Union (UPU)": "deals with mail", "International Labour Organization (ILO)": "deals mainly with work and workers"}, "Page 206")
idea("easy", DA, "**Drug abuse** means", "using a drug wrongly or without medical advice",
     "It includes taking too much, or taking a drug for the **wrong reason**.",
     {"taking a drug as the doctor directs": "is the correct use", "buying a drug from a chemist": "is not abuse if the drug is used correctly", "refusing to take any drug": "is not drug abuse"}, "JAMB syllabus, Section C")
idea("easy", DA, "Which harmful substance is found in **cigarettes**?", "Nicotine",
     "**Nicotine** makes smoking hard to stop. Tobacco smoke also contains tar, which can cause cancer.",
     {"Haemoglobin": "is found in red blood cells", "Glucose": "is a food substance", "Insulin": "is a hormone"}, "Page 195; JAMB syllabus, Section C")

# ======================= MEDIUM =======================
idea("medium", CM, "How does pouring a little **oil** on stagnant water kill mosquito larvae?", "It stops them from getting air at the surface",
     "The larvae hang from the surface and **breathe** through tubes.",
     {"It makes the water too hot": "is wrong because oil does not heat the water", "It feeds them until they burst": "is wrong because they do not feed on oil", "It turns them into adults": "is the opposite of the aim"}, "Page 193")
idea("medium", CM, "Which is the best **long-term** way to reduce mosquitoes round a house?", "Remove all places where water can collect",
     "Mosquitoes lay eggs in **still water** in tins, tyres, gutters and pools.",
     {"Close the windows at noon": "is wrong because most of them bite between dusk and dawn", "Plant more flowers": "does not reduce breeding places", "Take malaria drugs every day, whether sick or well": "treats the person but not the mosquitoes"}, "Page 193")
idea("medium", CM, "How does a **vaccine** protect the body?", "It makes the body produce antibodies",
     "The vaccine contains **weakened or dead** germs, or a harmless form of their toxin.",
     {"It kills all germs in the air": "is wrong because it acts inside the body", "It feeds the white blood cells": "is not how it works", "It cures a disease after it starts": "is usually done by drugs, not by vaccines"}, "Page 195")
idea("medium", CM, "Hospital instruments are heated by **steam under pressure** in an autoclave. Why is pressure used?", "The steam becomes hotter than 100 °C",
     "At about 121 °C even **bacterial spores** are killed.",
     {"The pressure crushes the germs to death": "is wrong because heat, not pressure, kills them", "The steam becomes colder": "is wrong because it gets hotter", "The instruments become sharper": "is not the purpose"}, "Pages 166 and 189-191")
idea("medium", PH, "Why should a **pit latrine** be sited far from a well?", "Germs may seep through the soil into the water",
     "The well should also be on **higher ground** than the latrine.",
     {"The latrine may dry up the well": "is wrong because it does not use the water", "The well may flood the latrine with air": "makes no sense", "The soil between them may turn to clay": "is not a risk"}, "Pages 198 and 201")
idea("medium", PH, "What is **chlorine** added to town water for?", "To kill germs",
     "This is done after the water has **settled and been filtered**.",
     {"To make dirt settle": "is done with alum", "To prevent goitre": "is done with iodine", "To give it a sweet taste": "is wrong because chlorine does not sweeten water"}, "Pages 202-203")
idea("medium", PH, "In water treatment, what is the purpose of **alum**?", "To make fine particles clump and settle",
     "This is **coagulation**. The clear water then passes to a sand filter.",
     {"To kill all bacteria": "is done with chlorine", "To add fluoride for strong teeth": "is done with a fluoride compound", "To pump the water uphill": "is done by machines"}, "Page 203")
idea("medium", PH, "What happens to sewage in a **septic tank**?", "Bacteria break it down without oxygen",
     "The solid part sinks as **sludge**, and the liquid flows out to a soak-away pit.",
     {"It is burnt to ash": "is what happens to refuse in an incinerator", "It is dried by sunlight": "is wrong because the tank is closed and underground", "Green plants absorb it": "is wrong because there are no plants in the tank"}, "Page 200")
idea("medium", PH, "Which method of refuse disposal uses **alternate layers** of refuse and soil in a low-lying area?", "Sanitary landfill",
     "Covering the refuse with **soil** keeps away flies and rats. The land can be used later.",
     {"Incineration": "is burning at a high temperature", "Open dumping": "leaves the refuse uncovered", "Composting": "turns plant and food waste into manure"}, "Pages 197-198")
idea("medium", DA, "A person who **cannot stop** taking a drug and becomes ill without it is said to be", "addicted",
     "The body and mind have come to **depend** on the drug.",
     {"immune": "means protected against a disease", "vaccinated": "means given a vaccine", "anaemic": "means short of red blood cells or haemoglobin"}, "Page 195; JAMB syllabus, Section C")
idea("medium", DA, "Heavy **alcohol** drinking over many years mostly damages which organ?", "Liver",
     "The **liver** breaks down alcohol, and too much of it scars the liver.",
     {"Ear": "is not the organ most damaged", "Skin": "is not the organ most damaged", "Spleen": "is not the organ most damaged"}, "Page 195; JAMB syllabus, Section C")

# ======================= HARD =======================
idea("hard", CM, "A patient stops taking an **antibiotic** as soon as they feel better, before the full dose is finished. What is the danger?", "The toughest bacteria survive and multiply",
     "This is how **drug-resistant** bacteria spread. Always finish the dose.",
     {"The antibiotic turns into a poison": "is wrong because it does not", "The body stops making new red blood cells for ever": "is not caused by this", "The bacteria change into viruses": "is not possible"}, "Page 192; JAMB syllabus, Section C")
idea("hard", CM, "Which life-cycle fact explains why **emptying water pots every five days** controls *Aedes* mosquitoes?", "The young stages need about a week in water",
     "The larvae and pupae are thrown out **before** they become adults.",
     {"The adults live only in water": "is wrong because adults fly", "The eggs hatch only in the dark": "is not the reason", "The pupae feed on clean water": "is wrong because pupae do not feed"}, "Page 193")
idea("hard", CM, "Which row correctly matches a **method** with the way it stops microbes in food?", "Drying - takes away water they need",
     "Without water, the **enzymes** of microbes cannot work.",
     {"Salting - gives them extra food": "is wrong because salt draws water out of them", "Refrigerating - kills every germ": "is wrong because it only slows them down", "Pickling - makes the food alkaline": "is wrong because vinegar is acidic"}, "Page 192")
idea("hard", PH, "Three samples of river water were put on sterile agar: **A** untreated, **B** filtered through sand, **C** filtered and boiled. What is the expected order of colonies, from most to fewest?", "A, B, C",
     "Filtering removes some germs, and **boiling** kills nearly all that are left.",
     {"C, B, A": "is the reverse order", "B, A, C": "is wrong because filtering reduces germs", "A, C, B": "is wrong because boiled water has the fewest germs"}, "Page 202")
idea("hard", PH, "Why do health workers keep **records** of births, deaths and diseases?", "To see where help is needed and if control is working",
     "The figures show **which groups** and which places are most affected.",
     {"To know which people to punish": "is not the purpose", "To replace the need for vaccines": "is wrong because vaccines are still needed", "To prevent people from travelling at all": "is not the purpose"}, "Page 206")
idea("hard", DA, "Drivers are warned not to drink **alcohol**. Which effect makes it so dangerous?", "It slows down the nervous system",
     "The driver **reacts late** and judges distance badly.",
     {"It makes the eyes see farther": "is wrong because vision gets worse", "It speeds up reflexes": "is wrong because reflexes become slower", "It makes the muscles stronger": "is wrong because it does not"}, "JAMB syllabus, Section C")
idea("hard", DA, "Why is it dangerous to share **needles** when injecting drugs?", "Infected blood can pass HIV and hepatitis B",
     "A tiny amount of **blood** left in the needle is enough to infect the next person.",
     {"The needles make the drug weaker": "is not the main danger", "The needles cause vitamin deficiency": "is wrong because they do not", "The needles spread malaria through sweat": "is wrong because malaria is not spread by sweat"}, "Page 182; JAMB syllabus, Section C")

paper.write(sys.argv[1])
