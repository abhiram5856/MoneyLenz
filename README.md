# 💸 MoneyLenz

**MoneyLenz** is a personal expense analytics and visualization web application that helps users see where their money goes through clean dashboards and insightful metrics.

## 🚀 Vision

MoneyLenz is not just an expense tracker. It is a:
- 📊 Data visualization dashboard
- 🧠 Analytics-first finance app
- 🧪 Learning project for SQL, backend, and data analysis
- 🧱 Scalable foundation for future ML features

## ✨ Features

### ✅ Current
- Flask-based web application
- Clean HTML + CSS dashboard
- Mock data support (no database yet)
- KPI-ready architecture

### 🔜 Planned
- Expense entry form logic
- KPI cards (expense, income, savings, avg daily spend)
- Interactive charts (monthly, category-wise, daily)
- Budget vs actual analysis
- SQLite database integration

## 🧱 Tech Stack

| Layer | Technology |
|------|------------|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, Flask |
| Data (later) | SQLite, SQL |
| Analytics | Pandas |
| Visualization | Chart.js |

## 📁 Project Structure

```
MoneyLenz/
├── app.py
├── requirements.txt
├── static/
│   └── style.css
├── templates/
│   └── dashboard.html
└── README.md
```

## ▶️ Run Locally

```bash
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000/` in your browser.

## 🚢 Deploy

### Gunicorn (production)

```bash
pip install -r requirements.txt
gunicorn wsgi:app
```

### Docker

```bash
docker build -t moneylenz .
docker run --rm -p 5000:5000 moneylenz
```

## 🧠 Learning Philosophy

This project is built alongside a 21-day SQL challenge and focuses on:
- Understanding data before storing it
- Building analytics before persistence
- Learning SQL in a real-world context

## 📜 License

This project is for learning and personal use.
