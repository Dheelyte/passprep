r"""SS3 Reproductive behaviour and metamorphosis questions (Modern Biology, Chapter 22, pages 464-469 and Chapter 23, pages 478-487).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss3-reproductive-behaviour-and-metamorphosis.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Reproduction")
calc, idea = paper.calc, paper.idea

RB, ME = "Reproductive behaviour", "Growth and Development / Metamorphosis in insects and toads"

# ======================= EASY =======================
idea("easy", ME, "What is **metamorphosis**?", "The change from a young form to a very different adult",
     "Insects and **toads** show it.",
     {"The change of colour to match the surroundings": "is camouflage", "The movement of animals to a new place": "is migration", "The joining of a male and a female gamete": "is fertilisation"}, "Pages 478 and 480")
idea("easy", ME, "The **larva** of a butterfly is called a", "caterpillar",
     "It feeds on **leaves** and grows fast.",
     {"maggot": "is the larva of a housefly", "wriggler": "is the larva of a mosquito", "tadpole": "is the larva of a toad"}, "Page 481")
idea("easy", ME, "What is the young of a **toad** called?", "Tadpole",
     "It lives in **water** and breathes with gills at first.",
     {"Nymph": "is the young of a grasshopper or cockroach", "Chick": "is the young of a bird", "Fry": "is the young of a fish"}, "Page 478")
idea("easy", RB, "What is **courtship**?", "Behaviour that attracts a mate",
     "Examples are the **peacock's** tail display and the croaking of toads.",
     {"Behaviour that frightens a predator": "is a form of defence", "Behaviour of a mother feeding her young": "is parental care", "Behaviour of animals sharing food": "is social behaviour"}, "Page 464")
idea("easy", ME, "In which stage does a housefly **not feed or move about**?", "Pupa",
     "Great changes take place inside the **pupa** before the adult comes out.",
     {"Larva": "feeds and grows", "Adult": "flies and feeds", "Maggot": "is another name for the larva"}, "Pages 481 and 484")
idea("easy", RB, "How does the male **toad** attract females?", "By croaking",
     "Toads breed in the **rainy season**, near ponds, at night.",
     {"By building a nest in a tree": "is done by some birds", "By spreading a bright tail": "is done by the peacock", "By giving off light": "is done by fireflies"}, "Pages 464 and 468")
idea("easy", ME, "Which insect has **incomplete** metamorphosis?", "Cockroach",
     "Its young, the **nymph**, looks like a small adult without wings.",
     {"Butterfly": "has a larva and a pupa", "Housefly": "has a larva and a pupa", "Mosquito": "has a larva and a pupa"}, "Pages 480-484")
idea("easy", RB, "Which colour does the head of a dominant male **agama lizard** usually have?", "Orange",
     "He nods and shows his bright colours to warn off other **males**.",
     {"Green": "is not the usual colour", "White": "is not the usual colour", "Purple": "is not the usual colour"}, "Page 468")

# ======================= MEDIUM =======================
idea("medium", ME, "What is the order of the stages in **complete** metamorphosis?", "Egg, larva, pupa, adult",
     "The adult insect is also called the **imago**.",
     {"Egg, nymph, adult": "is incomplete metamorphosis", "Egg, pupa, larva, adult": "is wrong because the larva comes before the pupa", "Larva, egg, adult, pupa": "is wrong because the egg comes first"}, "Page 481")
idea("medium", ME, "What is the stage between one **moult** and the next in an insect called?", "Instar",
     "A cockroach nymph passes through **several** of these before it is an adult.",
     {"Pupa": "is the resting stage in complete metamorphosis", "Imago": "is the adult insect", "Ootheca": "is the egg case of a cockroach"}, "Pages 480-481")
idea("medium", ME, "What change takes place when a tadpole becomes a **toad**?", "The gills are replaced by lungs",
     "The **tail** is absorbed, and legs grow.",
     {"The lungs are replaced by gills": "is the wrong way round", "The legs are replaced by fins": "is not true", "The skin is replaced by scales": "is not true"}, "Page 480")
idea("medium", ME, "Which hormone controls the change of a **tadpole** into a toad?", "Thyroxine",
     "Tadpoles without it grow large but never become **toads**.",
     {"Insulin": "controls blood sugar", "Oestrogen": "is a female sex hormone", "Adrenaline": "prepares the body for danger"}, "Page 480")
idea("medium", ME, "Tadpoles eat plants, but adult toads eat **insects**. What change in the gut goes with this?", "The intestine becomes shorter",
     "**Plant food** needs a long gut for digestion.",
     {"The intestine becomes longer": "is the opposite", "The stomach disappears": "is not true", "Rows of grinding teeth appear": "is wrong because toads have no such teeth"}, "Pages 479-480")
idea("medium", RB, "Why does the female **mouth-brooding tilapia** lay far fewer eggs than most fishes?", "She protects the eggs and young in her mouth",
     "More of them **survive**, so fewer are needed.",
     {"She eats most of the eggs": "is not the reason", "She has only one ovary cell": "is not true", "Her eggs need no sperms": "is not true"}, "Pages 467-468")
idea("medium", RB, "In which group is **parental care** most highly developed?", "Mammals",
     "The young are fed on **milk** and are taught and protected for weeks or years.",
     {"Fishes": "mostly give no care", "Amphibians": "mostly give no care", "Reptiles": "mostly leave their eggs to hatch alone"}, "Page 448")
idea("medium", RB, "Salmon swim from the sea **up rivers** to lay their eggs. This is an example of", "breeding migration",
     "They return to the river where they were **hatched**.",
     {"courtship display": "is behaviour that attracts a mate", "territorial behaviour": "is the defence of an area", "seasonal hibernation": "is sleep through the winter"}, "Page 466")
idea("medium", ME, "Which stage of the **mosquito** is comma-shaped, lives in water and does not feed?", "Pupa",
     "It breathes through two small **trumpets** at the surface.",
     {"Egg": "does not move about", "Larva": "feeds on tiny particles in the water", "Adult": "lives in the air"}, "Page 485")
idea("medium", RB, "What is one use of a **territory** to a breeding pair of birds?", "It gives them enough food for their young",
     "It also reduces **fighting** once the borders are known.",
     {"It keeps all insects away": "would leave them without food", "It makes their eggs hatch without warmth": "is not possible", "It helps them to join a large flock": "is wrong because territories keep others out"}, "Page 466")
idea("medium", ME, "How does the **nymph** of a grasshopper differ from the adult?", "It has no working wings and cannot breed",
     "It has the same **shape and food** as the adult.",
     {"It lives in water and has gills": "is not true", "It feeds on blood and not leaves": "is not true", "It has eight legs and no head": "is not true"}, "Pages 481-482")

# ======================= HARD =======================
idea("hard", ME, "Why is **complete** metamorphosis said to be an advantage to an insect species?", "Larva and adult use different food and places",
     "They do not **compete**, so the habitat can support more of them.",
     {"The insect needs no food at any stage": "is not true", "The insect grows larger at every stage": "is wrong because adults do not grow", "The adult lives for many years": "is wrong because most adults live only a short time"}, "Page 481")
idea("hard", ME, "To reduce houseflies, a town covers its rubbish and empties the bins **every three days**. Why is this better than every three weeks?", "It breaks the life cycle before adults form",
     "Egg to adult takes about one to three **weeks**, so the eggs and maggots are carried away.",
     {"Flies cannot count more than three days": "is not the reason", "Flies lay eggs only once in three weeks": "is not true", "Old rubbish kills the maggots": "is wrong because maggots feed on it"}, "Page 484")
idea("hard", ME, "Pouring a little **oil** on a pond kills mosquito larvae and pupae but not their eggs in dry soil. How does the oil kill?", "It blocks their breathing tubes at the surface",
     "Both stages breathe **air**, not dissolved oxygen.",
     {"It poisons their food at the bottom": "is not the main way", "It makes the water too hot": "is not true", "It dissolves their wings": "is wrong because they have no wings"}, "Pages 193 and 485")
idea("hard", RB, "Fireflies of different species flash in **different patterns**. What is the benefit?", "They find mates of their own species",
     "This prevents wasted **mating** between species.",
     {"They can see their food more clearly": "is not the main benefit", "They keep warm at night": "is wrong because their light gives almost no heat", "They all lay their eggs together": "is not the result"}, "Pages 464-465")
idea("hard", ME, "**Iodine** is added to pond water that has none. Tadpoles in it soon grow legs, but those in water without iodine do not. What is the best explanation?", "Iodine is needed to make thyroxine",
     "**Thyroxine** starts the change into a toad.",
     {"Iodine is a food rich in protein": "is wrong because it is a mineral", "Iodine kills the parents of the tadpoles": "is not the reason", "Iodine turns starch into legs": "is not possible"}, "Pages 397 and 480")
idea("hard", ME, "The **tsetse fly** gives birth to one larva at a time. Compared with the housefly, what follows from this?", "Its numbers rise slowly, so killing adults is effective",
     "A **housefly** lays hundreds of eggs, so its numbers recover quickly.",
     {"Its numbers rise faster than those of the housefly": "is wrong because it has far fewer young", "Its larvae are easy to kill in rotting matter": "is wrong because the larva grows inside the mother", "Its larvae must spend three weeks in water": "is not true"}, "Pages 484-485")
idea("hard", RB, "In many birds the **male** is brightly coloured but the **female** is dull. How does this help?", "He attracts mates, and she is hidden on the nest",
     "The female often sits on the **eggs** and must not be noticed.",
     {"She attracts mates, and he is hidden on the nest": "is the wrong way round", "Both are easily seen by predators": "would not help", "She can then lay coloured eggs": "is not the reason"}, "Pages 464-467")

paper.write(sys.argv[1])
