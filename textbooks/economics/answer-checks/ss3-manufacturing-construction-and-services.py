r"""SS3 Manufacturing, construction and service industries questions (Essential Economics, Chapters 41 and 42, pages 414-423).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss3-manufacturing-construction-and-services.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Industrialisation")
calc, idea = paper.calc, paper.idea

MC, SI = "Manufacturing and construction", "Service industries"

# ======================= EASY =======================
idea("easy", MC, "Which of these is a **manufacturing** activity?", "Making soap from palm oil",
     "A raw material is **changed** into a new product.",
     {"Digging tin ore from the ground": "is mining", "Repairing a customer's phone": "is a service", "Catching fish in a river": "is primary production"}, "Page 414")
idea("easy", MC, "Which of these belongs to the **construction** industry?", "Building a bridge",
     "Roads, houses and **dams** are also products of construction.",
     {"Weaving cloth": "is manufacturing", "Catching fish": "is primary production", "Selling shoes": "is trade"}, "Page 414")
idea("easy", MC, "Which of these is a **heavy** industry?", "Iron and steel",
     "Its products are bulky, and it needs very **large** machines.",
     {"Bread making": "is a light industry", "Tailoring": "is a light industry", "Soap making": "is a light industry"}, "Page 415")
idea("easy", MC, "Small craft work done **at home** with simple tools is a", "cottage industry",
     "Mat making and **pottery** are examples.",
     {"heavy industry": "uses large machines in big plants", "public corporation": "is owned by the government", "service industry": "does not make goods"}, "Page 415")
idea("easy", SI, "Service industries belong to which **sector** of the economy?", "Tertiary",
     "They provide **services**, not goods.",
     {"Primary": "takes raw materials from nature", "Secondary": "makes goods from raw materials", "Extractive": "is another name for primary"}, "Page 421")
idea("easy", SI, "Which worker gives a **direct personal service**?", "A barber",
     "The customer receives the service **in person** and pays for it.",
     {"A cloth weaver": "makes goods", "A miner": "extracts raw materials", "A welder in a car factory": "makes goods"}, "Page 422")
idea("easy", SI, "Which service protects a business against **losses from fire**?", "Insurance",
     "The business pays a regular **premium**.",
     {"Advertising": "tells buyers about goods", "Transport": "moves goods and people", "Warehousing": "stores goods"}, "Page 422")
idea("easy", SI, "Hotels, tour guides and national parks belong to which industry?", "Tourism",
     "**Yankari** Game Reserve is one of Nigeria's attractions.",
     {"Construction": "builds roads and houses", "Mining": "extracts minerals", "Telecommunications": "carries messages"}, "Page 422")

# ======================= MEDIUM =======================
idea("medium", MC, "What is **value added** in manufacturing?", "The value of output less the cost of bought-in materials",
     "A baker who turns ₦300 of flour into ₦500 of bread **adds** ₦200.",
     {"The tax added to the price of the product": "is value added tax", "The total price paid by the final buyer": "includes the cost of materials", "The cost of the raw materials alone": "is what is subtracted"}, "Page 414")
idea("medium", MC, "Which is the **most serious** complaint of Nigerian manufacturers about their costs?", "Unreliable electricity",
     "Firms must run their own **generators**, which raises the cost of each unit.",
     {"Too many skilled engineers": "is false", "Too many good roads": "is false", "Too large a supply of cheap loans": "is false"}, "Page 419")
idea("medium", MC, "How does a strong **steel industry** help other industries?", "It supplies materials for machines, vehicles and buildings",
     "This is a **forward linkage**.",
     {"It buys all the food grown by farmers": "is false", "It removes the need for electricity": "is wrong because steel making uses much power", "It stops other firms from hiring workers": "is false"}, "Pages 415 and 418")
idea("medium", MC, "How does manufacturing help to **diversify** Nigeria's economy?", "It gives the country other goods to sell besides oil",
     "The country then depends less on **one** source of income.",
     {"It makes the country depend only on oil": "is the opposite", "It turns all farmers into traders": "is false", "It ends trade with other countries": "is false"}, "Page 418")
idea("medium", MC, "Which industry's product is **used where it is made** and cannot be moved to the buyer?", "Construction",
     "A **road or house** stays on its site.",
     {"Textiles": "are carried to markets", "Food processing": "makes goods that are carried to markets", "Car assembly": "makes goods that are carried to markets"}, "Page 414")
idea("medium", MC, "How does building a new **road** help a farming area?", "Crops reach the market faster and at lower cost",
     "Less food **spoils** on the way.",
     {"Farmers no longer need to plant": "is false", "The price of transport rises": "is the opposite", "Fewer traders can visit the area": "is the opposite"}, "Pages 414 and 419")
idea("medium", SI, "Banking, insurance, transport and warehousing are together called", "aids to trade",
     "They make buying and selling **easier**.",
     {"primary industries": "extract raw materials", "factors of production": "are land, labour, capital and the entrepreneur", "public goods": "are goods such as street lights"}, "Pages 421-423")
idea("medium", SI, "Which pair are both providers of **indirect services**, paid for by the public through taxes?", "Police officer and soldier",
     "The government **pays** them out of public revenue.",
     {"Barber and private tutor": "are paid directly by customers", "Taxi driver and hairdresser": "are paid directly by customers", "Farmer and miner": "are primary producers"}, "Page 423")
idea("medium", SI, "How has the growth of **mobile phones** helped small traders in Nigeria?", "They can find buyers and receive payment easily",
     "**Transfers** and online selling save time and transport.",
     {"They no longer need any goods to sell": "is false", "They must all move to the cities": "is false", "They pay no costs at all": "is false"}, "Pages 421-423")
idea("medium", SI, "Which of these is a feature of a **service**, compared with a good?", "It cannot be stored for later sale",
     "An **empty seat** on a bus that has left cannot be sold.",
     {"It can be packed in a carton": "describes a good", "It can be touched and weighed": "describes a good", "It can be resold by a shopkeeper": "describes a good"}, "Page 421")
calc("medium", SI, "A country's GDP is **₦240 trillion**. Agriculture produces **₦60 trillion** and industry **₦48 trillion**. What percentage comes from **services**?", "55%",
     "Services = 240 − 60 − 48 = ₦132 trillion, and 132 ÷ 240 = **55%**.",
     {"45%": (45, "is the share of agriculture and industry"), "25%": (25, "is the share of agriculture"), "75%": (75, "leaves out only agriculture")}, F(240 - 60 - 48, 240) * 100)

# ======================= HARD =======================
calc("hard", MC, "A factory's yearly output sells for **₦90 million**. It buys raw materials for **₦38 million**, power for **₦12 million** and pays wages of **₦20 million**. What is its **value added**?", "₦40 million",
     "90 − (38 + 12) = **₦40 million**. Wages are **part of** value added, not a bought-in material.",
     {"₦20 million": (20, "also subtracts the wages"), "₦52 million": (52, "leaves out the cost of power"), "₦50 million": (50, "is the cost of materials and power")}, 90 - 38 - 12)
idea("hard", MC, "A car plant in Nigeria imports **every part** and only fits them together. Why does it add little to national income?", "Most of the car's value is produced abroad",
     "Making parts **locally** would keep more income in the country.",
     {"Cars are not counted in national income": "is false", "The workers are paid in cars": "is false", "The plant does not use any labour": "is false, since workers fit the parts"}, "Pages 414-419")
idea("hard", MC, "In a recession, why is **construction** often one of the first industries to suffer?", "People and governments put off large projects",
     "Buildings are costly, and buyers often need **loans**.",
     {"Houses are bought every day like bread": "is false", "Construction uses no labour": "is false", "Buildings become free in a recession": "is false"}, "Page 414")
idea("hard", MC, "A country bans imported shoes to help local makers, but the quality of local shoes **does not improve**. What is the likely reason?", "Local makers face too little competition",
     "Protection should be **limited in time** and tied to better performance.",
     {"Local makers face too much competition": "is the opposite", "Imported shoes are now cheaper": "is wrong because they are banned", "Buyers have more shoes to choose from": "is wrong because they have fewer"}, "Pages 418-420")
idea("hard", SI, "As countries become richer, the share of workers in **services** usually", "rises, as machines replace labour on farms and in factories",
     "Richer people also spend **more** on health, education and leisure.",
     {"falls to zero, as everyone returns to farming": "is false", "stays equal to that of agriculture at all times": "is false", "falls, as rich people do not use services": "is false"}, "Page 421")
idea("hard", SI, "Nigerian programmers work from Lagos for **firms in Canada**. How do their earnings appear in Nigeria's accounts?", "As an invisible export",
     "A **service** is sold to people in another country.",
     {"As a visible export": "is wrong because no goods are shipped", "As an invisible import": "is wrong because Nigeria is the seller", "As a visible import": "is wrong on both counts"}, "Pages 422 and 435")
idea("hard", SI, "Why can a country not develop its **factories** well if its banks, transport and power supply are weak?", "Industries depend on services to work well",
     "Loans, delivery of materials and **steady power** all affect the cost of production.",
     {"Services use up all the raw materials": "is false", "Factories do not need any services": "is the opposite of the truth", "Services are always run by factories": "is false"}, "Page 423")

paper.write(sys.argv[1])
