r"""SS3 Economic integration and world organisations questions (Essential Economics, Chapters 44 and 48, pages 442-444 and 464-471).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss3-economic-integration-and-world-organisations.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("International Economic Organisations")
calc, idea = paper.calc, paper.idea

IN, EC, IM, OT = "Economic integration", "ECOWAS", "The IMF and the World Bank", "OPEC and other organisations"

# ======================= EASY =======================
idea("easy", EC, "In which year was **ECOWAS** founded?", "1975",
     "The treaty was signed in **Lagos** on 28 May.",
     {"1960": "is when Nigeria became independent", "1945": "is when the United Nations was founded", "1999": "is when civilian rule returned to Nigeria"}, "Page 464")
idea("easy", EC, "The headquarters of ECOWAS is in", "Abuja",
     "The **ECOWAS Commission** works from there.",
     {"Accra": "is the capital of Ghana", "Dakar": "is the capital of Senegal", "Lomé": "is where the ECOWAS fund began, not the headquarters"}, "Pages 464-465")
idea("easy", IM, "Which organisation gives **short-term loans** to countries with balance of payments problems?", "IMF",
     "The letters stand for International **Monetary Fund**.",
     {"UNESCO": "deals with education, science and culture", "FAO": "deals with food and farming", "WHO": "deals with health"}, "Page 468")
idea("easy", IM, "Another name for the International Bank for **Reconstruction and Development** (IBRD) is the", "World Bank",
     "It gives **long-term** loans for development.",
     {"Central Bank of Nigeria": "is Nigeria's own central bank", "African Development Bank": "serves African countries", "Bank of England": "is Britain's central bank"}, "Page 468")
idea("easy", OT, "Where is the headquarters of the **African Development Bank**?", "Abidjan",
     "Abidjan is in **Côte d'Ivoire**.",
     {"Nairobi": "is the capital of Kenya", "Cairo": "is the capital of Egypt", "Tunis": "was only a temporary base of the bank"}, "Page 469")
idea("easy", OT, "Which organisation makes the **rules of world trade**?", "WTO",
     "The **World Trade Organization** began work in 1995.",
     {"WHO": "deals with health", "ILO": "deals with labour", "UNICEF": "deals with children"}, "WAEC syllabus")
idea("easy", IN, "The coming together of countries to **remove barriers to trade** among them is called", "economic integration",
     "ECOWAS and the **European Union** are examples.",
     {"economic recession": "is a fall in output", "nationalisation": "is a government take-over of firms", "trade protection": "is the use of barriers"}, "Page 442")
idea("easy", EC, "Which of these countries is a member of **ECOWAS**?", "Ghana",
     "It is a neighbour in **West Africa**.",
     {"Kenya": "is in East Africa", "Egypt": "is in North Africa", "Angola": "is in southern Africa"}, "Page 464")

# ======================= MEDIUM =======================
idea("medium", IN, "In a **free trade area**, members remove tariffs among themselves and", "keep their own tariffs on outsiders",
     "This is the **loosest** of the common forms of integration.",
     {"charge the same tariff on outsiders": "describes a customs union", "use one currency": "describes a monetary union", "share one parliament": "goes far beyond a free trade area"}, "Page 442")
idea("medium", IN, "Which form of integration has free trade among members **and a common external tariff**, but no free movement of labour?", "Customs union",
     "A **common market** adds free movement of labour and capital.",
     {"Free trade area": "has no common external tariff", "Common market": "allows free movement of labour", "Economic union": "also joins economic policies"}, "Page 443")
idea("medium", IN, "How can economic integration **lower the cost** of making goods?", "A larger market allows large-scale production",
     "Firms gain **economies of scale**.",
     {"Every firm must produce for one town only": "is the opposite", "Workers may no longer move between jobs": "is false", "Governments pay all the costs of firms": "is false"}, "Page 444")
idea("medium", EC, "Under ECOWAS rules, a citizen of a member state may enter another member state **without a visa** for up to", "90 days",
     "The rule is part of the protocol on **free movement of persons**.",
     {"9 days": "is too short", "24 hours": "is too short", "10 years": "is too long"}, "Page 465")
idea("medium", EC, "Which is a problem that **slows down** trade within ECOWAS?", "Many different currencies",
     "A trader must **change money** at several borders.",
     {"One common language": "is false, since English, French and Portuguese are used", "Excellent railways between all the capitals": "is false", "Too many different exports": "is wrong because many members produce similar goods"}, "Page 467")
idea("medium", EC, "Which three countries **left ECOWAS** in January 2025?", "Mali, Niger and Burkina Faso",
     "They formed their own **Alliance of Sahel States**.",
     {"Ghana, Togo and Benin": "are still members", "Senegal, Gambia and Guinea-Bissau": "are still members", "Liberia, Sierra Leone and Cape Verde": "are still members"}, "Pages 464-467, updated")
idea("medium", IM, "How does the **World Bank** differ from the IMF?", "It gives long-term loans for development projects",
     "The IMF helps with **short-term** balance of payments problems.",
     {"It accepts savings from individuals": "is false", "It lends only to private banks": "is false", "It prints money for poor countries": "is false"}, "Page 468")
idea("medium", IM, "The IMF and the World Bank were planned at a conference in 1944 at", "Bretton Woods",
     "It is in the **United States**.",
     {"Geneva": "is the seat of several UN bodies", "Addis Ababa": "is the seat of the African Union", "Rome": "is where the treaty of the European Economic Community was signed"}, "Page 468")
idea("medium", OT, "What is the main aim of **UNCTAD**?", "To help developing countries to gain from trade",
     "It is the United Nations Conference on **Trade and Development**.",
     {"To fix the price of crude oil": "is linked with OPEC", "To insure bank deposits": "is the work of bodies such as the NDIC", "To train soldiers for peace-keeping": "is not its work"}, "Page 470")
idea("medium", OT, "The Economic Commission for Africa has its headquarters in", "Addis Ababa",
     "Addis Ababa is the capital of **Ethiopia**.",
     {"Pretoria": "is in South Africa", "Freetown": "was the base of the West African Clearing House", "Niamey": "is the base of the Niger Basin Authority"}, "Page 469")
idea("medium", OT, "How does the African Development Bank help its **member countries**?", "It lends money for roads, power and farming",
     "Interest is **low** for its poorest members.",
     {"It pays the salaries of their soldiers": "is false", "It controls their elections": "is false", "It sells their crude oil": "is false"}, "Page 469")

# ======================= HARD =======================
idea("hard", IN, "Nigeria joins a customs union. It stops buying cheap sugar from Brazil and buys **dearer** sugar from a member country, which pays no tariff. This is called", "trade diversion",
     "Trade has moved from a **low-cost** producer to a high-cost one.",
     {"trade creation": "happens when dear home production is replaced by cheaper goods from a member", "trade retaliation": "is answering a tariff with a tariff", "trade promotion": "is encouraging exports"}, "Page 443")
idea("hard", IM, "Why do some people **criticise** the conditions tied to IMF loans?", "Cuts in subsidies and spending may hurt the poor",
     "Supporters reply that such reforms help to put the economy **right**.",
     {"Borrowers are told to raise spending without limit": "is the opposite", "Loans never have to be repaid": "is false", "Borrowers must give up their independence and flag": "is false"}, "Page 468")
idea("hard", EC, "ECOWAS plans a **single currency**, the eco. Which is a likely cost to a member state?", "It gives up control of its own monetary policy",
     "It could not set its **own** interest rate or devalue alone.",
     {"Its traders pay more to change money": "is wrong because no change of money would be needed", "Its goods can no longer be sold to other members": "is the opposite", "It must close all its commercial banks": "is false"}, "Pages 465-467")
idea("hard", IN, "Why may a **small, poor** member fear economic integration?", "Its new industries may be beaten by those of richer members",
     "Investment may also move to the **larger** centres.",
     {"Its people may buy cheaper goods": "is a benefit", "Its exporters may reach a larger market": "is a benefit", "Its workers may find jobs in other member states": "is a benefit"}, "Page 444")
calc("hard", IN, "Tomato paste costs **₦900** a tin to make at home, **₦700** in a member state and **₦600** in a non-member state. The union charges a **25%** tariff on non-members and none on members. What is the **lowest price** that buyers at home can pay?", "₦700",
     "From the non-member, the price is 600 × 1.25 = ₦750. From the member, it is **₦700**.",
     {"₦600": (600, "ignores the tariff"), "₦750": (750, "is the price from the non-member state"), "₦900": (900, "is the price of the home product")}, min(900, 700, 600 * F(125, 100)))
idea("hard", IM, "A country needs money to build a **dam** that will take eight years. Another needs dollars this year because its **exports have suddenly fallen**. To which bodies should they apply?", "The first to the World Bank, and the second to the IMF",
     "Each body has its own **purpose**.",
     {"The first to the IMF, and the second to the World Bank": "reverses the two", "Both to the World Trade Organization": "is wrong because the WTO does not lend", "Both to OPEC": "is wrong because OPEC deals with oil"}, "Page 468")
idea("hard", OT, "Under WTO rules, a member that lowers its tariff for one member must normally lower it **for all members**. What is this rule called?", "Most-favoured-nation treatment",
     "**Free trade areas** and customs unions are allowed as exceptions.",
     {"Import substitution": "is making at home what was imported", "Exchange control": "is the rationing of foreign currency", "Dumping": "is selling abroad below cost or below the home price"}, "WAEC syllabus")

paper.write(sys.argv[1])
