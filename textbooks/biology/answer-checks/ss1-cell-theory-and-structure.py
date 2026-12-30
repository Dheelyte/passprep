r"""SS1 Cell theory and cell structure questions (Modern Biology, Chapter 10, pages 213-225).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss1-cell-theory-and-structure.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Cell Biology")
calc, idea = paper.calc, paper.idea

CT, CS = "Cell theory and forms of cells", "Cell structure and organelles"
LO = "Concept of Living Things / Levels of organisation"

# ======================= EASY =======================
idea("easy", CT, "Who first used the word **cell** after looking at a thin slice of cork?", "Robert Hooke",
     "In 1665 **Hooke** published drawings of the small boxes he saw in cork. He was looking at the walls of dead cells.",
     {"Theodor Schwann": "showed later that animals are made of cells", "Matthias Schleiden": "showed later that plants are made of cells", "Charles Darwin": "is known for the theory of evolution"}, "Page 221")
idea("easy", CS, "Which part of a cell **controls** all its activities?", "Nucleus",
     "The **nucleus** contains the chromosomes, which carry the instructions of the cell.",
     {"Vacuole": "stores cell sap", "Cell wall": "supports and protects a plant cell", "Cytoplasm": "is where many reactions take place, under the control of the nucleus"}, "Page 222")
idea("easy", CS, "Which organelle is known as the **power-house** of the cell?", "Mitochondrion",
     "Energy is released from food by aerobic respiration in the **mitochondria**.",
     {"Ribosome": "makes proteins", "Lysosome": "contains digestive enzymes", "Chloroplast": "makes food in green plant cells"}, "Page 223")
idea("easy", CS, "Where in the cell are **proteins** made?", "Ribosomes",
     "**Ribosomes** join amino acids to form proteins.",
     {"Vacuoles": "store water, food and wastes", "Centrioles": "take part in the division of animal cells", "Lysosomes": "break substances down"}, "Page 223")
idea("easy", CT, "Which organism exists as a single, **free-living** cell?", "*Paramecium*",
     "One cell of ***Paramecium*** carries out all the life processes.",
     {"*Volvox*": "is a colony of many cells", "*Spirogyra*": "is a filament of cells", "*Hydra*": "is made of many cells arranged in tissues"}, "Pages 213-214")
idea("easy", CT, "***Volvox*** is an example of which form of living cells?", "A colony",
     "Many similar cells are joined to form a hollow ball, or **colony**.",
     {"A filament": "is a thread of cells, as in *Spirogyra*", "A tissue": "is a group of similar cells inside a larger organism", "A single cell": "describes *Amoeba*"}, "Pages 215-216")
idea("easy", CS, "Which structure lets some substances **into and out of** a cell but keeps others out?", "Cell membrane",
     "The **cell membrane** is selectively permeable.",
     {"Cell wall": "lets nearly all dissolved substances pass through", "Nucleolus": "is found inside the nucleus", "Chromosome": "carries hereditary information"}, "Page 222")
idea("easy", CS, "Which part of the microscope is the specimen slide **placed on**?", "Stage",
     "The slide is clipped to the **stage**, over the hole that lets light through.",
     {"Eyepiece": "is the lens you look through", "Mirror": "sends light up through the specimen", "Nosepiece": "holds the objective lenses"}, "Page 219")

# ======================= MEDIUM =======================
idea("medium", CT, "Which statement is part of the **cell theory**?", "All cells come from cells that already exist",
     "The theory also says that all living things are made of cells, and that the cell is the **basic unit** of life.",
     {"All cells have a cell wall": "is wrong because animal cells have none", "All cells contain chloroplasts": "is true only of the green cells of plants and some protists", "Cells can form from non-living matter": "is the opposite of what the theory says"}, "Page 221")
idea("medium", CT, "What did **Schleiden and Schwann** conclude in the 1830s?", "Plants and animals are all made of cells",
     "Schleiden studied **plants** and Schwann studied **animals**.",
     {"Cells contain DNA": "was discovered much later", "Only plants are made of cells": "is wrong because Schwann showed that animals are too", "Cells arise only from other cells": "was stated by Virchow in 1855"}, "Page 221")
idea("medium", CS, "Which structures are found in a **plant cell** but not in an animal cell?", "Chloroplasts and a cell wall",
     "A plant cell also has a **large central vacuole**.",
     {"Ribosomes and mitochondria": "are found in both", "A nucleus and cytoplasm": "are found in both", "A cell membrane and centrioles": "is wrong because both have a membrane, and centrioles are found in animal cells"}, "Page 225")
idea("medium", CS, "Which structures are found in **animal** cells but not in the cells of flowering plants?", "Centrioles",
     "**Centrioles** help to form the spindle when an animal cell divides.",
     {"Mitochondria": "are found in both", "Golgi bodies": "are found in both", "Ribosomes": "are found in both"}, "Page 225")
idea("medium", CS, "What is the function of the **Golgi apparatus**?", "It packs materials and sends them out of the cell",
     "It puts substances such as enzymes and hormones into small **vesicles**.",
     {"It releases energy from glucose": "is done by the mitochondria", "It absorbs light energy": "is done by the chloroplasts", "It carries hereditary information": "is done by the chromosomes"}, "Page 224")
idea("medium", CS, "Which organelle contains enzymes that **digest** worn-out parts of a cell?", "Lysosome",
     "**Lysosomes** break down worn-out organelles and some harmful bacteria.",
     {"Ribosome": "builds proteins", "Nucleolus": "helps to make ribosomes", "Chloroplast": "carries out photosynthesis"}, "Page 224")
idea("medium", CS, "Which cells would you expect to contain the **most mitochondria**?", "Muscle cells",
     "**Muscle** cells need a great deal of energy for contraction.",
     {"Cells on the surface of the skin": "are dead", "Onion skin cells": "are not very active", "Mature red blood cells": "have no mitochondria in mammals"}, "Page 223")
calc("medium", CS, "A microscope has a ×10 eyepiece and a ×40 objective. What is its **total magnification**?", "×400",
     "Multiply the two powers: $10 \\times 40 = 400$.",
     {"×50": ("×50", "adds the powers instead of multiplying"), "×4": ("×4", "divides 40 by 10"), "×40": ("×40", "leaves out the eyepiece")}, "×400")
idea("medium", CS, "Which stain is commonly put on **cheek cells** to make the nucleus easier to see?", "Methylene blue",
     "The **nucleus** takes up more of the dye than the rest of the cell does.",
     {"Benedict's solution": "is used to test for reducing sugars", "Lime water": "is used to test for carbon dioxide", "Sudan III": "is used to test for fats"}, "Page 225")
idea("medium", CS, "What is the work of the **endoplasmic reticulum**?", "Transporting materials within the cell",
     "It is a system of **membranes and channels** that runs through the cytoplasm.",
     {"Controlling cell division": "is done by the nucleus", "Digesting bacteria": "is done by the lysosomes", "Trapping sunlight": "is done by the chloroplasts"}, "Page 223")
idea("medium", LO, "Epidermis, xylem and phloem are examples of **plant**", "tissues",
     "Each **tissue** does a particular job, such as protection or transport.",
     {"cells": "are the units that make up a tissue", "organs": "are made of several tissues, for example a leaf", "systems": "are made of several organs"}, "Page 217")

# ======================= HARD =======================
idea("hard", CS, "A cell has ribosomes, a cell wall and DNA that is **not enclosed** in a membrane. What kind of cell is it?", "A bacterial cell",
     "A cell without a true nucleus is **prokaryotic**. Bacteria and blue-green algae have such cells.",
     {"A leaf cell": "has a true nucleus and chloroplasts", "A cheek cell": "has a true nucleus and no cell wall", "A yeast cell": "has a cell wall, but also a true nucleus"}, "Page 222")
idea("hard", CS, "Which sequence shows how a protein is **made and sent out** of a gland cell?", "Ribosome, endoplasmic reticulum, Golgi apparatus, cell membrane",
     "The protein is built on a **ribosome**, carried by the endoplasmic reticulum, packed by the Golgi apparatus, and released at the membrane.",
     {"Golgi apparatus, ribosome, cell membrane, endoplasmic reticulum": "is wrong because packing comes after the protein is made", "Nucleus, mitochondrion, vacuole, cell membrane": "leaves out the ribosome, where proteins are made", "Cell membrane, Golgi apparatus, endoplasmic reticulum, ribosome": "runs backwards"}, "Pages 222-224")
calc("hard", CS, "A drawing of a cell is **60 mm** long. The real cell is **0.03 mm** long. What is the magnification of the drawing?", "×2,000",
     "Magnification = size of drawing ÷ real size = $60 \\div 0.03 = 2000$.",
     {"×1.8": ("×1.8", "multiplies 60 by 0.03"), "×200": ("×200", "uses 0.3 mm for the real size"), "×20,000": ("×20,000", "uses 0.003 mm for the real size")}, f"×{round(60 / 0.03):,}")
idea("hard", CT, "Why is *Spirogyra* called a **filament** and not a tissue?", "Each cell can live on its own",
     "The cells are **alike and independent**. A piece that breaks off can grow into a new filament.",
     {"Its cells have no nucleus": "is wrong because each cell has a nucleus", "Its cells do different jobs": "is wrong because the cells are all alike", "It has only one cell": "is wrong because a filament has many cells"}, "Page 217")
idea("hard", CS, "What would happen to a cell if its **nucleus** were removed?", "It would soon die and could not divide",
     "Without the nucleus, the cell has no **instructions** for making new proteins.",
     {"It would divide much faster": "is wrong because the chromosomes needed for division are gone", "It would change to a bacterium": "is wrong because a cell cannot change into another kind of organism", "It would live normally": "is wrong because the cell can no longer replace its enzymes"}, "Pages 222-223")
idea("hard", CT, "How does cell **specialisation** help a many-celled organism?", "Each kind of cell does its own job better",
     "This is called **division of labour**. A nerve cell, for example, is long so that it can carry messages.",
     {"Each cell can live on its own": "is wrong because specialised cells depend on one another", "All the cells become alike": "is the opposite of specialisation", "The cells no longer need food": "is wrong because every living cell needs food"}, "Page 218")
idea("hard", CS, "Why can **ribosomes** not be seen with a school light microscope?", "They are too small for it to show clearly",
     "A light microscope cannot separate points closer than about **200 nm**. Ribosomes are only about 20 nm wide, so an electron microscope is needed.",
     {"They are found only in dead cells": "is wrong because they are found in all living cells", "They cannot be stained with any dye": "is not the real limit, which is their size", "They move too fast to be seen": "is wrong because the problem is their size"}, "Pages 219 and 223")

paper.write(sys.argv[1])
