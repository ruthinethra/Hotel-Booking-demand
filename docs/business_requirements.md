# Business requirements

## Purpose and stakeholders
Provide hotel managers, revenue analysts, and data analysts with a simple view of booking volume, cancellation behavior, demand channels, and basic stay metrics.

## Business objectives
- Understand booking and cancellation patterns.
- Compare booking counts by property and market segment.
- Review lead time, average daily rate (ADR), and stay length.
- Identify data-quality issues before decisions are made.

## Business problems and questions
1. What share of the sampled bookings are canceled?
2. How are bookings distributed by hotel type and market segment?
3. What are the sampled average lead time, ADR, and stay length?
4. Which columns have missing values in the sample?
5. What additional data is needed before using the analysis operationally?

## Functional requirements
- Load the supplied CSV and process exactly the first 10 data rows for this prototype.
- Validate required columns and report missing files or schema errors clearly.
- Expose summary data as JSON through a local Flask API.
- Render KPI cards, sample breakdowns, and missing-value details from API responses.
- Clearly show that results represent a 10-row sample.

## Non-functional requirements
- Run locally on a developer machine using Python.
- Provide a responsive browser interface and accessible labels.
- Keep processing and presentation responsibilities separate.
- Avoid hard-coded metric values in the frontend.

## Assumptions and limitations
- `is_canceled` uses 1 for canceled and 0 for not canceled.
- `adr` is treated as the supplied average daily rate; no currency is inferred.
- `NULL` text values are treated as missing.
- The first 10 rows are for a technical demonstration only and are not a representative sample.
- No causal claims, forecasting, or business-wide recommendations are supported by this prototype.

## Success criteria
- API returns the KPI and chart data for precisely 10 rows.
- Dashboard loads data through the API and shows errors if loading fails.
- Report and documentation disclose sampling and data limitations.
