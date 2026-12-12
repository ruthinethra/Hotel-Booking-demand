# Hotel Booking Demand Analytics

A local data analytics prototype for hotel bookings using Python, pandas, Flask, HTML, CSS, and JavaScript.

## Quick start (Windows PowerShell)

1. Create and activate a virtual environment (recommended):

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. Install backend dependencies:

   ```powershell
   python -m pip install -r backend\requirements.txt
   ```

3. Start the dashboard:

   ```powershell
   python backend\app.py
   ```

4. Visit `http://127.0.0.1:5000`. API endpoints: `/api/health` and `/api/dashboard`.

5. Regenerate the report and SVG visualizations:

   ```powershell
   python backend\generate_report.py
   ```

## Project layout

- `backend/` — CSV processing, Flask API, and report generator.
- `frontend/` — dashboard HTML, CSS, and JavaScript.
- `data/` — source booking CSV.
- `docs/` — business requirements, milestones, function reference, connectivity, and flow.
- `reports/` — generated analysis and SVG visualizations.

## Data scope

The dashboard and report deliberately use the first 10 records of the supplied dataset. This prototype sample is too small to represent the full business. ADR currency is not specified in the source and must not be assumed.
