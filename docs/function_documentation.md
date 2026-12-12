# Function-level documentation

## `backend/data_processing.py`

- `load_bookings(data_path=DATA_PATH, sample_rows=10)` reads the CSV, converts literal `NULL` values to missing values, checks required columns, applies the prototype row limit, converts numeric measures, and derives total nights and cancellation labels. Raises `FileNotFoundError` or `ValueError` for invalid input.
- `_counts(bookings, column)` returns category-frequency records in JSON-friendly form.
- `build_dashboard_data(bookings)` calculates KPI values, chart series, and missing-value counts from the given DataFrame.

## `backend/app.py`

- `index()` serves the dashboard HTML at `/`.
- `health()` returns API process health at `/api/health`.
- `dashboard()` loads the 10-row sample and returns dashboard JSON at `/api/dashboard`; data-loading and validation errors are logged and returned as HTTP 500 JSON errors.

## `backend/generate_report.py`

- `write_bar_chart(title, rows, output_path)` creates an SVG chart from category counts using the Python standard library.
- `generate_report()` reads the same 10-row sample as the dashboard, calculates its summary, creates report charts, and writes `reports/report.md`.
