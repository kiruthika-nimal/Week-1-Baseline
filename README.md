# Week 1 Baseline

**Program:** NVIDIA AI & Technology Student Program  
**Domain:** Domain 1 — AI & Data Intelligence  
**Repository:** https://github.com/kiruthika-nimal/Week-1-Baseline

This repository contains the Week 1 Baseline deliverables: a blank diagnostic assessment notebook, environment verification script and real output, Python basics & I/O notebook (with clearly labeled sample inputs), five conditional/loop exercises with unit tests and real test results, and the Week 1 learning report.

> **Integrity note:** No scores, reflections, screenshots, peer feedback, or personal dates have been invented. All items that require student input are explicitly marked `PENDING`.

---

## Folder Structure

```text
Week-1-Baseline/
├── .gitignore
├── README.md
├── day1-baseline/
│   └── baseline_assessment.ipynb      # 15-question assessment (blank answers), auto-scorer, learning log
├── day2-setup/
│   ├── verify_env.py                  # Checks Python, pip, Jupyter, and Git
│   └── env_verification_output.txt    # Saved real output from running verify_env.py
├── day3-basics/
│   └── basics_and_io.ipynb            # Variables, data types, I/O, and sample-input program
├── day4-loops/
│   ├── exercises.py                   # 5 conditional and loop exercises
│   ├── test_exercises.py              # 18 unittest cases covering all 5 exercises
│   └── test_results.txt               # Saved real unittest output
└── day5-report/
    └── LEARNING_REPORT.md             # Summary, proofs, results table, reflections, next steps
```

---

## Current Status

| Area | Status | Notes |
| --- | --- | --- |
| Day 1: Baseline Assessment | Ready for student answers | Auto-scoring cell executed; outputs `PENDING (0/15 answered)` |
| Day 2: Environment Verification | Completed | `4/4 checks passed - READY` in [env_verification_output.txt](day2-setup/env_verification_output.txt) |
| Day 3: Basics & I/O Notebook | Completed | Executed with clearly labeled `[SAMPLE INPUT]` values; interactive `run_interactive()` provided |
| Day 4: Conditionals & Loops | Completed | `18/18` unit tests passed in [test_results.txt](day4-loops/test_results.txt) |
| Day 5: Learning Report | Drafted | Proof links included; name, date, reflections, screenshots, and peer feedback marked `PENDING` |

---

## Prerequisites

Verified environment (from [env_verification_output.txt](day2-setup/env_verification_output.txt)):
- **OS:** Windows 11 (`AMD64`)
- **Python:** `3.14.6` (Anaconda)
- **pip:** `26.1.2`
- **Jupyter:** `notebook 7.5.7`, `jupyterlab 4.5.9`, `ipykernel 6.31.0`, `nbconvert 7.17.1`, `nbformat 5.10.4`
- **Git:** `2.55.0.windows.4`

---

## How to Run

Open a terminal inside the repository root (`Week-1-Baseline/`):

### Day 1 — Baseline Assessment Notebook
Launch Jupyter and open `day1-baseline/baseline_assessment.ipynb`, fill in `P1–P5`, `L1–L5`, and `D1–D5`, and run all cells:
```powershell
jupyter notebook day1-baseline/baseline_assessment.ipynb
```

### Day 2 — Verify Environment
```powershell
python day2-setup/verify_env.py
```

### Day 3 — Variables, Data Types & I/O Notebook
Open interactively (to run `run_interactive()` with your own inputs):
```powershell
jupyter notebook day3-basics/basics_and_io.ipynb
```
Or re-execute non-interactively (keeping sample-input outputs):
```powershell
jupyter nbconvert --to notebook --execute --inplace day3-basics/basics_and_io.ipynb
```

### Day 4 — Conditional & Loop Exercises + Tests
Run sample outputs:
```powershell
python day4-loops/exercises.py
```
Run the full unit test suite:
```powershell
cd day4-loops
python -m unittest -v test_exercises.py
```

### Day 5 — Learning Report
Open and update the `PENDING` sections in [day5-report/LEARNING_REPORT.md](day5-report/LEARNING_REPORT.md).
