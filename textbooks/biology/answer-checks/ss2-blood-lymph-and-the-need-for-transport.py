r"""SS2 Need for transport, blood and lymph questions (Modern Biology, Chapter 14, pages 188-189 and 301-309).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss2-blood-lymph-and-the-need-for-transport.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Transport")
calc, idea = paper.calc, paper.idea

NT, BL = "Need for transport systems", "Blood and lymph"

# ======================= EASY =======================
idea("easy", BL, "Which blood cells carry **oxygen**?", "Red blood cells",
     "They contain **haemoglobin**, which combines with oxygen.",
     {"White blood cells": "defend the body against germs", "Platelets": "help blood to clot", "Nerve cells": "carry messages and are not in the blood"}, "Pages 306-307")
idea("easy", BL, "What is the main job of **white blood cells**?", "Defending the body against germs",
     "Some **swallow** germs, and others make antibodies.",
     {"Carrying oxygen": "is done by red blood cells", "Clotting the blood": "is started by platelets", "Carrying digested food to the cells": "is done by the plasma"}, "Pages 306 and 308")
idea("easy", BL, "The **liquid part** of the blood is called", "plasma",
     "**Plasma** is mostly water. It carries food, wastes, hormones and blood cells.",
     {"lymph": "is fluid found in lymph vessels", "serum": "is plasma without the clotting proteins", "haemoglobin": "is the red pigment in red blood cells"}, "Page 306")
idea("easy", BL, "Which parts of the blood help it to **clot**?", "Platelets",
     "**Platelets** are tiny pieces of cells that act when a blood vessel is cut.",
     {"Red blood cells": "carry oxygen", "Lymphocytes": "make antibodies", "Hormones": "are chemical messengers"}, "Pages 189 and 306")
idea("easy", BL, "Which substance makes up most of the **plasma**?", "Water",
     "About **90%** of plasma is water. Food, wastes, salts and proteins are dissolved in it.",
     {"Glucose": "is present in a small amount only", "Haemoglobin": "is inside the red blood cells", "Urea": "is a waste present in a very small amount"}, "Page 305")
idea("easy", NT, "How does ***Amoeba*** get oxygen to all parts of its cell?", "By diffusion",
     "It is so small that no part is far from the **surface**.",
     {"By a heart": "is wrong because it has no organs", "By blood vessels": "is wrong because it has no organs", "By lymph nodes": "is wrong because it has no organs"}, "Page 301")
idea("easy", BL, "Which substance does blood carry from the **cells to the lungs** to be removed?", "Carbon dioxide",
     "**Carbon dioxide** is a waste product of respiration.",
     {"Oxygen": "is carried from the lungs to the cells", "Glucose": "is carried from the gut and liver to the cells", "Bile": "is carried by the bile duct, not by the blood"}, "Page 307")
idea("easy", BL, "Where are **red blood cells** made in an adult?", "Bone marrow",
     "The **red marrow** of bones such as the ribs and breastbone makes millions each second.",
     {"Liver": "breaks down old red cells and stores iron", "Heart": "pumps the blood", "Kidney": "filters the blood"}, "Page 306")

# ======================= MEDIUM =======================
idea("medium", NT, "Why can the leaves of a tall tree not depend on **diffusion** alone to bring water from the roots?", "Diffusion is too slow over a long distance",
     "The tree needs **xylem** vessels, through which water moves in bulk.",
     {"Diffusion takes place only in animals": "is wrong because it takes place in all living things and in non-living things", "Leaves do not need any water": "is wrong because they use it in photosynthesis", "Diffusion works only at night": "is wrong because it goes on all the time"}, "Page 301")
calc("medium", NT, "What is the **surface area to volume ratio** of a cube of side 2 cm?", "3",
     "Surface area = $6 \\times 2^2 = 24$ cm². Volume = $2^3 = 8$ cm³. Ratio = $24 \\div 8 = 3$.",
     {"6": (6, "is the ratio for a cube of side 1 cm"), "2": (F(6 * 9, 27), "is the ratio for a cube of side 3 cm"), "0.33": (F(33, 100), "divides volume by surface area")}, F(6 * 2 ** 2, 2 ** 3))
idea("medium", NT, "In an **open** circulatory system, as in insects, the blood", "flows into spaces around the organs",
     "In a **closed** system, as in vertebrates, blood always stays inside vessels.",
     {"always stays inside vessels": "describes a closed system", "carries most of the oxygen": "is wrong because insects use air tubes for oxygen", "has no heart of any kind to move it along": "is wrong because insects have a tube-like heart"}, "Pages 303-304")
idea("medium", BL, "How is a red blood cell **suited** to carrying oxygen?", "It has no nucleus and a large surface",
     "The cell is a thin disc, hollow on both sides, and is **packed with haemoglobin**.",
     {"It is round and very large": "would give it a small surface for its volume", "It moves by itself to the lungs and back": "is wrong because it is carried in the plasma", "It has many nuclei": "would leave less room for haemoglobin"}, "Page 306")
idea("medium", BL, "Which statement compares **red and white** blood cells correctly?", "White cells have a nucleus and are fewer",
     "There are about **5 million** red cells but only about 7,000 white cells in 1 mm³ of blood.",
     {"Red cells have a nucleus and are fewer": "is wrong on both points for mammals", "White cells contain haemoglobin": "is wrong because only red cells do", "Red cells make antibodies": "is wrong because some white cells do this"}, "Page 306")
idea("medium", BL, "In which form is most oxygen carried in the blood?", "Oxyhaemoglobin",
     "Haemoglobin takes up oxygen in the lungs and gives it up in the **tissues**.",
     {"Carbaminohaemoglobin": "carries some carbon dioxide", "Dissolved gas in plasma": "is only a very small part", "Hydrogentrioxocarbonate (IV) ions": "carry most of the carbon dioxide"}, "Page 307")
idea("medium", BL, "During clotting, soluble **fibrinogen** is changed into", "fibrin threads",
     "The **fibrin** forms a net that traps blood cells and closes the wound. The enzyme thrombin does this.",
     {"red blood cells": "are only trapped in the clot", "prothrombin": "is changed to thrombin earlier in the process", "calcium ions": "are needed for clotting but are not made from fibrinogen"}, "Page 189")
idea("medium", BL, "What is **lymph** made from?", "Tissue fluid that drains into lymph vessels",
     "It is returned to the blood through veins near the **neck**.",
     {"Red cells that leave the capillaries": "is wrong because red cells stay in the blood", "Bile from the liver": "goes to the duodenum", "Water from the large intestine": "goes into the blood"}, "Page 308")
idea("medium", BL, "What do **lymph nodes** do?", "Filter germs from the lymph and make white cells",
     "They may become **swollen** when there is an infection nearby.",
     {"Pump blood to the lungs": "is the work of the heart", "Store bile": "is the work of the gall bladder", "Make red blood cells": "is the work of the bone marrow"}, "Page 309")
idea("medium", BL, "A person of blood group **O** can give blood to people of all the ABO groups. Why?", "Group O red cells have neither A nor B antigens",
     "There is nothing on the cells for the receiver's **antibodies** to attack.",
     {"Group O blood has no red cells": "is wrong because all blood has red cells", "Group O blood has no plasma": "is wrong because all blood has plasma", "Group O red cells have both A and B antigens": "describes group AB"}, "WAEC and JAMB syllabuses")
idea("medium", BL, "What is an **antibody**?", "A protein that acts against a particular germ",
     "Each kind of **antibody** fits only one kind of antigen.",
     {"A germ that causes disease": "is a pathogen", "A cell that carries oxygen": "is a red blood cell", "A drug made from a mould": "is an antibiotic"}, "Pages 189 and 308")

# ======================= HARD =======================
idea("hard", BL, "A person who has just moved to a **high mountain** slowly makes more red blood cells. Why?", "There is less oxygen in the air",
     "More red cells mean more **haemoglobin** to pick up the small amount of oxygen.",
     {"There is more carbon dioxide in the food": "is not true", "The body loses all its iron": "is wrong because iron is needed to make red cells", "The heart stops pumping so fast": "is wrong because it beats faster at first"}, "Pages 306-307")
idea("hard", BL, "Why is **carbon monoxide** from a generator deadly in a closed room?", "It joins haemoglobin and does not let go easily",
     "Less haemoglobin is left to carry **oxygen** to the brain.",
     {"It dissolves the red blood cells": "is wrong because the cells remain", "It makes the blood clot in the veins": "is not how it kills", "It turns oxygen into nitrogen": "is not possible"}, "Page 307; WAEC syllabus, Section A")
idea("hard", BL, "Group A blood is given to a patient of **group B**. What is likely to happen?", "The red cells clump together and block vessels",
     "The patient's plasma has **anti-A** antibodies, which attack the donated cells.",
     {"The patient's group changes to AB": "is wrong because blood group is inherited", "Nothing, because all plasma is the same": "is wrong because the antibodies differ", "The white cells lose their nuclei": "is not what happens"}, "WAEC and JAMB syllabuses")
idea("hard", BL, "How is tissue fluid formed at the **artery end** of a capillary?", "High blood pressure pushes plasma out through the wall",
     "Large **proteins** and red cells stay behind. Most of the fluid goes back in at the vein end.",
     {"Red cells burst and release their contents": "is wrong because they stay whole", "Osmosis pulls all the blood out of the vessel": "is wrong because the blood stays in the vessel", "Lymph vessels pump fluid into the tissues": "is wrong because they drain fluid away"}, "Page 308")
idea("hard", BL, "In people with **haemophilia**, blood takes a very long time to clot. What is missing?", "A clotting factor in the plasma",
     "It is an **inherited** condition, much more common in males.",
     {"Haemoglobin in the red cells": "would cause anaemia", "Antibodies in the plasma": "would lower resistance to disease", "Glucose in the plasma": "would cause weakness, not slow clotting"}, "Page 189; WAEC syllabus, genetics")
idea("hard", BL, "Why does a second attack by the same **germ** often cause no illness?", "White cells make the right antibodies quickly",
     "Some **lymphocytes** 'remember' the germ. Vaccination works in the same way.",
     {"The germ has become harmless": "is wrong because it can still harm other people", "The body no longer has any openings": "is not possible", "Red cells have learnt to swallow all the germs": "is wrong because red cells do not do this"}, "Pages 189 and 195")
idea("hard", NT, "A flatworm has no blood system but can live well. Which feature makes this possible?", "Its thin, flat body",
     "No cell is far from the surface or the branched gut, so **diffusion** is fast enough.",
     {"Its large, round body": "would slow diffusion", "Its hard outer shell": "is wrong because it has none", "Its lack of living cells": "is wrong because it is made of living cells"}, "Pages 301 and 303")

paper.write(sys.argv[1])
