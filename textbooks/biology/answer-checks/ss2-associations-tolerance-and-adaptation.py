r"""SS2 Biological associations, tolerance and adaptation questions (Modern Biology, Chapter 7, pages 133-147).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss2-associations-tolerance-and-adaptation.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Ecological Management")
calc, idea = paper.calc, paper.idea

BA, TA = "Biological associations", "Tolerance and adaptation"

# ======================= EASY =======================
idea("easy", BA, "An association in which **both** organisms benefit is called", "mutualism",
     "An example is *Rhizobium* in the **root nodules** of beans.",
     {"parasitism": "harms one of the partners", "commensalism": "helps one partner and does not affect the other", "predation": "is the killing and eating of one animal by another"}, "Page 139")
idea("easy", BA, "An organism that lives on or in another and **harms** it is a", "parasite",
     "The organism that is harmed is the **host**.",
     {"predator": "kills its prey quickly for food", "saprophyte": "feeds on dead matter", "producer": "makes its own food"}, "Page 133")
idea("easy", BA, "Which of these is an **endoparasite** of humans?", "Tapeworm",
     "**Endoparasites** live inside the body of the host.",
     {"Louse": "lives on the skin and hair", "Tick": "holds on to the skin", "Bed bug": "sucks blood but does not live inside the body"}, "Pages 134-136")
idea("easy", BA, "**Lichens** are formed by a fungus and", "an alga",
     "The alga makes food, and the fungus holds **water** and gives protection.",
     {"a moss": "is not a partner in a lichen", "a virus": "is not a partner in a lichen", "a fern": "is not a partner in a lichen"}, "Page 139")
idea("easy", TA, "Plants that grow in **water** are called", "hydrophytes",
     "Water lily and water hyacinth are **hydrophytes**.",
     {"xerophytes": "live where water is scarce", "mesophytes": "live where there is a moderate amount of water", "epiphytes": "live on other plants"}, "Pages 144-145")
idea("easy", TA, "Which plant is a **xerophyte**?", "Cactus",
     "It can live in **dry places** because it stores water and loses very little.",
     {"Water lettuce": "is a hydrophyte", "Hibiscus": "is a mesophyte", "Cassava": "is a mesophyte"}, "Page 145")
idea("easy", TA, "A feature that helps an organism to live successfully in its surroundings is called", "an adaptation",
     "**Adaptations** may be in structure, in body functions or in behaviour.",
     {"an association": "is a relationship between organisms", "a mutation": "is a change in a gene or chromosome", "an infection": "is the entry of germs into the body"}, "Page 143")
idea("easy", BA, "Which organ does **dodder** use to take food from its host plant?", "Haustorium",
     "**Haustoria** are suckers that grow into the host's stem.",
     {"Root hair": "absorbs water from the soil", "Tendril": "is used for climbing", "Stoma": "lets gases in and out"}, "Page 134")

# ======================= MEDIUM =======================
idea("medium", BA, "An orchid grows on a branch of a tall tree, and the tree is **not harmed**. This is an example of", "commensalism",
     "The orchid gets **light**, and the tree neither gains nor loses.",
     {"parasitism": "is wrong because the orchid takes no food from the tree", "mutualism": "is wrong because the tree does not benefit", "saprophytism": "is wrong because the orchid does not feed on dead matter"}, "Page 141")
idea("medium", BA, "**Egrets** pick ticks from the backs of cattle. Who benefits?", "Both the birds and the cattle",
     "The birds get **food**, and the cattle lose their parasites.",
     {"The birds only": "leaves out the cattle, which lose their ticks", "The cattle only": "leaves out the birds, which are fed", "The ticks and the birds": "is wrong because the ticks are eaten"}, "Page 139")
idea("medium", BA, "Which feature helps a tapeworm to stay in the **intestine** of its host?", "Hooks and suckers on its head",
     "They hold on to the gut wall so that the moving **food** does not carry the worm away.",
     {"A strong set of jaws": "is wrong because it has none", "Powerful swimming legs": "is wrong because it has no legs", "A thick layer of hair": "is wrong because it has no hair"}, "Pages 135-136")
idea("medium", BA, "How does a person usually get the **pork tapeworm**?", "By eating undercooked pork",
     "The meat may contain **bladderworms**, which grow into adults in the intestine.",
     {"By the bite of a mosquito": "is how malaria is spread", "By walking barefoot": "is how hookworm enters", "By wading in a pond": "is how the blood fluke enters"}, "Pages 135-136")
idea("medium", BA, "How do **hookworm** larvae usually enter the human body?", "Through the skin of bare feet",
     "Wearing **shoes** and using a latrine help to prevent it.",
     {"Through the bite of a blackfly": "is how the river blindness worm enters", "Through cooked beef": "is wrong because cooking kills worms", "Through breathing in dust": "is not how it enters"}, "Page 137")
idea("medium", BA, "Which fly carries the worm that causes **river blindness**?", "*Simulium* (blackfly)",
     "It breeds in **fast-flowing** rivers and streams.",
     {"*Glossina* (tsetse fly)": "carries trypanosomes", "*Musca* (housefly)": "carries germs to food", "*Chrysops* (mango fly)": "carries the Loa loa worm"}, "Page 137")
idea("medium", TA, "Which set of features is found in **xerophytes**?", "Thick cuticle, sunken stomata, small leaves",
     "All of these reduce **water loss**.",
     {"Thin cuticle, large air spaces, weak roots": "describes hydrophytes", "Broad, thin leaves and no cuticle": "would cause great water loss", "Floating leaves with stomata on top": "describes a water lily"}, "Page 145")
idea("medium", TA, "Why do submerged water plants have **poorly developed xylem**?", "Water enters all over their surface",
     "They also need little **support**, because the water holds them up.",
     {"They have no living cells": "is wrong because they are alive", "They do not need any minerals": "is wrong because all plants need minerals", "Their roots pump water too fast": "is wrong because their roots are weak"}, "Pages 144-145")
idea("medium", TA, "Which type of **beak** suits a bird that eats seeds?", "Short and thick",
     "It can **crack** hard seeds. The sparrow is an example.",
     {"Long and slender": "suits birds that suck nectar or probe mud", "Sharp and hooked": "suits birds that tear flesh", "Broad and flat": "suits ducks, which sieve food from water"}, "Pages 146-147")
idea("medium", TA, "What is the **tolerance range** of a species for temperature?", "The temperatures between which it can live",
     "Outside this range the organisms **die**.",
     {"The temperature at which it grows best": "is the optimum temperature", "The average temperature of its habitat": "may lie anywhere within the range", "The highest temperature it can survive": "is only the upper limit"}, "Page 142")
idea("medium", BA, "What does the plant give the fungus in a **mycorrhiza**?", "Sugars",
     "The fungus helps the root to take in **water and minerals** from the soil.",
     {"Nitrogen gas": "is not supplied by the plant", "Shelter from predators only": "leaves out the food that the fungus needs", "Haemoglobin": "is found in animals and, in a different form, in root nodules"}, "Page 139")

# ======================= HARD =======================
idea("hard", BA, "Why does a tapeworm produce such a **large number of eggs**?", "Very few of them ever reach a new host",
     "Each worm is also **hermaphrodite**, so it does not need to find a partner.",
     {"The eggs are its main food": "is wrong because it absorbs food from the host", "Its host needs the eggs": "is wrong because the host is harmed", "Each egg lives for only a few seconds": "is wrong because the eggs have protective shells"}, "Page 135")
idea("hard", BA, "Why is it an advantage to a parasite **not to kill** its host quickly?", "It would lose its food and shelter",
     "The parasite must live long enough to **reproduce** and spread to other hosts.",
     {"Dead hosts are harder to digest": "is not the reason", "The host would then become a producer": "is not possible", "Its own eggs would hatch too early": "is not the reason"}, "Pages 133-134")
idea("hard", TA, """The table shows the temperatures at which three fish species can live.

| Species | Lowest (°C) | Highest (°C) | Best (°C) |
|---|---|---|---|
| X | 18 | 38 | 29 |
| Y | 2 | 20 | 12 |
| Z | 24 | 30 | 27 |

A pond changes between **20 °C and 34 °C** during the year. Which species can live there all year?""", "X only",
     "The pond's whole range must lie **inside** the tolerance range of the fish.",
     {"Z only": "is wrong because Z dies below 24 °C and above 30 °C", "X and Z": "is wrong because Z cannot stand 20 °C or 34 °C", "Y only": "is wrong because Y dies above 20 °C"}, "Page 142")
idea("hard", TA, "A bird that is **asleep on a branch** does not fall. Which adaptation explains this?", "Its toes lock round the branch when the leg bends",
     "A **tendon** is pulled tight as the bird sits, so the toes stay closed without effort.",
     {"Its feet produce a strong glue": "is not true", "Its wings keep moving all night": "is not true", "Its claws grow into the wood": "is not true"}, "Page 146")
idea("hard", TA, "A **sea** bony fish drinks a lot and passes little urine. Why?", "Water leaves its body by osmosis",
     "Sea water is **saltier** than its body fluid. The extra salt is passed out through the gills.",
     {"Water enters its body by osmosis": "is the problem of a freshwater fish", "Sea water contains no salt": "is not true", "Its gills cannot take in oxygen": "is not true"}, "Page 143")
idea("hard", BA, "A plant has **green leaves** but sends suckers into the xylem of a cocoa tree. What does it take, and what is it called?", "Water and minerals; a partial parasite",
     "**Mistletoe** does this. Its green leaves make their own sugar.",
     {"Sugar only; a total parasite": "is wrong because it makes its own sugar", "Nothing; an epiphyte": "is wrong because epiphytes do not send suckers into the tree", "Dead matter; a saprophyte": "is wrong because the cocoa tree is alive"}, "Page 134")
idea("hard", BA, "**Bilharzia** is common where people wash and swim in slow streams. Which action attacks both the vector and the source of the parasite?", "Killing water snails and building latrines",
     "The young stages grow in the **snail**, and the eggs reach the water in human urine and faeces.",
     {"Spraying houses and sleeping under nets": "controls mosquitoes, not snails", "Cooking meat well and washing vegetables": "controls tapeworms and roundworms", "Killing dogs and vaccinating cattle": "does not affect the blood fluke"}, "Pages 136-137")

paper.write(sys.argv[1])
