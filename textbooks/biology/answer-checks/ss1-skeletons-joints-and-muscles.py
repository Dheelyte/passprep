r"""SS1 Skeletons, joints and muscles questions (Modern Biology, Chapter 12, pages 263-281).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss1-skeletons-joints-and-muscles.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Support and Movement")
calc, idea = paper.calc, paper.idea

SK, MS, JM = "Skeletal materials and types of skeleton", "The mammalian skeleton", "Joints and muscles"

# ======================= EASY =======================
idea("easy", SK, "What kind of skeleton does a **cockroach** have?", "Exoskeleton",
     "The hard covering is on the **outside** of the body.",
     {"Endoskeleton": "is inside the body, as in humans", "Hydrostatic skeleton": "uses the pressure of a fluid, as in the earthworm", "Cartilage skeleton": "is found in sharks and rays"}, "Page 264")
idea("easy", MS, "Which part of the skeleton protects the **brain**?", "Skull",
     "The brain lies inside the **cranium**, the box-like part of the skull.",
     {"Rib cage": "protects the heart and lungs", "Pelvic girdle": "protects the bladder and some reproductive organs", "Vertebral column": "protects the spinal cord"}, "Pages 266 and 276")
idea("easy", JM, "What joins one **bone to another** at a joint?", "Ligament",
     "**Ligaments** are strong and slightly elastic, so the joint can move without coming apart.",
     {"Tendon": "joins a muscle to a bone", "Cartilage": "covers the ends of the bones", "Synovial fluid": "lubricates the joint"}, "Pages 266 and 270")
idea("easy", JM, "What joins a **muscle to a bone**?", "Tendon",
     "**Tendons** hardly stretch, so the pull of the muscle reaches the bone.",
     {"Ligament": "joins a bone to a bone", "Nerve": "carries messages", "Cartilage": "covers the ends of bones"}, "Page 278")
idea("easy", JM, "What type of joint is found at the **elbow**?", "Hinge joint",
     "A **hinge** joint moves in one plane only, like a door.",
     {"Ball-and-socket joint": "is found at the shoulder and hip", "Pivot joint": "is found between the first two neck bones", "Fixed joint": "is found between the bones of the skull"}, "Page 270")
idea("easy", MS, "What is the scientific name of the **thigh bone**?", "Femur",
     "The **femur** is the longest and strongest bone in the body.",
     {"Humerus": "is the bone of the upper arm", "Tibia": "is the shin bone", "Radius": "is one of the bones of the lower arm"}, "Pages 265 and 269")
idea("easy", MS, "How many **cervical** vertebrae does a human have?", "7",
     "The **cervical** vertebrae are in the neck. Nearly all mammals have 7.",
     {"5": "is the number of lumbar vertebrae", "12": "is the number of thoracic vertebrae", "33": "is the number of vertebrae in the whole column"}, "Page 267")
idea("easy", SK, "Which material makes up the ear lobe and the **tip of the nose**?", "Cartilage",
     "**Cartilage** is firm but can bend.",
     {"Bone": "is hard and does not bend easily", "Chitin": "is found in the exoskeleton of arthropods", "Lignin": "is found in the walls of some plant cells"}, "Page 263")

# ======================= MEDIUM =======================
idea("medium", SK, "Which mineral makes up most of the **hard part of bone**?", "Calcium phosphate",
     "Bone also has some calcium carbonate, and **protein fibres** that stop it from being brittle.",
     {"Sodium chloride": "is common salt and is dissolved in the blood", "Iron (II) tetraoxosulphate (VI)": "is not a bone material", "Magnesium chloride": "is not the main mineral of bone"}, "Page 263")
idea("medium", SK, "How does an **earthworm** support its body?", "By the pressure of fluid in its body",
     "The fluid presses against the muscular body wall. This is a **hydrostatic skeleton**.",
     {"By a hard outer shell": "describes an exoskeleton", "By a backbone": "is found only in vertebrates", "By rods of cartilage": "are found in fishes such as sharks"}, "Page 264")
idea("medium", MS, "Which bones form the **cage** that protects the heart and lungs?", "Ribs, sternum and thoracic vertebrae",
     "The ribs also move up and down when we **breathe**.",
     {"Clavicle, scapula and humerus": "belong to the shoulder and arm", "Sacrum, pelvis and femur": "belong to the hip and leg", "Skull, atlas and axis": "belong to the head and neck"}, "Pages 266-270")
idea("medium", MS, "Which bones belong to the **axial skeleton**?", "Skull, ribs and vertebrae",
     "The axial skeleton lies along the **middle line** of the body. The sternum is also part of it.",
     {"Humerus, radius and ulna": "are bones of the arm, in the appendicular skeleton", "Femur, tibia and fibula": "are bones of the leg, in the appendicular skeleton", "Scapula, clavicle and pelvis": "are bones of the girdles, in the appendicular skeleton"}, "Page 266")
idea("medium", MS, "Which vertebra has long, broad processes and a **large, thick centrum**?", "Lumbar",
     "The **lumbar** vertebrae carry most of the body weight and hold the muscles of the abdomen.",
     {"Atlas": "has no centrum", "Cervical": "has a small centrum and a pair of canals for blood vessels", "Caudal": "is small and has few processes"}, "Page 267")
idea("medium", MS, "What passes through the **neural canal** of a vertebra?", "Spinal cord",
     "The canals of all the vertebrae form a tube that protects the **spinal cord**.",
     {"Windpipe": "lies in front of the vertebral column", "Food pipe": "lies in front of the vertebral column", "Main artery": "runs in front of the vertebral column"}, "Page 266")
idea("medium", JM, "What is the function of **synovial fluid**?", "It reduces friction in a joint",
     "It acts as a **lubricant** so that the bones slide easily.",
     {"It joins muscle to bone": "is the work of tendons", "It makes red blood cells": "is the work of red bone marrow", "It carries messages to the muscles": "is the work of nerves"}, "Page 270")
idea("medium", JM, "What happens when you **bend** your arm at the elbow?", "The biceps contracts and the triceps relaxes",
     "The **biceps** is the flexor. It shortens and pulls the lower arm up.",
     {"The biceps relaxes and the triceps contracts": "happens when the arm is straightened", "Both muscles contract fully": "would hold the arm stiff", "Both muscles relax fully": "would not lift the lower arm"}, "Pages 279-280")
idea("medium", JM, "Which type of muscle is found **only in the heart**?", "Cardiac muscle",
     "It contracts and relaxes without tiring, and we **cannot control** it by will.",
     {"Skeletal muscle": "is attached to bones", "Smooth muscle": "is found in the walls of the gut and blood vessels", "Striped voluntary muscle": "is another name for skeletal muscle"}, "Page 278")
idea("medium", JM, "Which joint lets the head **turn from side to side**?", "The pivot joint between the atlas and the axis",
     "The atlas turns round a peg on the axis called the **odontoid process**.",
     {"The hinge joint of the lower jaw": "opens and closes the mouth", "The joint between the skull and the atlas": "lets the head nod", "The fixed joints of the cranium": "do not move"}, "Pages 267 and 270")
idea("medium", MS, "The shoulder blade is also called the", "scapula",
     "The **scapula** has a hollow, the glenoid cavity, where the head of the humerus fits.",
     {"clavicle": "is the collar bone", "sternum": "is the breastbone", "patella": "is the kneecap"}, "Page 269")

# ======================= HARD =======================
idea("hard", JM, "Why must muscles that move bones work in **pairs**?", "A muscle can pull but cannot push",
     "One muscle pulls the bone one way and its partner pulls it back. They are called **antagonistic** muscles.",
     {"One muscle is always too weak to move a bone": "is wrong because one muscle does move the bone in one direction", "Both must contract together to bend a joint": "is wrong because one relaxes while the other contracts", "Each bone has two nerves": "is not the reason"}, "Page 279")
idea("hard", SK, "A chicken bone was left in dilute **hydrochloric acid** for several days. It then became soft and could be bent. Why?", "The acid dissolved the calcium salts",
     "Only the **protein fibres** were left. They are tough but bend easily.",
     {"The acid dissolved the protein fibres": "would leave the bone brittle, not soft", "The bone absorbed fat from the acid": "is wrong because the acid contains no fat", "The bone cells grew again": "is wrong because the bone was dead"}, "Page 263")
idea("hard", MS, "A vertebra has a wide neural canal and **no centrum**, and two hollows on top that fit the skull. Which is it?", "Atlas",
     "The **atlas** is the first neck vertebra. Its hollows allow the head to nod.",
     {"Axis": "has a large centrum with a peg called the odontoid process", "Thoracic vertebra": "has a long neural spine and facets for the ribs", "Sacrum": "is made of several vertebrae joined together"}, "Page 267")
idea("hard", MS, "Why are **long bones** hollow instead of solid?", "They are lighter but still almost as strong",
     "A **tube** resists bending well for its weight, and the space holds marrow.",
     {"They can store air for breathing": "is true of some bird bones but not of human long bones", "They bend more easily during movement": "is wrong because bones must stay stiff", "They have not finished growing": "is wrong because adult bones are hollow too"}, "Page 264")
idea("hard", SK, "What is one **disadvantage** of an exoskeleton when compared with an endoskeleton?", "The animal is open to attack each time it moults",
     "The new covering is **soft** at first, so the animal is easy to injure or eat.",
     {"It gives no protection to soft organs": "is wrong because it protects them well", "It lets the body lose more water": "is wrong because it reduces water loss", "Muscles cannot be attached to it": "is wrong because muscles are attached to its inner surface"}, "Page 264")
idea("hard", JM, "When the biceps lifts a load held in the hand, the forearm acts as a **lever**. Where is the effort?", "Between the elbow and the load",
     "The fulcrum is the **elbow**, and the biceps is attached to the radius just in front of it. This is a third-order lever.",
     {"At the elbow": "is wrong because the elbow is the fulcrum", "At the hand": "is wrong because the load is at the hand", "Beyond the load": "is wrong because no muscle pulls there"}, "Page 280")
idea("hard", JM, "In a disease of the joints, the **cartilage** at the ends of the bones wears away. What is the most direct effect?", "The bones rub together and movement is painful",
     "Cartilage is smooth and acts as a **shock absorber**.",
     {"The muscles can no longer contract": "is wrong because contraction does not depend on cartilage", "The bones come apart at the joint": "is what would happen if the ligaments were torn", "Red blood cells are no longer made": "is wrong because they are made in the bone marrow"}, "Pages 263 and 270")

paper.write(sys.argv[1])
