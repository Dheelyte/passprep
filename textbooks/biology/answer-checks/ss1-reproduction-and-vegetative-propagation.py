r"""SS1 Reproduction in simple organisms and vegetative propagation questions (Modern Biology, Chapter 11, pages 252-260).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss1-reproduction-and-vegetative-propagation.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Cell Biology")
calc, idea = paper.calc, paper.idea

RS, VP = "Reproduction in simple organisms", "Vegetative propagation"

# ======================= EASY =======================
idea("easy", RS, "How does ***Amoeba*** usually reproduce?", "By binary fission",
     "The nucleus divides, then the cell splits into **two** equal cells.",
     {"By budding": "is how yeast and *Hydra* reproduce", "By laying eggs": "is wrong because a single cell has no egg-laying organs", "By forming seeds": "is done only by seed plants"}, "Pages 239 and 253")
idea("easy", RS, "How does **yeast** usually reproduce?", "Budding",
     "A small outgrowth, or **bud**, forms on the parent cell and may break off.",
     {"Binary fission": "is common in bacteria and *Amoeba*", "Fragmentation": "is common in *Spirogyra*", "Pollination": "takes place in flowering plants"}, "Page 253")
idea("easy", RS, "How many parents are needed for **asexual** reproduction?", "One",
     "No gametes join, so **one parent** is enough.",
     {"Two": "is usual in sexual reproduction", "Three": "is never needed", "None": "is wrong because every living thing comes from another"}, "Pages 253 and 260")
idea("easy", RS, "What is formed when a male gamete and a female gamete **join**?", "Zygote",
     "The joining of gametes is called fertilisation, and the new cell is the **zygote**.",
     {"Spore": "is formed without the joining of gametes", "Bud": "is an outgrowth of the parent", "Embryo sac": "is found in the ovule of a flower before fertilisation"}, "Page 257")
idea("easy", VP, "Which crop is usually grown from **stem cuttings**?", "Cassava",
     "A piece of **cassava stem** with buds is planted, and roots grow from it.",
     {"Maize": "is grown from seeds", "Cowpea": "is grown from seeds", "Rice": "is grown from seeds"}, "Page 256")
idea("easy", VP, "**Ginger** is an example of which storage organ?", "Rhizome",
     "A **rhizome** is an underground stem that grows sideways. It has nodes, buds and scale leaves.",
     {"Bulb": "is found in onion", "Root tuber": "is found in sweet potato", "Corm": "is found in cocoyam"}, "Pages 254-255")
idea("easy", VP, "By which structure does **banana** usually spread?", "Sucker",
     "A **sucker** is a side shoot that grows from the underground stem and forms a new plant.",
     {"Seed": "is not normally found in the bananas we eat", "Runner": "is a weak stem that creeps on top of the soil", "Bulb": "is found in onion and garlic"}, "Pages 254-255")
idea("easy", VP, "The new plant grows from the **leaf** in which of these?", "*Bryophyllum*",
     "Small **buds** form along the edges of its leaves, fall off and grow.",
     {"Yam": "grows from a tuber", "Pineapple": "grows from suckers or the crown", "Onion": "grows from a bulb or seeds"}, "Page 255")

# ======================= MEDIUM =======================
idea("medium", RS, "What is one **advantage** of asexual reproduction?", "Many offspring are produced quickly",
     "It needs only one parent, so a good place can be **filled** fast.",
     {"The offspring are all different": "is an advantage of sexual reproduction", "The offspring can survive any change": "is wrong because they are alike, so one disease can kill them all", "It produces resistant zygospores": "is wrong because zygospores come from sexual reproduction"}, "Pages 253 and 260")
idea("medium", RS, "What are the offspring of asexual reproduction called because they are **identical** to the parent?", "Clones",
     "They are formed by **mitosis**, so they have the same genes as the parent.",
     {"Hybrids": "are offspring of two different kinds of parent", "Mutants": "have a changed gene or chromosome", "Gametes": "are sex cells"}, "Page 253")
idea("medium", RS, "How does a ***Spirogyra*** filament reproduce asexually?", "A piece breaks off and grows",
     "This is called **fragmentation**. Each piece forms a new filament.",
     {"It forms a bud at one end": "is wrong because budding is seen in yeast and *Hydra*", "It forms a zygospore": "is wrong because this is part of sexual reproduction", "It splits lengthwise into two": "is wrong because the filament breaks across"}, "Page 253")
idea("medium", RS, "What takes place during **conjugation** in *Paramecium*?", "Two cells exchange nuclear material",
     "The two cells lie side by side, exchange **nuclei** and then separate.",
     {"One cell splits into four": "is wrong because conjugation needs two cells", "A bud grows on the parent": "describes budding", "Sperm swim to an egg": "is wrong because *Paramecium* makes no sperm or egg"}, "Page 258")
idea("medium", RS, "*Hydra* can be a **hermaphrodite**. What does this mean?", "One animal has both testis and ovary",
     "The sperm of one *Hydra* usually fertilise the egg of **another**.",
     {"It reproduces only by budding": "is wrong because it can also reproduce sexually", "It has neither testis nor ovary": "is the opposite of the meaning", "It changes from male to female each day": "is not what the word means"}, "Page 258")
idea("medium", VP, "In grafting, what is the **stock**?", "The rooted plant that receives the scion",
     "The **scion** is the shoot or bud with the wanted fruit. The stock gives it a strong root system.",
     {"The shoot or bud with the wanted fruit": "is the scion", "The string that ties the parts together": "only holds the joint in place", "The seed from which the plant grew": "is not part of grafting"}, "Page 256")
idea("medium", VP, "Why must the **cambium** of the scion touch the cambium of the stock?", "So that the two can grow together",
     "The **cambium** divides and forms new tissue that joins the xylem and phloem of both parts.",
     {"So that water cannot pass between them": "is the opposite of what is needed", "So that pollination can take place": "is wrong because grafting is not sexual reproduction", "So that the leaves stay green": "is not the direct reason"}, "Pages 256-257")
idea("medium", VP, "What is done in **marcotting** (air layering)?", "A ring of bark is removed and covered with moist soil",
     "**Roots** grow from the ringed part. The branch is then cut off and planted.",
     {"A branch is bent down and buried in the soil": "describes ordinary layering", "A bud is put into a T-shaped cut": "describes budding", "A leaf is laid on wet sand": "describes growing plants from leaves"}, "Page 256")
idea("medium", VP, "An onion **bulb** stores food mainly in its", "fleshy leaves",
     "The stem is only a short disc at the base. The thick **leaf bases** hold the food.",
     {"roots": "are thin and only absorb water", "stem": "is very short in a bulb", "flowers": "are used for reproduction"}, "Pages 254-255")
idea("medium", VP, "Which is a **stem tuber**?", "Yam",
     "A **stem tuber** has buds from which new shoots grow. Irish potato is another example.",
     {"Sweet potato": "is a root tuber", "Carrot": "is a swollen tap root", "Onion": "is a bulb"}, "Page 255")
idea("medium", VP, "Why do farmers grow oranges by **budding** instead of from seeds?", "The trees bear fruit sooner and are like the parent",
     "Trees grown from **seeds** take many years and may not have the wanted qualities.",
     {"The trees need no water or minerals": "is wrong because all plants need them", "The trees produce fruits with more variety": "is wrong because the fruits are the same as the parent's", "The trees never get diseases": "is wrong because budded trees can still become diseased"}, "Page 256")

# ======================= HARD =======================
idea("hard", RS, "Which condition usually leads *Hydra* or *Chlamydomonas* to reproduce **sexually** rather than asexually?", "Shortage of food or cold weather",
     "The **zygote** gets a thick wall and can wait until conditions are better.",
     {"Plenty of food and warmth": "favours asexual reproduction", "A very large body size": "does not decide the method", "Constant light all year": "is not the usual signal"}, "Pages 253 and 257")
idea("hard", RS, "Why does sexual reproduction help a species to **survive changes** in its surroundings?", "The offspring vary, so some may cope",
     "Variation comes from **meiosis** and from mixing the genes of two parents.",
     {"The offspring are all exactly alike": "describes asexual reproduction", "It produces more offspring in less time": "describes asexual reproduction", "It needs only one parent": "describes asexual reproduction"}, "Pages 257 and 260")
calc("hard", RS, "One yeast cell makes one bud every **2 hours**, and every bud then does the same. If none die, how many cells will there be after 8 hours?", "16",
     "The number doubles every 2 hours. There are $8 \\div 2 = 4$ doublings: $2^4 = 16$.",
     {"8": (2 * 4, "multiplies 2 by 4 instead of doubling 4 times"), "5": (1 + 4, "counts only the buds of the first cell"), "256": (2 ** 8, "doubles every hour")}, 2 ** (8 // 2))
idea("hard", VP, "A disease attacks one plant on a farm where all the plantains came from **suckers** of one plant. Why is the whole farm at risk?", "All the plants have the same genes",
     "If one is **not resistant**, none is. This is a disadvantage of vegetative propagation.",
     {"Suckers always carry the disease": "is wrong because healthy suckers can be used", "Plantains cannot reproduce again": "is wrong because they form new suckers", "The plants grow at different speeds": "is not the reason for the risk"}, "Pages 253 and 256")
idea("hard", VP, "Which feature shows that a rhizome is a **stem** and not a root?", "It has nodes with buds and scale leaves",
     "**Roots** never have nodes, buds or leaves.",
     {"It grows under the ground": "is also true of roots", "It stores food": "is also true of some roots, such as carrot", "It is brown": "is wrong because colour does not show this"}, "Page 255")
idea("hard", VP, "In marcotting, the ring of bark that is removed contains the **phloem**. Why does this help roots to form?", "Food from the leaves collects above the ring",
     "The **sugars and hormones** cannot pass the cut, so they gather there and help new roots to grow. The xylem still brings water.",
     {"Water can no longer reach the branch": "is wrong because the xylem is left in place", "The branch stops photosynthesis": "is wrong because its leaves still work", "The roots of the parent plant die at once": "is wrong because other branches still feed them"}, "Page 256")
idea("hard", RS, "Which row correctly matches each organism with its method of **asexual** reproduction?", "*Rhizopus*: spores; *Hydra*: budding",
     "Bread mould releases light **spores** into the air, and *Hydra* grows **buds** on its body wall.",
     {"*Rhizopus*: binary fission; *Hydra*: spores": "is wrong because neither uses the method given", "*Rhizopus*: budding; *Hydra*: binary fission": "is wrong because *Hydra* is many-celled and grows buds", "*Rhizopus*: seeds; *Hydra*: fragmentation": "is wrong because fungi have no seeds"}, "Page 253")

paper.write(sys.argv[1])
