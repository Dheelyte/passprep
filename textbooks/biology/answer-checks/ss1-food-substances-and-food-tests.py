r"""SS1 Food substances, balanced diet and food tests questions (Modern Biology, Chapter 3, pages 51-58).

Original questions that follow the book. None copy its examples or exercises.

Checks: see bio.py.
Usage: python3 ss1-food-substances-and-food-tests.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bio import *

paper = Paper("Nutrition")
calc, idea = paper.calc, paper.idea

FS, FT = "Food substances and balanced diet", "Food tests"

# ======================= EASY =======================
idea("easy", FS, "Which class of food is the body's **main source of energy**?", "Carbohydrates",
     "Yam, rice, garri and bread are rich in **carbohydrates**.",
     {"Vitamins": "keep the body healthy but give no energy", "Mineral salts": "give no energy", "Proteins": "are used mainly for growth and repair"}, "Pages 51-52")
idea("easy", FS, "Which of these foods is rich in **protein**?", "Beans",
     "**Beans**, fish, meat, eggs and milk are good sources of protein.",
     {"Garri": "is mostly starch", "Palm oil": "is mostly fat", "Orange": "is rich in vitamin C and water"}, "Pages 52 and 57")
idea("easy", FS, "Which disease is caused by a lack of **vitamin C**?", "Scurvy",
     "**Scurvy** causes swollen, bleeding gums. Fresh fruits prevent it.",
     {"Rickets": "is caused by a lack of vitamin D or calcium", "Beri-beri": "is caused by a lack of vitamin B1", "Goitre": "is caused by a lack of iodine"}, "Page 54")
idea("easy", FS, "Which mineral does the body need to make **haemoglobin**?", "Iron",
     "A lack of **iron** leads to anaemia. Liver, meat and green vegetables contain it.",
     {"Iodine": "is needed to make the hormone thyroxine", "Calcium": "is needed for bones and teeth", "Fluorine": "hardens the teeth"}, "Page 53")
idea("easy", FT, "What colour does **iodine solution** turn when it is added to boiled yam?", "Blue-black",
     "Yam contains **starch**, which gives a blue-black colour with iodine.",
     {"Brick-red": "is seen when Benedict's or Fehling's solution is heated with a reducing sugar", "Violet": "is the colour given by proteins in the biuret test", "Yellow-brown": "is the colour of iodine when there is no starch"}, "Page 56")
idea("easy", FS, "Which disease in children is caused by a serious lack of **protein**?", "Kwashiorkor",
     "A child with **kwashiorkor** has a swollen belly and feet and grows poorly.",
     {"Scurvy": "is caused by a lack of vitamin C", "Night blindness": "is caused by a lack of vitamin A", "Rickets": "is caused by a lack of vitamin D or calcium"}, "Page 58")
idea("easy", FS, "What is the use of **roughage** in the diet?", "It helps food to move along the bowels",
     "**Roughage** is mostly cellulose, which humans cannot digest. It prevents constipation.",
     {"It gives the body energy": "is wrong because humans cannot digest it", "It builds new tissues": "is the work of proteins", "It hardens bones and teeth": "is the work of calcium and phosphorus"}, "Page 56")
idea("easy", FT, "Which food substance is present if a food leaves a **translucent grease spot** on paper?", "Fat or oil",
     "A grease spot lets light through and does **not dry up**, unlike a water spot.",
     {"Starch": "is tested with iodine solution", "Protein": "is tested with Millon's reagent or the biuret test", "Glucose": "is tested with Benedict's solution"}, "WAEC syllabus, B2(c)")

# ======================= MEDIUM =======================
idea("medium", FS, "What are proteins broken down into before they are **absorbed**?", "Amino acids",
     "**Amino acids** are small enough to pass into the blood.",
     {"Fatty acids and glycerol": "come from fats and oils", "Glucose": "comes from carbohydrates", "Nucleotides": "are the units of DNA and RNA"}, "Page 52")
idea("medium", FS, "Which pair of substances is formed when **fats** are digested?", "Fatty acids and glycerol",
     "One molecule of fat gives **three fatty acids** and one glycerol.",
     {"Glucose and fructose": "come from sucrose", "Amino acids and glucose": "come from proteins and carbohydrates", "Glucose and galactose": "come from lactose"}, "Page 52")
idea("medium", FT, "A food is warmed with **Benedict's solution** and an orange-red precipitate forms. What does the food contain?", "A reducing sugar",
     "**Glucose** and maltose are reducing sugars.",
     {"Starch": "gives a blue-black colour with iodine", "A protein": "gives a red colour with Millon's reagent", "A fat": "gives a red colour with Sudan III"}, "Page 56")
idea("medium", FT, "In the **biuret test**, which reagents are added to the food?", "Sodium hydroxide, then copper (II) tetraoxosulphate (VI)",
     "A **violet** colour shows that protein is present.",
     {"Dilute hydrochloric acid, then Benedict's solution": "is part of the test for a non-reducing sugar", "Iodine, then ethanol": "is not a test for protein", "Concentrated trioxonitrate (V) acid, then ammonia": "is the xanthoproteic test, another test for protein"}, "Page 56")
idea("medium", FT, "Why is sucrose boiled with **dilute acid** before testing it with Fehling's solution?", "To break it into reducing sugars",
     "Sucrose is not a reducing sugar. The acid breaks it into **glucose and fructose**, which give a positive test.",
     {"To change it into starch": "is wrong because acid breaks large molecules down", "To make the solution alkaline": "is wrong because acid does the opposite, so it must be neutralised before the test", "To kill bacteria in it": "is not the purpose of the acid"}, "Page 56")
idea("medium", FS, "Why must young children eat more **protein** for their size than adults?", "They are growing and forming new tissues",
     "**Protein** supplies the amino acids for building new cells.",
     {"They do more work than adults do": "is wrong because energy for work comes mainly from carbohydrates and fats", "They cannot digest carbohydrates well": "is wrong because children digest carbohydrates", "They store protein for later use": "is wrong because the body cannot store extra protein"}, "Pages 52 and 57")
idea("medium", FS, "Which vitamin can be made in the **skin** in sunlight?", "Vitamin D",
     "**Vitamin D** helps the body to absorb calcium and phosphorus for strong bones.",
     {"Vitamin A": "comes from foods such as palm oil, liver and carrots", "Vitamin C": "comes from fresh fruits and vegetables", "Vitamin K": "comes from vegetables and from bacteria in the bowel"}, "Page 54")
idea("medium", FS, "A person cannot see well in **dim light**. Which food would help most?", "Palm oil",
     "Red **palm oil** is rich in the substance the body changes to vitamin A. A lack of this vitamin causes night blindness.",
     {"White rice": "contains mostly starch", "Table salt": "supplies sodium and chlorine", "Sugar": "supplies only energy"}, "Page 54")
idea("medium", FS, "What is a **balanced diet**?", "All the classes of food in the right amounts",
     "The **right amounts** depend on age, sex, work and state of health.",
     {"Equal amounts of every class of food": "is wrong because the body needs far more carbohydrate than vitamins", "Plenty of protein and nothing else": "leaves out the other classes", "Any food that satisfies hunger": "may lack proteins, vitamins or minerals"}, "Pages 56-57")
idea("medium", FS, "Swelling in the front of the neck, called **goitre**, is caused by a lack of", "iodine",
     "The thyroid gland needs **iodine** to make its hormone. It swells when there is too little. Sea foods and iodised salt supply it.",
     {"iron": "shortage causes anaemia", "calcium": "shortage causes soft bones", "vitamin K": "shortage causes slow clotting of blood"}, "Page 53")
calc("medium", FS, "1 g of carbohydrate gives 17 kJ of energy. How much energy does **250 g** of carbohydrate give?", "4,250 kJ",
     "$250 \\times 17 = 4250$ kJ.",
     {"267 kJ": (Q(250 + 17, "kJ"), "adds the numbers instead of multiplying"), "425 kJ": (Q(25 * 17, "kJ"), "uses 25 g instead of 250 g"), "14.7 kJ": (Q(250 / 17, "kJ"), "divides instead of multiplying")}, Q(250 * 17, "kJ"), rounded=True)

# ======================= HARD =======================
idea("hard", FT, """A student tested a food and got these results.

| Test | Result |
|---|---|
| Iodine solution | Yellow-brown |
| Benedict's solution, heated | Blue |
| Millon's reagent, heated | Red |
| Sudan III | Red |

What does the food contain?""", "Protein and fat",
     "The **red** colour with Millon's reagent shows protein, and the red with Sudan III shows fat.",
     {"Starch and protein": "is wrong because iodine did not turn blue-black", "Reducing sugar and fat": "is wrong because Benedict's solution stayed blue", "Starch and reducing sugar": "is wrong because both of those tests were negative"}, "Page 56")
idea("hard", FS, "Why does **fat** make a better energy store than carbohydrate?", "It gives over twice as much energy per gram",
     "1 g of fat gives about **38 kJ**, while 1 g of carbohydrate gives about 17 kJ.",
     {"It dissolves easily in blood": "is wrong because fats do not dissolve in water", "It is digested much faster": "is wrong because fats take longer to digest", "It contains nitrogen": "is wrong because fats contain only carbon, hydrogen and oxygen"}, "Page 57")
idea("hard", FS, "How does **marasmus** differ from kwashiorkor?", "The child lacks both energy foods and protein",
     "A child with marasmus is very **thin and wasted**. In kwashiorkor the child gets starchy food but too little protein, and the body swells.",
     {"The child has a swollen belly and feet": "describes kwashiorkor", "The child eats too much starchy food": "is linked with kwashiorkor", "The child lacks only vitamin D": "describes rickets"}, "Page 58")
idea("hard", FS, "Which vitamins **dissolve in fat** and can be stored in the body?", "A, D, E and K",
     "**Vitamins B and C** dissolve in water, so they must be eaten often.",
     {"A, B, C and D": "is wrong because B and C dissolve in water", "B and C": "are the water-soluble vitamins", "C, D, E and K": "is wrong because C dissolves in water"}, "Page 52")
idea("hard", FS, "Rice is cooked and then kept boiling for a long time with vegetables. Which nutrient is most likely to be **destroyed**?", "Vitamin C",
     "**Vitamin C** is easily broken down by heat. It also dissolves in the cooking water.",
     {"Starch": "is made easier to digest by cooking", "Iron": "is an element and cannot be destroyed by heat", "Fat": "is not destroyed at the boiling point of water"}, "Page 54")
idea("hard", FS, "Which element is found in **proteins** but not in carbohydrates or fats?", "Nitrogen",
     "All three contain carbon, hydrogen and oxygen. Only proteins contain **nitrogen**, and many also contain sulphur.",
     {"Carbon": "is found in all three", "Hydrogen": "is found in all three", "Oxygen": "is found in all three"}, "Pages 51-52")
calc("hard", FS, "A meal contains 100 g of carbohydrate, 20 g of protein and 10 g of fat. Using **17 kJ/g** for carbohydrate and protein and **38 kJ/g** for fat, what is its total energy?", "2,420 kJ",
     "$(100 + 20) \\times 17 + 10 \\times 38 = 2040 + 380 = 2420$ kJ.",
     {"2,210 kJ": (Q(130 * 17, "kJ"), "uses 17 kJ/g for the fat as well"), "2,040 kJ": (Q(120 * 17, "kJ"), "leaves out the fat"), "2,080 kJ": (Q(100 * 17 + 10 * 38, "kJ"), "leaves out the protein")}, Q(120 * 17 + 10 * 38, "kJ"))

paper.write(sys.argv[1])
