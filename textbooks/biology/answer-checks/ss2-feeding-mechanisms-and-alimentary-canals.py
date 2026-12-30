r"""SS2 Feeding mechanisms and alimentary canals questions (Modern Biology, Chapter 13, pages 285-298).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss2-feeding-mechanisms-and-alimentary-canals.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Nutrition")
calc, idea = paper.calc, paper.idea

FM, AC = "Feeding mechanisms", "Digestion and alimentary canals"

# ======================= EASY =======================
idea("easy", FM, "How does ***Amoeba*** take in its food?", "It surrounds it with pseudopodia",
     "The **pseudopodia** meet and enclose the food in a food vacuole.",
     {"It bites it with very small teeth": "is wrong because it is a single cell", "It sucks it through a tube": "is how butterflies and mosquitoes feed", "It makes it in chloroplasts": "is wrong because it has no chloroplasts"}, "Pages 285-286")
idea("easy", FM, "Which insect has mouthparts for **biting and chewing**?", "Grasshopper",
     "Its strong **mandibles** cut and crush leaves.",
     {"Butterfly": "has a long tube for sucking nectar", "Mosquito": "has parts for piercing and sucking", "Housefly": "has a sponge-like proboscis"}, "Page 287")
idea("easy", FM, "What does a **butterfly** use to suck nectar?", "Proboscis",
     "The **proboscis** is a long tube that is coiled up when not in use.",
     {"Mandibles": "are used for biting", "Tentacles": "are used by *Hydra*", "Cilia": "are used by *Paramecium*"}, "Page 287")
idea("easy", FM, "How does ***Hydra*** catch its prey?", "With stinging cells on its tentacles",
     "The **stinging cells** paralyse small water animals, and the tentacles push them into the mouth.",
     {"With sharp claws": "is wrong because *Hydra* has no claws", "With a sticky tongue": "is how a toad catches insects", "With a web": "is how many spiders catch insects"}, "Page 286")
idea("easy", AC, "In which part of a bird's gut is grain **ground up**?", "Gizzard",
     "The **gizzard** has thick muscular walls and contains small stones.",
     {"Crop": "stores and softens the food", "Cloaca": "is the last part, where wastes leave", "Beak": "picks up the food"}, "Page 298")
idea("easy", AC, "Which animal chews the **cud**?", "Goat",
     "**Ruminants** such as goats, sheep and cattle bring food back to the mouth to chew it again.",
     {"Dog": "is a carnivore with a simple stomach", "Rabbit": "is a herbivore but does not chew the cud", "Pig": "has a simple stomach"}, "Page 296")
idea("easy", FM, "A female mosquito feeds on", "blood",
     "She needs the protein in **blood** to form her eggs.",
     {"leaves": "are eaten by insects such as grasshoppers", "wood": "is eaten by termites", "dead insects": "are not her food"}, "Page 287")
idea("easy", AC, "An animal that eats **both plants and animals** is", "an omnivore",
     "Humans, pigs and rats are **omnivores**.",
     {"a herbivore": "eats plants only", "a carnivore": "eats mainly flesh", "a parasite": "lives on or in a host"}, "Page 290")

# ======================= MEDIUM =======================
idea("medium", FM, "What is **filter feeding**?", "Straining small food particles out of water",
     "Examples of **filter feeders** are oysters, mosquito larvae and some whales.",
     {"Sucking juice from plants": "is fluid feeding", "Swallowing whole prey": "is seen in snakes", "Absorbing digested food through the skin": "is seen in the tapeworm"}, "Page 286")
idea("medium", FM, "How does a **housefly** feed on solid sugar?", "It pours saliva on it and sucks up the liquid",
     "The food is digested **outside** the body first.",
     {"It chews it with strong mandibles": "is wrong because it cannot chew", "It pierces it with sharp stylets and then swallows it": "is what a mosquito does to skin", "It rolls it into a ball and swallows it": "is wrong because it can take in only liquids"}, "Page 287")
idea("medium", FM, "Why does a mosquito inject **saliva** when it bites?", "To stop the blood from clotting",
     "The saliva also causes **itching**, and may carry malaria parasites.",
     {"To digest the skin": "is not its main purpose", "To make the person sleep": "is wrong because it has no such effect", "To kill any germs in the blood it drinks": "is wrong because the saliva may bring germs in"}, "Page 287")
idea("medium", FM, "Which plant **traps insects** to get nitrogen compounds?", "Pitcher plant",
     "It grows in soils that are poor in **nitrates**. The insects are digested in the liquid in the pitcher.",
     {"Dodder": "is a parasite on other plants", "Mistletoe": "is a partial parasite", "Mango": "gets its nitrates from the soil"}, "Page 289")
idea("medium", FM, "Why does a **tapeworm** have no mouth or gut?", "It absorbs digested food through its body surface",
     "It lies in the **intestine** of its host, surrounded by food that is already digested.",
     {"It makes its own food": "is wrong because it has no chlorophyll", "It never needs food": "is wrong because every living thing needs food", "It feeds only as a larva": "is wrong because the adult also feeds"}, "Page 290")
idea("medium", AC, "Digestion that takes place **inside a cell**, as in *Amoeba*, is called", "intracellular digestion",
     "*Intra-* means **inside**.",
     {"extracellular digestion": "takes place outside the cells, for example in the gut", "mechanical digestion": "is the breaking of food into pieces", "assimilation": "is the use of digested food by the cells"}, "Page 285")
idea("medium", AC, "How does a **rabbit** digest the cellulose in grass?", "Bacteria in its caecum make cellulase",
     "The rabbit has no enzyme of its own for **cellulose**.",
     {"Its saliva contains cellulase": "is wrong because mammals do not make cellulase", "Its liver makes cellulase": "is wrong because mammals do not make cellulase", "Strong acid in its mouth breaks it down": "is wrong because there is no strong acid in the mouth"}, "Page 295")
idea("medium", AC, "Which chamber of a cow's stomach receives the **unchewed grass** first?", "Rumen",
     "Microbes in the **rumen** begin to digest the cellulose.",
     {"Abomasum": "is the true stomach, where gastric juice is made", "Omasum": "receives the food after it has been chewed again", "Reticulum": "forms the cud into balls"}, "Page 296")
idea("medium", AC, "Why is the gut of a **dog** shorter than that of a sheep?", "Meat is easier to digest than grass",
     "**Cellulose** in plants takes a long time to break down.",
     {"A dog eats less often": "is not the reason", "A dog has no liver": "is wrong because it has one", "Meat needs no enzymes": "is wrong because proteins are digested by enzymes"}, "Page 296")
idea("medium", AC, "What is the function of the **crop** in a bird?", "Storing and softening food",
     "It allows the bird to eat **quickly** and digest the food later.",
     {"Grinding food": "is done by the gizzard", "Absorbing digested food": "is done in the small intestine", "Removing nitrogen waste": "is done by the kidneys"}, "Page 298")
idea("medium", FM, "Which feature shows that a bird is a **flesh eater**?", "A strong, hooked beak",
     "It also has **sharp, curved claws** (talons) for holding prey.",
     {"A short, thick beak": "is good for cracking seeds", "A long, thin beak": "is good for reaching nectar or worms", "A broad, flat beak": "is good for sieving food from water"}, "Pages 298 and 141")

# ======================= HARD =======================
idea("hard", AC, "Which row correctly matches the animal with its **grinding** organ?", "Earthworm - gizzard",
     "Soil particles in the **gizzard** help to grind the food.",
     {"Hen - crop": "is wrong because the crop stores food, and the gizzard grinds it", "Sheep - incisors": "is wrong because incisors cut, and the molars grind", "*Hydra* - tentacles": "is wrong because the tentacles only catch prey"}, "Pages 297-298")
idea("hard", AC, "What is an advantage of a gut with **two openings** over one with a single opening?", "Food moves one way, so each part can do a different job",
     "Food can be taken in, digested and absorbed at the **same time** in different parts.",
     {"No enzymes are needed": "is wrong because enzymes are still needed", "Undigested food can leave through the mouth": "describes a gut with one opening", "The animal can live without water": "is not related to the number of openings"}, "Page 297")
idea("hard", AC, "A rabbit eats some of its **soft droppings**. What does it gain?", "Glucose from cellulose digested in its caecum",
     "The **caecum** comes after the small intestine, so the glucose is absorbed only when the food goes through again.",
     {"Extra teeth for grinding": "is not possible", "A supply of new red blood cells": "is not possible", "Acid for killing its gut bacteria": "is wrong because the bacteria are helpful"}, "Pages 295-296")
idea("hard", FM, "A caterpillar eats leaves, but the adult **butterfly** of the same species sucks nectar. How does this help the species?", "The young and the adults do not compete for food",
     "Their **mouthparts** are quite different and suit different foods.",
     {"The adults need no energy": "is wrong because flying needs much energy", "The caterpillars pollinate the flowers": "is wrong because the adults do this", "The leaves turn into nectar": "is not possible"}, "Page 287")
idea("hard", AC, "Which set of features belongs to a **herbivorous** mammal?", "Diastema, ridged molars, long intestine",
     "The **diastema** is the gap between the front and cheek teeth, where the tongue can move the food about.",
     {"Large canines, carnassial teeth, short intestine": "describes a carnivore", "Hooked beak, talons, gizzard": "describes a bird of prey", "No teeth, proboscis, crop": "describes an insect such as a butterfly"}, "Pages 295-296")
idea("hard", FM, "An insect has **piercing mouthparts** and is always found on young stems. Which test would best show that it feeds on phloem sap?", "Test fluid from its cut mouthparts for sugar",
     "**Phloem** carries sugar. If the sap that oozes out contains sugar, the mouthparts were in the phloem.",
     {"Count the number of its legs": "shows only that it is an insect", "Test the soil under the plant for starch": "says nothing about the insect's food", "Measure the length of its wings": "says nothing about its food"}, "Pages 287 and 316")
idea("hard", AC, "Cattle are given a strong **antibiotic by mouth** for several weeks and begin to lose weight, although they eat plenty of grass. Why?", "The microbes that digest cellulose are killed",
     "Without the microbes in the **rumen**, most of the energy in the grass cannot be used.",
     {"The antibiotic dissolves their teeth": "is wrong because it does not", "The grass loses its cellulose": "is wrong because the cellulose is still there but is not digested", "The cattle begin to make too much saliva": "is not the cause"}, "Page 296")

paper.write(sys.argv[1])
