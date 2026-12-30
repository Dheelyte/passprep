r"""SS2 Reproduction in vertebrates questions (Modern Biology, Chapter 22, pages 445-457).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss2-reproduction-in-vertebrates.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Reproduction")
calc, idea = paper.calc, paper.idea

RS = "Reproductive systems of vertebrates"

# ======================= EASY =======================
idea("easy", RS, "Which organs produce **sperms**?", "Testes",
     "The **testes** also produce the male sex hormone.",
     {"Ovaries": "produce eggs", "Kidneys": "produce urine", "Oviducts": "carry eggs"}, "Page 450")
idea("easy", RS, "The joining of a **sperm and an egg** is called", "fertilisation",
     "It produces a **zygote**.",
     {"ovulation": "is the release of an egg from the ovary", "pollination": "is the transfer of pollen", "incubation": "is keeping eggs warm until they hatch"}, "Pages 445-446")
idea("easy", RS, "Which vertebrates have **external** fertilisation?", "Fishes and amphibians",
     "In most of them the eggs and sperms are shed into the **water**.",
     {"Birds and mammals": "have internal fertilisation", "Reptiles and birds": "have internal fertilisation", "Mammals and reptiles": "have internal fertilisation"}, "Page 446")
idea("easy", RS, "Animals that **lay eggs** are described as", "oviparous",
     "Birds, most fishes and most reptiles are **oviparous**.",
     {"viviparous": "means giving birth to living young that were fed by the mother's body", "carnivorous": "means flesh-eating", "nocturnal": "means active at night"}, "Page 448")
idea("easy", RS, "Which animal gives **birth to live young** and feeds them on milk?", "Bat",
     "The bat is a **mammal**.",
     {"Pigeon": "is a bird and lays eggs", "Lizard": "is a reptile and lays eggs", "Toad": "is an amphibian and lays eggs in water"}, "Page 448")
idea("easy", RS, "In a hen's egg, which part is the main **food store** for the chick?", "Yolk",
     "The **yolk** is rich in fats and proteins.",
     {"Shell": "protects the egg and lets gases through", "Air space": "holds air for the chick to breathe", "Chalaza": "holds the yolk in place"}, "Page 447")
idea("easy", RS, "The opening through which a hen passes out **eggs, faeces and urine** is the", "cloaca",
     "Reptiles, amphibians and many fishes also have a **cloaca**.",
     {"crop": "stores food", "gizzard": "grinds food", "urethra": "is the urine tube of mammals"}, "Pages 450 and 456")
idea("easy", RS, "In which organ does the **embryo** of a goat develop?", "Uterus",
     "The **uterus** (womb) has thick muscular walls.",
     {"Ovary": "makes the eggs", "Bladder": "stores urine", "Stomach": "digests food"}, "Page 448")

# ======================= MEDIUM =======================
idea("medium", RS, "Why do fishes lay **thousands** of eggs?", "Many eggs and young are lost",
     "Fertilisation is by **chance** in water, and most fishes do not guard their young.",
     {"Each egg grows into several fishes": "is not the reason", "Their eggs contain no food": "is wrong because the eggs have yolk", "They have no other way to use food": "is not the reason"}, "Page 446")
idea("medium", RS, "What is the job of the **shell** of a hen's egg?", "It protects the embryo and lets gases pass",
     "The shell has tiny **pores**.",
     {"It supplies protein to the embryo": "is the work of the albumen and yolk", "It keeps out air completely": "is wrong because the embryo needs oxygen", "It turns into the beak of the chick": "is not true"}, "Page 447")
idea("medium", RS, "Which feature allowed reptiles and birds to reproduce **away from water**?", "Eggs with shells and a fluid-filled sac",
     "The embryo grows in its own small pool inside the **amnion**.",
     {"Eggs covered with soft jelly": "are laid in water by toads", "Skin that is always moist": "is a feature of amphibians", "Gills that work in air": "is not true of reptiles or birds"}, "Page 447")
idea("medium", RS, "What does the **placenta** do for the embryo of a mammal?", "It passes food and oxygen to it from the mother",
     "It also takes away **wastes** such as carbon dioxide and urea.",
     {"It mixes the mother's blood with the embryo's": "is wrong because the two bloods stay apart", "It makes eggs and sex cells": "is the work of the ovary", "It helps the embryo to breathe air": "is wrong because the lungs are not used before birth"}, "Page 448")
idea("medium", RS, "In a male **toad**, urine and sperms leave the kidney region through the same tube. What is the tube called?", "Wolffian duct",
     "It opens into the **cloaca**.",
     {"Oviduct": "carries eggs in the female", "Eustachian tube": "is in the ear", "Bile duct": "carries bile"}, "Pages 455-456")
idea("medium", RS, "What is unusual about the reproductive system of a **hen**?", "Only the left ovary and oviduct are well developed",
     "This makes the bird **lighter** for flight.",
     {"It has four working ovaries": "is not true", "Its eggs are made in the kidney": "is not true", "It has a uterus with a placenta": "is a feature of mammals"}, "Page 456")
idea("medium", RS, "Sex cells are formed by **meiosis**. Why is this important?", "The number of chromosomes stays the same in each generation",
     "Meiosis **halves** the number, and fertilisation brings it back to normal.",
     {"The number of chromosomes doubles in each generation": "is what meiosis prevents", "The sex cells become larger than body cells": "is not the reason", "All the young become exactly alike": "is wrong because meiosis causes variation"}, "Page 445")
idea("medium", RS, "Which list goes from the **most** eggs or young at a time to the **fewest**?", "Tilapia, lizard, cow",
     "The number falls as **protection and care** increase.",
     {"Cow, lizard, tilapia": "is the reverse order", "Lizard, tilapia, cow": "is wrong because a fish lays far more eggs than a lizard", "Cow, tilapia, lizard": "is wrong because a cow usually has one calf"}, "Page 448")
idea("medium", RS, "What advantage does **sexual** reproduction have over asexual reproduction?", "The young differ from one another",
     "**Variation** gives some of them a better chance if conditions change.",
     {"It needs only one parent": "is an advantage of asexual reproduction", "It is always quicker and never fails": "is wrong because it takes longer", "It uses less energy": "is wrong because it uses more"}, "Pages 445-446")
idea("medium", RS, "Which part of the hen's egg holds **air** for the chick just before it hatches?", "Air space at the blunt end",
     "The chick first breaks into the **air space** with its beak and begins to breathe.",
     {"Chalaza near the yolk": "is a twisted cord that holds the yolk", "Germinal disc on the yolk": "is where the embryo begins", "Albumen round the yolk": "supplies water and protein"}, "Page 447")
idea("medium", RS, "Why is **internal** fertilisation needed in land animals?", "Sperms would dry up outside the body",
     "Sperms need a **liquid** to swim in.",
     {"Eggs are too heavy to be laid": "is wrong because reptiles and birds lay eggs", "Sperms cannot move at all": "is wrong because they swim with a tail", "Land animals have no testes": "is not true"}, "Page 446")

# ======================= HARD =======================
idea("hard", RS, """The table compares three vertebrates.

| Animal | Eggs or young | Fertilisation | Care of young |
|---|---|---|---|
| P | About 6,000 eggs | External | None |
| Q | 6 eggs in soil | Internal | None |
| R | 2 young | Internal | Much |

Which is the most likely set?""", "P toad, Q lizard, R goat",
     "The **agama lizard** buries a few eggs in damp soil and leaves them.",
     {"P lizard, Q goat, R toad": "is wrong because lizards have internal fertilisation", "P goat, Q toad, R lizard": "is wrong because goats have few young", "P toad, Q goat, R lizard": "is wrong because goats do not bury eggs"}, "Pages 446-448 and 468")
calc("hard", RS, "A fish lays **8,000** eggs. **60%** are fertilised, and **1%** of the fertilised eggs become adults. How many adults are produced?", "48",
     "Fertilised: $0.6 \\times 8000 = 4800$. Adults: $0.01 \\times 4800 = 48$.",
     {"80": (80, "takes 1% of all the eggs"), "480": (480, "takes 10% instead of 1%"), "4,800": (4800, "stops at the number fertilised")}, 8000 * F(60, 100) * F(1, 100))
idea("hard", RS, "The egg of a mammal is **tiny**, but that of a hen is very large. Why?", "The mammal's embryo gets food from its mother",
     "The chick must live on the **food in the egg** until it hatches.",
     {"The mammal's embryo needs no food": "is wrong because it needs food to grow", "The hen's egg is made of many cells": "is wrong because the egg is one cell with much yolk", "The hen has no space for small eggs": "is not the reason"}, "Pages 447-448")
idea("hard", RS, "Eggs bought from a poultry farm that has **no cocks** will never hatch. Why?", "The eggs have not been fertilised",
     "Hens lay eggs whether or not they have **mated**.",
     {"The eggs have no yolk": "is wrong because all hens' eggs have yolk", "The eggs have no shell pores": "is not true", "The hens are still too young to lay them": "is not the reason"}, "Pages 446 and 456")
idea("hard", RS, "The male **toad** holds the female tightly while she lays. What is the main advantage?", "Sperms are shed over the eggs as they come out",
     "More eggs are **fertilised** than if the sperms were shed anywhere in the pond.",
     {"The eggs are fertilised inside her body": "is wrong because fertilisation is external", "The male can feed on the eggs": "is not true", "The female can breathe through the male": "is not true"}, "Pages 446 and 468")
idea("hard", RS, "In what way does the hen's egg provide what a **pond** gives a tadpole?", "Amniotic fluid keeps the embryo wet and cushions it",
     "This is why birds do not have to lay their eggs in **water**.",
     {"The shell gives it plants to eat": "is not true", "The yolk gives it gills": "is not true", "The air space gives it salts": "is wrong because the air space holds gas"}, "Page 447")
idea("hard", RS, "The **testes** of most mammals hang outside the body. When a disorder keeps them inside, the male is usually infertile. Why?", "The body is too warm for sperms to form well",
     "Sperms form best at about **35 °C**, a little below body temperature.",
     {"The testes cannot get any blood there": "is wrong because they still have a blood supply", "The sperms are digested by stomach acid": "is not possible", "The testes change into ovaries": "is not possible"}, "Page 450")

paper.write(sys.argv[1])
