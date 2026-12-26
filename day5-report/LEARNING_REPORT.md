# Week 1 Learning Report

- **Program:** NVIDIA AI & Technology Student Program
- **Domain:** Domain 1 — AI & Data Intelligence
- **Repository:** [kiruthika-nimal/Week-1-Baseline](https://github.com/kiruthika-nimal/Week-1-Baseline)
- **Student Name:** KIRUTHIKA NIMAL G
- **Roll / Student ID:** PENDING
- **Submission Date:** 2026-12-26

---

## 1. Objective

Establish a verified Week 1 baseline for Domain 1 (AI & Data Intelligence) by:
1. Preparing an honest diagnostic assessment covering Python fundamentals, logic/problem solving, and data literacy.
2. Verifying a working local development environment (Python, pip, Jupyter, and Git).
3. Practicing Python variables, data types, and input/output formatting in an executable notebook.
4. Implementing and unit-testing five conditional and loop exercises.
5. Documenting real outputs, proofs, open items, reflections, and next steps in a structured report.

---

## 2. Work Done (Days 1–5)

- **Day 1 — Baseline Assessment (`day1-baseline/`):**
  - Created `baseline_assessment.ipynb` containing 15 multiple-choice questions (5 Python Fundamentals, 5 Logic & Problem Solving, 5 Data Literacy), individual blank answer cells (`answers[...] = ""`), an auto-scoring cell, and a Day 1 Learning Log table.
  - Executed the notebook end-to-end with `jupyter nbconvert --to notebook --execute --inplace`. Because answers are intentionally blank for the student to fill in, the auto-scoring output accurately reports `PENDING (0/15 answered)`.
- **Day 2 — Environment Setup (`day2-setup/`):**
  - Checked Python, pip, Jupyter, and Git installations (existing Anaconda environment already provided Python, pip, Jupyter, and Git; six missing `jsonschema` optional format sub-dependencies for Jupyter were installed cleanly during `pip install jupyter`).
  - Wrote `verify_env.py` to inspect OS, Python executable/version, pip, Jupyter core packages, Git version, branch, and origin remote.
  - Ran `verify_env.py` and saved the real output to `env_verification_output.txt`.
- **Day 3 — Python Basics & I/O (`day3-basics/`):**
  - Created `basics_and_io.ipynb` covering variables, built-in data types, type conversion, formatted output (`f-strings`, `sep`, `end`), and a small Weekly Study Hours Summary program.
  - Included both an interactive `run_interactive()` function using `input()` and a runnable demonstration using explicitly labeled sample inputs (`[SAMPLE INPUT - NOT REAL STUDENT DATA]`).
  - Executed the notebook in place so all real outputs are preserved.
- **Day 4 — Conditionals & Loops (`day4-loops/`):**
  - Implemented five exercises in `exercises.py`:
    1. `classify_score` (conditional grade classification with range/type validation)
    2. `fizzbuzz` (`for` loop with divisibility branches)
    3. `count_vowels_and_consonants` (character loop with case-insensitive ASCII letter filtering)
    4. `sum_until_threshold` (`while` loop stopping when a target sum is reached or input ends)
    5. `is_prime` / `find_primes` (primality testing and prime generation up to a limit)
  - Wrote 18 `unittest` test cases in `test_exercises.py`, executed them, and saved the real verbose output to `test_results.txt`.
- **Day 5 — Learning Report & Repository Docs (`day5-report/`, root):**
  - Prepared this report (`LEARNING_REPORT.md`) with links to all code and real execution proofs, marking student-only items as `PENDING`.
  - Added repository `README.md` documenting overview, folder structure, and run instructions.

---

## 3. Proofs (Links to Outputs)

| Deliverable | Artifact / Proof Link |
| --- | --- |
| Day 1 Assessment Notebook (executed, blank answers preserved) | [baseline_assessment.ipynb](../day1-baseline/baseline_assessment.ipynb) |
| Day 2 Verification Script | [verify_env.py](../day2-setup/verify_env.py) |
| Day 2 Saved Real Output | [env_verification_output.txt](../day2-setup/env_verification_output.txt) |
| Day 3 Basics & I/O Notebook (executed, sample inputs labeled) | [basics_and_io.ipynb](../day3-basics/basics_and_io.ipynb) |
| Day 4 Exercises Source | [exercises.py](../day4-loops/exercises.py) |
| Day 4 Unit Test Suite | [test_exercises.py](../day4-loops/test_exercises.py) |
| Day 4 Saved Real Test Output | [test_results.txt](../day4-loops/test_results.txt) |
| Screenshots (terminal / Jupyter / GitHub) | PENDING |

---

## 4. Results Table

| Day | Task | Status | Real Result / Output Summary | Student Action Needed |
| --- | --- | --- | --- | --- |
| Day 1 | Baseline assessment (15 MCQs) | Scaffolded & Executed | `PENDING (0/15 answered)` — auto-scoring cell verified | Fill in `P1–P5`, `L1–L5`, `D1–D5`, re-run notebook, complete Learning Log |
| Day 2 | Environment verification | Completed | `4/4 checks passed - READY` (`Python 3.14.6`, `pip 26.1.2`, `jupyter_core 5.9.1`, `notebook 7.5.7`, `jupyterlab 4.5.9`, `ipykernel 6.31.0`, `nbconvert 7.17.1`, `nbformat 5.10.4`, `Git 2.55.0.windows.4`) | Optional: capture screenshot if required by college |
| Day 3 | Variables, types & I/O notebook | Completed (with sample demo) | All 4 code cells executed cleanly; sample demo labeled `[SAMPLE INPUT - NOT REAL STUDENT DATA]` (`8.0 hrs` total, `1.60 hrs/day` avg) | Optional: run `run_interactive()` with real personal inputs |
| Day 4 | Five conditional & loop exercises + tests | Completed | `Ran 18 tests in 0.001s` — `OK` (18/18 passed) | Review solutions to be ready to explain each function |
| Day 5 | Learning report & README | Drafted with real proofs | Report and `README.md` completed; name (`KIRUTHIKA NIMAL G`), date (`2026-12-26`), and blockers (`None`) recorded; remaining personal items marked `PENDING` | Add roll number, Day 1 scores, reflections, screenshots, and peer feedback |

---

## 5. Reflection Prompts

> Complete these in your own words before final college submission.

1. **What was your strongest area across Python, logic, and data literacy in Day 1, and what surprised you?**  
   `PENDING`

2. **Which Day 2 setup step or tool (Python, Jupyter, Git/GitHub) felt least familiar, and how did you resolve any issues?**  
   `PENDING`

3. **In Day 3, what did you learn about converting user input (`str`) to numeric types and formatting outputs clearly?**  
   `PENDING`

4. **Which Day 4 exercise (`classify_score`, `fizzbuzz`, `count_vowels_and_consonants`, `sum_until_threshold`, or `find_primes`) was most challenging, and how would you improve or extend it?**  
   `PENDING`

5. **What is one specific concept from Week 1 you want to practice more before Week 2?**  
   `PENDING`

- **Questions or blockers:** None

---

## 6. Peer Feedback

- **Reviewer Name:** PENDING
- **Date:** PENDING
- **Feedback Notes:** PENDING

---

## 7. Next Steps (Preparing for Week 2)

- [ ] Complete all 15 answers in `day1-baseline/baseline_assessment.ipynb`, re-run the auto-scoring cell, and record the real baseline score in both the notebook Learning Log and Section 4 above.
- [ ] Run `run_interactive()` in `day3-basics/basics_and_io.ipynb` with your own study hours (optional but recommended).
- [ ] Add any required screenshots (Jupyter notebook view, terminal output, GitHub repo) to the submission.
- [ ] Fill in your name, student/roll ID, submission date, personal reflections, and peer feedback in this report.
- [ ] Review Python collections (`list`, `dict`, `set`, tuples), functions, and file handling to prepare for Week 2.

