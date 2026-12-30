r"""SS2 The heart and blood vessels questions (Modern Biology, Chapter 14, pages 303-311).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss2-the-heart-and-blood-vessels.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Transport")
calc, idea = paper.calc, paper.idea

HV = "The heart and blood vessels"

# ======================= EASY =======================
idea("easy", HV, "How many **chambers** does the human heart have?", "Four",
     "There are two **auricles** (atria) at the top and two **ventricles** below.",
     {"One": "is not found in any vertebrate", "Two": "is the number in a fish", "Three": "is the number in a toad"}, "Pages 304 and 309")
idea("easy", HV, "Which vessels carry blood **away from** the heart?", "Arteries",
     "**A**rteries carry blood **a**way.",
     {"Veins": "bring blood back to the heart", "Capillaries": "link arteries and veins", "Lacteals": "carry digested fat"}, "Page 311")
idea("easy", HV, "Which vessels have walls only **one cell thick**?", "Capillaries",
     "Food and oxygen pass easily through the thin wall of a **capillary**.",
     {"Arteries": "have thick, muscular walls", "Veins": "have walls of several layers", "The aorta": "is the largest artery and has a very thick wall"}, "Page 311")
idea("easy", HV, "What do the **valves** in the heart do?", "Stop blood from flowing backwards",
     "They open in **one direction** only.",
     {"Make red blood cells": "is the work of bone marrow", "Add oxygen to the blood": "happens in the lungs", "Warm the blood": "is not their work"}, "Pages 309-310")
idea("easy", HV, "The beat that can be felt at the **wrist** is called the", "pulse",
     "Each **pulse** is a wave of blood pushed along an artery by the heart.",
     {"reflex": "is a quick, automatic response", "systole": "is the contraction of the heart muscle", "impulse": "is a message carried by a nerve"}, "Pages 310-311")
idea("easy", HV, "Which is the **largest artery** in the body?", "Aorta",
     "The **aorta** carries blood from the left ventricle to the body.",
     {"Vena cava": "is the largest vein", "Pulmonary artery": "carries blood to the lungs", "Renal artery": "carries blood to the kidney"}, "Page 309")
idea("easy", HV, "What type of blood is in the **left** side of the heart?", "Oxygenated blood",
     "It has just come from the **lungs**.",
     {"Deoxygenated blood": "is in the right side", "A mixture of both": "is found in the ventricle of a toad", "Blood without red cells": "is not found in the heart"}, "Pages 306 and 309")
idea("easy", HV, "Which organ does the **renal artery** supply?", "Kidney",
     "**Renal** means of the kidney.",
     {"Liver": "is supplied by the hepatic artery", "Lung": "is supplied by the pulmonary artery", "Heart muscle": "is supplied by the coronary arteries"}, "Page 311")

# ======================= MEDIUM =======================
idea("medium", HV, "Which **vein** carries blood that is rich in oxygen?", "Pulmonary vein",
     "It brings blood from the **lungs** to the left auricle. All other large veins carry blood that is low in oxygen.",
     {"Vena cava": "brings blood low in oxygen from the body", "Renal vein": "brings blood from the kidney", "Hepatic vein": "brings blood from the liver"}, "Pages 309 and 311")
idea("medium", HV, "Why is the wall of the **left ventricle** thicker than that of the right?", "It pumps blood round the whole body",
     "The **right** ventricle pumps only to the lungs, which are close by.",
     {"It receives blood from the lungs": "is the work of the left auricle", "It holds more blood": "is wrong because both hold about the same volume", "It has no valves": "is wrong because both ventricles have valves"}, "Page 310")
idea("medium", HV, "Which valve lies between the **right auricle and right ventricle**?", "Tricuspid valve",
     "It has **three** flaps.",
     {"Bicuspid valve": "lies between the left auricle and left ventricle", "Aortic semi-lunar valve": "lies at the start of the aorta", "Pulmonary semi-lunar valve": "lies at the start of the pulmonary artery"}, "Page 309")
idea("medium", HV, "What does **double circulation** mean?", "Blood passes through the heart twice in one full round",
     "It goes once to the **lungs** and once to the rest of the body.",
     {"The heart beats twice each second": "is not the meaning", "There are two hearts in the body": "is wrong because there is one", "Blood flows in both directions in a vessel": "is wrong because valves prevent this"}, "Pages 304-306")
idea("medium", HV, "Which is a **difference** between arteries and veins?", "Veins have valves along their length",
     "Blood in veins is at **low pressure**, so valves are needed to stop it from flowing back.",
     {"Veins have thicker walls": "is wrong because arteries have thicker walls", "Arteries carry blood to the heart": "is wrong because veins do this", "Arteries have wider spaces inside": "is wrong because veins have the wider space"}, "Page 311")
idea("medium", HV, "What is the correct path of blood from the **body to the lungs**?", "Vena cava, right auricle, right ventricle, pulmonary artery",
     "The blood enters the **right** side of the heart first.",
     {"Pulmonary vein, left auricle, left ventricle, aorta": "is the path from the lungs to the body", "Vena cava, left auricle, left ventricle, pulmonary artery": "is wrong because the vena cava opens into the right auricle", "Aorta, right ventricle, right auricle, pulmonary vein": "runs the wrong way"}, "Page 309")
idea("medium", HV, "Which vessels supply the **heart muscle** itself with blood?", "Coronary arteries",
     "If one is blocked, part of the heart muscle dies. This is a **heart attack**.",
     {"Pulmonary arteries": "go to the lungs", "Carotid arteries": "go to the head", "Hepatic arteries": "go to the liver"}, "Page 309")
idea("medium", HV, "When the **ventricles contract**, the blood is pushed into the", "aorta and pulmonary artery",
     "This stage is called **systole**. The bicuspid and tricuspid valves are shut.",
     {"left and right auricles": "is prevented by the valves between them", "vena cava and pulmonary vein": "is wrong because these bring blood to the heart", "coronary veins only": "is wrong because these take blood away from the heart muscle"}, "Page 310")
idea("medium", HV, "The heart of a **fish** has two chambers. Its circulation is described as", "single",
     "Blood goes from the heart to the gills and then **straight to the body** before it returns.",
     {"double": "is found in mammals and birds", "open": "is found in insects", "portal": "describes a vein that joins two sets of capillaries"}, "Page 304")
calc("medium", HV, "A student counts **18** heartbeats in 15 seconds. What is the heart rate per minute?", "72",
     "There are four 15-second periods in a minute: $18 \\times 4 = 72$ beats.",
     {"270": (18 * 15, "multiplies the beats by the seconds"), "33": (18 + 15, "adds the two numbers"), "54": (18 * 3, "counts only 45 seconds")}, F(18 * 60, 15))
idea("medium", HV, "What helps blood to flow back to the heart in the **leg veins**?", "Squeezing by the leg muscles",
     "Each squeeze pushes the blood up, and **valves** stop it from falling back.",
     {"Pumping by the veins": "is wrong because veins do not beat", "The pull of gravity": "acts against the flow when a person stands", "High pressure from the heart": "is mostly lost in the capillaries"}, "Page 311")

# ======================= HARD =======================
idea("hard", HV, "The heart sound **'lub-dub'** is made by", "the closing of the heart valves",
     "'Lub' is the closing of the valves between the auricles and ventricles. 'Dub' is the closing of the **semi-lunar** valves.",
     {"the opening of the heart valves": "is nearly silent", "blood hitting the ribs": "is wrong because the blood stays in the heart", "air passing through the lungs": "makes breathing sounds, not heart sounds"}, "Page 310")
idea("hard", HV, "A baby is born with a **hole in the wall** between the two ventricles. What is the result?", "Blood low in oxygen mixes with blood rich in oxygen",
     "Less **oxygen** reaches the body, so the baby is weak and may look blue.",
     {"All the blood stops flowing": "is wrong because the heart still beats", "The lungs make more red blood cells": "is wrong because red cells are made in bone marrow", "The blood no longer has any plasma": "is not possible"}, "Pages 306 and 309")
idea("hard", HV, "Why is it better that blood flows **slowly** through capillaries?", "There is more time for exchange with the cells",
     "**Oxygen and food** diffuse out, and wastes diffuse in.",
     {"The blood can clot inside them": "would be harmful", "The heart can stop between beats": "is not the reason", "The red cells can divide there": "is wrong because mature red cells do not divide"}, "Page 311")
calc("hard", HV, "The heart pumps **70 cm³** of blood at each beat and beats **72 times** a minute. How much blood does it pump in one minute, in **litres**?", "5.04",
     "$70 \\times 72 = 5040$ cm³. Since 1 litre = 1000 cm³, this is 5.04 litres.",
     {"5,040": (5040, "is the volume in cm³"), "50.4": (F(504, 10), "divides by 100 instead of 1,000"), "1.42": (F(142, 100), "adds the two numbers and divides by 100")}, F(70 * 72, 1000))
idea("hard", HV, "An artery is cut and another person cuts a vein. How can you tell which is the **artery**?", "The blood comes out bright red and in spurts",
     "Blood in most arteries is rich in **oxygen** and at high pressure, and it moves with each heartbeat.",
     {"The blood comes out dark red and slowly": "describes a cut vein", "The blood has no red cells": "is wrong because all blood has red cells", "The blood clots at once": "is wrong because fast bleeding makes clotting harder"}, "Page 311")
idea("hard", HV, "The **hepatic portal vein** is unusual. In what way?", "It starts and ends in capillaries",
     "It takes blood from the capillaries of the **gut** to those of the liver. Other veins lead towards the heart.",
     {"It carries blood away from the liver": "is what the hepatic vein does", "It has the highest blood pressure in the body": "is wrong because the aorta has", "It carries only lymph": "is wrong because it carries blood"}, "Pages 294 and 311")
idea("hard", HV, "How does the **toad's heart** differ from that of a mammal?", "It has one ventricle, so the blood can mix",
     "The toad has three chambers. It also takes in oxygen through its **moist skin**, which makes up for the mixing.",
     {"It has one auricle and two ventricles": "is wrong because it has two auricles and one ventricle", "It has no valves, so blood flows both ways": "is wrong because it has valves", "It pumps blood only to the lungs": "is wrong because it also pumps to the body"}, "Pages 304-306")

paper.write(sys.argv[1])
