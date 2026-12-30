r"""SS2 Pests and diseases of crops and livestock questions (Modern Biology, Chapter 4, pages 70-77).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss2-pests-and-diseases.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Biology and Agriculture")
calc, idea = paper.calc, paper.idea

PD = "Pests and diseases of crops and livestock"

# ======================= EASY =======================
idea("easy", PD, "What is a **pest**?", "An organism that harms crops, livestock or stored food",
     "Insects, rodents, birds, snails and weeds can all be **pests**.",
     {"Any insect found on a farm": "is wrong because bees and some others are helpful", "A chemical used to kill insects": "is an insecticide", "A plant grown for food": "is a crop"}, "Page 70")
idea("easy", PD, "Which pest **bores into the stems** of maize?", "Stem borer",
     "The **larva** of a moth feeds inside the stem, so the plant is weak and may break.",
     {"Yam beetle": "feeds on yam tubers", "Cotton stainer": "feeds on the seeds of cotton", "Weevil": "attacks stored grain"}, "Pages 70-71")
idea("easy", PD, "Which insect spreads **nagana** (animal trypanosomiasis) among cattle?", "Tsetse fly",
     "The **tsetse fly** passes on the trypanosome when it sucks blood.",
     {"Housefly": "spreads diseases such as cholera and dysentery", "Mosquito": "spreads malaria", "Blackfly": "spreads river blindness"}, "Pages 74-75")
idea("easy", PD, "An unwanted plant growing among crops is called a", "weed",
     "**Weeds** compete with crops for water, minerals and light.",
     {"pathogen": "is an organism that causes disease", "legume": "is a plant such as cowpea", "vector": "is an animal that carries a disease"}, "Page 72")
idea("easy", PD, "Chemicals used to kill **weeds** are called", "herbicides",
     "Some **herbicides** kill only certain kinds of plants and do not harm the crop.",
     {"fungicides": "kill fungi", "insecticides": "kill insects", "fertilisers": "feed plants"}, "Page 73")
idea("easy", PD, "Which of these is an **external** parasite of cattle?", "Tick",
     "**Ticks** hold on to the skin and suck blood. They can also pass on diseases.",
     {"Liver fluke": "lives in the liver", "Tapeworm": "lives in the intestine", "Trypanosome": "lives in the blood"}, "Page 74")
idea("easy", PD, "**Newcastle disease** is a serious disease of", "poultry",
     "It is caused by a **virus** and is prevented by vaccination.",
     {"cattle": "are affected by diseases such as nagana", "yams": "are plants and do not get this disease", "goats": "are affected by other diseases"}, "Page 77")
idea("easy", PD, "Which method prevents a **viral** disease in farm animals?", "Vaccination",
     "A **vaccine** makes the body produce its own protection against the disease.",
     {"Spraying herbicide": "kills weeds", "Feeding them with salt only": "gives no protection against viruses", "Dipping them in insecticide": "kills ticks and lice"}, "Page 77")

# ======================= MEDIUM =======================
idea("medium", PD, "**Cassava mosaic** disease is caused by", "a virus spread by whiteflies",
     "The leaves show **light and dark patches**, and the plant grows poorly.",
     {"a fungus spread by wind": "causes diseases such as maize rust", "a bacterium in the soil": "causes some kinds of wilt", "a worm in the roots": "is a different kind of pest"}, "Page 73")
idea("medium", PD, "**Rust** of maize and **blast** of rice are caused by", "fungi",
     "Their **spores** are carried by wind from plant to plant.",
     {"viruses": "cause cassava mosaic and groundnut rosette", "bacteria": "cause some wilts and soft rots", "insects": "are pests or vectors, not the cause of these diseases"}, "Page 73")
idea("medium", PD, "Which is an example of **biological control**?", "Using wasps that attack stem borers",
     "A **natural enemy** of the pest is used instead of a chemical.",
     {"Spraying the crop with insecticide": "is chemical control", "Picking snails off by hand": "is physical control", "Changing the planting date": "is cultural control"}, "Page 72")
idea("medium", PD, "How does **crop rotation** control eelworms in yam plots?", "The worms starve when yam is not planted",
     "Many pests can live on only a **few kinds** of plant.",
     {"The new crop eats the worms": "is wrong because crops do not eat worms", "The worms are burnt when the crop changes": "is wrong because rotation does not use fire", "The soil becomes too salty for the worms": "is wrong because rotation does not add salt"}, "Pages 71-72")
idea("medium", PD, "Which **host** does a liver fluke need, apart from a sheep or cow?", "A water snail",
     "The young stages of the fluke multiply inside the **snail** before they leave it.",
     {"A tsetse fly": "carries trypanosomes", "A pig": "is the host of a kind of tapeworm", "A mosquito": "carries the malaria parasite"}, "Pages 75-76")
idea("medium", PD, "What is the usual way to kill **ticks** on a herd of cattle?", "Dip or spray the animals with a suitable chemical",
     "The liquid reaches ticks all over the **skin**.",
     {"Vaccinate the animals against ticks only": "is not the usual method on farms", "Give the animals more grass": "does not kill ticks", "Clip the hooves of the animals": "does not kill ticks"}, "Page 76")
idea("medium", PD, "Why is **N'dama** cattle often kept in tsetse fly areas?", "It can resist trypanosomiasis",
     "This breed has a **natural tolerance** of the parasite.",
     {"It kills tsetse flies": "is wrong because the flies still bite it", "It gives more milk than any other breed": "is wrong because its milk yield is low", "It does not need water": "is wrong because all cattle need water"}, "Pages 76-77")
idea("medium", PD, "A farmer pulls out and **burns** groundnut plants that have rosette disease. Why?", "To stop the virus from spreading to healthy plants",
     "**Aphids** carry the virus from sick plants to healthy ones.",
     {"To add nitrogen to the soil": "is wrong because burning drives nitrogen off", "To make the seeds ripen": "is wrong because the plants are destroyed", "To feed the aphids": "is the opposite of the aim"}, "Page 73")
idea("medium", PD, "Which harm do **weeds** cause apart from competing with crops?", "They shelter pests and diseases",
     "When the crop is not there, the pests live on the **weeds**.",
     {"They add too much oxygen to the soil": "is not a harm they cause", "They fix nitrogen in all crops": "is wrong because this does not happen", "They stop erosion completely": "would be a benefit, not a harm"}, "Page 72")
idea("medium", PD, "Why should **new animals** be kept apart from the herd for some weeks?", "To see if they are carrying a disease",
     "This is called **quarantine**.",
     {"To make them give more milk": "is not the reason", "To help them forget their old home": "is not the reason", "To make them eat less": "is not the reason"}, "Page 77")
idea("medium", PD, "Which insect feeds on cotton seeds and **stains the lint**?", "*Dysdercus*",
     "It is called the **cotton stainer**. It also carries a fungus that colours the lint.",
     {"*Glossina*": "is the tsetse fly", "*Anopheles*": "is the mosquito that spreads malaria", "*Musca*": "is the housefly"}, "Pages 71-72")

# ======================= HARD =======================
idea("hard", PD, "Why do some insecticides become **less effective** after many years of use?", "Resistant insects survive and breed",
     "The few insects that are not killed pass on their **resistance** to the next generation.",
     {"The insects learn to avoid the farm": "is not the main reason", "The insecticide turns into food for the crop": "is wrong because it does not", "The insects become larger each year": "is wrong because size is not the cause"}, "Pages 71-72; WAEC syllabus, Section A")
idea("hard", PD, "What is the main advantage of **biological** control over chemical control?", "It does not leave poison in food, soil and water",
     "It can also last for a long time, because the **natural enemy** keeps breeding.",
     {"It kills every pest within a day": "is wrong because it works slowly", "It never needs any planning": "is wrong because the enemy must be studied first", "It works on all pests at once": "is wrong because an enemy usually attacks one or a few pests"}, "Page 72")
idea("hard", PD, "Which risk must be checked **before** a foreign predator is brought in to control a pest?", "It may attack helpful or native species",
     "Without its own **natural enemies**, the predator may become a pest itself.",
     {"It may add nitrogen to the soil": "is not a risk of this kind", "It may make the crop taste sweeter": "is not a risk", "It may eat the pest too quickly": "is what the farmer wants"}, "Pages 67 and 72")
idea("hard", PD, "Large numbers of male screw-worm flies are **made sterile and released**. How does this control the pest?", "Females that mate with them lay eggs that do not hatch",
     "Fewer young are produced in each **generation**.",
     {"The sterile males kill the females": "is wrong because they only mate with them", "The sterile males eat the larvae": "is wrong because they do not", "The sterile males spread a poison": "is wrong because no poison is used"}, "Page 72")
idea("hard", PD, "Sheep drinking from a swampy pond become ill with **liver flukes**. Which action breaks the life cycle best?", "Draining the swamp to remove the snails",
     "Without the **snail**, the fluke's young stages cannot develop.",
     {"Spraying the sheep for ticks": "is wrong because flukes live inside the body", "Planting trees round the pond": "gives shade but leaves the snails", "Clearing tsetse flies from the bush": "is wrong because these flies do not carry flukes"}, "Pages 75-76")
idea("hard", PD, "A cereal crop is planted **two weeks earlier** than usual, and stem borer damage falls sharply. Why?", "The stems are already tough when the moths lay their eggs",
     "This is a **cultural** method, which depends on knowing the life cycle of the pest.",
     {"The larvae cannot see the plants": "is not the reason", "The moths move to another country": "is not the reason", "The early rain washes away the roots": "would harm the crop"}, "Pages 70-72")
idea("hard", PD, "Which row correctly matches the disease, its **cause** and its victim?", "Coccidiosis, protozoan, poultry",
     "The parasite attacks the **intestine** of the birds and is spread in their droppings.",
     {"Cassava mosaic, bacterium, cassava": "is wrong because the cause is a virus", "Newcastle disease, fungus, poultry": "is wrong because the cause is a virus", "Maize rust, virus, maize": "is wrong because the cause is a fungus"}, "Pages 73 and 77")

paper.write(sys.argv[1])
