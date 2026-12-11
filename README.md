# DATA_WRANGLING_endsem
Data Wrangling practical: SQL (CTEs, self-joins, CASE), NumPy, Pandas cleaning, Seaborn plots and Airflow DAGs on a rides and IoT sensor dataset.
# Data Wrangling Practical

Solutions to a data wrangling practical exam covering SQL, NumPy, Pandas, Seaborn and Airflow, built on a small ride-hailing dataset (`drivers`, `rides`) and an IoT temperature log (`sensor`).

## Contents

| Folder | Topic |
|---|---|
| `Section_B/` | Short questions: self-join, LEFT JOIN vs WHERE, city summary, NumPy fare per km, broadcasting distances, sensor cleaning, Seaborn subplots, Airflow templating and timetables |
| `C1/` | SQL: chained CTEs + self-join, drivers above their city average |
| `C2/` | SQL: CTE + CASE rider segments, status counts, cancellation % |
| `C3/` | Pandas: sensor cleaning pipeline, pivot table, device summary |
| `C4/` | Visual analytics: 2 × 2 Seaborn figure on rides data |

Each folder has the code, an `answer.txt` with the outputs and explanations, and a screenshot of the result where relevant.

## Tech used

- PostgreSQL (CTEs, self-joins, CASE, COALESCE; no window functions)
- Python: NumPy, Pandas, Matplotlib, Seaborn
- Apache Airflow 3 (`@dag` / `@task` decorators, `CronTriggerTimetable`, `DeltaTriggerTimetable`)

## Running

SQL: run `c1_full.sql` or `c2_full.sql` in any PostgreSQL instance. Each file creates the tables, inserts the data and runs the queries.

Python:
```
pip install numpy pandas matplotlib seaborn
python C3/c3.py
python C4/c4.py
```
