r"""SS3 Economic reforms, privatisation and nationalisation questions (Essential Economics, Chapter 52, pages 491-503).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss3-economic-reforms-and-privatisation.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Economic Growth and Development")
calc, idea = paper.calc, paper.idea

RE, PR = "Economic reforms in Nigeria", "Business Organisations / Privatisation, commercialisation and nationalisation"

# ======================= EASY =======================
idea("easy", PR, "The sale of a **government-owned** company to private owners is called", "privatisation",
     "Shares pass from the **public** sector to the private sector.",
     {"nationalisation": "is the opposite", "indigenisation": "moves ownership from foreigners to citizens", "integration": "is the joining of markets or firms"}, "Page 496")
idea("easy", PR, "When the government **takes over** a private company, this is called", "nationalisation",
     "The firm then belongs to the **state**.",
     {"privatisation": "is the opposite", "deregulation": "is the removal of controls", "liquidation": "is the closing of a company"}, "Page 494")
idea("easy", PR, "Running a government-owned company **like a business**, without selling it, is", "commercialisation",
     "It is expected to cover its costs and make a **profit**.",
     {"privatisation": "involves a sale", "nationalisation": "is a take-over by the state", "subsidisation": "is giving financial support"}, "Page 496")
idea("easy", RE, "The removal of **government controls** on an industry is called", "deregulation",
     "New firms can then **enter** and compete.",
     {"nationalisation": "increases government control", "rationing": "is a form of control", "taxation": "raises revenue"}, "Page 497")
idea("easy", RE, "Which agency fights **financial crimes** such as advance fee fraud in Nigeria?", "EFCC",
     "It is the **Economic and Financial Crimes** Commission.",
     {"NAFDAC": "controls food and drugs", "SON": "sets standards for products", "NPC": "deals with population"}, "Page 498")
idea("easy", RE, "Which agency controls the quality of **food, drugs and bottled water** in Nigeria?", "NAFDAC",
     "Look for its **registration number** on the packet.",
     {"EFCC": "fights financial crimes", "CBN": "is the central bank", "ICPC": "fights corruption"}, "Page 501")
idea("easy", RE, "Which body sets **standards for products** such as cables and cement in Nigeria?", "SON",
     "It is the **Standards Organisation** of Nigeria.",
     {"INEC": "conducts elections", "NDIC": "insures bank deposits", "SEC": "regulates the capital market"}, "Page 501")
idea("easy", RE, "In which year did Nigeria begin its **Structural Adjustment Programme** (SAP)?", "1986",
     "It followed a sharp fall in **oil income**.",
     {"1960": "is the year of independence", "1973": "is when the naira was introduced", "2004": "is when NEEDS began"}, "Pages 455 and 491")

# ======================= MEDIUM =======================
idea("medium", RE, "Which was a main part of Nigeria's **Structural Adjustment Programme**?", "Letting the market set the value of the naira",
     "The programme also removed **import licences** and cut subsidies.",
     {"Taking over all private banks": "is the opposite of its aims", "Banning all exports": "is the opposite of its aims", "Raising subsidies on fuel": "is the opposite of its aims"}, "Page 455")
idea("medium", RE, "In 2004, the Central Bank told banks to raise their **capital base** to ₦25 billion by the end of 2005. What was the main aim?", "To make the banks stronger",
     "Many banks **merged**, and 25 remained at the start of 2006.",
     {"To close every bank in the country": "is false", "To move the banks to other countries": "is false", "To lower the value of deposits": "is false"}, "Pages 491-492")
idea("medium", PR, "Which is a likely **disadvantage** of indigenisation?", "Foreign investors may stay away",
     "They fear that they will have to **give up** control of their firms.",
     {"Citizens own a larger share of businesses": "is an advantage", "More profit stays inside the country": "is an advantage", "Citizens gain experience in management": "is an advantage"}, "Page 494")
idea("medium", PR, "Which is an argument **for** privatisation?", "Private owners have a strong reason to cut waste",
     "Their **own money** is at risk.",
     {"Workers can never lose their jobs": "is false, since some may be laid off", "Prices are always lower than before": "is not certain", "The government keeps full control": "is false"}, "Pages 496-497")
idea("medium", PR, "Which is an argument **against** privatisation?", "Some workers may be laid off",
     "**Prices** may also rise if the new owner has no rivals.",
     {"The government receives money from the sale": "is an advantage", "The firm no longer needs public subsidies": "is an advantage", "New owners may bring better technology": "is an advantage"}, "Page 497")
idea("medium", PR, "Why might a government **nationalise** a company that makes weapons?", "For national security",
     "Such an industry is called **strategic**.",
     {"To make foreign owners richer": "is not a reason", "To increase competition": "is wrong because the state becomes the only owner", "To reduce the government's costs": "is wrong because the state must now pay them"}, "Page 494")
idea("medium", RE, "What was the main effect of **opening the telephone market** to private firms in Nigeria in 2001?", "Many more people could own a phone",
     "**Competition** among GSM firms later brought prices down.",
     {"Only the government could sell phone lines": "was the position before", "The number of phone lines fell": "is the opposite", "Phone calls became free for all": "is false"}, "Pages 497-498")
idea("medium", RE, "What is the main duty of the **ICPC**?", "To fight corruption in public offices",
     "It was set up in **2000**.",
     {"To print the country's currency": "is the work of the Central Bank", "To approve new drugs": "is the work of NAFDAC", "To insure deposits in banks": "is the work of the NDIC"}, "Pages 499-500")
idea("medium", RE, "Why does an economy need **EFCC** and similar agencies?", "Fraud drives investors away",
     "Trust lowers the **risk** of doing business.",
     {"Fraud raises national output": "is false", "Fraud creates useful skills": "is false", "Fraud makes prices stable": "is false"}, "Pages 498-499")
idea("medium", PR, "Which is a likely effect when the state sells a loss-making firm that it has **subsidised** every year?", "Public money is freed for other uses",
     "It can go to **health and education**, for example.",
     {"The government's yearly costs rise": "is the opposite", "The firm must be run by civil servants": "is false", "The firm no longer needs customers": "is false"}, "Pages 496-497")
idea("medium", RE, "Removing a **fuel subsidy** will at first", "raise the price of fuel and save public money",
     "**Transport fares** and other prices usually rise too.",
     {"lower the price of fuel and save public money": "is wrong because buyers lose the support", "raise the price of fuel and cost the state more": "is wrong because the state stops paying", "leave the price of fuel and spending the same": "is wrong on both counts"}, "Pages 455 and 497")

# ======================= HARD =======================
idea("hard", PR, "A state-owned water company is sold and becomes a **private monopoly**. What should the government do to protect users?", "Set up a body to watch its prices and service",
     "Privatisation without **competition or regulation** may only replace one monopoly with another.",
     {"Give it power to fix any price": "leaves users without protection", "Stop other firms from entering for ever": "keeps the monopoly", "Return its profits to it as a subsidy": "does not help users"}, "Pages 495-498")
calc("hard", PR, "A state firm loses **₦4 billion** a year. It is sold for **₦30 billion**, and then pays company tax of **₦1.5 billion** a year. How much better off is the government after **six years**?", "₦63 billion",
     "30 + 6 × 4 + 6 × 1.5 = 30 + 24 + 9 = **₦63 billion**.",
     {"₦39 billion": (39, "leaves out the losses that no longer have to be paid"), "₦54 billion": (54, "leaves out the company tax"), "₦33 billion": (33, "leaves out the price of the sale")}, 30 + 6 * 4 + 6 * F(3, 2))
idea("hard", RE, "Under SAP, the naira was allowed to fall in value. Which group most probably **gained** from this?", "Cocoa farmers who sold to exporters",
     "Each dollar of exports brought in more **naira**.",
     {"Factories that used imported materials": "faced higher costs", "Families who bought imported food": "faced higher prices", "Students who paid fees abroad": "needed more naira for the same fees"}, "Pages 452-455")
idea("hard", RE, "**89 banks** became 25 after the reform of 2004-2005. Which is a possible **disadvantage** of having fewer, larger banks?", "Less competition for customers",
     "The failure of one very **large** bank would also do more harm.",
     {"Less money to lend to large projects": "is wrong because larger banks can make larger loans", "Fewer economies of scale": "is wrong because larger banks gain more of them", "Less trust among savers": "is wrong because more capital raises trust"}, "Page 492")
idea("hard", PR, "Shares in a privatised firm are sold with a limit on how many **one person** may buy. What is the aim?", "To spread ownership among many people",
     "Otherwise, a few **rich** buyers could take control.",
     {"To make sure that the shares are not sold": "is false", "To keep the firm in the hands of the state": "is wrong because it is being sold", "To raise the price for small buyers": "is false"}, "Page 497")
idea("hard", RE, "A market is **fully deregulated**, and fake medicines soon appear. What does this show?", "Some rules are needed to protect the public",
     "Buyers often **cannot judge** the quality of a medicine themselves.",
     {"All markets should be run by the state": "goes too far", "Competition always improves every product": "is contradicted by the facts", "Medicines should not be sold at all": "goes too far"}, "Pages 498 and 501")
idea("hard", PR, "A government keeps **all the shares** of its railway but tells the managers to charge fares that cover costs and to expect no more subsidies. This is", "commercialisation without privatisation",
     "**Ownership** has not changed.",
     {"privatisation without commercialisation": "would need a change of owner", "full privatisation": "would mean that the shares are sold", "nationalisation": "is wrong because the state already owns it"}, "Page 496")

paper.write(sys.argv[1])
