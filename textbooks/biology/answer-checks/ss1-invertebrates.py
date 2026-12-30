r"""SS1 Invertebrates questions (Modern Biology, Chapter 2, pages 21-27 and 40-41).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss1-invertebrates.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Classification of Living Things")
calc, idea = paper.calc, paper.idea

IN, LO = "Invertebrates", "Concept of Living Things / Levels of organisation"

# ======================= EASY =======================
idea("easy", IN, "What is an **invertebrate**?", "An animal without a backbone",
     "Worms, snails and insects are **invertebrates**.",
     {"An animal without a mouth": "is wrong because most invertebrates have a mouth", "An animal without blood": "is wrong because many invertebrates have blood", "An animal without legs": "is wrong because insects and spiders have legs"}, "Page 21")
idea("easy", IN, "How many **pairs of legs** does an insect have?", "Three",
     "An insect has six legs, one pair on each segment of the **thorax**.",
     {"Two": "is the number of pairs of limbs in most vertebrates", "Four": "is the number in spiders and other arachnids", "Five": "is the number of pairs of walking legs in a prawn or crab"}, "Page 26")
idea("easy", IN, "Which of these animals is an **arachnid**?", "Scorpion",
     "Spiders, **scorpions**, mites and ticks are arachnids. They have four pairs of walking legs.",
     {"Butterfly": "is an insect", "Millipede": "is a myriapod", "Crab": "is a crustacean"}, "Page 27")
idea("easy", IN, "To which phylum does the **earthworm** belong?", "Annelida",
     "**Annelids** are worms whose bodies are divided into many ring-like segments.",
     {"Nematoda": "contains roundworms, which have no segments", "Platyhelminthes": "contains flatworms", "Mollusca": "contains snails and oysters"}, "Page 24")
idea("easy", IN, "The **snail** belongs to which phylum?", "Mollusca",
     "**Molluscs** have a soft body without segments. Many have a shell.",
     {"Arthropoda": "contains animals with jointed legs", "Annelida": "contains segmented worms", "Echinodermata": "contains starfish and sea urchins"}, "Page 25")
idea("easy", IN, "Into which **three parts** is the body of an insect divided?", "Head, thorax and abdomen",
     "The **head** has the eyes and antennae, the **thorax** the legs and wings, and the **abdomen** most of the internal organs.",
     {"Head, trunk and tail": "describes a fish or a lizard", "Head, neck and trunk": "describes a mammal or bird", "Cephalothorax, abdomen and tail": "is wrong because insects have a separate head and thorax"}, "Page 26")
idea("easy", IN, "What does ***Hydra*** use to catch its food?", "Tentacles",
     "The **tentacles** have stinging cells that paralyse small animals.",
     {"Claws": "are used by crabs and scorpions", "False feet": "are used by *Amoeba*", "Fangs": "are used by spiders"}, "Page 23")
idea("easy", IN, "Which animal is a **flatworm**?", "Tapeworm",
     "The **tapeworm** has a flat, ribbon-like body and belongs to Platyhelminthes.",
     {"Earthworm": "is a segmented worm", "*Ascaris*": "is a roundworm", "Leech": "is an annelid, like the earthworm"}, "Page 23")

# ======================= MEDIUM =======================
idea("medium", IN, "What is the **exoskeleton** of an arthropod mainly made of?", "Chitin",
     "**Chitin** makes a hard outer cover that protects the body and reduces water loss.",
     {"Bone": "is found in the internal skeleton of vertebrates", "Cartilage": "is found inside vertebrates", "Cellulose": "is found in plant cell walls"}, "Page 25")
idea("medium", IN, "Why must an insect **moult** as it grows?", "Its exoskeleton cannot stretch",
     "The old hard cover is shed so that the body can get bigger. This is called **ecdysis**.",
     {"Its legs wear out": "is not the reason for moulting", "It needs to change its colour": "may happen after moulting, but is not the reason", "Its wings fall off": "is not true of growing insects"}, "Page 25")
idea("medium", IN, "How do **insects** take in oxygen?", "Through spiracles that lead to tracheae",
     "Air enters by the **spiracles** and travels along the tracheae to the tissues.",
     {"Through gills under the body": "is true of crustaceans", "Through the moist skin": "is true of the earthworm", "Through lungs in the thorax": "is true of mammals"}, "Page 26")
idea("medium", IN, "Which animals pass through **complete metamorphosis**?", "Butterfly and housefly",
     "Their stages are egg, **larva**, **pupa** and adult.",
     {"Cockroach and grasshopper": "have incomplete metamorphosis, with nymphs that look like small adults", "Spider and scorpion": "are arachnids and have no larva and pupa stages", "Snail and earthworm": "are not insects and have no pupa"}, "Page 26")
idea("medium", IN, "How does a **millipede** differ from a centipede?", "It has two pairs of legs on most segments",
     "A **centipede** has one pair on each segment. It also has poison claws, while a millipede is harmless.",
     {"It has poison claws for killing prey": "describes the centipede", "It has only three pairs of legs": "describes an insect", "It has wings on its thorax": "describes many insects"}, "Page 27")
idea("medium", IN, "Which kind of body **symmetry** does *Hydra* have?", "Radial",
     "Its body can be cut along the long axis in **many directions** to give two equal halves.",
     {"Bilateral": "bodies can be divided equally in only one direction", "Asymmetrical": "bodies cannot be divided into equal halves", "Segmental": "describes a body made of rings, not a kind of symmetry"}, "Pages 21 and 23")
idea("medium", IN, "In which way is a roundworm **more advanced** than a flatworm?", "Its gut has two openings",
     "A roundworm has a mouth and an **anus**, so food moves one way. A flatworm's gut has only one opening.",
     {"Its body is divided into segments": "describes annelids", "It has a backbone": "is true only of vertebrates", "It has jointed legs": "describes arthropods"}, "Page 24")
idea("medium", IN, "What are the **chaetae** of an earthworm used for?", "Gripping the soil during movement",
     "**Chaetae** are stiff bristles that anchor part of the body while the rest moves forward.",
     {"Taking in oxygen": "is done by the moist skin", "Forming the cocoon": "is done by the clitellum", "Detecting light": "is done by cells in the skin"}, "Page 24")
idea("medium", IN, "Which feature do prawns, spiders and butterflies all **share**?", "Jointed appendages",
     "They are all **arthropods**, a name that means jointed feet.",
     {"One pair of antennae": "is wrong because spiders have none and prawns have two pairs", "Wings": "are found only in insects", "Three body parts": "is true only of insects"}, "Page 25")
idea("medium", IN, "Which phylum contains only animals that live in the **sea** and have spiny skins and tube feet?", "Echinodermata",
     "Starfish and sea urchins are **echinoderms**. They move with tube feet.",
     {"Mollusca": "includes some land animals, such as the garden snail", "Coelenterata": "contains soft-bodied animals with stinging cells", "Porifera": "contains the sponges, which do not move about"}, "Page 27")
idea("medium", LO, "The body of a **sponge** is best described as", "a colony of cells without true tissues",
     "Sponge cells are **loosely arranged** and do not form tissues or organs.",
     {"a single cell with many nuclei": "is wrong because a sponge has many cells", "a body with organs and systems": "describes higher animals, such as the earthworm", "a filament of identical cells": "describes *Spirogyra*"}, "Pages 22 and 40")

# ======================= HARD =======================
idea("hard", IN, "An animal has a segmented body, a head joined to the thorax and **four pairs of walking legs**. Which animal could it be?", "Tick",
     "Four pairs of legs and a cephalothorax show that it is an **arachnid**.",
     {"Cockroach": "has three pairs of legs and a separate head", "Prawn": "has a cephalothorax, but five pairs of walking legs", "Centipede": "has one pair of legs on each segment"}, "Page 27")
idea("hard", IN, "What is one advantage of a **coelom** (true body cavity)?", "The gut can move separately from the body wall",
     "The fluid-filled space also gives room for **larger organs** and helps to carry materials.",
     {"The animal can breathe without oxygen": "is wrong because a coelom does not replace oxygen", "The body wall becomes solid": "describes animals without a coelom", "The animal no longer needs a gut": "is wrong because coelomate animals have a gut"}, "Page 22")
idea("hard", IN, "Which row lists the animals from the **simplest** body organisation to the most complex?", "Sponge, *Hydra*, tapeworm, earthworm",
     "The sponge has no tissues, *Hydra* has tissues, the tapeworm has organs, and the earthworm has a **coelom** and well-developed systems.",
     {"*Hydra*, sponge, earthworm, tapeworm": "puts *Hydra* before the simpler sponge", "Earthworm, tapeworm, *Hydra*, sponge": "runs from the most complex to the simplest", "Tapeworm, *Hydra*, sponge, earthworm": "puts the tapeworm first, although it has organs"}, "Page 40")
idea("hard", IN, "Why is a **bat** not placed in the same group as a butterfly, although both have wings?", "Their wings have different origins and structures",
     "Classification uses features with the **same origin**. A bat's wing is a changed forelimb with bones. A butterfly's wing is an outgrowth of the body wall.",
     {"Bats fly only at night": "is about behaviour, which is not the main basis for grouping", "Butterflies are much smaller than bats": "is about size, which is not used for grouping", "Bats feed on different foods": "is about feeding, which is not the main basis for grouping"}, "Pages 9 and 21-33")
idea("hard", IN, "Two arthropods are compared. X has **two pairs** of antennae and gills. Y has **one pair** of antennae and tracheae. What are X and Y?", "X is a crustacean and Y is an insect",
     "**Crustaceans**, such as the prawn, live mainly in water. **Insects** have one pair of antennae and breathe through tracheae.",
     {"X is an insect and Y is a crustacean": "has the two swapped", "X is an arachnid and Y is an insect": "is wrong because arachnids have no antennae", "X is a crustacean and Y is an arachnid": "is wrong because Y has antennae"}, "Pages 25-27")
idea("hard", IN, "Which statement about the **external features** of a cockroach is correct?", "Its two pairs of wings are attached to the thorax",
     "All the legs and wings of an insect are on the **thorax**.",
     {"Its legs are attached to the abdomen": "is wrong because the legs are on the thorax", "Its spiracles are on its antennae": "is wrong because spiracles are along the sides of the body", "Its body is covered by a shell of calcium trioxocarbonate (IV)": "describes a snail. A cockroach is covered with chitin"}, "Page 26; WAEC syllabus, A1(b)")
idea("hard", IN, "Which insect pair is matched with its correct **economic importance**?", "Honey bee: pollination; tsetse fly: spreads disease",
     "Bees **pollinate** crops and make honey. The tsetse fly carries the parasite that causes sleeping sickness.",
     {"Honey bee: spreads malaria; mosquito: pollination": "is wrong because malaria is spread by the *Anopheles* mosquito", "Weevil: makes honey; termite: spreads malaria": "is wrong because weevils damage stored grain and termites damage wood",
      "Housefly: makes silk; silkworm: damages grain": "is wrong because silk comes from the silkworm, and houseflies carry germs"}, "Page 26; JAMB syllabus, A2(e)")

paper.write(sys.argv[1])
