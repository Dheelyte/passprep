r"""SS1 Distributive trade questions (Essential Economics, Chapter 18, pages 196-205).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss1-distributive-trade.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Distributive Trade")
calc, idea = paper.calc, paper.idea

CH, WR, PR = "Channels of distribution", "Wholesalers and retailers", "Problems of distribution"

# ======================= EASY =======================
idea("easy", CH, "The path that goods follow from the **producer to the final consumer** is the", "channel of distribution",
     "The usual path is producer, wholesaler, retailer, **consumer**.",
     {"factor of production": "is something used to make goods, such as land", "balance of trade": "compares a country's exports and imports", "division of labour": "is the splitting of work into stages"}, "Page 196")
idea("easy", WR, "A trader who buys in **large quantities** from manufacturers and sells to retailers is a", "wholesaler",
     "The wholesaler **breaks bulk** for the retailer.",
     {"hawker": "sells small quantities from place to place", "consumer": "buys goods to use them", "manufacturer": "makes the goods"}, "Page 197")
idea("easy", WR, "Who sells goods in **small units to final consumers**?", "The retailer",
     "The retailer is the **last link** in the chain of distribution.",
     {"The wholesaler": "sells mainly to retailers", "The manufacturer": "usually sells to wholesalers", "The importer": "brings goods in from other countries"}, "Page 198")
idea("easy", CH, "Wholesalers and retailers are together called", "middlemen",
     "They stand **between** the producer and the consumer.",
     {"producers' co-operatives": "are groups of producers", "customs officers": "collect duties at the borders", "shareholders": "own companies"}, "Page 201")
idea("easy", WR, "A trader who carries goods from **street to street** on the head or in a barrow is", "a hawker",
     "Hawking needs very little **capital**.",
     {"a wholesaler": "uses large warehouses", "a supermarket owner": "sells from a large shop", "a mail-order seller": "receives orders and delivers by post"}, "Page 198")
idea("easy", WR, "A large shop where customers **pick goods from the shelves** themselves and pay at a counter is a", "supermarket",
     "**Self-service** reduces the number of shop workers.",
     {"mobile shop": "sells goods from a van", "warehouse": "is used for storing goods", "roadside stall": "is a small stand beside a road"}, "Page 199")
idea("easy", CH, "Storing goods until they are needed is called", "warehousing",
     "It gives a **steady supply** through the year.",
     {"advertising": "tells people about goods", "transporting": "moves goods from place to place", "branding": "gives a product its own name and look"}, "Page 197")
idea("easy", PR, "Which of these makes the distribution of goods **difficult** in West Africa?", "Bad roads",
     "They cause delays, damage to goods and **higher transport costs**.",
     {"Large warehouses": "help distribution", "Good telephone networks": "help distribution", "More market places": "help distribution"}, "Page 204")

# ======================= MEDIUM =======================
idea("medium", WR, "Which service does the wholesaler give to the **manufacturer**?", "Buying goods in bulk and paying promptly",
     "The manufacturer can then **continue production** without waiting for final buyers.",
     {"Selling goods in single units to consumers": "is a service of the retailer to consumers", "Repairing goods in customers' homes": "is a service of some retailers to consumers", "Setting the wages of factory workers": "is not done by wholesalers"}, "Page 197")
idea("medium", WR, "Which service does the wholesaler give to the **retailer**?", "Selling goods on credit",
     "This allows retailers to start with **little capital**.",
     {"Buying the goods the retailer cannot sell": "is not a normal service", "Paying the retailer's shop rent": "is not a normal service", "Paying the tax on the retailer's profit": "is not a normal service"}, "Page 198")
idea("medium", WR, "Which is a service of the **retailer to the consumer**?", "Keeping a variety of goods close to the home",
     "Shops open at **convenient** hours and places.",
     {"Financing the manufacturer's production": "is a service of the wholesaler to the producer", "Storing goods in very large warehouses": "is a service of the wholesaler", "Buying directly from factories in bulk": "is what the wholesaler does"}, "Page 200")
idea("medium", WR, "**Breaking bulk** means", "dividing large quantities into smaller ones for sale",
     "A wholesaler may buy 1,000 cartons and sell **10** to each retailer.",
     {"destroying goods that have passed their expiry date": "is not what the term means", "opening packets to check for damaged goods": "is not what the term means", "joining small orders together into a large one": "is the opposite"}, "Page 197")
idea("medium", WR, "A company owns 40 shops in different towns, all with the **same name, design and goods**. These are", "chain stores",
     "The **head office** buys for all the branches.",
     {"department stores": "have many departments under one roof", "mobile shops": "sell goods from vans", "mail-order firms": "receive orders and deliver by post"}, "Page 199")
idea("medium", WR, "How does a **department store** differ from other shops?", "It has many sections under one roof, each selling one kind of goods",
     "A customer can buy clothes, furniture and toys in **one building**.",
     {"It sells only to other traders in very large quantities": "describes a wholesaler", "It has no building, and all orders come by post": "describes a mail-order firm", "It sells only one brand of goods in a small kiosk": "describes a small single-product shop"}, "Page 199")
idea("medium", CH, "For which product is a manufacturer **most likely to sell directly** to the user?", "A specially built machine for one factory",
     "**Technical, costly** goods made to order need no middlemen.",
     {"Matches": "are cheap and sold in small units everywhere", "Bathing soap": "is bought often by millions of people", "Tins of milk": "are bought often from local shops"}, "Page 202")
idea("medium", CH, "Why are fresh fish and tomatoes often sold through a **short** channel of distribution?", "They spoil quickly",
     "Every middleman adds **time** as well as cost.",
     {"They are very heavy": "is not the main reason", "They are bought only by the rich": "is false", "They are not wanted by consumers": "is false"}, "Page 202")
idea("medium", PR, "Traders keep back rice before a festival so that its **price will rise**. This practice is called", "hoarding",
     "It creates an **artificial scarcity**.",
     {"branding": "is giving a product its own name and look", "retailing": "is selling in small quantities to consumers", "grading": "is sorting goods according to quality"}, "Page 204")
idea("medium", PR, "How do **too many middlemen** affect consumers?", "Goods cost more by the time they arrive",
     "Each middleman adds a **profit margin**.",
     {"Goods become cheaper at each stage": "is the opposite of what happens", "Goods lose their brand names": "is not an effect", "Goods reach consumers free of charge": "is false"}, "Pages 201 and 204")
idea("medium", PR, "Which government action would best **improve** the distribution of farm produce?", "Building roads and storage facilities",
     "Produce could then move **quickly** and be kept for the lean season.",
     {"Closing down rural markets": "would make buying and selling harder", "Raising the price of diesel": "would make transport dearer", "Banning co-operative societies": "would remove a helpful channel"}, "Pages 203-204")

# ======================= HARD =======================
calc("hard", CH, "A factory sells a radio to a wholesaler for **₦8,000**. The wholesaler adds **10%**, and the retailer then adds **25%** to the price paid. What does the consumer pay?", "₦11,000",
     "Wholesale price = 8,000 × 1.10 = ₦8,800. Retail price = 8,800 × 1.25 = **₦11,000**.",
     {"₦10,800": (8000 * F(135, 100), "adds 35% to the factory price"), "₦10,000": (10000, "leaves out the wholesaler's 10%"), "₦8,800": (8800, "is the price paid by the retailer")}, 8000 * F(110, 100) * F(125, 100))
calc("hard", WR, "A retailer buys a carton of **24** tins of milk for **₦14,400** and sells each tin for **₦750**. What is the profit on the carton?", "₦3,600",
     "Sales = 24 × 750 = ₦18,000, and 18,000 − 14,400 = **₦3,600**.",
     {"₦150": (150, "is the profit on one tin"), "₦18,000": (18000, "is the total sales"), "₦600": (600, "is the cost price of one tin")}, 24 * 750 - 14400)
idea("hard", CH, "\"If middlemen were removed, their **work would remain**.\" What does this statement mean?", "Someone would still have to store, transport and sell the goods",
     "The producer or consumer would have to do these jobs, and might do them at a **higher cost**.",
     {"The middlemen would still be paid for doing nothing": "is not what the statement means", "Goods would move to consumers without anyone's help": "is the opposite of what it means", "Producers would have no further need of consumers": "is false"}, "Pages 201-202")
idea("hard", CH, "Which development has made it **easier** for producers in Nigeria to by-pass middlemen?", "Online shops with home delivery",
     "Producers can reach buyers through the **internet** and dispatch riders.",
     {"Poor rural roads": "make direct selling harder", "A shortage of warehouses": "makes distribution harder", "More roadside hawkers": "are middlemen themselves"}, "Page 202")
idea("hard", WR, "A manufacturer of soap opens its own shops and stops using wholesalers. What **new burden** must it now carry?", "The cost of storage and of selling in small lots",
     "It must also bear the **risk** of unsold stock.",
     {"The cost of buying soap from other factories": "is wrong because it makes its own soap", "The loss of contact with its customers": "is wrong because contact becomes closer", "The payment of a margin to wholesalers": "is a cost that it saves"}, "Pages 197 and 201-202")
idea("hard", PR, "A price control agency fixes a **low maximum price** for rice, and rice disappears from the shops. What is the most likely reason?", "Traders are hoarding it or selling it secretly at a higher price",
     "At a price below **equilibrium**, demand exceeds supply and black markets appear.",
     {"Consumers no longer like the taste of rice at the lower price": "is wrong because a low price encourages buying", "Farmers are now growing far more rice than people can eat": "would fill the shops", "The low price has made rice too costly for most families": "contradicts the low price"}, "Pages 203-204")
idea("hard", WR, "Why can a **supermarket** often charge less than a small corner shop?", "It buys in bulk and sells a large volume",
     "It earns a small profit on **each** item but sells very many items.",
     {"It pays no rent or wages": "is false", "It sells only goods of poor quality": "is false", "It gives long credit to every customer": "is false, since supermarkets usually sell for cash"}, "Page 199")

paper.write(sys.argv[1])
