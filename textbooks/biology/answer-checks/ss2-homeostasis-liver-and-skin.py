r"""SS2 Homeostasis, the liver and the skin questions (Modern Biology, Chapter 19, pages 382-394).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss2-homeostasis-liver-and-skin.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Regulation and Hormones")
calc, idea = paper.calc, paper.idea

HO, LI, SK = "Homeostasis", "The liver", "The skin"

# ======================= EASY =======================
idea("easy", HO, "What is **homeostasis**?", "Keeping conditions inside the body steady",
     "Temperature, water and **blood sugar** are all kept nearly constant.",
     {"Keeping the house at one temperature": "is about a building, not the body", "The breaking down of food": "is digestion", "The movement of the body": "is locomotion"}, "Page 382")
idea("easy", HO, "What is the normal **body temperature** of a healthy person?", "About 37 °C",
     "Enzymes in the body work best near this **temperature**.",
     {"About 27 °C": "is far too low and would be dangerous", "About 45 °C": "is so high that it would kill", "About 100 °C": "is the boiling point of water"}, "Page 392")
idea("easy", LI, "Which is the largest **internal organ** of the body?", "Liver",
     "It lies on the **right** side, just below the diaphragm.",
     {"Heart": "is about the size of a fist", "Kidney": "is small and bean-shaped", "Pancreas": "is a small gland near the stomach"}, "Page 386")
idea("easy", LI, "The liver stores excess glucose as", "glycogen",
     "**Glycogen** is changed back to glucose when the blood sugar falls.",
     {"starch": "is the store in plants", "cellulose": "makes up plant cell walls", "urea": "is a waste made from amino acids"}, "Page 387")
idea("easy", SK, "The outer layer of the skin is called the", "epidermis",
     "Its top cells are **dead** and are always being rubbed off.",
     {"dermis": "is the thicker layer below", "fatty layer": "lies under the dermis", "hair follicle": "is a pit from which a hair grows"}, "Page 390")
idea("easy", SK, "Which glands help to **cool** the body?", "Sweat glands",
     "Heat is taken from the body as the **sweat** evaporates.",
     {"Salivary glands": "produce saliva", "Sebaceous glands": "make oil for the hair and skin", "Mammary glands": "make milk"}, "Page 391")
idea("easy", SK, "Which **pigment** gives the skin its dark colour?", "Melanin",
     "It protects the cells below from the sun's **ultraviolet** rays.",
     {"Haemoglobin": "is the red pigment in blood", "Chlorophyll": "is the green pigment in plants", "Keratin": "is the tough protein in the outer skin, hair and nails"}, "Page 390")
idea("easy", SK, "In which layer of the skin are the **blood vessels and nerve endings** mainly found?", "Dermis",
     "The **dermis** also holds the sweat glands and the roots of the hairs.",
     {"Cornified layer": "is made of dead cells", "Granular layer": "is a thin part of the epidermis", "Epidermis": "has no blood vessels"}, "Pages 390-391")

# ======================= MEDIUM =======================
idea("medium", LI, "What is **deamination**?", "Removing the nitrogen part from excess amino acids",
     "The nitrogen part becomes ammonia and then **urea**.",
     {"Joining amino acids to make proteins": "is protein synthesis", "Changing glucose to glycogen": "is the storage of sugar", "Breaking down poisons such as alcohol": "is detoxication"}, "Page 387")
idea("medium", LI, "Which list contains only functions of the **liver**?", "Making bile, storing iron, breaking down poisons",
     "It also stores **vitamins** and makes heat.",
     {"Making insulin, storing urine, pumping blood": "are the work of the pancreas, bladder and heart", "Filtering air, making tears, storing food": "are the work of other organs", "Making pepsin, absorbing water, clotting milk": "are the work of the stomach and large intestine"}, "Pages 386-388")
idea("medium", SK, "What happens to the blood vessels in the skin when the body is too **hot**?", "They widen, so more heat is lost",
     "This is **vasodilation**. More warm blood flows near the surface.",
     {"They narrow, so more heat is lost": "is wrong because narrowing saves heat", "They widen, so more heat is kept": "is wrong because widening loses heat", "They close, so no blood reaches the skin": "is not what happens"}, "Pages 392-393")
idea("medium", SK, "Why do we **shiver** when we are cold?", "The moving muscles produce heat",
     "**Respiration** speeds up in the working muscles.",
     {"The skin is trying to make sweat": "is wrong because sweating cools the body", "The blood is freezing": "is not true", "The hairs are falling": "is wrong because the hairs rise in the cold"}, "Page 393")
idea("medium", HO, "Which part of the brain acts as the body's **thermostat**?", "Hypothalamus",
     "It checks the temperature of the **blood** flowing through it.",
     {"Cerebellum": "controls balance", "Medulla oblongata": "controls breathing and heartbeat", "Cerebrum": "is for thought and memory"}, "Pages 392-393")
idea("medium", HO, "Which hormone controls how much **water** the kidneys take back?", "ADH",
     "**Anti-diuretic hormone** is released when the blood is too concentrated.",
     {"Insulin": "controls blood sugar", "Thyroxine": "controls the rate of respiration", "Adrenaline": "prepares the body for action"}, "Pages 383-384")
idea("medium", SK, "What is the use of **sebum**, the oil made in the skin?", "It keeps the hair and skin soft and waterproof",
     "It is made by the **sebaceous** glands and also helps to keep out germs.",
     {"It cools the body as it evaporates": "is the work of sweat", "It gives the skin its colour": "is the work of melanin", "It detects heat and cold": "is the work of nerve endings"}, "Page 391")
idea("medium", LI, "What is **jaundice**?", "Yellowing of the skin and eyes",
     "The yellow pigment **bilirubin** builds up when the liver is not working well.",
     {"Swelling of the neck": "is goitre", "Loss of skin colour from birth": "is albinism", "Sugar in the urine": "is a sign of diabetes"}, "Page 388")
idea("medium", LI, "Which habit is a common cause of **liver cirrhosis**?", "Heavy drinking of alcohol",
     "Healthy liver cells are replaced by hard, useless **scar tissue**.",
     {"Eating too many fruits": "is not harmful to the liver", "Drinking a lot of water": "is not a cause", "Sleeping for eight hours": "is healthy"}, "Page 389")
idea("medium", SK, "Which **layer** under the skin helps to keep the body warm?", "Fatty layer",
     "**Fat** is a poor conductor of heat. It is also a store of energy.",
     {"Cornified layer": "is made of dead cells that keep out germs", "Granular layer": "is part of the epidermis", "Malpighian layer": "makes new skin cells"}, "Page 391")
idea("medium", HO, "What is **negative feedback**?", "A change sets off actions that reverse it",
     "For example, a **rise** in temperature leads to cooling.",
     {"A change sets off actions that increase it": "is positive feedback", "A change has no effect on the body": "would not be control", "A change always makes the body ill": "is not the meaning"}, "Page 383")

# ======================= HARD =======================
idea("hard", SK, "On which day does **sweating cool the body least**?", "Hot and humid",
     "The air is already full of water vapour, so the sweat **evaporates** slowly.",
     {"Hot and dry": "lets sweat evaporate quickly", "Hot and windy": "lets sweat evaporate quickly", "Warm and dry": "lets sweat evaporate easily"}, "Pages 392-393")
idea("hard", HO, """A person's blood sugar was measured in mg per 100 cm³.

| Time | Before a meal | 1 hour after | 3 hours after |
|---|---|---|---|
| Blood sugar | 90 | 140 | 92 |

What brought the level down between 1 and 3 hours?""", "Insulin caused glucose to be stored in the liver",
     "Body cells also took up **glucose** for respiration.",
     {"Glucagon changed glycogen to glucose": "would raise the level", "The kidneys passed out all the glucose": "is wrong because healthy kidneys take it back", "The stomach digested the extra glucose": "is wrong because glucose is already digested"}, "Page 387")
idea("hard", HO, "A mammal keeps its body temperature steady, but a **lizard** does not. What is an advantage to the mammal?", "It can stay active in cold weather",
     "Its enzymes always work at a good rate. The cost is that it needs more **food**.",
     {"It needs less food than a lizard of the same size": "is wrong because it needs much more", "It never loses any heat": "is wrong because it loses heat all the time", "It has no need of a skin": "is not true"}, "Pages 392-393")
idea("hard", SK, "In what way do **raised hairs** keep a furry animal warm?", "They trap a layer of still air",
     "**Air** is a poor conductor of heat.",
     {"They produce heat by rubbing together": "is not how they work", "They let cold air reach the skin": "would cool the animal", "They speed up sweating": "would cool the animal"}, "Page 393")
idea("hard", LI, "A patient passes **pale, fatty stools** and has yellow eyes. Which part is most likely blocked?", "Bile duct",
     "Without **bile**, fat is not properly digested, and bile pigments build up in the blood.",
     {"Ureter": "carries urine", "Trachea": "carries air", "Renal artery": "carries blood to the kidney"}, "Pages 388-389")
idea("hard", HO, "What happens in the body when you eat a lot of **salted groundnuts** and drink nothing?", "More ADH is released and little urine is passed",
     "The blood becomes too **concentrated**, so the kidneys save water. You also feel thirsty.",
     {"Less ADH is released and much urine is passed": "happens after drinking a lot of water", "More insulin is released and the urine turns sweet": "is not caused by salt", "Less water is taken back and the blood gets thicker": "is the opposite of what the body needs"}, "Pages 383-384")
idea("hard", SK, "A person with severe **burns** over much of the body is in danger of dying. Which two functions of the skin have been lost?", "Keeping out germs and keeping in water",
     "Patients are given **fluids** and kept in very clean rooms.",
     {"Making bile and storing iron": "are functions of the liver", "Making red cells and storing calcium": "are functions of bones", "Filtering blood and making urine": "are functions of the kidneys"}, "Page 391")

paper.write(sys.argv[1])
