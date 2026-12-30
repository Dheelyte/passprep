r"""SS3 Adaptation, competition and social animals questions (Modern Biology, Chapter 24, pages 518-532).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss3-adaptation-and-social-animals.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Variation and Evolution")
calc, idea = paper.calc, paper.idea

CS, SA, AC, SO = "Competition for survival", "Structural adaptations", "Adaptive colouration", "Social animals and behaviour"

# ======================= EASY =======================
idea("easy", AC, "An animal that looks like its **surroundings** and is hard to see is using", "camouflage",
     "A green **grasshopper** in green grass is an example.",
     {"hibernation": "is sleeping through the winter", "courtship": "is attracting a mate", "migration": "is moving to another place"}, "Pages 520 and 523")
idea("easy", AC, "Which animal can **change its colour** quickly?", "Chameleon",
     "It has pigment cells called **chromatophores** in its skin.",
     {"Goat": "cannot change its colour", "Tortoise": "cannot change its colour", "Pigeon": "cannot change its colour"}, "Pages 523-524")
idea("easy", SO, "Which of these is a **social** insect?", "Honey-bee",
     "Bees, termites, ants and some wasps live in large **colonies** and share the work.",
     {"Housefly": "does not live in an organised colony", "Mosquito": "does not live in an organised colony", "Butterfly": "lives alone for most of its life"}, "Page 528")
idea("easy", SO, "Which member of a bee colony **lays the eggs**?", "Queen",
     "There is normally only **one** queen in a hive.",
     {"Worker": "is a female that does not normally lay eggs", "Drone": "is a male", "Soldier": "is found among termites, not honey-bees"}, "Pages 529-530")
idea("easy", SO, "Which termites **defend** the nest?", "Soldiers",
     "They have large heads with strong **jaws**, or a snout that squirts a sticky fluid.",
     {"Workers": "build the nest and collect food", "Queens": "lay eggs", "Kings": "mate with the queen"}, "Pages 486 and 530")
idea("easy", SA, "What use are the **webbed feet** of a duck?", "Swimming",
     "The skin between the toes pushes against the **water**.",
     {"Scratching for food": "is what the strong claws of a fowl do", "Holding prey": "is what the talons of a hawk do", "Perching on wires": "is what the thin toes of a sparrow do"}, "Page 520")
idea("easy", CS, "What is **competition** in biology?", "The struggle for something that is in short supply",
     "Organisms compete for food, **space**, light, water and mates.",
     {"The living together of two species to help each other": "is mutualism", "The feeding of an organism on dead matter": "is saprophytism", "The movement of a population to a new area": "is migration"}, "Page 518")
idea("easy", SA, "Which feature protects a **tortoise** from its enemies?", "Hard shell",
     "It pulls its head and legs inside when it is in **danger**.",
     {"Sharp horns": "are found in cattle and antelopes", "Long spines": "are found in hedgehogs and porcupines", "Bad smell": "is used by the skunk"}, "Page 520")

# ======================= MEDIUM =======================
idea("medium", CS, "Which competition is usually the **strongest**?", "Between members of the same species",
     "They need exactly the **same things**. This is intraspecific competition.",
     {"Between a tree and a bird": "is wrong because they need different things", "Between two different species": "is usually weaker, because their needs differ", "Between a lion and the grass it lies on": "is not competition"}, "Page 519")
idea("medium", AC, "The bright yellow and black stripes of a **wasp** are an example of", "warning colouration",
     "They tell birds that the wasp is **harmful**.",
     {"counter-shading": "is a dark back and a pale belly", "camouflage": "hides an animal", "albinism": "is lack of pigment"}, "Page 524")
idea("medium", AC, "A harmless fly has the **same stripes** as a wasp. How does this help the fly?", "Predators avoid it",
     "This is **mimicry**.",
     {"It can sting its enemies": "is wrong because it has no sting", "Wasps feed it": "is not true", "It can fly faster": "has nothing to do with its stripes"}, "Pages 521 and 524")
idea("medium", AC, "Many fishes are **dark above and pale below**. What is this called, and what is its use?", "Counter-shading; hides them from above and below",
     "From above they match the dark water, and from below they match the **bright** sky.",
     {"Mimicry; makes them look like birds": "is not true", "Warning colour; frightens larger fishes": "is wrong because these colours are not bright", "Disruptive colour; attracts mates": "is wrong because it hides the shape and does not attract mates"}, "Page 523")
idea("medium", SO, "What do honey-bees tell one another by the **waggle dance**?", "The direction and distance of food",
     "The **angle** of the dance shows the direction compared with the sun.",
     {"The age of the queen": "is not shown", "The number of eggs in the hive": "is not shown", "The size of an enemy": "is not shown"}, "Page 530")
idea("medium", SO, "What decides whether a female bee larva becomes a **queen or a worker**?", "The food it is given",
     "A larva fed only on **royal jelly** becomes a queen.",
     {"The size of the egg shell": "is not the cause", "Whether the egg was fertilised": "decides whether it is female or male", "The time of day it hatches": "is not the cause"}, "Page 529")
idea("medium", SO, "Hens in a flock **peck** those below them but not those above them. This is called", "a dominance hierarchy (peck order)",
     "It cuts down **fighting**, because each bird knows its place.",
     {"a territorial display": "is the defence of an area", "a courtship dance": "is a way of attracting a mate", "a caste system": "is found in social insects"}, "Page 527")
idea("medium", SA, "Desert mammals often have very **large ears**. What is the main use of this?", "To lose heat",
     "Many **blood vessels** lie near the surface of the ears.",
     {"To store water": "is not possible in the ears", "To keep the body warm": "is the opposite; small ears save heat", "To make food": "is wrong because animals cannot make food"}, "Page 522")
idea("medium", SA, "Some animals sleep through the **hot, dry** season. This is called", "aestivation",
     "The African **lungfish** does this in dry mud.",
     {"hibernation": "is sleep through the cold season", "migration": "is a journey to another place", "metamorphosis": "is a change of form"}, "Page 526")
idea("medium", SO, "Give one **advantage** of living in a herd.", "Danger is noticed sooner",
     "Many **eyes and ears** are on the watch, and the young are better protected.",
     {"Food lasts longer": "is wrong because more animals share the food", "Disease spreads less easily": "is wrong because it spreads more easily", "No member is ever eaten": "is not true"}, "Pages 527-528")
idea("medium", SA, "What is the use to a **house lizard** of dropping its tail when it is caught?", "The predator is distracted while it escapes",
     "The tail goes on **moving** for a while, and a new one grows later.",
     {"The tail grows into a new lizard": "is not possible", "The tail poisons the predator": "is not true", "The lizard runs faster to find food": "is not the main use"}, "Page 527")

# ======================= HARD =======================
idea("hard", CS, "Two kinds of bird live in the same tree. One feeds on insects at the **top** and the other on fruits **lower down**. Why can both live there?", "They have different niches",
     "They hardly **compete**, because their food and feeding places differ.",
     {"They belong to the same species": "is not true", "They take turns to live in the tree": "is not stated", "They feed on each other's eggs": "is not stated"}, "Pages 142 and 519")
idea("hard", AC, "The **leopard's** spots are not the colour of leaves, yet it is hard to see in a tree. How do the spots work?", "They break up the outline of its body",
     "This is **disruptive** colouration. The spots look like patches of light and shade.",
     {"They change colour as it moves": "is not true", "They shine and blind its prey": "is not true", "They warn its prey to stay away": "is wrong because a hunter must not be noticed"}, "Pages 523-524")
idea("hard", SO, "A worker bee **dies** after it stings a large animal, yet stinging is common. How can such behaviour be useful?", "It protects the queen, who passes on the same genes",
     "Workers are the queen's **daughters**, so their family genes survive.",
     {"It gives the worker a longer life": "is wrong because the worker dies", "It lets the worker lay more eggs": "is wrong because the worker dies", "It teaches the other workers to fly": "is not true"}, "Pages 528-529")
idea("hard", AC, "Mimics must be **fewer** than the harmful animals they copy. Why?", "Predators would otherwise learn that the pattern is safe",
     "A bird that eats many **harmless** copies will not avoid the pattern.",
     {"Mimics need the harmful animals as food": "is not true", "Harmful animals would otherwise lose their poison": "is not true", "Predators can count how many mimics there are": "is not how it works"}, "Pages 521 and 524")
idea("hard", CS, "**Maize** is planted very close together on one plot and well spaced on another. The close plants are thin with small cobs. What is the cause?", "Intraspecific competition for light, water and minerals",
     "The plants are all of the **same species**, so their needs are the same.",
     {"Interspecific competition with weeds": "is not stated; the plants differ only in spacing", "Lack of pollinating insects": "is wrong because maize is wind-pollinated", "Mutualism between the maize plants": "is wrong because they harm one another"}, "Pages 518-519")
idea("hard", SA, "The **Arctic** fox has small ears and thick fur, but the desert fox has large ears and thin fur. What does this comparison show?", "Related animals adapt to different climates",
     "Small ears lose little **heat**, and large ears lose much.",
     {"The desert fox needs to hear better at night only": "is not the main reason for all the differences", "The Arctic fox is an older species": "cannot be told from these facts", "Climate has no effect on animals": "is the opposite of what is shown"}, "Page 522")
idea("hard", SO, "If the **queen** of a termite nest dies and is not replaced, the nest slowly dies out. Why?", "Workers and soldiers cannot reproduce",
     "Old termites are no longer **replaced**.",
     {"Workers refuse to feed themselves": "is not the main reason", "The queen builds the nest alone": "is wrong because workers build it", "The queen feeds all the others": "is wrong because workers feed her"}, "Pages 486-487 and 530")

paper.write(sys.argv[1])
