r"""SS2 The eye questions (Modern Biology, Chapter 21, pages 427-435).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss2-the-eye.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Nervous Coordination and Sense Organs")
calc, idea = paper.calc, paper.idea

EY = "The eye"

# ======================= EASY =======================
idea("easy", EY, "Which part of the eye is **sensitive to light**?", "Retina",
     "Its **rods and cones** change light into nerve impulses.",
     {"Cornea": "is the clear front that bends light", "Iris": "is the coloured part that controls the pupil", "Sclera": "is the tough white coat"}, "Page 427")
idea("easy", EY, "The **hole** through which light enters the eye is the", "pupil",
     "It looks **black** because hardly any light comes back out.",
     {"iris": "is the coloured ring round the hole", "lens": "is behind the hole", "blind spot": "is at the back of the eye"}, "Page 427")
idea("easy", EY, "Which part gives the eye its **colour**?", "Iris",
     "The **iris** also makes the pupil larger or smaller.",
     {"Retina": "is at the back of the eye", "Lens": "is clear", "Choroid": "is black and cannot be seen from the front"}, "Page 427")
idea("easy", EY, "Which nerve carries messages from the **eye to the brain**?", "Optic nerve",
     "**Optic** means of the eye.",
     {"Auditory nerve": "comes from the ear", "Olfactory nerve": "comes from the nose", "Spinal nerve": "leaves the spinal cord"}, "Page 427")
idea("easy", EY, "What do **tears** do?", "They clean the eye and keep it moist",
     "They also contain an enzyme that **kills germs**.",
     {"They help the eye to see colours": "is the work of the cones", "They bend the light": "is the work of the cornea and lens", "They hold the lens in place": "is the work of the suspensory ligaments"}, "Page 427")
idea("easy", EY, "The tough, **white** outer coat of the eye is the", "sclera",
     "It protects the eye and keeps its **shape**.",
     {"choroid": "is the black middle layer", "retina": "is the inner layer", "conjunctiva": "is a thin, clear skin over the front"}, "Page 427")
idea("easy", EY, "A lack of which **vitamin** causes night blindness?", "Vitamin A",
     "It is found in **palm oil**, carrots and liver.",
     {"Vitamin C": "is lacking in scurvy", "Vitamin D": "is lacking in rickets", "Vitamin K": "is needed for blood clotting"}, "Pages 432 and 435")
idea("easy", EY, "Which cells of the retina are used to see **colour**?", "Cones",
     "**Cones** need bright light.",
     {"Rods": "work in dim light and give no colour", "Hair cells": "are found in the ear", "Guard cells": "are found in leaves"}, "Pages 427 and 432")

# ======================= MEDIUM =======================
idea("medium", EY, "What happens to the **pupil** when you go from a dark room into sunlight?", "It becomes smaller",
     "The **circular muscles** of the iris contract, and less light enters.",
     {"It becomes larger": "happens in dim light", "It stays the same": "is wrong because the iris acts at once", "It moves to one side": "is not what happens"}, "Page 430")
idea("medium", EY, "What is **accommodation**?", "Changing the shape of the lens to focus",
     "It lets us see both **near and far** objects clearly.",
     {"Changing the size of the pupil": "controls the amount of light", "Moving both eyes to one side": "is done by the eye muscles", "Joining the pictures from the two eyes": "is binocular vision"}, "Page 430")
idea("medium", EY, "How is the **image** formed on the retina?", "Upside down and smaller than the object",
     "The **brain** turns it the right way up.",
     {"Upright and smaller than the object": "is wrong because the rays cross", "Upside down and larger than the object": "is wrong because the image is tiny", "Upright and the same size as the object": "is wrong on both points"}, "Page 430")
idea("medium", EY, "Why is there no vision at the **blind spot**?", "It has no rods or cones",
     "This is where the **optic nerve** leaves the eye.",
     {"It is covered by the eyelid": "is wrong because it is at the back of the eye", "It is outside the retina": "is wrong because it lies in the retina", "It has too many cones": "describes the yellow spot"}, "Pages 428 and 430")
idea("medium", EY, "Which part of the retina gives the **sharpest** image?", "Yellow spot",
     "It is packed with **cones**.",
     {"Blind spot": "gives no image", "Outer edge": "has mostly rods and gives a less clear image", "Ciliary body": "is not part of the retina"}, "Page 428")
idea("medium", EY, "A **short-sighted** student", "sees near objects clearly but not far ones",
     "The image of a far object falls **in front of** the retina.",
     {"sees far objects clearly but not near ones": "is long-sighted", "cannot see in dim light": "has night blindness", "cannot tell red from green": "is colour-blind"}, "Page 434")
idea("medium", EY, "Which lens corrects **long sight**?", "Convex (converging)",
     "It bends the rays **inwards** before they enter the eye.",
     {"Concave (diverging)": "corrects short sight", "Flat glass": "does not bend light to a focus", "Dark glass": "only cuts down the light"}, "Page 434")
idea("medium", EY, "What is a **cataract**?", "Clouding of the lens",
     "It is common in **old people** and can be put right by an operation.",
     {"Swelling of the eyelid": "is not a cataract", "Uneven curve of the cornea": "is astigmatism", "Infection of the conjunctiva": "is conjunctivitis"}, "Page 435")
idea("medium", EY, "Why is the **choroid** black?", "To stop light from being reflected inside the eye",
     "It also has many **blood vessels** that feed the retina.",
     {"To make the eye look dark": "is not the reason", "To change light into impulses": "is the work of the retina", "To protect the eye from dust in the air": "is the work of the eyelids and lashes"}, "Pages 427 and 430")
idea("medium", EY, "In what way are the eye and a **camera** alike?", "Both use a convex lens to form an image",
     "The iris is like the **diaphragm** of the camera, and the retina is like the film.",
     {"Both focus by changing the shape of the lens": "is wrong because a camera moves its lens", "Both send impulses to a brain": "is wrong because a camera has no nerves", "Both form an upright image": "is wrong because both images are upside down"}, "Page 433")
idea("medium", EY, "What is an advantage of having **two eyes** that face forward?", "We can judge distance well",
     "The brain joins two slightly different pictures. This is **binocular** vision.",
     {"We can see behind us": "is wrong because the eyes face forward", "We need less light to see": "is not the main advantage", "We can move only one eye at a time": "is not true"}, "Page 432")

# ======================= HARD =======================
idea("hard", EY, "When you look up from a book to a **distant tree**, what happens in the eye?", "Ciliary muscles relax and the lens gets thinner",
     "The suspensory ligaments become **tight** and pull the lens flat.",
     {"Ciliary muscles contract and the lens gets thinner": "is wrong because contraction makes the lens thicker", "Ciliary muscles relax and the lens gets thicker": "is wrong because relaxing makes it thinner", "Ciliary muscles contract and the lens gets thicker": "happens when looking at a near object"}, "Page 432")
idea("hard", EY, "In very dim light you can see a faint star best by looking **slightly to one side** of it. Why?", "The light then falls on rods, not on cones",
     "**Rods** are most common away from the yellow spot and work in dim light.",
     {"The light then falls on the blind spot": "would make the star disappear", "The lens is clearer at its edges": "is not the reason", "The pupil closes when you look straight at it": "is wrong because it stays wide in the dark"}, "Page 432")
idea("hard", EY, "Many people over **50** hold a newspaper far away to read it. What is the cause?", "The lens has become less elastic",
     "It cannot become **thick** enough for near objects. Convex glasses help.",
     {"The eyeball has grown longer": "causes short sight", "The retina has lost its rods": "would affect sight in dim light", "The cornea has turned white": "would blur sight at all distances"}, "Page 434")
idea("hard", EY, "In a dim room, coloured clothes all look **grey**. Why?", "Only the rods are working",
     "**Cones** need brighter light, and rods cannot tell colours apart.",
     {"The clothes lose their dye in the dark": "is not possible", "Only the cones are working": "is the wrong way round", "The iris takes away the colours": "is wrong because the iris only controls the amount of light"}, "Page 432")
idea("hard", EY, "Where does **most** of the bending of light take place in the eye?", "At the cornea",
     "Light passes from **air** into a denser material there. The lens makes the fine adjustment.",
     {"At the lens": "adds only the fine focus", "At the pupil": "is a hole and does not bend light", "At the retina": "receives the light but does not bend it"}, "Page 430")
idea("hard", EY, """A doctor tests four patients.

| Patient | Reads near print | Reads a far chart |
|---|---|---|
| 1 | Yes | Yes |
| 2 | Yes | No |
| 3 | No | Yes |
| 4 | No | No |

Which patient needs a simple **concave** lens?""", "2",
     "Patient 2 is **short-sighted**. A concave lens spreads the rays so that they meet on the retina.",
     {"1": "has normal sight", "3": "is long-sighted and needs a convex lens", "4": "has a problem that a simple concave lens cannot correct"}, "Page 434")
idea("hard", EY, "A man looks at a **cross** with one eye while a **dot** beside it is moved slowly outwards. At one point the dot vanishes and then comes back. What does this show?", "The dot's image passed over the blind spot",
     "With **both** eyes open, the other eye fills in the missing part.",
     {"The lens stopped working for a moment": "is wrong because the cross could still be seen", "The dot was too small to be seen at that distance": "is wrong because it came back further out", "The pupil closed for a moment": "would have hidden the cross too"}, "Pages 428 and 430")

paper.write(sys.argv[1])
