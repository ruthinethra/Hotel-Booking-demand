# Data flow

```text
data/hotel_bookings.csv
        |
        v
Pandas load -> schema validation -> 10-row sample -> numeric cleaning
        |                                      |
        |                                      +-> derived total nights/status
        v
KPI and category aggregation
        |
        +-> Flask /api/dashboard -> frontend fetch -> KPI cards and charts
        |
        +-> report generator -> reports/report.md and reports/charts/*.svg
```

Missing-value counts are calculated after parsing the sample. Empty or malformed required numeric values are excluded from numeric means; cancellation rows with invalid cancellation flags are labeled `Unknown`.
