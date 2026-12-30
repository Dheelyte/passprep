r"""SS1 Crop plants and farming practices questions (Modern Biology, Chapter 4, pages 62-69).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss1-crop-plants-and-farming-practices.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Biology and Agriculture")
calc, idea = paper.calc, paper.idea

CC, FP = "Classification of crop plants", "Farming practices and the environment"

# ======================= EASY =======================
idea("easy", CC, "Maize, rice and guinea corn are grouped as", "cereals",
     "**Cereals** belong to the grass family and are grown for their starchy grains.",
     {"legumes": "are plants such as cowpea and groundnut", "fibre crops": "are plants such as cotton and jute", "beverage crops": "are plants such as cocoa and coffee"}, "Page 62")
idea("easy", CC, "Which of these is a **root or tuber** crop?", "Cassava",
     "**Cassava** is grown for the starch stored in its swollen roots.",
     {"Groundnut": "is a legume", "Oil palm": "is an oil crop", "Cotton": "is a fibre crop"}, "Page 63")
idea("easy", CC, "A plant that completes its life in **one growing season** is called", "an annual",
     "Maize, rice and bean are **annuals**.",
     {"a biennial": "takes two growing seasons", "a perennial": "lives for many years", "an evergreen": "keeps its leaves all year round"}, "Page 62")
idea("easy", CC, "Which crop is grown for **fibre**?", "Cotton",
     "**Cotton** fibres are spun into thread and woven into cloth.",
     {"Cocoa": "is used to make a drink", "Ginger": "is a spice", "Yam": "is grown for starch"}, "Page 63")
idea("easy", FP, "The carrying away of fertile **topsoil** by wind or running water is called", "erosion",
     "**Erosion** is worst on bare land and on steep slopes.",
     {"irrigation": "is the supply of water to crops", "mulching": "is the covering of the soil with plant material", "leaching": "is the washing of minerals down into deeper soil"}, "Page 65")
idea("easy", FP, "Growing different crops on the same land in a **fixed order** from year to year is called", "crop rotation",
     "Each crop uses the **minerals** differently, and a legume adds nitrogen.",
     {"shifting cultivation": "means moving to new land when the soil is poor", "mixed farming": "means growing crops and keeping animals", "monoculture": "means growing only one crop all the time"}, "Pages 68-69")
idea("easy", FP, "Which practice **destroys** humus and soil organisms?", "Bush burning",
     "Fire also leaves the soil **bare**, so it is easily washed away.",
     {"Mulching": "protects the soil", "Adding compost": "increases humus", "Planting cover crops": "protects the soil"}, "Page 66")
idea("easy", FP, "What is **mixed farming**?", "Growing crops and keeping animals on the same farm",
     "The animals supply **manure**, and the crop waste feeds the animals.",
     {"Growing two or more crops on the same land at once": "is mixed cropping", "Growing one crop every year": "is monocropping", "Moving animals from place to place to graze": "is pastoral farming"}, "Page 69")

# ======================= MEDIUM =======================
idea("medium", CC, "Why are **legumes** useful in crop rotation?", "Bacteria in their root nodules add nitrogen to the soil",
     "The bacteria turn **nitrogen gas** into compounds that plants can use.",
     {"They need no water": "is wrong because all crops need water", "They kill all the pests in the soil": "is wrong because they do not", "They have no roots to take up minerals": "is wrong because they have roots"}, "Page 63")
idea("medium", CC, "Which group contains only **perennial** crops?", "Oil palm, cocoa, mango",
     "These **trees** bear fruit for many years.",
     {"Maize, rice, millet": "are annuals", "Cowpea, groundnut, maize": "are annuals", "Rice, mango, wheat": "is wrong because rice and wheat are annuals"}, "Page 62")
idea("medium", CC, "A crop plant grows and stores food in the first season, then **flowers and dies** in the second. What is it?", "A biennial",
     "**Carrot** is an example. It is usually harvested after the first season, before it flowers.",
     {"An annual": "completes its life in one season", "A perennial": "lives for more than two seasons", "A cereal": "is a grass grown for grain"}, "Page 62")
idea("medium", FP, "How does ploughing **across** a slope (along the contour) help the soil?", "Each ridge slows down the flow of water",
     "More water sinks in and less **topsoil** is carried away.",
     {"Water runs down the slope faster": "is what happens when you plough up and down the slope", "It adds minerals to the soil": "is done by manure or fertiliser", "It kills weeds for ever": "is wrong because weeds grow again"}, "Page 65")
idea("medium", FP, "What is the purpose of a **mulch**?", "To keep moisture in and protect the soil surface",
     "Dry grass or leaves shade the soil and break the force of **raindrops**. They later decay to form humus.",
     {"To give the crop more sunlight": "is wrong because a mulch covers the soil", "To make the soil more acidic": "is not the purpose", "To attract insect pests": "is not the purpose"}, "Page 65")
idea("medium", FP, "What is a disadvantage of **monoculture**?", "Pests and diseases spread easily",
     "The pests always find their **food plant**, and the same minerals are used up each year.",
     {"It makes the use of machines impossible": "is wrong because it makes machines easier to use", "It gives very low yields at first": "is wrong because yields are often high at first", "It adds nitrogen to the soil": "is wrong unless the crop is a legume"}, "Page 68")
idea("medium", FP, "**Shifting cultivation** worked well in the past but is difficult now. Why?", "There is not enough land to leave fallow",
     "The **population** has grown, so land is needed again before the soil has recovered.",
     {"Soils no longer lose their fertility": "is wrong because they still do", "Crops now grow without minerals": "is wrong because all crops need minerals", "Forests now grow back in a few weeks": "is wrong because it takes many years"}, "Page 68")
idea("medium", FP, "Which is an **organic** manure?", "Compost",
     "**Compost** is decayed plant and animal waste. It feeds the soil and improves its structure.",
     {"Ammonium tetraoxosulphate (VI)": "is an artificial fertiliser", "Potassium chloride": "is an artificial fertiliser", "Calcium oxide": "is lime, used to reduce acidity"}, "Page 66")
idea("medium", FP, "How can **insecticides** sprayed on a farm reduce the harvest of fruit?", "They kill insects that pollinate the flowers",
     "Bees and butterflies die together with the **pests**.",
     {"They make the leaves produce too much food": "is wrong because they do not have this effect", "They turn the soil into sand": "is not possible", "They stop the wind from blowing": "is not possible"}, "Page 67")
idea("medium", FP, "Too many cattle are kept on a small piece of grassland. What is the most likely result?", "The soil becomes bare and is eroded",
     "This is **overgrazing**. The grass is eaten faster than it can grow.",
     {"The grass grows thicker each year": "is wrong because it is eaten too quickly", "The soil gets deeper": "is wrong because soil is lost", "The rainfall increases": "is wrong because cattle do not increase rainfall"}, "Pages 65 and 69")
idea("medium", CC, "Which plant and product are correctly **matched**?", "Rubber tree - latex",
     "A cut is made in the bark, and the milky **latex** flows out.",
     {"Oil palm - fibre for cloth": "is wrong because it is mainly grown for oil", "Jute - spice": "is wrong because jute gives fibre", "Cocoa - forage for cattle": "is wrong because cocoa is used for drinks and chocolate"}, "Page 63")

# ======================= HARD =======================
idea("hard", FP, "A farmer has four plots and wants a **four-year rotation**. Which order on one plot makes the best use of the soil?", "Yam, maize, cassava, cowpea",
     "It mixes **shallow and deep** feeders and ends with a legume that restores nitrogen for the next yam.",
     {"Yam, yam, maize, maize": "repeats crops, so pests build up", "Maize, rice, guinea corn, millet": "uses only cereals, which take similar minerals from the same depth", "Cassava, cassava, cassava, cowpea": "is almost a monoculture"}, "Page 69")
idea("hard", FP, "**Nitrogen fertiliser** washed from a farm into a pond first makes the algae grow. Why may the fish die later?", "Bacteria that decay the dead algae use up the oxygen",
     "Thick algae block the light and then die. The **decay** takes dissolved oxygen out of the water.",
     {"The fish eat too much algae and burst": "is not what happens", "The algae make too much oxygen for the fish": "is wrong because the oxygen level falls in the end", "The water turns into salt water": "is wrong because this amount of fertiliser cannot do so"}, "Page 67")
idea("hard", FP, "A field receives only **chemical fertiliser** for many years. The soil turns powdery and yields drop. What is missing?", "Humus",
     "**Humus** binds soil particles into crumbs. Chemical fertilisers add minerals but no organic matter.",
     {"Nitrates": "are supplied by the fertiliser", "Sunlight": "does not depend on the fertiliser", "Phosphates": "are supplied by the fertiliser"}, "Page 67")
idea("hard", FP, "Why can a small dose of a **long-lasting pesticide** on crops become dangerous in large birds of prey?", "It builds up at each step of the food chain",
     "Each animal eats many smaller ones and **stores** the pesticide from all of them in its fat.",
     {"Birds of prey eat the sprayed crops": "is wrong because they are carnivores", "The pesticide multiplies like bacteria": "is wrong because it is not alive", "Birds of prey breathe faster than other birds": "is not the reason"}, "Page 67")
idea("hard", CC, "A farmer needs a crop that gives **quick food**, improves soil nitrogen and can feed livestock afterwards. Which is best?", "Cowpea",
     "**Cowpea** matures in two to three months, fixes nitrogen, and its leaves are good fodder.",
     {"Cocoa": "takes years to bear and does not fix nitrogen", "Oil palm": "takes years to bear and does not fix nitrogen", "Cassava": "takes much longer and does not fix nitrogen"}, "Pages 62-63 and 69")
idea("hard", FP, "Which reason best explains why **over-tilled** soil is lost in the dry season?", "Its crumbs are broken into dust that wind can carry",
     "Digging too often destroys the **crumb structure**. Bare, dry dust is then blown away.",
     {"It holds so much water that it flows away": "is wrong because the soil is dry", "Its particles become heavier": "is wrong because fine particles are lighter", "Its minerals turn into gas": "is not possible"}, "Page 66")
idea("hard", FP, """Two hillside farms get the same rain.

| Farm | Slope | Practice | Soil lost (t per ha) |
|---|---|---|---|
| P | Steep | Terraced, with cover crop | 3 |
| Q | Gentle | Bare soil, ploughed down the slope | 28 |

What does the table show?""", "Farming method can matter more than slope",
     "Farm P is **steeper** but loses far less soil because it is terraced and covered.",
     {"Steep land always loses more soil": "is wrong because farm P lost less", "Rainfall was the cause of the difference": "is wrong because the rainfall was the same", "Terraces increase erosion": "is wrong because the terraced farm lost little soil"}, "Page 65")

paper.write(sys.argv[1])
