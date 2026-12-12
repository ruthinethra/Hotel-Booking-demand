# Data connectivity

1. `data/hotel_bookings.csv` is the local source file.
2. `backend/data_processing.py` reads it with pandas, interprets literal `NULL` as missing, validates the expected columns, and limits analysis to the first 10 rows.
3. The processor calculates KPIs and category series as JSON-compatible Python values.
4. Flask in `backend/app.py` exposes `/api/dashboard` and `/api/health`.
5. The browser loads `/` and `frontend/app.js` fetches `/api/dashboard`.
6. JavaScript renders the returned values and displays a visible error if the request fails.

The application reads the CSV locally; it does not transmit dataset contents to an external service. The stylesheet includes optional Google Fonts; system sans-serif fallbacks are used if they are unavailable.
