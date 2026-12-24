# New General Mathematics SS1: chapter map

Source: `NEW GENERAL MATHEMATICS SS1.pdf` (Pearson, 2011 edition, fifth impression 2014). The file is a 300-page scan with no text layer, so pages are read as images. Not in git.

**PDF page = book page + 11.** For example, book page 227 is PDF page 238.

| Ch | Book chapter | Book pages | PDF pages | Syllabus subtopic (`mathematics-syllabus-ss1-ss3.csv`) | Questions |
|---|---|---|---|---|---|
| P | Review of Junior Secondary course | 1–14 | 12–25 | JSS revision, no SS1 topic | |
| 1 | Indices and logarithms (incl. standard form) | 15–28 | 26–39 | Indices; Logarithms | Indices 16, Logarithms 10 |
| 2 | Triangles and polygons | 29–42 | 40–53 | Triangles and polygons | 26 (figures described in words; the app shows no diagrams) |
| 3 | Fractions, decimals, percentages, number bases | 43–56 | 54–67 | Fractions, decimals and approximations; Percentages; Number bases (3.4–3.5, book pp. 52–56) | Fractions/decimals 10, Percentages 16 (simple interest filed under Percentages, as in the book). Number bases 26, written from the syllabus before the book arrived; gaps against the book: base twelve (digits t, e) and bicimal addition/subtraction |
| 4 | Simplification and substitution | 57–66 | 68–77 | Algebraic expressions | 26 (includes the line over terms as a bracket, as the book uses it) |
| 5 | Sets (1) | 67–74 | 78–85 | Types of sets and set notation | 26 (no Venn-diagram counting; that is Chapter 8) |
| 6 | Equations and formulae | 75–85 | 86–96 | Linear equations; Change of subject of a formula | Linear equations 15 (incl. word problems and substituting into formulae), Change of subject 11 |
| | Revision exercises, Chapters 1–6 | 86–90 | 97–101 | | |
| 7 | Linear and quadratic graphs | 91–96 | 102–107 | Graphs of linear and quadratic functions | 26 (from equations and tables of values written in the question; no "read from the graph" questions, since the app shows no diagrams) |
| 8 | Sets (2): Venn diagrams | 97–104 | 108–115 | Venn diagrams | 26 (complements, set-builder notation, two- and three-set problems given in words) |
| 9 | Logical reasoning | 105–114 | 116–125 | Logical reasoning | 26 (9 are about the meaning of English sentences and were checked by hand; the rest are checked by truth tables or set models) |
| 10 | Quadratic equations | 115–127 | 126–138 | Quadratic equations | 26 (factorising, solving by factorisation, equations from roots and sketches; the quadratic formula is left for SS2) |
| 11 | Trigonometry (1): right-angled triangles | 128–144 | 139–155 | Trigonometric ratios | 26: Trigonometric ratios 19 (with Pythagoras), Angles of elevation and depression 5, Bearings 2. Exact surds or 4-figure values given in the question, so no tables are needed |
| 12 | Plane shapes | 145–155 | 156–166 | Areas of plane figures; Arcs, sectors and perimeters | 26: Areas of plane figures 12, Arcs, sectors and perimeters 14 (including segments) |
| 13 | Ratio, rate, proportion | 156–162 | 167–173 | Ratio, proportion and rates | 26 (ratios, scales, rates, direct and inverse proportion, proportional division with naira-months) |
| | Revision exercises, Chapters 7–13 | 163–168 | 174–179 | | |
| 14 | Statistics: data presentation | 169–181 | 180–192 | Frequency distribution and charts | 26: Frequency distribution and charts 20, Mean, median and mode 6. Chart data are given in words or small tables |
| 15 | Solid shapes | 182–192 | 193–203 | Surface areas and volumes of solids | 26 (prisms, cylinders, cones, pyramids, composite and hollow solids, frustums) |
| 16 | Constructions and locus | 193–203 | 204–214 | Construction; Loci | 26: Construction 12, Loci 14. Methods, descriptions of loci, and lengths an accurate drawing would give |
| 17 | Trigonometry (2): angles 0° to 360° | 204–212 | 215–223 | Angles from 0° to 360° and trigonometric graphs | 26 (quadrants, equivalent angles, signs, special angles, graphs, equations with two solutions) |
| 18 | Variation | 213–220 | 224–231 | Variation | 26 (direct, inverse, joint and partial variation, formulas, word problems) |
| 19 | Tax and monetary exchange | 221–226 | 232–237 | Financial arithmetic | 26 (income tax and allowances, VAT, exchange rates) |
| 20 | Modular arithmetic | 227–234 | 238–245 | Modular arithmetic | 26 |
| | Revision exercises, Chapters 14–20 | 235–240 | 246–251 | | |
| | Answers | 257–286 | 268–297 | | |

## How questions are written from it

- Questions follow each chapter's order, methods and notation (for example $\oplus$, $\ominus$, $\otimes$ and "$= 3 \pmod 5$" in Chapter 20).
- The book writes $9^{\frac12} = \pm 3$. Exam answer keys often take only the positive root, so questions avoid even roots where the sign would matter.
- Questions that need 4-figure tables give the log values in the question, as WAEC does. The script checks every given value.
- They are original. No worked example or exercise from the book is copied, and numbers are chosen to differ from the book's.
- Every answer key is checked by a script in `answer-checks/` before the CSV is written.
- Stems don't use `$$` blocks, because the progress page shows stems with the inline renderer. Tables of values are written inline instead.
- Logical reasoning uses $\sim$, $\land$, $\lor$, $\Rightarrow$ and $\Leftrightarrow$. The book writes "and" and "or" as $\cap$ and $\cup$; the explanations mention this.
- Algebra scripts use `answer-checks/algebra_check.py`, which reads each option's maths exactly as displayed. It tests expressions at random values: the keyed option must equal the target, and every other option must differ, so a distractor can't be correct by accident. For equations it substitutes each option; for change of subject it puts each option back into the original formula.
- From Chapter 11 on, scripts also check the wrong options. Each distractor has a stated mistake (for example "uses cosine instead of sine"). The script computes the value that mistake gives and checks it against the option, so the explanation of each wrong answer is tested as well as the key.
- From Chapter 13 on, scripts use `answer-checks/mcq.py`, which does these checks for every question. It also makes sure that all four options have different values and that each wrong option is explained. Questions about words or methods have nothing to compute, so they are marked `hand=True` and checked by reading (7 in Chapter 16).
- Small tables in a stem use an inline `$\begin{array}…$` after the question sentence. Tables with class intervals have one row per class, so they fit on a phone.
- Triangles, circles and other shapes are described in words, because the app shows no diagrams.
- Chapter 19's tax, VAT and exchange rates are out of date, so every question states the rates it needs. Foreign money is written in words ("40 dollars"), because a dollar sign starts maths in the app.
