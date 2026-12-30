r"""SS1 Classification, Monera, Protista and Fungi questions (Modern Biology, Chapter 2, pages 9-14 and 34).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss1-classification-monera-protista-and-fungi.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Classification of Living Things")
calc, idea = paper.calc, paper.idea

PC, VM, PR, FU = "Principles of classification", "Viruses and Monera", "Protista", "Fungi"

# ======================= EASY =======================
idea("easy", PC, "What is the **smallest** unit of classification?", "Species",
     "Members of a **species** are very alike and can mate to produce fertile young.",
     {"Genus": "is a group of closely related species", "Family": "is a group of related genera", "Kingdom": "is the largest group"}, "Page 9")
idea("easy", PC, "What is the scientific name of **human beings**?", "*Homo sapiens*",
     "The first word is the **genus** (*Homo*) and the second is the **species** (*sapiens*).",
     {"*Zea mays*": "is the maize plant", "*Loxodonta africana*": "is the African elephant", "*Homo erectus*": "is an extinct relative of modern humans"}, "Page 10")
idea("easy", PC, "How many **kingdoms** do most biologists use to group living things?", "Five",
     "They are **Monera, Protista, Fungi, Plantae and Animalia**.",
     {"Two": "was the early system, with only plants and animals", "Three": "leaves out two of the kingdoms", "Seven": "is the usual number of levels from kingdom to species"}, "Page 11")
idea("easy", VM, "To which kingdom do **bacteria** belong?", "Monera",
     "Bacteria are simple, single-celled organisms with no true nucleus, so they belong to **Monera**.",
     {"Protista": "contains single-celled organisms that have a true nucleus", "Fungi": "contains moulds, yeasts and mushrooms", "Plantae": "contains many-celled green plants"}, "Page 12")
idea("easy", PR, "What does ***Amoeba*** use for movement?", "Pseudopodia",
     "*Amoeba* pushes out its cytoplasm to form **pseudopodia**, or false feet.",
     {"Cilia": "are used by *Paramecium*", "Flagella": "are used by *Euglena*", "Tentacles": "are used by *Hydra* to catch food"}, "Page 13")
idea("easy", FU, "What is the **cell wall** of most fungi made of?", "Chitin",
     "**Chitin** is a tough material that contains nitrogen. It is also found in the outer covering of insects.",
     {"Cellulose": "is the main material of plant cell walls", "Starch": "is a food stored by plants", "Keratin": "is found in hair, nails and feathers"}, "Page 14")
idea("easy", FU, "What are the thread-like structures that make up the body of a **bread mould** called?", "Hyphae",
     "Many branching **hyphae** together form a network called the mycelium.",
     {"Rhizomes": "are underground stems of plants such as ferns and ginger", "Flagella": "are whip-like structures used for swimming", "Veins": "are found in leaves and in animals"}, "Page 14")
idea("easy", VM, "What are rod-shaped bacteria called?", "Bacilli",
     "A single rod-shaped bacterium is a **bacillus**.",
     {"Cocci": "are round bacteria", "Spirochaetes": "are spiral bacteria", "Vibrios": "are comma-shaped bacteria"}, "Page 12")

# ======================= MEDIUM =======================
idea("medium", PC, "Which is the correct order of groups, from the **largest** to the smallest?", "Kingdom, phylum, class, order, family, genus, species",
     "Going down the list, each group has **fewer** kinds of organisms, and they are more alike.",
     {"Kingdom, class, phylum, order, family, genus, species": "puts class before phylum", "Kingdom, phylum, order, class, family, genus, species": "puts order before class",
      "Species, genus, family, order, class, phylum, kingdom": "runs from the smallest to the largest"}, "Page 9")
idea("medium", PC, "Which part of a scientific name begins with a **capital letter**?", "Only the genus",
     "In *Zea mays*, *Zea* is the **genus** and *mays* is the species. Both words are printed in italics.",
     {"Only the species": "is wrong because the species always begins with a small letter", "Both the genus and the species": "is wrong because the species begins with a small letter",
      "Neither the genus nor the species": "is wrong because the genus needs a capital letter"}, "Page 10")
idea("medium", PC, "Two animals belong to the same **family**. Which other group must they share?", "Order",
     "Animals in the same family are also in all the **larger** groups above it: order, class, phylum and kingdom.",
     {"Genus": "is smaller than a family, so they may differ in genus", "Species": "is the smallest group, so they may be different species", "Population": "is a group living in one place, not a level of classification"}, "Page 9")
idea("medium", VM, "Which feature makes bacteria **prokaryotes**?", "Their genetic material is not inside a nucleus",
     "A prokaryotic cell has no nuclear membrane. Its **chromosome** lies free in the cytoplasm.",
     {"They have a cell wall": "is also true of plants and fungi, which are eukaryotes", "They are made of one cell": "is also true of *Amoeba*, which is a eukaryote",
      "They can cause diseases": "is also true of some fungi and protists"}, "Pages 11-12")
idea("medium", VM, "What is a **virus** made of?", "Nucleic acid inside a protein coat",
     "A virus has no cytoplasm, no membrane-bound organelles and no cell structure. It is just **DNA or RNA** in a coat.",
     {"A cell with a nucleus and a wall": "describes a plant or fungal cell", "A cell without a true nucleus": "describes a bacterium", "Many cells joined in a thread": "describes an organism such as *Spirogyra*"}, "Page 11")
idea("medium", VM, "How do **blue-green algae** (cyanobacteria) feed?", "They make their food by photosynthesis",
     "They contain **chlorophyll**, but it is spread in the cytoplasm because they have no chloroplasts.",
     {"They feed on dead plants and animals": "describes saprophytes", "They swallow smaller organisms": "describes *Amoeba*", "They live as parasites in animals": "is wrong because they can make their own food"}, "Page 12")
idea("medium", PR, "Which feature of ***Euglena*** is animal-like?", "It has no cellulose cell wall",
     "*Euglena* has a flexible **pellicle** instead of a cell wall. It also swims with a flagellum.",
     {"It has chloroplasts": "is a plant-like feature", "It can make its own food": "is a plant-like feature", "It has a nucleus": "is true of both plant and animal cells"}, "Page 13")
idea("medium", PR, "Which of these protists is a **parasite**?", "*Plasmodium*",
     "***Plasmodium*** lives in human blood and liver cells and causes malaria.",
     {"*Chlamydomonas*": "makes its own food by photosynthesis", "*Paramecium*": "lives freely in water and feeds on bacteria", "*Euglena*": "lives freely in ponds and can photosynthesise"}, "Page 13")
idea("medium", PR, "*Paramecium* moves by means of", "cilia",
     "Its body is covered with many short, hair-like **cilia** that beat together.",
     {"a flagellum": "is used by *Euglena* and *Trypanosoma*", "false feet": "are used by *Amoeba*", "bristles": "help an earthworm to move"}, "Page 13")
idea("medium", FU, "Why are fungi **not** classified as plants?", "They have no chlorophyll",
     "Without **chlorophyll**, fungi cannot make their own food. They live on dead matter or on other living things.",
     {"They have cell walls": "is a feature that plants also have", "They cannot move about": "is also true of plants", "They produce spores": "is also true of mosses and ferns"}, "Page 14")
idea("medium", FU, "Which fungus is made of **single cells**?", "Yeast",
     "**Yeast** cells are oval and usually reproduce by budding.",
     {"*Rhizopus*": "is a mould made of branching hyphae", "Mushroom": "is made of many hyphae packed together", "*Penicillium*": "is a mould made of hyphae"}, "Page 14")

# ======================= HARD =======================
idea("hard", VM, "Why are viruses said to be on the **borderline** between living and non-living things?", "They reproduce only inside living cells",
     "Outside a cell a virus can form **crystals** and shows no life process. Inside a host cell it multiplies.",
     {"They respire but do not feed": "is wrong because viruses do not respire", "They move but do not reproduce": "is wrong because viruses do multiply inside cells",
      "They have cells but no nucleus": "is wrong because viruses have no cell structure"}, "Page 11")
idea("hard", PC, "What is the **main benefit** of scientific names over common names?", "Each kind of organism has one name used worldwide",
     "One plant may have many **common names** in different languages, but it has only one scientific name.",
     {"They are shorter and easier to say": "is often not true", "They tell you where the organism lives": "is true of only a few names", "They never need to be changed": "is wrong because names change when new facts are found"}, "Page 10")
idea("hard", PC, """Use this key to identify an animal with **moist, bare skin**.

1. Has hair: mammal. No hair: go to 2.
2. Has feathers: bird. No feathers: go to 3.
3. Has fins: fish. No fins: go to 4.
4. Has dry scales: reptile. Has moist, bare skin: ?""", "Amphibian",
     "Toads and frogs have **moist, bare skin** and no hair, feathers or fins.",
     {"Reptile": "has dry scales", "Fish": "has fins and is found at step 3", "Mammal": "has hair and is found at step 1"}, "Page 34")
idea("hard", PR, "A single-celled organism has a true nucleus, chloroplasts and a **cellulose cell wall**. Which is it most likely to be?", "*Chlamydomonas*",
     "It is a **plant-like** protist. It swims with two flagella and makes its own food.",
     {"*Euglena*": "has chloroplasts but no cell wall", "*Nostoc*": "is a blue-green alga, with no true nucleus or chloroplasts", "*Amoeba*": "has neither chloroplasts nor a cell wall"}, "Page 13")
idea("hard", FU, "In bread mould, which structure **grows down** into the bread and absorbs food?", "Rhizoid",
     "**Rhizoids** give out enzymes, then take in the digested food. They also hold the mould in place.",
     {"Stolon": "is the horizontal hypha that spreads over the surface", "Sporangium": "is the case that holds the spores", "Sporangiophore": "is the upright hypha that carries the sporangium"}, "Page 14")
idea("hard", FU, "A mushroom is found growing on a dead log. Which term describes the way it **feeds**?", "Saprophytic",
     "A **saprophyte** gives out enzymes that digest dead matter, then absorbs the products.",
     {"Parasitic": "feeding is on a living host, but the log is dead", "Autotrophic": "organisms make their own food", "Holozoic": "feeding means taking in solid food and digesting it inside the body"}, "Pages 13-14")
calc("hard", VM, "A bacterium divides into two every **20 minutes**. How many bacteria will there be after 2 hours, starting from one?", "64",
     "There are $120 \\div 20 = 6$ divisions, so the number is $2^6 = 64$.",
     {"12": (2 * 6, "multiplies 2 by 6 instead of doubling 6 times"), "32": (2 ** 5, "counts only 5 divisions"), "128": (2 ** 7, "counts 7 divisions")}, 2 ** (120 // 20))

paper.write(sys.argv[1])
