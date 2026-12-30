r"""SS2 Gaseous exchange in animals and plants questions (Modern Biology, Chapter 15, pages 319-333).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss2-gaseous-exchange.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Gaseous Exchange")
calc, idea = paper.calc, paper.idea

RO, GA, GP = "Respiratory organs and surfaces", "Gaseous exchange in animals", "Gaseous exchange in plants"

# ======================= EASY =======================
idea("easy", RO, "Which organs do **insects** use for gaseous exchange?", "Tracheal tubes",
     "Air enters through small holes called **spiracles** and passes along the tubes to the cells.",
     {"Lungs": "are used by mammals, birds and reptiles", "Gills": "are used by fishes", "Moist skin": "is used by the earthworm"}, "Pages 320 and 323")
idea("easy", RO, "What is the gaseous exchange surface of an **earthworm**?", "Moist skin",
     "Oxygen dissolves in the moisture and passes into the **blood** under the skin.",
     {"Gills": "are used by fishes", "Tracheae": "are used by insects", "Lung books": "are used by spiders"}, "Pages 320-321")
idea("easy", RO, "The tiny **air sacs** in the lungs are called", "alveoli",
     "Gases pass between the air and the blood through the thin walls of the **alveoli**.",
     {"bronchi": "are the two branches of the windpipe", "ribs": "are the bones that protect the lungs", "nephrons": "are found in the kidney"}, "Page 324")
idea("easy", GA, "Which gas is **higher** in the air we breathe out than in the air we breathe in?", "Carbon dioxide",
     "It rises from about 0.03% to about **4%**.",
     {"Oxygen": "falls from about 21% to about 16%", "Nitrogen": "stays about the same", "Argon": "stays about the same"}, "Page 330")
idea("easy", GP, "Through which openings do **leaves** exchange gases with the air?", "Stomata",
     "Each **stoma** lies between two guard cells.",
     {"Spiracles": "are found in insects", "Lenticels": "are found on woody stems", "Nostrils": "are found in animals"}, "Page 332")
idea("easy", GA, "Which **sheet of muscle** below the lungs moves when we breathe?", "Diaphragm",
     "The **diaphragm** separates the chest from the abdomen.",
     {"Biceps": "is a muscle of the arm", "Pericardium": "is the bag around the heart", "Epiglottis": "covers the windpipe during swallowing"}, "Pages 324 and 328")
idea("easy", RO, "What keeps the **windpipe** open all the time?", "Rings of cartilage",
     "The **cartilage** is firm, so the tube does not collapse.",
     {"Rings of bone": "are not found in the windpipe", "Layers of fat": "are too soft", "Drops of mucus": "trap dust but do not hold the tube open"}, "Page 323")
idea("easy", GP, "Which **gas** do green plants give out at night?", "Carbon dioxide",
     "In the dark there is no photosynthesis, only **respiration**.",
     {"Oxygen": "is given out in bright light", "Nitrogen": "is not produced by plants", "Hydrogen": "is not given out by plants"}, "Page 332")

# ======================= MEDIUM =======================
idea("medium", RO, "Which list gives the features of a good **respiratory surface**?", "Large, thin, moist, rich in blood vessels",
     "These features make **diffusion** fast.",
     {"Small, thick, dry, without blood vessels": "is the opposite of what is needed", "Large, thick, dry, rich in blood vessels": "is wrong because a thick, dry surface slows diffusion", "Small, thin, moist, without blood vessels": "is wrong because a large surface and a blood supply are needed"}, "Pages 319 and 324")
idea("medium", RO, "In which order does **air** pass on its way to the lungs' air sacs?", "Nose, trachea, bronchus, bronchiole, alveolus",
     "The tubes become **narrower** at each step.",
     {"Nose, bronchus, trachea, alveolus, bronchiole": "is wrong because the trachea comes before the bronchus", "Trachea, nose, bronchiole, bronchus, alveolus": "is wrong because the nose comes first", "Nose, trachea, bronchiole, bronchus, alveolus": "is wrong because the bronchus comes before the bronchioles"}, "Pages 323-324")
idea("medium", GA, "What happens when we **breathe in**?", "The ribs move up and out and the diaphragm flattens",
     "The chest gets **larger**, the pressure inside falls and air rushes in.",
     {"The ribs move down and in and the diaphragm rises": "happens when we breathe out", "The ribs move up and out and the diaphragm rises": "is wrong because the diaphragm flattens", "The ribs stay still and the lungs pump by themselves": "is wrong because lungs have no muscles for pumping"}, "Page 328")
idea("medium", GA, "Why is it better to breathe through the **nose** than through the mouth?", "The air is warmed, moistened and cleaned",
     "Hairs and **mucus** in the nose trap dust and germs.",
     {"The air gains more oxygen": "is wrong because the nose does not add oxygen", "The air reaches the stomach before the lungs": "is wrong because air goes to the lungs", "The air loses its nitrogen": "is wrong because nitrogen is not removed"}, "Page 324")
idea("medium", GA, "How does a **bony fish** make water pass over its gills?", "It takes water in at the mouth and out under the gill covers",
     "Water flows in **one direction** past the gill filaments.",
     {"It takes water in at the gill covers and out at the mouth": "is the wrong way round", "It swallows water into its stomach and lungs": "is wrong because the water does not go to the stomach", "It waves its tail to push water into its nostrils": "is wrong because its nostrils are only for smelling"}, "Page 326")
idea("medium", GA, "What is the main **difference** between breathing and respiration?", "Breathing moves air, and respiration releases energy",
     "**Respiration** is a chemical process in every living cell. Breathing is a movement.",
     {"Breathing happens in cells, and respiration in lungs": "is the wrong way round", "Breathing occurs in plants, and respiration in animals": "is wrong because plants respire but do not breathe", "Breathing uses carbon dioxide, and respiration makes oxygen": "is wrong on both points"}, "Pages 319 and 329")
idea("medium", RO, "Which animal uses **skin, mouth lining and lungs** for gaseous exchange?", "Toad",
     "Adult amphibians have simple **lungs** and need help from their moist skin.",
     {"Lizard": "uses lungs only, because its skin is dry", "Tilapia": "uses gills", "Cockroach": "uses tracheal tubes"}, "Pages 321 and 326-327")
idea("medium", GP, "**Lenticels** are found on", "woody stems",
     "They are loose groups of cells in the **bark** that let gases pass.",
     {"root tips": "have root hairs, not lenticels", "young leaves": "have stomata", "flower petals": "are not where lenticels are found"}, "Page 333")
idea("medium", GP, "When do the **guard cells** open a stoma?", "When they take in water and become turgid",
     "The thick inner walls stretch less than the outer walls, so the cells **bend** apart.",
     {"When they lose water and become flaccid": "closes the stoma", "When it becomes dark": "usually closes the stomata", "When the leaf begins to wilt": "closes the stomata and saves water"}, "Page 333")
idea("medium", GA, "Which change in the body makes you **breathe faster** during exercise?", "More carbon dioxide in the blood",
     "The **brain** detects it and sends messages to the breathing muscles.",
     {"Less carbon dioxide in the blood": "would slow breathing", "More oxygen in the muscles": "is wrong because the muscles use oxygen up", "Less heat in the body": "is wrong because exercise makes heat"}, "Page 330")
idea("medium", GA, "How does **tobacco tar** harm a smoker?", "It can cause lung cancer",
     "**Nicotine** makes smoking hard to stop, and carbon monoxide cuts down the oxygen in the blood.",
     {"It makes the bones softer": "is not its known effect", "It increases the oxygen in the blood": "is the opposite of what smoking does", "It kills all germs in the lungs": "is wrong because smokers get more lung infections"}, "Pages 330-331")

# ======================= HARD =======================
calc("hard", GA, "A man breathes **16 times** a minute and takes in **500 cm³** each time. How many **litres** of air does he breathe in one minute?", "8",
     "$16 \\times 500 = 8000$ cm³, which is $8000 \\div 1000 = 8$ litres.",
     {"8,000": (8000, "is the volume in cm³"), "80": (80, "divides by 100 instead of 1,000"), "31": (F(500, 16), "divides 500 by 16")}, F(16 * 500, 1000), rounded=True)
idea("hard", GA, "In a fish's gills, blood flows in the **opposite direction** to the water. What is the advantage?", "Oxygen passes into the blood along the whole gill",
     "The water always has a little **more oxygen** than the blood next to it. This is counter-current flow.",
     {"The water is warmed by the blood": "is not the advantage", "The blood does not need haemoglobin": "is wrong because fish blood has haemoglobin", "The gills need no blood vessels": "is wrong because they are full of capillaries"}, "Pages 326-327")
idea("hard", RO, "Why can **insects** not grow as large as mammals?", "Oxygen diffuses too slowly along long air tubes",
     "In mammals, the **blood** carries oxygen over long distances.",
     {"Insects do not use oxygen": "is wrong because they respire", "Insects have too many legs": "has no effect on this", "Insects have too much haemoglobin": "is wrong because most have none"}, "Page 323")
idea("hard", GA, "In the **bell-jar model** of the chest, what happens when the rubber sheet is pulled down?", "The balloons fill with air because the pressure in the jar falls",
     "The sheet stands for the **diaphragm** and the balloons for the lungs.",
     {"The balloons empty because the pressure in the jar rises": "happens when the sheet is pushed up", "The balloons empty because the pressure in the jar falls": "is wrong because lower pressure lets air in", "The balloons stay the same because no air can enter": "is wrong because air enters through the glass tube"}, "Pages 331-332")
idea("hard", GP, "A leaf in **dim light** neither takes in nor gives out carbon dioxide. Why?", "Photosynthesis uses it as fast as respiration makes it",
     "This light level is called the **compensation point**.",
     {"Both processes have stopped": "is wrong because respiration never stops in a living leaf", "The stomata have been destroyed": "is not the reason", "Respiration has stopped in the light": "is wrong because respiration goes on all the time"}, "Pages 128 and 332")
idea("hard", GA, "A knife wound lets air into the space **between the lung and the chest wall**. The lung collapses. Why?", "The pressure around the lung is no longer lower than in the lung",
     "The **pleural space** is normally airtight, so the lung is held open against the chest wall.",
     {"The lung has lost all its blood": "is not the cause", "The diaphragm has turned to bone": "is not possible", "The air sacs have filled with food": "is not what happens"}, "Page 329")
idea("hard", GP, "Rice can grow in flooded fields, but maize soon dies there. Which feature of **rice** helps most?", "Air spaces that carry oxygen down to the roots",
     "Flooded soil has almost no **oxygen**, and root cells need it for respiration.",
     {"Roots that make oxygen by photosynthesis": "is wrong because roots in mud have no light", "Leaves that do not need carbon dioxide": "is wrong because all green leaves need it", "Seeds that contain no starch": "is wrong because rice grains are rich in starch"}, "Pages 332-333 and 350")

paper.write(sys.argv[1])
