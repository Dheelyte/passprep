r"""SS2 pH, indicators and hydrolysis of salts questions (Essential Chemistry, Chapter 13, pages 224-233).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss2-ph-and-hydrolysis-of-salts.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

from math import log10
paper = Paper("Acids, Bases and Salts")
calc, idea = paper.calc, paper.idea
P, Y, W = "pH and indicators", "Hydrolysis of salts", "Strong and weak acids and bases"
c = lambda v: Q(v, "mol/dm^3")

# ======================= EASY =======================
idea("easy", P, "Which formula gives the **pH** of a solution?",
     "$\\text{pH} = -\\log_{10}[\\mathrm{H^+}]$", ["$\\text{pH} = \\log_{10}[\\mathrm{H^+}]$", "$\\text{pH} = -\\log_{10}[\\mathrm{OH^-}]$", "$\\text{pH} = 14 \\times [\\mathrm{H^+}]$"], "A", r"""
pH is the **negative** logarithm, to base 10, of the hydrogen ion concentration in $\text{mol/dm}^3$.

Option $\text{pH} = \log_{10}[\mathrm{H^+}]$ leaves out the minus sign. Option $\text{pH} = -\log_{10}[\mathrm{OH^-}]$ is the formula for pOH. Option $\text{pH} = 14 \times [\mathrm{H^+}]$ uses no logarithm, so it would be almost zero for most solutions.
""", "Page 227")

calc("easy", P, "The pOH of a solution at 25 °C is 5. What is its **pH**?",
     "9", ["5", "19", "2"], "B", r"""
At 25 °C, $\text{pH} + \text{pOH} = 14$

$\text{pH} = 14 - 5 = 9$

Option 5 takes the pH to be the same as the pOH. Option 19 adds 5 to 14. Option 2 takes 5 from 7.
""", F(14 - 5), [F(5), F(19), F(2)])

idea("easy", Y, "Which salt gives a **neutral** solution in water?",
     "Potassium chloride", ["Ammonium chloride", "Sodium ethanoate", "Aluminium chloride"], "C", r"""
Potassium chloride comes from a **strong** acid ([[HCl]]) and a **strong** base ([[KOH]]), so its ions do not react with water.

Option Ammonium chloride comes from a weak base, so its solution is acidic. Option Sodium ethanoate comes from a weak acid, so its solution is alkaline. Option Aluminium chloride gives an acidic solution, because aluminium hydroxide is a weak base.
""", "Pages 228-230")

idea("easy", Y, "What is the reaction of the ions of a salt with **water**, to give an acidic or alkaline solution, called?",
     "Hydrolysis", ["Hydration", "Neutralisation", "Dehydration"], "D", r"""
In **hydrolysis**, an ion of the salt reacts with water and leaves extra [[H^+]] or [[OH^-]] ions.

Option Hydration is when water molecules surround an ion or join a crystal. Option Neutralisation is the reaction of an acid with a base. Option Dehydration is the removal of water.
""", "Page 228")

idea("easy", W, "In the **Brønsted–Lowry** theory, what is an acid?",
     "A proton donor", ["A proton acceptor", "An electron donor", "A neutron donor"], "A", r"""
An acid **gives** a proton, [[H^+]], to another substance.

Option A proton acceptor is a base. Option An electron donor is a reducing agent. Option A neutron donor is wrong because neutrons are not passed on in chemical reactions.
""", "Page 225")

idea("easy", P, "What colour is **methyl orange** in an alkali?",
     "Yellow", ["Red", "Blue", "Colourless"], "B", r"""
Methyl orange is red in acids and **yellow** in alkalis.

Option Red is its colour in acids. Option Blue is the colour of litmus in alkalis. Option Colourless is how phenolphthalein looks in acids.
""", "Pages 230 and 247")

calc("easy", P, "The hydrogen ion concentration of a solution is $10^{-4}\\text{ mol/dm}^3$. What is its **pH**?",
     "4", ["-4", "10", "0.0001"], "C", r"""
$\text{pH} = -\log_{10}(10^{-4}) = 4$

Option -4 forgets the minus sign in the formula. Option 10 is the pOH, $14 - 4$. Option 0.0001 is the hydrogen ion concentration written as a decimal.
""", F(round(-log10(1e-4))), [F(-4), F(10), F("0.0001")])

idea("easy", W, "Why is ammonia solution called a **weak** base?",
     "It is only slightly ionised in water", ["It has a strong smell", "It is always very dilute", "It does not react with acids"], "D", r"""
Only a few ammonia molecules react with water to form ions:

[[NH3(aq) + H2O(l) <=> NH4^+(aq) + OH^-(aq)]]

Option It has a strong smell is true, but the smell has nothing to do with strength as a base. Option It is always very dilute is wrong because concentrated ammonia is still a weak base. Option It does not react with acids is wrong because it neutralises them to form ammonium salts.
""", "Pages 225 and 229")

# ======================= MEDIUM =======================
calc("medium", P, "What is the pH of 0.005 $\\text{mol/dm}^3$ **tetraoxosulphate (VI) acid**, if it is fully ionised? [$\\log_{10} 5 = 0.70$]",
     "2.0", ["2.3", "3.0", "1.7"], "A", r"""
Each [[H2SO4]] gives **two** [[H^+]] ions:

$[\mathrm{H^+}] = 2 \times 0.005 = 0.01 = 10^{-2}\text{ mol/dm}^3$

$\text{pH} = 2.0$

Option 2.3 uses 0.005 and forgets that there are two hydrogen ions. Option 3.0 uses $10^{-3}$, with a slip in the powers of ten. Option 1.7 uses 0.02, which counts four hydrogen ions.
""", F(round(-log10(0.01))), [-log10(0.005), F(3), -log10(0.02)], rounded=True)

calc("medium", P, "What is the pH of 0.001 $\\text{mol/dm}^3$ sodium hydroxide at 25 °C? ($K_w = 1.0 \\times 10^{-14}$)",
     "11", ["3", "13", "10"], "B", r"""
$[\mathrm{OH^-}] = 10^{-3}$, so $\text{pOH} = 3$

$\text{pH} = 14 - 3 = 11$

Option 3 is the pOH. An alkali can't have such a low pH. Option 13 is the pH of a 0.1 $\text{mol/dm}^3$ solution. Option 10 adds 3 to 7, the neutral pH.
""", F(14 + round(log10(1e-3))), [F(3), F(13), F(10)])

idea("medium", Y, "Which of these salts gives an **acidic** solution in water?",
     "$\\mathrm{NH_4Cl}$", ["$\\mathrm{NaCl}$", "$\\mathrm{Na_2CO_3}$", "$\\mathrm{KNO_3}$"], "C", r"""
[[NH4Cl]] comes from a **strong acid** and a **weak base**. The ammonium ion gives [[H^+]] to water:

[[NH4^+(aq) + H2O(l) <=> NH3(aq) + H3O^+(aq)]]

Option $\mathrm{NaCl}$ comes from a strong acid and a strong base, so it is neutral. Option $\mathrm{Na_2CO_3}$ comes from a weak acid, so it is alkaline. Option $\mathrm{KNO_3}$ comes from a strong acid and a strong base, so it is neutral.
""", "Page 229")

idea("medium", Y, "Why is a solution of sodium ethanoate, [[CH3COONa]], **alkaline**?",
     "Ethanoate ions take hydrogen ions from water and leave hydroxide ions", ["Sodium ions take hydroxide ions from water", "Ethanoate ions are strong acids", "The salt contains hydroxide ions"], "D", r"""
[[CH3COO^-(aq) + H2O(l) <=> CH3COOH(aq) + OH^-(aq)]]

Ethanoic acid is weak, so it stays mostly as molecules. The extra [[OH^-]] ions make the solution alkaline.

Option Sodium ions take hydroxide ions from water is wrong because sodium hydroxide is a strong base, so its ions stay apart. Option Ethanoate ions are strong acids is wrong because they accept protons, which makes them a base. Option The salt contains hydroxide ions is wrong because its formula has none.
""", "Pages 228-229")

idea("medium", P, "Which indicator is best for titrating **ethanoic acid** with **sodium hydroxide**?",
     "Phenolphthalein", ["Methyl orange", "Starch", "No indicator is suitable"], "A", r"""
This is a weak acid with a strong base, so the end point is at a pH **above 7**. Phenolphthalein changes colour at about pH 8.3 to 10.

Option Methyl orange changes at about pH 3 to 4.5, long before the end point. Option Starch is used to test for iodine. Option No indicator is suitable is true for a weak acid with a **weak** base.
""", "Pages 231-232 and 247")

idea("medium", W, "In this reaction, which substance acts as a **base**?\n\n[[HCl(aq) + H2O(l) -> H3O^+(aq) + Cl^-(aq)]]",
     "[[H2O]]", ["[[HCl]]", "[[Cl^-]]", "Neither of the reactants"], "B", r"""
Water **accepts** a proton from [[HCl]] and becomes [[H3O^+]]. A proton acceptor is a base.

Option [[HCl]] gives away the proton, so it is the acid. Option [[Cl^-]] is a product of the reaction. Option Neither of the reactants is wrong because a proton is passed from one to the other.
""", "Page 226")

idea("medium", W, "What is the **conjugate base** of the ammonium ion, [[NH4^+]]?",
     "[[NH3]]", ["[[NH2^-]]", "[[OH^-]]", "[[N2]]"], "C", r"""
A conjugate base is what is left when an acid **loses one proton**:

[[NH4^+ -> NH3 + H^+]]

Option [[NH2^-]] is left when the ammonium ion loses two protons. Option [[OH^-]] is the conjugate base of water. Option [[N2]] is an element and is not formed by losing one proton.
""", "Page 225")

calc("medium", P, "At 25 °C, the hydroxide ion concentration of a solution is $1.0 \\times 10^{-9}\\text{ mol/dm}^3$. What is its **hydrogen** ion concentration? ($K_w = 1.0 \\times 10^{-14}$)",
     r"$1.0 \times 10^{-5}\text{ mol/dm}^3$", [r"$1.0 \times 10^{-9}\text{ mol/dm}^3$", r"$1.0 \times 10^{-23}\text{ mol/dm}^3$", r"$1.0 \times 10^{5}\text{ mol/dm}^3$"], "D", r"""
$[\mathrm{H^+}][\mathrm{OH^-}] = 1.0 \times 10^{-14}$

$[\mathrm{H^+}] = \dfrac{1.0 \times 10^{-14}}{1.0 \times 10^{-9}} = 1.0 \times 10^{-5}\text{ mol/dm}^3$

Option $1.0 \times 10^{-9}\text{ mol/dm}^3$ takes the two concentrations to be equal, which is true only for a neutral solution. Option $1.0 \times 10^{-23}\text{ mol/dm}^3$ multiplies instead of dividing. Option $1.0 \times 10^{5}\text{ mol/dm}^3$ leaves out the minus sign of the power.
""", c(F("1e-14") / F("1e-9")), [c(F("1e-9")), c(F("1e-23")), c(F("1e5"))])

idea("medium", P, "Which list shows the colours of **universal indicator** in lemon juice, pure water and sodium hydroxide solution?",
     "Red or orange, green, violet", ["Violet, green, red or orange", "Green, red or orange, violet", "Colourless, green, pink"], "A", r"""
Lemon juice is acidic (**red or orange**), pure water is neutral (**green**) and sodium hydroxide is strongly alkaline (**violet**).

Option Violet, green, red or orange has the acid and the alkali the wrong way round. Option Green, red or orange, violet gives the neutral colour to an acid. Option Colourless, green, pink mixes in the colours of phenolphthalein.
""", "Pages 130 and 230")

idea("medium", W, "0.1 $\\text{mol/dm}^3$ hydrochloric acid has a pH of 1. What is the most likely pH of 0.1 $\\text{mol/dm}^3$ **ethanoic acid**?",
     "About 3", ["About 1", "About 7", "About 11"], "B", r"""
Ethanoic acid is **weak**, so it gives fewer [[H^+]] ions than hydrochloric acid of the same concentration. Its pH is higher than 1, but still below 7.

Option About 1 would mean that it is a strong acid. Option About 7 is the pH of a neutral solution. Option About 11 is the pH of an alkali.
""", "Pages 225 and 231")

idea("medium", P, "A few drops of acid are added to pure water at 25 °C. What happens to the product $[\\mathrm{H^+}][\\mathrm{OH^-}]$?",
     "It stays at $1.0 \\times 10^{-14}$", ["It becomes greater than $1.0 \\times 10^{-14}$", "It becomes less than $1.0 \\times 10^{-14}$", "It becomes zero"], "C", r"""
At a fixed temperature the **ionic product of water** is constant. When $[\mathrm{H^+}]$ goes up, $[\mathrm{OH^-}]$ goes down by the same factor.

Option It becomes greater than $1.0 \times 10^{-14}$ forgets that $[\mathrm{OH^-}]$ falls. Option It becomes less than $1.0 \times 10^{-14}$ forgets that $[\mathrm{H^+}]$ rises. Option It becomes zero is wrong because even an acid contains a few hydroxide ions.
""", "Pages 226-227")

# ======================= HARD =======================
calc("hard", P, "10 $\\text{cm}^3$ of hydrochloric acid of pH 2 is diluted with water to 1,000 $\\text{cm}^3$. What is the **new** pH?",
     "4", ["3", "200", "0.02"], "D", r"""
$[\mathrm{H^+}]$ at first $= 10^{-2}\text{ mol/dm}^3$

The acid is diluted 100 times, so $[\mathrm{H^+}] = \dfrac{10^{-2}}{100} = 10^{-4}\text{ mol/dm}^3$ and $\text{pH} = 4$.

Option 3 is the result of diluting it only 10 times. Option 200 multiplies the pH by 100. Option 0.02 divides the pH by 100.
""", F(round(-log10(1e-2 * 10 / 1000))), [F(3), F(200), F("0.02")])

calc("hard", P, "Equal volumes of 0.3 $\\text{mol/dm}^3$ [[HCl]] and 0.1 $\\text{mol/dm}^3$ [[NaOH]] are mixed. What is the pH of the mixture?",
     "1.0", ["0.7", "0.5", "7.0"], "A", r"""
Take 1 $\text{dm}^3$ of each. Acid left over $= 0.3 - 0.1 = 0.2$ mole.

The total volume is now 2 $\text{dm}^3$, so $[\mathrm{H^+}] = \dfrac{0.2}{2} = 0.1\text{ mol/dm}^3$ and $\text{pH} = 1.0$.

Option 0.7 uses 0.2 $\text{mol/dm}^3$ and forgets that the volume has doubled. Option 0.5 is the pH of the acid before mixing. Option 7.0 would need equal numbers of moles of acid and alkali.
""", F(round(-log10(0.1))), [-log10(0.2), -log10(0.3), F(7)], rounded=True)

calc("hard", W, "A 0.1 $\\text{mol/dm}^3$ solution of a weak acid HA has a pH of 3. What **percentage** of its molecules is ionised?",
     r"$1\%$", [r"$3\%$", r"$0.1\%$", r"$10\%$"], "B", r"""
$[\mathrm{H^+}] = 10^{-3} = 0.001\text{ mol/dm}^3$

Percentage ionised $= \dfrac{0.001}{0.1} \times 100\% = 1\%$

Option $3\%$ just uses the pH as the answer. Option $0.1\%$ is 0.001 written as a percentage, without dividing by 0.1. Option $10\%$ is the concentration of the acid, 0.1, written as a percentage.
""", Q(F("0.001") / F("0.1") * 100, "%"), [Q(3, "%"), Q(F("0.1"), "%"), Q(10, "%")])

idea("hard", Y, "Solutions of [[NaCl]], [[NH4Cl]] and [[Na2CO3]] of the same concentration are tested. Which list is in order of **increasing pH**?",
     "[[NH4Cl]], [[NaCl]], [[Na2CO3]]", ["[[Na2CO3]], [[NaCl]], [[NH4Cl]]", "[[NaCl]], [[NH4Cl]], [[Na2CO3]]", "[[NH4Cl]], [[Na2CO3]], [[NaCl]]"], "C", r"""
[[NH4Cl]] is acidic (below 7), [[NaCl]] is neutral (7) and [[Na2CO3]] is alkaline (above 7).

Option [[Na2CO3]], [[NaCl]], [[NH4Cl]] is the order of decreasing pH. Option [[NaCl]], [[NH4Cl]], [[Na2CO3]] puts the neutral salt before the acidic one. Option [[NH4Cl]], [[Na2CO3]], [[NaCl]] puts the neutral salt after the alkaline one.
""", "Pages 228-230")

idea("hard", P, "Pure water at 60 °C has a pH of about 6.5. What does this show?",
     "The water is still neutral, but more of it is ionised", ["The water has become acidic", "The water contains more $\\mathrm{H^+}$ ions than $\\mathrm{OH^-}$ ions", "Water is not ionised above 25 °C"], "D", r"""
The ionisation of water takes in heat, so more molecules split up when it is hot. $[\mathrm{H^+}]$ is higher, but $[\mathrm{OH^-}]$ rises by the **same** amount. The water is neutral because the two are equal.

Option The water has become acidic is wrong because an acidic solution has more [[H^+]] than [[OH^-]]. Option The water contains more $\mathrm{H^+}$ ions than $\mathrm{OH^-}$ ions is wrong because each molecule that splits gives one of each. Option Water is not ionised above 25 °C is wrong because it is ionised even more.
""", "Page 226; JAMB syllabus")

idea("hard", P, "In water, an indicator HIn is in equilibrium: $\\mathrm{HIn \\rightleftharpoons H^+ + In^-}$. HIn is yellow and $\\mathrm{In^-}$ is blue. What is seen when **acid** is added?",
     "The solution turns yellow", ["The solution turns blue", "The solution turns green and stays green", "The solution loses all its colour"], "A", r"""
The acid adds [[H^+]] ions, so the equilibrium shifts to the **left** and more yellow HIn is formed.

Option The solution turns blue is what happens in an alkali, which removes [[H^+]] ions. Option The solution turns green and stays green needs equal amounts of the two colours, but the acid makes nearly all of it HIn. Option The solution loses all its colour is wrong because both forms are coloured.
""", "Pages 230-232")

idea("hard", Y, "Aluminium chloride solution is added to magnesium ribbon, and bubbles of **hydrogen** are seen. Why?",
     "The salt is hydrolysed, so its solution contains hydrogen ions", ["The salt contains hydrogen in its formula", "Magnesium reacts with the chloride ions to give hydrogen", "Aluminium ions change into hydrogen"], "B", r"""
Aluminium chloride comes from a strong acid and a weak base. Its ions react with water, and the solution is **acidic**. The magnesium then reacts with the [[H^+]] ions:

[[Mg(s) + 2H^+(aq) -> Mg^2+(aq) + H2(g)]]

Option The salt contains hydrogen in its formula is wrong because its formula is [[AlCl3]]. Option Magnesium reacts with the chloride ions to give hydrogen is wrong because chloride ions contain no hydrogen. Option Aluminium ions change into hydrogen is wrong because one element can't change into another in a chemical reaction.
""", "Page 229")

paper.write(sys.argv[1])
