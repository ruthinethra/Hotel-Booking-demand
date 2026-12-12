# Project milestones

| Milestone | Deliverables | Completion criteria | Status |
|---|---|---|---|
| 1. Requirements and data inspection | Business scope, fields, sample limitations | Requirements captured; supplied schema inspected | Complete |
| 2. Python data preparation | CSV loading, schema checks, type conversion, derived metrics | Exactly 10 rows processed; invalid inputs surface explicit errors | Complete |
| 3. Flask API and connectivity | Health and dashboard endpoints | Local API responds with valid JSON | Complete |
| 4. Dashboard | Responsive HTML/CSS/JavaScript UI | KPI and chart data come from the API | Complete |
| 5. Reporting and documentation | Analysis report, SVG charts, data flow and function docs | Report is generated from the same 10-row sample | Complete |
| 6. Final validation | Smoke checks and run instructions | API and dashboard routes verified locally | Complete |

## Run
From the project root, install `backend/requirements.txt`, then run:

```powershell
python backend\app.py
```

Open `http://127.0.0.1:5000`. To regenerate the report, run:

```powershell
python backend\generate_report.py
```
