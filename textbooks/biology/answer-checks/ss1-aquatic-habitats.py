r"""SS1 Aquatic habitats questions (Modern Biology, Chapter 17, pages 343-351).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss1-aquatic-habitats.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Habitats")
calc, idea = paper.calc, paper.idea

AQ = "Aquatic habitats"

# ======================= EASY =======================
idea("easy", AQ, "Which of these is a **freshwater** habitat?", "A river",
     "**Fresh water** has very little dissolved salt.",
     {"An ocean": "is a marine (salt water) habitat", "A desert": "is a land habitat", "A sandy seashore": "is part of the marine habitat"}, "Pages 346-347")
idea("easy", AQ, "Tiny organisms that **drift** in the surface water are called", "plankton",
     "Green **plankton** are the main producers of the sea.",
     {"nekton": "are animals that swim actively, such as fishes", "barnacles": "are animals fixed to rocks", "seaweeds": "are large algae, usually fixed to rocks"}, "Page 345")
idea("easy", AQ, "The place where a river meets the sea and **fresh and salt water mix** is an", "estuary",
     "The mixed water is called **brackish** water.",
     {"oasis": "is a place with water in a desert", "island": "is land surrounded by water", "aquarium": "is a tank for water animals and plants"}, "Page 345")
idea("easy", AQ, "Which of these animals lives only in the **sea**?", "Starfish",
     "All **echinoderms** live in sea water.",
     {"Toad": "lives on land and breeds in fresh water", "Pond snail": "lives in fresh water", "Earthworm": "lives in moist soil"}, "Page 345; WAEC syllabus, Section A")
idea("easy", AQ, "Why is the body of a fish **streamlined**?", "To move through water easily",
     "A smooth shape, pointed at both ends, reduces the **resistance** of the water.",
     {"To keep the body warm": "is wrong because shape does not warm the fish", "To store more food": "is not the reason", "To frighten its enemies": "is not the reason"}, "Page 345")
idea("easy", AQ, "Which plant **floats freely** on the surface of a pond?", "Water lettuce",
     "Its **air-filled leaves** keep it on the surface, and its roots hang in the water.",
     {"Mango": "is a land tree", "Elephant grass": "grows on land", "Red mangrove": "is a tree rooted in mud"}, "Page 347")
idea("easy", AQ, "Which trees grow in the **salt swamps** along the coast of Nigeria?", "Mangroves",
     "*Rhizophora* and *Avicennia* are **mangrove** trees.",
     {"Baobabs": "grow in the savanna", "Acacias": "grow in the dry savanna", "Irokos": "grow in the rain forest"}, "Page 350")
idea("easy", AQ, "What is the main **difference** between sea water and fresh water?", "Sea water has much more salt",
     "The main salt in the sea is **sodium chloride**.",
     {"Fresh water has no oxygen": "is wrong because fishes breathe in it", "Sea water has no plants or algae": "is wrong because it has many algae", "Fresh water is always warmer": "is wrong because temperature varies in both"}, "Page 346")

# ======================= MEDIUM =======================
idea("medium", AQ, "The **intertidal zone** of a seashore is the part that is", "covered at high tide and exposed at low tide",
     "The organisms there must survive both **drying and waves**.",
     {"always under water": "describes the subtidal zone", "never reached by the sea": "is land behind the shore", "only wetted by spray": "describes the splash zone"}, "Page 343")
idea("medium", AQ, "How do **barnacles and limpets** avoid being washed off the rocks?", "They stick firmly to the rock",
     "Barnacles are **cemented** to the rock, and limpets hold on with a strong muscular foot.",
     {"They swim against the waves": "is wrong because they do not swim as adults", "They hide in the sand": "is wrong because they live on rocks", "They leave the shore at high tide": "is wrong because they move little or not at all"}, "Page 344")
idea("medium", AQ, "What is the use of the **breathing roots** (pneumatophores) of the white mangrove?", "They take in air above the mud",
     "Waterlogged mud has very little **oxygen**.",
     {"They store starch for the tree": "is not their main use", "They absorb sunlight": "is the work of the leaves", "They drive away crabs": "is not their use"}, "Page 351")
idea("medium", AQ, "What do the **prop (stilt) roots** of the red mangrove do?", "Support the tree in soft mud",
     "They spread out from the stem like the legs of a **stool**.",
     {"Produce the flowers": "is wrong because roots do not bear these flowers", "Catch small fish for food": "is wrong because mangroves make their own food", "Remove all the salt from the sea": "is not possible"}, "Pages 350-351")
idea("medium", AQ, "Why do water plants such as the water lily have large **air spaces** in their stems and leaves?", "To float and to let gases move inside the plant",
     "The spaces carry **oxygen** down to the parts under water.",
     {"To store extra water for the dry season": "is what some desert plants do", "To make the plant heavy so that it sinks": "is wrong because air makes it lighter", "To trap insects for food": "is not their use"}, "Pages 347 and 350")
idea("medium", AQ, "Where are the **stomata** of a floating leaf, such as that of the water lily?", "On the upper surface",
     "The upper side is the only one in contact with the **air**.",
     {"On the lower surface": "is where most land plants have more of them", "Inside the leaf stalk": "is not where they are found", "On the roots": "is wrong because roots have no stomata"}, "Page 345; WAEC syllabus, Section A")
idea("medium", AQ, "How does the African **lungfish** survive when its pond dries up?", "It rests in a burrow in the mud and breathes air",
     "It makes a **cocoon** of mucus and stays there until the rains return.",
     {"It lays its eggs and dies at once": "is wrong because the adult survives", "It walks to the sea": "is wrong because it cannot live in sea water", "It changes its gills into wings": "is not possible"}, "Page 347")
idea("medium", AQ, "Which food chain is from a **marine** habitat?", "Diatoms → small crustaceans → mackerel → shark",
     "**Diatoms** are the producers in most sea food chains.",
     {"Grass → grasshopper → toad → snake": "is a land food chain", "*Spirogyra* → tadpole → tilapia → kingfisher": "is a freshwater food chain", "Leaves → caterpillar → bird → hawk": "is a land food chain"}, "Page 345")
idea("medium", AQ, "Which problem must a **freshwater** fish solve?", "Water keeps entering its body by osmosis",
     "It produces a lot of **very dilute urine** to remove the extra water.",
     {"Water keeps leaving its body by osmosis": "is the problem of a sea fish", "There is too much salt in the river": "is wrong because rivers have little salt", "There is no oxygen in fresh water": "is wrong because oxygen dissolves in it"}, "Pages 346-347")
idea("medium", AQ, "Which feature helps a **duck** to swim?", "Webbed feet",
     "The **skin between the toes** pushes against the water like a paddle.",
     {"A hooked beak": "is found in birds of prey", "Long, sharp claws": "are used for holding prey", "Hollow leg spurs": "are not used for swimming"}, "Page 348")
idea("medium", AQ, "Why are **no green plants** found on the floor of the deep ocean?", "There is no light there",
     "Animals there feed mainly on dead matter that **sinks** from above.",
     {"There is no water there": "makes no sense in an ocean", "It is too hot there": "is wrong because the deep sea is cold", "Fishes eat them all": "is wrong because plants cannot grow there in the first place"}, "Pages 343 and 345")

# ======================= HARD =======================
idea("hard", AQ, "Why are there **fewer kinds** of organisms in an estuary than in a river or the sea?", "Few can bear the changing amount of salt",
     "The **salinity** rises with the tide and falls when the rains come.",
     {"There is no food in an estuary": "is wrong because estuaries are rich in food", "The water is too deep": "is wrong because estuaries are shallow", "The waves are much stronger there": "is wrong because there is little wave action"}, "Pages 345-346")
idea("hard", AQ, "**Bloodworms** live in the mud at the bottom of ponds. How does the haemoglobin in their blood help them?", "It takes up oxygen even when there is very little",
     "Mud at the bottom is **poor in oxygen**.",
     {"It makes them hard to see in the mud": "is wrong because they are bright red", "It protects them from salt": "is not what haemoglobin does", "It digests the mud": "is the work of enzymes"}, "Page 348")
idea("hard", AQ, "The seeds of the red mangrove **germinate while still on the tree**. What is the advantage?", "The seedling can fix itself in the mud quickly",
     "The long, pointed seedling drops and sticks upright, so the tide is less likely to **wash it away**.",
     {"The seed needs no light later": "is wrong because the seedling must photosynthesise", "The tree can absorb the seedling again": "is wrong because this does not happen", "The seed loses all its salt": "is not the advantage"}, "Page 351")
idea("hard", AQ, """Three water animals have these features.

| Animal | Features |
|---|---|
| P | Flat body, hooks on the legs |
| Q | Long breathing tube at the tail |
| R | Streamlined body, swim bladder |

Which animal is best suited to life under stones in a **fast stream**?""", "P",
     "The flat body lets the current pass over it, and the **hooks** hold on to stones.",
     {"Q": "is suited to still water, where it can hang from the surface", "R": "is suited to swimming in open water", "Q and R": "is wrong because neither can hold on to stones"}, "Pages 348-349")
idea("hard", AQ, "**Water hyacinth** covers the whole surface of a lagoon. What is the most likely effect on the plants growing under the water?", "They die because light is cut off",
     "Without **photosynthesis**, less oxygen enters the water, and fishes may die too.",
     {"They grow faster in the shade": "is wrong because they need light", "They get more carbon dioxide and so more food": "is wrong because light is the factor in short supply", "They turn into floating plants": "is not possible"}, "Pages 347-348; WAEC syllabus, Section A")
idea("hard", AQ, "On a rocky shore, species are found in **bands** one above the other. What best explains this?", "They differ in how long they can stand drying out",
     "Those high on the shore are exposed for **longer** each day. This pattern is called zonation.",
     {"They feed at different times of the year": "does not explain bands at different heights", "The rocks are warmer near the sea bed": "is not what sorts the species", "They were all put there by the same wave": "would mix them up, not sort them into bands"}, "Pages 344-345")
idea("hard", AQ, "**Wetlands** such as marshes are often drained for farming. Which harm can this cause?", "More floods and fewer breeding places for birds and fish",
     "Marshes act like a **sponge**: they hold rainwater and let it out slowly.",
     {"More rain and larger rivers": "is not a result of draining", "Too much oxygen in the soil": "is not a harm", "Fewer mosquitoes and less malaria": "would be a benefit, not a harm"}, "Pages 351-352")

paper.write(sys.argv[1])
