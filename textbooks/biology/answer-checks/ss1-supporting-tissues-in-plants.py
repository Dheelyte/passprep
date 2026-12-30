r"""SS1 Supporting tissues in plants questions (Modern Biology, Chapter 12, pages 270-276).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss1-supporting-tissues-in-plants.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Support and Movement")
calc, idea = paper.calc, paper.idea

ST = "Supporting tissues in plants"

# ======================= EASY =======================
idea("easy", ST, "Which plant tissue makes up **wood**?", "Xylem",
     "**Xylem** carries water and also supports the plant.",
     {"Phloem": "carries manufactured food", "Epidermis": "is the outer covering of young parts", "Collenchyma": "supports young stems but does not form wood"}, "Page 274")
idea("easy", ST, "Why do plants need **supporting tissues**?", "To stay upright and hold out their leaves",
     "The leaves can then catch enough **sunlight**.",
     {"To move from place to place": "is wrong because plants stay in one place", "To digest their food": "is not a function of supporting tissue", "To produce pollen grains": "is the work of the flower"}, "Page 270")
idea("easy", ST, "Which hard substance is laid down in the walls of **xylem** and **sclerenchyma** cells?", "Lignin",
     "**Lignin** makes the walls hard and strong.",
     {"Chitin": "is found in arthropods and fungi", "Keratin": "is found in hair and nails", "Starch": "is a stored food"}, "Page 274")
idea("easy", ST, "Which tissue is made of **thin-walled living cells** that support the plant when they are full of water?", "Parenchyma",
     "**Turgid** parenchyma cells press against one another and make the part firm.",
     {"Sclerenchyma": "is made of dead cells with thick walls", "Xylem vessels": "are dead tubes", "Cork": "is a dead protective tissue"}, "Pages 272-273")
idea("easy", ST, "What is the main material of a **plant cell wall**?", "Cellulose",
     "**Cellulose** forms tiny, strong fibres.",
     {"Protein": "is the main material of muscle", "Calcium phosphate": "is found in bone", "Fat": "is a stored food"}, "Page 274")
idea("easy", ST, "What is the outermost layer of a **young stem** called?", "Epidermis",
     "The **epidermis** is one cell thick and is covered by a waterproof cuticle.",
     {"Pith": "is at the centre of the stem", "Cambium": "lies between the xylem and the phloem", "Endodermis": "is the innermost layer of the cortex"}, "Page 272")
idea("easy", ST, "Which useful material is made from **plant fibres**?", "Rope",
     "Long **sclerenchyma** fibres from plants such as sisal and jute are used for ropes and sacks.",
     {"Leather": "is made from animal skin", "Silk": "is made by the silkworm", "Wool": "is the hair of sheep"}, "Page 275")
idea("easy", ST, "How are the vascular bundles arranged in a **dicotyledon stem**?", "In a ring",
     "In a dicotyledon the bundles form one **ring** around the pith.",
     {"Scattered": "describes a monocotyledon stem", "In a cross at the centre": "is wrong because this is seen in many dicotyledon roots", "In a single straight line": "is not seen in stems"}, "Pages 272-273")

# ======================= MEDIUM =======================
idea("medium", ST, "Where is the wall of a **collenchyma** cell thickest?", "At the corners",
     "Extra **cellulose** is laid down there. This gives support but still lets the young part grow and bend.",
     {"At the top only": "is not where the thickening is", "All round, with lignin": "describes sclerenchyma", "It has no wall": "is wrong because all plant cells have a wall"}, "Page 274")
idea("medium", ST, "Which statement about **sclerenchyma** is correct?", "Its mature cells are dead and lignified",
     "The thick walls remain after the **living contents** have gone.",
     {"Its cells are full of chloroplasts": "describes the palisade tissue of a leaf", "Its cells divide to make new tissue": "describes meristems", "Its cells have thin cellulose walls": "describes parenchyma"}, "Page 274")
idea("medium", ST, "The gritty feel of a **pear or guava** is caused by which cells?", "Stone cells",
     "**Stone cells**, or sclereids, are short sclerenchyma cells with very thick walls.",
     {"Guard cells": "control the stomata", "Sieve tubes": "carry food in the phloem", "Root hair cells": "absorb water from the soil"}, "Page 274")
idea("medium", ST, "Which two tissues give the main support to a **young, soft stem**?", "Turgid parenchyma and collenchyma",
     "Both are **living** tissues, and they allow the stem to keep growing.",
     {"Phloem and epidermis": "are mainly for transport and protection", "Cork and wood": "are found in old, woody stems", "Cambium and pith hairs": "are not the main supporting tissues"}, "Pages 272-274")
idea("medium", ST, "Which tissue gives the main support to the trunk of a **mahogany tree**?", "Secondary xylem",
     "New **xylem** is added each year by the cambium and forms the wood.",
     {"Turgid parenchyma": "supports soft plants", "Collenchyma": "supports young stems and leaf stalks", "Phloem": "is soft and carries food"}, "Pages 272 and 274")
idea("medium", ST, "Which is a **difference** between the roots and stems of dicotyledons?", "Xylem is at the centre of the root but in a ring in the stem",
     "A central core helps the root to resist **pulling**. A ring helps the stem to resist **bending**.",
     {"Roots have a thick cuticle and stems have none": "is wrong because the stem has the cuticle", "Roots have no phloem but stems have it": "is wrong because both have phloem", "Roots have no cortex but stems have one": "is wrong because both have a cortex"}, "Pages 270-272")
idea("medium", ST, "What happens to a soft plant such as **waterleaf** when its cells lose much water?", "It wilts",
     "Its support depends on **turgor**, so it droops when the cells become flaccid.",
     {"It becomes woody": "is wrong because losing water does not form wood", "It grows taller": "is wrong because growth needs water", "It becomes firmer": "is what happens when the cells take in water"}, "Pages 273 and 275")
idea("medium", ST, "Which cells make up **xylem** tissue?", "Vessels, tracheids, fibres and parenchyma",
     "**Vessels and tracheids** carry water. Fibres give extra strength.",
     {"Sieve tubes and companion cells": "make up phloem", "Guard cells and epidermal cells": "are found on the surface of leaves", "Root hairs and root cap cells": "are parts of the root tip"}, "Page 274")
idea("medium", ST, "Which feature is found in a **dicotyledon** stem but not in a monocotyledon stem?", "Cambium",
     "The **cambium** lets the stem grow thicker.",
     {"Xylem": "is found in both", "Phloem": "is found in both", "Epidermis": "is found in both"}, "Page 272")
idea("medium", ST, "In a leaf, which part acts as a **framework** that supports the blade?", "Veins",
     "**Veins** contain xylem and sclerenchyma. They keep the leaf flat and also carry water and food.",
     {"Stomata": "let gases in and out", "Palisade cells": "carry out photosynthesis", "Cuticle": "reduces the loss of water"}, "Pages 272-273")
idea("medium", ST, "What is the layer that **cements** the walls of neighbouring plant cells together?", "Middle lamella",
     "The **middle lamella** is made mostly of calcium pectate.",
     {"Plasma membrane": "surrounds the cytoplasm of each cell", "Cuticle": "is a waxy layer on the outside of leaves and stems", "Endodermis": "is a layer of cells, not a cement"}, "Page 274")

# ======================= HARD =======================
idea("hard", ST, "Why is **collenchyma** better than sclerenchyma for supporting a part that is still growing?", "Its walls can stretch as the cells lengthen",
     "Collenchyma is living and has no **lignin**. Lignified walls are stiff and cannot grow.",
     {"Its walls are thicker and harder": "is wrong because sclerenchyma is harder", "Its cells are dead and empty": "describes sclerenchyma", "Its cells carry water to the tip": "is the work of xylem"}, "Page 274")
idea("hard", ST, """A student compared three tissues.

| Tissue | Living? | Walls |
|---|---|---|
| P | Yes | Thin all round |
| Q | Yes | Thick at the corners |
| R | No | Thick and lignified |

Which list gives **P, Q and R** in order?""", "Parenchyma, collenchyma, sclerenchyma",
     "Only **sclerenchyma** is dead with lignified walls, and only **collenchyma** has thick corners.",
     {"Collenchyma, parenchyma, sclerenchyma": "is wrong because parenchyma has thin walls all round", "Sclerenchyma, collenchyma, parenchyma": "is wrong because sclerenchyma is dead", "Parenchyma, sclerenchyma, collenchyma": "is wrong because Q is living"}, "Pages 272-274")
idea("hard", ST, "A section of a plant part shows a central star of **xylem**, with phloem between its arms and no pith. What is it?", "A dicotyledon root",
     "In most **dicotyledon roots** the xylem fills the centre.",
     {"A dicotyledon stem": "has a ring of bundles around a pith", "A monocotyledon stem": "has scattered bundles", "A monocotyledon root": "has many xylem groups around a large pith"}, "Pages 271-273")
idea("hard", ST, "Why does a mature **maize** stem not become as thick as a mango stem, however old it is?", "It has no cambium to form new xylem",
     "Without **secondary growth**, the stem cannot add wood.",
     {"It has no xylem at all": "is wrong because its bundles contain xylem", "It gets too little sunlight": "is wrong because maize grows in full sun", "Its cells cannot become turgid": "is wrong because they can"}, "Page 272")
idea("hard", ST, "Fibres are found near the **outside** of many stems. How does this help the plant?", "It makes the stem better at resisting bending by wind",
     "A **hollow cylinder** of strong tissue resists bending better than a solid core of the same mass.",
     {"It lets more light reach the pith": "is wrong because the pith does not need light", "It helps the stem to take in water": "is wrong because water is taken in by the roots", "It stops the leaves from falling": "is wrong because this does not depend on stem fibres"}, "Pages 270-272 and 275")
idea("hard", ST, "A strip is cut from the stalk of a soft plant and put in **water**. It curls with the outer skin on the inside of the curve. Why?", "The inner cells take in water and lengthen more than the skin",
     "The inner **parenchyma** has thin walls and swells. The thick outer walls and cuticle stretch very little.",
     {"The inner cells lose water and shrink": "is wrong because water enters the cells", "The skin takes in most of the water": "would make it curl the other way", "The lignin in the pith dissolves": "is wrong because lignin does not dissolve in water"}, "Pages 272-275")
idea("hard", ST, "Why can a dead **xylem vessel** still support a tree?", "Its strength comes from its lignified walls",
     "It does not depend on **turgor**, so a tree stands even when it is short of water.",
     {"Its cytoplasm hardens when it dies": "is wrong because the contents disappear", "Its cells go on dividing": "is wrong because dead cells cannot divide", "It is filled with hard starch": "is wrong because the vessel is an empty tube that carries water"}, "Pages 274-275")

paper.write(sys.argv[1])
