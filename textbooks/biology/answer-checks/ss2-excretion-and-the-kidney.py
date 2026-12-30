r"""SS2 Excretion and the kidney questions (Modern Biology, Chapter 16, pages 335-341 and Chapter 19, pages 383-385).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss2-excretion-and-the-kidney.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Excretion")
calc, idea = paper.calc, paper.idea

EO, KI, EP = "Excretory organs of animals", "The kidney", "Excretion in plants"

# ======================= EASY =======================
idea("easy", EO, "What is **excretion**?", "The removal of waste products of metabolism",
     "**Metabolism** means all the chemical reactions in the body.",
     {"The removal of undigested food": "is egestion", "The release of useful substances such as enzymes": "is secretion", "The taking in of food": "is ingestion"}, "Page 335")
idea("easy", KI, "Which organ removes **urea** from the blood?", "Kidney",
     "**Urea** leaves the body in the urine.",
     {"Heart": "pumps the blood", "Liver": "makes urea but does not remove it from the body", "Stomach": "digests food"}, "Page 338")
idea("easy", EO, "What are the excretory organs of **insects**?", "Malpighian tubules",
     "These thin tubes open into the **gut**.",
     {"Nephridia": "are found in the earthworm", "Flame cells": "are found in flatworms", "Kidneys": "are found in vertebrates"}, "Page 338")
idea("easy", KI, "Which tube carries urine from the **kidney to the bladder**?", "Ureter",
     "There is one **ureter** from each kidney.",
     {"Urethra": "carries urine from the bladder to the outside", "Trachea": "carries air to the lungs", "Renal vein": "carries blood away from the kidney"}, "Page 338")
idea("easy", EO, "Which waste do the **lungs** remove from the body?", "Carbon dioxide",
     "They also give out **water vapour**.",
     {"Urea": "is removed by the kidneys and, a little, by the skin", "Bile": "is made in the liver and enters the gut", "Salt": "is lost in urine and sweat"}, "Page 340")
idea("easy", EO, "Which are the excretory organs of the **earthworm**?", "Nephridia",
     "There is a pair of **nephridia** in most of its segments.",
     {"Malpighian tubules": "are found in insects", "Flame cells": "are found in flatworms", "Contractile vacuoles": "are found in *Amoeba* and *Paramecium*"}, "Page 337")
idea("easy", EP, "Which gas is an excretory product of green plants in **bright light**?", "Oxygen",
     "It is a by-product of **photosynthesis**.",
     {"Nitrogen": "is not produced by plants", "Carbon monoxide": "is not produced in photosynthesis", "Ammonia": "is not given out by leaves in light"}, "Page 332; WAEC syllabus, Section A")
idea("easy", KI, "What is the tiny unit that **makes urine** in the kidney called?", "Nephron",
     "Each kidney has about a million **nephrons** (urinary tubules).",
     {"Neurone": "is a nerve cell", "Alveolus": "is an air sac in the lung", "Villus": "is a finger-like fold in the small intestine"}, "Page 338")

# ======================= MEDIUM =======================
idea("medium", KI, "In which part of the nephron is blood **filtered**?", "Bowman's capsule",
     "Blood in the **glomerulus** is under high pressure, so water and small molecules pass into the capsule.",
     {"Loop of Henle": "takes back water and salts", "Collecting duct": "carries urine to the pelvis of the kidney", "Ureter": "carries urine to the bladder"}, "Page 339")
idea("medium", KI, "Which substance is **normally absent** from human urine?", "Glucose",
     "All of the **glucose** that is filtered is taken back into the blood.",
     {"Urea": "is the main waste in urine", "Water": "makes up about 95% of urine", "Sodium chloride": "is present in small amounts"}, "Page 340")
idea("medium", KI, "What is meant by **selective reabsorption**?", "Useful substances are taken back into the blood",
     "**Glucose, amino acids**, some salts and most of the water return to the blood.",
     {"All the wastes are taken back into the blood": "is wrong because wastes stay in the tubule", "Blood cells are pushed into the tubule": "is wrong because cells are too large to pass", "Urine is stored until it is passed out": "is the work of the bladder"}, "Page 340")
idea("medium", EO, "Where is **urea** made in the body?", "Liver",
     "Excess **amino acids** are broken down there. This is deamination.",
     {"Kidney": "removes urea from the blood", "Bladder": "stores urine", "Lung": "removes carbon dioxide"}, "Pages 295 and 335")
idea("medium", KI, "Why do people pass **less urine** on a hot day?", "They lose more water as sweat",
     "The kidneys take back more **water** to keep the blood at the right concentration.",
     {"Their kidneys stop working": "is wrong because the kidneys work all the time", "They make no urea in hot weather": "is wrong because urea is still made", "Their bladder becomes larger": "is not the reason"}, "Pages 340 and 383-385")
idea("medium", EO, "Why do birds and insects excrete **uric acid**?", "It needs very little water to remove it",
     "Uric acid does not **dissolve** easily and leaves as a paste or solid.",
     {"It is a source of energy for them": "is wrong because it is a waste", "It dissolves quickly in water": "is true of ammonia and urea", "It is poisonous to their enemies": "is not the reason"}, "Pages 335 and 338")
idea("medium", KI, "Which **region** of the kidney contains the glomeruli?", "Cortex",
     "The **cortex** is the outer region. The loops of Henle dip into the inner medulla.",
     {"Medulla": "contains the loops of Henle and collecting ducts", "Pelvis": "collects the urine", "Pyramid tips": "are where the collecting ducts open"}, "Pages 338-339")
idea("medium", EP, "Which list contains only waste products **stored in plants**?", "Tannins, gums, resins",
     "Many of these are stored in the **bark** or in leaves that later fall off.",
     {"Urea, bile, sweat": "are produced by animals", "Starch, protein, oil": "are useful food stores", "Glucose, vitamins, water": "are useful substances"}, "Page 341; WAEC syllabus, Section A")
idea("medium", EP, "How do many trees get rid of some wastes **all at once**?", "By shedding their old leaves",
     "The wastes are stored in the **leaves** and are lost when they fall.",
     {"By passing urine through the roots": "is wrong because plants make no urine", "By breathing out through the flowers": "is wrong because plants do not breathe", "By sending them to the kidneys": "is wrong because plants have no kidneys"}, "Page 341; WAEC syllabus, Section A")
idea("medium", EO, "Which row matches the animal with its excretory structure?", "Flatworm - flame cells",
     "The beating of the **flagella** in a flame cell looks like a flickering flame.",
     {"Earthworm - Malpighian tubules": "is wrong because the earthworm has nephridia", "Cockroach - nephridia": "is wrong because insects have Malpighian tubules", "Lizard - contractile vacuole": "is wrong because vertebrates have kidneys"}, "Pages 336-338")
idea("medium", KI, "Which vessel brings blood **rich in urea** to the kidney?", "Renal artery",
     "The blood in the **renal vein** has less urea because the kidney has removed much of it.",
     {"Renal vein": "takes cleaned blood away", "Hepatic portal vein": "takes blood from the gut to the liver", "Pulmonary vein": "takes blood from the lungs to the heart"}, "Page 338")

# ======================= HARD =======================
idea("hard", KI, """The table shows three fluids from the kidney.

| Substance | Plasma (%) | Filtrate (%) | Urine (%) |
|---|---|---|---|
| Protein | 8 | 0 | 0 |
| Glucose | 0.1 | 0.1 | 0 |
| Urea | 0.03 | 0.03 | 2 |

Why is **protein** absent from the filtrate?""", "Its molecules are too large to be filtered",
     "Only **small** molecules pass from the glomerulus into the capsule.",
     {"It is all taken back into the blood": "is true of glucose, which does reach the filtrate", "It is changed to urea in the capsule": "is wrong because urea is made in the liver", "It is not found in blood": "is wrong because plasma has 8% protein"}, "Pages 339-340")
calc("hard", KI, "The kidneys filter **180 litres** a day but produce only **1.5 litres** of urine. About what percentage of the filtrate is **taken back**?", "99.2%",
     "Taken back = $180 - 1.5 = 178.5$ litres. Percentage = $\\dfrac{178.5}{180} \\times 100 \\approx 99.2\\%$.",
     {"0.8%": (Q(F(15, 1800) * 100, "%"), "gives the percentage that becomes urine"), "98.5%": (Q(F(985, 10), "%"), "takes 1.5 from 100"), "120%": (Q(F(1800, 15), "%"), "divides 180 by 1.5")}, Q(F(1785, 1800) * 100, "%"), rounded=True)
idea("hard", KI, "Sugar is found in a person's **urine** several times. Which condition does this suggest?", "Diabetes",
     "There is so much **glucose** in the blood that the kidneys cannot take it all back. Lack of insulin is a common cause.",
     {"Anaemia": "is a shortage of red blood cells or haemoglobin", "Malaria": "is caused by a blood parasite", "Goitre": "is caused by lack of iodine"}, "Pages 294 and 340")
idea("hard", KI, "When the body is short of water, the **hormone ADH** is released. What does it do?", "Makes the kidney tubules take back more water",
     "The urine becomes **small in volume and concentrated**.",
     {"Makes the glomerulus filter more blood": "would increase the urine", "Makes the liver store more glucose": "is the work of insulin", "Makes the bladder larger": "is not what it does"}, "Pages 383-385; JAMB syllabus, Section B")
idea("hard", EO, "Desert mammals have very **long loops of Henle**. How does this help them?", "More water is taken back, so the urine is very concentrated",
     "They lose very little **water** and can live with little or no drinking.",
     {"More urea is kept in the blood for energy": "is wrong because urea is a waste", "More water is passed out to cool the body": "is wrong because they must save water", "More blood is made in the kidney": "is wrong because blood cells are made in bone marrow"}, "Pages 339-340 and 363")
idea("hard", KI, "A patient's kidneys have failed. In a **kidney machine**, the blood flows past a thin membrane with a special fluid on the other side. Why must this fluid contain **glucose** at the same level as normal blood?", "So that glucose does not diffuse out of the blood",
     "There is no **net** movement of a substance when it is equal on both sides. Urea is left out of the fluid so that it does diffuse out.",
     {"So that glucose pushes urea into the blood": "is the opposite of what is needed", "So that the membrane is fed": "is wrong because the membrane is not alive", "So that the blood clots faster": "would be dangerous"}, "Pages 339-340; WAEC syllabus, Section A")
idea("hard", EO, "*Amoeba* excretes **ammonia** but humans excrete **urea**. What is the best explanation?", "Ammonia is very poisonous and needs much water to remove it",
     "*Amoeba* is surrounded by **water**, which carries the ammonia away at once.",
     {"Humans do not produce any nitrogen waste": "is wrong because urea contains nitrogen", "Urea is more poisonous than ammonia": "is the wrong way round", "Ammonia contains no nitrogen": "is wrong because it does"}, "Pages 335-337")

paper.write(sys.argv[1])
