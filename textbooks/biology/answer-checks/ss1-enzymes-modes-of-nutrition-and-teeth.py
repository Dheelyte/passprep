r"""SS1 Enzymes, modes of nutrition and teeth questions (Modern Biology, Chapter 3, pages 58-61, and Chapter 13, pages 289-291 and 297).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss1-enzymes-modes-of-nutrition-and-teeth.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Nutrition")
calc, idea = paper.calc, paper.idea

EN, MO, TE = "Enzymes", "Modes of nutrition", "Teeth and dental formulae"

# ======================= EASY =======================
idea("easy", EN, "What kind of substance are all **digestive enzymes**?", "Proteins",
     "Enzymes are **protein** molecules that speed up reactions in living things.",
     {"Vitamins": "are needed by some enzymes, but they are not enzymes", "Carbohydrates": "are broken down by some enzymes", "Fats": "are broken down by lipase"}, "Page 59")
idea("easy", MO, "How does a **mushroom** feed?", "Saprophytically",
     "It takes its food from **dead** wood and leaves.",
     {"Parasitically": "is wrong because a parasite feeds on a living host", "By photosynthesis": "is wrong because a mushroom has no chlorophyll", "By swallowing solid food": "is how most animals feed"}, "Page 60")
idea("easy", MO, "Which of these organisms is a **parasite**?", "Tapeworm",
     "The **tapeworm** lives in the intestine of its host and absorbs digested food.",
     {"Earthworm": "lives freely in the soil and feeds on dead plant matter", "Goat": "is a herbivore that feeds holozoically", "Toadstool": "is a saprophyte"}, "Page 60")
idea("easy", TE, "Which teeth are used for **biting and cutting** food?", "Incisors",
     "The **incisors** are chisel-shaped teeth at the front of the mouth.",
     {"Molars": "are broad teeth used for grinding", "Premolars": "are used for crushing and grinding", "Canines": "are pointed teeth used for tearing"}, "Pages 290-291")
idea("easy", TE, "How many **permanent teeth** does an adult human normally have?", "32",
     "There are 16 teeth in each jaw. The **milk teeth** number only 20.",
     {"20": "is the number of milk teeth", "28": "leaves out the four wisdom teeth", "42": "is the number of teeth of a dog"}, "Pages 290-291")
idea("easy", TE, "What is the **hardest** part of a tooth?", "Enamel",
     "**Enamel** covers the crown and protects the softer parts inside.",
     {"Dentine": "lies under the enamel and is like bone", "Pulp": "is soft and contains nerves and blood vessels", "Gum": "is soft tissue around the tooth"}, "Page 291")
idea("easy", EN, "Which enzyme digests **starch**?", "Amylase",
     "**Amylase**, such as ptyalin in saliva, changes starch to maltose.",
     {"Lipase": "digests fats and oils", "Pepsin": "digests proteins", "Lactase": "digests lactose, the sugar in milk"}, "Page 59")
idea("easy", MO, "Which word describes organisms that **make their own food**?", "Autotrophs",
     "Green plants and some bacteria are **autotrophs**.",
     {"Heterotrophs": "depend on food made by other organisms", "Parasites": "take food from a living host", "Carnivores": "feed on the flesh of other animals"}, "Pages 59-60")

# ======================= MEDIUM =======================
idea("medium", EN, "What happens to most human enzymes when they are **boiled**?", "They are denatured and stop working",
     "High temperature changes the **shape** of the enzyme for good, so it no longer fits its substrate.",
     {"They work faster": "is wrong because this happens only up to about 40°C", "They rest until they cool down": "describes the effect of cold, which does not destroy enzymes", "They change to amino acids": "is wrong because boiling changes the shape but does not digest the enzyme"}, "Page 59")
idea("medium", EN, "Enzymes are **specific**. What does this mean?", "Each enzyme acts on only one kind of substance",
     "For example, **lipase** acts on fats but not on starch.",
     {"Each enzyme can be used only once": "is wrong because enzymes are not used up", "Each enzyme works at any temperature": "is wrong because enzymes are easily affected by heat", "Each enzyme is found in only one species": "is wrong because many species have the same kinds of enzymes"}, "Page 59")
idea("medium", EN, "At about which temperature do **human enzymes** work best?", "37°C",
     "This is normal **body temperature**.",
     {"0°C": "is too cold, so enzymes are almost inactive", "70°C": "destroys most human enzymes", "100°C": "is the boiling point of water and destroys them"}, "Page 59")
idea("medium", MO, "Why do **carnivorous plants**, such as sundew and bladderwort, trap insects?", "To get nitrogen",
     "They grow in soils poor in **nitrates**. They still make their own sugars by photosynthesis.",
     {"To get carbon dioxide": "is wrong because they take it from the air or water", "To get chlorophyll": "is wrong because they make their own chlorophyll", "To get water": "is wrong because water comes in through other parts of the plant"}, "Pages 60 and 289")
idea("medium", MO, "What are the correct **steps** of holozoic nutrition?", "Ingestion, digestion, absorption, assimilation, egestion",
     "Food is taken in, broken down, passed into the blood, used by the cells, and the undigested part is **removed**.",
     {"Digestion, ingestion, assimilation, absorption, egestion": "is wrong because food must be taken in first", "Ingestion, absorption, digestion, egestion, assimilation": "is wrong because food must be digested before it is absorbed",
      "Egestion, ingestion, digestion, assimilation, absorption": "is wrong because egestion comes last"}, "Page 60")
idea("medium", MO, "*Rhizobium* lives in the root nodules of cowpea. What kind of **relationship** is this?", "Mutualism",
     "**Both** partners gain. The bacteria give the plant nitrogen compounds, and the plant gives them sugars.",
     {"Parasitism": "harms one partner, but neither is harmed here", "Saprophytism": "is feeding on dead matter", "Commensalism": "helps one partner and does not affect the other"}, "Page 60")
idea("medium", TE, "Which teeth are **long and pointed** in dogs and lions?", "Canines",
     "**Canines** hold and tear the prey.",
     {"Incisors": "are small in dogs and are used to scrape meat from bones", "Premolars": "are used to slice and crush", "Molars": "are used to crush bones"}, "Pages 291 and 297")
idea("medium", TE, "Which part of a tooth contains **nerves and blood vessels**?", "Pulp cavity",
     "The **pulp** brings food and oxygen to the living part of the tooth. We feel pain when decay reaches it.",
     {"Enamel": "has no living cells", "Crown": "is the part of the tooth above the gum", "Cement": "holds the root in the jaw"}, "Page 291")
idea("medium", TE, "What causes **tooth decay**?", "Acids made by bacteria from sugary food",
     "The **acid** slowly dissolves the enamel. Brushing after meals removes the food and the bacteria.",
     {"Acids from the stomach only": "is wrong because the acid is made in the mouth by bacteria", "Too much calcium in the diet": "is wrong because calcium makes teeth stronger", "Brushing the teeth every day": "helps to prevent decay"}, "Page 291")
calc("medium", TE, r"The dental formula of a human is $i\frac{2}{2}$, $c\frac{1}{1}$, $pm\frac{2}{2}$, $m\frac{3}{3}$. How many **premolars** are there in the whole mouth?", "8",
     "The formula shows **one side** of the mouth. There are $2 + 2 = 4$ premolars on one side, so $4 \\times 2 = 8$ in all.",
     {"4": (2 + 2, "counts only one side of the mouth"), "2": (2, "counts only one side of one jaw"), "16": (16, "is the number of all the teeth on one side")}, (2 + 2) * 2)
idea("medium", MO, "How do **chemosynthetic** bacteria get energy to make food?", "By oxidising simple inorganic substances",
     "For example, nitrifying bacteria oxidise **ammonia** to nitrites. They do not need light.",
     {"By absorbing sunlight with chlorophyll": "describes photosynthesis", "By digesting dead plants and animals": "describes saprophytes", "By living inside a host": "describes parasites"}, "Pages 59-60")

# ======================= HARD =======================
calc("hard", TE, r"The dental formula of a dog is $i\frac{3}{3}$, $c\frac{1}{1}$, $pm\frac{4}{4}$, $m\frac{2}{3}$. How many teeth does it have **in all**?", "42",
     "One side has $(3 + 1 + 4 + 2) + (3 + 1 + 4 + 3) = 10 + 11 = 21$ teeth. The whole mouth has $21 \\times 2 = 42$.",
     {"21": (10 + 11, "counts only one side of the mouth"), "40": (10 * 4, "uses the upper jaw figures for both jaws"), "44": (11 * 4, "uses the lower jaw figures for both jaws")}, (3 + 1 + 4 + 2 + 3 + 1 + 4 + 3) * 2)
idea("hard", TE, r"The dental formula of an animal is $i\frac{0}{3}$, $c\frac{0}{1}$, $pm\frac{3}{3}$, $m\frac{3}{3}$. How does this animal most likely feed?", "It crops grass and grinds it",
     "It has **no upper incisors or canines**, but many grinding teeth. This is the dental formula of a sheep, a herbivore.",
     {"It tears flesh from its prey": "is wrong because it has no upper canines for tearing", "It gnaws hard nuts": "is wrong because gnawing needs upper and lower incisors", "It eats both meat and plants": "is wrong because an omnivore has all four kinds of teeth"}, "Pages 291 and 297; JAMB syllabus, B2(d)(iii)")
idea("hard", EN, """Equal amounts of starch and saliva were kept at different temperatures. The time taken for all the starch to disappear was:

| Temperature (°C) | Time (min) |
|---|---|
| 10 | 25 |
| 25 | 10 |
| 37 | 3 |
| 80 | Starch still present |

At which temperature did the enzyme work **fastest**?""", "37°C",
     "The starch disappeared in the **shortest time** at 37°C.",
     {"10°C": "is wrong because the reaction took the longest time there", "25°C": "is wrong because it took 10 minutes, longer than at 37°C", "80°C": "is wrong because the enzyme was destroyed and starch remained"}, "Page 59")
idea("hard", EN, "In what way are enzymes **like** inorganic catalysts?", "They are not used up in the reaction",
     "A **small amount** of enzyme can act on a large amount of substrate, again and again.",
     {"They are not affected by heat": "is wrong because enzymes are destroyed by strong heat", "They work equally well at any pH": "is wrong because each enzyme has a pH at which it works best", "They act on every kind of substance": "is wrong because enzymes are specific"}, "Page 59")
idea("hard", MO, "**Mistletoe** (*Loranthus*) has green leaves but grows on cocoa and citrus trees. Why is it called a partial parasite?", "It takes water and minerals from its host but makes its own food",
     "Its suckers grow into the **xylem** of the host. Its green leaves carry out photosynthesis.",
     {"It takes all its food from the host": "describes a total parasite, such as dodder", "It lives on dead branches only": "describes a saprophyte", "It gives the host sugars in return for shelter": "would be mutualism, but mistletoe harms its host"}, "Page 290")
idea("hard", EN, "Which statement about the effect of **pH** on enzymes is correct?", "Pepsin works best in acid, and trypsin in alkali",
     "**Pepsin** works in the acidic stomach. **Trypsin** works in the alkaline small intestine.",
     {"All enzymes work best at pH 7": "is wrong because some need acid or alkaline conditions", "Pepsin works best in alkali, and trypsin in acid": "has the two swapped", "pH has no effect on enzymes": "is wrong because the wrong pH slows or destroys an enzyme"}, "Page 59")
idea("hard", TE, "Why can the teeth of a **sheep** keep growing, while those of a human cannot?", "The hole at the root stays wide open",
     "A wide opening lets in plenty of **blood**, so the tooth grows as fast as chewing wears it down. In human teeth the opening becomes very narrow.",
     {"Sheep teeth have no pulp": "is wrong because the pulp is needed for growth", "Human teeth have no enamel": "is wrong because human teeth are covered with enamel", "Sheep teeth are never worn down": "is wrong because grinding grass wears them down quickly"}, "Page 291 (closed teeth); JAMB syllabus, B2(d)(iii)")

paper.write(sys.argv[1])
