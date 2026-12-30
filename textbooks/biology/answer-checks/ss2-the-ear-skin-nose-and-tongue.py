r"""SS2 The ear, skin, nose and tongue questions (Modern Biology, Chapter 21, pages 423-426 and 436-441).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss2-the-ear-skin-nose-and-tongue.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Nervous Coordination and Sense Organs")
calc, idea = paper.calc, paper.idea

EA, SN = "The ear", "Skin, nose and tongue"

# ======================= EASY =======================
idea("easy", EA, "What are the two main functions of the **ear**?", "Hearing and balance",
     "The **cochlea** is for hearing. The semicircular canals and nearby sacs are for balance.",
     {"Hearing and smell": "is wrong because the nose is for smell", "Balance and taste": "is wrong because the tongue is for taste", "Touch and sight": "are the work of the skin and the eyes"}, "Pages 436-439")
idea("easy", EA, "Which part of the ear **collects** sound waves?", "Pinna",
     "It is the part of the **outer ear** that we can see.",
     {"Cochlea": "changes vibrations into impulses", "Eardrum": "vibrates when sound hits it", "Eustachian tube": "joins the middle ear to the throat"}, "Page 437")
idea("easy", EA, "How many small **bones** are in the middle ear?", "Three",
     "They are the **hammer, anvil and stirrup**.",
     {"One": "is too few", "Two": "is too few", "Six": "is the number in both ears together"}, "Page 437")
idea("easy", SN, "Which **sense organ** covers the whole body?", "Skin",
     "It detects touch, pressure, pain, heat and **cold**.",
     {"Tongue": "is only in the mouth", "Nose": "is only on the face", "Ear": "is only at the sides of the head"}, "Pages 423-424")
idea("easy", SN, "What are the tiny groups of cells on the tongue that detect **flavours** called?", "Taste buds",
     "They lie in **grooves** on the surface of the tongue.",
     {"Hair follicles": "are pits in the skin from which hairs grow", "Tear glands": "are above the eyes", "Villi": "are in the small intestine"}, "Page 426")
idea("easy", SN, "Which nerve carries messages of **smell** to the brain?", "Olfactory nerve",
     "**Olfactory** means of smell.",
     {"Optic nerve": "carries messages of sight", "Auditory nerve": "carries messages of hearing", "Sciatic nerve": "runs down the leg"}, "Page 425")
idea("easy", EA, "Which part of the ear is shaped like a **snail's shell**?", "Cochlea",
     "It is filled with **fluid** and has cells with tiny hairs.",
     {"Pinna": "is a flap of skin and cartilage", "Stirrup": "is shaped like a stirrup on a saddle", "Eardrum": "is a thin, flat sheet"}, "Page 439")
idea("easy", EA, "Which is a **good** way to care for the ears?", "Keeping away from very loud noise",
     "Loud **noise** destroys the hair cells in the cochlea.",
     {"Cleaning them with a pin": "may tear the eardrum", "Pouring in hot oil": "may burn the ear", "Hitting them to remove water": "may damage the eardrum"}, "Page 441")

# ======================= MEDIUM =======================
idea("medium", EA, "What is the job of the **Eustachian tube**?", "To keep air pressure equal on both sides of the eardrum",
     "It opens when we **swallow** or yawn.",
     {"To carry sound to the brain as impulses": "is the work of the auditory nerve", "To make wax that traps dust": "is the work of glands in the ear canal", "To hold the three small bones in place": "is done by tiny muscles"}, "Page 437")
idea("medium", EA, "What do the three small bones of the **middle ear** do?", "They pass on vibrations and make them stronger",
     "They link the **eardrum** to the oval window.",
     {"They keep the body balanced": "is the work of the semicircular canals", "They stop dust from entering": "is the work of hairs and wax", "They change sound into impulses": "is the work of the cochlea"}, "Pages 437 and 440")
idea("medium", EA, "In what order does **sound** pass through the ear?", "Eardrum, hammer, anvil, stirrup, oval window, cochlea",
     "The **auditory nerve** then carries impulses to the brain.",
     {"Eardrum, stirrup, anvil, hammer, oval window, cochlea": "is wrong because the hammer is joined to the eardrum", "Oval window, eardrum, hammer, anvil, stirrup, cochlea": "is wrong because the eardrum comes first", "Cochlea, oval window, stirrup, anvil, hammer, eardrum": "is the reverse order"}, "Page 440")
idea("medium", EA, "Which part of the ear helps you to keep your **balance** when you turn round?", "Semicircular canals",
     "The three canals lie at **right angles** to one another and contain fluid.",
     {"Cochlea": "is for hearing", "Ear canal": "leads sound to the eardrum", "Pinna": "collects sound"}, "Pages 439 and 441")
idea("medium", EA, "What fills the **middle ear**?", "Air",
     "The **inner** ear is filled with fluid.",
     {"Blood": "is found only in the vessels of its walls", "Perilymph": "is in the inner ear", "Wax": "is in the outer ear"}, "Pages 437-439")
idea("medium", SN, "Why does food seem to have little **taste** when you have a cold?", "Smells cannot reach the cells in the nose",
     "Much of what we call taste is really **smell**.",
     {"The taste buds have died": "is wrong because they still work", "The food has lost its sugar": "is wrong because the food has not changed", "The brain is asleep": "is not true"}, "Page 425")
idea("medium", SN, "Why can you not taste a dry **sugar** cube on a dry tongue?", "Taste cells detect only dissolved substances",
     "**Saliva** dissolves the sugar first.",
     {"Sugar has no taste of its own": "is not true", "The tongue is for touch only": "is wrong because it has taste buds", "Taste cells work only in the dark": "is not true"}, "Page 426")
idea("medium", SN, "Which part of the body has the **most touch receptors** close together?", "Fingertips",
     "Blind people use them to read **Braille**.",
     {"Back": "has few touch receptors", "Thigh": "has few touch receptors", "Upper arm": "has few touch receptors"}, "Page 424")
idea("medium", SN, "What **type of receptor** is found in the nose and tongue?", "Chemoreceptor",
     "It detects **chemicals** in air and food.",
     {"Photoreceptor": "detects light", "Thermoreceptor": "detects heat and cold", "Mechanoreceptor": "detects touch, pressure and sound"}, "Page 423")
idea("medium", SN, "Which receptors warn us of **injury**?", "Pain receptors",
     "They are free nerve endings close to the **surface** of the skin.",
     {"Taste buds": "detect flavours", "Rods": "detect dim light", "Hair cells of the cochlea": "detect sound"}, "Pages 424-425")
idea("medium", EA, "Hearing with **two ears** helps us to tell", "where a sound is coming from",
     "The sound reaches one ear slightly **earlier and louder** than the other.",
     {"what colour an object is": "is the work of the eyes", "how old the speaker is": "does not need two ears", "how warm the air is": "is the work of the skin"}, "Page 440")

# ======================= HARD =======================
idea("hard", EA, "Your ears feel **blocked** as a car climbs a high hill, and then 'pop' when you swallow. Why?", "Air leaves the middle ear through the Eustachian tube",
     "The outside pressure falls as you go up, so the **eardrum** is pushed outwards until the tube opens.",
     {"Wax melts and runs out of the ear canal": "is not the cause", "Fluid leaves the cochlea through the oval window": "is wrong because the cochlea is closed", "The small bones break and join again": "is not possible"}, "Page 437")
idea("hard", EA, "How can a **throat infection** spread to the middle ear?", "Along the Eustachian tube",
     "The tube joins the middle ear to the back of the **throat**.",
     {"Along the ear canal": "leads to the outside, not the throat", "Along the auditory nerve": "leads to the brain", "Through the pinna": "is on the outside of the head"}, "Page 437")
idea("hard", EA, "Old factory workers often cannot hear **high-pitched** sounds. Which part has most likely been damaged?", "Hair cells in the cochlea",
     "These cells do **not grow back**, so ear protection must be worn from the start.",
     {"Skin of the pinna": "does not detect sound", "Wax in the ear canal": "can be removed and would affect all sounds", "Fluid in the semicircular canals": "is for balance"}, "Pages 440-441")
idea("hard", EA, "A child spins round several times and stops, but still feels that the room is **turning**. Why?", "The fluid in the semicircular canals is still moving",
     "The moving fluid goes on **bending the hairs** of the sense cells for a while.",
     {"The eardrum is still vibrating": "affects hearing, not balance", "The small bones have moved out of place": "is not the cause", "The brain has too much oxygen": "is not the cause"}, "Page 441")
calc("hard", EA, "The eardrum has an area of **55 mm²** and the oval window **2.75 mm²**. If the **force** were the same on both, how many times greater would the pressure on the oval window be?", "20",
     "Pressure = force ÷ area, so the pressure rises by $\\dfrac{55}{2.75} = 20$ times.",
     {"0.05": (F(275, 5500), "divides the areas the wrong way round"), "52": (F(5225, 100), "takes away the areas"), "151": (F(15125, 100), "multiplies the areas")}, F(5500, 275), rounded=True)
idea("hard", SN, "One hand is kept in **hot** water and the other in **cold** water. Both are then put in lukewarm water. What will the person feel?", "Cool on the first hand and warm on the second",
     "The skin detects a **change** in temperature, not the exact temperature.",
     {"Warm on the first hand and cool on the second": "is the wrong way round", "The same warmth on both hands": "is wrong because the hands were at different temperatures", "Nothing on either hand": "is wrong because the receptors still work"}, "Page 424; WAEC syllabus, Section A")
idea("hard", SN, "**Leprosy** damages nerve endings in the skin. Why do patients often have badly hurt fingers and toes?", "They cannot feel pain and so do not protect them",
     "**Pain** is a useful warning.",
     {"The germ eats the bones as its food": "is not the main reason", "Their blood cannot clot": "is a sign of haemophilia", "Their skin makes too much sweat": "is not the reason"}, "Page 424")

paper.write(sys.argv[1])
