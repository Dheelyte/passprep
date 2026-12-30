r"""SS1 The plant kingdom questions (Modern Biology, Chapter 2, pages 15-20).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss1-plant-kingdom.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Classification of Living Things")
calc, idea = paper.calc, paper.idea

AL, SE = "Algae, mosses and ferns", "Seed plants"
AG = "Biology and Agriculture / Classification of crop plants"

# ======================= EASY =======================
idea("easy", AL, "Which of these is a green alga made of **threads of cells**?", "*Spirogyra*",
     "Each thread, or **filament**, of *Spirogyra* is a single row of identical cells.",
     {"*Volvox*": "is a hollow ball of cells", "Moss": "has a stem and small leaves", "*Chlamydomonas*": "is a single cell"}, "Page 15")
idea("easy", AL, "Mosses and liverworts belong to which group?", "Bryophyta",
     "**Bryophytes** are small plants of damp places. They have no true roots.",
     {"Thallophyta": "contains the algae", "Pteridophyta": "contains the ferns", "Spermatophyta": "contains the seed plants"}, "Page 16")
idea("easy", AL, "What are the **leaves** of a fern called?", "Fronds",
     "Young **fronds** are coiled and unroll as they grow.",
     {"Rhizoids": "are the root-like threads of mosses", "Cones": "carry the seeds of gymnosperms", "Petals": "are parts of a flower, and ferns have no flowers"}, "Page 17")
idea("easy", SE, "Which plants produce **flowers** and enclosed seeds?", "Angiosperms",
     "The seeds of **angiosperms** develop inside a fruit, which forms from the ovary.",
     {"Gymnosperms": "have naked seeds and no flowers", "Bryophytes": "produce spores, not seeds", "Pteridophytes": "produce spores, not seeds"}, "Page 18")
idea("easy", SE, "Which of these plants is a **gymnosperm**?", "Pine",
     "**Pine** trees bear naked seeds in cones.",
     {"Mango": "has flowers, and its seed is inside a fruit", "Maize": "is a flowering plant", "Fern": "has no seeds at all"}, "Page 18")
idea("easy", SE, "How many **cotyledons** does the seed of a monocotyledon have?", "One",
     "*Mono* means **one**. Maize, rice and guinea grass are monocotyledons.",
     {"Two": "is the number in dicotyledons, such as beans", "Three": "is the usual number of flower parts in a monocotyledon, or a multiple of it", "Four": "is a common number of flower parts in dicotyledons"}, "Page 18")
idea("easy", SE, "Which part of a plant **holds it in the soil** and absorbs water?", "Root",
     "**Root hairs** near the tips of roots absorb water and mineral salts.",
     {"Stem": "holds up the leaves and flowers", "Leaf": "is the main place where food is made", "Flower": "is for reproduction"}, "Page 20")
idea("easy", AG, "Which plant completes its life cycle in **one growing season**?", "Maize",
     "**Annual** plants, such as maize and rice, grow, flower, make seeds and die within a year.",
     {"Mango": "is a perennial tree that lives for many years", "Oil palm": "is a perennial", "Cocoa": "is a perennial tree"}, "JAMB syllabus, A2(d)(v); WAEC syllabus, Section C, C7(a)")

# ======================= MEDIUM =======================
idea("medium", AL, "Why can mosses not grow **tall**?", "They have no conducting tissue",
     "Without **xylem and phloem**, water and food move only slowly from cell to cell.",
     {"They have no chlorophyll": "is wrong because mosses are green", "They live for only a few days": "is wrong because mosses can live for a long time", "They have no way to reproduce": "is wrong because they reproduce by spores and gametes"}, "Pages 15-16")
idea("medium", AL, "Why do mosses and ferns need **water** for fertilisation?", "The sperm swim to the egg",
     "The male gametes have flagella. They need a **film of water** to reach the egg.",
     {"The egg swims to the sperm": "is wrong because the egg does not move", "The spores must float to the egg": "is wrong because spores do not take part in fertilisation", "Water carries pollen to the egg": "is wrong because mosses and ferns have no pollen"}, "Pages 16-17")
idea("medium", AL, "On a fern, where are the **spores** produced?", "On the underside of the fronds",
     "The spores form in spore cases, often seen as brown patches called **sori**.",
     {"In flowers": "is wrong because ferns have no flowers", "In cones": "is true of gymnosperms", "On the rhizoids": "is wrong because rhizoids only anchor the plant and absorb water"}, "Page 17")
idea("medium", AL, "In mosses, what does the **gametophyte** produce?", "Gametes",
     "The green moss plant is the **gametophyte**. It bears the male and female sex organs.",
     {"Seeds": "are produced only by gymnosperms and angiosperms", "Spores": "are produced by the sporophyte", "Pollen grains": "are produced by seed plants"}, "Page 16")
idea("medium", AL, "Which feature do ferns have that mosses do **not**?", "Vascular tissue",
     "Ferns have **xylem and phloem**, and also true roots, stems and leaves.",
     {"Chlorophyll": "is found in both", "Spores": "are produced by both", "Alternation of generations": "is seen in both"}, "Page 17")
idea("medium", SE, "Which set of features belongs to a **dicotyledon**?", "Net-veined leaves and a tap root",
     "Dicotyledons also have two seed leaves, and flower parts in **fours or fives**.",
     {"Parallel-veined leaves and a tap root": "mixes features of the two groups", "Parallel-veined leaves and fibrous roots": "describes a monocotyledon", "Net-veined leaves and fibrous roots": "mixes features of the two groups"}, "Pages 18-19")
idea("medium", SE, "A flower has **three** sepals, **three** petals and **six** stamens. Which plant could it come from?", "A monocotyledon",
     "Monocotyledons have flower parts in **threes** or multiples of three.",
     {"A dicotyledon": "usually has flower parts in fours or fives", "A gymnosperm": "has cones, not flowers", "A fern": "has no flowers"}, "Pages 18-19")
idea("medium", SE, "How are the **vascular bundles** arranged in the stem of a maize plant?", "Scattered through the stem",
     "Maize is a monocotyledon. In dicotyledon stems, the bundles form a **ring**.",
     {"In a single ring": "describes a dicotyledon stem", "In a star shape at the centre": "describes the xylem of a dicotyledon root", "Only in the epidermis": "is wrong because the epidermis has no vascular bundles"}, "Page 20")
idea("medium", SE, "Why are the seeds of gymnosperms called **naked**?", "They are not enclosed in a fruit",
     "Gymnosperms have no ovary, so their seeds lie open on the **scales of cones**.",
     {"They have no seed coat": "is wrong because they do have a seed coat", "They contain no food store": "is wrong because they store food for the embryo", "They contain no embryo": "is wrong because every seed has an embryo"}, "Page 18")
idea("medium", AG, "Carrot stores food in its first year, then flowers and dies in its **second** year. What kind of plant is it?", "Biennial",
     "A **biennial** needs two growing seasons to complete its life cycle.",
     {"Annual": "plants complete their life cycle in one season", "Perennial": "plants live for more than two years", "Ephemeral": "plants live for only a few weeks"}, "JAMB syllabus, A2(d)(v); WAEC syllabus, Section C, C7(a)")
idea("medium", AG, "Which group contains only **legumes**?", "Cowpea, groundnut and soya bean",
     "Legumes bear their seeds in **pods** and have root nodules.",
     {"Maize, rice and millet": "are cereals", "Yam, cassava and carrot": "are root and tuber crops", "Cotton, jute and sisal": "are fibre crops"}, "Federal scheme of work, SS1 third term; book pages 62-63")

# ======================= HARD =======================
idea("hard", AL, "Which change shows plants becoming **better suited to life on land**, from mosses to flowering plants?", "Water is no longer needed for fertilisation",
     "In flowering plants the male gamete is carried in a **pollen tube**, so no water is needed.",
     {"The gametophyte becomes larger": "is wrong because the gametophyte becomes much smaller", "The plants lose their roots": "is wrong because roots become better developed", "Seeds are replaced by spores": "is the wrong way round"}, "Pages 16-18")
idea("hard", AL, "In ferns, what is the **dominant** plant that we normally see?", "The sporophyte",
     "The leafy fern plant produces spores, so it is the **sporophyte**. The gametophyte is a tiny, heart-shaped plant.",
     {"The gametophyte": "is dominant in mosses, not ferns", "The zygote": "is a single cell that grows into the sporophyte", "The spore": "is a single cell that grows into the gametophyte"}, "Page 17")
idea("hard", AL, "What forms when two filaments of *Spirogyra* **conjugate**?", "A zygospore",
     "The contents of two cells join to form a zygote. It grows a thick wall and becomes a **zygospore**, which can survive dry conditions.",
     {"A seed": "is formed only by seed plants", "A frond": "is the leaf of a fern", "A capsule": "is the spore case of a moss"}, "Page 15")
idea("hard", SE, "A plant has fibrous roots, leaves with parallel veins and **no secondary growth**. Which plant is it?", "Oil palm",
     "All three are features of a **monocotyledon**. Palms, grasses and cereals belong to this group.",
     {"Hibiscus": "is a dicotyledon with net-veined leaves", "Mango": "is a dicotyledon that grows thicker every year", "Cowpea": "is a dicotyledon with a tap root"}, "Pages 18-19")
idea("hard", SE, "To which group does **yam** (*Dioscorea*) belong?", "Monocotyledons",
     "Yam has flower parts in threes and scattered vascular bundles, so it is a **monocotyledon**, even though its leaves look net-veined.",
     {"Dicotyledons": "is a common mistake, caused by the broad, net-veined leaves", "Gymnosperms": "have naked seeds in cones", "Pteridophytes": "are ferns, which have no seeds"}, "Correct botany; the book (page 18) lists yam as a dicotyledon")
idea("hard", AL, "Which row correctly matches each plant group with its **example**?", "Bryophyte: moss; pteridophyte: fern",
     "**Bryophytes** are mosses and liverworts. **Pteridophytes** are ferns.",
     {"Bryophyte: fern; pteridophyte: moss": "has the two examples swapped", "Bryophyte: *Spirogyra*; pteridophyte: pine": "is wrong because *Spirogyra* is an alga and pine is a gymnosperm",
      "Bryophyte: liverwort; pteridophyte: maize": "is wrong because maize is a flowering plant"}, "Pages 15-18")
idea("hard", SE, "Which reason best explains why **angiosperms** are the most successful land plants?", "Their seeds are protected and spread by fruits",
     "Flowers help pollination, and **fruits** protect seeds and help to carry them to new places.",
     {"They are the only plants with chlorophyll": "is wrong because all plant groups have chlorophyll", "They are the only plants with seeds": "is wrong because gymnosperms have seeds too", "They need water for fertilisation": "is wrong because their gametes do not swim"}, "Page 18")

paper.write(sys.argv[1])
