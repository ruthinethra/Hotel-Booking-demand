"""Flask application for the Hotel Booking Demand dashboard."""

from flask import Flask, jsonify, send_from_directory

from data_processing import build_dashboard_data, load_bookings


PROJECT_ROOT = __import__("pathlib").Path(__file__).resolve().parents[1]
FRONTEND_DIR = PROJECT_ROOT / "frontend"
app = Flask(__name__, static_folder=str(FRONTEND_DIR), static_url_path="/static")


@app.get("/")
def index():
    """Serve the dashboard homepage."""
    return send_from_directory(str(FRONTEND_DIR), "index.html")


@app.get("/api/health")
def health():
    """Report that the API process is responsive."""
    return jsonify({"status": "ok"})


@app.get("/api/dashboard")
def dashboard():
    """Return KPI, chart, and data-quality data for the 10-row sample."""
    try:
        return jsonify(build_dashboard_data(load_bookings(sample_rows=10)))
    except (OSError, ValueError) as error:
        app.logger.exception("Unable to prepare dashboard data")
        return jsonify({"error": str(error)}), 500


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
