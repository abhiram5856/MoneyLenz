import os

from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def dashboard():
    kpis = {
        "total_spent": "₹14,680.00",
        "expenses": "₹14,680.00",
    }
    activities = [
        {"category": "Food", "amount": "-₹450.00", "count": 4},
        {"category": "Travel", "amount": "-₹750.00", "count": 2},
        {"category": "Shopping", "amount": "-₹1,000.00", "count": 3},
        {"category": "Food", "amount": "-₹350.00", "count": 2},
        {"category": "Shopping", "amount": "-₹620.00", "count": 1},
    ]
    chart_data = {
        "labels": ["Food", "Travel", "Shopping", "Bills"],
        "values": [38, 22, 28, 12],
    }
    return render_template(
        "dashboard.html",
        kpis=kpis,
        activities=activities,
        chart_data=chart_data,
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port, debug=True)
