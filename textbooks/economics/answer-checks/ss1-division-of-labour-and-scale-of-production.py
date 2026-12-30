r"""SS1 Division of labour and scale of production questions (Essential Economics, Chapters 4 and 5, pages 68-76).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss1-division-of-labour-and-scale-of-production.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Production")
calc, idea = paper.calc, paper.idea

DV, SP, SZ = "Division of labour and specialisation", "Scale of production and economies of scale", "Business Organisations / Firms, industries and size of firms"

# ======================= EASY =======================
idea("easy", DV, "Breaking production into **separate stages**, each done by a different worker, is called", "division of labour",
     "In a bakery, one worker mixes, another shapes and another **bakes**.",
     {"mobility of labour": "is the movement of workers between places or jobs", "efficiency of labour": "is how much a worker produces in a given time", "supply of labour": "is the number of people ready to work"}, "Page 70")
idea("easy", DV, "Which is an **advantage** of division of labour?", "Greater output",
     "Workers become **faster** by repeating the same task.",
     {"Boredom": "is a disadvantage of repeating one task", "Loss of craft skills": "is a disadvantage", "Dependence on other workers": "is a disadvantage"}, "Pages 71-72")
idea("easy", DV, "Which is a **disadvantage** of division of labour?", "The work becomes monotonous",
     "Doing the **same task** every day can be dull.",
     {"Workers gain more skill": "is an advantage", "Time is saved": "is an advantage", "Goods are of a standard quality": "is an advantage"}, "Page 72")
idea("easy", SP, "The fall in **cost per unit** as a firm grows is due to", "economies of scale",
     "Large firms spread their costs over **more units**.",
     {"division of profits": "is the sharing of profit among owners", "scale of preference": "is a list of wants in order of importance", "opportunity cost": "is the alternative given up"}, "Page 74")
idea("easy", SP, "A large firm buys raw materials **in bulk** and is given a discount. This is a", "marketing economy",
     "**Marketing (commercial)** economies come from buying and selling in large quantities.",
     {"technical economy": "comes from better machines", "financial economy": "comes from cheaper and easier loans", "welfare economy": "comes from better services for workers"}, "Page 74")
idea("easy", DV, "The Niger Delta concentrates on **petroleum** because it is found there. This is", "geographical specialisation",
     "It is also called **territorial** specialisation.",
     {"specialisation by process": "divides one job into stages", "specialisation by sex": "gives different jobs to men and women", "specialisation by age": "gives different jobs to the young and the old"}, "Page 71")
idea("easy", DV, "The benefits of division of labour are **limited** mainly by the", "size of the market",
     "There is no point in producing a large quantity that **cannot be sold**.",
     {"colour of the product": "does not affect it", "name of the firm": "does not affect it", "age of the workers' children": "does not affect it"}, "Page 72")
idea("easy", SZ, "Which is a feature of a **small** firm?", "It needs little capital",
     "Small firms usually have **few workers** and simple equipment.",
     {"It sells to the whole world": "is more typical of a large firm", "It has its own research department": "is typical of a large firm", "It uses heavy machines": "is typical of a large firm"}, "Page 73")

# ======================= MEDIUM =======================
idea("medium", DV, "How does division of labour **save time**?", "Workers do not keep changing tools and tasks",
     "Moving from one operation to another **wastes** time.",
     {"Workers take longer breaks": "would waste time", "Each worker makes the whole product alone": "is the opposite of division of labour", "Fewer goods are made each day": "is false, since output rises"}, "Page 71")
idea("medium", DV, "In which business is division of labour **hardest** to use?", "A barber's shop with one customer at a time",
     "A personal **service** cannot easily be split into many stages.",
     {"A car assembly plant": "has many separate stages", "A printing press": "has stages such as typing, printing and binding", "A shoe factory": "has stages such as cutting, sewing and packing"}, "Page 72")
idea("medium", DV, "Why does specialisation make **exchange** necessary?", "People produce only a few of the goods they need",
     "A tailor needs the farmer's food, and the farmer needs the tailor's **clothes**.",
     {"People produce all the goods they need": "is wrong because then no exchange would be needed", "Specialisation reduces the total output": "is false, since output rises", "Money can no longer be used": "is false. Money makes exchange easier"}, "Page 73")
idea("medium", DV, "One absent worker can **stop** a whole production line. Which disadvantage of division of labour is this?", "Interdependence of workers",
     "Each stage **depends** on the one before it.",
     {"Decline in craftsmanship": "is the loss of the skill to make a whole product", "Monotony of work": "is the dullness of repeating one task", "Immobility of labour": "is the difficulty of changing jobs"}, "Page 72")
idea("medium", SP, "A big firm is able to borrow from banks at a **lower rate of interest** than a small one. This is a", "financial economy",
     "Banks trust large firms because they have more assets to offer as **collateral**.",
     {"managerial economy": "comes from employing specialist managers", "technical economy": "comes from using better machines", "risk-bearing economy": "comes from making several products"}, "Page 74")
idea("medium", SP, "A company makes soap, drinks and biscuits so that a loss on one can be **covered** by the others. This is a", "risk-bearing economy",
     "Making several products is called **diversification**.",
     {"marketing economy": "comes from buying and selling in bulk", "welfare economy": "comes from better services for workers", "technical economy": "comes from using better machines"}, "Page 74")
idea("medium", SP, "A firm grows so large that managers **lose control** and cost per unit rises. This is an", "internal diseconomy",
     "It arises **inside** the firm as it becomes too big.",
     {"internal economy": "lowers the cost per unit", "external economy": "lowers cost because of the growth of the industry", "opportunity cost": "is the alternative given up"}, "Page 74")
idea("medium", SP, "Many textile firms settle in one town, and the town develops **trained workers and good roads** that all of them use. This is an", "external economy",
     "The benefit comes from **outside** the single firm, through the growth of the industry.",
     {"internal economy": "comes from the growth of the firm itself", "internal diseconomy": "raises cost inside a firm", "external diseconomy": "raises cost as the industry grows, for example through traffic jams"}, "Pages 69 and 75")
idea("medium", SZ, "Why do many **small firms** survive beside large ones?", "They give personal service in small markets",
     "Tailors, hairdressers and corner shops serve customers' **individual tastes**.",
     {"They always have lower costs than large firms": "is false, since large firms enjoy economies of scale", "They are not allowed to grow by law": "is false", "They have more capital than large firms": "is false"}, "Pages 69 and 73")
calc("medium", SP, "It costs a firm **₦200,000** to make 1,000 plates and **₦300,000** to make 2,000 plates. By how much does the cost **per plate** fall?", "₦50",
     "It falls from ₦200,000 ÷ 1,000 = ₦200 to ₦300,000 ÷ 2,000 = ₦150: a fall of **₦50**.",
     {"₦100": (F(300000 - 200000, 1000), "is the extra cost of each extra plate"), "₦150": (150, "is the new cost per plate"), "₦200": (200, "is the old cost per plate")}, F(200000, 1000) - F(300000, 2000))
idea("medium", SZ, "Which of these **limits** the growth of a firm?", "A small market for its product",
     "A firm cannot sell more than its customers are **willing to buy**.",
     {"Easy access to loans": "helps a firm to grow", "Rising demand for its product": "helps a firm to grow", "A wide choice of skilled managers": "helps a firm to grow"}, "Pages 68 and 75")

# ======================= HARD =======================
calc("hard", DV, "Working alone, a tailor makes **2** shirts a day. Five tailors who divide the work make **25** shirts a day together. By how many shirts a day has output **per worker** increased?", "3",
     "Output per worker is now 25 ÷ 5 = 5 shirts, up from 2: an increase of **3**.",
     {"15": (25 - 5 * 2, "is the increase in total output"), "5": (F(25, 5), "is the new output per worker"), "23": (25 - 2, "compares five workers with one")}, F(25, 5) - 2)
calc("hard", SP, "A factory has a fixed cost of **₦600,000**, and each chair costs a further **₦2,000** to make. By how much does the **average cost** of a chair fall when output rises from 200 to 600 chairs?", "₦2,000",
     "At 200 chairs: ₦3,000 + ₦2,000 = ₦5,000. At 600: ₦1,000 + ₦2,000 = ₦3,000. The fall is **₦2,000**.",
     {"₦3,000": (F(600000, 600) + 2000, "is the average cost at 600 chairs"), "₦5,000": (F(600000, 200) + 2000, "is the average cost at 200 chairs"), "₦1,000": (F(600000, 600), "is the fixed cost per chair at 600 chairs")}, F(600000, 200) - F(600000, 600))
idea("hard", SP, "Which is an **internal** economy of scale?", "A large farm buys a combine harvester that a small farm could not use fully",
     "It is a **technical** economy, since it comes from the size of the farm itself.",
     {"A new government road cuts transport costs for all the farms in the area": "is an external economy", "A local college trains workers for every farm in the area": "is an external economy", "Feed mills open nearby because there are many poultry farms": "is an external economy"}, "Pages 69 and 74")
idea("hard", SP, "Too many firms crowd into one industrial area. Rents rise and roads are jammed, so **every** firm's costs go up. This is an", "external diseconomy",
     "The higher cost comes from the growth of the **whole area**, not from one firm's size.",
     {"external economy": "would lower the firms' costs", "internal economy": "comes from one firm's growth and lowers its cost", "internal diseconomy": "comes from one firm growing too large"}, "Pages 69 and 75")
idea("hard", DV, "How do **division of labour** and **specialisation** differ?", "Division of labour is one form of specialisation",
     "**Specialisation** also covers a firm, a region or a country that concentrates on certain goods.",
     {"Specialisation is one stage in the division of labour": "reverses the relationship", "Division of labour is used only on farms and specialisation only in factories": "is false, since both are found in many kinds of work", "They are opposites, so a firm cannot have both": "is false, since they go together"}, "Page 70")
idea("hard", SZ, "A firm making **hand-carved doors** to each customer's own design finds it hard to expand. The main reason is that", "its goods cannot be standardised for mass production",
     "Large-scale production works best with **identical** goods.",
     {"its product has no market value": "is wrong because customers pay for the doors", "it enjoys too many economies of scale": "is wrong because these would help it to grow", "large firms are banned from making doors": "is false"}, "Pages 69 and 75")
idea("hard", DV, "Division of labour may lead to **unemployment** because", "machines can take over simple, repeated tasks",
     "When a job is split into small steps, each step is easier to **mechanise**.",
     {"it lowers the total output of the firm": "is wrong because output rises", "it needs every worker to know all the stages": "is wrong because each worker needs only one skill", "it makes goods too costly to sell": "is wrong because the cost per unit falls"}, "Page 72")

paper.write(sys.argv[1])
