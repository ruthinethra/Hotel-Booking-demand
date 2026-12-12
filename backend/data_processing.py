"""Load, validate, and summarize the hotel booking sample."""

from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "data" / "hotel_bookings.csv"
REQUIRED_COLUMNS = {
    "hotel",
    "is_canceled",
    "lead_time",
    "stays_in_weekend_nights",
    "stays_in_week_nights",
    "market_segment",
    "adr",
    "reservation_status",
}


def load_bookings(data_path=DATA_PATH, sample_rows=10):
    """Read the CSV, validate its schema, and return the requested sample."""
    data_path = Path(data_path)
    if not data_path.is_file():
        raise FileNotFoundError("Booking data file was not found: {}".format(data_path))

    bookings = pd.read_csv(data_path, na_values=["NULL"])
    missing_columns = sorted(REQUIRED_COLUMNS.difference(bookings.columns))
    if missing_columns:
        raise ValueError("CSV is missing required columns: {}".format(", ".join(missing_columns)))
    if sample_rows is not None:
        if sample_rows < 1:
            raise ValueError("sample_rows must be a positive integer or None")
        bookings = bookings.head(sample_rows).copy()
    else:
        bookings = bookings.copy()

    for column in ("is_canceled", "lead_time", "stays_in_weekend_nights",
                   "stays_in_week_nights", "adr"):
        bookings[column] = pd.to_numeric(bookings[column], errors="coerce")

    bookings["total_nights"] = (
        bookings["stays_in_weekend_nights"].fillna(0)
        + bookings["stays_in_week_nights"].fillna(0)
    )
    bookings["cancellation_status"] = bookings["is_canceled"].map(
        {0: "Not canceled", 1: "Canceled"}
    ).fillna("Unknown")
    return bookings


def _counts(bookings, column):
    """Return non-null category counts as JSON-friendly records."""
    return [
        {"label": str(label), "count": int(count)}
        for label, count in bookings[column].dropna().value_counts().items()
    ]


def build_dashboard_data(bookings):
    """Calculate dashboard KPIs, chart series, and basic data-quality details."""
    total = int(len(bookings))
    canceled = int(bookings["is_canceled"].eq(1).sum())
    cancellation_rate = round(canceled / total * 100, 1) if total else None
    missing = {
        str(column): int(count)
        for column, count in bookings.isna().sum().items()
        if count
    }

    return {
        "sample_size": total,
        "kpis": {
            "bookings": total,
            "canceled_bookings": canceled,
            "cancellation_rate_percent": cancellation_rate,
            "average_adr": round(float(bookings["adr"].mean()), 2)
            if bookings["adr"].notna().any() else None,
            "average_lead_time_days": round(float(bookings["lead_time"].mean()), 1)
            if bookings["lead_time"].notna().any() else None,
            "average_stay_nights": round(float(bookings["total_nights"].mean()), 1)
            if total else None,
        },
        "charts": {
            "cancellation_status": _counts(bookings, "cancellation_status"),
            "hotel_type": _counts(bookings, "hotel"),
            "market_segment": _counts(bookings, "market_segment"),
            "reservation_status": _counts(bookings, "reservation_status"),
        },
        "data_quality": {
            "rows_in_sample": total,
            "missing_value_counts": missing,
            "missing_value_cells": int(sum(missing.values())),
        },
    }
