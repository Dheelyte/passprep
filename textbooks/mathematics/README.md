# SS1–SS3 Mathematics: syllabus sources

`mathematics-syllabus-ss1-ss3.csv` is the topic list for General Mathematics, in the
format of `/admin/import` (Syllabus). Import it before importing Mathematics questions.

## Where each part came from

| File | What it is | Used for |
|---|---|---|
| `waec-wassce-general-mathematics-syllabus.pdf` | WASSCE General Mathematics/Mathematics (Core) syllabus (copy from rachel.core2learn.org) | The main topic and subtopic list; WAEC and NECO tags |
| `jamb-utme-mathematics-syllabus.pdf` | JAMB UTME Mathematics syllabus, 2017/2018 edition (copy from radontutors.netlify.app) | JAMB tags, plus JAMB-only subtopics |
| `nerdc-curriculum-offerings.pdf` | NERDC Basic and Senior Secondary curriculum offerings (nerdc.gov.ng) | Confirms General Mathematics is a core SS subject. It has no topic list |

- **NECO:** NECO doesn't publish its own Mathematics syllabus; it follows the same content as WAEC. Every WAEC topic is tagged NECO too.
- **JAMB only:** Polynomials, Quadratic inequalities, Inverse of a 2 x 2 matrix, Limits, and Permutation and combination.
- **Class levels:** These follow the usual Nigerian SS1–SS3 scheme-of-work order. The official NERDC SS Mathematics curriculum isn't free online, so I couldn't check them against it. Teachers should look them over.
- **Existing topics:** Names match the topics already in the app, so existing questions stay attached when this file is imported.
- **PDFs:** None are in git (see `.gitignore`). They are third-party copies, not files from the exam bodies' own websites.

## Class levels checked against New General Mathematics SS1

The SS1 textbook (see `new-general-maths-ss1-chapters.md`) says it follows the 2008 NERDC curriculum. It teaches these in SS1, so SS1 was added to their class levels (the existing levels were kept):

- Fractions, decimals and approximations (Chapter 3)
- Graphs of linear and quadratic functions (Chapter 7)
- Statistics, and Frequency distribution and charts (Chapter 14)
- Loci (Chapter 16)
- Angles from 0° to 360° and trigonometric graphs (Chapter 17)
- Financial arithmetic: income tax, VAT and exchange rates (Chapter 19)

## Question files

| File | Subtopic | Questions | Source |
|---|---|---|---|
| `questions-ss1-number-bases.csv` | Number bases | 26 | WAEC and JAMB syllabuses |
| `questions-ss1-modular-arithmetic.csv` | Modular arithmetic | 26 | New General Mathematics SS1, Chapter 20 |
| `questions-ss1-indices-and-logarithms.csv` | Indices (16, incl. standard form); Logarithms (10) | 26 | New General Mathematics SS1, Chapter 1 |
| `questions-ss1-triangles-and-polygons.csv` | Triangles and polygons | 26 | New General Mathematics SS1, Chapter 2 |
| `questions-ss1-fractions-decimals-percentages.csv` | Fractions, decimals and approximations (10); Percentages (16, incl. simple interest) | 26 | New General Mathematics SS1, Chapter 3 (3.1–3.3) |
| `questions-ss1-algebraic-expressions.csv` | Algebraic expressions | 26 | New General Mathematics SS1, Chapter 4 |
| `questions-ss1-sets.csv` | Types of sets and set notation | 26 | New General Mathematics SS1, Chapter 5 |
| `questions-ss1-equations-and-formulae.csv` | Linear equations (15); Change of subject of a formula (11) | 26 | New General Mathematics SS1, Chapter 6 |
| `questions-ss1-linear-and-quadratic-graphs.csv` | Graphs of linear and quadratic functions | 26 | New General Mathematics SS1, Chapter 7 |
| `questions-ss1-venn-diagrams.csv` | Venn diagrams | 26 | New General Mathematics SS1, Chapter 8 |
| `questions-ss1-logical-reasoning.csv` | Logical reasoning | 26 | New General Mathematics SS1, Chapter 9 |
| `questions-ss1-quadratic-equations.csv` | Quadratic equations | 26 | New General Mathematics SS1, Chapter 10 |
| `questions-ss1-trigonometric-ratios.csv` | Trigonometric ratios (19), Angles of elevation and depression (5), Bearings (2) | 26 | New General Mathematics SS1, Chapter 11 |
| `questions-ss1-plane-shapes.csv` | Areas of plane figures (12), Arcs, sectors and perimeters (14) | 26 | New General Mathematics SS1, Chapter 12 |
| `questions-ss1-ratio-proportion-rates.csv` | Ratio, proportion and rates | 26 | New General Mathematics SS1, Chapter 13 |
| `questions-ss1-statistics-charts.csv` | Frequency distribution and charts (20), Mean, median and mode (6) | 26 | New General Mathematics SS1, Chapter 14 |
| `questions-ss1-solid-shapes.csv` | Surface areas and volumes of solids | 26 | New General Mathematics SS1, Chapter 15 |
| `questions-ss1-constructions-and-loci.csv` | Construction (12), Loci (14) | 26 | New General Mathematics SS1, Chapter 16 |
| `questions-ss1-angles-0-to-360.csv` | Angles from 0° to 360° and trigonometric graphs | 26 | New General Mathematics SS1, Chapter 17 |
| `questions-ss1-variation.csv` | Variation | 26 | New General Mathematics SS1, Chapter 18 |
| `questions-ss1-tax-and-exchange.csv` | Financial arithmetic | 26 | New General Mathematics SS1, Chapter 19 |
| `questions-ss1-simultaneous-equations.csv` | Simultaneous equations | 26 | WAEC and JAMB syllabuses (no chapter in the SS1 book) |
| `questions-ss1-angles-and-parallel-lines.csv` | Angles and parallel lines | 26 | WAEC syllabus (no chapter in the SS1 book) |
| `questions-ss2-logarithms.csv` | Logarithms | 26 | New General Mathematics SS2, Chapter 1 |
| `questions-ss2-circle-theorems.csv` | Circle theorems | 26 | New General Mathematics SS2, Chapter 2 |
| `questions-ss2-quadratic-equations.csv` | Quadratic equations | 26 | New General Mathematics SS2, Chapter 3 |
| `questions-ss2-approximation-and-errors.csv` | Fractions, decimals and approximations | 26 | New General Mathematics SS2, Chapter 4 |
| `questions-ss2-sine-rule.csv` | Sine and cosine rules (14), Bearings (8), Angles of elevation and depression (4) | 26 | New General Mathematics SS2, Chapter 5 |
| `questions-ss2-geometrical-ratios.csv` | Triangles and polygons | 26 | New General Mathematics SS2, Chapter 6 |
| `questions-ss2-linear-and-quadratic-simultaneous.csv` | Simultaneous equations (22), Graphs of linear and quadratic functions (4) | 26 | New General Mathematics SS2, Chapter 7 |
| `questions-ss2-central-tendency.csv` | Mean, median and mode | 26 | New General Mathematics SS2, Chapter 8 |
| `questions-ss2-cosine-rule.csv` | Sine and cosine rules (19), Bearings (7) | 26 | New General Mathematics SS2, Chapter 9 |
| `questions-ss2-linear-inequalities.csv` | Linear inequalities | 26 | New General Mathematics SS2, Chapter 10 |
| `questions-ss2-probability.csv` | Experimental and theoretical probability (8), Addition and multiplication of probabilities (18) | 26 | New General Mathematics SS2, Chapter 11 |
| `questions-ss2-tangents.csv` | Circle theorems | 26 | New General Mathematics SS2, Chapter 12 |
| `questions-ss2-vectors.csv` | Vectors in a plane | 26 | New General Mathematics SS2, Chapter 13 |
| `questions-ss2-grouped-data.csv` | Cumulative frequency and quartiles (14), Mean, median and mode (9), Frequency distribution and charts (3) | 26 | New General Mathematics SS2, Chapter 14 |
| `questions-ss2-transformations.csv` | Transformations in the Cartesian plane | 26 | New General Mathematics SS2, Chapter 15 |
| `questions-ss2-gradients.csv` | Midpoint, distance and gradient (12), Equation of a straight line (14) | 26 | New General Mathematics SS2, Chapter 16 |
| `questions-ss2-algebraic-fractions.csv` | Algebraic fractions | 26 | New General Mathematics SS2, Chapter 17 |
| `questions-ss2-sequences-and-series.csv` | Sequence and series | 26 | New General Mathematics SS2, Chapter 18 |
| `questions-ss2-measures-of-dispersion.csv` | Measures of dispersion | 26 | New General Mathematics SS2, Chapter 19 |
| `questions-ss2-valid-argument.csv` | Logical reasoning | 26 | New General Mathematics SS2, Chapter 20 |
| `questions-ss2-binary-operations.csv` | Binary operations | 26 | JAMB syllabus (no chapter in the SS1–SS3 books) |
| `questions-ss3-surds.csv` | Surds | 26 | New General Mathematics SS3, Chapter 1 |
| `questions-ss3-theory-of-logarithms.csv` | Logarithms | 26 | New General Mathematics SS3, Chapter 2 |
| `questions-ss3-linear-and-quadratic-equations.csv` | Quadratic equations (14), Simultaneous equations (8), Linear equations (4) | 26 | New General Mathematics SS3, Chapter 3 |
| `questions-ss3-length-area-volume.csv` | Surface areas and volumes of solids (19), Areas of plane figures (4), Arcs, sectors and perimeters (3) | 26 | New General Mathematics SS3, Chapter 4 |
| `questions-ss3-commercial-arithmetic.csv` | Financial arithmetic | 26 | New General Mathematics SS3, Chapter 5 |
| `questions-ss3-angles-0-to-360.csv` | Angles from 0° to 360° and trigonometric graphs | 26 | New General Mathematics SS3, Chapter 6 |
| `questions-ss3-latitude-and-longitude.csv` | Longitude and latitude | 26 | New General Mathematics SS3, Chapter 7 |
| `questions-ss3-matrices.csv` | Operations on matrices (14), Inverse of a 2 x 2 matrix (7), Determinants (5) | 26 | New General Mathematics SS3, Chapter 8 |
| `questions-ss3-coordinate-geometry.csv` | Midpoint, distance and gradient (14), Equation of a straight line (12) | 26 | New General Mathematics SS3, Chapter 9 |
| `questions-ss3-differentiation.csv` | Applications of differentiation (12), Differentiation (10), Limits (4) | 26 | New General Mathematics SS3, Chapter 10 |
| `questions-ss3-integration.csv` | Integration | 26 | New General Mathematics SS3, Chapter 11 |
| `questions-ss3-mean-and-standard-deviation.csv` | Measures of dispersion (23), Mean, median and mode (3) | 26 | New General Mathematics SS3, Chapter 12 |
| `questions-ss3-numerical-processes.csv` | Percentages (4), Number bases (4), Ratio, proportion and rates (4), Sequence and series (4), Fractions, decimals and approximations (2), Modular arithmetic (2), Types of sets and set notation (2), Financial arithmetic (2), Venn diagrams (2) | 26 | New General Mathematics SS3, Chapter 13 |
| `questions-ss3-indices-logarithms-surds.csv` | Indices (12), Surds (7), Logarithms (7) | 26 | New General Mathematics SS3, Chapter 14 |
| `questions-ss3-algebraic-processes.csv` | Algebraic expressions (6), Algebraic fractions (5), Variation (5), Polynomials (4), Differentiation (2), Applications of differentiation (2), Integration (2) | 26 | New General Mathematics SS3, Chapter 15 |
| `questions-ss3-equations-and-inequalities.csv` | Quadratic equations (6), Linear equations (5), Change of subject of a formula (5), Linear inequalities (4), Simultaneous equations (4), Quadratic inequalities (2) | 26 | New General Mathematics SS3, Chapter 16 |
| `questions-ss3-graphs-relations-functions.csv` | Functions and relations (11), Graphs of linear and quadratic functions (7), Linear inequalities (5), Quadratic inequalities (3) | 26 | New General Mathematics SS3, Chapter 17 |
| `questions-ss3-statistics-and-probability.csv` | Experimental and theoretical probability (8), Addition and multiplication of probabilities (6), Cumulative frequency and quartiles (4), Permutation and combination (2), Frequency distribution and charts (2), Mean, median and mode (2), Measures of dispersion (2) | 26 | New General Mathematics SS3, Chapter 18 |
| `questions-ss3-geometry-and-vectors.csv` | Triangles and polygons (6), Vectors in a plane (6), Transformations in the Cartesian plane (5), Circle theorems (5), Angles and parallel lines (4) | 26 | New General Mathematics SS3, Chapter 19 |
| `questions-ss3-mensuration.csv` | Surface areas and volumes of solids (10), Areas of plane figures (8), Arcs, sectors and perimeters (7), Longitude and latitude (1) | 26 | New General Mathematics SS3, Chapter 20 |
| `questions-ss3-trigonometry.csv` | Trigonometric ratios (8), Angles of elevation and depression (7), Bearings (5), Angles from 0° to 360° and trigonometric graphs (3), Sine and cosine rules (3) | 26 | New General Mathematics SS3, Chapter 21 |
| `questions-ss3-construction-and-loci.csv` | Construction (13), Loci (13) | 26 | New General Mathematics SS3, Chapter 22 |

Each one has a matching script in `answer-checks/` that checks every answer key and writes the CSV: `python3 answer-checks/<file>.py <out.csv>`. The SS2 and SS3 chapters are mapped in `new-general-maths-ss2-chapters.md` and `new-general-maths-ss3-chapters.md`.
