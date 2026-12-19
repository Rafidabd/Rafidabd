# Hi, I'm Rafid 👋

I'm Rafid Abdullah, from Rangpur, Bangladesh. At Notre Dame College in Dhaka I spent a lot of time on two things that involve keeping score. I ran the chess club and wrote a program to track my marks.

The chess part was easier to explain. A win was a win. I wasn't sure what to call a 65 when I'd expected an 80 and nobody in my group had scored higher.

## Main work

| Software | Research |
| :--- | :--- |
| **[Bangladesh Academic Analytics System (AAS)](projects/bangladesh-academic-analytics-system/README.md)** | **[When 80 Doesn't Mean the Same](research/when-80/README.md)** |
| A Python and Flask project for looking at academic records over time: subject analysis, trends, risk rules, and predictions based on configurable weights. | A quiz prediction I got wrong led to a pilot study and a maths question. If I lose the names on two quiz lists, can I still tell how much my rank depends on one classmate? |
| [Try the interactive demo](https://aas-admissions-demo-rfd.onrender.com) · [Browse the public code snapshot](projects/bangladesh-academic-analytics-system/) | [Read the paper](research/when-80/manuscript/When80.pdf) · [Reproduce it](research/when-80/REPRODUCE.md) · [Research site](https://rafidabd.github.io/Rafidabd/when-80/) |
| *The demo uses fictional records. The public source is an earlier version, not all the code behind the newer demo.* | *The October pilot used 20 histories. The December working paper uses fictional examples.* |

### Where do I put the middle dot?

I went back through 20 report-card histories to see how often a mark and a student's standing moved in opposite directions. It happened [148 times in 814 comparisons](research/when-80/RESULTS.md) where both changed. One detail bothered me. The classmates I could compare from one quiz to the next kept changing.

So I made up three quizzes where I got 75 every time. Looking forward from the first quiz put me at the 50th percentile on the middle one. Looking back from the last put me at the 25th. Both groups had four people. Both lines went up.

When I kept only the people who took all three quizzes, the line went down twice.

[Try it with a partner](research/when-80/CLASSROOM.md) · [Try the four-classmate puzzle](research/when-80/README.md) · [What the data covers](research/when-80/DATA.md) · [Research notes](research/when-80/PROGRESS.md)

### More about the software

The Academic Analytics System began as a command line project. I gradually added student histories, subject analysis, trend and risk rules, and heuristic predictions before building a Flask interface around it.

I also have an [interactive demo](https://aas-admissions-demo-rfd.onrender.com) where visitors can explore the student, admission preparation and educator tools with fictional sample data, without signing up. It's a preview, not a place for real student records. The public source linked above is a cleaned snapshot of an earlier version, not the complete code behind the newer demo. I haven't called the prediction system machine learning because it isn't.

## Other things I've been building

| NIRAPOD | unwind. |
| :--- | :--- |
| **[Digital trust prototype](projects/nirapod/README.md)** | **[Browser playground](https://github.com/Rafidabd/unwind-playground)** |
| A Bangla-first, English-supported tool I'm working on for examining scam messages, suspicious posts, and online claims. It shows warning signs and possible sources to check, not automatic truth verdicts. | I got bored waiting for my actual projects to load, made a tiny universe, and kept adding things. Now there's a rage room, marble machines, chess pieces, painting, and planets to mess with. |
| [Read what it does](projects/nirapod/README.md) | [Play it](https://rafidabd.github.io/unwind-playground/) · [Browse the code](https://github.com/Rafidabd/unwind-playground) |
| *Prototype · source private · no public demo yet* | *Live website · source public* |

## Earlier code

- [Student Performance Tracker](https://github.com/Rafidabd/student-performance-tracker) was one of my first Python projects. It handles student records, rankings, charts and CSV reports.
- [Expense Tracker CLI](https://github.com/Rafidabd/expense-tracker-cli) logs expenses in a CSV file and summarizes spending from the command line.

I mostly work in **Python**, with **Flask, HTML, CSS, JavaScript, Jinja2, JSON and CSV** for the web and data parts of my projects. I've also used **Matplotlib, Git and testing tools** while learning how to organize larger programs.

## Away from the keyboard

Chess has been a big part of my life outside coding. I joined the Notre Dame Chess Club as a volunteer and eventually became its president, which meant a lot of time organizing tournaments, coaching chess teams, working with volunteers and handling unexpected changes. I've also competed in debates and coached debate teams, taken part in math and English olympiads, played football as a goalkeeper and helped with student publications.

I'm still learning a lot, and I like having the earlier projects here alongside the newer ones. They show how I got from small Python exercises to problems I now want to spend much more time on.
