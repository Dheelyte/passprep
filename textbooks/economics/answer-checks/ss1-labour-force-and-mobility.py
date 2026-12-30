r"""SS1 Labour force, efficiency and mobility of labour questions (Essential Economics, Chapter 12, pages 149-153).

Original questions that follow the book. None copy its examples or exercises.

Checks: see econ.py.
Usage: python3 ss1-labour-force-and-mobility.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from econ import *

paper = Paper("Labour and Factor Rewards")
calc, idea = paper.calc, paper.idea

LF, MO = "Labour force and efficiency of labour", "Mobility of labour"

# ======================= EASY =======================
idea("easy", LF, "The **labour force** of a country is made up of people who are", "able and willing to work",
     "It includes those with jobs and those **looking for jobs**.",
     {"born in that country": "includes children and the aged, who do not work", "above 65 years only": "are mostly retired", "in school full-time": "are not yet available for work"}, "Page 149")
idea("easy", LF, "Which of these people is in the **labour force**?", "A graduate looking for a job",
     "**Unemployed** people who are seeking work are part of the labour force.",
     {"A five-year-old child": "is too young to work", "A retired teacher aged 75": "is no longer seeking work", "A full-time pupil aged 12": "is not available for work"}, "Page 149")
idea("easy", MO, "The ease with which workers move from **place to place** or job to job is called", "mobility of labour",
     "It may be **geographical** or occupational.",
     {"efficiency of labour": "is how well workers produce", "division of labour": "is the splitting of work into stages", "supply of labour": "is the number of people available for work"}, "Page 151")
idea("easy", MO, "A nurse moves from **Jos to Port Harcourt** and still works as a nurse. This is", "geographical mobility",
     "The **place** has changed, but the occupation has not.",
     {"occupational mobility": "is a change of job", "division of labour": "is the splitting of work into stages", "labour turnover": "is the rate at which workers leave a firm"}, "Page 151")
idea("easy", MO, "A teacher leaves teaching to become a **farmer**. This is", "occupational mobility",
     "The worker has changed from one **kind of work** to another.",
     {"geographical mobility": "is a change of place", "seasonal unemployment": "is a loss of work at certain times of the year", "population growth": "is an increase in the number of people"}, "Page 152")
idea("easy", LF, "The ability of workers to produce **more or better goods in a given time** is the", "efficiency of labour",
     "It is also called labour **productivity**.",
     {"mobility of labour": "is the ease of moving between places or jobs", "demand for labour": "is the number of workers employers want", "cost of labour": "is what the employer pays"}, "Page 150")
idea("easy", LF, "Which of these will **increase** the efficiency of workers?", "Training",
     "**Education and training** give workers new skills.",
     {"Poor health": "makes workers weaker and slower", "Broken tools": "slow down the work", "Very low pay": "discourages workers"}, "Pages 150-151")
idea("easy", MO, "Which of these can **stop** a worker from moving to another town?", "Family ties",
     "People may not want to leave their **relatives and friends**.",
     {"Cheap transport": "makes moving easier", "Plenty of houses to rent there": "makes moving easier", "Higher pay there": "encourages moving"}, "Page 152")

# ======================= MEDIUM =======================
idea("medium", LF, "How would **raising the school-leaving age** from 16 to 18 affect the labour force?", "It would reduce it",
     "Young people would enter the labour market **later**.",
     {"It would increase it": "is wrong because fewer young people would be free to work", "It would have no effect": "is wrong because those aged 16 and 17 would stay in school", "It would double it": "is wrong because it removes workers"}, "Page 149")
idea("medium", LF, "How would **raising the retirement age** from 60 to 65 affect the labour force?", "It would increase it",
     "People aged 60 to 64 would **stay** in work.",
     {"It would reduce it": "is wrong because fewer people would retire", "It would have no effect": "is wrong because older workers would stay", "It would end unemployment": "is wrong because more people would need jobs"}, "Pages 149-150")
calc("medium", LF, "A country has 90 million people of working age. **54 million** have jobs and **6 million** are looking for jobs. What is the size of its labour force?", "60 million",
     "Labour force = employed + unemployed people seeking work = 54 + 6 = **60 million**.",
     {"54 million": (54, "leaves out those looking for jobs"), "90 million": (90, "includes people who are not seeking work"), "48 million": (54 - 6, "subtracts instead of adding")}, 54 + 6)
calc("medium", LF, "Six workers make **240 bags** in an 8-hour day. How many bags does **one worker** make in **one hour**?", "5",
     "240 ÷ 6 = 40 bags a worker, and 40 ÷ 8 = **5** bags an hour.",
     {"40": (F(240, 6), "is the output of one worker in a day"), "30": (F(240, 8), "is the output of all six workers in an hour"), "10": (10, "is twice the correct figure")}, F(240, 6 * 8))
idea("medium", MO, "Which is mainly an obstacle to **occupational** mobility?", "The long training needed for some jobs",
     "It takes many years to become a **doctor**, for example.",
     {"High rents in other towns": "is an obstacle to geographical mobility", "The cost of moving to a new town": "is an obstacle to geographical mobility", "A harsh climate in another region": "is an obstacle to geographical mobility"}, "Page 152")
idea("medium", MO, "Which is mainly an obstacle to **geographical** mobility?", "A shortage of housing in the new area",
     "**Language, distance** and climate can also discourage a move.",
     {"Lack of talent for a new job": "is an obstacle to occupational mobility", "The high cost of professional training": "is an obstacle to occupational mobility", "Rules of a professional association": "are an obstacle to occupational mobility"}, "Page 152")
idea("medium", MO, "How does the **National Youth Service Corps** (NYSC) encourage mobility of labour?", "It posts graduates to states other than their own",
     "Some corps members later **settle and work** in those states.",
     {"It gives every graduate a loan to buy land": "is false", "It trains graduates only in farming": "is false", "It stops graduates from leaving home": "is the opposite of what it does"}, "Page 152")
idea("medium", LF, "Why do good **working conditions**, such as light, fresh air and safety, matter to an employer?", "Workers produce more and make fewer mistakes",
     "Healthy, comfortable workers are more **efficient**.",
     {"Workers no longer have to be paid": "is false", "Workers need less training for the job": "is wrong because skill comes from training", "The size of the population increases": "has nothing to do with working conditions"}, "Pages 151 and 153")
idea("medium", LF, "Which would **reduce** the size of a country's labour force?", "The emigration of many young adults",
     "**Working-age** people leaving the country cut its supply of labour.",
     {"The arrival of immigrants aged 20 to 40": "adds workers", "More women taking paid jobs": "adds workers", "A higher retirement age": "keeps workers for longer"}, "Page 150")
idea("medium", LF, "How does the **age structure** of a population affect its labour force?", "The more people of working age, the larger it is",
     "A country with very many children has a **smaller** share of workers.",
     {"The more children there are, the larger it is at once": "is wrong because children do not work yet", "The more aged people there are, the larger it is": "is wrong because most aged people have retired", "It depends only on the number of males": "is false, since women work too"}, "Page 150")
idea("medium", MO, "A bank messenger wants to become an accountant. Which of these would help **most**?", "Studying for an accounting qualification",
     "**Training** is the main way to move into a more skilled occupation.",
     {"Moving to another town": "changes the place, not the skill", "Working longer hours as a messenger": "does not give the skills needed", "Joining a trade union": "protects workers but does not give skills"}, "Page 152")

# ======================= HARD =======================
calc("hard", LF, "Factory A makes 1,200 shirts a week with **30** workers. Factory B makes 1,500 shirts of the same quality with **50** workers. By how many shirts a week is a worker in A **more productive** than a worker in B?", "10",
     "A: 1,200 ÷ 30 = 40. B: 1,500 ÷ 50 = 30. Difference = **10**.",
     {"300": (1500 - 1200, "compares the total outputs"), "40": (40, "is the output per worker in A"), "30": (30, "is the output per worker in B")}, F(1200, 30) - F(1500, 50))
calc("hard", LF, "In a town of 500,000 people, **55%** are of working age. Of these, **80%** are in the labour force. How many people are in the labour force?", "220,000",
     "55% of 500,000 = 275,000, and 80% of 275,000 = **220,000**.",
     {"275,000": (275000, "is the number of working age"), "400,000": (400000, "takes 80% of the whole population"), "125,000": (125000, "takes the difference between 80% and 55% of the population")}, 500000 * F(55, 100) * F(80, 100))
idea("hard", LF, "Output per worker rose sharply after a factory bought **new machines**, although the workers' skills had not changed. What does this show?", "Labour efficiency also depends on the other factors used with it",
     "Good **capital and management** make the same workers more productive.",
     {"Labour efficiency depends only on the workers' own effort": "is wrong because effort did not change", "Machines always reduce the output of workers": "is the opposite of what happened", "The workers must have been given less work to do": "is wrong because output rose"}, "Page 151")
idea("hard", MO, "There are vacancies for welders in Warri while welders in Sokoto have **no work**. Which problem does this show?", "Geographical immobility of labour",
     "The skills match, but the workers are in the wrong **place**.",
     {"Occupational immobility of labour": "would mean that the workers lack the right skill", "A general shortage of welders": "is wrong because some welders have no work", "A fall in the efficiency of labour": "is about output, not location"}, "Pages 151-152")
idea("hard", MO, "How does greater **mobility of labour** help an economy?", "Workers can go where they are most needed",
     "This reduces **unemployment** in some areas and shortages in others.",
     {"Workers stay in one job all their lives": "is a sign of low mobility", "Employers no longer need to pay wages": "is false", "Every worker earns exactly the same wage": "is wrong because skills still differ"}, "Pages 151-153")
idea("hard", LF, "An employer cuts wages by half to save money, but output falls and many workers fall ill. What does this suggest?", "Very low pay can reduce efficiency",
     "Workers may be poorly **fed, housed and motivated**.",
     {"Low pay always raises profit": "is wrong because output fell", "Pay has no link with output": "is wrong because output changed after the cut", "Workers prefer lower wages": "is false"}, "Pages 151 and 153")
idea("hard", MO, "Why may a well-paid surgeon be **less mobile between occupations** than a market porter?", "The surgeon's training is highly specialised",
     "Skills learnt for one profession are of little use in **another**, and the surgeon would lose income.",
     {"The surgeon is less intelligent than the porter": "is false and has nothing to do with mobility", "The porter is not allowed to change jobs": "is false", "Porters need longer training than surgeons": "is false"}, "Page 152")

paper.write(sys.argv[1])
