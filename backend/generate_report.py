"""Generate a small Markdown report and SVG charts from the prototype sample."""

from html import escape
from pathlib import Path

from data_processing import build_dashboard_data, load_bookings


PROJECT_ROOT = Path(__file__).resolve().parents[1]
CHART_DIR = PROJECT_ROOT / "reports" / "charts"


def write_bar_chart(title, rows, output_path):
    """Write a self-contained SVG horizontal bar chart for category counts."""
    width = 720
    label_width = 180
    bar_width = 420
    row_height = 34
    height = 68 + max(len(rows), 1) * row_height
    maximum = max((row["count"] for row in rows), default=1) or 1
    elements = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="{}" height="{}" viewBox="0 0 {} {}">'.format(
            width, height, width, height
        ),
        '<rect width="100%" height="100%" rx="12" fill="#ffffff"/>',
        '<text x="24" y="34" font-family="Arial,sans-serif" font-size="18" font-weight="700" fill="#17233a">{}</text>'.format(
            escape(title)
        ),
    ]
    for index, row in enumerate(rows):
        y = 60 + index * row_height
        fill_width = int(bar_width * row["count"] / maximum)
        elements.append(
            '<text x="24" y="{}" font-family="Arial,sans-serif" font-size="13" fill="#52637a">{}</text>'.format(
                y + 16, escape(row["label"])
            )
        )
        elements.append(
            '<rect x="{}" y="{}" width="{}" height="18" rx="8" fill="#edf1f5"/>'.format(
                label_width, y, bar_width, 18
            )
        )
        elements.append(
            '<rect x="{}" y="{}" width="{}" height="18" rx="8" fill="#16766d"/>'.format(
                label_width, y, max(fill_width, 3), 18
            )
        )
        elements.append(
            '<text x="{}" y="{}" font-family="Arial,sans-serif" font-size="13" font-weight="700" fill="#33435b">{}</text>'.format(
                label_width + bar_width + 12, y + 14, row["count"]
            )
        )
    elements.append("</svg>")
    Path(output_path).write_text("\n".join(elements), encoding="utf-8")


def generate_report():
    """Create the sample analysis report and its charts."""
    bookings = load_bookings(sample_rows=10)
    data = build_dashboard_data(bookings)
    CHART_DIR.mkdir(parents=True, exist_ok=True)
    chart_files = {
        "Cancellation status": ("cancellation_status", "cancellation_status.svg"),
        "Bookings by hotel": ("hotel_type", "bookings_by_hotel.svg"),
        "Market segment": ("market_segment", "market_segment.svg"),
    }
    for title, (key, filename) in chart_files.items():
        write_bar_chart(title, data["charts"][key], CHART_DIR / filename)

    kpis = data["kpis"]
    missing = data["data_quality"]["missing_value_counts"]
    missing_text = (
        ", ".join("{}: {}".format(column, count) for column, count in missing.items())
        if missing else "No missing values detected in the sampled rows."
    )
    report = """# Hotel Booking Demand — Sample Analysis

## Scope

This report analyzes the first **{sample_size} rows** of `data/hotel_bookings.csv`. It is a technical prototype, not a representative business analysis. ADR currency is not specified in the source.

## KPI summary

| Measure | Sample result |
|---|---:|
| Bookings | {bookings} |
| Canceled bookings | {canceled} |
| Cancellation rate | {cancellation_rate}% |
| Average ADR | {average_adr} |
| Average lead time | {lead_time} days |
| Average stay length | {stay_length} nights |

## Visualizations

![Cancellation status](charts/cancellation_status.svg)

![Bookings by hotel](charts/bookings_by_hotel.svg)

![Market segments](charts/market_segment.svg)

## Data quality

Missing values in the sample: {missing_text}

`NULL` values are interpreted as missing. Numeric measures are converted before aggregation; unavailable values are not included in numeric averages.

## Findings

- The sample contains {bookings} bookings, of which {canceled} are marked canceled ({cancellation_rate}%).
- The average sampled lead time is {lead_time} days and the average stay is {stay_length} nights.
- The category charts show the counts by hotel and market segment for this sample only.

These are descriptive facts about the first 10 rows. They do not establish trends, explain why bookings were canceled, or support operational forecasts.

## Business implications and next steps

- Validate these measures against the full dataset and a representative time period before making decisions.
- Segment a larger dataset by arrival date, hotel, booking channel, and customer type.
- Assess revenue using a defined currency, a consistent ADR policy, occupancy, and cancellation treatment.
- Investigate cancellation timing and booking lead time with adequate sample size before proposing interventions.
""".format(
        sample_size=data["sample_size"],
        bookings=kpis["bookings"],
        canceled=kpis["canceled_bookings"],
        cancellation_rate=kpis["cancellation_rate_percent"],
        average_adr=kpis["average_adr"],
        lead_time=kpis["average_lead_time_days"],
        stay_length=kpis["average_stay_nights"],
        missing_text=missing_text,
    )
    output = PROJECT_ROOT / "reports" / "report.md"
    output.write_text(report, encoding="utf-8")
    print("Wrote {}".format(output))


if __name__ == "__main__":
    generate_report()
