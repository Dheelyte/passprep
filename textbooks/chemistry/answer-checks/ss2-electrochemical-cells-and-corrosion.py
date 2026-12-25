r"""SS2 Electrochemical cells and corrosion questions (Essential Chemistry, Chapter 25, pages 412-423; Chapter 16, pages 281-282).

Original questions that follow the book. None copy its examples or exercises.

Checks: see chem.py.
Usage: python3 ss2-electrochemical-cells-and-corrosion.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chem import *

paper = Paper("Electrolysis and Electrochemical Cells")
calc, idea = paper.calc, paper.idea
C, K = "Electrode potentials and cells", "Corrosion of metals"
V = lambda v: Q(v, "V")
E0 = {k: F(v) for k, v in dict(Mg="-2.37", Al="-1.66", Zn="-0.76", Fe="-0.44", Ni="-0.25", Sn="-0.14", Pb="-0.13", Cu="0.34", Ag="0.80").items()}
emf = lambda left, right: V(E0[right] - E0[left])

# ======================= EASY =======================
idea("easy", C, "What energy change takes place in a torch **battery** when the torch is on?",
     "Chemical energy to electrical energy", ["Electrical energy to chemical energy", "Heat energy to chemical energy", "Light energy to electrical energy"], "A", r"""
The chemicals inside the cell react and push electrons round the circuit.

Option Electrical energy to chemical energy happens in electrolysis, or when a battery is being charged. Option Heat energy to chemical energy is not what a battery does. Option Light energy to electrical energy happens in a solar cell.
""", "Page 416")

idea("easy", K, "What two things does iron need in order to **rust**?",
     "Oxygen and water", ["Nitrogen and water", "Oxygen and oil", "Carbon (IV) oxide and light"], "B", r"""
Rust is hydrated iron (III) oxide, so both **oxygen** and **water** are needed.

Option Nitrogen and water is wrong because nitrogen does not take part. Option Oxygen and oil is wrong because oil keeps water away. Option Carbon (IV) oxide and light are used by green plants.
""", "Page 281")

idea("easy", K, "Coating iron sheets with **zinc** to stop rusting is called what?",
     "Galvanising", ["Vulcanising", "Electrolysis", "Tempering"], "C", r"""
**Galvanised** iron is used for roofing sheets and buckets.

Option Vulcanising is heating rubber with sulphur. Option Electrolysis is breaking down a compound with electricity. Option Tempering is heating steel to make it less brittle.
""", "Page 282")

idea("easy", C, "Which of these cells can be **recharged**?",
     "Lead-acid accumulator", ["Dry Leclanché cell", "Daniell cell", "Zinc-carbon torch cell"], "D", r"""
The **lead-acid accumulator** in a car is a secondary cell. Passing a current through it the other way brings back its chemicals.

Option Dry Leclanché cell is a primary cell, which is thrown away when it runs down. Option Daniell cell is also a primary cell. Option Zinc-carbon torch cell is another name for the dry Leclanché cell.
""", "Pages 417-419")

idea("easy", C, "In the zinc and copper cell, which metal is the **negative** electrode?",
     "Zinc", ["Copper", "Both of them", "Neither of them"], "A", r"""
**Zinc** is more reactive than copper. It gives up electrons and becomes the negative electrode:

[[Zn -> Zn^2+ + 2e^-]]

Option Copper is the positive electrode, where copper ions take electrons. Option Both of them would give no voltage. Option Neither of them is wrong because a cell must have a negative side.
""", "Page 416")

idea("easy", K, "Which method is best for keeping a **bicycle chain** from rusting?",
     "Oiling it", ["Washing it with salt water", "Painting it", "Leaving it in the rain"], "B", r"""
**Oil** keeps out water and air, and it also lets the chain move easily.

Option Washing it with salt water makes rusting faster. Option Painting it would come off as the parts rub together. Option Leaving it in the rain gives it the water it needs to rust.
""", "Page 282")

idea("easy", C, "What is the value of the standard electrode potential of **hydrogen**?",
     r"$0.00\text{ V}$", [r"$1.00\text{ V}$", r"$0.34\text{ V}$", r"$1.10\text{ V}$"], "C", r"""
The hydrogen electrode is the **standard** that others are compared with, so its value is taken as zero.

Option $1.00\text{ V}$ mixes up the voltage with the 1 $\text{mol/dm}^3$ acid that is used. Option $0.34\text{ V}$ is the value for copper. Option $1.10\text{ V}$ is the voltage of a zinc and copper cell.
""", "Pages 413-414")

idea("easy", K, "Which metal **corrodes least** in air?",
     "Gold", ["Iron", "Zinc", "Calcium"], "D", r"""
**Gold** is at the bottom of the activity series, so it stays shiny for a very long time.

Option Iron rusts in moist air. Option Zinc slowly forms a dull coat of its oxide and trioxocarbonate (IV). Option Calcium reacts quickly with air and water.
""", "Pages 281 and 291")

# ======================= MEDIUM =======================
calc("medium", C, "The standard electrode potentials are: [[Zn^2+]]/Zn = -0.76 V and [[Cu^2+]]/Cu = +0.34 V. What is the **e.m.f.** of a cell made from these two?",
     r"$1.10\text{ V}$", [r"$0.42\text{ V}$", r"$0.34\text{ V}$", r"$0.76\text{ V}$"], "A", r"""
$E = E_{\text{right}} - E_{\text{left}} = 0.34 - (-0.76) = 1.10$ V

Option $0.42\text{ V}$ takes 0.34 from 0.76 and loses the minus sign. Option $0.34\text{ V}$ is the value for copper only. Option $0.76\text{ V}$ is the value for zinc only.
""", emf("Zn", "Cu"), [V(F("0.42")), V(F("0.34")), V(F("0.76"))])

idea("medium", C, "What is the job of the **salt bridge** in a cell?",
     "It lets ions move and completes the circuit", ["It carries electrons from one solution to the other", "It heats the two solutions", "It supplies the metal for the electrodes"], "B", r"""
As the cell works, charge would build up in the two solutions. **Ions** from the salt bridge keep each solution neutral.

Option It carries electrons from one solution to the other is wrong because electrons travel in the wire. Option It heats the two solutions is wrong because no heating is needed. Option It supplies the metal for the electrodes is wrong because it contains a salt solution, not a metal.
""", "Page 416")

idea("medium", C, "Which is the correct **cell diagram** for a cell in which this reaction takes place?\n\n[[Fe + Cu^2+ -> Fe^2+ + Cu]]",
     r"$\mathrm{Fe/Fe^{2+}//Cu^{2+}/Cu}$", [r"$\mathrm{Cu/Cu^{2+}//Fe^{2+}/Fe}$", r"$\mathrm{Fe^{2+}/Fe//Cu/Cu^{2+}}$", r"$\mathrm{Fe/Cu//Fe^{2+}/Cu^{2+}}$"], "C", r"""
The electrode where **oxidation** happens is written on the left. Iron is oxidised: [[Fe -> Fe^2+ + 2e^-]]. Copper (II) ions are reduced on the right.

Option $\mathrm{Cu/Cu^{2+}//Fe^{2+}/Fe}$ is for the reverse reaction. Option $\mathrm{Fe^{2+}/Fe//Cu/Cu^{2+}}$ has each half-cell written backwards. Option $\mathrm{Fe/Cu//Fe^{2+}/Cu^{2+}}$ does not keep each metal with its own ion.
""", "Page 418")

idea("medium", K, "An iron ship has blocks of **zinc** fixed to its hull. How do they protect the iron?",
     "Zinc is more reactive, so it corrodes instead of the iron", ["Zinc is less reactive, so it does not corrode", "Zinc covers the whole hull and keeps out water", "Zinc turns the rust back into iron ore"], "D", r"""
Zinc gives up electrons more easily than iron, so it is used up **first**. This is called sacrificial protection. The blocks must be replaced from time to time.

Option Zinc is less reactive, so it does not corrode is wrong because zinc is above iron in the series. Option Zinc covers the whole hull and keeps out water is wrong because only a few blocks are used. Option Zinc turns the rust back into iron ore is wrong because it stops the rust from forming.
""", "Page 282")

idea("medium", C, "In a zinc and copper cell, what happens to the **mass** of the two metals as it works?",
     "The zinc gets lighter and the copper gets heavier", ["The zinc gets heavier and the copper gets lighter", "Both get lighter", "Both stay the same"], "A", r"""
Zinc: [[Zn -> Zn^2+ + 2e^-]], so the metal **dissolves**.

Copper: [[Cu^2+ + 2e^- -> Cu]], so new metal is **deposited**.

Option The zinc gets heavier and the copper gets lighter is the opposite. Option Both get lighter is wrong because copper is deposited. Option Both stay the same is wrong because the reaction uses up zinc.
""", "Page 416")

idea("medium", C, "Which metal in this list is the **strongest reducing agent**? The standard electrode potentials are: Mg = -2.37 V, Fe = -0.44 V, Pb = -0.13 V, Ag = +0.80 V.",
     "Mg", ["Fe", "Pb", "Ag"], "B", r"""
The more **negative** the value, the more easily the metal gives up electrons.

Option Fe has a negative value, but it is much smaller in size than that of magnesium. Option Pb is only slightly negative. Option Ag is positive, so silver holds its electrons best and is the weakest reducing agent.
""", "Page 414")

idea("medium", K, "Four iron nails are kept in different conditions. Which nail rusts **fastest**?",
     "One half covered in sea water", ["One in boiled water under a layer of oil", "One in dry air", "One coated with grease"], "C", r"""
It has air and water, and the dissolved **salt** helps the current of ions that makes rusting go faster.

Option One in boiled water under a layer of oil has almost no oxygen. Option One in dry air has no water. Option One coated with grease is kept away from both air and water.
""", "Pages 281-282")

idea("medium", C, "In a dry **Leclanché** cell, what is the zinc container used for?",
     "It is the negative electrode", ["It is the positive electrode", "It is the electrolyte", "It removes hydrogen"], "D", r"""
The zinc gives up electrons and is slowly used up: [[Zn -> Zn^2+ + 2e^-]]. This is why old cells leak.

Option It is the positive electrode describes the carbon rod. Option It is the electrolyte describes the ammonium chloride paste. Option It removes hydrogen is the job of the manganese (IV) oxide.
""", "Page 418")

idea("medium", K, "Aluminium is above iron in the activity series, but aluminium pans do not wear away in moist air as iron does. Why?",
     "Its oxide forms a thin layer that sticks and protects the metal", ["Aluminium does not react with oxygen", "Aluminium oxide falls off in flakes", "Aluminium is always painted"], "A", r"""
The oxide layer is **tough and has no holes**, so air and water can't reach the metal below. Rust on iron is loose and falls off.

Option Aluminium does not react with oxygen is wrong because the layer is its oxide. Option Aluminium oxide falls off in flakes is what rust does. Option Aluminium is always painted is wrong because cooking pans are not painted.
""", "Pages 281-282; WAEC syllabus")

calc("medium", C, "The standard electrode potentials are: [[Mg^2+]]/Mg = -2.37 V and [[Zn^2+]]/Zn = -0.76 V. What is the **e.m.f.** of a magnesium and zinc cell?",
     r"$1.61\text{ V}$", [r"$3.13\text{ V}$", r"$2.37\text{ V}$", r"$0.76\text{ V}$"], "B", r"""
Magnesium is more negative, so it is on the left.

$E = -0.76 - (-2.37) = 1.61$ V

Option $3.13\text{ V}$ adds the two numbers. Option $2.37\text{ V}$ is the size of the value for magnesium only. Option $0.76\text{ V}$ is the size of the value for zinc only.
""", emf("Mg", "Zn"), [V(F("3.13")), V(F("2.37")), V(F("0.76"))])

idea("medium", C, "What is used as the **electrolyte** in a lead-acid accumulator?",
     "Dilute tetraoxosulphate (VI) acid", ["Ammonium chloride paste", "Copper (II) tetraoxosulphate (VI) solution", "Sodium hydroxide solution"], "C", r"""
The plates are lead and lead (IV) oxide, and they stand in **dilute tetraoxosulphate (VI) acid**.

Option Ammonium chloride paste is used in the dry Leclanché cell. Option Copper (II) tetraoxosulphate (VI) solution is used in the Daniell cell. Option Sodium hydroxide solution is not used in this battery.
""", "Page 418")

# ======================= HARD =======================
idea("hard", C, "The standard electrode potentials are: [[Ni^2+]]/Ni = -0.25 V, [[Sn^2+]]/Sn = -0.14 V and [[Ag^+]]/Ag = +0.80 V. Which reaction happens **by itself**?",
     "[[Ni + 2Ag^+ -> Ni^2+ + 2Ag]]", ["[[2Ag + Ni^2+ -> 2Ag^+ + Ni]]", "[[Sn + Ni^2+ -> Sn^2+ + Ni]]", "[[2Ag + Sn^2+ -> 2Ag^+ + Sn]]"], "D", r"""
The metal with the more negative value gives electrons to the ion of the other one. For nickel and silver, $E = 0.80 - (-0.25) = +1.05$ V. A **positive** e.m.f. means that the reaction can go.

Option [[2Ag + Ni^2+ -> 2Ag^+ + Ni]] has an e.m.f. of -1.05 V. Option [[Sn + Ni^2+ -> Sn^2+ + Ni]] has an e.m.f. of $-0.25 - (-0.14) = -0.11$ V. Option [[2Ag + Sn^2+ -> 2Ag^+ + Sn]] has an e.m.f. of -0.94 V.
""", "Pages 414-416")

calc("hard", C, "The e.m.f. of the cell $\\mathrm{X/X^{2+}//Ag^+/Ag}$ is 1.24 V. The standard electrode potential of silver is +0.80 V. What is the standard electrode potential of **X**?",
     r"$-0.44\text{ V}$", [r"$2.04\text{ V}$", r"$0.44\text{ V}$", r"$-2.04\text{ V}$"], "A", r"""
$E_{\text{cell}} = E_{\text{right}} - E_{\text{left}}$

$1.24 = 0.80 - E_X$

$E_X = 0.80 - 1.24 = -0.44$ V

This is the value for iron.

Option $2.04\text{ V}$ adds the two numbers. Option $0.44\text{ V}$ has the wrong sign. Option $-2.04\text{ V}$ adds them and then changes the sign.
""", V(F("0.80") - F("1.24")), [V(F("2.04")), V(F("0.44")), V(F("-2.04"))])

idea("hard", K, "A tin can is made of iron coated with **tin**. When the coat is scratched, the iron rusts faster than iron with no coat. Why?",
     "Iron is more reactive than tin, so iron gives up the electrons", ["Tin is more reactive than iron, so tin gives up the electrons", "Tin lets more oxygen dissolve in the iron", "Tin turns into iron when it is scratched"], "B", r"""
With water, the two metals form a small cell. Iron is **more reactive**, so it is the metal that is eaten away. With a zinc coat, it is the zinc that corrodes.

Option Tin is more reactive than iron, so tin gives up the electrons is true of zinc, not of tin. Option Tin lets more oxygen dissolve in the iron is wrong because oxygen does not dissolve in solid iron. Option Tin turns into iron when it is scratched is wrong because one element can't change into another.
""", "Pages 281-282 and 414")

calc("hard", C, "The standard electrode potentials are: Mg = -2.37 V, Zn = -0.76 V, Fe = -0.44 V and Cu = +0.34 V. Which pair of metals gives the cell with the **largest** e.m.f.?",
     "Mg and Cu", ["Zn and Cu", "Mg and Fe", "Fe and Cu"], "C", r"""
Choose the two values that are **furthest apart**: $0.34 - (-2.37) = 2.71$ V.

Option Zn and Cu give 1.10 V. Option Mg and Fe give 1.93 V. Option Fe and Cu give only 0.78 V.
""", " and ".join(max([("Zn", "Cu"), ("Mg", "Fe"), ("Fe", "Cu"), ("Mg", "Cu")], key=lambda p: E0[p[1]] - E0[p[0]])), ["Zn and Cu", "Mg and Fe", "Fe and Cu"])

idea("hard", C, "When a **lead-acid** battery gives out current, the acid becomes less concentrated. Why?\n\n[[Pb + PbO2 + 2H2SO4 -> 2PbSO4 + 2H2O]]",
     "Acid is used up and water is formed", ["Acid evaporates from the battery", "Lead dissolves and dilutes the acid", "Hydrogen gas pushes the acid out"], "D", r"""
The equation shows that [[H2SO4]] is a reactant and that **water** is a product. A mechanic can check how much charge is left by measuring the density of the acid.

Option Acid evaporates from the battery is wrong because this acid has a very high boiling point. Option Lead dissolves and dilutes the acid is wrong because the lead becomes solid lead (II) tetraoxosulphate (VI). Option Hydrogen gas pushes the acid out is wrong because hydrogen is not in this equation.
""", "Pages 418-420")

idea("hard", K, "In the rusting of iron, one part of the metal acts as the anode. Which half-equation shows what happens to the iron **there**?",
     "[[Fe -> Fe^2+ + 2e^-]]", ["[[Fe^2+ + 2e^- -> Fe]]", "[[O2 + 2H2O + 4e^- -> 4OH^-]]", "[[Fe^3+ + e^- -> Fe^2+]]"], "A", r"""
Oxidation takes place at the anode, so iron atoms **lose electrons**. The iron (II) ions are later oxidised to iron (III) and form rust.

Option [[Fe^2+ + 2e^- -> Fe]] is a reduction and would make iron, not remove it. Option [[O2 + 2H2O + 4e^- -> 4OH^-]] does happen in rusting, but at the cathode, and it is oxygen that changes. Option [[Fe^3+ + e^- -> Fe^2+]] is also a reduction.
""", "Pages 281 and 416; WAEC syllabus")

idea("hard", C, "How does an **electrolytic** cell differ from an **electrochemical** cell?",
     "An electrolytic cell uses electricity, but an electrochemical cell produces it", ["An electrolytic cell produces electricity, but an electrochemical cell uses it", "Oxidation happens at the cathode of an electrolytic cell only", "Only an electrochemical cell has electrodes"], "B", r"""
In an electrolytic cell, a **battery** forces a reaction to happen. In an electrochemical cell, a reaction that goes by itself drives the current.

Option An electrolytic cell produces electricity, but an electrochemical cell uses it is the wrong way round. Option Oxidation happens at the cathode of an electrolytic cell only is wrong because oxidation is always at the anode, in both kinds of cell. Option Only an electrochemical cell has electrodes is wrong because both kinds have two electrodes.
""", "Page 416")

paper.write(sys.argv[1])
