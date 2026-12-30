r"""SS1 Vertebrates questions (Modern Biology, Chapter 2, pages 27-34 and 41).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss1-vertebrates.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Classification of Living Things")
calc, idea = paper.calc, paper.idea

VE, PC = "Vertebrates", "Principles of classification"

# ======================= EASY =======================
idea("easy", VE, "Which class of vertebrates is covered with **feathers**?", "Aves",
     "Birds belong to **Aves**. They are the only living animals with feathers.",
     {"Mammalia": "contains animals with hair", "Reptilia": "contains animals with dry scales", "Pisces": "contains fishes, which have wet scales"}, "Page 31")
idea("easy", VE, "Which of these animals is an **amphibian**?", "Toad",
     "**Amphibians** live on land but usually return to water to lay their eggs.",
     {"Lizard": "is a reptile", "*Tilapia*": "is a bony fish", "Tortoise": "is a reptile"}, "Page 29")
idea("easy", VE, "With which organs do **fishes** breathe?", "Gills",
     "Water flows over the **gills**, which take in the oxygen dissolved in it.",
     {"Lungs": "are used by reptiles, birds and mammals", "Tracheae": "are used by insects", "Spiracles": "are the breathing holes of insects"}, "Page 28")
idea("easy", VE, "Which feature is found only in **mammals**?", "Mammary glands",
     "Female mammals feed their young on milk from the **mammary glands**.",
     {"A backbone": "is found in all vertebrates", "Lungs": "are also found in birds and reptiles", "Four limbs": "are also found in reptiles and amphibians"}, "Pages 31-32")
idea("easy", VE, "What covers the body of a **reptile**?", "Dry scales",
     "Dry, horny **scales** reduce the loss of water from the body.",
     {"Moist, bare skin": "is found in amphibians", "Feathers": "are found in birds", "Hair": "is found in mammals"}, "Page 30")
idea("easy", VE, "Which animal is **warm-blooded**?", "Pigeon",
     "**Birds and mammals** keep their body temperature nearly constant.",
     {"Lizard": "is a reptile, and its temperature changes with the surroundings", "Frog": "is an amphibian and is cold-blooded", "Shark": "is a fish and is cold-blooded"}, "Page 31")
idea("easy", VE, "Which of these is a **cartilaginous** fish?", "Shark",
     "The skeleton of a **shark** is made of cartilage, not bone.",
     {"*Tilapia*": "is a bony fish", "Carp": "is a bony fish", "Whale": "is a mammal, not a fish"}, "Pages 27-28")
idea("easy", VE, "What do all **vertebrates** have?", "A backbone",
     "The **backbone**, or vertebral column, protects the spinal cord.",
     {"Four legs": "are missing in fishes and snakes", "Hair": "is found only in mammals", "Lungs": "are missing in most fishes"}, "Page 27")

# ======================= MEDIUM =======================
idea("medium", VE, "What is the **swim bladder** of a bony fish used for?", "Staying at any depth in the water",
     "The fish changes the amount of **gas** in the swim bladder, so that it neither sinks nor floats up.",
     {"Taking oxygen from the water": "is done by the gills", "Steering while swimming": "is done by the fins", "Storing urine before it is passed out": "is not a job of the swim bladder"}, "Page 28")
idea("medium", VE, "What does the **lateral line** of a fish detect?", "Movements and pressure changes in the water",
     "The **lateral line** runs along each side of the body and warns the fish of nearby objects and enemies.",
     {"The colour of other fishes": "is detected by the eyes", "The smell of food": "is detected by the nostrils", "The amount of light": "is detected by the eyes"}, "Page 28")
idea("medium", VE, "How many **chambers** does the heart of an amphibian have?", "Three",
     "It has **two atria and one ventricle**.",
     {"Two": "is the number in fishes", "Four": "is the number in birds and mammals", "One": "is not found in any vertebrate class"}, "Page 29")
idea("medium", VE, "Which structure in a mammal separates the **thorax** from the abdomen?", "Diaphragm",
     "The **diaphragm** is a sheet of muscle that also helps in breathing.",
     {"Pleura": "is the membrane around the lungs", "Sternum": "is the breastbone", "Pericardium": "is the membrane around the heart"}, "Page 31")
idea("medium", VE, "Why do animals with **external fertilisation** lay very many eggs?", "Many eggs are not fertilised or are eaten",
     "In open water many gametes are lost and many young are **eaten**, so large numbers are needed.",
     {"The eggs are kept safe inside the mother": "describes internal development", "The parents feed every young one": "is wrong because parental care is usually absent", "Each egg has a hard shell": "is wrong because these eggs have no hard shell"}, "Page 29")
idea("medium", VE, "Animals that give birth to **live young**, fed directly by the mother before birth, are described as", "viviparous",
     "In most mammals the young get food from the mother through the **placenta**.",
     {"oviparous": "describes animals that lay eggs", "ovoviviparous": "describes animals whose eggs hatch inside the mother, using food stored in the egg", "hermaphrodite": "describes one animal with both male and female organs"}, "Page 29")
idea("medium", VE, "Which mammal **lays eggs**?", "Duck-billed platypus",
     "The **platypus** and the spiny anteater lay eggs, but they still feed their young on milk.",
     {"Kangaroo": "gives birth to tiny young that grow in a pouch", "Bat": "gives birth to live young", "Whale": "gives birth to live young in the sea"}, "Page 32")
idea("medium", VE, "Which feature helps a bird to **fly**?", "Bones that contain air spaces",
     "Light, hollow bones reduce the bird's **weight**.",
     {"Scales on its legs": "protect the legs but do not help flight", "A tail with many bones": "is not found in modern birds", "A heavy jaw with teeth": "is not found in modern birds, which have a light beak"}, "Page 31")
idea("medium", VE, "Which statement about the **whale** is correct?", "It is a mammal that breathes with lungs",
     "Whales come to the surface to **breathe air**, and they feed their young on milk.",
     {"It is a fish that breathes with gills": "is a common mistake, caused by its shape", "It is a reptile with dry scales": "is wrong because it has smooth skin", "It is an amphibian that lays eggs in water": "is wrong because it gives birth to live young"}, "Page 32")
idea("medium", VE, "Rats and squirrels belong to the **rodents**. What is special about their front teeth?", "They are chisel-shaped for gnawing",
     "These incisors keep **growing** as they are worn down.",
     {"They are long and pointed for tearing": "describes the canines of a carnivore", "They are flat and ridged for grinding": "describes the cheek teeth of a herbivore", "They are missing": "is wrong because rodents need their incisors to gnaw"}, "Page 32")
idea("medium", PC, "A dog and a cat are in the same **order** but in different families. What does this show?", "They are alike, but not closely enough for one family",
     "Both are in the order **Carnivora**. The dog is in Canidae and the cat in Felidae.",
     {"They belong to the same species": "is wrong because animals of one species share all the groups", "They belong to different classes": "is wrong because sharing an order means sharing a class", "They can mate and produce fertile young": "is true only within a species"}, "Page 9")

# ======================= HARD =======================
idea("hard", VE, "Why were **reptiles** the first vertebrates able to live completely on land?", "Their eggs have shells and their skin is waterproof",
     "A **shelled egg** does not dry up, so reptiles need no water for breeding. Fertilisation is also internal.",
     {"Their young pass through a tadpole stage": "describes amphibians, which still need water", "Their skin is moist and used for breathing": "describes amphibians", "Their body temperature is always constant": "describes birds and mammals"}, "Page 30")
idea("hard", VE, "Which feature supports the idea that birds **evolved from reptiles**?", "Birds have scales on their legs",
     "Reptiles also have **scales**. Feathers are thought to be changed scales, and some early birds had teeth like those of reptiles.",
     {"Birds have a constant body temperature": "is not a feature of modern reptiles", "Birds have feathers": "sets birds apart from living reptiles", "Birds have a four-chambered heart": "is not true of most reptiles"}, "Page 31")
idea("hard", VE, "An animal has a naked skin, a three-chambered heart and **gills when young** but lungs when adult. To which class does it belong?", "Amphibia",
     "The change from gills to lungs happens during **metamorphosis**, as in the toad.",
     {"Pisces": "is wrong because fishes keep their gills and have a two-chambered heart", "Reptilia": "is wrong because reptiles have scales and never have gills", "Mammalia": "is wrong because mammals have hair and a four-chambered heart"}, "Page 29")
idea("hard", VE, "How does **ovoviviparity** differ from viviparity?", "The young are fed by the egg yolk, not by the mother",
     "In both, the young develop **inside** the mother. Only viviparous young receive food directly from her.",
     {"The eggs are laid before they are fertilised": "describes external fertilisation", "The young develop outside the mother's body": "describes oviparity", "The young are fed through a placenta": "describes viviparity"}, "Page 29")
idea("hard", VE, "Which row correctly matches each animal with its **heart**?", "*Tilapia*: 2 chambers; pigeon: 4 chambers",
     "Fishes have **two** chambers, amphibians three, and birds and mammals **four**.",
     {"*Tilapia*: 3 chambers; pigeon: 4 chambers": "gives the fish the heart of an amphibian", "*Tilapia*: 2 chambers; pigeon: 3 chambers": "gives the bird the heart of an amphibian", "*Tilapia*: 4 chambers; pigeon: 2 chambers": "has the two swapped"}, "Pages 28-31")
idea("hard", VE, "Why is the young of a **marsupial** kept in a pouch?", "It is born before it is fully developed",
     "Marsupials, such as the kangaroo, do not have a well-developed **placenta**, so the tiny young finishes its growth in the pouch.",
     {"It hatches from an egg in the pouch": "is wrong because marsupials do not lay eggs", "It cannot feed on milk": "is wrong because it feeds on milk in the pouch", "It is too large to walk": "is wrong because it is very small at birth"}, "Pages 32 and 34")
idea("hard", VE, "Which list contains one **fish**, one **reptile** and one **mammal**, in that order?", "Shark, crocodile, bat",
     "A **bat** is a flying mammal, and a shark is a cartilaginous fish.",
     {"Whale, lizard, dog": "is wrong because a whale is a mammal", "*Tilapia*, toad, rat": "is wrong because a toad is an amphibian", "Carp, snake, ostrich": "is wrong because an ostrich is a bird"}, "Pages 27-32")

paper.write(sys.argv[1])
