# Data Wrangling – Answers

Answers for Sections A, B and C. Each answer has its code, a text explanation with the output, and screenshots or plots where needed.

## Structure

```
Data_Wrangling/
├── sectionA.txt              Section A – multiple-choice answers
├── main.py                   Sensor cleaning + plots (same code as sectionb/b8.py)
├── requirements.txt          Python packages used
├── sectionb/
│   ├── SECTIONB.txt          Answers B1–B10 (SQL, NumPy, pandas, plots, Airflow)
│   ├── b8.py                 Code for the B8 figure
│   ├── b8_plot.png           B8 figure (saved by b8.py)
│   └── b8plot.jpg            Screenshot of the B8 figure being run
└── SECTION_C/
    ├── C1/  c1.sql, c1.answer, c1output.png     SQL – CTEs, drivers above city average
    ├── C2/  c2.sql, c2.txt, c2.jpg              SQL – rider segments, status counts, cancel %
    ├── C3/  c3.py, c3.txt                       pandas – cleaning, pivot, summary, hot readings
    ├── C4/  C4.py, c4.txt, c4_plot.png, c4.jpg  pandas + seaborn – 2x2 ride dashboard
    └── C6/  c6_dag.py, c6.txt, c6_dag.png       Airflow (c6_draw.py draws the DAG figure) – data quality gate (branch, fan-out/fan-in)
```

C5 was optional and is not attempted.

## How to run

### Python (B8, C3, C4)

```bash
python -m venv .venv
# Windows (Git Bash): source .venv/Scripts/activate
# macOS/Linux:        source .venv/bin/activate
pip install -r requirements.txt

python sectionb/b8.py
python SECTION_C/C3/c3.py
python SECTION_C/C4/C4.py
```

### SQL (B1–B3, C1, C2)

Written for PostgreSQL. Each `.sql` file in C1 and C2 creates the `drivers` and `rides` tables, inserts the data and then runs the queries:

```bash
psql -d <database> -f SECTION_C/C1/c1.sql
psql -d <database> -f SECTION_C/C2/c2.sql
```

### Airflow (B9, C6)

Written for Airflow 3 (`airflow.sdk`). Copy `SECTION_C/C6/c6_dag.py` into the Airflow `dags/` folder and trigger `data_quality_gate` from the UI (it has no schedule).
