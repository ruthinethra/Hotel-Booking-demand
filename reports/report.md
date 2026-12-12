# Hotel Booking Demand — Sample Analysis

## Scope

This report analyzes the first **10 rows** of `data/hotel_bookings.csv`. It is a technical prototype, not a representative business analysis. ADR currency is not specified in the source.

## KPI summary

| Measure | Sample result |
|---|---:|
| Bookings | 10 |
| Canceled bookings | 2 |
| Cancellation rate | 20.0% |
| Average ADR | 74.35 |
| Average lead time | 129.6 days |
| Average stay length | 1.6 nights |

## Visualizations

![Cancellation status](charts/cancellation_status.svg)

![Bookings by hotel](charts/bookings_by_hotel.svg)

![Market segments](charts/market_segment.svg)

## Data quality

Missing values in the sample: agent: 4, company: 10

`NULL` values are interpreted as missing. Numeric measures are converted before aggregation; unavailable values are not included in numeric averages.

## Findings

- The sample contains 10 bookings, of which 2 are marked canceled (20.0%).
- The average sampled lead time is 129.6 days and the average stay is 1.6 nights.
- The category charts show the counts by hotel and market segment for this sample only.

These are descriptive facts about the first 10 rows. They do not establish trends, explain why bookings were canceled, or support operational forecasts.

## Business implications and next steps

- Validate these measures against the full dataset and a representative time period before making decisions.
- Segment a larger dataset by arrival date, hotel, booking channel, and customer type.
- Assess revenue using a defined currency, a consistent ADR policy, occupancy, and cancellation treatment.
- Investigate cancellation timing and booking lead time with adequate sample size before proposing interventions.
