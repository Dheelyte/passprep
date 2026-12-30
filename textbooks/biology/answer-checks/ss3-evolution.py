r"""SS3 Theories and evidence of evolution questions (Modern Biology, Chapter 24, pages 518-519 and 532-540).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss3-evolution.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Variation and Evolution")
calc, idea = paper.calc, paper.idea

TE, EE = "Theories of evolution", "Evidence of evolution"

# ======================= EASY =======================
idea("easy", TE, "What is **organic evolution**?", "The slow change of living things over a very long time",
     "New **species** arise from earlier ones.",
     {"The growth of a child into an adult": "is development", "The change of a tadpole into a toad": "is metamorphosis", "The movement of the continents": "is not about living things"}, "Page 532")
idea("easy", TE, "Who proposed the theory of **natural selection**?", "Charles Darwin",
     "His book, *On the Origin of Species*, came out in **1859**.",
     {"Gregor Mendel": "is known for the laws of inheritance", "Robert Hooke": "first described cells", "Louis Pasteur": "is known for his work on germs"}, "Pages 532-533")
idea("easy", EE, "The remains of organisms kept in **rocks** for millions of years are called", "fossils",
     "They are found mostly in **sedimentary** rocks.",
     {"crystals": "are not remains of organisms", "minerals": "are not remains of organisms", "embryos": "are young organisms before birth or hatching"}, "Page 536")
idea("easy", TE, "Which scientist believed in the **use and disuse** of body parts?", "Lamarck",
     "He thought that changes gained in life could be **passed on** to the young.",
     {"Darwin": "put forward natural selection", "Mendel": "studied inheritance in peas", "Morgan": "worked on fruit flies"}, "Page 533")
idea("easy", TE, "In 'survival of the fittest', who are the **fittest**?", "Those best suited to their environment",
     "They live longer and leave more **young**.",
     {"Those that are the largest in size": "is wrong because small organisms may be better suited", "Those that do the most exercise": "is not the meaning", "Those that live alone": "is not the meaning"}, "Page 533")
idea("easy", EE, "The arm of a man and the wing of a bird have the **same basic bones**. What does this suggest?", "They had a common ancestor",
     "Both limbs follow the **pentadactyl** (five-finger) plan.",
     {"Birds came from humans": "is not true", "Humans once could fly": "is not true", "Both feed on the same food": "is not what bones show"}, "Pages 537-539")
idea("easy", TE, "A species that has **no living members** left is", "extinct",
     "**Dinosaurs** are an example.",
     {"endangered": "means in danger of dying out", "evolved": "means changed over time", "dormant": "means resting"}, "Pages 532 and 538")
idea("easy", EE, "Which of these is **evidence** for evolution?", "Fossil record",
     "Others are comparative **anatomy**, embryology and DNA.",
     {"Weather record": "is about the climate", "School register": "is about students", "Food chain": "shows feeding"}, "Page 536")

# ======================= MEDIUM =======================
idea("medium", TE, "How did Lamarck explain the **long neck** of the giraffe?", "Giraffes stretched their necks, and the young inherited it",
     "We now know that such **acquired** changes are not inherited.",
     {"Giraffes with longer necks survived and bred more": "is Darwin's explanation", "Giraffes got longer necks by a single mutation": "is not what Lamarck said", "Giraffes were made with long necks from the start": "is not a theory of evolution"}, "Page 533")
idea("medium", TE, "Which of these ideas is part of **Darwin's** theory?", "More young are produced than can survive",
     "This leads to a **struggle** for existence.",
     {"Acquired characters are inherited": "is Lamarck's idea", "All members of a species are alike": "is wrong because Darwin noticed variation", "Unused organs disappear in one lifetime": "is not Darwin's idea"}, "Page 533")
idea("medium", EE, "What are **vestigial** structures?", "Reduced parts with little or no use now",
     "The human **appendix** and tail bone are often given as examples.",
     {"Parts that have just begun to grow": "is not the meaning", "Parts found only in fossils": "is not the meaning", "Parts with the same job but different origin": "are analogous structures"}, "Pages 539-540; WAEC syllabus, Section D")
idea("medium", EE, "The wing of a bird and the wing of an **insect** do the same work but are built differently. They are", "analogous structures",
     "They do **not** show a close common ancestor.",
     {"homologous structures": "have the same basic plan", "vestigial structures": "have little or no use", "fossil structures": "are preserved in rock"}, "Pages 537-539")
idea("medium", TE, "Why are **mutations** important in evolution?", "They produce new variation",
     "Natural selection can then **favour** the useful changes.",
     {"They always make an organism stronger": "is wrong because most are harmful or have no effect", "They stop species from changing": "is the opposite of the truth", "They happen only when an organism needs them": "is wrong because they happen by chance"}, "Page 534")
idea("medium", TE, "How do **new species** usually form?", "A population is split up, and its parts change separately",
     "Mountains or seas may **separate** them until they can no longer breed together.",
     {"Two very different species mate": "rarely gives fertile young", "An animal decides to change its form": "is not possible", "All the members of a species die": "is extinction"}, "Page 535")
idea("medium", EE, "In layers of rock that have not been disturbed, where are the **oldest** fossils?", "In the lowest layers",
     "The lower layers were laid down **first**.",
     {"In the top layer": "holds the youngest fossils", "In the middle layers only": "is not true", "Spread evenly in all the layers": "is not true"}, "Page 536")
idea("medium", EE, "How do **embryos** give evidence for evolution?", "Those of different vertebrates look alike at first",
     "The early embryos of a fish, a bird and a human all have **gill pouches** and a tail.",
     {"Those of all animals are exactly the same size": "is not true", "Those of plants and animals are the same": "is not true", "Those of humans become fishes first": "is wrong because they never become fishes"}, "Pages 539-540")
idea("medium", TE, "Darwin's finches on the Galápagos Islands had different **beaks**. What did the beaks suit?", "Different kinds of food",
     "One ancestor gave rise to many species. This is **adaptive radiation**.",
     {"Different kinds of songs": "is not the main reason", "Different sizes of eggs": "is not the reason", "Different depths of water": "is wrong because finches live on land"}, "Page 535")
idea("medium", EE, "What do studies of **DNA** show about humans and chimpanzees?", "Their DNA is very much alike",
     "About **98%** is the same, which suggests that they share a fairly recent ancestor.",
     {"Their DNA has nothing in common": "is not true", "Humans have no DNA like that of any animal": "is not true", "Chimpanzees have no DNA": "is wrong because all living things have it"}, "Page 537")
idea("medium", TE, "Which statement was a **weakness** of Darwin's theory in his time?", "He could not explain how variation is inherited",
     "Mendel's work on **heredity** was not widely known until 1900.",
     {"He did not notice any variation": "is wrong because variation was central to his theory", "He believed that no species ever dies out": "is not true", "He did not travel or collect evidence": "is wrong because he collected evidence for many years"}, "Page 533")

# ======================= HARD =======================
idea("hard", TE, "An **insecticide** killed 95% of mosquitoes when first used. Ten years later it kills only 30%. What is the best explanation?", "Resistant mosquitoes survived and bred",
     "This is **natural selection** that can be seen in a short time.",
     {"Each mosquito slowly got used to the insecticide": "is Lamarck's kind of idea; single insects did not change their genes", "The insecticide caused mosquitoes to grow larger": "is not the explanation", "Mosquitoes stopped breeding for ten years": "would leave no mosquitoes"}, "Pages 519 and 533-534")
idea("hard", TE, """Trees near a factory became dark with soot. The table shows the moths in the area.

| Year | Pale moths | Dark moths |
|---|---|---|
| Before the factory | 95% | 5% |
| 50 years later | 10% | 90% |

Why did the **dark moths** increase?""", "Birds could not see them easily on the dark trees",
     "More dark moths lived to **breed**, so the gene for dark colour became common.",
     {"Soot painted the pale moths black": "is wrong because painted colour is not inherited", "Dark moths flew in from the factory": "is not the best explanation", "Birds stopped eating moths": "would not change the percentages"}, "Pages 519 and 533")
idea("hard", TE, "A mouse's tail is cut off in each of **20 generations**, but the young are still born with full tails. Which idea does this contradict?", "Inheritance of acquired characters",
     "Cutting the tail does not change the **genes** in the sex cells.",
     {"Survival of the fittest": "is not tested here", "The struggle for existence": "is not tested here", "Mendel's first law": "is not contradicted"}, "Page 533")
idea("hard", EE, "The fossils of the **horse** show legs that became longer, with fewer toes. What change in the environment fits this best?", "Forest gave way to open grassland",
     "A single hoof on a long leg is good for **running** fast on hard ground.",
     {"Grassland gave way to deep sea": "would favour fins", "Dry land gave way to swamp": "would favour spread-out toes", "Warm land gave way to thick ice": "is not shown by the leg bones"}, "Page 536")
idea("hard", TE, "In places with much **malaria**, the sickle-cell gene (S) stays common although SS is often fatal. Why?", "AS people are protected from severe malaria",
     "They survive better than **AA** people in such places, so the gene is passed on.",
     {"SS people live longer than AA people": "is not true", "Mosquitoes carry the S gene to people": "is wrong because genes are inherited", "AS people cannot have children who are SS": "is wrong because two AS parents can"}, "Pages 519 and 534; WAEC syllabus, Section D")
idea("hard", EE, "The **whale** has small hip bones deep in its body but no hind legs. What does this suggest?", "Its ancestors had legs and lived on land",
     "The bones are **vestigial**.",
     {"It will grow legs when it is older": "is not true", "It is a fish and not a mammal": "is wrong because it breathes air and feeds its young on milk", "It uses the bones for walking on the sea bed": "is not true"}, "Pages 537-540")
idea("hard", TE, "Which statement about evolution is **correct**?", "Populations evolve, not single organisms",
     "An individual keeps the same **genes** all its life. The mix of genes in a population changes over generations.",
     {"An organism evolves when it needs to": "is wrong because need does not change genes", "Evolution always makes organisms larger": "is not true", "Evolution stopped when humans appeared": "is wrong because it still goes on"}, "Page 534")

paper.write(sys.argv[1])
