r"""SS2 Economic systems questions (Essential Economics, Chapter 25, pages 254-260).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss2-economic-systems.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Economic Systems")
calc, idea = paper.calc, paper.idea

CA, SO, MX = "Capitalism", "Socialism", "Mixed economy"

# ======================= EASY =======================
idea("easy", CA, "In which economic system are the means of production owned mainly by **private individuals**?", "Capitalism",
     "It is also called the **free market** or free enterprise economy.",
     {"Socialism": "is based on state ownership", "Communism": "is based on common ownership", "A command economy": "is run by the government"}, "Page 254")
idea("easy", SO, "In a **socialist** economy, most of the means of production are owned by", "the state",
     "The state owns them on behalf of **all the people**.",
     {"private companies": "own them under capitalism", "foreign investors": "do not own them under socialism", "village chiefs": "do not own them under socialism"}, "Page 256")
idea("easy", MX, "An economy in which **both** the government and private individuals own businesses is", "a mixed economy",
     "It joins features of capitalism and **socialism**.",
     {"a barter economy": "is one in which goods are exchanged for goods", "a subsistence economy": "is one in which people produce mainly for themselves", "a closed economy": "is one that does not trade with other countries"}, "Page 258")
idea("easy", MX, "Which economic system does **Nigeria** practise?", "Mixed economy",
     "There are private firms such as banks, and **government** bodies such as the Nigerian Ports Authority.",
     {"Pure capitalism": "would leave no business to the government", "Pure socialism": "would leave no business to private people", "Feudalism": "was a system based on land held from lords"}, "Page 258")
idea("easy", CA, "What is the main **motive** of producers in a capitalist economy?", "Profit",
     "The hope of **profit** encourages people to take risks.",
     {"Charity": "is not the main motive", "Tax": "is a payment to the government", "Social welfare": "is the main aim of socialism"}, "Page 255")
idea("easy", CA, "In a capitalist economy, what to produce is decided mainly by", "the price system",
     "Prices show producers **what consumers want**.",
     {"a planning committee": "decides it in a planned economy", "the army": "does not decide it", "traditional rulers": "do not decide it"}, "Page 255")
idea("easy", SO, "Another name for a **centrally planned** economy is a", "command economy",
     "The government **directs** what is to be produced.",
     {"free market economy": "is directed by demand and supply", "mixed economy": "joins private and state ownership", "money economy": "is any economy that uses money"}, "Pages 256 and 258")
idea("easy", SO, "Which of these is an **advantage** claimed for socialism?", "Income is shared more equally",
     "The aim is the **welfare** of all citizens.",
     {"Businesses compete strongly for customers": "is a feature of capitalism", "Individuals can become very rich": "is a feature of capitalism", "Consumers have very many brands to choose from": "is a feature of capitalism"}, "Page 257")

# ======================= MEDIUM =======================
idea("medium", CA, "Which is a **disadvantage** of capitalism?", "A wide gap between rich and poor",
     "Those who own **capital** can grow richer while others stay poor.",
     {"A lack of any competition between firms": "is false, since competition is one of its features", "Very little reward for hard work": "is false, since profit rewards effort", "No choice of goods for consumers": "is false, since there is a wide choice"}, "Page 256")
idea("medium", SO, "Why may workers in a purely socialist economy have **little incentive** to work harder?", "Reward is not closely linked to effort",
     "Extra **effort or new ideas** may bring little extra income.",
     {"They own all the profits themselves": "would encourage them to work harder", "They compete for higher wages": "is a feature of capitalism", "They can easily be dismissed": "is false, since jobs are usually guaranteed"}, "Page 257")
idea("medium", CA, "What does **consumer sovereignty** mean?", "Consumers' spending decides what is produced",
     "Firms that ignore what buyers want will **lose money**.",
     {"Consumers own the factories": "is not what the term means", "The king decides what consumers buy": "misreads the word \"sovereignty\"", "Consumers pay no taxes": "is false"}, "Page 255")
idea("medium", MX, "Why does the government in a mixed economy provide **defence and street lights**?", "Private firms cannot easily make people pay for them",
     "Everybody **benefits**, whether they pay or not. Such goods are called public goods.",
     {"They bring in very large profits": "would attract private firms", "Nobody in the country needs them": "is false", "Private firms are banned in a mixed economy": "is false"}, "Page 258")
idea("medium", SO, "How is the question **\"for whom to produce\"** answered in a socialist economy?", "The state shares goods according to need",
     "In a market economy, goods go to those who are able to **pay** for them.",
     {"Goods go to those who pay the most": "is the answer under capitalism", "Goods are sold only to foreigners": "is false", "Goods are shared by drawing lots": "is false"}, "Page 256")
idea("medium", CA, "Which of these is the role of government in a **pure capitalist** economy?", "Keeping law and order, with little control of business",
     "Economic decisions are left to **buyers and sellers**.",
     {"Owning all the farms, factories and shops": "is its role under socialism", "Fixing the prices of all goods": "is its role in a planned economy", "Giving each family the same income": "is an aim of socialism"}, "Pages 254-255")
idea("medium", MX, "Which is an **advantage** of a mixed economy?", "Private initiative with protection for the poor",
     "People are free to do business, while the state provides **basic services**.",
     {"The total absence of taxes": "is false, since the state needs taxes", "The total absence of private property": "is a feature of pure socialism", "The total absence of government": "is false, since the state plays a part"}, "Pages 258-259")
idea("medium", MX, "Which is often a **weakness** of state-owned firms in a mixed economy?", "Waste and corruption",
     "Losses are covered with **public money**, so there is less pressure to be efficient.",
     {"Too much concern for making a profit": "is more common in private firms", "A lack of any workers": "is false, since many are overstaffed", "Too many private owners": "is false, since the state owns them"}, "Page 259")
idea("medium", CA, "How does **competition** between firms usually help consumers?", "Better goods at lower prices",
     "A firm that is dearer or of poorer quality **loses customers**.",
     {"Fewer goods at higher prices": "is more likely under a monopoly", "One brand for everyone": "is the result of a lack of competition", "Goods without any price": "is false"}, "Page 255")
idea("medium", SO, "In which system is a **shortage** most likely to last long because prices are not free to rise?", "A planned economy with fixed prices",
     "In a free market, a rise in price would cut demand and **encourage supply**.",
     {"A free market with many sellers": "lets prices rise, which ends the shortage", "A mixed economy with free prices": "lets prices rise, which ends the shortage", "A market with perfect competition": "lets prices rise, which ends the shortage"}, "Pages 255-257")
idea("medium", SO, "What happens to **private monopoly** when the state owns all industries?", "It disappears, but the state itself becomes a monopoly",
     "Consumers still have only **one supplier**.",
     {"It grows, because private firms are encouraged": "is false, since there are no private firms", "It stays the same, because nothing changes": "is wrong because ownership changes", "It moves to foreign companies": "is false"}, "Pages 257-258")

# ======================= HARD =======================
idea("hard", MX, "A country sells its state airline and telephone company to private investors. In which direction is its economic system **moving**?", "Towards capitalism",
     "**Private** ownership is increasing. This is called privatisation.",
     {"Towards socialism": "would need more state ownership", "Towards central planning": "would need more state control", "Towards barter": "has nothing to do with ownership"}, "Pages 254-259")
idea("hard", MX, "Why does **no country** have a purely capitalist or purely socialist economy?", "Every country has some private and some state activity",
     "Even the United States has public schools, and even China has **private firms**.",
     {"The United Nations forbids both systems": "is false", "Both systems need gold, which is scarce": "is false", "Every country has exactly equal private and state sectors": "is false, since the mix differs from country to country"}, "Page 259")
idea("hard", CA, "In a free market, the price of **rice rises** because more people want it. How does the price system then answer the question \"what to produce\"?", "Farmers move land and labour into rice",
     "Higher prices promise more **profit**, so resources move into rice.",
     {"The government orders farmers to grow yams": "is how a planned economy might act", "Farmers grow less rice because it is dear": "is the opposite of what a higher price encourages", "Nothing changes until the next election": "is false, since markets respond without elections"}, "Page 255")
idea("hard", CA, "A chemical factory in a free market pollutes a river and **pays nothing** for the damage. This shows that the price system may", "ignore costs that fall on other people",
     "Economists call such a cost an **external cost**, and governments may tax or regulate it.",
     {"always give the best result for society": "is wrong because the villagers are harmed", "make pollution too expensive for the factory": "is wrong because the factory pays nothing", "force the villagers to own the factory": "is false"}, "Page 256")
idea("hard", SO, "Which problem does a **central planning board** face that a free market solves without any plan?", "Finding out what millions of people want",
     "In a market, **prices** carry this information.",
     {"Printing notes for people to spend": "is done by a central bank in both systems", "Defending the country's borders": "is done by the state in both systems", "Collecting taxes from workers": "is done by the state in both systems"}, "Pages 255-257")
idea("hard", MX, "In a mixed economy, the government taxes the rich and gives **free primary education** to all. Which weakness of the market is this meant to correct?", "Unequal incomes and opportunities",
     "Children of **poor** families might otherwise get no schooling.",
     {"Too much state ownership": "is not a weakness of the market", "The lack of a profit motive": "is false, since the market has one", "The absence of private property": "is false, since the market has private property"}, "Pages 256-259")
idea("hard", SO, "\"Everyone has a job, but shops have **few goods and long queues**.\" Which economy does this best describe?", "A command economy",
     "Jobs are guaranteed, but planners may **misjudge** what people want.",
     {"A free market economy": "usually has full shops but some unemployment", "A perfectly competitive market": "clears without queues, because the price adjusts", "A subsistence economy": "has few shops, since people produce for themselves"}, "Pages 256-258")

paper.write(sys.argv[1])
