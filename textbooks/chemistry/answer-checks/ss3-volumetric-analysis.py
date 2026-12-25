r"""SS3 Volumetric analysis questions: redox titration, with some acid-base titration (WAEC syllabus; Essential Chemistry, Chapter 27, pages 471-477).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss3-volumetric-analysis.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Chemical Analysis")
calc, idea = paper.calc, paper.idea
R, A = "Redox titration", "Acids, Bases and Salts / Acid-base titration"
M = lambda v: Q(v, "mol/dm^3")
def n(c, v): "moles in v cm^3 of a solution of c mol/dm^3"; return F(c) * F(v) / 1000
def conc(mol, v): return F(mol) * 1000 / F(v)
MN = "[[MnO4^- + 8H^+ + 5Fe^2+ -> Mn^2+ + 5Fe^3+ + 4H2O]]"
TH = "[[I2 + 2S2O3^2- -> 2I^- + S4O6^2-]]"

# ======================= EASY =======================
idea("easy", R, "What is the colour of potassium tetraoxomanganate (VII) solution?",
     "Purple", ["Orange", "Green", "Blue"], "A", r"""
The [[MnO4^-]] ion is deep **purple**.

Option Orange is the colour of potassium heptaoxodichromate (VI) solution. Option Green is the colour of chromium (III) ions. Option Blue is the colour of copper (II) ions.
""", "Page 472")

idea("easy", R, "Why is **no indicator** added when potassium tetraoxomanganate (VII) is used in a titration?",
     "Its own colour change shows the end point", ["Its reactions have no end point", "Indicators explode in it", "It is always colourless"], "B", r"""
The purple [[MnO4^-]] ion changes to almost colourless [[Mn^2+]]. It acts as its **own indicator**.

Option Its reactions have no end point is wrong because the reaction ends when the other reactant is used up. Option Indicators explode in it is not true. Option It is always colourless is wrong because it is purple.
""", "WAEC syllabus, practical chemistry")

idea("easy", R, "Which indicator is used in titrations of **iodine**?",
     "Starch", ["Litmus", "Methyl orange", "Phenolphthalein"], "C", r"""
**Starch** gives a blue-black colour with iodine. The colour goes when all the iodine has reacted.

Option Litmus shows acids and alkalis, not iodine. Option Methyl orange is for acid-base titrations. Option Phenolphthalein is also for acid-base titrations.
""", "WAEC syllabus, practical chemistry")

idea("easy", A, "One mole of [[H2SO4]] needs how many moles of [[NaOH]] to neutralise it completely?\n\n[[H2SO4 + 2NaOH -> Na2SO4 + 2H2O]]",
     "2", ["1", "3", "4"], "D", r"""
The equation shows 1 mole of the acid with **2** moles of the alkali, because the acid has two replaceable hydrogen atoms.

Option 1 is enough for hydrochloric acid. Option 3 is needed for an acid with three replaceable hydrogen atoms. Option 4 is double the number needed.
""", "Page 477")

idea("easy", R, "Which acid is usually added to potassium tetraoxomanganate (VII) in a titration?",
     "Dilute tetraoxosulphate (VI) acid", ["Hydrochloric acid", "Ethanoic acid", "Concentrated trioxonitrate (V) acid"], "A", r"""
**Dilute tetraoxosulphate (VI) acid** gives the hydrogen ions needed and does not take part in the redox reaction.

Option Hydrochloric acid is oxidised to chlorine. Option Ethanoic acid is too weak to give enough hydrogen ions. Option Concentrated trioxonitrate (V) acid is itself an oxidising agent.
""", "WAEC syllabus, practical chemistry")

idea("easy", R, "Potassium tetraoxomanganate (VII) is run from a burette into iron (II) solution. What is seen at the **end point**?",
     "A pale pink colour that stays", ["A blue-black colour", "A white solid", "The pink colour goes at once"], "B", r"""
When all the iron (II) ions have reacted, one extra drop of [[MnO4^-]] stays and colours the solution **pale pink**.

Option A blue-black colour is seen with starch and iodine. Option A white solid does not form in this titration. Option The pink colour goes at once is seen before the end point.
""", "WAEC syllabus, practical chemistry")

calc("easy", R, "How many moles of [[KMnO4]] are in 20.0 $\\text{cm}^3$ of a 0.020 $\\text{mol/dm}^3$ solution?",
     "0.0004 mol", ["0.4 mol", "0.001 mol", "0.0008 mol"], "C", r"""
$\text{Moles} = \dfrac{0.020 \times 20.0}{1{,}000} = 0.0004$ mol

Option 0.4 mol does not change $\text{cm}^3$ to $\text{dm}^3$. Option 0.001 mol divides the concentration by the volume. Option 0.0008 mol doubles the answer for no reason.
""", Q(n("0.02", 20), "mol"), [Q(F("0.02") * 20, "mol"), Q(F("0.02") / 20, "mol"), Q(2 * n("0.02", 20), "mol")])

idea("easy", R, "In a redox titration, the oxidising agent takes something from the reducing agent. What is it?",
     "Electrons", ["Neutrons", "Protons", "Water"], "D", r"""
Redox reactions are transfers of **electrons**. In an acid-base titration, protons are transferred instead.

Option Neutrons stay in the nucleus. Option Protons are transferred in acid-base reactions. Option Water may be a product, but it is not what is transferred.
""", "Page 388")

# ======================= MEDIUM =======================
calc("medium", R, MN + "\n\n25.0 $\\text{cm}^3$ of an iron (II) solution needs 20.0 $\\text{cm}^3$ of 0.020 $\\text{mol/dm}^3$ potassium tetraoxomanganate (VII). What is the concentration of the iron (II) ions?",
     "$0.080\\text{ mol/dm}^3$", ["$0.016\\text{ mol/dm}^3$", "$0.0032\\text{ mol/dm}^3$", "$0.100\\text{ mol/dm}^3$"], "A", r"""
Moles of $\mathrm{MnO_4^-} = \dfrac{0.020 \times 20.0}{1{,}000} = 0.0004$

Moles of $\mathrm{Fe^{2+}} = 5 \times 0.0004 = 0.002$

Concentration $= \dfrac{0.002 \times 1{,}000}{25.0} = 0.080\text{ mol/dm}^3$

Option $0.016\text{ mol/dm}^3$ uses a ratio of 1 : 1. Option $0.0032\text{ mol/dm}^3$ divides by 5 instead of multiplying. Option $0.100\text{ mol/dm}^3$ divides by 20.0 $\text{cm}^3$ instead of 25.0 $\text{cm}^3$.
""", M(conc(5 * n("0.02", 20), 25)), [M(conc(n("0.02", 20), 25)), M(conc(n("0.02", 20) / 5, 25)), M(conc(5 * n("0.02", 20), 20))])

calc("medium", R, "What **mass** of iron (II) ions reacts with 15.0 $\\text{cm}^3$ of 0.020 $\\text{mol/dm}^3$ potassium tetraoxomanganate (VII)? One mole of [[MnO4^-]] reacts with 5 moles of [[Fe^2+]]. (Fe = 56)",
     "0.084 g", ["0.0168 g", "0.42 g", "84 g"], "B", r"""
Moles of $\mathrm{MnO_4^-} = \dfrac{0.020 \times 15.0}{1{,}000} = 0.0003$

Moles of $\mathrm{Fe^{2+}} = 5 \times 0.0003 = 0.0015$

Mass $= 0.0015 \times 56 = 0.084$ g

Option 0.0168 g uses a ratio of 1 : 1. Option 0.42 g multiplies by 5 twice. Option 84 g does not change $\text{cm}^3$ to $\text{dm}^3$.
""", Q(5 * n("0.02", 15) * Mr("Fe"), "g"), [Q(n("0.02", 15) * Mr("Fe"), "g"), Q(25 * n("0.02", 15) * Mr("Fe"), "g"), Q(5000 * n("0.02", 15) * Mr("Fe"), "g")])

idea("medium", R, "Why is **hydrochloric acid** not used to acidify potassium tetraoxomanganate (VII) in a titration?",
     "The [[MnO4^-]] ions oxidise its chloride ions, so the titre is too high", ["It is too weak to give hydrogen ions", "It turns the solution blue", "It reduces the iron (III) ions to iron metal"], "C", r"""
Some of the [[MnO4^-]] would be used up in changing **chloride ions to chlorine**. More of it would then be needed than the iron (II) alone uses.

Option It is too weak to give hydrogen ions is wrong because it is a strong acid. Option It turns the solution blue is not true. Option It reduces the iron (III) ions to iron metal is wrong because the acid is not a strong enough reducing agent.
""", "WAEC syllabus, practical chemistry")

calc("medium", R, TH + "\n\n25.0 $\\text{cm}^3$ of iodine solution needs 20.0 $\\text{cm}^3$ of 0.10 $\\text{mol/dm}^3$ sodium thiosulphate. What is the concentration of the **iodine**?",
     "$0.040\\text{ mol/dm}^3$", ["$0.080\\text{ mol/dm}^3$", "$0.160\\text{ mol/dm}^3$", "$0.050\\text{ mol/dm}^3$"], "D", r"""
Moles of thiosulphate $= \dfrac{0.10 \times 20.0}{1{,}000} = 0.002$

Moles of iodine $= \dfrac{0.002}{2} = 0.001$

Concentration $= \dfrac{0.001 \times 1{,}000}{25.0} = 0.040\text{ mol/dm}^3$

Option $0.080\text{ mol/dm}^3$ uses a ratio of 1 : 1. Option $0.160\text{ mol/dm}^3$ multiplies by 2 instead of dividing. Option $0.050\text{ mol/dm}^3$ divides by 20.0 $\text{cm}^3$ instead of 25.0 $\text{cm}^3$.
""", M(conc(n("0.1", 20) / 2, 25)), [M(conc(n("0.1", 20), 25)), M(conc(2 * n("0.1", 20), 25)), M(conc(n("0.1", 20) / 2, 20))])

calc("medium", R, "[[2MnO4^- + 5C2O4^2- + 16H^+ -> 2Mn^2+ + 10CO2 + 8H2O]]\n\nHow many moles of **ethanedioate** ions, [[C2O4^2-]], react with 0.20 mole of [[MnO4^-]]?",
     "0.50 mol", ["0.08 mol", "0.20 mol", "1.00 mol"], "A", r"""
2 moles of $\mathrm{MnO_4^-}$ react with 5 moles of $\mathrm{C_2O_4^{2-}}$.

$0.20 \times \dfrac{5}{2} = 0.50$ mol

Option 0.08 mol multiplies by $\dfrac{2}{5}$, which is upside down. Option 0.20 mol uses a ratio of 1 : 1. Option 1.00 mol multiplies by 5 and forgets to divide by 2.
""", Q(F("0.2") * 5 / 2, "mol"), [Q(F("0.2") * 2 / 5, "mol"), Q(F("0.2"), "mol"), Q(F("0.2") * 5, "mol")])

idea("medium", R, "Iodine solution is titrated with sodium thiosulphate. When should the **starch** be added?",
     "When the iodine colour has faded to pale yellow", ["Before the titration starts", "After the solution has become colourless", "Only when the solution is boiling"], "B", r"""
Near the end point there is only a **little iodine** left, so the blue-black colour goes sharply with one drop.

Option Before the titration starts is wrong because starch holds on to a lot of iodine and the colour then goes slowly. Option After the solution has become colourless is too late, because the end point has passed. Option Only when the solution is boiling is wrong because the blue-black colour goes when it is hot.
""", "WAEC syllabus, practical chemistry")

calc("medium", A, "30.0 $\\text{cm}^3$ of 0.20 $\\text{mol/dm}^3$ hydrochloric acid is mixed with 20.0 $\\text{cm}^3$ of 0.20 $\\text{mol/dm}^3$ sodium hydroxide. What is the concentration of the hydrochloric acid that is **left**?",
     "$0.04\\text{ mol/dm}^3$", ["$0.10\\text{ mol/dm}^3$", "$0.12\\text{ mol/dm}^3$", "$0.20\\text{ mol/dm}^3$"], "C", r"""
Acid at the start: 0.006 mol. Alkali: 0.004 mol. Acid left: 0.002 mol.

The total volume is 50.0 $\text{cm}^3$, so the concentration is $\dfrac{0.002 \times 1{,}000}{50.0} = 0.04\text{ mol/dm}^3$.

Option $0.10\text{ mol/dm}^3$ uses 20.0 $\text{cm}^3$ as the volume. Option $0.12\text{ mol/dm}^3$ only dilutes the acid and ignores the reaction. Option $0.20\text{ mol/dm}^3$ is the concentration before mixing.
""", M(conc(n("0.2", 30) - n("0.2", 20), 50)), [M(conc(n("0.2", 30) - n("0.2", 20), 20)), M(conc(n("0.2", 30), 50)), M(F("0.2"))])

calc("medium", R, "[[2MnO4^- + 5H2O2 + 6H^+ -> 2Mn^2+ + 8H2O + 5O2]]\n\n25.0 $\\text{cm}^3$ of hydrogen peroxide solution needs 20.0 $\\text{cm}^3$ of 0.050 $\\text{mol/dm}^3$ potassium tetraoxomanganate (VII). What is the concentration of the **hydrogen peroxide**?",
     "$0.100\\text{ mol/dm}^3$", ["$0.040\\text{ mol/dm}^3$", "$0.016\\text{ mol/dm}^3$", "$0.125\\text{ mol/dm}^3$"], "D", r"""
Moles of $\mathrm{MnO_4^-} = \dfrac{0.050 \times 20.0}{1{,}000} = 0.001$

Moles of $\mathrm{H_2O_2} = 0.001 \times \dfrac{5}{2} = 0.0025$

Concentration $= \dfrac{0.0025 \times 1{,}000}{25.0} = 0.100\text{ mol/dm}^3$

Option $0.040\text{ mol/dm}^3$ uses a ratio of 1 : 1. Option $0.016\text{ mol/dm}^3$ multiplies by $\dfrac{2}{5}$ instead of $\dfrac{5}{2}$. Option $0.125\text{ mol/dm}^3$ divides by 20.0 $\text{cm}^3$ instead of 25.0 $\text{cm}^3$.
""", M(conc(n("0.05", 20) * 5 / 2, 25)), [M(conc(n("0.05", 20), 25)), M(conc(n("0.05", 20) * 2 / 5, 25)), M(conc(n("0.05", 20) * 5 / 2, 20))])

idea("medium", R, "Why is the **top** of the liquid read on a burette that holds potassium tetraoxomanganate (VII), and not the bottom of the curve?",
     "The solution is too dark for the bottom of the curve to be seen", ["The liquid has no curved surface", "Dark liquids are always denser", "It gives a bigger titre"], "A", r"""
The deep purple hides the **bottom of the meniscus**. Reading the top both times gives the right volume, because the difference is the same.

Option The liquid has no curved surface is wrong because it has one, as water has. Option Dark liquids are always denser is not true. Option It gives a bigger titre is wrong because the two readings are both raised by the same amount.
""", "WAEC syllabus, practical chemistry")

idea("medium", R, MN + "\n\nWhich statement about this titration reaction is correct?",
     "[[Fe^2+]] is oxidised and [[MnO4^-]] is reduced", ["[[Fe^2+]] is reduced and [[MnO4^-]] is oxidised", "[[H^+]] is reduced to hydrogen gas", "Both [[Fe^2+]] and [[MnO4^-]] are oxidised"], "B", r"""
Iron goes from +2 to +3, so it **loses** electrons. Manganese goes from +7 to +2, so it **gains** electrons.

Option [[Fe^2+]] is reduced and [[MnO4^-]] is oxidised is the wrong way round. Option [[H^+]] is reduced to hydrogen gas is wrong because the hydrogen ends up in water, still at +1. Option Both [[Fe^2+]] and [[MnO4^-]] are oxidised is wrong because one substance must be reduced.
""", "Pages 388-392")

calc("medium", A, "25.0 $\\text{cm}^3$ of sodium hydroxide needs 30.0 $\\text{cm}^3$ of 0.10 $\\text{mol/dm}^3$ [[H2SO4]]. What is the concentration of the sodium hydroxide in $\\text{g/dm}^3$? (H = 1, O = 16, Na = 23)",
     "$9.6\\text{ g/dm}^3$", ["$4.8\\text{ g/dm}^3$", "$2.4\\text{ g/dm}^3$", "$8.0\\text{ g/dm}^3$"], "C", r"""
Moles of acid $= \dfrac{0.10 \times 30.0}{1{,}000} = 0.003$, so moles of alkali $= 2 \times 0.003 = 0.006$.

Concentration $= \dfrac{0.006 \times 1{,}000}{25.0} = 0.24\text{ mol/dm}^3$

$0.24 \times 40 = 9.6\text{ g/dm}^3$

Option $4.8\text{ g/dm}^3$ uses a ratio of 1 : 1. Option $2.4\text{ g/dm}^3$ divides by 2 instead of multiplying. Option $8.0\text{ g/dm}^3$ divides by 30.0 $\text{cm}^3$ instead of 25.0 $\text{cm}^3$.
""", Q(conc(2 * n("0.1", 30), 25) * Mr("NaOH"), "g/dm^3"), [Q(conc(n("0.1", 30), 25) * Mr("NaOH"), "g/dm^3"), Q(conc(n("0.1", 30) / 2, 25) * Mr("NaOH"), "g/dm^3"), Q(conc(2 * n("0.1", 30), 30) * Mr("NaOH"), "g/dm^3")])

# ======================= HARD =======================
_fe = 10 * 5 * n("0.02", 24) * Mr("Fe")
calc("hard", R, "1.40 g of iron wire is dissolved in dilute acid to give iron (II) ions, and made up to 250 $\\text{cm}^3$. 25.0 $\\text{cm}^3$ of this needs 24.0 $\\text{cm}^3$ of 0.020 $\\text{mol/dm}^3$ [[KMnO4]]. What is the percentage of **iron** in the wire? One mole of [[MnO4^-]] reacts with 5 moles of [[Fe^2+]]. (Fe = 56)",
     "96%", ["9.6%", "19.2%", "4%"], "D", r"""
Moles of $\mathrm{MnO_4^-} = \dfrac{0.020 \times 24.0}{1{,}000} = 0.00048$

Moles of $\mathrm{Fe^{2+}}$ in 25.0 $\text{cm}^3 = 5 \times 0.00048 = 0.0024$, so there is 0.024 mol in 250 $\text{cm}^3$.

Mass of iron $= 0.024 \times 56 = 1.344$ g, and $\dfrac{1.344}{1.40} \times 100 = 96\%$.

Option 9.6% forgets that only one tenth of the solution was used. Option 19.2% uses a ratio of 1 : 1. Option 4% is the percentage of impurities.
""", Q(_fe / F("1.4") * 100, "%"), [Q(_fe / F("14") * 100, "%"), Q(_fe / 5 / F("1.4") * 100, "%"), Q(100 - _fe / F("1.4") * 100, "%")])

_mr = F("6.95") / (10 * 5 * n("0.02", 25))
calc("hard", R, "6.95 g of hydrated iron (II) tetraoxosulphate (VI), $\\mathrm{FeSO_4 \\cdot xH_2O}$, is dissolved to make 250 $\\text{cm}^3$ of solution. 25.0 $\\text{cm}^3$ of this needs 25.0 $\\text{cm}^3$ of 0.020 $\\text{mol/dm}^3$ [[KMnO4]]. What is **x**? One mole of [[MnO4^-]] reacts with 5 moles of [[Fe^2+]]. (H = 1, O = 16, S = 32, Fe = 56)",
     "7", ["5", "126", "10"], "A", r"""
Moles of $\mathrm{Fe^{2+}}$ in 25.0 $\text{cm}^3 = 5 \times \dfrac{0.020 \times 25.0}{1{,}000} = 0.0025$, so there is 0.025 mol in 250 $\text{cm}^3$.

Molar mass $= \dfrac{6.95}{0.025} = 278$ g/mol

$278 - 152 = 126$, and $\dfrac{126}{18} = 7$.

Option 5 is the value for copper (II) tetraoxosulphate (VI) crystals. Option 126 is the mass of water in one mole, not the number of moles. Option 10 is the value for washing soda.
""", (_mr - Mr("FeSO4")) / 18, [5, _mr - Mr("FeSO4"), 10])

calc("hard", R, "Excess potassium iodide is added to 25.0 $\\text{cm}^3$ of a copper (II) solution. The iodine set free needs 20.0 $\\text{cm}^3$ of 0.10 $\\text{mol/dm}^3$ sodium thiosulphate. What is the concentration of the **copper (II)** ions?\n\n[[2Cu^2+ + 4I^- -> 2CuI + I2]]\n\n" + TH,
     "$0.08\\text{ mol/dm}^3$", ["$0.04\\text{ mol/dm}^3$", "$0.16\\text{ mol/dm}^3$", "$0.10\\text{ mol/dm}^3$"], "B", r"""
2 moles of $\mathrm{Cu^{2+}}$ give 1 mole of $\mathrm{I_2}$, which needs 2 moles of thiosulphate. So the ratio of $\mathrm{Cu^{2+}}$ to thiosulphate is **1 : 1**.

Moles of $\mathrm{Cu^{2+}} = \dfrac{0.10 \times 20.0}{1{,}000} = 0.002$

Concentration $= \dfrac{0.002 \times 1{,}000}{25.0} = 0.08\text{ mol/dm}^3$

Option $0.04\text{ mol/dm}^3$ is found if one mole of copper (II) gives one mole of iodine. Option $0.16\text{ mol/dm}^3$ doubles instead. Option $0.10\text{ mol/dm}^3$ is the concentration of the thiosulphate.
""", M(conc(n("0.1", 20), 25)), [M(conc(n("0.1", 20) / 2, 25)), M(conc(2 * n("0.1", 20), 25)), M(F("0.1"))])

calc("hard", R, "[[Cr2O7^2- + 14H^+ + 6Fe^2+ -> 2Cr^3+ + 6Fe^3+ + 7H2O]]\n\nWhat volume of 0.025 $\\text{mol/dm}^3$ potassium heptaoxodichromate (VI) reacts with 25.0 $\\text{cm}^3$ of 0.12 $\\text{mol/dm}^3$ iron (II) solution?",
     "$20.0\\text{ cm}^3$", ["$120\\text{ cm}^3$", "$24.0\\text{ cm}^3$", "$5.2\\text{ cm}^3$"], "C", r"""
Moles of $\mathrm{Fe^{2+}} = \dfrac{0.12 \times 25.0}{1{,}000} = 0.003$

Moles of $\mathrm{Cr_2O_7^{2-}} = \dfrac{0.003}{6} = 0.0005$

Volume $= \dfrac{0.0005 \times 1{,}000}{0.025} = 20.0\text{ cm}^3$

Option $120\text{ cm}^3$ uses a ratio of 1 : 1. Option $24.0\text{ cm}^3$ divides by 5, the ratio for potassium tetraoxomanganate (VII). Option $5.2\text{ cm}^3$ has the two concentrations the wrong way round and uses a ratio of 1 : 1.
""", Q(n("0.12", 25) / 6 * 1000 / F("0.025"), "cm^3"), [Q(n("0.12", 25) * 1000 / F("0.025"), "cm^3"), Q(n("0.12", 25) / 5 * 1000 / F("0.025"), "cm^3"), Q(F("0.025") * 25 / F("0.12"), "cm^3")], rounded=True)

_ratio = n("0.05", 20) / n("0.02", 20)
calc("hard", R, "20.0 $\\text{cm}^3$ of 0.020 $\\text{mol/dm}^3$ [[MnO4^-]] reacts exactly with 20.0 $\\text{cm}^3$ of a 0.050 $\\text{mol/dm}^3$ solution of a reducing agent X. Each [[MnO4^-]] ion gains 5 electrons. How many electrons does each particle of **X** lose?",
     "2", ["1", "5", "10"], "D", r"""
Moles of $\mathrm{MnO_4^-} = 0.0004$, so moles of electrons gained $= 5 \times 0.0004 = 0.002$.

Moles of X $= 0.001$, so each particle loses $\dfrac{0.002}{0.001} = 2$ electrons.

Option 1 is the number for iron (II) ions. Option 5 is the number that each $\mathrm{MnO_4^-}$ ion gains. Option 10 is the total number in the equation, for 2 ions of $\mathrm{MnO_4^-}$ and 5 particles of X.
""", 5 / _ratio, [1, 5, 2 * 5])

idea("hard", A, "There is an **air bubble** in the tip of the burette at the start of a titration, and it comes out during the titration. The acid in the burette has a known concentration. What is the effect on the result for the alkali?",
     "The concentration of the alkali comes out too high", ["The concentration of the alkali comes out too low", "There is no effect", "The alkali turns into an acid"], "A", r"""
Some acid only fills the space left by the bubble. The burette shows **more** acid than really reached the flask, so the alkali seems to be more concentrated.

Option The concentration of the alkali comes out too low would need a titre that is too small. Option There is no effect is wrong because the reading is changed. Option The alkali turns into an acid is not possible.
""", "WAEC syllabus, 9.0 (acid-base titration)")

idea("hard", R, "An iron (II) solution of known concentration is left in an **open** beaker for a day. It then needs less potassium tetraoxomanganate (VII) than expected. Why?",
     "Air has oxidised some iron (II) ions to iron (III) ions", ["Air has reduced some iron (II) ions to iron", "The solution has become more concentrated", "Some potassium tetraoxomanganate (VII) has turned back to purple"], "B", r"""
Only **iron (II)** ions react with [[MnO4^-]]. Oxygen in the air slowly changes them to iron (III), so fewer are left.

Option Air has reduced some iron (II) ions to iron is wrong because air oxidises. Option The solution has become more concentrated would make the titre bigger. Option Some potassium tetraoxomanganate (VII) has turned back to purple does not happen in the beaker, because none has been added yet.
""", "WAEC syllabus, practical chemistry")

paper.write(sys.argv[1])
