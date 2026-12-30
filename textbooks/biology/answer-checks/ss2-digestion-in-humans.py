r"""SS2 Digestion in humans questions (Modern Biology, Chapter 13, pages 290-299).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss2-digestion-in-humans.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Nutrition")
calc, idea = paper.calc, paper.idea

AC = "Digestion and alimentary canals"

# ======================= EASY =======================
idea("easy", AC, "Where does the digestion of **starch** begin in humans?", "Mouth",
     "**Saliva** contains the enzyme ptyalin (salivary amylase).",
     {"Stomach": "is where the digestion of protein begins", "Large intestine": "is where water is absorbed", "Oesophagus": "only passes food to the stomach"}, "Page 292")
idea("easy", AC, "Which **acid** is found in the stomach?", "Hydrochloric acid",
     "It kills many bacteria and gives **pepsin** the acidic conditions it needs.",
     {"Tetraoxosulphate (VI) acid": "is a strong laboratory acid, not found in the body", "Citric acid": "is found in oranges", "Lactic acid": "is made in muscles and sour milk"}, "Page 292")
idea("easy", AC, "Which tube carries food from the mouth to the **stomach**?", "Oesophagus",
     "It is also called the **gullet**.",
     {"Trachea": "carries air to the lungs", "Ileum": "is part of the small intestine", "Ureter": "carries urine from the kidney"}, "Page 293")
idea("easy", AC, "In which part of the gut is most **digested food absorbed**?", "Small intestine",
     "Its wall has millions of tiny **villi**.",
     {"Mouth": "is mainly for chewing", "Oesophagus": "only carries food", "Rectum": "stores faeces"}, "Page 294")
idea("easy", AC, "The **wave-like movement** of muscles that pushes food along the gut is called", "peristalsis",
     "Muscles behind the food **contract** while those in front relax.",
     {"digestion": "is the breaking down of food", "absorption": "is the passing of digested food into the blood", "egestion": "is the removal of undigested food"}, "Page 292")
idea("easy", AC, "Where is **bile** made?", "Liver",
     "**Bile** is made in the liver and stored in the gall bladder.",
     {"Gall bladder": "only stores it", "Pancreas": "makes pancreatic juice", "Stomach": "makes gastric juice"}, "Page 292")
idea("easy", AC, "What is mainly absorbed in the **large intestine**?", "Water",
     "The waste becomes **semi-solid** as water is taken back into the blood.",
     {"Amino acids": "are absorbed in the small intestine", "Glucose": "is absorbed in the small intestine", "Fatty acids": "are absorbed in the small intestine"}, "Page 294")
idea("easy", AC, "Which flap stops food from entering the **windpipe** during swallowing?", "Epiglottis",
     "The **epiglottis** covers the opening of the windpipe.",
     {"Tongue": "pushes the food to the back of the mouth", "Diaphragm": "is a sheet of muscle below the lungs", "Sphincter": "is a ring of muscle, for example at the end of the stomach"}, "Page 292")

# ======================= MEDIUM =======================
idea("medium", AC, "Which enzyme digests **proteins in the stomach**?", "Pepsin",
     "It breaks proteins into **polypeptides**.",
     {"Ptyalin": "acts on starch in the mouth", "Lipase": "acts on fats", "Maltase": "acts on maltose in the small intestine"}, "Pages 292-294")
idea("medium", AC, "Which three enzymes are in **pancreatic juice**?", "Amylase, trypsin, lipase",
     "They act on **starch, protein and fat** in that order.",
     {"Pepsin, rennin, ptyalin": "is wrong because these are made in the stomach and salivary glands", "Maltase, sucrase, lactase": "is wrong because these are made by the small intestine", "Bile, mucus, acid": "is wrong because these are not enzymes"}, "Pages 293-294")
idea("medium", AC, "How does **bile** help in the digestion of fat?", "It breaks large drops into tiny droplets",
     "This is **emulsification**. The droplets give lipase a larger surface to work on.",
     {"It changes fat to glucose": "is not possible", "It is an enzyme that digests fat": "is wrong because bile contains no enzymes", "It makes the food acidic": "is wrong because bile is alkaline"}, "Page 293")
idea("medium", AC, "Into which vessels do most digested **fats** pass from the villi?", "Lacteals",
     "**Lacteals** are part of the lymphatic system. They empty into the blood near the heart.",
     {"Arteries": "bring blood to the villi", "Capillaries": "take up glucose and amino acids", "Bile ducts": "carry bile to the duodenum"}, "Page 294")
idea("medium", AC, "Which vein carries digested food from the small intestine **to the liver**?", "Hepatic portal vein",
     "The **liver** then controls how much of each food goes to the rest of the body.",
     {"Hepatic vein": "takes blood from the liver to the heart", "Renal vein": "takes blood from the kidney", "Pulmonary vein": "takes blood from the lungs to the heart"}, "Page 294")
idea("medium", AC, "Food tastes sweet after a piece of **boiled yam** is chewed for a long time. Why?", "Its starch is changed to maltose",
     "**Ptyalin** in saliva acts on cooked starch.",
     {"Its protein is changed to amino acids": "is wrong because protein is not digested in the mouth", "Its cellulose is changed to glucose": "is wrong because humans cannot digest cellulose", "Saliva contains cane sugar": "is wrong because it does not"}, "Page 292")
idea("medium", AC, "Why is **roughage** (dietary fibre) needed even though it is not digested?", "It gives the gut muscles something to push",
     "It helps to prevent **constipation**.",
     {"It supplies most of our energy": "is wrong because we cannot digest it", "It kills the enzymes in the gut": "is wrong because it does not affect them", "It is changed to protein": "is not possible"}, "Page 294")
idea("medium", AC, "What happens to **excess glucose** that is absorbed after a meal?", "It is stored as glycogen in the liver and muscles",
     "**Insulin** controls this change.",
     {"It is stored as starch in the blood": "is wrong because animals do not store starch", "It is passed out in the faeces": "is wrong because it has already been absorbed", "It is changed to urea": "is wrong because urea comes from amino acids"}, "Pages 294-295")
idea("medium", AC, "Which of the following is **mechanical** digestion?", "Chewing yam with the teeth",
     "The food is broken into **smaller pieces**, but it is still the same substance.",
     {"Changing starch to maltose": "is chemical digestion", "Changing fat to fatty acids": "is chemical digestion", "Changing protein to peptides": "is chemical digestion"}, "Page 290")
idea("medium", AC, "Which list shows the parts of the gut in the **right order**?", "Mouth, oesophagus, stomach, duodenum, ileum, colon",
     "The **duodenum** is the first part of the small intestine.",
     {"Mouth, stomach, oesophagus, ileum, duodenum, colon": "is wrong because the oesophagus comes before the stomach", "Mouth, oesophagus, duodenum, stomach, colon, ileum": "is wrong because the stomach comes before the duodenum", "Mouth, oesophagus, stomach, colon, ileum, duodenum": "is wrong because the colon comes after the ileum"}, "Pages 292-293")
idea("medium", AC, "Sucrose is broken down by **sucrase** into", "glucose and fructose",
     "**Sucrose** is cane sugar. Each molecule gives two simple sugars.",
     {"glucose and galactose": "are formed from lactose", "two glucose molecules": "are formed from maltose", "fatty acids and glycerol": "are formed from fats"}, "Pages 293-294")

# ======================= HARD =======================
idea("hard", AC, """Four tubes with egg white were kept at 37 °C for an hour.

| Tube | Added |
|---|---|
| P | Pepsin and dilute hydrochloric acid |
| Q | Pepsin and dilute sodium hydroxide |
| R | Boiled pepsin and dilute hydrochloric acid |
| S | Water |

In which tube will the egg white be **digested**?""", "P",
     "Pepsin works only in **acid** and is destroyed by boiling.",
     {"Q": "is alkaline, so pepsin does not work", "R": "contains boiled pepsin, which has been destroyed", "S": "has no enzyme"}, "Pages 292 and 299")
idea("hard", AC, "Why does **ptyalin** stop working when food has been in the stomach for some time?", "The stomach contents are too acidic",
     "Ptyalin works best at a pH near **7**.",
     {"The stomach is too cold": "is wrong because it is at body temperature", "All the starch has been digested": "is wrong because much starch is left", "Pepsin changes it to sugar": "is wrong because proteins cannot be changed to sugar by pepsin"}, "Page 292")
idea("hard", AC, "Which features of a **villus** make absorption fast?", "Thin wall, many capillaries, large surface",
     "The food has only a **short distance** to travel, and the blood carries it away at once.",
     {"Thick wall, few capillaries, small surface": "would make absorption slow", "Smooth surface, thick muscle, no blood": "would make absorption slow", "Strong acid, sharp edges, many nerves": "are not features that help absorption"}, "Page 294")
idea("hard", AC, "A patient's **gall bladder** has been removed. Which food should the patient eat in small amounts?", "Fried plantain",
     "Bile is no longer stored, so large amounts of **fat** cannot be emulsified at once.",
     {"Boiled rice": "contains mostly starch, which does not need bile", "Pawpaw": "contains sugar and water", "Garden egg": "contains very little fat"}, "Pages 292-293")
idea("hard", AC, "Why does the stomach **not digest itself**, although it is made of protein?", "Its wall is covered with mucus",
     "**Mucus** keeps the acid and pepsin away from the cells. When this fails, an ulcer may form.",
     {"Pepsin acts only on fats": "is wrong because it acts on proteins", "Its cells contain no protein": "is wrong because all cells contain protein", "The acid destroys the pepsin": "is wrong because pepsin works in acid"}, "Page 292; WAEC syllabus, Section A")
idea("hard", AC, "Some glucose and starch solutions were tied in a **cellophane bag** and placed in warm water. After an hour, only one of them was found in the water. Which one, and what does it show?", "Glucose, showing that small molecules can be absorbed",
     "**Starch** molecules are too large to pass through, so food must be digested before it can be absorbed.",
     {"Starch, showing that large molecules can be absorbed": "is wrong because starch cannot pass through", "Starch, showing that glucose was used up": "is wrong because nothing in the bag uses glucose", "Glucose, showing that starch was digested": "is wrong because no enzyme was added"}, "Pages 285 and 294")
idea("hard", AC, "What would be the most direct effect of removing a large part of the **small intestine**?", "Less digested food would be absorbed",
     "The person would lose **weight**, because the surface for absorption is smaller.",
     {"No bile would be made": "is wrong because bile is made in the liver", "Food could no longer be swallowed": "is wrong because swallowing uses the mouth and oesophagus", "No acid would be made in the stomach": "is wrong because the stomach is not affected"}, "Page 294")

paper.write(sys.argv[1])
