# SS1–SS3 Chemistry: syllabus and questions

`chemistry-syllabus-ss1-ss3.csv` is the topic list (23 main topics, 117 subtopics), in the format of `/admin/import` (Syllabus). Import it before the questions.

## Where it came from

| File | What it is | Used for |
|---|---|---|
| `Essential chemistry.pdf` | Textbook by I. A. Odesina (Tonad, 8th edition, 2018). Pages 1–30 print the Federal Ministry of Education curriculum for SS1–SS3 | Class levels; what each chapter covers |
| `waec-chemistry-syllabus.pdf` | WAEC Chemistry syllabus, 40 pages (from myschoolgist.com). Section A is for everyone and Section C is for Nigeria. Section B is for Ghana only, so it isn't used | Topics; WAEC and NECO tags |
| `jamb-utme-chemistry-syllabus.pdf` | JAMB UTME Chemistry syllabus, 18 topics (from myschoolgist.com) | JAMB tags and JAMB-only topics |

- **NECO:** tagged the same as WAEC, as for Mathematics and Physics.
- **JAMB only:** Entropy and free energy; Suspensions and colloids; Alkanals and alkanones; Nuclear Chemistry (all three subtopics). WAEC has nuclear chemistry only in the Ghana section.
- **WAEC and NECO only:** Chemistry and the scientific method; Measurements and SI units; Types of chemical reactions; Types of solids and their properties; Redox titration.
- **Class levels:** from the curriculum and the book's three parts. Where they put a topic in different years, it has both.
- **Left out:** topics in the book that neither exam syllabus lists for Nigeria: phosphorus, silicon, lead and zinc as separate topics, hybridisation, buffer solutions, quantum numbers, and ethical, legal and social issues.
- **Existing topic:** "Atomic Structure" keeps its name, so the import updates it instead of adding a second one.
- **PDFs:** not in git. They are third-party copies.

## The textbook scan

Every page number from 1 to 672 was checked. **Book pages 136 and 137 are missing** (the end of section 7.5, Salts), and page 151 is there twice. In the printed curriculum, page 27 repeats page 26, so SS3 topic 5 isn't shown; Chapter 32, Ethical, legal and social issues, is probably that topic.

| Part | Chapters | Book pages | PDF page = |
|---|---|---|---|
| Curriculum | – | 1–30 | book page + 15 |
| Book 1 (SS1) | 1–9 | 31–176 | book page + 15 up to 135; + 13 for 138–151; + 14 from 152 |
| Book 2 (SS2) | 10–26 | 177–469 | book page + 14 |
| Book 3 (SS3) | 27–35 | 470–649 | book page + 14 |
| Revision note, tables and answers | – | 650–672 | book page + 14 |

## Question files

All three classes are complete: 49 files, 1,274 questions (SS1: 13 files, 338 questions; SS2: 20 files, 520 questions; SS3: 16 files, 416 questions). The questions follow the chapters of Essential Chemistry, but they are original. Every subtopic has questions. Corrosion of metals is tagged SS2 and SS3; its questions are in the SS2 files. The book's chapters on phosphorus and silicon (22 and 23) and on ethical, legal and social issues (32) are left out, because neither exam syllabus lists them for Nigeria.

| File | Subtopics | Questions | Source |
|---|---|---|---|
| `questions-ss1-introduction-and-chemical-industries.csv` | Chemical industries and biotechnology (18), Chemistry and the scientific method (8) | 26 | Book 1, Chapters 1 and 9; WAEC syllabus for biotechnology |
| `questions-ss1-separation-of-mixtures.csv` | Separation techniques (16), Elements, compounds and mixtures (4), Pure and impure substances (4), Physical and chemical changes (2) | 26 | Book 1, Chapter 2 |
| `questions-ss1-atomic-structure.csv` | Atoms, molecules and ions (7), Atomic number, mass number and isotopes (7), Models of the atom (5), Electron configuration (4), Relative atomic and molecular mass (3) | 26 | Book 1, sections 3.1–3.8 |
| `questions-ss1-relative-masses-and-formulae.csv` | Relative atomic and molecular mass (6), Empirical and molecular formulae (6), Chemical symbols and formulae (5), Naming inorganic compounds (5), Oxidation numbers (4) | 26 | Book 1, sections 3.9–3.11 and 4.1–4.6 |
| `questions-ss1-laws-of-combination-and-equations.csv` | Chemical equations (9), Reacting masses and volumes (9), Laws of chemical combination (8) | 26 | Book 1, sections 4.7–4.10 |
| `questions-ss1-chemical-bonding.csv` | Covalent and coordinate bonding (8), Periodic law, groups and periods (6), Ionic bonding (5), Metallic bonding (4), Hydrogen bonds and van der Waals forces (3) | 26 | Book 1, Chapter 5 |
| `questions-ss1-kinetic-theory-and-changes-of-state.csv` | Changes of state and vapour pressure (17), Kinetic theory of matter (9) | 26 | Book 1, sections 6.1–6.4 |
| `questions-ss1-gas-laws.csv` | Boyle's law and Charles' law (11), General and ideal gas equations (8), Dalton's law of partial pressures (7) | 26 | Book 1, sections 6.5–6.9 |
| `questions-ss1-mole-and-gas-volumes.csv` | The mole and Avogadro's constant (8), Molar volume and vapour density (6), Diffusion and Graham's law (6), Gay-Lussac's law and Avogadro's law (6) | 26 | Book 1, sections 3.10 and 6.10–6.14 |
| `questions-ss1-acids-and-bases.csv` | Properties of acids and bases (14), pH and indicators (8), Strong and weak acids and bases (4) | 26 | Book 1, sections 7.1–7.4; JAMB syllabus for pH calculations |
| `questions-ss1-salts.csv` | Types and preparation of salts (17), Water of crystallisation, deliquescence and efflorescence (9) | 26 | Book 1, sections 7.5–7.7; WAEC syllabus for the missing pages 136–137 |
| `questions-ss1-carbon-and-fuel-gases.csv` | Allotropes of carbon (14), Coal, coke and fuel gases (12) | 26 | Book 1, sections 8.1–8.6 |
| `questions-ss1-oxides-of-carbon-and-trioxocarbonates.csv` | Oxides of carbon (14), Trioxocarbonate (IV) salts (12) | 26 | Book 1, sections 8.7–8.9 |
| `questions-ss2-periodic-table.csv` | Families of elements (10), Trends in the periodic table (10), Periodic law, groups and periods (6) | 26 | Book 2, pages 178–187 |
| `questions-ss2-rates-of-reaction.csv` | Factors affecting rate of reaction (18), Collision theory and activation energy (8) | 26 | Book 2, pages 190–198 |
| `questions-ss2-energy-and-chemical-reactions.csv` | Heats of reaction (15), Entropy and free energy (6), Exothermic and endothermic reactions (5) | 26 | Book 2, pages 201–213 |
| `questions-ss2-chemical-equilibrium.csv` | Reversible reactions and Le Chatelier's principle (16), Equilibrium constant (10) | 26 | Book 2, pages 216–224 |
| `questions-ss2-ph-and-hydrolysis-of-salts.csv` | pH and indicators (14), Hydrolysis of salts (6), Strong and weak acids and bases (6) | 26 | Book 2, pages 224–233 |
| `questions-ss2-reacting-masses-and-volumes.csv` | Reacting masses and volumes (12), Molar volume and vapour density (6), Measurements and SI units (4), The mole and Avogadro's constant (2), Empirical and molecular formulae (2) | 26 | Book 2, pages 237–247 |
| `questions-ss2-concentration-and-titration.csv` | Acid-base titration (16), Concentration of solutions (10) | 26 | Book 2, pages 247–257 |
| `questions-ss2-water-and-hardness.csv` | Hard and soft water (12), Composition and properties of water (6), Water and soil pollution (5), Water treatment (3) | 26 | Book 2, pages 258–266 |
| `questions-ss2-solutions-and-solubility.csv` | Solubility and solubility curves (20), Suspensions and colloids (6) | 26 | Book 2, pages 266–273 |
| `questions-ss2-air-and-air-pollution.csv` | Air and the noble gases (16), Air pollution (10) | 26 | Book 2, pages 277–285 |
| `questions-ss2-hydrogen-and-oxygen.csv` | Oxygen and oxides (15), Hydrogen (11) | 26 | Book 2, pages 288–304 |
| `questions-ss2-chlorine-and-the-halogens.csv` | Chlorine and the halogens (16), Hydrogen chloride and chlorides (10) | 26 | Book 2, pages 306–321 |
| `questions-ss2-nitrogen-and-its-compounds.csv` | Oxides of nitrogen and trioxonitrate (V) acid (12), Ammonia (9), Nitrogen and the nitrogen cycle (5) | 26 | Book 2, pages 325–342 |
| `questions-ss2-sulphur-and-its-compounds.csv` | Sulphur and its compounds (14), Tetraoxosulphate (VI) acid (12) | 26 | Book 2, pages 345–363 |
| `questions-ss2-types-of-reactions-and-redox.csv` | Oxidising and reducing agents (7), Redox reactions (5), Types of chemical reactions (5), Oxidation numbers (5), Balancing redox equations (4) | 26 | Book 2, pages 381–396 |
| `questions-ss2-electrolysis.csv` | Electrolytes and electrolysis (12), Faraday's laws of electrolysis (9), Uses of electrolysis (5) | 26 | Book 2, pages 398–412 |
| `questions-ss2-electrochemical-cells-and-corrosion.csv` | Electrode potentials and cells (17), Corrosion of metals (9) | 26 | Book 2, pages 281–282 and 412–423 |
| `questions-ss2-organic-naming-and-isomerism.csv` | Homologous series and naming organic compounds (19), Isomerism (7) | 26 | Book 2, pages 425–436 |
| `questions-ss2-hydrocarbons.csv` | Petroleum and natural gas (6), Alkenes (6), Alkynes (6), Alkanes (5), Benzene (3) | 26 | Book 2, pages 437–455 |
| `questions-ss2-alkanols.csv` | Alkanols (26) | 26 | Book 2, pages 455–461 |
| `questions-ss3-tests-for-ions-and-gases.csv` | Tests for cations (14), Tests for anions (7), Tests for gases (5) | 26 | Book 3, pages 471–474 |
| `questions-ss3-volumetric-analysis.csv` | Redox titration (22), Acid-base titration (4) | 26 | Book 3, pages 471–477; WAEC syllabus for redox titration |
| `questions-ss3-petroleum-and-polymers.csv` | Petroleum and natural gas (15), Synthetic polymers and plastics (11) | 26 | Book 3, pages 478–484 and 587–589; WAEC syllabus |
| `questions-ss3-metals-and-their-extraction.csv` | Properties and reactivity of metals (13), Extraction of metals (13) | 26 | Book 3, pages 486–489 |
| `questions-ss3-sodium-and-its-compounds.csv` | Sodium and its compounds (26) | 26 | Book 3, pages 489–501 |
| `questions-ss3-calcium-and-its-compounds.csv` | Calcium and its compounds (26) | 26 | Book 3, pages 501–510 |
| `questions-ss3-aluminium-and-tin.csv` | Aluminium (15), Tin (11) | 26 | Book 3, pages 513–523 |
| `questions-ss3-transition-metals-and-iron.csv` | Iron and steel (14), Transition metals (12) | 26 | Book 3, pages 531–544 and 552–553 |
| `questions-ss3-copper-and-alloys.csv` | Copper and its compounds (14), Alloys (12) | 26 | Book 3, pages 544–548 and 551–553 |
| `questions-ss3-alkanoic-acids-and-esters.csv` | Alkanoic acids (15), Alkanoates (esters) (11) | 26 | Book 3, pages 558–565 |
| `questions-ss3-fats-oils-soaps-and-detergents.csv` | Soaps and detergents (15), Fats and oils (11) | 26 | Book 3, pages 565–569; WAEC syllabus |
| `questions-ss3-alkanals-alkanones-and-amines.csv` | Alkanals and alkanones (15), Amines (11) | 26 | Book 3, pages 569–575 |
| `questions-ss3-carbohydrates-and-proteins.csv` | Carbohydrates (14), Proteins and amino acids (12) | 26 | Book 3, pages 577–587 |
| `questions-ss3-orbitals-and-electron-configuration.csv` | Orbitals (14), Electron configuration (7), Models of the atom (5) | 26 | Book 3, pages 600–612 |
| `questions-ss3-nuclear-chemistry.csv` | Nuclear reactions and their uses (10), Radioactivity and types of radiation (9), Half-life (7) | 26 | Book 3, pages 616–630 |
| `questions-ss3-shapes-of-molecules-and-solids.csv` | Shapes of molecules (13), Types of solids and their properties (13) | 26 | Book 3, pages 639–647 |

Each file has a script in `answer-checks/` that checks it and writes the CSV: `python3 answer-checks/<file>.py <out.csv>`. `answer-checks/chem.py` checks that every equation balances and works out relative masses, oxidation numbers, electron configurations and empirical formulas. It needs `../physics/answer-checks/` and `../mathematics/answer-checks/`.

Relative atomic masses are the usual school values (Cu = 64, Cl = 35.5). Names follow WAEC: tetraoxosulphate (VI) acid, trioxocarbonate (IV).

## Questions for a teacher to check

A script can't check facts and ideas, so these 978 (231 in SS1, 398 in SS2, 349 in SS3) were checked only by reading, then answered a second time with the options shuffled and the key hidden. Numbers are positions in the file.

### SS1

- Introduction and chemical industries: 1–9, 11–19, 21, 22, 24–26
- Separation of mixtures: 1–9, 11–18, 20, 21, 23–26
- Atomic structure: 1–3, 6–8, 11, 13, 14, 18, 19, 23, 24
- Relative masses and formulae: 1, 3, 5–8, 11, 15, 16, 18, 19, 24, 25
- Laws of combination and equations: 1–3, 5–7, 9, 10, 12, 14, 16, 19, 25
- Chemical bonding: 1, 3, 4, 6–13, 15–21, 23–26
- Kinetic theory and changes of state: 1–12, 14–24, 26
- Gas laws: 3, 5–8, 16
- Mole and gas volumes: 3, 5–7, 16, 17, 24, 25
- Acids and bases: 1–20, 22, 24–26
- Salts: 1–11, 13–15, 17–19, 21, 23, 24, 26
- Carbon and fuel gases: 1–10, 12–16, 18, 19, 22, 23, 25, 26
- Oxides of carbon and trioxocarbonates: 1–12, 14–17, 19, 20, 23, 26

### SS2

- Periodic table: 1–26
- Rates of reaction: 1–8, 10–19, 23, 24, 26
- Energy and chemical reactions: 1–8, 12–15, 18, 24
- Chemical equilibrium: 1–14, 17–19, 21, 23, 24, 26
- pH and hydrolysis of salts: 1, 3–6, 8, 11–15, 17–19, 23–26
- Reacting masses and volumes: 1, 7, 8, 15
- Concentration and titration: 2–4, 8, 13, 14, 17, 26
- Water and hardness: 1–20, 22–26
- Solutions and solubility: 1–8, 12–15, 17–19, 25, 26
- Air and air pollution: 1–8, 10–20, 23–26
- Hydrogen and oxygen: 1–16, 18–21, 23–26
- Chlorine and the halogens: 1–17, 19–22, 24–26
- Nitrogen and its compounds: 1–15, 17–20, 22, 23, 25, 26
- Sulphur and its compounds: 1–18, 20–22, 24–26
- Types of reactions and redox: 1–8, 10–12, 14, 15, 17, 19, 21, 22, 25, 26
- Electrolysis: 1–10, 13–16, 19, 25, 26
- Electrochemical cells and corrosion: 1–8, 10–17, 19, 20, 22, 24–26
- Organic naming and isomerism: 1–9, 11–17, 19–22, 24–26
- Hydrocarbons: 1–14, 16–19, 21, 22, 24, 26
- Alkanols: 1–14, 16–21, 23, 25, 26

Points to look at in SS2:

- The amount of carbon (IV) oxide in air is given as 0.04%, today's value. Older books, this one included, say 0.03%.
- Bond energies, heats of formation and electrode potentials are given in the questions as data.
- Sodium thiosulphate keeps its common name.

### SS3

- Tests for ions and gases: 1–26
- Volumetric analysis: 1–6, 8, 11, 14, 17, 18, 25, 26
- Petroleum and polymers: 1–19, 22, 23, 25, 26
- Metals and their extraction: 1–15, 17, 19, 20, 22, 23, 25, 26
- Sodium and its compounds: 1–12, 14–19, 22–24, 26
- Calcium and its compounds: 1–13, 15–19, 23–26
- Aluminium and tin: 1–18, 22, 23, 25, 26
- Transition metals and iron: 1–15, 17–20, 23, 25, 26
- Copper and alloys: 1–16, 18, 19, 21, 23, 25
- Alkanoic acids and esters: 1–18, 22–26
- Fats oils soaps and detergents: 1–19, 23–26
- Alkanals alkanones and amines: 1–23, 26
- Carbohydrates and proteins: 1–16, 18–20, 23, 24, 26
- Orbitals and electron configuration: 1, 2, 5–9, 11, 12, 15–21, 23, 25
- Nuclear chemistry: 1–10, 12–14, 16–20, 22, 24, 26
- Shapes of molecules and solids: 1–15, 17–26

Points to look at in SS3:

- The 4s sub-shell fills before 3d, but 4s electrons are lost first when an ion forms. Some school books don't say the second part.
- Bond angles are 109.5° (methane), 107° (ammonia) and 105° (water).
- Half-lives and melting points are given in the questions as data.
- Sodium peroxide and sodium thiosulphate keep their common names.

## Mistakes in the book (Book 1)

The questions use the correct chemistry, not these.

| Page | The book says | Correct |
|---|---|---|
| 34 | Rusting equations with Fe²⁻ and extra electrons | Iron forms Fe²⁺ |
| 39 | Graphite contains feldspar, quartz and mica | That is granite |
| 40 | A chemical change involves a change in total mass | Total mass is conserved |
| 45 | CuSO₄·5H₂O is copper (III) tetraoxosulphate (VI) | Copper (II) |
| 48 | Ice melts at 373 K | 273 K |
| 54 | NaCl and CaCl₂ are molecules | They are ionic, so they have formula units |
| 57 | The third shell holds up to 8 electrons | Up to 18, as page 89 says. The first 20 elements put only 8 there |
| 59 | Carbon is 88.9% carbon-12 and 11.1% carbon-14 | About 98.9% carbon-12 and 1.1% carbon-13. Carbon-14 is only a trace |
| 60 | CaCl₂ = 40 + 70 = 110 | 40 + 71 = 111, as page 61 uses |
| 60 | Al₂(SO₄)₃ is aluminium tetraoxosulphate (V) | (VI) |
| 69 | Sulphur is −4 or −6; nitrogen and phosphorus −5 | +4, +6 and +5 |
| 70 | Na⁻¹ in the steps for NaOH | Na⁺ |
| 75 | Pb(NO₃)₂ + KCl → PbCl₂ + KNO₃ | 2KCl and 2KNO₃ |
| 81 | FeSO₄ is iron (II) tetraoxosulphate (VII) | (VI) |
| 82 | Hg = 208 | 201 |
| 90 | The sodium ion is Na⁻ | Na⁺ |
| 113 | 2CO + O₂ → 2CO | 2CO₂ |
| 115 | 0.887 × 10²³ = 0.87 × 10²² | 8.87 × 10²² |
| 116 | T₁ = 237 K at s.t.p. | 273 K |
| 117 | V₂ = 100 cm³ | 1,000 cm³; the answer is right |
| 119 | (1.499)³ × 71 | (1.499)² × 71 |
| 141 | The drying agent table has cells in the wrong rows | Concentrated H₂SO₄ and P₂O₅ can't dry ammonia, and neither can CaCl₂ |
| 153 | C + H₂O → CO + H₂ + heat | It takes in heat, as the text below says |
| 161 | SO₂ and Na₂SO₃ in the glass equations | SiO₂ and Na₂SiO₃ |
| 163 | Hydrogen trioxocarbonates (IV) are soluble except those of potassium, sodium and ammonium | These three are soluble and can also be isolated as solids |

## Mistakes in the book (Book 2)

| Page | The book says | Correct |
|---|---|---|
| 184 | NO₂ is nitrogen (VI) oxide | Nitrogen (IV) oxide |
| 193 | Rate is plotted as the time taken | 1/time |
| 209 | Heat calculation uses 2,100 − 200 | 2,100 + 200 |
| 221 | An equilibrium constant can be negative | It is always positive; its logarithm can be negative |
| 222 | ln K = −2.303 log K | ln K = 2.303 log K |
| 223 | Haber process: −46.1 kJ for 2 moles of ammonia | About −92 kJ; −46 kJ is for 1 mole |
| 224 | Contact process: −395.7 kJ | About −197 kJ for 2SO₂ + O₂ → 2SO₃ |
| 225 | Heat of neutralisation is −13.7 kJ | −13.7 kcal, about −57 kJ |
| 227 | pH = −log(1/[H⁺]) | pH = log(1/[H⁺]) = −log[H⁺] |
| 242 | Cu = 635 | 63.5 |
| 248 | KCl = 64.5 | 74.5 |
| 251 | H₂SO₄ and KOH react 2 : 1 | 1 : 2 |
| 271 | The solubility of Ca(OH)₂ does not depend on temperature | It falls as the temperature rises |
| 283 | Neon is heavier than nitrogen | Neon (20) is lighter than nitrogen (28) |
| 300 | SO₂ + 2KOH → K₂SO₄ | K₂SO₃ + H₂O |
| 302 | PbSO₄ is lead (II) tetraoxosulphate (IV) | (VI) |
| 315 | Mg + 2HCl gives H₂O | H₂ |
| 319 | KI₃ is an iodate | It is potassium triiodide |
| 326 | The nitrogen molecule has a double bond | A triple bond |
| 327 | Ca₃N₂ + 6H₂O gives 3NH₃ | 2NH₃ |
| 329 | Melting and boiling points of ammonia are swapped | It melts at −78 °C and boils at −33 °C |
| 349 | S + HNO₃ is not balanced | S + 6HNO₃ → H₂SO₄ + 6NO₂ + 2H₂O |
| 353 | 2CuS + O₂ | 2CuS + 3O₂ |
| 354 | Chromium (II) forms from the heptaoxodichromate (VI) | Chromium (III) |
| 358 | CuSO₃ + HCl gives CaCl₂ | CuCl₂ |
| 386 | Iron and steam give iron (III) oxide | Fe₃O₄ |
| 395 | The final equation has 2NO₂ | 2NO |
| 415 | Copper electrode potential is 0.43 V | 0.34 V |
| 419 | PbO₂ is lead (VI) oxide | Lead (IV) oxide |
| 432 | Substituents are named "inorganic first" | In alphabetical order |
| 440 | Methane is denser than air | It is lighter (16 against about 29) |
| 451 | Silver tetraoxosulphate (VI) is AgSO₄ | Ag₂SO₄ |
| 454 | Benzene is saturated | It is unsaturated |
| 458 | Glucose → 2C₂H₅OH + CO₂ | 2CO₂ |

## Mistakes in the book (Book 3)

| Page | The book says | Correct |
|---|---|---|
| 472 | NO₂ turns iron (II) tetraoxosulphate (VI) solution blue | Dark brown |
| 473 | K₂CrO₄ is potassium tetraoxochlorate (VI) | Tetraoxochromate (VI) |
| 473 | Hexacyanoferrate (III) gives a brown solid with Cu²⁺ | Hexacyanoferrate (II) does |
| 474 | Ammonia turns lime water milky | Carbon (IV) oxide does |
| 483 | The octane scale uses n-pentane; C₁₆H₃₄ is a branched octane | n-Heptane; the branched octane is C₈H₁₈ |
| 489 | Mercury ore is H₂S | HgS |
| 494 | Pb + 4Na + C₂H₅Cl | 4C₂H₅Cl |
| 497 | NaPb(OH)₄ | Na₂Pb(OH)₄ |
| 499 | NaCO₃ | Na₂CO₃ |
| 509 | CaCl·5H₂O | CaCl₂·6H₂O |
| 512 | MgO + H₂SO₄ gives N₂O | H₂O |
| 514 | 4Al + 3Cl → Al₄C₃ | 4Al + 3C |
| 523 | PbS + 3O₂ → PbO + 2SO₂ | 2PbS + 3O₂ → 2PbO + 2SO₂ |
| 536 | Na + 3H₂ → 2NH₃ | N₂ + 3H₂ |
| 538 | 3Fe + 4H₂O → Fe₃O₄ + H₂ | 4H₂ |
| 541 | Fe₂SO₄ | FeSO₄ |
| 542 | Fe₂O₃ + 6H₂ → 2Fe + 3H₂O | 3H₂ |
| 542 | Iron (III) oxide is black and magnetic | It is reddish-brown; Fe₃O₄ is black and magnetic |
| 544 | Malachite is Cu₂S·CuS·FeS | CuCO₃·Cu(OH)₂ |
| 545 | Excess and limited chlorine are swapped for CuCl and CuCl₂ | Excess chlorine gives CuCl₂ |
| 545 | Cu + S → Cu₂S | 2Cu + S |
| 548 | 2ZnS + 3O₂ → 2ZnO + SO₂ | 2SO₂ |
| 551 | 2Zn(NO₃)₂ gives NO₂ | 4NO₂ |
| 563 | Soda lime and ethanoic acid give carbon (VI) oxide | Carbon (IV) oxide |
| 571 | Alkanals and alkanones have hydrogen bonds between their molecules | They don't. Their molecules are polar |
| 604 | Planck's constant is 6.6 × 10⁻³ J s | 6.6 × 10⁻³⁴ J s |
| 612 | Copper has an exactly half-full sub-shell | Its 3d sub-shell is full (3d¹⁰) |
| 625 | Cobalt-56 and one neutron give cobalt-60 | Cobalt-59 and one neutron |
| 625 | Uranium-239 gives out an electron shown with charge +1 | −1 |
| 643 | The figure shows the angle in water as 150° | About 105°, as the text says |
