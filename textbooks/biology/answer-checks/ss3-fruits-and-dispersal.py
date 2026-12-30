r"""SS3 Fruits and dispersal questions (Modern Biology, Chapter 23, pages 495-502).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss3-fruits-and-dispersal.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Growth and Development")
calc, idea = paper.calc, paper.idea

FR, DI = "Fruits", "Dispersal of fruits and seeds"

# ======================= EASY =======================
idea("easy", FR, "A **fruit** develops from the", "ovary",
     "The **ovules** inside it become the seeds.",
     {"anther": "makes pollen", "stigma": "receives pollen", "petal": "attracts insects"}, "Page 495")
idea("easy", FR, "Which of these is a **fleshy** fruit?", "Mango",
     "Its middle layer is soft and **juicy**.",
     {"Maize grain": "is a dry fruit", "Okra": "is a dry fruit when ripe", "Cowpea pod": "is a dry fruit when ripe"}, "Pages 496-498")
idea("easy", DI, "What is meant by **dispersal** of seeds?", "Their scattering away from the parent plant",
     "It prevents **overcrowding**.",
     {"Their growth into seedlings": "is germination", "Their formation in the ovary": "follows fertilisation", "Their storage by farmers": "is preservation"}, "Page 499")
idea("easy", DI, "How is the **coconut** fruit dispersed?", "By water",
     "Its fibrous layer holds **air**, so it floats.",
     {"By wind": "is wrong because it is too heavy", "By explosion": "is wrong because it does not burst open", "By sticking to fur": "is wrong because it has no hooks"}, "Pages 500-501")
idea("easy", DI, "Seeds with **hooks** are usually dispersed by", "animals",
     "The hooks catch in **fur** or clothes.",
     {"wind": "carries light seeds with wings or hairs", "water": "carries seeds that float", "explosion": "throws seeds out of drying pods"}, "Page 501")
idea("easy", DI, "The seed of ***Tridax*** has a tuft of hairs. How is it dispersed?", "By wind",
     "The hairs act like a **parachute**.",
     {"By water": "is wrong because it is not made to float on water", "By birds eating it": "is wrong because it is not fleshy", "By explosion": "is wrong because it does not burst"}, "Page 502")
idea("easy", FR, "Which fruit is a **berry**?", "Tomato",
     "A **berry** has a thin skin, and its seeds lie in soft flesh.",
     {"Mango": "is a drupe with a hard stone", "Pineapple": "is a multiple fruit", "Groundnut": "is a dry fruit (a pod)"}, "Pages 496-497")
idea("easy", FR, "The **wall** of a fruit is called the", "pericarp",
     "It develops from the wall of the **ovary**.",
     {"testa": "is the coat of a seed", "receptacle": "is the swollen top of the flower stalk", "corolla": "is the ring of petals"}, "Page 495")

# ======================= MEDIUM =======================
idea("medium", FR, "What is a **false** fruit?", "One formed from the ovary and other parts of the flower",
     "In **apple** and cashew 'apple', the fleshy part is not from the ovary.",
     {"One that contains no vitamins and is not good to eat": "is not the meaning", "One that is made of plastic": "is not a biological meaning", "One formed from the ovary only": "is a true fruit"}, "Pages 495-496")
idea("medium", FR, "Which fruit is a **drupe**?", "Oil palm fruit",
     "A **drupe** has a hard inner layer (endocarp) round the seed.",
     {"Orange": "is a hesperidium", "Tomato": "is a berry", "Maize": "is a caryopsis"}, "Page 497")
idea("medium", FR, "The **orange** is a special type of berry called a", "hesperidium",
     "Its juice is held in **hairs** that grow from the inner layer.",
     {"drupe": "has a hard stone", "pome": "is a fruit like the apple", "samara": "is a dry fruit with a wing"}, "Page 497")
idea("medium", FR, "A dry fruit that **splits open** by itself to release its seeds is", "dehiscent",
     "**Pods** of cowpea and flamboyant are examples.",
     {"indehiscent": "means that it does not split open", "succulent": "means that it is juicy", "parthenocarpic": "means that it formed without fertilisation"}, "Page 498")
idea("medium", FR, "In a maize **grain**, the fruit wall and the seed coat are", "joined together",
     "Such a fruit is called a **caryopsis**. This is why a maize grain is a fruit, not just a seed.",
     {"completely absent": "is wrong because they cover the grain", "separated by juicy flesh": "is true of berries", "separated by a hard stone": "is true of drupes"}, "Page 499")
idea("medium", FR, "How can you tell a **fruit** from a seed by its scars?", "A fruit has two scars, a seed has one",
     "The fruit shows the scar of the **style** and that of the stalk. The seed shows only the hilum.",
     {"A fruit has one scar, a seed has two": "is the wrong way round", "A fruit has no scar, a seed has two": "is wrong because a fruit has two", "Both have three scars": "is wrong for both"}, "Page 495")
idea("medium", FR, "**Pineapple** develops from many flowers on one stalk. It is therefore a", "multiple (composite) fruit",
     "Each **segment** on the outside comes from one flower.",
     {"simple fruit": "develops from a flower with one ovary", "aggregate fruit": "develops from one flower with several free ovaries", "dry fruit": "is wrong because it is juicy"}, "Pages 496-498")
idea("medium", DI, "How are the seeds of **guava** dispersed?", "Animals eat the fruit and pass the seeds out",
     "The hard seed coat is **not digested**.",
     {"Wind blows the fruit from the tree": "is wrong because the fruit is too heavy", "The fruit explodes when it is ripe": "is not true", "The seeds hook on to fur": "is wrong because they have no hooks"}, "Page 501")
idea("medium", DI, "What makes the pod of **balsam** or rubber throw out its seeds?", "The drying wall splits suddenly",
     "The dry wall **twists** and springs open. This is an explosive mechanism.",
     {"The seeds push each other out as they germinate": "is not how it works", "Rain fills the pod until it bursts": "is not how it works", "Insects cut the pod open": "is not how it works"}, "Page 501")
idea("medium", DI, "Which feature is **common** in fruits dispersed by wind?", "Small, light and with wings or hairs",
     "These keep the fruit in the **air** for longer.",
     {"Large, juicy and sweet": "attracts animals", "Heavy, with a fibrous husk": "suits water dispersal", "Covered with hooks and glue": "suits dispersal on animals"}, "Page 502")
idea("medium", DI, "Why is it an advantage for seeds to be carried **far** from the parent plant?", "They compete less for light, water and minerals",
     "The species can also spread to **new places**.",
     {"They no longer need water": "is not true", "They become larger and heavier while they are on the way": "is not true", "They change into another species": "is not true"}, "Page 499")

# ======================= HARD =======================
idea("hard", DI, "Fruits eaten by birds are usually **green and sour** until the seeds are ready, and then turn red and sweet. What is the advantage?", "They are not eaten before the seeds can grow",
     "The bright **colour** then shows the birds that the fruit is ripe.",
     {"They are never eaten by any animal": "would prevent dispersal", "They make the birds sleep near the tree": "is not the advantage", "They can make food after they fall": "is not the advantage"}, "Page 501")
idea("hard", FR, "The part of a **cashew** that people eat fresh and the nut that they roast differ. Which statement is correct?", "The nut is the true fruit, and the juicy part is the swollen stalk",
     "The **seed** is inside the nut's hard wall.",
     {"The juicy part is the true fruit, and the nut is a gall made by insects": "is not true", "Both are true fruits from two different flowers": "is wrong because they come from one flower", "The nut is a swollen root, and the juicy part is a petal": "is not true"}, "Page 499")
idea("hard", DI, """Three fruits are described below.

| Fruit | Description |
|---|---|
| X | Thin, papery wing round one seed |
| Y | Thick, fibrous layer full of air |
| Z | Sticky hairs all over |

What are the likely agents of dispersal of X, Y and Z?""", "Wind, water, animals",
     "Each fruit has a **structure** that suits its agent.",
     {"Animals, wind, water": "is wrong because a wing suits wind", "Water, animals, wind": "is wrong because the air-filled layer suits water", "Wind, animals, water": "is wrong because sticky hairs suit animals"}, "Pages 500-502")
idea("hard", FR, "**Bananas** in the market have no proper seeds. How do farmers grow new plants?", "From suckers of the parent plant",
     "The fruits form without **fertilisation**, so there are no seeds to plant.",
     {"From pollen kept in a bag": "is not possible", "From the skin of the fruit": "is not possible", "From spores on the leaves": "is wrong because banana is a flowering plant"}, "Page 495; Chapter 11")
idea("hard", FR, "A student says that **okra, cucumber and tomato** are vegetables and not fruits. How would a biologist answer?", "They are fruits, because they come from ovaries and contain seeds",
     "'Vegetable' is a word used in **cooking**, not in biology.",
     {"They are not fruits, because they are not sweet": "is wrong because taste does not matter", "Only tomato is a fruit, because it is red": "is wrong because colour does not matter", "They are seeds, because they are planted": "is wrong because the seeds are inside them"}, "Pages 495-496")
idea("hard", DI, "A new **volcanic island** far out at sea first gets plants such as coconut and ferns, and much later plants with large nuts. Why?", "Water and wind reach it before large animals do",
     "**Ferns** have tiny spores that are blown for long distances.",
     {"Large nuts cannot grow in volcanic soil": "is not the reason", "Coconuts need no water to germinate": "is not true", "Ferns are carried there by large animals": "is wrong because their spores are blown by wind"}, "Pages 499-502")
calc("hard", DI, "Under a tree, **400** seedlings share **8 m²**. At a distance, **30** seedlings share **15 m²**. How many times more **crowded** are the seedlings under the tree?", "25",
     "Under the tree: $400 \\div 8 = 50$ per m². Away: $30 \\div 15 = 2$ per m². $50 \\div 2 = 25$.",
     {"50": (F(400, 8), "gives the density under the tree only"), "48": (F(400, 8) - 2, "takes away the densities"), "13": (F(400, 30), "compares the numbers but not the areas")}, F(400, 8) / F(30, 15), rounded=True)

paper.write(sys.argv[1])
