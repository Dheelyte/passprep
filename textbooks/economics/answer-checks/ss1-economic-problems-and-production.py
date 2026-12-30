r"""SS1 Basic economic problems and types of production questions (Essential Economics, Chapter 4, pages 59-61, and Chapter 6, pages 77-79).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss1-economic-problems-and-production.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Basic Economic Concepts")
calc, idea = paper.calc, paper.idea

BP, TP = "Basic economic problems of society", "Production / Meaning and types of production"

# ======================= EASY =======================
idea("easy", TP, "In economics, **production** means the", "creation of goods and services to satisfy wants",
     "It includes services, such as teaching and transport, as well as **goods**.",
     {"making of goods in factories only": "leaves out farming, mining and services", "buying of goods for use at home": "is consumption", "sharing of income among workers": "is part of distribution"}, "Page 59")
idea("easy", TP, "Which of these is a **primary** occupation?", "Fishing",
     "**Primary** production takes raw materials directly from nature.",
     {"Tailoring": "is secondary production, because cloth is turned into clothes", "Banking": "is a service, so it is tertiary", "Teaching": "is a service, so it is tertiary"}, "Page 60")
idea("easy", TP, "Turning **raw materials into finished goods** is called", "secondary production",
     "**Manufacturing and construction** are the main examples.",
     {"primary production": "is the extraction of raw materials", "tertiary production": "is the provision of services", "direct production": "is production for one's own family"}, "Page 60")
idea("easy", TP, "Which worker is engaged in **tertiary** production?", "A lawyer",
     "**Tertiary** production provides services, both commercial and professional.",
     {"A miner": "takes minerals from the ground, which is primary production", "A baker": "turns flour into bread, which is secondary production", "A cocoa farmer": "is a primary producer"}, "Page 60")
idea("easy", BP, "Which of these is a **basic economic problem** of every society?", "What to produce",
     "The basic problems are **what, how and for whom** to produce, and how to use resources efficiently.",
     {"Who should be president": "is a political question", "When to hold elections": "is a political question", "Which language to teach in": "is a question of education policy"}, "Page 77")
idea("easy", BP, "Choosing between using **many workers** and using **many machines** answers the question", "how to produce",
     "It is a choice of the **technique** of production.",
     {"what to produce": "is about which goods to make", "for whom to produce": "is about who gets the goods", "where to sell": "is about marketing"}, "Page 78")
idea("easy", BP, "Basic economic problems arise because", "resources are scarce",
     "Limited resources cannot satisfy **unlimited wants**, so every society must decide how to use them.",
     {"people have few wants": "is false, since wants are unlimited", "governments are too strict": "is wrong because the problems exist under every government", "goods are badly made": "is about quality, not the basic problem"}, "Page 77")
idea("easy", TP, "Which of these is a **producer (capital) good**?", "A sewing machine used by a tailor",
     "A **capital good** is used to make other goods.",
     {"A loaf of bread bought by a family": "is a consumer good that is used up at once", "A shirt worn by a student": "is a durable consumer good", "A bottle of water drunk by a player": "is a consumer good"}, "Pages 59-60")

# ======================= MEDIUM =======================
idea("medium", BP, "A country must decide whether its goods should go mainly to those **able to pay** or be shared **according to need**. Which problem is this?", "For whom to produce",
     "It is about how the output is **distributed** among the people.",
     {"What to produce": "is about the kinds and quantities of goods", "How to produce": "is about the method of production", "Where to produce": "is about the location of firms"}, "Pages 78-79")
idea("medium", BP, "Which method is **labour-intensive**?", "Fifty people harvesting rice with sickles",
     "A **labour-intensive** technique uses more labour and less capital.",
     {"One driver harvesting rice with a combine harvester": "is capital-intensive", "Robots welding car bodies in a factory": "is capital-intensive", "A computer sorting letters in a post office": "is capital-intensive"}, "Page 78")
idea("medium", BP, "Why do many developing countries choose **labour-intensive** methods?", "Labour is plentiful and cheap there",
     "Producers tend to use more of the factor that is **relatively cheap**.",
     {"Labour is scarce and costly there": "would lead them to use more machines", "Machines cannot be used in warm climates": "is false", "They want to reduce the number of jobs": "is wrong because these methods create more jobs"}, "Page 78")
idea("medium", BP, "**Efficient** use of resources means", "getting the most output from the resources available",
     "No resource is **wasted** or left idle when it could be useful.",
     {"using up all the resources as fast as possible": "is waste, not efficiency", "producing only the goods that rich people want": "is a choice of what and for whom to produce", "employing more workers than a job needs": "wastes labour"}, "Page 79")
idea("medium", TP, "A family grows cassava **only for its own meals**. This is", "direct production",
     "In **direct production**, goods are made for the producer's own use and not for sale.",
     {"indirect production": "is production for sale or exchange", "secondary production": "is the processing of raw materials", "tertiary production": "is the provision of services"}, "Page 60")
idea("medium", TP, "When is production said to be **complete**?", "When the goods reach the final consumer",
     "This is why transport and trade are also part of **production**.",
     {"When the raw materials are bought": "is only the beginning of the process", "When the goods leave the factory": "leaves out transport and trade", "When the goods reach the wholesaler": "leaves out the retailer and the consumer"}, "Page 59")
idea("medium", TP, "Which list shows **primary, secondary and tertiary** production, in that order?", "Cotton farming, weaving, selling cloth",
     "Farming gives the raw material, weaving **processes** it, and selling is a **service**.",
     {"Weaving, cotton farming, selling cloth": "puts secondary before primary", "Selling cloth, weaving, cotton farming": "runs from tertiary to primary", "Cotton farming, selling cloth, weaving": "puts tertiary before secondary"}, "Page 60")
idea("medium", TP, "Why does **primary** production lead in many developing countries?", "Capital and technology are lacking",
     "Factories and modern services need money, skills and **infrastructure**, which are in short supply.",
     {"Factories and services are banned there": "is false", "The people there do not want finished goods": "is false, since they import many finished goods", "Farming always pays more than industry": "is false, since farm incomes are often low"}, "Page 60")
idea("medium", TP, "A television set is a **durable** good because it", "can be used again and again for years",
     "**Durable** goods last a long time. Non-durable goods, such as bread, are used up at once.",
     {"costs more than most other goods": "is about price, not how long it lasts", "is made of metal, glass and plastic": "is about materials, not use", "is used up as soon as it is bought": "describes a non-durable good"}, "Page 59")
calc("medium", TP, "In a town, 1,200 people farm or fish, 500 work in factories and on building sites, and 800 work in shops, banks and schools. What percentage of these workers are in the **tertiary** sector?", "32%",
     "Total = 1,200 + 500 + 800 = 2,500. Shops, banks and schools are tertiary: $\\dfrac{800}{2500} \\times 100 =$ **32%**.",
     {"48%": (F(1200, 2500) * 100, "is the share of primary workers"), "20%": (F(500, 2500) * 100, "is the share of secondary workers"), "52%": (F(1300, 2500) * 100, "adds secondary and tertiary workers together")}, F(800, 1200 + 500 + 800) * 100)
idea("medium", BP, "In deciding **what to produce**, a private firm looks mainly at", "the demand for the good and the profit expected",
     "No firm will keep making goods that people **do not buy**.",
     {"the number of schools and hospitals in the country": "is a concern of government", "the religion and politics of its own workers": "does not decide which goods will sell", "the age of its founder and directors": "does not decide which goods will sell"}, "Pages 77-78")

# ======================= HARD =======================
idea("hard", TP, "A **petrol station attendant**, an **oil rig worker** and an **oil refinery worker** are engaged respectively in", "tertiary, primary and secondary production",
     "Selling petrol is a **service**, drilling is **extraction**, and refining is **processing**.",
     {"primary, secondary and tertiary production": "wrongly calls selling petrol an extractive job", "secondary, primary and tertiary production": "swaps the attendant and the refinery worker", "tertiary, secondary and primary production": "swaps the rig worker and the refinery worker"}, "Page 60")
idea("hard", TP, "The **same** car can be a consumer good for one person and a capital good for another. What decides which it is?", "The use to which it is put",
     "A family car gives direct satisfaction. A **taxi** is used to produce a service.",
     {"The price paid for it": "is wrong because a cheap or dear car can be either", "The country where it was made": "has nothing to do with how it is used", "The number of years it lasts": "decides whether it is durable, not whether it is a capital good"}, "Pages 59-60")
idea("hard", BP, "A country has unemployed workers and idle farmland while people go hungry. Which basic problem has it **failed** to solve?", "Efficient use of resources",
     "Idle land and labour could be used to grow **more food**.",
     {"Shortage of money in circulation": "is not one of the basic economic problems", "Choice of a currency": "is not one of the basic economic problems", "Growth of wants": "cannot be stopped, and is not the reason why land lies idle"}, "Page 79")
calc("hard", BP, "A firm can make 100 bags with **Method A** (10 workers and 2 machines) or **Method B** (4 workers and 5 machines). A worker costs ₦3,000 and a machine ₦5,000. What does the **cheaper** method cost?", "₦37,000",
     "Method A costs 10 × ₦3,000 + 2 × ₦5,000 = ₦40,000. Method B costs 4 × ₦3,000 + 5 × ₦5,000 = **₦37,000**.",
     {"₦40,000": (10 * 3000 + 2 * 5000, "is the cost of Method A, which is dearer"), "₦12,000": (4 * 3000, "leaves out the machines in Method B"), "₦25,000": (5 * 5000, "leaves out the workers in Method B")}, min(10 * 3000 + 2 * 5000, 4 * 3000 + 5 * 5000))
idea("hard", BP, "If wages **rise sharply** while machines become cheaper, a firm that wants to keep its costs low will most likely", "use more machines and fewer workers",
     "Firms move towards the factor that has become **relatively cheaper**.",
     {"use more workers and fewer machines": "would raise its costs", "stop producing goods altogether": "is unlikely, since a cheaper method is available", "keep the same mix of workers and machines": "ignores the change in relative costs"}, "Page 78")
idea("hard", TP, "Why is **transporting** yams from Benue to Lagos counted as production?", "It adds to their usefulness by changing their place",
     "Production is the creation of **utility**. Transport creates utility of place.",
     {"It changes the yams into a different product": "is wrong because they are still yams", "It takes the yams directly from nature": "describes the farmer's work", "It uses up the yams to satisfy hunger": "is consumption"}, "Page 59")
idea("hard", BP, "Every society, rich or poor, **capitalist or socialist**, faces the basic economic problems. How do societies differ?", "In the way they solve them",
     "Some rely on prices and markets, others on **central planning**, and many on a mixture.",
     {"In whether they have scarce resources": "is wrong because resources are scarce everywhere", "In whether they need goods at all": "is wrong because every society needs goods", "In whether they have to choose": "is wrong because scarcity forces every society to choose"}, "Pages 78-79")

paper.write(sys.argv[1])
