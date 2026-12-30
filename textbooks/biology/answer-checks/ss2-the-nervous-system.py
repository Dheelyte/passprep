r"""SS2 The nervous system questions (Modern Biology, Chapter 20, pages 405-420).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss2-the-nervous-system.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Nervous Coordination and Sense Organs")
calc, idea = paper.calc, paper.idea

NB, NI, RV = "The nervous system and the brain", "Neurones and nerve impulses", "Reflex and voluntary actions"

# ======================= EASY =======================
idea("easy", NB, "The **central nervous system** is made up of", "the brain and the spinal cord",
     "The **skull** protects the brain and the backbone protects the spinal cord.",
     {"the heart and the blood": "are parts of the circulatory system", "the nerves and the skin": "are outside the central nervous system", "the eyes and the ears": "are sense organs"}, "Page 406")
idea("easy", NI, "What is a **nerve cell** called?", "Neurone",
     "It carries messages as **electrical impulses**.",
     {"Nephron": "is the unit of the kidney", "Alveolus": "is an air sac in the lung", "Platelet": "helps blood to clot"}, "Pages 405 and 413")
idea("easy", NB, "Which part of the brain is for **thinking and memory**?", "Cerebrum",
     "It is the **largest** part of the human brain.",
     {"Cerebellum": "controls balance and smooth movement", "Medulla oblongata": "controls breathing and heartbeat", "Pituitary": "is a gland below the brain"}, "Page 410")
idea("easy", RV, "Which of these is a **reflex action**?", "Pulling the hand away from a hot pot",
     "A **reflex** is fast and happens without thinking.",
     {"Writing a letter": "is a voluntary action", "Choosing a mango": "is a voluntary action", "Kicking a ball": "is a voluntary action"}, "Pages 417-418")
idea("easy", RV, "Which of these is a **voluntary action**?", "Picking up a book",
     "We **decide** to do it, so the cerebrum is involved.",
     {"Sneezing": "is a reflex", "Blinking at a sudden movement": "is a reflex", "Knee jerk": "is a reflex"}, "Page 418")
idea("easy", NB, "Which part of the brain keeps the body **balanced**?", "Cerebellum",
     "Damage to it makes a person walk with **jerky**, unsteady steps.",
     {"Cerebrum": "is for thought, memory and speech", "Hypothalamus": "controls temperature, hunger and thirst", "Olfactory lobe": "is for smell"}, "Page 411")
idea("easy", NI, "The tiny **gap** between two neurones is called a", "synapse",
     "A chemical carries the message across the **synapse**.",
     {"stoma": "is an opening in a leaf", "sheath": "is a covering round a nerve fibre", "septum": "is a wall that separates two parts"}, "Page 415")
idea("easy", NB, "How many main **parts** does the human brain have: forebrain, midbrain and what else?", "Hindbrain",
     "The **hindbrain** contains the cerebellum and the medulla oblongata.",
     {"Side brain": "is not a part of the brain", "Spinal cord": "is joined to the brain but is not a part of it", "Eyeball": "is a sense organ"}, "Pages 408-411")

# ======================= MEDIUM =======================
idea("medium", NI, "Which neurone carries messages **from a sense organ** to the spinal cord?", "Sensory neurone",
     "**Motor** neurones carry messages from the central nervous system to muscles and glands.",
     {"Motor neurone": "carries messages to muscles and glands", "Relay neurone": "links the other two inside the central nervous system", "Effector": "is a muscle or gland, not a neurone"}, "Page 415")
idea("medium", RV, "What is the correct order of the parts in a **reflex arc**?", "Receptor, sensory neurone, relay neurone, motor neurone, effector",
     "The **effector** is the muscle or gland that acts.",
     {"Effector, motor neurone, relay neurone, sensory neurone, receptor": "is the reverse order", "Receptor, motor neurone, relay neurone, sensory neurone, effector": "is wrong because the sensory neurone comes before the motor neurone", "Relay neurone, receptor, sensory neurone, effector, motor neurone": "is wrong because the receptor comes first"}, "Page 417")
idea("medium", NB, "A blow at the back of the head stops a person's **breathing**. Which part was damaged?", "Medulla oblongata",
     "It controls actions that we do not think about, such as **breathing and heartbeat**.",
     {"Cerebrum": "is for thought and voluntary actions", "Cerebellum": "is for balance", "Optic nerve": "carries messages from the eye"}, "Page 411")
idea("medium", NI, "What does the **myelin sheath** do for a nerve fibre?", "It insulates it and speeds up the impulse",
     "It is made of fatty material with small gaps called **nodes of Ranvier**.",
     {"It makes digestive enzymes": "is wrong because glands do this", "It joins the fibre to a bone": "is the work of a tendon for muscles", "It stops all impulses": "is wrong because it helps them to move faster"}, "Pages 414-417")
idea("medium", NI, "Which part of a neurone carries impulses **away from** the cell body?", "Axon",
     "**Dendrites** and dendrons bring impulses towards the cell body.",
     {"Dendrite": "brings impulses in", "Nucleus": "controls the cell", "Schwann cell": "makes the myelin sheath"}, "Pages 413-414")
idea("medium", RV, "Why is it useful that a reflex **does not wait for the brain** to decide?", "The body acts faster and avoids harm",
     "The message takes the **short path** through the spinal cord.",
     {"The brain can then rest all day": "is not the reason", "The action becomes easier to change": "is wrong because reflexes are hard to change", "The person remembers it better": "is not the reason"}, "Page 417")
idea("medium", NI, "How does a message cross a **synapse**?", "A chemical spreads across the gap",
     "One such chemical is **acetylcholine**. It starts a new impulse in the next neurone.",
     {"A spark jumps across the gap": "is wrong because the crossing is chemical", "The two neurones join up for a moment": "is wrong because the gap remains", "Blood carries it across": "describes a hormone"}, "Page 417")
idea("medium", RV, "A dog **salivates** when it hears the bell that always rings before its food. This is called", "a conditioned reflex",
     "The dog has **learnt** to link the bell with food. Pavlov showed this.",
     {"a simple reflex": "is not learnt", "a voluntary action": "is wrong because the dog does not decide to salivate", "a tropism": "is a growth movement in plants"}, "Page 419; WAEC syllabus, Section A")
idea("medium", NB, "Which part of the nervous system controls **internal organs** without our thinking?", "Autonomic nervous system",
     "It has two parts, **sympathetic** and parasympathetic, which mostly work against each other.",
     {"Somatic nervous system": "controls the skeletal muscles", "Optic nerve": "carries messages from the eye", "Cerebral cortex": "is for conscious thought"}, "Pages 411-412")
idea("medium", NB, "What is the use of the **cerebrospinal fluid**?", "It cushions the brain and spinal cord",
     "It also brings **food and oxygen** to the nerve cells.",
     {"It helps to digest fat": "is the work of bile", "It carries sound to the brain": "is not its work", "It moves the joints": "is wrong because synovial fluid oils the joints"}, "Page 408")
idea("medium", RV, "Which row gives a stimulus and its correct **reflex**?", "Bright light - the pupil gets smaller",
     "This protects the **retina** from damage.",
     {"Dust in the nose - the pupil gets wider": "is wrong because dust causes sneezing", "Smell of food - the knee jerks": "is wrong because the smell makes the mouth water", "Tap below the knee - the eyes blink": "is wrong because the lower leg kicks"}, "Page 417")

# ======================= HARD =======================
calc("hard", NI, "An impulse travels at **100 m/s** along a nerve **0.9 m** long. How many **milliseconds** does it take?", "9",
     "Time = $\\dfrac{0.9}{100} = 0.009$ s, which is 9 milliseconds.",
     {"90": (F(9, 10) * 100, "multiplies the length by the speed"), "0.9": (F(9, 10), "divides by 1,000 instead of 100"), "111": (F(1000, 9), "divides the speed by the length")}, F(9, 10) / 100 * 1000, rounded=True)
idea("hard", RV, "You step on a nail and pull up your foot **before** you feel the pain. Why?", "The path to the leg muscle is shorter than the path to the brain",
     "The spinal cord sends the **motor** message at once. Another message reaches the brain a moment later.",
     {"Pain is made only in the foot": "is wrong because pain is felt in the brain", "The brain has no link with the foot": "is wrong because nerves link them", "Pain messages travel in the blood": "is wrong because they travel in nerves"}, "Page 417")
idea("hard", NB, "An accident cuts the **spinal cord** at the middle of the back. What is the most likely result?", "Loss of feeling and movement in the legs",
     "Messages can no longer pass between the **brain** and the lower body.",
     {"Loss of sight in both eyes": "is wrong because the optic nerves go straight to the brain", "Loss of speech and memory": "is wrong because these depend on the cerebrum", "Loss of movement in the arms only": "is wrong because the arm nerves leave above the injury"}, "Pages 407-408")
idea("hard", NB, "What does the **sympathetic** system do when a person runs from danger?", "Speeds up the heart and slows down digestion",
     "The **parasympathetic** system does the opposite when the body is at rest.",
     {"Slows down the heart and speeds up digestion": "is the work of the parasympathetic system", "Slows down both the heart and the lungs": "would make running impossible", "Narrows the pupils and increases saliva": "is the work of the parasympathetic system"}, "Pages 412-413")
idea("hard", NI, "Why do impulses pass across a synapse in **one direction only**?", "Only the end of the axon releases the chemical",
     "The **receptors** for it are on the next neurone only.",
     {"The gap is full of blood": "is not true", "The impulses always go downhill": "is not true", "Dendrites have no cell membrane": "is wrong because every cell has a membrane"}, "Page 417")
idea("hard", NB, "A stroke damages the **left** side of a person's cerebrum. Which part of the body may become weak?", "The right arm and leg",
     "Each half of the cerebrum controls the **opposite** side of the body.",
     {"The left arm and leg": "is wrong because these are controlled by the right half", "Both legs but not the arms": "is typical of an injury to the spinal cord", "The heart and lungs only": "is wrong because these are controlled by the medulla"}, "Page 410")
idea("hard", NI, "A nerve poison **blocks the chemical** at the junction of nerve and muscle. Why may the person die?", "The breathing muscles stop working",
     "**Curare** acts in this way.",
     {"The blood loses its red cells": "is not the effect", "The kidneys make too much urine": "is not the effect", "The stomach makes too much acid": "is not the effect"}, "Page 417")

paper.write(sys.argv[1])
