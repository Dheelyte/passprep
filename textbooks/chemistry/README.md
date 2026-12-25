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

SS1 is complete: 13 files, 338 questions. SS2 and SS3 are not written yet. The questions follow the chapters of Essential Chemistry, but they are original. Three subtopics tagged SS1 and SS2 have no questions yet, because the book covers them in SS2: Composition and properties of water, Hard and soft water, and Water and soil pollution.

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

Each file has a script in `answer-checks/` that checks it and writes the CSV: `python3 answer-checks/<file>.py <out.csv>`. `answer-checks/chem.py` checks that every equation balances and works out relative masses, oxidation numbers, electron configurations and empirical formulas. It needs `../physics/answer-checks/` and `../mathematics/answer-checks/`.

Relative atomic masses are the usual school values (Cu = 64, Cl = 35.5). Names follow WAEC: tetraoxosulphate (VI) acid, trioxocarbonate (IV).

## Questions for a teacher to check

A script can't check facts and ideas, so these 231 were checked only by reading, then answered a second time with the options shuffled and the key hidden. Numbers are positions in the file.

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
