from flask import Flask, jsonify

app = Flask(__name__)

holidays = [
    {"date": "2025-12-25", "name": "Christmas Day"},
    {"date": "2025-01-01", "name": "New Year’s Day"},
    {"date": "2025-07-04", "name": "Independence Day"},
    {"date": "2025-11-27", "name": "Thanksgiving Day"}
]

@app.route("/holidays", methods=["GET"])
def get_holidays():
    """
    Returns all company holidays.
    """
    return jsonify({"Holidays": holidays}), 200

@app.route("/holidays/<date>", methods=["GET"])
def get_holiday_by_date(date):
    """
    Returns holiday info for a specific date (YYYY-MM-DD).
    """
    for holiday in holidays:
        if holiday["date"] == date:
            return jsonify({"Holiday": holiday}), 200
    return jsonify({"Message": "No holiday on this date"}), 404

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000, debug=True)
