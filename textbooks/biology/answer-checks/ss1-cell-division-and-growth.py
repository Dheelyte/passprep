r"""SS1 Cell division and growth questions (Modern Biology, Chapter 11, pages 239-247 and 260).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss1-cell-division-and-growth.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Cell Biology")
calc, idea = paper.calc, paper.idea

CD = "Cell division and growth"

# ======================= EASY =======================
idea("easy", CD, "Which type of cell division takes place when an organism **grows**?", "Mitosis",
     "**Mitosis** gives new cells that are the same as the parent cell.",
     {"Meiosis": "forms gametes", "Conjugation": "is a form of sexual reproduction", "Fertilisation": "is the joining of gametes"}, "Page 240")
idea("easy", CD, "How many chromosomes are there in a normal human **body cell**?", "46",
     "They are arranged in **23 pairs**.",
     {"23": "is the number in a sperm or an egg", "48": "is the number in some apes, such as the chimpanzee", "92": "is twice the normal number"}, "Page 240")
idea("easy", CD, "Where does growth in **length** mainly occur in a plant?", "At the tips of roots and shoots",
     "The tips contain **apical meristems**, where cells divide rapidly.",
     {"In the middle of old stems": "is wrong because old stems mostly grow in thickness", "In the leaves only": "is wrong because roots and shoots get longer too", "In the bark": "is a protective outer layer"}, "Pages 243-244")
idea("easy", CD, "What is **growth**?", "A permanent increase in size and dry mass",
     "Growth cannot be reversed. It comes from cell **division** and cell enlargement.",
     {"A short-term gain in water": "is wrong because the water can be lost again", "A change in the colour of the body": "is not an increase in size", "Movement towards food": "is a response"}, "Pages 239 and 242")
idea("easy", CD, "Which type of cell division forms **gametes**?", "Meiosis",
     "**Meiosis** halves the number of chromosomes.",
     {"Mitosis": "keeps the number of chromosomes the same", "Binary fission": "is a way of reproducing asexually", "Budding": "is a way of reproducing asexually"}, "Page 260")
idea("easy", CD, "What is the change of an unspecialised cell into a **special kind** of cell called?", "Differentiation",
     "For example, a cell in the root may **differentiate** into a root hair cell.",
     {"Division": "makes more cells", "Enlargement": "makes a cell bigger", "Digestion": "is the breakdown of food"}, "Page 240")
idea("easy", CD, "Which part protects the **tip of a root** as it pushes through the soil?", "Root cap",
     "The cells of the **root cap** are rubbed off and replaced all the time.",
     {"Root hair": "absorbs water and minerals", "Cortex": "is the packing tissue inside the root", "Cuticle": "is a waxy layer on leaves and stems"}, "Page 243")
idea("easy", CD, "Which instrument is used to measure the growth in length of a **shoot**?", "Auxanometer",
     "An **auxanometer** magnifies the small increase in length so that it can be recorded.",
     {"Potometer": "measures the uptake of water by a shoot", "Hygrometer": "measures humidity", "Clinostat": "turns a plant slowly to cancel the effect of gravity or light from one side"}, "Page 247")

# ======================= MEDIUM =======================
idea("medium", CD, "A cell with 14 chromosomes divides by **mitosis**. How many chromosomes will each new cell have?", "14",
     "Each chromosome makes a **copy** of itself before the cell divides.",
     {"7": "is the number after meiosis", "28": "is wrong because the copies are shared between the two cells", "2": "is the number of new cells formed"}, "Pages 240-241")
idea("medium", CD, "A cell with 24 chromosomes undergoes **meiosis**. What is formed?", "Four cells with 12 chromosomes each",
     "In meiosis the chromosomes are copied once but the cell divides **twice**.",
     {"Two cells with 24 chromosomes each": "describes mitosis", "Two cells with 12 chromosomes each": "leaves out the second division", "Four cells with 24 chromosomes each": "is wrong because meiosis halves the number"}, "Page 260")
idea("medium", CD, "Why is **dry mass** a better measure of growth than wet mass?", "The water content of an organism keeps changing",
     "A plant may weigh more after rain without having made any new **living material**.",
     {"Dry mass can be measured without killing the plant": "is wrong because drying kills it, which is a disadvantage", "Dry mass is always greater than wet mass": "is wrong because it is always smaller", "Dry mass is quicker to measure": "is wrong because drying takes a long time"}, "Page 242")
idea("medium", CD, "What is the shape of the **growth curve** of most organisms?", "S-shaped",
     "Growth is slow at first, then fast, then slow again until it stops. This is a **sigmoid** curve.",
     {"A straight line": "would mean that growth never slows down", "A step-like curve": "is seen in insects when wet mass is measured", "U-shaped": "would mean that the organism first gets smaller and then larger"}, "Pages 242-243")
idea("medium", CD, "Which tissue brings about an increase in the **thickness** of a dicotyledon stem?", "Cambium",
     "The **cambium** divides to form new xylem and phloem. This is secondary growth.",
     {"Epidermis": "is a protective layer", "Pith": "is a packing tissue", "Apical meristem": "makes the stem longer, not thicker"}, "Page 244")
idea("medium", CD, "In which region of a root do cells **grow longest** in a short time?", "Region of elongation",
     "Here the cells take in **water** and stretch.",
     {"Root cap": "protects the tip", "Region of cell division": "makes many new, small cells", "Region of maturation": "contains cells that have finished growing and carry root hairs"}, "Page 243")
idea("medium", CD, "Growth in an insect, measured as **length**, goes up in steps. Why?", "It grows quickly only just after moulting",
     "The hard **exoskeleton** does not stretch, so there is little change in length between moults.",
     {"It feeds only once in its life": "is wrong because insects feed often while they are growing", "Its cells stop dividing at night": "is not the reason", "It loses mass as it grows": "is wrong because its dry mass increases steadily"}, "Page 246")
idea("medium", CD, "Which plant can show **secondary growth**?", "Mango",
     "Mango is a **dicotyledon** with cambium, so its stem becomes thicker each year.",
     {"Maize": "is a monocotyledon and has no cambium", "Rice": "is a monocotyledon and has no cambium", "Guinea grass": "is a monocotyledon and has no cambium"}, "Page 244")
idea("medium", CD, "What happens to a shoot when its **tip is cut off**?", "It stops growing in length for some time",
     "The tip makes **auxin**, which causes the cells below it to lengthen.",
     {"It grows faster than before": "is wrong because the source of auxin is gone", "It bends towards gravity": "is wrong because shoots bend away from gravity", "It forms a new root at the top": "is wrong because this does not happen"}, "Page 245")
idea("medium", CD, "In mitosis, what are the two identical strands of a **copied chromosome** called?", "Chromatids",
     "The two **chromatids** are held together at the centromere until they are pulled apart.",
     {"Centrioles": "help to form the spindle in animal cells", "Gametes": "are sex cells", "Genes": "are short parts of a chromosome that control characters"}, "Page 241")
idea("medium", CD, "Which hormone controls growth of the **skeleton and muscles** in humans?", "Growth hormone from the pituitary gland",
     "Too little of it in childhood causes **dwarfism**, and too much causes gigantism.",
     {"Insulin from the pancreas": "controls blood sugar", "Adrenaline from the adrenal glands": "prepares the body for action", "Auxin from the shoot tip": "is a plant hormone"}, "Page 248")

# ======================= HARD =======================
idea("hard", CD, "Which statement describes a **difference** between mitosis and meiosis?", "Mitosis gives identical cells, but meiosis gives varied cells",
     "In meiosis, paired chromosomes **exchange parts** and are shared out in different ways.",
     {"Mitosis happens in gonads, but meiosis happens in skin": "is wrong because meiosis takes place in the gonads and not in the skin", "Mitosis has two divisions, but meiosis has one": "is the wrong way round", "Mitosis gives four cells, but meiosis gives two": "is the wrong way round"}, "Pages 240-241 and 260")
calc("hard", CD, "Lines 2 mm apart are marked on a young root. After 8 hours, the lines in one region are **10 mm** apart. What is the rate of growth in that region?", "1 mm/h",
     "Increase = $10 - 2 = 8$ mm in 8 hours, so the rate is $8 \\div 8 = 1$ mm per hour.",
     {"1.25 mm/h": (Q(10 / 8, "mm/h"), "forgets to subtract the first 2 mm"), "8 mm/h": (Q(8, "mm/h"), "gives the total increase, not the increase per hour"), "4 mm/h": (Q(8 / 2, "mm/h"), "divides by 2 mm instead of by the time")}, Q((10 - 2) / 8, "mm/h"))
idea("hard", CD, "In what order do these events of **mitosis** happen?", "Chromosomes thicken, line up in the middle, separate, two nuclei form",
     "The nuclear membrane disappears after the chromosomes thicken. **Spindle fibres** then line them up and pull the chromatids apart.",
     {"Chromosomes line up in the middle, thicken, two nuclei form, separate": "is wrong because the nuclei form last", "Chromosomes separate, thicken, line up in the middle, two nuclei form": "is wrong because they must line up before they separate", "Two nuclei form, chromosomes thicken, separate, line up in the middle": "is wrong because the new nuclei form at the end"}, "Pages 240-241")
idea("hard", CD, "Seedlings kept in the **dark** become taller than those kept in light. Have they grown better?", "No, because their dry mass is smaller",
     "They are thin, weak and yellow. They use up stored food and cannot make more without **light**.",
     {"Yes, because height is the best measure of growth": "is wrong because height alone can mislead", "Yes, because they have made more food in the dark": "is wrong because photosynthesis needs light", "No, because growth can take place only in light": "is wrong because growth does take place in the dark"}, "Page 242")
idea("hard", CD, "Why must gametes have **half** the number of chromosomes of body cells?", "So that the number stays the same after fertilisation",
     "When two gametes with 23 chromosomes join, the zygote has the normal **46**.",
     {"So that the gametes can move faster": "is wrong because movement does not depend on this", "So that the offspring are all identical": "is wrong because gametes give variation", "So that the zygote has twice the normal number": "is what would happen if the number were not halved"}, "Pages 257 and 260")
idea("hard", CD, "In a human, the **head** grows fast early in life while the legs grow more later. What is this pattern called?", "Allometric growth",
     "In **allometric** growth, parts of the body grow at different rates from the whole.",
     {"Isometric growth": "means that a part grows at the same rate as the whole body", "Intermittent growth": "is the step-like growth of insects", "Secondary growth": "is the thickening of stems and roots"}, "Page 243")
idea("hard", CD, "A gardener cuts off the tip of a hedge plant. Why does the hedge become **bushier**?", "The side buds are no longer held back by auxin",
     "**Auxin** from the tip normally stops the side buds from growing. This is called apical dominance.",
     {"The roots stop taking in water": "is wrong because this would make the plant wilt", "The leaves make more chlorophyll": "is not the cause of branching", "The stem starts to grow downwards": "is wrong because side branches grow outwards and upwards"}, "Page 245")

paper.write(sys.argv[1])
