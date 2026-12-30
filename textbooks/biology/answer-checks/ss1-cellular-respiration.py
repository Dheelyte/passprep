r"""SS1 Cellular respiration questions (Modern Biology, Chapter 11, pages 233-238).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss1-cellular-respiration.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Cell Biology")
calc, idea = paper.calc, paper.idea

CR = "Cellular respiration"

# ======================= EASY =======================
idea("easy", CR, "Which substance is the main food **broken down** in cell respiration?", "Glucose",
     "**Glucose** is oxidised step by step to release energy.",
     {"Cellulose": "is a building material of plant cell walls", "Water": "is a product of aerobic respiration", "Oxygen": "is used up, but it is not the food"}, "Page 233")
idea("easy", CR, "Which gas is **given out** in aerobic respiration?", "Carbon dioxide",
     "Glucose and oxygen form **carbon dioxide** and water, and energy is released.",
     {"Oxygen": "is taken in", "Nitrogen": "takes no part in respiration", "Hydrogen": "gas is not given out"}, "Page 233")
idea("easy", CR, "What is respiration **without oxygen** called?", "Anaerobic respiration",
     "The prefix *an-* means **without**.",
     {"Aerobic respiration": "uses oxygen", "Photosynthesis": "makes food and does not break it down", "Transpiration": "is the loss of water vapour from leaves"}, "Page 234")
idea("easy", CR, "What does **yeast** produce when it respires without oxygen?", "Ethanol and carbon dioxide",
     "This is called **alcoholic fermentation**. It is used in brewing and baking.",
     {"Lactic acid only": "is produced by animal muscles", "Oxygen and water": "are not the products of fermentation", "Glucose and water": "is wrong because glucose is used up"}, "Page 234")
idea("easy", CR, "Which substance turns **milky** when carbon dioxide is passed through it?", "Lime water",
     "**Lime water** is the usual test for carbon dioxide.",
     {"Iodine solution": "is used to test for starch", "Distilled water": "does not turn milky", "Millon's reagent": "is used to test for protein"}, "Page 235")
idea("easy", CR, "In which form is energy **stored for immediate use** in a cell?", "ATP",
     "**ATP** (adenosine triphosphate) releases energy quickly when one phosphate group breaks off.",
     {"DNA": "stores hereditary information", "Cellulose": "is a building material", "Haemoglobin": "carries oxygen in the blood"}, "Page 233")
idea("easy", CR, "In which organelle does most of **aerobic respiration** take place?", "Mitochondrion",
     "The first steps happen in the cytoplasm, and the rest in the **mitochondria**.",
     {"Chloroplast": "is where photosynthesis takes place", "Golgi apparatus": "packs materials", "Nucleus": "controls the cell"}, "Page 233")
idea("easy", CR, "When do living things **respire**?", "All the time",
     "Cells need **energy** every moment to stay alive.",
     {"Only during the day": "is wrong because respiration does not need light", "Only at night": "is a common mistake about plants", "Only when they are moving": "is wrong because energy is also needed at rest"}, "Pages 233 and 236")

# ======================= MEDIUM =======================
idea("medium", CR, "What is the breakdown of glucose to **pyruvic acid** called?", "Glycolysis",
     "**Glycolysis** happens in the cytoplasm and does not need oxygen.",
     {"The Krebs cycle": "comes after glycolysis and takes place in the mitochondria", "Photolysis": "is the splitting of water in photosynthesis", "Hydrolysis of starch": "makes sugar from starch"}, "Page 233")
idea("medium", CR, "Why do an athlete's leg muscles **ache** after a fast race?", "Lactic acid has collected in them",
     "The blood could not bring oxygen fast enough, so the muscles respired **anaerobically**.",
     {"They have stored too much oxygen": "is wrong because they were short of oxygen", "They have produced ethanol": "is wrong because animal cells make lactic acid, not ethanol", "They have stopped respiring": "is wrong because living cells always respire"}, "Page 234")
idea("medium", CR, "What is an **oxygen debt**?", "The extra oxygen needed to remove lactic acid",
     "This is why a person keeps **breathing fast** for some time after hard exercise.",
     {"The oxygen stored in the lungs": "is not what the term means", "The oxygen lost by sweating": "is wrong because oxygen is not lost in sweat", "The oxygen made during exercise": "is wrong because the body does not make oxygen"}, "Pages 234-235")
idea("medium", CR, "Why does aerobic respiration give **much more energy** than anaerobic respiration?", "Glucose is broken down completely",
     "In anaerobic respiration, much energy stays locked up in the **ethanol or lactic acid**.",
     {"More glucose molecules are used": "is wrong because the comparison is for the same amount of glucose", "It happens at a higher temperature": "is wrong because both take place at normal cell temperature", "It does not need enzymes": "is wrong because both need enzymes"}, "Page 234")
idea("medium", CR, "Germinating seeds are placed in a **vacuum flask** with a thermometer. What will the thermometer show after a day?", "A rise in temperature",
     "The seeds respire quickly, and some of the energy is given out as **heat**.",
     {"A fall in temperature": "is wrong because respiration releases heat", "No change at all": "is what you would see with boiled seeds", "A rise only if there is light": "is wrong because respiration does not need light"}, "Pages 235-236")
idea("medium", CR, "In the experiment with germinating seeds, why is a second flask set up with **boiled seeds**?", "As a control, because dead seeds do not respire",
     "Any difference between the flasks must then be due to **living** seeds.",
     {"To make the live seeds germinate faster": "is wrong because the flasks are separate", "To supply the live seeds with carbon dioxide": "is wrong because dead seeds give out none", "To keep the first flask warm": "is not the purpose of a control"}, "Pages 235-236")
idea("medium", CR, "In bread making, why does the dough **rise** after yeast is added?", "Bubbles of carbon dioxide form in it",
     "Yeast ferments the sugar in the dough. Baking then drives off the **ethanol**.",
     {"The flour absorbs oxygen": "is wrong because the gas comes from the yeast", "The yeast cells grow very large": "is wrong because the gas bubbles make the dough rise", "The starch turns to protein": "is not possible"}, "Pages 234 and 177; WAEC syllabus, A6(b)")
idea("medium", CR, "Air is passed through **sodium hydroxide** solution before it reaches a jar holding a mouse. Why?", "To remove carbon dioxide from the air",
     "Any carbon dioxide found **after** the jar must then have come from the mouse.",
     {"To remove oxygen from the air": "would kill the mouse, and sodium hydroxide does not do this", "To warm the air": "is not the purpose", "To add water vapour to the air": "is not the purpose"}, "Page 235")
idea("medium", CR, "Which is a **similarity** between burning sugar and respiration?", "Both release energy and carbon dioxide",
     "In both, the sugar is **oxidised**.",
     {"Both need enzymes": "is wrong because burning needs no enzymes", "Both release the energy all at once": "is wrong because respiration releases it in small steps", "Both take place at a high temperature": "is wrong because respiration takes place at body temperature"}, "Page 233")
idea("medium", CR, "Which activity of the body does **not** use energy from respiration?", "Diffusion of oxygen into the blood",
     "**Diffusion** happens because of the movement of the particles themselves.",
     {"Contraction of muscles": "uses ATP", "Building proteins from amino acids": "uses ATP", "Active transport of salts": "uses ATP"}, "Page 236")
idea("medium", CR, "How does **photosynthesis** differ from respiration?", "Photosynthesis stores energy and respiration releases it",
     "Photosynthesis **builds** glucose, and respiration breaks it down.",
     {"Photosynthesis uses oxygen and respiration makes it": "is the wrong way round", "Photosynthesis happens in all cells and respiration only in green cells": "is the wrong way round", "Photosynthesis happens at night and respiration by day": "is wrong because photosynthesis needs light and respiration goes on all the time"}, "Pages 39 and 236")

# ======================= HARD =======================
calc("hard", CR, "Germinating seeds took in 50 cm³ of oxygen and gave out 35 cm³ of carbon dioxide. What is their **respiratory quotient** (RQ)?", "0.7",
     "RQ = carbon dioxide given out ÷ oxygen taken in = $35 \\div 50 = 0.7$.",
     {"1.43": (F(143, 100), "divides oxygen by carbon dioxide"), "15": (50 - 35, "subtracts the volumes"), "0.35": (F(35, 100), "divides 35 by 100")}, F(35, 50))
idea("hard", CR, "The respiratory quotient (RQ) of an animal is found to be **1.0**. Which food is it mainly using?", "Carbohydrate",
     "For glucose, 6 molecules of oxygen are used for every 6 of carbon dioxide formed, so RQ = **1.0**.",
     {"Fat": "gives an RQ of about 0.7", "Protein": "gives an RQ of about 0.9", "Vitamins": "are not used as an energy source"}, "Page 238")
idea("hard", CR, "In which order do these take place when glucose is **respired aerobically**?", "Glycolysis, Krebs cycle, transfer of hydrogen to oxygen",
     "Glycolysis makes pyruvic acid. This enters the **mitochondrion**, where hydrogen is removed and finally joins with oxygen to form water.",
     {"Krebs cycle, glycolysis, transfer of hydrogen to oxygen": "is wrong because glycolysis comes first", "Transfer of hydrogen to oxygen, glycolysis, Krebs cycle": "is wrong because joining hydrogen with oxygen is the last step", "Glycolysis, transfer of hydrogen to oxygen, Krebs cycle": "is wrong because the Krebs cycle supplies most of the hydrogen"}, "Pages 233-234")
calc("hard", CR, "In school books, one glucose molecule gives **38 ATP** in aerobic respiration and **2 ATP** in anaerobic respiration. How many times more ATP does aerobic respiration give?", "19",
     "$38 \\div 2 = 19$ times.",
     {"36": (38 - 2, "subtracts instead of dividing"), "76": (38 * 2, "multiplies instead of dividing"), "40": (38 + 2, "adds the two numbers")}, F(38, 2))
idea("hard", CR, "A thin layer of **paraffin oil** is placed on top of a glucose and yeast mixture. What is it for?", "To keep out oxygen",
     "The yeast must then respire **anaerobically**. The water is boiled and cooled first to drive out dissolved air.",
     {"To give the yeast more food": "is wrong because the yeast uses the glucose", "To absorb the carbon dioxide": "is wrong because the gas must reach the lime water", "To kill the yeast": "is wrong because living yeast is needed"}, "Page 235")
idea("hard", CR, "A plant's roots stand in **waterlogged** soil for many days, and the plant dies. What is the best explanation?", "The roots lack oxygen, and the ethanol they make poisons them",
     "Plant cells can respire anaerobically for only a **short time**.",
     {"The roots take in too much oxygen from the water": "is wrong because waterlogged soil has very little oxygen", "The roots cannot photosynthesise in water": "is wrong because roots do not photosynthesise at all", "The roots stop taking in carbon dioxide": "is wrong because roots do not need to take it in"}, "Page 236")
idea("hard", CR, "About 40% of the energy in glucose goes into ATP. What happens to **most of the rest**?", "It is given out as heat",
     "Birds and mammals use this **heat** to keep their bodies warm.",
     {"It is stored as starch": "is wrong because respiration breaks food down", "It is destroyed": "is wrong because energy cannot be destroyed", "It is given out as light": "is true of only a few organisms, such as fireflies"}, "Page 236")

paper.write(sys.argv[1])
