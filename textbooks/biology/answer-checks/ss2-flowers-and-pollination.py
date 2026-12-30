r"""SS2 Flowers and pollination questions (Modern Biology, Chapter 22, pages 457-475).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss2-flowers-and-pollination.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Reproduction")
calc, idea = paper.calc, paper.idea

FL, PO = "Structure of flowers", "Pollination"

# ======================= EASY =======================
idea("easy", FL, "Which part of a flower produces **pollen grains**?", "Anther",
     "The anther and its stalk, the filament, make up the **stamen**.",
     {"Stigma": "receives the pollen", "Ovary": "contains the ovules", "Sepal": "protects the bud"}, "Page 458")
idea("easy", FL, "All the **petals** of a flower together are called the", "corolla",
     "They are often **brightly coloured**.",
     {"calyx": "is all the sepals", "androecium": "is all the stamens", "gynoecium": "is all the carpels"}, "Page 458")
idea("easy", FL, "What is the main job of the **sepals**?", "To protect the flower in the bud",
     "They are usually **green** and form the outermost ring.",
     {"To produce pollen": "is the work of the anthers", "To receive pollen": "is the work of the stigma", "To form the seeds": "is the work of the ovules"}, "Page 458")
idea("easy", PO, "What is **pollination**?", "The transfer of pollen from an anther to a stigma",
     "It comes **before** fertilisation.",
     {"The joining of a male and a female nucleus": "is fertilisation", "The scattering of seeds": "is dispersal", "The growth of a seed into a seedling": "is germination"}, "Page 470")
idea("easy", FL, "Which part of the flower becomes the **fruit**?", "Ovary",
     "The **ovules** inside it become the seeds.",
     {"Petal": "usually withers and falls", "Anther": "usually withers and falls", "Style": "usually withers and falls"}, "Page 459")
idea("easy", PO, "Which plant is pollinated by **wind**?", "Maize",
     "Grasses such as **maize**, rice and guinea corn are wind-pollinated.",
     {"Hibiscus": "is pollinated by insects and birds", "Sunflower": "is pollinated by insects", "Crotalaria": "is pollinated by bees"}, "Pages 462 and 473")
idea("easy", FL, "The **female** part of a flower is the", "carpel",
     "It is made up of the **stigma, style and ovary**.",
     {"stamen": "is the male part", "petal": "attracts insects", "pedicel": "is the stalk of the flower"}, "Pages 458-459")
idea("easy", PO, "What sweet liquid do many flowers make to **attract insects**?", "Nectar",
     "Bees use **nectar** to make honey.",
     {"Latex": "is a milky fluid in some plants", "Resin": "is a sticky waste substance", "Cell sap": "is the fluid in the vacuole of a cell"}, "Page 461")

# ======================= MEDIUM =======================
idea("medium", PO, "Which set of features belongs to a **wind-pollinated** flower?", "Small, dull, no scent, feathery stigma",
     "The **feathery stigma** catches pollen from the air.",
     {"Large, bright, scented, sticky stigma": "describes an insect-pollinated flower", "Small, dull, much nectar, small stigma": "is wrong because wind-pollinated flowers have no nectar", "Large, bright, no scent, feathery stigma": "is wrong because bright petals are of no use for wind"}, "Page 473")
idea("medium", PO, "How do the **pollen grains** of insect-pollinated flowers differ from those carried by wind?", "They are larger and sticky or spiny",
     "This helps them to **cling** to the insect's body.",
     {"They are smaller and very smooth": "describes wind-carried pollen", "They are made in much larger numbers": "is true of wind-pollinated flowers", "They are lighter and have air bladders": "describes some wind-carried pollen"}, "Pages 472-473")
idea("medium", PO, "What is **cross-pollination**?", "Pollen moves between flowers of two different plants",
     "The plants must be of the same or a closely related **species**.",
     {"Pollen moves between flowers on one plant": "is self-pollination", "Pollen moves within one flower": "is self-pollination", "Pollen moves from a stigma to an anther": "is the wrong way round"}, "Page 470")
idea("medium", PO, "What is the main **advantage** of cross-pollination?", "The offspring show more variation",
     "They are often **stronger** and better able to face disease or change.",
     {"It never fails": "is wrong because much pollen is lost", "It needs only one plant": "is an advantage of self-pollination", "It needs no agent": "is wrong because wind or animals are needed"}, "Page 470")
idea("medium", FL, "In **pawpaw**, male flowers and female flowers grow on different trees. Such a plant is", "dioecious",
     "Only the **female** trees bear fruit.",
     {"monoecious": "means that both kinds are on one plant, as in maize", "bisexual": "means that each flower has both parts", "hermaphrodite": "means having both sexes in one individual"}, "Pages 461 and 463")
idea("medium", FL, "Which flower has a **staminal tube**, made of joined filaments?", "Hibiscus",
     "The **filaments** are joined into a tube round the style, and the anthers are free.",
     {"Maize": "has free stamens that hang out", "Sunflower": "has joined anthers and free filaments", "Pawpaw": "has stamens joined to the petals"}, "Pages 458 and 461")
idea("medium", FL, "What is a **superior** ovary?", "One that lies above the other parts of the flower",
     "The other parts grow from **below** it, as in *Hibiscus*. Such a flower is hypogynous.",
     {"One that lies below the other parts of the flower": "is an inferior ovary, as in guava", "One that makes more seeds than others": "is not the meaning", "One that is larger than the petals": "is not the meaning"}, "Page 460")
idea("medium", FL, "The arrangement of **ovules** inside the ovary is called", "placentation",
     "In tomato it is **axile**, and in beans it is marginal.",
     {"pollination": "is the transfer of pollen", "inflorescence": "is a group of flowers on one stalk", "germination": "is the growth of a seed"}, "Page 460")
idea("medium", PO, "Which condition **prevents** self-pollination?", "Anthers and stigma ripen at different times",
     "This is called **dichogamy**. If the anthers ripen first, it is protandry.",
     {"The flower never opens": "makes self-pollination certain", "Anthers hang just above the stigma": "helps self-pollination", "Anthers and stigma ripen together": "helps self-pollination"}, "Page 471")
idea("medium", PO, "Flowers that open at **night** are often white and strongly scented. Why?", "Moths can find them in the dark",
     "**Colour** is of little use at night, but white shows up better and scent travels.",
     {"White petals make more food": "is not true", "Wind blows only at night": "is not true", "Bees visit flowers only at night": "is wrong because most bees work by day"}, "Page 472")
idea("medium", FL, "A flower that has **all four** main parts (sepals, petals, stamens and carpels) is said to be", "complete",
     "If one or more parts are **missing**, the flower is incomplete.",
     {"regular": "means it can be cut into equal halves in several ways", "unisexual": "means it has only stamens or only carpels", "solitary": "means it grows singly"}, "Page 461")

# ======================= HARD =======================
idea("hard", FL, "A flower can be cut into two equal halves in **only one** direction, as in *Crotalaria*. It is described as", "zygomorphic",
     "This is **bilateral** symmetry. *Hibiscus* is actinomorphic: it can be cut equally in several directions.",
     {"actinomorphic": "means it can be cut equally in several directions", "epigynous": "describes the position of the ovary", "polypetalous": "means that the petals are free from one another"}, "Pages 461-462")
idea("hard", PO, "A **farmer** sprays insecticide in the morning when his melon plants are in flower. Later he gets few fruits. Why?", "The pollinating insects were killed",
     "Without pollination there is no **fertilisation**, and so few fruits form.",
     {"The insecticide dissolved the seeds": "is not true", "The petals became too bright": "is not the reason", "The plants made too much pollen": "is not the reason"}, "Page 472")
idea("hard", PO, """Flowers of one species were treated as follows.

| Group | Treatment | Fruits formed |
|---|---|---|
| 1 | Left open | Many |
| 2 | Covered with a fine net | None |
| 3 | Covered with a net and pollinated by hand | Many |

What do the results show?""", "Insects or other animals must carry the pollen",
     "The net kept **pollinators** out in group 2. Group 3 shows that the net itself does no harm.",
     {"The net poisoned the flowers": "is wrong because group 3 formed fruits", "The flowers pollinate themselves": "is wrong because group 2 formed none", "The flowers do not need pollen": "is wrong because hand pollination gave fruits"}, "Pages 471-472")
idea("hard", FL, "A pawpaw tree in a compound flowers every year but **never bears fruit**. What is the most likely reason?", "It is a male tree",
     "**Male** flowers have no working ovary.",
     {"It is too close to the house": "is not the usual reason", "It has too many leaves": "is not the reason", "It is a monocotyledon": "is wrong because pawpaw is a dicotyledon"}, "Page 463")
idea("hard", PO, "Why do **wind-pollinated** plants make so much more pollen than insect-pollinated ones?", "Very little of it reaches the right stigma",
     "Wind carries pollen in **any direction**, while insects go from flower to flower.",
     {"Their pollen is used as food by the plant": "is not true", "Their pollen grains are too heavy": "is wrong because they are light", "Their stigmas eat the pollen": "is not true"}, "Page 473")
idea("hard", PO, "In the **sunflower**, if no insect comes, the stigmas curl back and touch their own pollen. What is the benefit?", "Seeds are formed even without cross-pollination",
     "**Self-pollination** is a second choice, better than making no seeds.",
     {"More variation is produced than by crossing": "is wrong because selfing gives less variation", "The flower can live for ever": "is not possible", "The pollen is saved for the next year": "is not true"}, "Page 474")
calc("hard", PO, "An ovary has **240** ovules. If **75%** are fertilised and **1 in 9** of these fails to develop, how many seeds will the fruit contain?", "160",
     "Fertilised: $0.75 \\times 240 = 180$. Failed: $180 \\div 9 = 20$. Seeds: $180 - 20 = 160$.",
     {"180": (180, "forgets those that fail"), "20": (20, "gives the number that fail"), "213": (F(240 * 8, 9), "leaves out the 75%")}, 240 * F(3, 4) * F(8, 9), rounded=True)

paper.write(sys.argv[1])
