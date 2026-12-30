r"""SS1 Diseases caused by micro-organisms questions (Modern Biology, Chapter 8, pages 171-173 and 179-187).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss1-diseases-caused-by-micro-organisms.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Micro-organisms and Health")
calc, idea = paper.calc, paper.idea

DM = "Diseases caused by micro-organisms"

# ======================= EASY =======================
idea("easy", DM, "A micro-organism that **causes disease** is called a", "pathogen",
     "**Pathogens** include some bacteria, viruses, fungi and protozoa.",
     {"vector": "carries the disease-causing organism from one host to another", "host": "is the organism that is infected", "saprophyte": "feeds on dead matter"}, "Page 164")
idea("easy", DM, "Which insect spreads **malaria**?", "Female *Anopheles* mosquito",
     "She needs **blood** for her eggs and passes on the parasite when she bites.",
     {"Male *Anopheles* mosquito": "feeds only on plant juices", "Tsetse fly": "spreads sleeping sickness", "Housefly": "carries germs to food"}, "Page 185")
idea("easy", DM, "Which organism causes **malaria**?", "*Plasmodium*",
     "It is a **protozoan** that lives in the liver and the red blood cells.",
     {"*Trypanosoma*": "causes sleeping sickness", "*Vibrio*": "causes cholera", "*Salmonella*": "causes typhoid and food poisoning"}, "Page 185")
idea("easy", DM, "How is **cholera** spread?", "By water and food carrying germs from faeces",
     "Boiling water and washing hands help to **prevent** it.",
     {"By the bite of a mosquito": "is how malaria is spread", "By the bite of a dog": "is how rabies is spread", "By sharing a comb": "may spread ringworm of the scalp"}, "Page 181")
idea("easy", DM, "**AIDS** is caused by a", "virus",
     "It is the human immunodeficiency virus (**HIV**).",
     {"bacterium": "causes diseases such as cholera", "fungus": "causes diseases such as ringworm", "protozoan": "causes diseases such as malaria"}, "Pages 182 and 187")
idea("easy", DM, "**Ringworm** and athlete's foot are caused by", "fungi",
     "They grow on the **skin** and spread by contact.",
     {"worms": "do not cause ringworm, in spite of its name", "viruses": "cause diseases such as measles", "bacteria": "cause diseases such as typhoid"}, "Pages 183 and 186")
idea("easy", DM, "Which disease spreads through the **air**, mainly when a sick person coughs?", "Tuberculosis",
     "The bacteria leave the lungs in tiny **droplets**.",
     {"Malaria": "is spread by mosquitoes", "Gonorrhoea": "is spread by sexual contact", "Rabies": "is spread by the bite of an infected animal"}, "Pages 181 and 184")
idea("easy", DM, "The bite of a mad **dog** may give a person", "rabies",
     "The **virus** is in the saliva of the infected animal.",
     {"typhoid": "is spread by food and water", "yellow fever": "is spread by *Aedes* mosquitoes", "tetanus": "is mostly caused by germs in soil that enter wounds"}, "Page 185")

# ======================= MEDIUM =======================
idea("medium", DM, "Why is a person with severe **cholera** given plenty of salt and sugar solution?", "To replace lost water and salts",
     "Watery diarrhoea causes **dehydration**, which can kill within a day.",
     {"To kill the bacteria at once": "is wrong because the solution does not kill them", "To stop the person from eating": "is not the aim", "To cool the body": "is not the aim"}, "Page 181")
idea("medium", DM, "The time between the **entry of germs** and the first signs of a disease is the", "incubation period",
     "The germs are **multiplying** during this time.",
     {"recovery period": "comes after the illness", "gestation period": "is the time a baby spends in the womb", "quarantine period": "is the time a person or animal is kept apart"}, "Page 181")
idea("medium", DM, "What is a **carrier** of a disease?", "A person with the germs but no signs of illness",
     "Carriers of **typhoid** can infect many people, especially if they handle food.",
     {"A person who carries the sick to hospital": "is not the meaning in biology", "A person who has been vaccinated": "is protected against the disease", "A person who is seriously ill": "is a patient who shows signs of the disease"}, "Page 179")
idea("medium", DM, "Which list contains only diseases caused by **bacteria**?", "Cholera, tuberculosis, tetanus",
     "Most **bacterial** diseases can be treated with antibiotics.",
     {"Measles, influenza, polio": "are caused by viruses", "Malaria, sleeping sickness, amoebic dysentery": "are caused by protozoa", "Typhoid, malaria, measles": "mixes a bacterium, a protozoan and a virus"}, "Pages 182-183")
idea("medium", DM, "Which is **not** a way of spreading HIV?", "Shaking hands",
     "HIV does not pass through **unbroken skin**.",
     {"Sharing unsterilised needles": "can carry infected blood", "Unprotected sex with an infected person": "is the most common way", "From an infected mother to her baby": "can happen before birth, at birth or through breast milk"}, "Pages 182 and 187")
idea("medium", DM, "**Sleeping sickness** is caused by a protozoan carried by the", "tsetse fly",
     "The protozoan is ***Trypanosoma***. It attacks the nervous system.",
     {"housefly": "carries germs on its body to food", "*Culex* mosquito": "can spread filariasis", "blackfly": "spreads river blindness"}, "Pages 183 and 186")
idea("medium", DM, "How does a **housefly** pass on dysentery?", "It carries germs from faeces to food on its body",
     "The germs do not develop inside the fly, so this is **mechanical** transmission.",
     {"It injects germs with its bite": "is wrong because the common housefly does not bite", "The germs must first develop in its salivary glands": "happens in mosquitoes and tsetse flies", "It breathes the germs into the air": "is not how flies spread germs"}, "Page 173")
idea("medium", DM, "Why does a person with malaria suffer from **anaemia**?", "The parasites destroy red blood cells",
     "The parasites multiply inside the cells and **burst** them. This also causes the fever.",
     {"The mosquito drinks most of the blood": "is wrong because it takes only a tiny amount", "The parasites eat the iron in food": "is wrong because they do not live in the gut", "The parasites block the lungs": "is not the cause of the anaemia"}, "Page 185")
idea("medium", DM, "**Tetanus** germs from soil grow well in deep wounds. Why?", "There is little oxygen there",
     "The bacterium *Clostridium tetani* is an **anaerobe**.",
     {"There is plenty of light there": "is wrong because it is dark in a deep wound", "It is very cold there": "is wrong because the wound is at body temperature", "There are no nutrients there": "is wrong because body tissue has nutrients"}, "Pages 171 and 183")
idea("medium", DM, "Which disease mainly affects young children and can cause **paralysis** of the legs?", "Poliomyelitis",
     "The virus attacks **nerve cells**. A vaccine prevents it.",
     {"Ringworm": "affects the skin", "Typhoid": "affects the intestine", "Whooping cough": "affects the air passages"}, "Page 185")
idea("medium", DM, "**Gonorrhoea** and syphilis are grouped together as diseases that spread mainly by", "sexual contact",
     "Both are caused by **bacteria** and can be treated if found early.",
     {"mosquito bites": "spread malaria and yellow fever", "drinking dirty water": "spreads cholera and typhoid", "breathing dusty air": "is not how they spread"}, "Page 184")

# ======================= HARD =======================
idea("hard", DM, "Why does a person with **AIDS** often die of other infections such as tuberculosis?", "HIV destroys white blood cells that defend the body",
     "The weakened **immune system** cannot fight germs that a healthy body would control.",
     {"HIV changes into the tuberculosis germ": "is wrong because one is a virus and the other a bacterium", "HIV makes the lungs grow faster": "is not what it does", "Tuberculosis germs are part of HIV": "is wrong because they are separate organisms"}, "Page 187")
idea("hard", DM, "In which order does the malaria parasite pass through a **person** after a mosquito bite?", "Blood, liver, red blood cells",
     "The bite puts the parasites into the blood. They multiply in the **liver** first and then enter red blood cells.",
     {"Red blood cells, liver, stomach": "is wrong because the liver stage comes before the red cells", "Stomach, blood, salivary glands": "mixes in stages that happen in the mosquito", "Liver, stomach, red blood cells": "is wrong because the parasites do not pass through the human stomach"}, "Pages 185-186")
idea("hard", DM, "Antibiotics cure typhoid but **not influenza**. Why?", "Influenza is caused by a virus",
     "Antibiotics attack parts of **bacterial** cells. Viruses have no cells of their own.",
     {"Influenza germs are too large": "is wrong because viruses are much smaller than bacteria", "Influenza is not infectious": "is wrong because it spreads easily", "Typhoid is a milder disease": "is wrong because typhoid is serious"}, "Pages 182 and 192")
idea("hard", DM, "Thirty people fell ill with the same stomach disease in one week. All of them drew water from **one well**, while people using a borehole stayed well. What is the most likely cause?", "Germs from faeces in the well water",
     "The disease is linked to the **water source**, so it is water-borne.",
     {"Mosquitoes breeding in the village": "would affect people using either source", "Germs in the air": "would affect people using either source", "Lack of vitamins in their food": "does not cause a sudden outbreak"}, "Pages 179-181")
idea("hard", DM, "Food in a **swollen, bloated tin** must never be eaten. What is the danger?", "*Clostridium* bacteria may have made a deadly toxin in it",
     "The gas shows that anaerobic bacteria are growing inside. The disease is **botulism**.",
     {"The metal has turned into food": "is not possible", "Viruses have multiplied in the food": "is wrong because viruses need living cells", "The food has lost its vitamin C": "is not dangerous in this way"}, "Pages 172 and 204")
idea("hard", DM, "Which row matches the disease with its **pathogen group** and its **way of spreading**?", "Yellow fever, virus, *Aedes* mosquito",
     "A **vaccine** protects travellers against yellow fever.",
     {"Typhoid, virus, housefly bite": "is wrong because the cause is a bacterium and houseflies do not bite", "Measles, bacterium, dirty water": "is wrong because it is a virus spread through the air", "Sleeping sickness, fungus, tsetse fly": "is wrong because the cause is a protozoan"}, "Pages 182-183")
idea("hard", DM, "Some germs harm the body even when only a **few** are present. How can this be?", "They produce powerful poisons called toxins",
     "The toxin of **tetanus**, for example, acts on the nerves and makes the muscles tighten.",
     {"They use up all the food in the body": "is wrong because a few germs use very little", "They block all the blood vessels": "is wrong because a few germs cannot do this", "They turn body cells into plants": "is not possible"}, "Pages 171-172 and 183")

paper.write(sys.argv[1])
