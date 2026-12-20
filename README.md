[![Rafid Abdullah, from Rangpur to Dhaka. An animated knight completes a 64-square tour, beside the numbers 80 and 65.](assets/scorebook.svg)](https://rafidabd.github.io/Rafidabd/knight/)

I'm **Rafid Abdullah**, from Rangpur, Bangladesh, and a graduate of **Notre Dame College, Dhaka**. I work across **software engineering, educational measurement and applied mathematics**. What interests me most is not just whether a system produces an answer, but whether the evidence behind that answer is clear enough to question.

I began with a Python tracker for my own academic results. At NDC, later *Sent-Up* totals can carry earlier quiz marks forward; treating each total as a separate assessment would quietly count some work twice. Later, my predictor expected **at least 80** on a maths quiz. I scored **65**, the highest mark in my group. The first problem taught me to trace a number back to its records. The second made me question what even a correct prediction would have explained. I followed that question into a pilot study, then a mathematical working paper about relative standing and the missing links between score lists.

That habit carries into projects beyond education: I try to understand the decision a person faces before deciding what the software should calculate or explain. Beyond programming, I have played **competitive chess since 2017** and currently lead the **24th committee of the Notre Dame College Chess Club**. I also play football, have been active in debate, mentor younger students, and volunteer in youth and community initiatives.

<p align="center"><a href="#research--when-80-doesnt-mean-the-same">Research</a> · <a href="#baas--academic-analytics">BAAS</a> · <a href="#other-systems">Other systems</a> · <a href="#outside-the-editor">Beyond code</a> · <a href="#early-work--how-i-learnt">Early work</a></p>

## Selected work

| **01 / RESEARCH** | **02 / ENGINEERING** |
| :--- | :--- |
| **[When 80 Doesn't Mean the Same](research/when-80/README.md)** | **[Bangladesh Academic Analytics System](projects/bangladesh-academic-analytics-system/README.md)** |
| A mistaken forecast led to an empirical pilot and a mathematical question about unlinked quiz lists. | A student analytics project that grew into separate student, educator and admission-preparation experiences. |
| **20** pilot histories · **148 / 814** qualifying comparisons with opposing changes | **Three views:** individual learning histories, educator context and admission-prep organization |
| [Paper](research/when-80/manuscript/When80.pdf) · [Interactive research](https://rafidabd.github.io/Rafidabd/when-80/reader-lab.html) | [Public code](projects/bangladesh-academic-analytics-system/README.md) · [Newer fictional-data demo](https://aas-admissions-demo-rfd.onrender.com) |

**[Evidence desk →](https://rafidabd.github.io/Rafidabd/fieldlab/evidence.html)** A compact index of the code, tests, demonstrations and limitations behind the projects below. Each project also has its own *Inspect* section.

## Research · When 80 Doesn't Mean the Same

**Working paper · Educational measurement and combinatorial reconstruction · NDC, Dhaka**

My tracker predicted **at least 80** on a maths quiz. I scored **65**, the highest mark in my group. A more accurate prediction would have fixed the numerical error, but it still would not have told me how that result compared with everyone else's.

I collected and transcribed quiz histories, separated individual assessments from carried-forward totals, and compared each student's mark with their standing among the classmates present at both ends of a quiz pair. The October pilot yielded **148 cases out of 814 qualifying comparisons (18.2%)** where the direction of the mark change and the direction of the standing change disagreed. These were repeated comparisons from **20 histories**, not 814 different students.

![An 814-dot display of the qualifying pilot comparisons. In 112 the mark rose and standing fell; in 36 the reverse occurred; in 666 both changed in the same direction.](assets/comparisons.svg)

The result led to a different problem: **when two sets of consecutive quiz scores are available but the names connecting them are missing, what can we still infer?** The working paper examines this with constructed examples, combinatorial bounds and reproducible tests. In one example, the same pair of unlinked lists permits two different answers to how many classmates must be omitted to stop both declines in relative standing.

**[Explore the animated comparison-group graph](https://rafidabd.github.io/Rafidabd/when-80/reader-lab.html#plot-lab)** · [Read the 11-page paper](research/when-80/manuscript/When80.pdf) · [Reproduce calculations](research/when-80/REPRODUCE.md) · [Data scope](research/when-80/DATA.md)

<sub>**Methods:** matched longitudinal comparisons · midpoint percentiles and ties · standardized-score and threshold sensitivity checks · extremal matching under missing identities · combinatorial bounds.</sub>

<sub>**Verification & presentation:** Python enumeration and dynamic programming · SMT-LIB / Z3 arithmetic checks · LaTeX · interactive JavaScript / HTML / CSS / SVG. [Methodology](research/when-80/METHODS.md) · [Reproducibility](research/when-80/REPRODUCE.md).</sub>

<details>
<summary><strong>What the numbers do and do not establish</strong></summary>

Across 57 consecutive quiz pairs, there were 936 repeated student comparisons. In 122, the mark or standing did not change; 814 qualified for the direction comparison. Of these, **112** had a higher mark but lower standing, and **36** had a lower mark but higher standing.

This exploratory pilot does not establish a college-wide rate, a change in learning, or a difference in exam difficulty. The mathematical examples use fictional marks and are separate from the student data.

I built the tracker, collected and transcribed the pilot histories, and investigated the comparison groups. I also used ChatGPT for substantial assistance with mathematical arguments, constructed examples, verification code, source comparisons and drafting. The [research log](research/when-80/PROGRESS.md) records a corrected proof construction; the paper is not peer-reviewed, and the proposed classroom comprehension trial has not been conducted.

</details>

<details>
<summary><strong>Inspect the research</strong> · From a claim to its calculation</summary>

| Question worth checking | Evidence you can inspect | Boundary |
| :--- | :--- | :--- |
| **Where did 18.2% come from?** | [Pilot results](research/when-80/RESULTS.md), [matching rules](research/when-80/METHODS.md) and [data provenance](research/when-80/DATA.md) | The published arithmetic is checkable; the original student-level records remain private. |
| **Can the same lists hide different answers?** | [Worked examples](research/when-80/code/examples.py) and [exact-rank tests](research/when-80/code/test_manuscript.py) | Fictional examples establish mathematical possibilities, not classroom frequencies. |
| **Did the algorithms agree with enumeration?** | [50-test runner](research/when-80/check.py), [reproduction instructions](research/when-80/REPRODUCE.md) and [saved results](research/when-80/expected/) | The computational grids overlap; checks do not substitute for review of every proof step. |
| **What was corrected?** | [Research log](research/when-80/PROGRESS.md), [manuscript assumptions](research/when-80/METHODS.md) and [worked-construction tests](research/when-80/code/test_manuscript.py) | The working paper has not undergone independent peer review. |

Run the public examples and tests from the repository root with Python 3.10+:

```bash
python3 research/when-80/check.py
```

To recompute the four larger result files, use `python3 research/when-80/check.py --full`. The [full instructions](research/when-80/REPRODUCE.md) distinguish automated checks from privately held student records.

</details>

[![An inquiry trail from a quiz prediction to an unresolved interface-design question.](assets/inquiry-trail.svg)](https://rafidabd.github.io/Rafidabd/fieldlab/inquiry.html)

## BAAS · Academic analytics

[![Three linked parts of BAAS: Student Analytics, Educator Intelligence, and Admission Preparation.](assets/baas-systems.svg)](https://rafidabd.github.io/Rafidabd/fieldlab/#baas)

**Bangladesh Academic Analytics System (BAAS)** began as a Python command-line program for tracking my own results. It developed into a web application for understanding performance across exams, subjects and groups, with a later admission-preparation pathway. The core problem is familiar in Bangladesh's examination system: a mark is easy to display, but difficult to interpret without the assessment, cohort and grading context behind it.

| System | Intended users | Engineering focus |
| :--- | :--- | :--- |
| **Student Analytics** | Students managing long exam histories | Exam records, subject-level trends, persistent weak areas, cohort-relative comparisons, rule-based risk indicators and an explainable forecast. |
| **Educator Intelligence** | Teachers or mentors reviewing a class | Roster and assessment organization, cohort summaries, subject comparisons and contextual signals to investigate, not automated judgments about individual students. |
| **Admission Preparation** | Students preparing for competitive entrance examinations | Syllabus-to-topic structure, practice and error tracking, study planning and a task-oriented preparation flow in the newer experience. |

The predictor blends the latest result, historical average and a trend adjustment using configurable weights. It is a **heuristic**, not a trained machine-learning model. The research above grew from a limitation of what this sort of forecast can explain.

**Languages across versions:** Python · JavaScript · SQL · GLSL (shaders) · HTML · CSS · PowerShell. **Frameworks, interfaces & data:** Flask · Jinja2 · Chart.js · SQLite · Canvas · SVG · JSON configuration. **Tests in the public snapshot:** Python `unittest`. The **[public repository snapshot](projects/bangladesh-academic-analytics-system/README.md)** covers an earlier Python/Flask implementation; some technologies and admission-prep features belong to later builds, so the snapshot should not be mistaken for the full newer demo.

**[Explore the newer demo (fictional records)](https://aas-admissions-demo-rfd.onrender.com)** · [Read the public code](projects/bangladesh-academic-analytics-system/README.md) · [Forecast implementation](projects/bangladesh-academic-analytics-system/modules/intelligence/prediction.py) · [Experiment with its modules](https://rafidabd.github.io/Rafidabd/fieldlab/#baas)

<details>
<summary><strong>Inspect the engineering</strong> · Three modules, three different kinds of evidence</summary>

| Design question | Source or test | What is actually demonstrated |
| :--- | :--- | :--- |
| **How is the forecast calculated?** | [Prediction functions](projects/bangladesh-academic-analytics-system/modules/intelligence/prediction.py) and [configurable weights](projects/bangladesh-academic-analytics-system/config/config.json) | An explicit recent-result / historical-mean / trend calculation, with no trained ML model. |
| **How are class-wide patterns explored?** | [Advanced analysis](projects/bangladesh-academic-analytics-system/modules/intelligence/advanced_analysis.py) and [cohort interface](projects/bangladesh-academic-analytics-system/templates/cohort_performance.html) | Cohort and subject comparisons in the earlier public snapshot. It does not establish causes of performance differences. |
| **What is public about admission prep?** | [Topic and course-unit validator](projects/bangladesh-academic-analytics-system/modules/admission_prep/course.py) and its [unit tests](projects/bangladesh-academic-analytics-system/tests/test_admission_course.py) | Public code for the syllabus structure, **not** the complete study planner or progress-tracking interface in newer builds. |
| **Can someone run this locally?** | [Setup and architecture](projects/bangladesh-academic-analytics-system/README.md) and [local data initializer](projects/bangladesh-academic-analytics-system/scripts/setup_local_data.py) | An earlier Flask/CLI codebase using local fictional records. It is not configured for hosting real student data securely. |

The [Field Lab](https://rafidabd.github.io/Rafidabd/fieldlab/#baas) is a fictional explanatory sketch; the [newer BAAS demo](https://aas-admissions-demo-rfd.onrender.com) and the public repository snapshot are **not** identical builds. These links show which claims can be inspected in source and which are only visible in the newer experience.

</details>

## Other systems

A project matters to me when its interface makes the underlying decision easier to understand. The audiences below are **the people these tools are designed for**, not claims of measured adoption or social impact.

### NIRAPOD · Explain a suspicious message, don't just label it

<img align="right" width="26%" src="assets/nirapod.svg" alt="Highlighted evidence in a bilingual message">

A suspicious payment request or OTP message in Bangladesh may mix Bangla, English and familiar-sounding instructions. For older relatives, first-time internet users and anyone less comfortable with digital security terminology, a warning that says only *scam detected* is not very useful. More convincing AI-generated text makes transparent explanations especially worth exploring.

**NIRAPOD** is a Bangla-first safety prototype focused on highlighting **the specific evidence** behind a warning. ScamShield examines message cues; other experimental views explore on-request source checks, user-supplied context and in-browser image metadata. It is **not a proven fraud detector**, and a highlighted cue alone does not establish that a message is fraudulent. Its code is currently private.

<sub>**Code:** Python · JavaScript · HTML · CSS · PowerShell. **Supporting technologies:** SVG · JSON · YAML · Dockerfile · service worker.</sub>

[Design and limitations](projects/nirapod/README.md) · [Try fictional Bangla and English examples](https://rafidabd.github.io/Rafidabd/fieldlab/#nirapod)

<details>
<summary><strong>Inspect the reasoning</strong> · Why a warning needs evidence</summary>

The [public project note](projects/nirapod/README.md) defines ScamShield's warning cues, the opt-in approach to fact-check lookups, and the limits of image metadata. In the [fictional message inspector](https://rafidabd.github.io/Rafidabd/fieldlab/#nirapod), try an OTP request and then an ordinary message. You can see the words that trigger the local example's highlights.

**Evidence boundary:** This sketch illustrates an interface principle; it does not run the private NIRAPOD backend or validate fraud-detection performance. The v0.4 source and any production-grade security assessment are not publicly available.

</details>

### unwind. · A space for experiments without a syllabus

<img align="right" width="26%" src="assets/marbles.svg" alt="A browser marble-run illustration">

Not all my software begins with a problem to solve for someone else. **unwind.** is a small browser playground for interacting with things: marble runs, a hydraulic press, a chess desk and other mechanical toys. An overenthusiastic Sun explosion pushed me to rethink fragment limits and rewind snapshots. That performance problem became part of the fun.

<sub>**Code:** JavaScript · HTML · CSS. **Rendering & browser APIs:** Canvas 2D · SVG · Web Audio API.</sub>

[Play unwind.](https://rafidabd.github.io/unwind-playground/) · [Source](https://github.com/Rafidabd/unwind-playground) · [Try the marble experiment](https://rafidabd.github.io/Rafidabd/fieldlab/#unwind)

<details>
<summary><strong>Inspect the implementation</strong> · A toy with real rendering constraints</summary>

The live [browser playground](https://rafidabd.github.io/unwind-playground/) is backed by the public [single-page source](https://github.com/Rafidabd/unwind-playground/blob/main/index.html). Try the marble-run tools and the high-particle effects, then compare the rendering and reset behaviour. The simpler [Field Lab marble](https://rafidabd.github.io/Rafidabd/fieldlab/#unwind) is a separate illustrative model.

**Evidence boundary:** The source is inspectable, but there is no claim here of a measured frame-rate improvement or an independently benchmarked physics engine.

</details>

### Apartment Ledger · Shared finances without ambiguous debts

<img align="right" width="26%" src="assets/ledger.svg" alt="A receipt and separated cash balances">

For a shared apartment, a ৳500 advance can come from the household's common fund or the caretaker's personal money. Those transactions affect different balances even though the amount is identical. I separated shared cash movements from personal loans, supported partial settlements, and kept reimbursements from counting the original grocery purchase twice.

**Built for:** Our own apartment first, with workflows that may also be useful to other shared households in Bangladesh where groceries and caretaker exchanges are recorded informally. Searchable item suggestions accept **Bangla and English** names.

<sub>**Languages & scripts:** Python · SQL · JavaScript · HTML · CSS · shell / batch launchers. **Stack & formats:** Flask · Jinja2 · SQLite · CSV · YAML. **Verification:** Python `unittest` suite and JavaScript syntax checks.</sub>

[Source and implementation](https://github.com/Rafidabd/apartment-ledger) · [Try the ledger invariant](https://rafidabd.github.io/Rafidabd/fieldlab/#ledger)

<details>
<summary><strong>Inspect the accounting logic</strong> · A transaction should not be counted twice</summary>

| Invariant | Inspect it |
| :--- | :--- |
| A fund advance moves shared cash but is **not** household spending. | [Ledger rules and worked cash-flow example](https://github.com/Rafidabd/apartment-ledger/blob/main/docs/ledger-rules.md) |
| A caretaker's personal loan creates a separate obligation. Repayments cannot exceed the balance due. | [Transaction implementation](https://github.com/Rafidabd/apartment-ledger/blob/main/app.py) and [tests](https://github.com/Rafidabd/apartment-ledger/blob/main/tests/test_ledger.py) |
| A caretaker-paid grocery purchase counts as spending once; reimbursing it settles a payable instead of adding another expense. | [Reconciliation tests](https://github.com/Rafidabd/apartment-ledger/blob/main/tests/test_ledger.py) and [fictional live exercise](https://rafidabd.github.io/Rafidabd/fieldlab/#ledger) |
| Item entry should work with mixed Bengali and English names. | [Item suggestion logic](https://github.com/Rafidabd/apartment-ledger/blob/main/static/item-suggest.js) and [test suite](https://github.com/Rafidabd/apartment-ledger/blob/main/tests/test_ledger.py) |

The source includes executable `unittest` cases. In a local clone after installing the requirements:

```bash
python -m unittest discover -s tests -v
```

The public [browser demo](https://github.com/Rafidabd/apartment-ledger/tree/main/demo) and the Field Lab example are illustrative; the authenticated Flask/SQLite application keeps its personal database local.

</details>

### PARALLAX · Make mathematical ideas explorable

<img align="right" width="26%" src="assets/parallax.svg" alt="A tangent line beside a circular geometry gate">

I'm prototyping a spatial puzzle experience around HSC Higher Mathematics. Rather than asking players to recognize a formula, **Tangent Gate** asks them to move a point and understand what its tangent does. The vertical tangent is a useful edge case: the geometry still exists even when a finite numerical slope does not.

**Designed for:** Curious students who learn by manipulating a mathematical object. This is an early design exploration, **not a completed game or a validated teaching tool**.

<sub>**Prototype code:** JavaScript · HTML · CSS. **Interaction:** SVG · Pointer Events.</sub>

[Try the geometry sketch](https://rafidabd.github.io/Rafidabd/fieldlab/#parallax)

<details>
<summary><strong>Inspect the prototype</strong> · Geometry before game mechanics</summary>

The [tangent-gate sketch](https://rafidabd.github.io/Rafidabd/fieldlab/#parallax) lets you move a geometric object and examine the tangent, including a vertical tangent where a finite slope is undefined. That is an **interactive mathematical design sketch**, not evidence of completed game levels, playtesting or learning gains. A public full-game source repository is not linked at this stage.

</details>

## Early work · How I learnt

Before the larger systems, I worked through small Python exercises, sometimes repeating a concept until I could explain why the first attempt failed. **The numbered folders in my Phase 1 repository are lesson labels, not a claim that I learned all of this in thirteen calendar days.**

| Learning sequence | What I explored |
| :--- | :--- |
| **Foundations · folders 01–06** | Input, conditionals, loops, functions, collections and strings; digit-by-digit palindromes and a dictionary-backed contact book. |
| **Files and data · folders 08–11** | CSV and JSON records, identifiers, exceptions and grading rules. |
| **Algorithms · folder 12** | Recursive, memoized and iterative Fibonacci; duplicate bounds in binary search; rotated-array search and missing-value cases. |
| **Independent tools · folder 13 and beyond** | A student performance tracker and expense CLI, both later maintained in separate repositories. |

<details>
<summary><strong>A small mistake worth keeping</strong> · The fictional student who failed his own report</summary>

An early grading exercise had a fictional Rafid score **85 in maths** and **90 in computer science**. I wrote an **A** in a comment, then made the code require **90 to pass**. Its average was **87.5**, so my own rule failed him. It was a useful reminder to test a program's stated policy against what it actually does.

Another exercise counts occurrences in a sorted list by finding the first and last positions with binary search. For a missing value, both positions are `-1`; blindly computing `last - first + 1` incorrectly returns **one**. The missing-value condition matters more than the happy-path demonstration.

[Run the grading rule](https://rafidabd.github.io/Rafidabd/fieldlab/practice.html) · [Step through the binary search](https://rafidabd.github.io/Rafidabd/fieldlab/practice.html#search)

</details>

| First standalone projects | What they taught me |
| :--- | :--- |
| **[Student Performance Tracker](https://github.com/Rafidabd/student-performance-tracker)** | Configuration-driven grade rules, multi-subject pass conditions, rankings, Matplotlib charts and CSV reporting. **Python · Matplotlib · JSON · CSV · YAML (automation).** |
| **[Expense Tracker CLI](https://github.com/Rafidabd/expense-tracker-cli)** | File persistence, JSON records and aggregating spending by category. It preceded the more complicated shared-money model in Apartment Ledger. **Python · JSON · YAML (automation).** |

**Early code worth opening:** [Matplotlib reporting](https://github.com/Rafidabd/student-performance-tracker/blob/main/modules/visualize.py) · [CLI JSON persistence](https://github.com/Rafidabd/expense-tracker-cli/blob/main/modules/storage.py). Both projects retain their original small-scale scope.

## Currently exploring

I'm extending the **PARALLAX** puzzle concepts and thinking about how BAAS should show **who belongs to a comparison group**, not merely its size. The research question is still influencing the software design; that change is not yet a shipped BAAS feature.

**[Interactive Field Lab](https://rafidabd.github.io/Rafidabd/fieldlab/)** · [Research reader](https://rafidabd.github.io/Rafidabd/when-80/reader-lab.html) · [Working paper](research/when-80/manuscript/When80.pdf)

## Outside the editor

I have played **competitive chess since 2017** and currently lead the **24th committee of the Notre Dame College Chess Club**. Alongside competing, I organize events, coach and mentor younger players, and contribute to Bangla chess writing. I also debate, play football, tutor students, and volunteer with **Phulkuri Ashar** and **Iftar Kori Shobai**.

<details>
<summary><strong>Why the knight is at the top</strong> · Finish its last six moves</summary>

![A knight stands on d3 with six squares remaining to visit.](assets/last-six.svg)

From **d3**, which route visits every remaining square exactly once?

[Play the final six moves](https://rafidabd.github.io/Rafidabd/knight/)

<details>
<summary>Try c5 first</summary>

This route leaves two squares that both need to be the final destination. It cannot complete the tour.

</details>

<details>
<summary>Try e5 first</summary>

One valid completion is **d3 → e5 → d7 → c5 → e6 → f8 → h7**. The [full tour](assets/tour.svg) visits all 64 squares through legal knight moves. The two visit positions of any square, counted from opposite ends, add to **65**.

</details>
</details>

